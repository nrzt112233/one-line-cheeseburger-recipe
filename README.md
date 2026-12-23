# Classic One-Line Cheeseburger

[![make.fun bounty](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/nrzt112233/one-line-cheeseburger-recipe/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/nrzt112233/one-line-cheeseburger-recipe/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)

How much cooking can fit in one line?  This entry answers with a
classic cheeseburger in the fast-food style: a toasted soft bun, a
thin smashed beef patty with lacy crisp edges, American cheese
melted on the flip, and crinkle pickles, diced onion, ketchup and
mustard to finish.  The order of the sentence is the order of the
cook, so the line works as both recipe and checklist.

## What it writes

Running the program produces `entry.txt` containing exactly that
one line -- 156 characters, inside the 160-character limit -- plus a
single trailing newline.  Before writing, the script verifies the
line is non-empty, within the limit, and free of line breaks; if any
check fails it exits with an error and writes nothing.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

If `/output` is not writable, the script falls back to
`/tmp/output/entry.txt`, then `./output/entry.txt`, then
`/tmp/entry.txt`, and prints the path it actually used.

## Requirements

Python 3.13, standard library only.  No packages to install, no
network access, and the output is identical on every run.
