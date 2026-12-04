# Changelog

## Unreleased

- The repo is now a Claude plugin: `.claude-plugin/plugin.json` for the plugin directory, and `marketplace.json` so Claude Code can add it as a marketplace.
- README: a before-and-after table of real test replies, preferences listed first as the install for voice mode, install steps that match the current Claude app, and an `npx skills add` line.

## 0.3.1 (2026-12-03)

- Symbol letters stand alone. Each math symbol gets a space ("d I over d t", never "dI/dt", which the voice read as "die").
- A symbol that is also an English word is replaced by what it stands for. "a sine theta" came out as "uh sine theta", so the reply now says "slit width times sine theta".
- Both rules are in the skill and in `preferences.txt`, with new test cases in `tuning/cases_symbols.json`.

## 0.3.0 (2026-12-03)

- Pronunciation is now one general rule instead of a list of cases: write only what a lecturer would say out loud, spelled the way they'd say it, and check every token before sending. The rule covers letter-by-letter abbreviations ("E M F", "p H"), shortened words ("cosine" not "cos", "limit" not "lim"), symbols, Roman numerals and words that can be read two ways. The listed terms are examples, not a complete list.
- Voice overrides other formatting preferences such as LaTeX, bold, tables and numbered steps, which were producing unreadable math in voice mode.
- A mechanical rule catches abbreviations: never write two capital letters in a row, and never copy a lowercase abbreviation like "emf" from the transcript. Write "E M F".
- `preferences.txt` carries the same general rule and the override, with the abbreviation rule as its first bullet.
- New test cases use the user's own formatting preferences and science terms the rules never mention, to check that the rule generalizes.

## 0.2.0 (2026-12-03)

- Checks now get one word in any form. "So it's charge times v and then you cross it" counts as a check, the same as "X, right?", and the whole reply is "Yes" when you're right. Added a short table of the excuses that lead to padding, with why to resist each. Checks are judged on the idea, not the exact wording, so a loose but correct "and then you cross it" gets "Yes", not "Partly".
- Corrections are one clause, said once.
- Comments on how Claude replied ("why didn't you just say yes?") get "Got it." with no apology or explanation.
- New rule: say each point once, with no closing sentence that sums up the one before it.
- The skill description now only says when to use the skill, so Claude reads the full instructions instead of following a summary.
- `preferences.txt` updated to match.
- Eight new test cases from real voice-mode failures, plus `tuning/`, the harness used to test with Sonnet and Haiku.

## 0.1.0 (2026-12-03)

- First release of the Smart Voice skill: answer-first replies, one-word confirmations, no filler or repetition, no lists or links read aloud, spoken forms for math, Greek letters, units and chemistry, and silence while the user thinks out loud.
- `preferences.txt`: an always-on version for the Claude app's personal preferences.
- Eleven test cases in `skills/smart-voice/evals`.
- `TESTING.md`: spoken checks to run in voice mode.
