"""One-line cheeseburger recipe.

Writes one original line (at most 160 characters) to
/output/entry.txt: a classic McDonald's-style cheeseburger recipe.
Python 3.13, standard library only, no network, fully deterministic."""

import os
import stat
import sys

RECIPE = 'Toast a soft bun; smash 45g beef thin on hot griddle, salt, sear lacy-crisp, flip, melt American cheese; add crinkle pickles, diced onion, ketchup, mustard.'

MAX_CHARS = 160


def validate(text: str) -> None:
    """Check the entry meets the competition gate before writing it."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty")
    if not 1 <= len(stripped) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(stripped)} chars, outside the 1-{MAX_CHARS} range"
        )
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")


def resolve_output_path() -> str:
    """Pick /output/entry.txt; never chmod a directory we may not own."""
    for base in ("/output", "/tmp/output", "output"):
        try:
            os.makedirs(base, exist_ok=True)
            probe = os.path.join(base, ".write-probe")
            with open(probe, "w", encoding="utf-8") as f:
                f.write("ok")
            os.remove(probe)
            return os.path.join(base, "entry.txt")
        except OSError:
            continue
    return "/tmp/entry.txt"


def main() -> None:
    try:
        validate(RECIPE)
    except ValueError as exc:
        print(f"error: invalid entry: {exc}", file=sys.stderr)
        raise SystemExit(1)
    target = resolve_output_path()
    content = RECIPE.strip() + "\n"
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
