"""One cheeseburger, one line, one file.

The whole point of this entry is compression: a complete, cookable
cheeseburger method squeezed into a single line of at most 160
characters.  Reading the line left to right is reading the cook in
order -- bun toasted first so it is ready, a thin smashed patty for
those lacy crisp edges, cheese melted on the flip, then the pickles,
onion, ketchup and mustard that make it taste like the classic.

This script's job is deliberately boring:

* hold that one line as a fixed literal, exactly as submitted;
* refuse to write anything if the line is empty, over the character
  limit, or somehow contains a line break;
* otherwise write it, plus one trailing newline, to
  /output/entry.txt, falling back to a few other folders if /output
  is not writable;
* produce identical bytes on every run -- no clock, no randomness,
  no network access of any kind.

Runtime notes: Python 3.13, standard library only.  Run it with
``python3 main.py`` and then look at the file it wrote.
"""

import os
import sys

# The recipe itself, word for word.  Every clause earns its place:
# the weight keeps the patty thin, "lacy-crisp" is the texture cue,
# and the toppings are listed in the order they go on the bun.
RECIPE_LINE = "Toast a soft bun; smash 45g beef thin on hot griddle, salt, sear lacy-crisp, flip, melt American cheese; add crinkle pickles, diced onion, ketchup, mustard."

# The competition gate for this one: a single line, and short.
CHARACTER_LIMIT = 160

# Preferred output folders, best first.  Only the first is where the
# checker normally looks; the others keep a run useful on a machine
# where /output happens to be read-only.
CANDIDATE_FOLDERS = ("/output", "/tmp/output", "./output")
LAST_RESORT_FILE = "/tmp/entry.txt"


def check_line(candidate):
    """Return the trimmed line, or raise ValueError with the reason.

    Three separate checks, because each failure means something
    different: nothing to submit, too long for the gate, or a line
    break sneaking into what must stay a single line.
    """
    trimmed = candidate.strip()
    if trimmed == "":
        raise ValueError("the recipe line is empty, there is nothing to submit")
    if "\n" in trimmed or "\r" in trimmed:
        raise ValueError("the recipe must stay on one line, but it contains a line break")
    # Tabs and other control characters would break the one-line
    # promise just as surely, only less visibly, so reject them too.
    stray = [ch for ch in trimmed if ord(ch) < 32]
    if stray:
        raise ValueError(
            "the recipe contains %d control character(s); "
            "a single line means plain printable text only" % len(stray)
        )
    if len(trimmed) > CHARACTER_LIMIT:
        raise ValueError(
            "the recipe is %d characters after trimming, "
            "which is over the %d character limit"
            % (len(trimmed), CHARACTER_LIMIT)
        )
    return trimmed


def folder_accepts_writes(folder):
    """True when the folder can be created and written into.

    Probing with a real throwaway file beats trusting permission
    bits, which can mislead on restricted mounts.  The folder itself
    is never chmodded; it may not be ours to change.
    """
    try:
        os.makedirs(folder, exist_ok=True)
        probe_path = os.path.join(folder, ".probe")
        with open(probe_path, "w", encoding="utf-8") as probe:
            probe.write("probe\n")
        os.remove(probe_path)
    except OSError:
        return False
    return True


def choose_destination():
    """First writable entry.txt path from the list, else last resort."""
    for folder in CANDIDATE_FOLDERS:
        if folder_accepts_writes(folder):
            return os.path.join(folder, "entry.txt")
    return LAST_RESORT_FILE


def write_line(destination, trimmed_line):
    """Write the line plus a trailing newline, readable by everyone.

    Setting 0644 on the file we just created (not on its directory)
    means the collector can read it no matter who ran the script.
    """
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(trimmed_line + "\n")
    os.chmod(destination, 0o644)
    return destination


def run():
    """Validate, write, print where it went; nonzero exit if invalid."""
    try:
        trimmed = check_line(RECIPE_LINE)
    except ValueError as problem:
        print("cannot write entry: %s" % problem, file=sys.stderr)
        return 1
    destination = write_line(choose_destination(), trimmed)
    print("wrote %d characters to %s" % (len(trimmed), destination))
    return 0


if __name__ == "__main__":
    sys.exit(run())
