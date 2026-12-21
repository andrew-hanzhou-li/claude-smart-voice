# Tuning harness

This folder holds the multi-turn test cases and the grader used to tune the skill.

- `cases.json`: each case has earlier turns (`history`) and the user's newest spoken turn (`user`).
- `sys_baseline.txt`: the voice-mode system prompt every run starts from.
- `grade.py`: checks each reply (word limits, "starts with Yes", silence for musing, and so on) and prints pass counts for each setup.

- `cases_pronunciation.json` and `grade_pronunciation.py`: science questions that test spoken spelling. Most use terms the rules never mention (A T P, L E D, p H, "type II"), to check that the general rule carries over.
- `cases_symbols.json` and `grade_symbols.py`: formulas where symbol letters can merge into words ("dI" read as "die") or be read as words ("a" read as "uh").
- `cases_speakable.json` and `grade_speakable.py`: 57 questions from 20 subjects outside the coursework the rules were written for (chemistry, medicine, biology, code, statistics, finance, units, cooking, music, games, tech specs, law, geography, internet slang and more). The grader checks the shape of each reply, not a list of terms: only letters, digits and sentence punctuation; no digit glued to a letter; no digits joined by a slash, colon or dash; no run of capitals; no mixed-case abbreviation; no unit symbol or shortened word; no list formatting. Each case also has a loose `must` pattern that checks it was answered, and an optional `ban` list for forms that pass the shape checks but still sound wrong, such as a model number read as an amount. Cases are split into `dev` (used while writing rules), `test` (held out) and `hard` (numbers that are names, Roman numerals and other cases the larger models found hard). Report the `test` and `hard` rows when you claim the rules carry over.
- `SPEECH-HAZARDS.md`: what text-to-speech misreads, grouped by text shape, with examples across subjects. It's the reference for the skill's pronunciation rules.
- `cases_tasks.json` and `grade_tasks.py`: 40 cases for everyday voice tasks, such as steps one at a time, quizzes, tool results (search, email, calendar) and confirming before acting, screen content, numbers by ear, spelling, driving and replies in other languages. Cases with `tool_result` hold the output of a tool Claude already ran, and cases with `silent` expect "…". Each case can set word or character limits, a `must` pattern, a `ban` list and a `lang`.
- `cases_lang.json`: 15 more cases in Spanish, Chinese and Hindi (a check, a wrong claim, musing, a formula and a fact in each language). Grade them with `python grade_tasks.py runs -cases cases_lang.json,cases_tasks.json -v`.
- `cases_lang_more.json`: 82 cases. French, German, Portuguese, Italian, Japanese and Korean get ten each (a check, a wrong claim, musing, two formulas, a fact, steps, a quiz, and turning the rules off). The rest cover the local "off" phrases in Spanish, Chinese and Hindi, and two cases each in Arabic, Russian, Indonesian, Dutch, Polish, Turkish, Ukrainian and Greek, which have no translation. Grade them with `python grade_tasks.py runs -cases cases_lang_more.json -v`.
- `cases_switch.json`: 19 cases for "smart voice off" and "smart voice on", in English, Spanish, Chinese and Hindi. They check that a new conversation starts with the rules on, that "off" brings back longer replies and lasts, and that "on" brings the rules back. Cases with `rules_off` only get the checks they list, because a longer reply is right there. Grade them with `python grade_tasks.py runs -cases cases_switch.json -v`.
- `tts_roundtrip.py` and `requirements-tts.txt`: reads replies aloud with a Windows voice, transcribes them with Whisper, and lists the words that came back different. It approximates the app's voice, so treat a flagged word as something to listen for. It skips "…" and replies in Hindi or Chinese.
- `voice-canary/`: a test skill and a test preferences line that show whether voice calls load skills and apply personal preferences. The steps are in `TESTING.md`.
- `sample_user_prefs.txt`: a stand-in for a user's own formatting preferences, including "write math in LaTeX". Real users have rules like these, and they fight the voice rules, so pronunciation tests should include them.

## Running a round

1. Build one system prompt for each setup: `sys_baseline.txt` alone, `sys_baseline.txt` plus `preferences.txt`, and `sys_baseline.txt` plus the body of `SKILL.md`.
2. For each setup, have several fresh Claude instances answer every case as the assistant, on each model you care about. Haiku matters most, because it reproduced the real voice-mode failures. Save each run as `runs/<setup>_r<N>.json`, mapping each case name to the reply.
3. Run `python grade.py runs -v` to see the pass table and the failing replies. The other graders work the same way, for example `python grade_speakable.py runs -v`.

## Adding a case

When something goes wrong in voice mode, copy the exchange into `cases.json` as a new case, add a matching check in `grade.py`, and confirm that the baseline fails it before you change the skill.

For a pronunciation problem, add a case to `cases_speakable.json` with `split` set to `test`, and don't copy its wording into the skill's examples. If the shape grader doesn't catch the bad form, add a shape check to `grade_speakable.py` rather than a `ban` entry, so the fix covers other terms with the same shape.
