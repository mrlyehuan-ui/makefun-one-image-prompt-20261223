import os
PROMPT = "[subject] beside a small red umbrella, golden-hour light, cinematic, ultra-detailed"
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(PROMPT + "\n")
