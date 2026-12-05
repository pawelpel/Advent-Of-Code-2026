# 🎄 Advent of Code 2026 🎄

```
            *
           /.\
          /o..\
          /..o\
         /.o..*\
         /...o.\
        /..*...o\
        /o...*..\
       /.o....*..\
            ||
```

> *'Twas the season of puzzles, and all through the repo,
> not a prompt was typed, not even a "hello".*

My solutions to [Advent of Code 2026](https://adventofcode.com/2026).

## ❄️ The Rules of the Workshop

Every day I follow the same ritual, like checking the Advent calendar each morning:

1. **🧑‍🎄 Human first, no elves allowed.**
   I solve the puzzle **by myself**: no AI, no autocomplete wizardry, no peeking at Santa's list.
   Just me, the puzzle text, and a mug of hot cocoa. ☕
   The result lands in `dayN/human_code.py`.

2. **⭐ Earn the star.**
   The AI only gets invited to the party **if I succeed on my own**.
   No star, no AI. If I'm stuck, I keep trying on my own. This sleigh doesn't get pulled by reindeer someone else trained.

3. **🤖 Then, and only then, the AI elf shows its work.**
   Once my answer is accepted, I ask the AI to show its own solution, which goes into `dayN/ai_code.py`.
   Then I compare the two to see what tricks the elf knows that I don't. Sometimes I even find out what I did better. 🎁

The git history follows the ritual too: each day has a `human code` commit *before* the `ai code` commit.

## 🎁 Repository Layout

```
dayN/
├── human_code.py   # 🧑‍🎄 my solution, written without AI
└── ai_code.py      # 🤖 the AI's solution, requested only after I solved it
```

Puzzle inputs (`input.txt`) are personal and are **not** committed, per the
[Advent of Code request](https://adventofcode.com/about). Drop your own into the day's folder.

## 🛷 Running

Requires [uv](https://docs.astral.sh/uv/) and Python 3.13+.

```bash
uv sync                      # install dev tools (ruff, pre-commit)

cd day1
uv run python human_code.py  # reads ./input.txt
uv run python ai_code.py     # reads input.txt next to the script, or a path you pass
```

Linting and formatting are handled by [ruff](https://docs.astral.sh/ruff/) through pre-commit:

```bash
uv run pre-commit install
```

## 🌟 Progress

| Day | Human | AI |
|:---:|:-----:|:--:|
| 1   | ⭐⭐  | 🤖 |
| 2   | ⭐⭐  | 🤖 |
| 3   | ⭐⭐  | 🤖 |
| 4   | ⭐⭐  | 🤖 |
| 5   | ⭐⭐  | 🤖 |

---

*Merry coding, and may all your off-by-one errors be found before Christmas Eve!* 🎅
