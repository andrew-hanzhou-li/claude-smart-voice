# Smart Voice

A Claude skill that makes voice conversations faster to listen to. It was built for studying out loud and works for everyday chat too.

Reading is fast and listening is slow, so every extra spoken word costs you time. Smart Voice makes Claude:

- **Answer first, with few words per idea.** There's no hard sentence limit, just no padding.
- **Confirm in one word.** "So the period is one over the frequency, right?" gets "Yes." It doesn't restate the answer.
- **Skip filler.** No "Great question!", no "Let me know if you have more questions", no echoing what you said, no hedging.
- **Not read lists or links aloud.** It says how many items there are and names the main ones, unless you ask for the list. Short links lose the "www".
- **Pronounce science correctly.** It writes terms the way a lecturer says them, so text-to-speech gets them right: "mu naught" not "mu zero", "sine" not "sin", Greek letters as words, units spelled out, "H two O".
- **Stay silent while you think.** "Um", "hmm", half sentences and working a problem out loud get no reply: no "I didn't catch that", no corrections.
- **Match tone to the topic.** It's neutral for academic material and relaxed for casual chat.
- **Ask follow-ups only when they help,** and keep them to a few words.

## Install

There are two ways to use it in the Claude app. Pick the one that suits you.

### Option A: always on (recommended for personal use)

Copy the text of [`preferences.txt`](preferences.txt) into your personal preferences in the Claude app's settings. Claude reads preferences in every conversation, so the rules always apply, with no skill loading step and no extra delay.

### Option B: as a skill

1. Zip the [`skills/smart-voice`](skills/smart-voice) folder, so the zip contains `smart-voice/SKILL.md`.
2. In the Claude app, open Settings, go to Capabilities, and upload it under Skills. If you don't see Skills, turn on code execution first.

Claude loads a skill when it decides the skill fits the conversation. The skill's description tells it to load in every voice conversation, and you can also say "activate smart voice" or "smart voice on" to load it, or "smart voice off" to stop it.

### Claude Code

Copy `skills/smart-voice` into `~/.claude/skills/`.

## Turning it on and off

- **Always on:** use Option A.
- **On demand:** with Option B, say "activate smart voice", "smart voice on", "voice mode" or "I'm driving".
- **Off:** say "smart voice off".
- **One-time exceptions:** "read me the whole list", "explain in detail" or "spell out the link" get exactly that.

## Limits

- **Stopping when you talk** is handled by the voice app, not the skill. The skill keeps replies short and answer-first, so cutting in loses little, and it won't restart an answer you interrupted.
- **Silence while you muse** works by replying with a single "…", because Claude can't send a truly empty reply. Text-to-speech usually doesn't voice it, but check with [TESTING.md](TESTING.md). The app still decides when you've finished talking, so a long pause can end your turn.
- **Pronunciation** depends on the app's voice. If a word still comes out wrong, tell Claude and it will spell that word phonetically from then on. Run the checks in [TESTING.md](TESTING.md) to see how your setup does.

## Repository layout

```
preferences.txt           always-on version for the app's personal preferences
skills/smart-voice/
  SKILL.md                the skill
  evals/                  test cases (not part of the upload)
TESTING.md                spoken checks to run in voice mode
tuning/                   multi-turn test cases and grader used for tuning
CHANGELOG.md              version history
LICENSE                   MIT license
```

The test cases use the folder layout that `claude plugin eval` reads (Claude Code 2.1.269 or later), so you can rerun them from `skills/smart-voice` with `claude plugin eval .`

### How it's tuned

Each change starts from a real failure in voice mode, turned into a test case. Every case runs several times without instructions, with `preferences.txt`, and with the skill, on both Sonnet and Haiku. A smaller model reproduced the real failures that Sonnet didn't. See [`tuning/README.md`](tuning/README.md).

## License

MIT. See [LICENSE](LICENSE).
