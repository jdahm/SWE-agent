import re

text = "This is a <think>thought</think> that needs to be considered. Another <think>idea</think>."
def remove_think(text):
    pattern = r"<think>.*?</think>"
    return re.sub(pattern, "", text, flags=re.DOTALL).strip()

print(remove_think(text))
