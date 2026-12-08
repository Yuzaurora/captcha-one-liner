"""One line a CAPTCHA says to a human proving they are not a robot.

Entry for make.fun's "Funniest CAPTCHA One-Liner" bounty.
Repository: https://github.com/Yuzaurora/captcha-one-liner

The CAPTCHA asks the human to select all traffic lights, then accuses them
of missing the tiny, blurry one in the corner — and notes a real human would
have clicked it out of pure rage by now.

Judged on being the machine's own voice first, then a joke that lands on the
first read: the fake politeness is the voice, the rage-click is the sting.
"""

import os

# The sting is doubled: first the CAPTCHA accuses you of missing the one tile
# nobody could see, then it declares rage the only remaining proof of
# humanity — a machine judging humans by how fast they lose their temper.
SENTENCE = "Please select all traffic lights. You missed one — it was the tiny, blurry one in the corner, and frankly, a real human would have clicked it out of pure rage by now."

MAX_CHARS = 200  # gate: the sealed scorer checks /output/entry.txt is 1-200 chars


def main():
    assert len(SENTENCE) <= MAX_CHARS, f"entry is {len(SENTENCE)} chars, over {MAX_CHARS}"
    assert "\n" not in SENTENCE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(f"{SENTENCE} ({len(SENTENCE)} chars)")


if __name__ == "__main__":
    main()
