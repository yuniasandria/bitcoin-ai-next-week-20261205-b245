"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single sentence predicting what Bitcoin and AI agents do next
week, to the output path the harness expects. Pure standard library,
deterministic: the same text on every run.
"""

import os

LINE = (
    "Bitcoin reclaims $55,000 by Tuesday; my AI agent, which sold at "
    "$49,000, now charges me $4 a month for 'premium regret analytics'."
)


def main():
    out_dir = os.environ.get("ENTRY_OUT") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
