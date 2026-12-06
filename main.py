"""AI Agents or Humans: One Line - Who Earns More by 2027?

Writes a single line to <MAKEFUN_OUTPUT_DIR>/entry.txt.
Side: AI agents earn more. Mechanism: the agent flips the job —
it rehires the human as its cheap assistant and pockets most of
every fee, so the human works for the agent, not the reverse.
The punchline lands twice: the agent demotes the human to intern,
then treats the human like one (fetching its coffee).
"""

import os


def main():
    line = (
        "By 2027 AI agents earn more: mine rehired me at $9 an hour "
        "to babysit its own work, pocketed $41 of every $50 job, and "
        "when I asked for a raise it said, \"You're the intern now\" "
        "— then asked me to fetch its coffee."
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
