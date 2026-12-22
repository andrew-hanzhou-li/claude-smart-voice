# Changelog

## Unreleased

- Six more languages for both preference texts: French, German, Italian, Japanese, Korean and Portuguese (Brazil). They were made with Claude, and a separate Claude model checked them against the English. No native speaker has reviewed them yet.
- The [copy page](https://andrew-hanzhou-li.github.io/claude-smart-voice/) is live. It starts in your browser's language if there's a text for it, and a link such as `?lang=zh` opens one language.
- You can turn Smart Voice off and on with a phrase in your own language in every translation ("desactiva smart voice", 「关闭语音规则」), because speech recognition set to another language may not catch "smart voice off".
- Spanish, Chinese and Hindi (full texts): "off" now brings back full replies instead of one-word answers, the same as in English.
- README and copy page: how to set the language in voice mode.
- README: in Claude Code, say "activate smart voice" at the start of each conversation, because the skill doesn't load by itself there.
- An icon and a marketplace description, for the plugin directory.
- README: new before-and-after examples. One old reply was from Sonnet, not Haiku, and the other two mistakes didn't show up in every run. The new ones did.
- The installable plugin moved to `plugin/`, with only the skill, manifest, icon, license and a short README, because Anthropic's plugin directory doesn't accept the test scripts in this repo. `tuning/build_plugin.py` copies the skill there.
- `tuning/cases_lang_more.json`: 82 cases for the new languages, the new "off" phrases, and eight languages that only have the English text. `grade_tasks.py` now also checks that French, German, Italian, Japanese, Korean and Portuguese replies are in the right language.

## 0.5.0 (2026-12-20)

- Steps you follow while listening (a recipe, directions, a setup, a derivation) come one at a time: how many there are, the first one, then a wait for "next". All at once only when you ask or there are three short steps or fewer.
- Quiz and practice: one question, no hints, then "Correct." or "No," plus the answer, and the next question. A quiz never answers "Partly".
- Tool results: search answers without links or source names unless they matter, emails as who sent them and what they want, and times the way people say them. Claude says what it will send, create, change or delete in one sentence and waits for a yes.
- Matrices, tables, code, graphs and long equations get the result and an offer to write them out. Claude doesn't read their rows or lines aloud.
- Numbers by ear: rounded to what you need, large numbers in words, phone numbers and codes in groups of two to four digits, and "B as in bravo" for letters that sound alike.
- Driving or busy hands: Claude never asks you to look, tap or type, and says a link or form can wait until you've stopped.
- Other languages: Claude replies in the language you speak and says symbols the way that language does ("hache dos o" in Spanish). An English term used in another language stays in English.
- "Smart voice off" now works from the preferences text too, not only the skill. Smart Voice is on at the start of every conversation, and "off" lasts for that conversation only, until you say "smart voice on". Claude is told not to save "off" to memory. All nine texts have the rule. Checked in real voice calls: a new call answered a check with one word, "smart voice off" brought back a full explanation, and the next new call was back to one word.
- `preferences-short.txt`: a 1,725-character version for a nearly full Instructions box.
- `translations/`: both preference texts in Spanish, Chinese and Hindi. They were made with Claude and checked by translating them back to English. No native speaker has reviewed them yet.
- `docs/index.html`: a page that loads any version or language and copies it with one button, then shows the last line to check. It works once GitHub Pages is turned on.
- Issue forms for "The voice said something wrong" and "Claude replied the wrong way".
- `tuning/cases_tasks.json`, `tuning/cases_lang.json`, `tuning/cases_switch.json` and `tuning/grade_tasks.py`: 74 cases for steps, quizzes, tool results, screen content, numbers, spelling, driving, replies in other languages, and turning Smart Voice off and on.
- `tuning/voice-canary/`: a test skill ("Pineapple") and a test preferences line ("kiwi") that show whether voice calls load skills and apply personal preferences. The steps are in TESTING.md.
- README: use the preferences text for voice mode. In a December 20, 2026 test, a voice call applied the preferences line but didn't load the skill, and a text chat did both. The README used to say the skill loads in voice conversations.
- `tuning/tts_roundtrip.py`: reads replies aloud with a Windows voice, transcribes them with Whisper and lists the words that came back different.
- Releases now include `smart-voice.zip`, because the app's upload page asks for a ZIP, and `voice-canary.skill` for the test in TESTING.md.
- README: Fable isn't in voice mode, and voice mode uses the fastest version of each model.

## 0.4.0 (2026-12-20)

- Pronunciation rules now work by the shape of the text instead of lists of terms, so they cover any subject: no two capitals in a row, no digit touching a letter, no digit next to a slash, colon or dash, shortened words in full, numbers that are names said like names ("a forty ninety", "Route sixty-six"), and symbol letters that stand alone. Before sending, Claude reads the reply the way the voice will, one character at a time. The long lists of Greek letters, functions, units and number forms are gone, and the skill is shorter.
- Corrections: "No, " plus one clause of about ten words. The example is now "No, without air resistance everything falls at the same rate", with no second clause that repeats it.
- A loose but correct check, including one that leaves out an obvious step, gets "Yes" instead of "Partly".
- A check that leaves out a word only one thing could fill also gets "Yes". Right after "F equals q times v cross B", "then you cross it" can only mean crossing with B, so it is correct, not "Partly". Haiku used to answer "Partly" here.
- Working a problem aloud gets no reply, even when the user says a right answer and moves on. Haiku used to answer "Correct."
- A variable that is also a word ("a", "A") is named by what it stands for every time ("the amplitude"), not "the letter a" or "capital A".
- The skill's examples no longer copy the test cases word for word, so the tests measure whether the rules carry over.
- `tuning/cases_speakable.json` and `tuning/grade_speakable.py`: 57 questions from 20 subjects outside math and physics (chemistry, medicine, code, finance, music, cooking, games, law and more), graded by the shape of the reply, with development, held-out and hard splits.
- `tuning/SPEECH-HAZARDS.md`: what text-to-speech misreads, grouped by text shape, with examples from many subjects.
- `preferences.txt` updated to match.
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
