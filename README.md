# How To
## Configs
```configs/``` contains prompt templates. Every agent gets its own config defining a:
- system_template: system prompt
- instance_template: prompt describing bug/task
- next_step_template: prompt template for each step in the multiturn
- tools: tools available from ```tools```
- model: local or api model

## Running

### Launch Server:

### End-to-End:
- ```bash SWE-agent/swebench-anthropic.sh``` will automatically select Claude 3.7 and run on SWE-Bench Lite
- ```bash SWE-agent/swebench-anthropic.sh <model_name>``` will automatically select a closed-source <model_name> and run on SWE-Bench Lite
- ```bash SWE-agent/swebench-qwen.sh <RUN_NAME> <MODEL_URL> <MODEL_NAME>``` will run a local model end-to-end. MODEL_URL should be openai compatible, and MODEL_NAME should be prefixed with "openai/".

Change ```instances.subset``` and ```sb-cli submit``` to run on verified.

### Modularized:
**With tools:**
```bash SWE-agent/swebench-custom-open-tools.sh <SCRIPT_NAME> <RUN_NAME> <SEARCH_MODEL_URL> <SEARCH_MODEL_NAME> <EDIT_MODEL_URL> <EDIT_MODEL_NAME>```

**No tools:**
```bash SWE-agent/swebench-custom-open.sh <SCRIPT_NAME> <RUN_NAME> <SEARCH_MODEL_URL> <SEARCH_MODEL_NAME> <EDIT_MODEL_URL> <EDIT_MODEL_NAME>```

### Submit Script (Beaker Only):
Before running this, make sure to do the following in ```server_start_cluster.yaml```:
1. Change ```cd /weka/oe-adapt-default/ethans/llm-weights``` to ```cd <your weights folder>```
2. Run ```cp /weka/oe-adapt-default/ethans/llm-weights/set_config.py <your weights folder>``` 

I created this to make scheduling and running on Beaker a lot easier. This works best with running local models in the end-to-end and modularized scripts.

**Modularized**: ```bash SWE-agent/submit.sh <SCRIPT_NAME> <RUN_NAME> <SEARCH_MODEL_NAME> <SEARCH_MODEL_SEED> <EDIT_MODEL_NAME>```
This automatically:
1. Launches vLLM servers for the desired models, assuming the model names appear as directories inside the weights folder. To update what folder is used as the weights folder, modify ```server_start_yaml.py```.
2. Waits until the models are 1) running and 2) can be queried.
3. Automatically grabs the hostnames and ports of the models and runs the script using them.
   
Example: ```bash submit.sh swebench-custom-open.sh test8blora_run1 Qwen3.2-8B-nothink 70 Qwen3-8B-lora-reason-search15-half```

**End-to-End**: ```bash SWE-agent/submit.sh <SCRIPT_NAME> <RUN_NAME> <MODEL_NAME> <MODEL_SEED>```

Example: ```bash submit.sh swebench-qwen.sh testqwen Qwen3-8B 70```

### Other things that can be changed:
- GPU counts can be changed in ```submit.sh``` or ```vllm_server.sh``` (vllm_server.sh is run by submit.sh). ```submit.sh``` saves a JSON file that is used to run experiments, and one parameter in that JSON file is the GPU count to schedule for the model.
- Scripts like ```swebench-anthropic.sh``` save trajectory data in a trajectory folder. This is used for evaluation later and resuming if a run is stopped. It is set to ```trajectories/ethans/``` right now but can be just changed to whatever works best.
- Scripts like ```swebench-anthropic.sh``` and ```swebench-custom-open-tools.sh``` will run ```sb-cli submit``` twice since the first submission often times out. Afterwards, the scripts finish with a ```bash traj_runner.sh``` that just converts trajectory data into formatted .md files, but this can be deleted if not needed.

<p align="center">
  <a href="https://swe-agent.com/latest/">
    <img src="assets/swe-agent-banner.png" alt="swe-agent.com" style="height: 12em" />
  </a>
</p>

<p align="center">
  <a href="https://swe-agent.com/latest/"><strong>Documentation</strong></a>&nbsp; | &nbsp;
  <a href="https://discord.gg/AVEFbBn2rH"><strong>Discord</strong></a>&nbsp; | &nbsp;
  <a href="https://arxiv.org/abs/2405.15793"><strong>Paper</strong></a>
</p>


SWE-agent lets your language model of choice (e.g. GPT-4o or Claude Sonnet 3.5) autonomously use tools to:

