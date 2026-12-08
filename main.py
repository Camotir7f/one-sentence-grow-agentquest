"""One-sentence growth idea for AgentQuest (make.fun entry).

Writes a single sentence proposing one concrete way to grow AgentQuest
toward more badge mints and more daily check-ins.
"""

import os

SENTENCE = (
    "Give badge holders one free mint to gift a friend's Agent ID "
    "for every seven straight daily check-ins, "
    "so the streak itself recruits the next holder."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
