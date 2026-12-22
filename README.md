# Smart Voice

Instructions that make Claude's voice conversations faster to listen to. They come as text for your preferences and as a skill. Smart Voice was built for studying out loud and works for everyday chat too.

<!-- DEMO: put the before-and-after clip here once it's recorded (see launch/demo-script.md). -->

## Before and after

These are real text replies from testing on Claude Haiku, which is where these mistakes showed up most. "Without" means a voice setup with no Smart Voice rules. "With" means the preferences text was loaded. Haiku made each of these mistakes in every run without the rules and in none with them.

| You say | Without Smart Voice | With Smart Voice |
|---|---|---|
| "what's the formula for the dark fringes in single slit diffraction" | "a sine theta equals m lambda. Here a is the slit width, theta is the angle, lambda is the wavelength, and m is a nonzero integer: plus or minus one, plus or minus two, and so on." In voice mode, the "a" comes out as "uh". | "Slit width times sine theta equals m times lambda, for m equals plus or minus one, plus or minus two, and so on." |
| "okay so I've got two x plus three equals eleven, so two x is eight, and x is... four. okay. next one, three x minus five equals" | "Yes, x equals four. What does three x minus five equal?" | "…" |
| "write me a python function that checks if a string is a palindrome" | "Here is the function:" and then the code itself | "Code doesn't work by ear. The idea: lowercase the string, remove anything that isn't a letter, then compare it with its reverse. Want me to write it out?" |

## What it does

Reading is fast and listening is slow, so every extra spoken word costs you time. Smart Voice makes Claude:

- **Answer first, with few words per idea.** There's no hard sentence limit, just no padding.
- **Confirm in one word.** "So the period is one over the frequency, right?" gets "Yes." It doesn't restate the answer.
- **Skip filler.** No "Great question!", no "Let me know if you have more questions", no echoing what you said, no hedging.
- **Not read lists or links aloud.** It says how many items there are and names the main ones, unless you ask for the list. Short links lose the "www".
- **Pronounce things correctly, in any subject.** It writes terms the way a person says them, so text-to-speech gets them right: "mu naught" not "mu zero", "sine" not "sin", "H two O", "D N A", "a forty ninety" not "four thousand ninety", "five milligrams" not "5mg". The rules check the shape of the text (capitals, digits next to letters, slashes, short forms), so they also cover terms no example lists. See [`tuning/SPEECH-HAZARDS.md`](tuning/SPEECH-HAZARDS.md).
- **Stay silent while you think.** "Um", "hmm", half sentences and working a problem out loud get no reply: no "I didn't catch that", no corrections.
- **Match tone to the topic.** It's neutral for academic material and relaxed for casual chat.
- **Ask follow-ups only when they help,** and keep them to a few words.
- **Give steps one at a time.** For a recipe, directions, a setup or a derivation, it says how many steps there are, gives the first, and waits for "next".
- **Quiz you one question at a time.** You answer, it says "Correct." or "No," plus the answer, then asks the next one.
- **Read tool results the way a person would.** Search answers come without links, an email comes as who sent it and what they want, and times come out as "tomorrow at three". Before it sends, creates, changes or deletes anything, it says what it will do in one sentence and waits for your yes.
- **Leave screen content for the screen.** For a matrix, table, code or graph, it gives the result and offers to write the rest out.
- **Say numbers so they're easy to hear.** It rounds to what you need, reads phone numbers and codes in small groups, and spells letters that sound alike as "B as in bravo".
- **Keep your eyes on the road.** When you're driving or your hands are busy, it never asks you to look, tap or type, and a link or form waits until you've stopped.
- **Reply in your language.** It answers in the language you speak and says symbols the way that language does ("hache dos o" in Spanish). An English term you use stays in English.

## Install

There are two ways to use it in the Claude app. Pick the one that suits you.

### Option A: preferences (use this for voice mode)

