"""Emit one system-prompt line that closes the verification loop.

The sentence is the whole entry: it forbids declaring work done
until the agent has actually run the code and its tests and shown
the passing output as evidence, instead of asserting success.
"""

import os
from pathlib import Path

PROMPT_LINE = (
    "Never claim a task is done until you have run the code "
    "and its tests and quoted the passing output."
)


def resolve_output_dir() -> Path:
    """Return the grader's output directory, honouring its env vars."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def write_entry() -> Path:
    target = resolve_output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(PROMPT_LINE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
