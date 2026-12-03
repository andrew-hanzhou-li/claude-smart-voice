# Tuning harness

This folder holds the multi-turn test cases and the grader used to tune the skill.

- `cases.json`: each case has earlier turns (`history`) and the user's newest spoken turn (`user`).
- `sys_baseline.txt`: the voice-mode system prompt every run starts from.
- `grade.py`: checks each reply (word limits, "starts with Yes", silence for musing, and so on) and prints pass counts for each setup.

- `cases_pronunciation.json` and `grade_pronunciation.py`: science questions that test spoken spelling. Most use terms the rules never mention (A T P, L E D, p H, "type II"), to check that the general rule carries over.
- `cases_symbols.json` and `grade_symbols.py`: formulas where symbol letters can merge into words ("dI" read as "die") or be read as words ("a" read as "uh").
- `sample_user_prefs.txt`: a stand-in for a user's own formatting preferences, including "write math in LaTeX". Real users have rules like these, and they fight the voice rules, so pronunciation tests should include them.

## Running a round

1. Build one system prompt for each setup: `sys_baseline.txt` alone, `sys_baseline.txt` plus `preferences.txt`, and `sys_baseline.txt` plus the body of `SKILL.md`.
2. For each setup, have several fresh Claude instances answer every case as the assistant, on each model you care about. Haiku matters most, because it reproduced the real voice-mode failures. Save each run as `runs/<setup>_r<N>.json`, mapping each case name to the reply.
3. Run `python grade.py runs -v` to see the pass table and the failing replies.

## Adding a case

When something goes wrong in voice mode, copy the exchange into `cases.json` as a new case, add a matching check in `grade.py`, and confirm that the baseline fails it before you change the skill.
