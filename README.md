# Advent of Code 2026

My solutions to [Advent of Code 2026](https://adventofcode.com/2026), the yearly advent calendar of small programming puzzles. A new puzzle unlocks each day in December, and each one has two parts.

Solutions are written in Python 3 using only the standard library.

## AI use

All puzzle solutions here are AI free: I wrote them myself, without AI tools. This README was written with the help of Claude, an AI assistant.

## Progress

| Day | Puzzle | Solution |
| --- | ------ | -------- |
| 1 | [Day 1](https://adventofcode.com/2026/day/1) | [`1/runner.py`](1/runner.py) |
| 2 | [Day 2](https://adventofcode.com/2026/day/2) | [`2/runner.py`](2/runner.py) |
| 3 | [Day 3](https://adventofcode.com/2026/day/3) | [`3/runner.py`](3/runner.py) |

## Layout

Each day has its own folder, named by the day number:

```
adventOfCode2026/
├── 1/
│   ├── runner.py    # solution for day 1
│   └── input.txt    # my puzzle input (not shared, see below)
├── 2/
│   ├── runner.py
│   └── input.txt
└── ...
```

## Running a solution

You need Python 3 (tested with 3.10). There are no dependencies to install.

Each `runner.py` opens `input.txt` from the current directory, so run it from inside that day's folder:

```sh
cd 1
python3 runner.py
```

## Adding a new day

1. Create a folder for the day, for example `4/`.
2. Save your puzzle input from `https://adventofcode.com/2026/day/4/input` as `4/input.txt`.
3. Write the solution in `4/runner.py`, reading from `input.txt`.
4. Add a row to the progress table above.

## Puzzle inputs

Puzzle inputs are not included here. The Advent of Code creator asks that inputs and puzzle text not be shared publicly, since every player gets their own input. To run these solutions, log in at [adventofcode.com](https://adventofcode.com/2026) and save your own input as `input.txt` in each day's folder.

If this folder becomes a Git repository, keep the inputs out of it by adding this to `.gitignore`:

```
*/input.txt
```

## Credits

Puzzles by [Eric Wastl](https://was.tl/). Advent of Code is at [adventofcode.com](https://adventofcode.com/).
