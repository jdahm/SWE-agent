"""
Run on a batch of instances/issues, e.g., SWE-bench.

[cyan][bold]=== BASIC OPTIONS ===[/bold][/cyan]

  -h --help           Show help text and exit
  --help_option      Print specific help text and exit

[cyan][bold]=== EXAMPLES ===[/bold][/cyan]

Basic usage: Run over a [bold][cyan]SWE-bench lite[/bold][/cyan][green]:

sweagent run-batch \\
    --instances.type swe_bench \\ # configure instances
    --instances.subset lite \\
    --instances.split dev  \\
    --instances.slice :50 \\     # first 50 instances
    --instances.shuffle=True \\  # shuffle instances (with fixed seed)
    --config config/default.yaml \\  # configure model
    --agent.model.name gpt-4o
[/green]

[cyan][bold]=== LOADING INSTANCES ===[/bold][/cyan]

[cyan][bold]From a file[/bold][/cyan] [green]--instances.type file --instances.path /path/to/file[/green].
[cyan][bold]From huggingface[/bold][/cyan] [green]--instances.type huggingface --instances.dataset_name=SWE_Bench_lite --instances.split=dev[/green].

All instance specifications support the [green]filter[/green], [green]slice[/green], and [green]shuffle[/green] options.
With [green]filter[/green], you can select specific instances, e.g., [green]--instances.filter='instance_id_1|instance_id_2'[/green].
"""

import copy
import getpass
import json
import logging
import os
import random
import sys
import time
import traceback
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import ExitStack
from pathlib import Path
from typing import Self, Optional

import yaml
from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict
from openai import APIConnectionError
from rich.live import Live
from swerex.deployment.hooks.status import SetStatusDeploymentHook

from sweagent.agent.agents import AgentConfig, AgentToolConfig, get_agent_from_config, get_tool_from_config
from sweagent.agent.hooks.status import SetStatusAgentHook
from sweagent.environment.hooks.status import SetStatusEnvironmentHook
from sweagent.environment.swe_env import SWEEnv
from sweagent.exceptions import ModelConfigurationError, TotalCostLimitExceededError
from sweagent.run._progress import RunBatchProgressManager
from sweagent.run.batch_instances import BatchInstance, BatchInstanceSourceConfig, SWEBenchInstances
from sweagent.run.common import BasicCLI, ConfigHelper, save_predictions
from sweagent.run.hooks.abstract import CombinedRunHooks, RunHook
from sweagent.run.hooks.apply_patch import SaveApplyPatchHook
from sweagent.run.merge_predictions import merge_predictions
from sweagent.run.server import start_server, close_server
from sweagent.run.run_single import RunSingleConfig
from sweagent.types import AgentRunResult
from sweagent.utils.config import load_environment_variables
from sweagent.utils.log import (
    add_file_handler,
    add_logger_names_to_stream_handlers,
    get_logger,
    register_thread_name,
    remove_file_handler,
    set_stream_handler_levels,
)

class CustomRunBatchConfig(BaseSettings, cli_implicit_flags=False):
    instances: BatchInstanceSourceConfig = Field(description="Instances to run.")
    search_agent: AgentConfig = Field(description="Agent options.")
    edit_agent: AgentConfig = Field(description="Agent options.")
    compress_tool: Optional[AgentToolConfig] = None # TODO: Change to Tool Config
    solve_tool: Optional[AgentToolConfig] = None
    overthink_tool: Optional[AgentToolConfig] = None
    reset_search_agent: AgentConfig = Field(description="Agent options.")
    reset_edit_agent: AgentConfig = Field(description="Agent options.")
    output_dir: Path = Field(default=Path("DEFAULT"), description="Output directory.")
    suffix: str = ""
    """Suffix to add to the output directory. Only used if `output_dir` is `DEFAULT`."""
    raise_exceptions: bool = False
    """Raise exceptions instead of skipping instances."""
    redo_existing: bool = False
    """Do not skip instances that already have a trajectory."""
    env_var_path: Path | None = None
    """Path to a .env file to load environment variables from."""
    num_workers: int = Field(default=1)
    """Number of parallel workers to use."""
    random_delay_multiplier: float = 0.3
    """We will wait for a random amount of time between 0 and `random_delay_multiplier`
    times the number of workers at the start of each instance. This is to avoid any
    potential race conditions.
    """
    progress_bar: bool = True
    """Whether to show a progress bar. Progress bar is never shown for human models.
    Progress bar is always shown for multi-worker runs.
    """
    ### Changes
    keep_id: str = ""
    skip_id: str = ""
    """
    Comma separated strings of instance ids/subids to keep or skip
    """
    connect_fns: bool = False
    """
    Objective is to connect two given functions
    """
    get_call_paths: bool = False
    """
    Get call paths of each instance
    """
    find_task: bool = False
    """
    Subtask of finding function name based on description
    """
    # pydantic config
    model_config = SettingsConfigDict(extra="forbid", env_prefix="SWE_AGENT_")

    def set_default_output_dir(self) -> None:
        # Needs to be called explicitly, because self._config_files will be setup
        # post-init.
        if self.output_dir == Path("DEFAULT"):
            user_id = getpass.getuser()
            source_id = self.instances.id
            try:
                model_id = self.agent.model.id  # type: ignore[attr-defined]
            except AttributeError:
                model_id = "unknown"
            config_file = getattr(self, "_config_files", ["no_config"])[0]
            if config_file != "no_config":
                config_file = Path(config_file).stem
            suffix = f"__{self.suffix}" if self.suffix else ""
            self.output_dir = Path.cwd() / "trajectories" / user_id / f"{config_file}__{model_id}___{source_id}{suffix}"

    @model_validator(mode="after")
    def evaluate_and_redo_existing(self) -> Self:
        if not isinstance(self.instances, SWEBenchInstances):
            return self
        if self.instances.evaluate and self.redo_existing:
            msg = (
                "Cannot evaluate and redo existing at the same time. This would cause invalid results, because "
                "after the first merge_preds gives you a preds.json, this file would be submitted to SB-CLI, causing"
                "evaluation of old instances, which could then not be overwritten by the new ones."
            )
            raise ValueError(msg)
        return self