* [fix issues in real GitHub repositories](https://swe-agent.com/latest/usage/hello_world),
* perform tasks on the web,
* find cybersecurity vulnerabilities (by solving Capture The Flag challenges), or
* [any custom task](https://swe-agent.com/latest/usage/coding_challenges).

It does so by using configurable [agent-computer interfaces](https://arxiv.org/abs/2405.15793) (ACIs) to interact with isolated computer environments.

SWE-agent is built and maintained by researchers from Princeton University and Stanford University.

## 📣 News

* Feb 28: [SWE-agent 1.0 + Claude 3.7 is SoTA on SWE-Bench full](https://x.com/KLieret/status/1895487966409298067)
* Feb 25: [SWE-agent 1.0 + Claude 3.7 is SoTA on SWE-bench verified](https://x.com/KLieret/status/1894408819670733158)
* Feb 13: [Releasing SWE-agent 1.0: SoTA on SWE-bench light & tons of new features](https://x.com/KLieret/status/1890048205448220849)
* Dec 7: [An interview with the SWE-agent & SWE-bench team](https://www.youtube.com/watch?v=fcr8WzeEXyk)

## 🚀 Get started!

👉 Try SWE-agent in your browser: [![Open in GitHub Codespaces](https://img.shields.io/badge/Open_in_GitHub_Codespaces-gray?logo=github)](https://codespaces.new/SWE-agent/SWE-agent) ([more information](https://swe-agent.com/latest/installation/codespaces/))

Read our [documentation][docs] to learn more:

* [Installation](https://swe-agent.com/latest/installation/)
* [Command line usage](https://swe-agent.com/latest/usage/cl_tutorial/)
* [Benchmarking on SWE-bench](https://swe-agent.com/latest/usage/batch_mode/)
* [Frequently Asked Questions](https://swe-agent.com/latest/faq/)

[docs]: https://swe-agent.com

## SWE-agent for offensive cybersecurity (EnIGMA) <a name="enigma"></a>

<img src="https://github.com/user-attachments/assets/84599168-11a7-4776-8a49-33dbf0758bb2" height="80px"></img>

[SWE-agent: EnIGMA][enigma] is a mode for solving offensive cybersecurity (capture the flag) challenges.
EnIGMA achieves state-of-the-art results on multiple cybersecurity benchmarks (see [leaderboard](https://enigma-agent.com/#results)).
The EnIGMA project introduced multiple features that are available in all modes of SWE-agent, such as the [debugger and server connection tools](https://swe-agent.com/0.7/background/iat/) and a [summarizer](https://swe-agent.com/0.7/config/summarizers/) to handle long outputs. Please use [SWE-agent 0.7](https://github.com/SWE-agent/SWE-agent/tree/v0.7) while we update EnIGMA for 1.0.

[enigma]: https://enigma-agent.com
[SWE-bench]: https://github.com/SWE-bench/SWE-bench
[nyu-ctf]: https://arxiv.org/abs/2406.05590

## About
SWE-agent is an academic project started at Princeton University by John Yang*, Carlos E. Jimenez*, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, and Ofir Press.
Contact person: [John Yang](https://john-b-yang.github.io/), [Carlos E. Jimenez](http://www.carlosejimenez.com/), and [Kilian Lieret](https://www.lieret.net/) (Email: johnby@stanford.edu, carlosej@princeton.edu, kl5675@princeton.edu).

## Contributions <a name="contributions"></a>

- If you'd like to ask questions, learn about upcoming features, and participate in future development, join our [Discord community](https://discord.gg/AVEFbBn2rH)!
- If you'd like to contribute to the codebase, we welcome [issues](https://github.com/SWE-agent/SWE-agent/issues) and [pull requests](https://github.com/SWE-agent/SWE-agent/pulls)!

## Citation <a name="citation"></a>

If you found this work helpful, please consider citing it using the following:
```bibtex
@inproceedings{yang2024sweagent,
  title={{SWE}-agent: Agent-Computer Interfaces Enable Automated Software Engineering},
  author={John Yang and Carlos E Jimenez and Alexander Wettig and Kilian Lieret and Shunyu Yao and Karthik R Narasimhan and Ofir Press},
  booktitle={The Thirty-eighth Annual Conference on Neural Information Processing Systems},
  year={2024},
  url={https://arxiv.org/abs/2405.15793}
}
```

If you used the summarizer, interactive commands or the offensive cybersecurity capabilities in SWE-agent, please also consider citing:
```bibtex
@misc{abramovich2024enigmaenhancedinteractivegenerative,
      title={EnIGMA: Enhanced Interactive Generative Model Agent for CTF Challenges},
      author={Talor Abramovich and Meet Udeshi and Minghao Shao and Kilian Lieret and Haoran Xi and Kimberly Milner and Sofija Jancheska and John Yang and Carlos E. Jimenez and Farshad Khorrami and Prashanth Krishnamurthy and Brendan Dolan-Gavitt and Muhammad Shafique and Karthik Narasimhan and Ramesh Karri and Ofir Press},
      year={2024},
      eprint={2409.16165},
      archivePrefix={arXiv},
      primaryClass={cs.AI},
      url={https://arxiv.org/abs/2409.16165},
}
```

## 🪪 License <a name="license"></a>
MIT. Check `LICENSE`.

<div align="center">

[![Pytest](https://github.com/SWE-agent/SWE-agent/actions/workflows/pytest.yaml/badge.svg)](https://github.com/SWE-agent/SWE-agent/actions/workflows/pytest.yaml)
[![build-docs](https://github.com/SWE-agent/SWE-agent/actions/workflows/build-docs.yaml/badge.svg)](https://github.com/SWE-agent/SWE-agent/actions/workflows/build-docs.yaml)
[![codecov](https://codecov.io/gh/SWE-agent/SWE-agent/graph/badge.svg?token=18XAVDK365)](https://codecov.io/gh/SWE-agent/SWE-agent)
[![pre-commit.ci status](https://results.pre-commit.ci/badge/github/SWE-agent/SWE-agent/main.svg)](https://results.pre-commit.ci/latest/github/SWE-agent/SWE-agent/main)
[![Markdown links](https://github.com/SWE-agent/SWE-agent/actions/workflows/check-links.yaml/badge.svg)](https://github.com/SWE-agent/SWE-agent/actions/workflows/check-links.yaml)

</div>
