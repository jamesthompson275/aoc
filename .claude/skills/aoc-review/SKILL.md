---
name: aoc-review
description: Review a finished Advent of Code solution for a Python learner returning from 2.7. Use when the user asks to review, check or look at their day N solution in this repo.
---

# Advent of Code review

The user runs this **only after they have solved the day themselves and AoC has accepted their answers**. So:

- Correctness is already settled. Don't hunt for the "real" answer, and don't treat the review as debugging.
- Spoilers aren't a concern. Showing a different or more idiomatic approach is welcome.
- The point is learning modern Python. The user last wrote Python 2.7 about 15 years ago.

Day to review: `$ARGUMENTS`. If none is given, use the most recently modified `Dxx.py`.

## Layout

All paths here are relative to the repo root (`git rev-parse --show-toplevel`). Don't assume a drive or absolute location.

- Each year has its own folder named after the year, such as `<year>/`. Use the newest year unless the user names another.
- Solutions are `<year>/Dxx.py`, example data is `<year>/Examples/Dxx.py`, and the input loader is `<year>/get_data.py`.
- The virtual environment is `.venv/` at the repo root. Its interpreter is `.venv/Scripts/python.exe` on Windows and `.venv/bin/python` elsewhere.

## Steps

1. **Read** `<year>/Dxx.py` and the example data in `<year>/Examples/Dxx.py`. Read `<year>/get_data.py` only if the solution depends on how input is loaded.

2. **Run it** with the repo's venv, from the year folder, so the solution's imports resolve:

   ```bash
   cd "$(git rev-parse --show-toplevel)/<year>" && ../.venv/Scripts/python.exe Dxx.py
   ```

   The shell's plain `python` may be a system Python without the project's packages, such as `requests`. Always use the venv interpreter. Never stub out `get_data` and never tell the user to create a venv. `.venv` is hidden, so use `ls -a` if you need to see it. Running only confirms the script still prints the answers the user already had accepted. If it doesn't, say so plainly.

3. **Check robustness, not correctness.** Since the answer was accepted, look for things that happened to work on this input but could break on another: ties at a cut-off, empty or zero cases, off-by-one ranges, relying on dict or sort order. Say whether this user's input actually hits the case. Check with a quick one-off command if needed.

4. **Pick the few points that matter.** Before writing, rank what you found by one test: *would this change how they write tomorrow's puzzle?* Typical high-value points are replacing a hand-rolled pattern with an idiom (`%` for wrap-around, `Counter`, `key=some_str.index` or `key=d.get` instead of a lambda, `zip`, unpacking, `itertools`), magic numbers that should be `len(...)`, and turning commented-out examples into `assert`s. Keep three to five points. Drop the rest.

5. **Verify every rewrite.** Run any code you suggest against the real input and confirm it prints the same accepted answers. Never suggest a change that would alter the answer.

6. **Write the review** in this order, briefly:
   - **What you did well.** Two or three things at most, chosen because they're genuinely good choices, not because they exist.
   - **Things to tidy up.** The ranked points from step 4, numbered, each with a one-line why and a before/after snippet.
   - **A more Pythonic version** of the core logic, short and verified, for side-by-side comparison.

## Don't

- Don't hedge on correctness ("I can't confirm the answers", "compare against the puzzle", "paste the puzzle text"). The answers were accepted, so code that produced them is correct for this puzzle. Don't question puzzle rules the accepted answer already settles.
- Don't list trivia. Skip Python 3 basics the user is already using without trouble (`print()` being a function, f-strings existing, `key=` replacing `cmp=`), and anything that already existed in 2.7. Mention a 2.7-to-3 change only when it actually affects their code.
- Don't review files other than the day's solution (for example `get_data.py`) unless the solution's issue lives there.
- Don't suggest boilerplate with little payoff for one-off scripts, such as `if __name__ == "__main__":`.
- Don't edit the user's files. They add suggestions themselves to compare.
- Don't commit anything.
- Don't pad. Three sharp points beat ten obvious ones.
