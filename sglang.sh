# pyenv shell miniconda3-3.9-24.1.2-0/envs/swea-sglang
python3 -m sglang.launch_server \
  --model-path ../llm-weights/GLM-4.5-Air \
  --tp-size 8 \
  --tool-call-parser glm45  \
  --mem-fraction-static 0.9 \
  --disable-shared-experts-fusion \
  --served-model-name glm-4.5-air \
  --host 0.0.0.0 \
  --port 8000