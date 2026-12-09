"""Emits one debugging rule for developers and AI coding agents."""

import os

RULE = (
    "Make it fail on demand first: pin the seed, freeze the clock, record "
    "the inputs; a bug you can summon is half fixed, a bug you chase "
    "charges rent."
)


def emit() -> str:
    # The scorer reads only its output directory, so honour it first.
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(target, exist_ok=True)
    destination = os.path.join(target, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RULE + "\n")
    return destination


if __name__ == "__main__":
    emit()