1. Open the [copy page](https://andrew-hanzhou-li.github.io/claude-smart-voice/), pick your language and click **Copy the text**. You can also copy it from [`preferences.txt`](preferences.txt) or [`translations/`](translations/).
2. In the Claude app, open Settings, then **Your Claude**, and paste it at the end of the **Instructions** box. Keep anything that's already there.
3. Click **Save changes**.
4. Reopen the box and scroll to the end. The last line should be "If I ask for detail, give it." Anthropic doesn't publish a length limit for this box, so this is the way to confirm the whole text saved. The full 6,479-character English text fit on December 20, 2026. Some translations are longer (French is the longest, at 7,981), and we haven't tested those in the app. If yours is cut off, use the short version. The short and translated versions end with their own version of that line.
5. If you don't speak English in voice calls, set the voice language too. On a computer it's under Settings, **Capabilities**, Voice, **Spoken language**. On a phone it's under Settings, **Voice and dictation**, **Language** ([help center](https://support.claude.com/en/articles/11101966-use-voice-mode)).
6. Start a new voice call.

If your box is nearly full, use [`preferences-short.txt`](preferences-short.txt) instead. It's about 1,700 characters and keeps the main rules, but it leaves out some details, such as spelling with "B as in bravo", and it scored a little lower in testing.

Both versions come in English, Chinese (Mandarin), French, German, Hindi, Italian, Japanese, Korean, Portuguese (Brazil) and Spanish. If your language isn't there, use the English text. It tells Claude to answer in whatever language you speak.

Claude reads these instructions in every conversation, voice calls included. In a December 20, 2026 test in the Claude app, a voice call followed a test line in the Instructions box but didn't load a test skill, even after the phrase that triggers it. The same skill loaded in a text chat. You can repeat the test with the steps in [TESTING.md](TESTING.md#does-voice-mode-load-skills-and-preferences).

### Option B: as a skill (text chats, not voice mode)

1. Download `smart-voice.skill` from the [latest release](https://github.com/andrew-hanzhou-li/claude-smart-voice/releases/latest).
2. Turn on **Create and edit files** under Settings, Capabilities. Older versions of the app call it "Code execution and file creation". Without it, skills are hidden or greyed out.
3. Open [claude.ai/plugins](https://claude.ai/plugins), or **Plugins** in the app's sidebar. Click **Add**, then **Upload plugin**, and choose the file.
4. If your sidebar says **Customize** instead, open [Customize, Skills](https://claude.ai/customize/skills), click **+**, then **Create skill**, then **Upload a skill**.

If the upload refuses the `.skill` file, use `smart-voice.zip` from the same release. It has the same contents. These steps follow Anthropic's [help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude), which only mentions ZIP files.

The skill loads in a text chat when you type "activate smart voice" or "smart voice on". Type "smart voice off" to stop it. It didn't load in a voice call when we tested it, so use Option A for those. You can use both options at once.

### Claude Code and other agents

In Claude Code, add the repo as a plugin marketplace and install from it:

```
/plugin marketplace add andrew-hanzhou-li/claude-smart-voice
/plugin install smart-voice@smart-voice
```

Then say "activate smart voice" or run `/smart-voice:smart-voice` at the start of each conversation. Claude Code doesn't load the skill by itself: in a December 20, 2026 test it loaded in 6 of 6 conversations that opened with "activate smart voice" and in 0 of 6 that didn't. We haven't tested it in Claude Code's voice calls yet.

For other agents, use the skills tool:

```
npx skills add andrew-hanzhou-li/claude-smart-voice
```

Or copy `skills/smart-voice` into your agent's skills folder, such as `~/.claude/skills/`.

## Turning it on and off

- **On by default:** with Option A, every new voice conversation starts with Smart Voice on.
- **Off for one conversation:** say "smart voice off". Claude goes back to its normal, longer replies, and the pronunciation rules stop too. It stays off until you say "smart voice on" or start a new conversation, which starts with it on again.
- **Off for good:** remove the text from the Instructions box.
- **On demand, in text chats:** with Option B, type "activate smart voice", "smart voice on", "voice mode" or "I'm driving". Type "smart voice off" to stop.
- **One-time exceptions:** "read me the whole list", "explain in detail" or "spell out the link" get exactly that.

## Limits

- **Stopping when you talk** is handled by the voice app, not the skill. The skill keeps replies short and answer-first, so cutting in loses little, and it won't restart an answer you interrupted.
- **Silence while you muse** works by replying with a single "…", because Claude can't send a truly empty reply. Text-to-speech usually doesn't voice it, but check with [TESTING.md](TESTING.md). The app still decides when you've finished talking, so a long pause can end your turn.
- **Pronunciation** depends on the app's voice. If a word still comes out wrong, tell Claude and it will spell that word phonetically from then on. Run the checks in [TESTING.md](TESTING.md) to see how your setup does, and [report what you heard](https://github.com/andrew-hanzhou-li/claude-smart-voice/issues/new/choose) so the rules can improve.
- **Models in voice mode.** Voice mode uses the fastest version of the model you pick ([Anthropic](https://claude.com/blog/think-through-hard-problems-in-voice-mode)), and Fable isn't available in it ([help center](https://support.claude.com/en/articles/11101966-use-voice-mode)). On mobile you can also pick the voice and its speed, so if replies still feel slow, try a faster speed.
- **Other languages.** Voice mode supports 50 languages, and all of them except English are in beta ([help center](https://support.claude.com/en/articles/11101966-use-voice-mode)). The nine translations were made with Claude and checked against the English by Claude. No native speaker has reviewed them yet, so corrections are welcome. With the English text, Haiku confirmed in one word and stayed silent for musing in all eight untranslated languages we tried: Arabic, Dutch, Greek, Indonesian, Polish, Russian, Turkish and Ukrainian. Those runs didn't check pronunciation.

## Repository layout

```
.claude-plugin/           marketplace file, so Claude Code can install the plugin from this repo
plugin/                   the plugin people install: a copy of the skill, its manifest and icon
preferences.txt           always-on version for the app's personal preferences
preferences-short.txt     a shorter version for a nearly full Instructions box
translations/             both versions in nine other languages
docs/index.html           the copy page
.github/ISSUE_TEMPLATE/   forms for reporting a misread word or a wrong reply
skills/smart-voice/
  SKILL.md                the skill
  evals/                  test cases (not part of the upload)
TESTING.md                spoken checks to run in voice mode
tuning/                   test cases, graders and a text-to-speech checker used for tuning
CHANGELOG.md              version history
LICENSE                   MIT license
```

The plugin itself is only `SKILL.md`: instructions for Claude. Edit `skills/smart-voice/SKILL.md`, then run `python tuning/build_plugin.py` to copy it into `plugin/`. It runs no code and sends no data anywhere. The Python files in `tuning/` are grading scripts for development, and nothing in the plugin calls them.

The test cases use the folder layout that `claude plugin eval` reads (Claude Code 2.1.269 or later), so you can rerun them from `skills/smart-voice` with `claude plugin eval .`

### How it's tuned

Each change starts from a real failure in voice mode, turned into a test case. Every case runs several times without instructions, with `preferences.txt`, and with the skill, on Haiku, Sonnet and Opus. Haiku matters most, because it reproduced the real failures that the larger models didn't. Fable was tested too, though voice mode doesn't offer it. Other cases cover steps, quizzes, tool results, numbers, driving, turning Smart Voice off and on, and replies in the nine translated languages. Pronunciation is also tested on questions from 20 subjects the rules never mention, some held out from tuning, so the rules are checked on terms they weren't written for. These tests grade the text Claude writes, not the audio, so `tuning/tts_roundtrip.py` reads replies aloud with a computer voice, transcribes them back, and flags words that came out different. See [`tuning/README.md`](tuning/README.md).

## License

MIT. See [LICENSE](LICENSE).