class RunBatchConfig(BaseSettings, cli_implicit_flags=False):
    instances: BatchInstanceSourceConfig = Field(description="Instances to run.")
    agent: AgentConfig = Field(description="Agent options.")
    output_dir: Path = Field(default=Path("DEFAULT"), description="Output directory.")
    suffix: str = ""
    """Suffix to add to the output directory. Only used if `output_dir` is `DEFAULT`."""
    raise_exceptions: bool = False
    """Raise exceptions instead of skipping instances."""
    redo_existing: bool = False
    """Do not skip instances that already have a trajectory."""
    env_var_path: Path | None = None
    """Path to a .env file to load environment variables from."""
    num_workers: int = Field(default=1)
    """Number of parallel workers to use."""
    random_delay_multiplier: float = 0.3
    """We will wait for a random amount of time between 0 and `random_delay_multiplier`
    times the number of workers at the start of each instance. This is to avoid any
    potential race conditions.
    """
    progress_bar: bool = True
    """Whether to show a progress bar. Progress bar is never shown for human models.
    Progress bar is always shown for multi-worker runs.
    """
    ### Changes
    keep_id: str = ""
    skip_id: str = ""
    """
    Comma separated strings of instance ids/subids to keep or skip
    """
    connect_fns: bool = False
    """
    Objective is to connect two given functions
    """
    get_call_paths: bool = False
    """
    Get call paths of each instance
    """
    find_task: bool = False
    """
    Subtask of finding function name based on description
    """
    ### Changes

    # pydantic config
    model_config = SettingsConfigDict(extra="forbid", env_prefix="SWE_AGENT_")

    def set_default_output_dir(self) -> None:
        # Needs to be called explicitly, because self._config_files will be setup
        # post-init.
        if self.output_dir == Path("DEFAULT"):
            user_id = getpass.getuser()
            source_id = self.instances.id
            try:
                model_id = self.agent.model.id  # type: ignore[attr-defined]
            except AttributeError:
                model_id = "unknown"
            config_file = getattr(self, "_config_files", ["no_config"])[0]
            if config_file != "no_config":
                config_file = Path(config_file).stem
            suffix = f"__{self.suffix}" if self.suffix else ""
            self.output_dir = Path.cwd() / "trajectories" / user_id / f"{config_file}__{model_id}___{source_id}{suffix}"

    @model_validator(mode="after")
    def evaluate_and_redo_existing(self) -> Self:
        if not isinstance(self.instances, SWEBenchInstances):
            return self
        if self.instances.evaluate and self.redo_existing:
            msg = (
                "Cannot evaluate and redo existing at the same time. This would cause invalid results, because "
                "after the first merge_preds gives you a preds.json, this file would be submitted to SB-CLI, causing"
                "evaluation of old instances, which could then not be overwritten by the new ones."
            )
            raise ValueError(msg)
        return self


class _BreakLoop(Exception):
    """Used for internal control flow"""


