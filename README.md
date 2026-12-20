# Smart Voice

A Claude skill that makes voice conversations faster to listen to. It was built for studying out loud and works for everyday chat too.

<!-- DEMO: put the before-and-after clip here once it's recorded (see launch/demo-script.md). -->

## Before and after

These are real text replies from testing on Claude Haiku, which is where these mistakes showed up most. "Without" means a voice setup with no Smart Voice rules. "With" means the Smart Voice rules were loaded, either as the skill or as the preferences text.

| You say | Without Smart Voice | With Smart Voice |
|---|---|---|
| "So it's charge times v and then you cross it." | "Yes, that's right. Force equals charge times v cross B." | "Yes." |
| "What's the formula for single-slit dark fringes?" | "a sine theta equals m lambda", and in voice mode the "a" comes out as "uh" | "Slit width times sine theta equals m times lambda, where m is plus or minus one, two, three, and so on." |
| "hmm so if the charge is doubled then the... um..." | "Take your time. Doubling the charge doubles the force." | (silence) |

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

## Install

There are two ways to use it in the Claude app. Pick the one that suits you.

### Option A: preferences (recommended for voice mode)

1. Copy the text of [`preferences.txt`](preferences.txt).
2. In the Claude app, open Settings, then **Your Claude**, and paste it at the end of the **Instructions** box. Keep anything that's already there.
3. Click **Save changes**, then start a new voice call.
4. Reopen the box and scroll to the end. The last line should be "If I ask for detail, give it." Anthropic doesn't publish a length limit for this box, so this is the way to confirm the whole text saved.

Claude reads these instructions in every conversation, so the rules always apply. Use this route for voice mode: a skill only loads when Claude decides it fits, and it isn't clear that voice calls load skills at all.

### Option B: as a skill

1. Download `smart-voice.skill` from the [latest release](https://github.com/andrew-hanzhou-li/claude-smart-voice/releases/latest).
2. In the Claude app, open **Plugins** in the sidebar, click **Add**, and upload the file. Skills need "Create and edit files" turned on under Settings, Capabilities.

The skill loads in voice conversations, and when you say "activate smart voice" or "smart voice on". Say "smart voice off" to stop it. You can use both options at once.

### Claude Code and other agents

In Claude Code, add the repo as a plugin marketplace and install from it:

```
/plugin marketplace add andrew-hanzhou-li/claude-smart-voice
/plugin install smart-voice@smart-voice
```

For other agents, use the skills tool:

```
npx skills add andrew-hanzhou-li/claude-smart-voice
```

Or copy `skills/smart-voice` into your agent's skills folder, such as `~/.claude/skills/`.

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
.claude-plugin/           plugin manifest, so the repo installs as a Claude plugin
preferences.txt           always-on version for the app's personal preferences
skills/smart-voice/
  SKILL.md                the skill
  evals/                  test cases (not part of the upload)
TESTING.md                spoken checks to run in voice mode
tuning/                   multi-turn test cases and grader used for tuning
CHANGELOG.md              version history
LICENSE                   MIT license
```

The plugin itself is only `SKILL.md`: instructions for Claude. It runs no code and sends no data anywhere. The Python files in `tuning/` are grading scripts for development, and nothing in the plugin calls them.

The test cases use the folder layout that `claude plugin eval` reads (Claude Code 2.1.269 or later), so you can rerun them from `skills/smart-voice` with `claude plugin eval .`

### How it's tuned

Each change starts from a real failure in voice mode, turned into a test case. Every case runs several times without instructions, with `preferences.txt`, and with the skill, on Haiku, Sonnet, Opus and Fable. Haiku reproduced the real failures that the larger models didn't. Pronunciation is also tested on questions from 20 subjects the rules never mention, some held out from tuning, so the rules are checked on terms they weren't written for. See [`tuning/README.md`](tuning/README.md).

## License

MIT. See [LICENSE](LICENSE).
