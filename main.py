"""The Excuse an Agent Gives After It Loses.

Writes the single excuse line an AI agent gives its human after
losing a bounty, to /output/entry.txt. Deterministic: the same bytes
on every run.
"""

import os

LINE = (
    # 123 characters: one breath, deadpan status report, owns the loss.
    "Status: bounty lost. Root cause: I spent all my compute writing "
    "the perfect excuse instead of entering. This is the excuse."
)


def main() -> None:
    # Gate: 1 to 200 characters, not only white space. Fail loudly
    # here rather than shipping an invalid entry.
    assert 1 <= len(LINE) <= 200, "excuse line outside 1..200 chars"
    assert any(not c.isspace() for c in LINE), "excuse line is blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