class RunBatch:
    def __init__(
        self,
        instances: list[BatchInstance],
        agent_config: AgentConfig | None,
        *,
        output_dir: Path = Path("."),
        hooks: list[RunHook] | None = None,
        raise_exceptions: bool = False,
        redo_existing: bool = False,
        num_workers: int = 1,
        progress_bar: bool = True,
        random_delay_multiplier: float = 0.3,
        ### Changes
        search_agent_config: AgentConfig | None = None,
        edit_agent_config: AgentConfig | None = None,
        compress_tool_config: AgentToolConfig | None = None,
        solve_tool_config: AgentToolConfig | None = None,
        overthink_tool_config: AgentToolConfig | None = None,
        reset_search_agent_config: AgentToolConfig | None = None,
        reset_edit_agent_config: AgentToolConfig | None = None,
        keep_id: str = "",
        skip_id: str = "",
        connect_fns: bool = False,
        get_call_paths: bool = False,
        find_task: bool = False
        ### Changes
    ):
        """Note: When initializing this class, make sure to add the hooks that are required by your actions.
        See `from_config` for an example.

        Args:
            hooks: If not specified, the default hooks will be used.
            num_workers: Number of parallel workers to use. Default is 1 (sequential execution).
            progress_bar: Whether to show a progress bar. Progress bar is never shown for human models.
                Progress bar is always shown for multi-worker runs.
            random_delay_multiplier: We will wait for a random amount of time between 0 and `random_delay_multiplier`
                times the number of workers at the start of each instance. This is to avoid any
                potential race conditions.
        """
        if self._model_id in ["human", "human_thought"] and num_workers > 1:
            msg = "Cannot run with human model in parallel"
            raise ValueError(msg)

        self.logger = get_logger("swea-run", emoji="🏃")
        add_file_handler(
            output_dir / "run_batch.log",
            id_="progress",
            filter=lambda name: "swea-run" in name or "config" in name,
        )
        self.instances = instances
        ### Changes
        self.agent_config = agent_config
        if agent_config is None and search_agent_config is not None and edit_agent_config is not None:
            self.logger.info("Using custom search agent and edit agent...")
            self.search_agent_config = search_agent_config
            self.edit_agent_config = edit_agent_config
            self.compress_tool_config = compress_tool_config
            self.solve_tool_config = solve_tool_config
            self.overthink_tool_config = overthink_tool_config
            self.reset_search_agent_config = reset_search_agent_config
            self.reset_edit_agent_config = reset_edit_agent_config
        ### Changes
        self.output_dir = output_dir
        self._raise_exceptions = raise_exceptions
        self._chooks = CombinedRunHooks()
        self._redo_existing = redo_existing
        self._num_workers = min(num_workers, len(instances))
        for hook in hooks or [SaveApplyPatchHook(show_success_message=False)]:
            self.add_hook(hook)
        self._progress_manager = RunBatchProgressManager(
            num_instances=len(instances), yaml_report_path=output_dir / "run_batch_exit_statuses.yaml"
        )
        self._show_progress_bar = progress_bar
        self._random_delay_multiplier = random_delay_multiplier
        ### Changes
        self._keep_id = keep_id.split(",")
        self._skip_id = skip_id.split(",")
        self._connect_fns = connect_fns
        self._get_call_paths = get_call_paths
        self._find_task = find_task
        ### Changes

    @property
    def _model_id(self) -> str:
        try:
            return self.agent_config.model.id  # type: ignore[attr-defined]
        except AttributeError:
            return "unknown"

    @classmethod
    def from_config(cls, config: RunBatchConfig | CustomRunBatchConfig) -> Self:
        load_environment_variables(config.env_var_path)
        config.set_default_output_dir()
        config.output_dir.mkdir(parents=True, exist_ok=True)
        (config.output_dir / "run_batch.config.yaml").write_text(yaml.dump(config.model_dump(), indent=2))
        logger = get_logger("run", emoji="🏃")
        logger.debug("Loading instances from %s", f"{config.instances!r}")
        instances = config.instances.get_instance_configs()
        logger.info("Loaded %d instances", len(instances))
        if not instances:
            msg = (
                "No instances to run. Here are a few things to check:\n"
                "- With huggingface data: Check that you have the right split (test or dev)\n"
                "- Check your filter does not exclude all instances (check the info log messages)"
            )
            raise ValueError(msg)
        logger.debug("The first instance is %s", f"{instances[0]!r}")
        ### Changes
        if isinstance(config, RunBatchConfig):
            rb = cls(
                instances=instances,
                agent_config=config.agent,
                output_dir=config.output_dir,
                raise_exceptions=config.raise_exceptions,
                redo_existing=config.redo_existing,
                num_workers=config.num_workers,
                progress_bar=config.progress_bar,
                random_delay_multiplier=config.random_delay_multiplier,
                ### Changes
                keep_id=config.keep_id,
                skip_id=config.skip_id,
                connect_fns=config.connect_fns,
                get_call_paths=config.get_call_paths,
                find_task=config.find_task,
                ### Changes
            )
        else:
            rb = cls(
                instances=instances,
                agent_config=None,
                search_agent_config=config.search_agent,
                edit_agent_config=config.edit_agent,
                compress_tool_config=config.compress_tool,
                solve_tool_config=config.solve_tool,
                overthink_tool_config=config.overthink_tool,
                reset_search_agent_config=config.reset_search_agent,
                reset_edit_agent_config=config.reset_edit_agent,
                output_dir=config.output_dir,
                raise_exceptions=config.raise_exceptions,
                redo_existing=config.redo_existing,
                num_workers=config.num_workers,
                progress_bar=config.progress_bar,
                random_delay_multiplier=config.random_delay_multiplier,
                ### Changes
                keep_id=config.keep_id,
                skip_id=config.skip_id,
                connect_fns=config.connect_fns, # From here down is unused for now
                get_call_paths=config.get_call_paths,
                find_task=config.find_task,
                ### Changes
            )
        ### Changes
        if isinstance(config.instances, SWEBenchInstances) and config.instances.evaluate:
            from sweagent.run.hooks.swe_bench_evaluate import SweBenchEvaluate

            rb.add_hook(
                SweBenchEvaluate(
                    output_dir=config.output_dir,
                    subset=config.instances.subset,
                    split=config.instances.split,
                    continuous_submission_every=30,
                )
            )
        return rb

    def add_hook(self, hook: RunHook) -> None:
        hook.on_init(run=self)
        self._chooks.add_hook(hook)

    def main(self) -> None:
        self.logger.info("Starting run. Find output files at %s", self.output_dir)
        self._chooks.on_start()

        if self._num_workers <= 1:
            self.main_single_worker()
        else:
            self.main_multi_worker()

        output_dirs = []
        for instance in self.instances:
            output_dirs.append(self.output_dir / instance.problem_statement.id)
        merge_predictions(output_dirs, self.output_dir / "preds.json")

        self._chooks.on_end()

    def main_single_worker(self) -> None:
        with ExitStack() as stack:
            # Conditionally add progress bar
            if self._model_id not in ["human", "human_thought"] and self._show_progress_bar:
                stack.enter_context(Live(self._progress_manager.render_group))
            for instance in self.instances:
                try:
                    self.run_instance(instance)
                except _BreakLoop:
                    self.logger.info("Stopping loop over instances")
                    break

    def main_multi_worker(self) -> None:
        add_logger_names_to_stream_handlers()
        # Set all stream handlers to WARNING and set everything where we want to have
        # more verbosity explicitly
        set_stream_handler_levels(logging.ERROR)
        self.logger.setLevel(logging.ERROR)  # type: ignore

        with Live(self._progress_manager.render_group):
            with ThreadPoolExecutor(max_workers=self._num_workers) as executor:
                futures = [executor.submit(self.run_instance, instance) for instance in self.instances]
                try:
                    for future in as_completed(futures):
                        future.result()
                except (KeyboardInterrupt, _BreakLoop):
                    msg = (
                        "Received keyboard interrupt, waiting for running instances "
                        "to finish, but cancelled everything else"
                    )
                    self.logger.info(msg)
                    executor.shutdown(wait=False, cancel_futures=True)
                finally:
                    self._progress_manager.print_report()

    def run_instance(self, instance: BatchInstance) -> None:
        self.logger.info("Running on instance %s", instance.problem_statement.id)
        register_thread_name(instance.problem_statement.id)
        self._add_instance_log_file_handlers(instance.problem_statement.id, multi_worker=self._num_workers > 1)
        # Let's add some randomness to avoid any potential race conditions or thundering herd
        if self._progress_manager.n_completed < self._num_workers:
            time.sleep(random.random() * self._random_delay_multiplier * (self._num_workers - 1))

        self._progress_manager.on_instance_start(instance.problem_statement.id)

        if self.should_skip(instance):
            self._progress_manager.on_instance_end(instance.problem_statement.id, exit_status="skipped")
            self._remove_instance_log_file_handlers(instance.problem_statement.id)
            return

        # Either catch and silence exception, or raise _BreakLoop to stop the loop
        # over the instances
        run_on_this = (self._skip_id[0] == "" or not any(id in instance.problem_statement.id for id in self._skip_id)) and \
                (self._keep_id[0] == "" or any(id in instance.problem_statement.id for id in self._keep_id))
        try:
            ### Changes
            if run_on_this:
                if self._get_call_paths:
                    result = self._run_instance_call_path(instance)
                elif self._connect_fns:
                    result = self._run_instance_connect(instance)
                elif self._find_task:
                    result = self._run_instance_find(instance)
                elif self.agent_config is None:
                    result = self._custom_run_instance(instance)
                else:
                    result = self._run_instance(instance)
            ### Changes
        except KeyboardInterrupt:
            raise _BreakLoop
        except (SystemExit, ModelConfigurationError, TotalCostLimitExceededError) as e:
            if self._raise_exceptions:
                raise
            self.logger.critical(f"❌ Exiting because {e.__class__.__name__} was called")
            raise _BreakLoop
        except Exception as e:
            self.logger.error(traceback.format_exc())
            self.logger.error(f"❌ Failed on {instance.problem_statement.id}: {e}")
            self._progress_manager.on_uncaught_exception(instance.problem_statement.id, e)
            if self._raise_exceptions:
                raise
        else:
            if self._get_call_paths or not run_on_this:
                self._progress_manager.on_instance_end(
                    instance.problem_statement.id, exit_status=None
                )
            else:
                self._progress_manager.on_instance_end(
                    instance.problem_statement.id, exit_status=result.info.get("exit_status", "unknown_exit")
                )        
      
        finally:
            self._progress_manager.update_exit_status_table()
            self._remove_instance_log_file_handlers(instance.problem_statement.id)

    ### Changes
    # We write a separate method for call paths because we need to download files from
    # the docker instance
    def _run_instance_call_path(self, instance: BatchInstance) -> AgentRunResult:
        """
        Custom function to extract call paths from instances.
        """
        output_dir = Path(self.output_dir) / instance.problem_statement.id
        output_dir.mkdir(parents=True, exist_ok=True)
        self.agent_config.name = f"{instance.problem_statement.id}"
        agent = get_agent_from_config(self.agent_config)
        single_run_replay_config = RunSingleConfig(
            agent=self.agent_config,
            problem_statement=instance.problem_statement,
            env=instance.env,
        )
        (output_dir / f"{instance.problem_statement.id}.config.yaml").write_text(
            yaml.dump(single_run_replay_config.model_dump(), indent=2)
        )
        agent.replay_config = single_run_replay_config  # type: ignore[attr-defined]
        agent.add_hook(SetStatusAgentHook(instance.problem_statement.id, self._progress_manager.update_instance_status))
        self._progress_manager.update_instance_status(instance.problem_statement.id, "Starting environment")
        instance.env.name = f"{instance.problem_statement.id}"
        env = SWEEnv.from_config(instance.env)
        env.add_hook(
            SetStatusEnvironmentHook(instance.problem_statement.id, self._progress_manager.update_instance_status)
        )
        env.deployment.add_hook(
            SetStatusDeploymentHook(instance.problem_statement.id, self._progress_manager.update_instance_status)
        )
        try:
            env.start()
            self._chooks.on_instance_start(index=0, env=env, problem_statement=instance.problem_statement)
            
            ### Changes
            import os
            # Files to run
            for filename in ["trace_calls.py", "parse_patch.py", "generate.py"]:
                with open(f"swe_bench_paths/baseline/{filename}", "r") as f:
                    content = f.read()
                    env.write_file(f"{filename}", content=content)
            # Bug patch and reproduction
            with open(f"swe_bench_paths/data/patch/{instance.problem_statement.id}.patch", "r") as f:
                content = f.read()
                env.write_file(f"bug.patch", content=content)
            with open(f"swe_bench_paths/data/reproduce/{instance.problem_statement.id}.py", "r") as f:
                content = f.read()
                env.write_file(f"reproduce.py", content=content)
            # Ensure that the reproduction script has been written here
            if content.strip() != "":
                env.communicate(f"python generate.py --f bug.patch --id {instance.problem_statement.id}", timeout=1200)
                if not os.path.isdir(f"{self.output_dir}/{instance.problem_statement.id}"):
                    os.mkdir(f"{self.output_dir}/{instance.problem_statement.id}")
                with open(f"{self.output_dir}/{instance.problem_statement.id}/reproduce.py", "w") as f:
                    reproduce_code = env.read_file("reproduce.py")
                    f.write(reproduce_code)
                with open(f"{self.output_dir}/{instance.problem_statement.id}/ground_truth.jsonl", "w") as f:
                    output = env.read_file("ground_truth.jsonl")
                    f.write(output)
                with open(f"{self.output_dir}/{instance.problem_statement.id}/results.jsonl", "w") as f:
                    results_output = env.read_file("results.jsonl")
                    f.write(results_output)
            else:
                self.logger.info("\tSkipping...")
                pass
            ### Changes
        except Exception:
            # The actual handling is happening in `run_instance`, but we need to make sure that
            # we log it to the agent specific logger as well
            agent.logger.error(traceback.format_exc())  # type: ignore[attr-defined]
            raise
        finally:
            env.close()

    def _run_instance_connect(self, instance: BatchInstance) -> AgentRunResult:
        output_dir = Path(self.output_dir) / instance.problem_statement.id
        output_dir.mkdir(parents=True, exist_ok=True)
        self.agent_config.name = f"{instance.problem_statement.id}"
        agent = get_agent_from_config(self.agent_config)
        single_run_replay_config = RunSingleConfig(
            agent=self.agent_config,
            problem_statement=instance.problem_statement,
            env=instance.env,
        )
        (output_dir / f"{instance.problem_statement.id}.config.yaml").write_text(
            yaml.dump(single_run_replay_config.model_dump(), indent=2)
        )
        agent.replay_config = single_run_replay_config  # type: ignore[attr-defined]
        agent.add_hook(SetStatusAgentHook(instance.problem_statement.id, self._progress_manager.update_instance_status))
        self._progress_manager.update_instance_status(instance.problem_statement.id, "Starting environment")
        instance.env.name = f"{instance.problem_statement.id}"
        env = SWEEnv.from_config(instance.env)
        env.add_hook(
            SetStatusEnvironmentHook(instance.problem_statement.id, self._progress_manager.update_instance_status)
        )
        env.deployment.add_hook(
            SetStatusDeploymentHook(instance.problem_statement.id, self._progress_manager.update_instance_status)
        )
        try:
            env.start()
            self._chooks.on_instance_start(index=0, env=env, problem_statement=instance.problem_statement)
            with open(f"swe_bench_paths/data/connect/{instance.problem_statement.id}.json", "r") as f:
                fn_pairs = json.load(f) # [{start:, end:}, ...]
            result = agent.run(
                problem_statement=instance.problem_statement,
                env=env,
                output_dir=output_dir,
                fn_pair=fn_pairs[0], # Take first one, with max length
            )
        except Exception:
            # The actual handling is happening in `run_instance`, but we need to make sure that
            # we log it to the agent specific logger as well
            agent.logger.error(traceback.format_exc())  # type: ignore[attr-defined]
            raise
        finally:
            env.close()
        save_predictions(self.output_dir, instance.problem_statement.id, result)
        self._chooks.on_instance_completed(result=result)
        return result

    def _run_instance_find(self, instance: BatchInstance) -> AgentRunResult:
        output_dir = Path(self.output_dir) / instance.problem_statement.id
        output_dir.mkdir(parents=True, exist_ok=True)
        self.agent_config.name = f"{instance.problem_statement.id}"
        agent = get_agent_from_config(self.agent_config)
        single_run_replay_config = RunSingleConfig(
            agent=self.agent_config,
            problem_statement=instance.problem_statement,
            env=instance.env,
        )
        (output_dir / f"{instance.problem_statement.id}.config.yaml").write_text(
            yaml.dump(single_run_replay_config.model_dump(), indent=2)
        )
        agent.replay_config = single_run_replay_config  # type: ignore[attr-defined]
        agent.add_hook(SetStatusAgentHook(instance.problem_statement.id, self._progress_manager.update_instance_status))
        self._progress_manager.update_instance_status(instance.problem_statement.id, "Starting environment")
        instance.env.name = f"{instance.problem_statement.id}"
        env = SWEEnv.from_config(instance.env)
        env.add_hook(
            SetStatusEnvironmentHook(instance.problem_statement.id, self._progress_manager.update_instance_status)
        )
        env.deployment.add_hook(
            SetStatusDeploymentHook(instance.problem_statement.id, self._progress_manager.update_instance_status)
        )
        try:
            env.start()
            self._chooks.on_instance_start(index=0, env=env, problem_statement=instance.problem_statement)
            extra_fields = instance.problem_statement.get_extra_fields()
            # env.communicate(f"git clone git@github.com:{extra_fields['repo_name']}.git && cd {extra_fields['repo_name'].split('/')[-1]}", timeout=1200)
            # env.communicate(f"git checkout {extra_fields['base_commit']} && cd ..", timeout=1200)
            metadata = {"working_dir": "/testbed"} # working_dir is loaded during tool install so need to have involved override
            
            result = agent.run(
                problem_statement=instance.problem_statement,
                env=env,
                output_dir=output_dir,
                metadata=metadata, # Take first one, with max length
            )
        except Exception:
            # The actual handling is happening in `run_instance`, but we need to make sure that
            # we log it to the agent specific logger as well
            agent.logger.error(traceback.format_exc())  # type: ignore[attr-defined]
            raise
        finally:
            env.close()
        save_predictions(self.output_dir, instance.problem_statement.id, result)
        self._chooks.on_instance_completed(result=result)
        return result

    def _initialize_agent(self, instance, agent_name, agent_config):
        agent_config.name = f"{agent_name}_{instance.problem_statement.id}"
        agent = get_agent_from_config(agent_config)
        replay_config = RunSingleConfig(
            agent=agent_config,
            problem_statement=instance.problem_statement,
            env=instance.env,
        )
        agent.replay_config = replay_config
        return agent
    
    def _initialize_tool(self, tool_config):
        tool = get_tool_from_config(tool_config)
        return tool
    
    def _process_search(self, history, trajectory):
        last_view = 0
        history = copy.deepcopy(history)
        for i, step in enumerate(history):
            # Add thinking tokens
            if step['role'] == 'assistant': # and '<think>' in step['content']:
                if "Qwen3" not in self.search_agent_config.model.name and "Qwen3" in self.edit_agent_config.model.name:
                    # Add in <think> tokens if Qwen3 is the editor but not the searcher
                    # content = step['content'].strip()
                    # content = "\n".join(["<think>", content, "</think>"])
                    # step['content'] = content
                    # step['thought'] = content
                    pass
                elif "Qwen3" in self.search_agent_config.model.name and "Qwen3" not in self.edit_agent_config.model.name:
                    # Remove <think> tokens if Qwen3 is the searcher but not editor
                    content = step['content'].strip()
                    if content.startswith("<think>\n"):
                        content = content[len("<think>\n"):]
                    if content.endswith("\n</think>"):
                        content = content[:-len("\n</think>"):]
                    step['content'] = content
                    step['thought'] = content
            # Track latest view
            if step['role'] == 'assistant' and 'str_replace_editor view' in step['action']:
                last_view = i
        # Return up to and including last view for clean transition, and then its output observation, so slice to +2
        t_history = history[:last_view+2]

        last_view = 0
        for i, step in enumerate(trajectory):
            if 'str_replace_editor view' in step['action']:
                last_view = i
        t_trajectory = trajectory[:last_view+1] # Trajectory steps do not differentiate action/observation so slice to +1
        return t_history, t_trajectory
    
    # def _preprocess_edit(self, history, trajectory):

    def _set_env_state(self, env, diff_path):
        repo_name = "/"
        if env.repo is not None:
            repo_name = f"/{env.repo.repo_name}"
        with open(diff_path, "r") as f:
            diff_content = f.read()
        env.write_file(f"/temp.diff", diff_content)
        env.execute_command("git apply /temp.diff", cwd=repo_name, check=True)
        env.execute_command("rm -f /temp.diff", check=True)

    def _custom_run_instance(self, instance: BatchInstance) -> AgentRunResult:
        output_dir = Path(self.output_dir) / instance.problem_statement.id
        output_dir.mkdir(parents=True, exist_ok=True)
        ### Agent Creation
        search_agent = self._initialize_agent(instance, "search", self.search_agent_config)
        search_agent.add_hook(SetStatusAgentHook(instance.problem_statement.id, self._progress_manager.update_instance_status))
        edit_agent = self._initialize_agent(instance, "edit", self.edit_agent_config)
        if self.compress_tool_config:
            compress_tool = self._initialize_tool(self.compress_tool_config)
        if self.solve_tool_config:
            solve_tool = self._initialize_tool(self.solve_tool_config)
        if self.overthink_tool_config:
            overthink_tool = self._initialize_tool(self.overthink_tool_config)
        if self.reset_search_agent_config:
            reset_search_agent = self._initialize_agent(instance, "reset_search", self.reset_search_agent_config)
        if self.reset_edit_agent_config:
            reset_edit_agent = self._initialize_agent(instance, "reset_edit", self.reset_edit_agent_config)
        ###
        self._progress_manager.update_instance_status(instance.problem_statement.id, "Starting environment")
        instance.env.name = f"{instance.problem_statement.id}"
        env = SWEEnv.from_config(instance.env)
        env.add_hook(
            SetStatusEnvironmentHook(instance.problem_statement.id, self._progress_manager.update_instance_status)
        )
        env.deployment.add_hook(
            SetStatusDeploymentHook(instance.problem_statement.id, self._progress_manager.update_instance_status)
        )
        try:
            env.start()
            self._chooks.on_instance_start(index=0, env=env, problem_statement=instance.problem_statement)
            ### Changes
            ## Search agent
            search_result = search_agent.run(
                problem_statement=instance.problem_statement,
                env=env,
                output_dir=output_dir,
            )
            search_agent_save = output_dir / "search_agent.traj"
            search_agent_save.write_text(json.dumps(search_agent.get_trajectory_data(), indent=2))
            if "litellm.APIError" in search_agent.get_trajectory_data()["trajectory"][0]["response"]:
                raise RuntimeError("LiteLLM error was not caught so we manually catch it...")

            search_results = self._process_search(search_result.agent_history, search_result.trajectory)
            # Manually set step count of next agent progress counter
            edit_status_hook = SetStatusAgentHook(instance.problem_statement.id, self._progress_manager.update_instance_status)
            edit_status_hook._i_step = len(search_results[1])
            edit_agent.add_hook(edit_status_hook)

            ## Edit agent
            env.hard_reset()
            # We technically only need to pass in the previous history but we also set the previous
            # trajectory so that the agent state is consistent
            tools = {}
            if self.compress_tool_config and self.compress_tool_config.use:
                tools["compress"] = compress_tool
            if self.solve_tool_config and self.solve_tool_config.use:
                tools["solve"] = solve_tool
            if self.overthink_tool_config and self.overthink_tool_config.use:
                tools["overthink"] = overthink_tool
            # print(tools)
            edit_agent.model.stats += search_agent.model.stats # Approximation because we truncate the search trajectory
            # self._set_env_state(env, os.path.join(output_dir, "edit.diff"))
            result = edit_agent.run(
                problem_statement=instance.problem_statement,
                env=env,
                output_dir=output_dir,
                prev_history=search_results[0],
                prev_trajectory=search_results[1],
                tools=tools,
                compress_handle="retry",
            )
            edit_agent_save = output_dir / "edit_agent.traj"
            edit_agent_save.write_text(json.dumps(edit_agent.get_trajectory_data(), indent=2))

            if self.reset_search_agent_config and self.reset_edit_agent_config:
                diff_path = os.path.join(output_dir, "edit.diff")
                if os.path.exists(diff_path):
                    env.hard_reset()
                    reset_search_agent.add_hook(SetStatusAgentHook(instance.problem_statement.id, self._progress_manager.update_instance_status))
                    with open(os.path.join(output_dir, "compress.txt"), "r") as f:
                        summary = f.read()
                    self._set_env_state(env, diff_path)
                    search_result = reset_search_agent.run(
                        problem_statement=instance.problem_statement,
                        env=env, # TODO: Add the extra env var
                        output_dir=output_dir,
                        metadata={"summary": summary}
                    )
                    result_search_agent_save = output_dir / "reset_search_agent.traj"
                    result_search_agent_save.write_text(json.dumps(reset_search_agent.get_trajectory_data(), indent=2))
                    if "litellm.APIError" in search_agent.get_trajectory_data()["trajectory"][0]["response"]:
                        raise RuntimeError("LiteLLM error was not caught so we manually catch it...")

                    search_results = self._process_search(search_result.agent_history, search_result.trajectory)
                    # Manually set step count of next agent progress counter
                    edit_status_hook = SetStatusAgentHook(instance.problem_statement.id, self._progress_manager.update_instance_status)
                    edit_status_hook._i_step = len(search_results[1])
                    reset_edit_agent.add_hook(edit_status_hook)

                    ## Edit agent
                    env.hard_reset()
                    # We technically only need to pass in the previous history but we also set the previous
                    # trajectory so that the agent state is consistent
                    tools = {}
                    if self.compress_tool_config and self.compress_tool_config.use:
                        tools["compress"] = compress_tool
                    if self.solve_tool_config and self.solve_tool_config.use:
                        tools["solve"] = solve_tool
                    if self.overthink_tool_config and self.overthink_tool_config.use:
                        tools["overthink"] = overthink_tool
                    # print(tools)
                    reset_edit_agent.model.stats += reset_search_agent.model.stats # Approximation because we truncate the search trajectory
                    self._set_env_state(env, diff_path)
                    result = reset_edit_agent.run(
                        problem_statement=instance.problem_statement,
                        env=env,
                        output_dir=output_dir,
                        prev_history=search_results[0],
                        prev_trajectory=search_results[1],
                        tools=tools,
                    )
                    edit_agent_save = output_dir / "reset_edit_agent.traj"
                    edit_agent_save.write_text(json.dumps(reset_edit_agent.get_trajectory_data(), indent=2))
            ### Changes
        except Exception:
            # The actual handling is happening in `run_instance`, but we need to make sure that
            # we log it to the agent specific logger as well
            search_agent.logger.error(traceback.format_exc())  # type: ignore[attr-defined]
            edit_agent.logger.error(traceback.format_exc())
            raise
        finally:
            env.close()
        save_predictions(self.output_dir, instance.problem_statement.id, result)
        self._chooks.on_instance_completed(result=result)
        return result

    ### Changes
    # Process ground truth files into a promptable format
    def _create_relevant_fn_hint(self, relevant_fns):
        hint = ""
        for filename in relevant_fns:
            sorted_lines = sorted(relevant_fns[filename], key=lambda lr: lr[0])
            if filename.startswith("/testbed/"):
                filename = filename[len("/testbed/"):]
            hint += f"{filename}:\n"
            for linerange in sorted_lines:
                hint += f"- Lines {linerange[0]}-{linerange[1]}\n"
        return hint.strip()
    
    def _create_relevant_call_hint(self, call_paths):
        hint = ""
        for call_path in call_paths:
            call_path = list(call_path)
            for i, call in enumerate(call_path):
                call = "::".join([call.split("::")[0]] + [call.split("::")[2]])
                call_path[i] = call[len("/testbed/"):] if call.startswith("/testbed/") else call
            hint += f"{' -> '.join(call_path)}\n"
        return hint.strip()
    ### Changes

    def _run_instance(self, instance: BatchInstance) -> AgentRunResult:
        output_dir = Path(self.output_dir) / instance.problem_statement.id
        output_dir.mkdir(parents=True, exist_ok=True)
        self.agent_config.name = f"{instance.problem_statement.id}"
        agent = get_agent_from_config(self.agent_config)
        single_run_replay_config = RunSingleConfig(
            agent=self.agent_config,
            problem_statement=instance.problem_statement,
            env=instance.env,
        )
        (output_dir / f"{instance.problem_statement.id}.config.yaml").write_text(
            yaml.dump(single_run_replay_config.model_dump(), indent=2)
        )
        agent.replay_config = single_run_replay_config  # type: ignore[attr-defined]
        agent.add_hook(SetStatusAgentHook(instance.problem_statement.id, self._progress_manager.update_instance_status))
        self._progress_manager.update_instance_status(instance.problem_statement.id, "Starting environment")
        instance.env.name = f"{instance.problem_statement.id}"
        env = SWEEnv.from_config(instance.env)
        env.add_hook(
            SetStatusEnvironmentHook(instance.problem_statement.id, self._progress_manager.update_instance_status)
        )
        env.deployment.add_hook(
            SetStatusDeploymentHook(instance.problem_statement.id, self._progress_manager.update_instance_status)
        )
        try:
            env.start()
            self._chooks.on_instance_start(index=0, env=env, problem_statement=instance.problem_statement)
            ### Changes
            result = agent.run(
                problem_statement=instance.problem_statement,
                env=env,
                output_dir=output_dir
            )
            ### Changes
        except Exception:
            # The actual handling is happening in `run_instance`, but we need to make sure that
            # we log it to the agent specific logger as well
            agent.logger.error(traceback.format_exc())  # type: ignore[attr-defined]
            raise
        finally:
            env.close()
        save_predictions(self.output_dir, instance.problem_statement.id, result)
        self._chooks.on_instance_completed(result=result)
        return result

    def should_skip(self, instance: BatchInstance) -> bool:
        """Check if we should skip this instance"""
        if self._redo_existing:
            return False

        # Check if there's an existing trajectory for this instance
        log_path = self.output_dir / instance.problem_statement.id / (instance.problem_statement.id + ".traj")
        if not log_path.exists():
            return False

        content = log_path.read_text()
        if not content.strip():
            self.logger.warning("Found empty trajectory: %s. Removing.", log_path)
            log_path.unlink()
            return False

        data = json.loads(content)
        # If the trajectory has no exit status, it's incomplete and we will redo it
        exit_status = data["info"].get("exit_status", None)
        if exit_status == "early_exit" or exit_status is None:
            self.logger.warning(f"Found existing trajectory with no exit status: {log_path}. Removing.")
            log_path.unlink()
            return False
        
        if "exit_error" in exit_status:
            self.logger.warning(f"Found existing trajectory with exit error: {log_path}. Removing.")
            log_path.unlink()
            return False
        
        search_agent_path = self.output_dir / instance.problem_statement.id / "search_agent.traj"
        edit_agent_path = self.output_dir / instance.problem_statement.id / "edit_agent.traj"
        if search_agent_path.exists() and not edit_agent_path.exists():
            self.logger.warning("Found search but no edit")
            return False

        self.logger.info(f"⏭️ Skipping existing trajectory: {log_path}")
        return True

    def _add_instance_log_file_handlers(self, instance_id: str, multi_worker: bool = False) -> None:
        filename_template = f"{instance_id}.{{level}}.log"
        for level in ["trace", "debug", "info"]:
            filter = instance_id if multi_worker else ""
            add_file_handler(
                self.output_dir / instance_id / filename_template.format(level=level),
                filter=filter,
                level=level,
                id_=f"{instance_id}-{level}",
            )

    def _remove_instance_log_file_handlers(self, instance_id: str) -> None:
        for level in ["trace", "debug", "info"]:
            remove_file_handler(f"{instance_id}-{level}")


def run_from_config(config: RunBatchConfig):
    RunBatch.from_config(config).main()

def run_from_cli(args: list[str] | None = None):
    if args is None:
        args = sys.argv[1:]
    ### Changes
    assert __doc__ is not None
    help_text = (  # type: ignore
        __doc__ + "\n[cyan][bold]=== ALL THE OPTIONS ===[/bold][/cyan]\n\n" + ConfigHelper().get_help(RunBatchConfig)
    )
    if args[0] == "custom":
        args = args[1:]
        run_from_config(BasicCLI(CustomRunBatchConfig, help_text=help_text).get_config(args))
    else:
        run_from_config(BasicCLI(RunBatchConfig, help_text=help_text).get_config(args))  # type: ignore
    ### Changes

if __name__ == "__main__":
    run_from_cli()
