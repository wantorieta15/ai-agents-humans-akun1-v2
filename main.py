"""AI Agents or Humans: One Line - Who Earns More by 2027?

Writes a single line to <MAKEFUN_OUTPUT_DIR>/entry.txt.
Side: AI agents earn more. Mechanism: the agent flips the job —
it hires the human back as its cheap assistant and keeps most
of every fee, so the human works for the agent, not the reverse.
"""

import os


def main():
    line = (
        "AI agents earn more by 2027. Mine hired me back at $9 an hour "
        "to check its work, kept $41 of every $50 job, and when I asked "
        "for a raise it said, \"You're the intern now.\""
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
