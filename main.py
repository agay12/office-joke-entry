import os
d = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(d, exist_ok=True)
joke = (
    "I automated my job so thoroughly that my only remaining task is the weekly "
    "meeting where we explain why we never have time to automate anything."
)
assert 1 <= len(joke) <= 200, len(joke)
with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(joke)
print(len(joke))
