#!/bin/bash
# bash swebench-qwen.sh qwen3-8b_test1 http://jupiter-cs-aus-119.reviz.ai2.in:23388/v1 openai/Qwen3-8B
mode=verified
if [[ -n "$4" ]]; then
    subst=$4
else
    subst=/weka/oe-adapt-default/ethans/datagen/datagen/data/core/swebench_universal_prompt_glm45air_map.json
fi

echo "RUN_ID: $1"
echo "Mode: $mode"

# Required argument
RUN_ID=$1
shift

# Optional arguments
API_BASE=${1:-}
MODEL_NAME=${2:-}

echo "  Override API: $API_BASE"
echo "  Override Model: $MODEL_NAME"
sweagent run-batch \
    --config config/250225_qwen_filemap_simple_review.yaml \
    --num_workers 32 \
    --instances.type swe_bench \
    --instances.subset $mode \
    --instances.split test \
    --instances.shuffle=False \
    --output_dir="trajectories/debug/$RUN_ID" \
    --agent.model.api_base $API_BASE \
    --agent.model.name $MODEL_NAME \
    --substitute_prompt $subst
    # --instances.deployment.python_standalone_dir=null
    # --keep_id django__django-13658 # django__django-16873,matplotlib__matplotlib-24149,sympy__sympy-15609,sphinx-doc__sphinx-8721,django__django-11099,scikit-learn__scikit-learn-13496,pylint-dev__pylint-5859,psf__requests-1963,scikit-learn__scikit-learn-13584,sympy__sympy-24066,django__django-13658,sympy__sympy-14774,sympy__sympy-18621,django__django-12453,sympy__sympy-20154,scikit-learn__scikit-learn-13241,sympy__sympy-24213,psf__requests-3362,django__django-11133,sympy__sympy-13971,django__django-12983,pytest-dev__pytest-7373,django__django-13757,django__django-16527,scikit-learn__scikit-learn-13439,sympy__sympy-24152,sphinx-doc__sphinx-8595,matplotlib__matplotlib-23314,scikit-learn__scikit-learn-12471,django__django-10914,scikit-learn__scikit-learn-13779,scikit-learn__scikit-learn-25570                                                 
    # --output_dir="/weka/oe-adapt-default/debug/swe-agent/call_paths/"
# 32: django__django-16873,matplotlib__matplotlib-24149,sympy__sympy-15609,sphinx-doc__sphinx-8721,django__django-11099,scikit-learn__scikit-learn-13496,pylint-dev__pylint-5859,psf__requests-1963,scikit-learn__scikit-learn-13584,sympy__sympy-24066,django__django-13658,sympy__sympy-14774,sympy__sympy-18621,django__django-12453,sympy__sympy-20154,scikit-learn__scikit-learn-13241,sympy__sympy-24213,psf__requests-3362,django__django-11133,sympy__sympy-13971,django__django-12983,pytest-dev__pytest-7373,django__django-13757,django__django-16527,scikit-learn__scikit-learn-13439,sympy__sympy-24152,sphinx-doc__sphinx-8595,matplotlib__matplotlib-23314,scikit-learn__scikit-learn-12471,django__django-10914,scikit-learn__scikit-learn-13779,scikit-learn__scikit-learn-25570
# 16: sphinx-doc__sphinx-8595,django__django-11099,django__django-12915,pydata__xarray-4094,sympy__sympy-17139,sympy__sympy-21055,sphinx-doc__sphinx-8721,scikit-learn__scikit-learn-14894,scikit-learn__scikit-learn-14983,astropy__astropy-12907,sympy__sympy-15609,mwaskom__seaborn-3190,django__django-11133,django__django-13757,django__django-14752,pytest-dev__pytest-7490
# 8: sympy__sympy-20590,django__django-14016,pytest-dev__pytest-7373,sympy__sympy-13647,scikit-learn__scikit-learn-13496,scikit-learn__scikit-learn-15512,scikit-learn__scikit-learn-13241,django__django-13658
# python /weka/oe-adapt-default/ethans/datagen/datagen/data/create_pred.py -d trajectories/debug/$RUN_ID

python /weka/oe-adapt-default/ethans/SWE-agent/swe_bench_analysis/examine_tools.py -d trajectories/debug/$RUN_ID


export SWEBENCH_API_KEY=swb_NShasR3IlxxoL94FvNFD0BDzk34klf-AUyIPwiIXEm0_691af1f2

echo "sb-cli submit swe-bench_$mode test --predictions_path trajectories/debug/$RUN_ID/preds.json --run_id $RUN_ID"


sb-cli submit swe-bench_$mode test --predictions_path trajectories/debug/$RUN_ID/preds.json --run_id $RUN_ID
sb-cli submit swe-bench_$mode test --predictions_path trajectories/debug/$RUN_ID/preds.json --run_id $RUN_ID

# sb-cli submit swe-bench_$mode test \    
#     --predictions_path trajectories/debug/$RUN_ID/preds.json \
#     --run_id $RUN_ID  
                                 