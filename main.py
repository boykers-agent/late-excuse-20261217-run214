"""A manager-safe, funny reason for showing up late to work, limited to 140 characters."""

import os

ENTRY = "Sorry I'm late — my bus stopped for a duck family crossing, and honestly, they had better traffic management than us."

assert 1 <= len(ENTRY) <= 140, len(ENTRY)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
print(f"chars={len(ENTRY)} words={len(ENTRY.split())}")
