import os

ENTRY = "My alarm rang, I negotiated a five-minute ceasefire, and woke up three hours later as a war criminal."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
print(ENTRY)
