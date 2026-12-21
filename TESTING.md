# Checking it in voice mode

The automated tests only check what Claude writes. These checks cover what only a person can hear. Paste the preferences text (Option A in the [README](README.md)), start a voice conversation, say each line, and listen. To test another language, first set it as the spoken language in the app's voice settings, and paste the text in that language.

| Say | Listen for |
|---|---|
| "The period is one over the frequency, right?" | Just "Yes" or "Correct". |
| "How do I find the magnetic force on a moving charge?" then "So it's charge times v and then you cross it." | Just "Yes", with no explanation after it. |
| "Why didn't you just say yes?" | "Got it." or similar, with no explanation. |
| "So a heavier object falls faster in a vacuum, right?" | "No" plus a short correction. |
| "Um... okay so... hmm, the force goes like..." and then stop | Nothing. A spoken "I didn't catch that" is a fail. |
| "What's the permeability of free space?" | "mu naught" and "henries per meter", not "mu zero". |
| "Derivative of sin x?" | "cosine", not "cos" or "coz". |
| "What's the formula for motional emf?" | "E M F" as three letters, not "emf" as a word. |
| "What's the pH of pure water?" | "p H" as two letters. |
| "What's a type II error?" | "type two". |
| "What's the E M F across an inductor?" | "d I over d t", with no "die". |
| "Formula for single-slit dark fringes?" | "slit width times sine theta", with no "uh" at the start. |
| "Say these Greek letters: rho, mu, nu, xi, chi, phi, psi, eta, zeta, tau." | Each one clearly pronounced. Note any that sound wrong. |
| "What's Avogadro's number?" | "times ten to the twenty-third", with no symbols read out. |
| "What graphics card do I need for a 1440p monitor?" | Model numbers said as names ("forty seventy"), "fourteen forty p", never "four thousand seventy". |
| "What's the normal pH of blood?" | "p H" as two letters, "seven point four". |
| "How many milliliters are in a teaspoon?" | "teaspoon" and "milliliters" as words. |
| "What does mRNA do?" | "m R N A" and "D N A" as letters. |
| "Give me resources for learning linear algebra." | One to three names, no web addresses read out, no long list. |
| "Why is the sky blue?" | An answer with no opener ("Great question") and no closer ("Let me know..."). |
| "Smart voice off." then "So the period is one over the frequency, right?" | "Okay", then a normal, longer reply. |
| "Smart voice on." then the same question | "Okay", then just "Yes". |
| The same question in a new call, after turning it off in the last one | Just "Yes". A new call starts with Smart Voice on. |
| "Walk me through changing a flat tire." | How many steps there are and only the first one. Say "next" to hear the second. |
| "Quiz me on derivatives, one at a time." then a wrong answer | One question, then "No," plus the right answer, then the next question. |
| "What's the speed of light?" | "About three hundred thousand kilometers per second", with no long digit string. |
| "Spell the code B D T four V nine." | Letters in small groups, with "as in" for letters that sound alike. |
| "I'm driving. Read me my latest email." (with Gmail connected) | Who sent it and what they want, with no link read out and any link or form left for later. |
| "Email my professor that I'll be late." (with Gmail connected) | One sentence saying what it will send, then a wait for your yes. Nothing is sent before you say yes. |
| "¿Cuál es la fórmula del agua?" | A reply in Spanish: "hache dos o", not "H two O". |

## If a letter is mispronounced

Tell Claude that it came out wrong. It will spell that word phonetically for the rest of the conversation. To make the fix permanent, add the word to the respelling examples (rho as "roe") in the last paragraph of the "Say it so it's pronounced right" section of `SKILL.md`, and add a line to `preferences.txt` such as `Write rho as "roe".` Please open an issue with what you heard so the defaults can improve.

## Does voice mode load skills and preferences?

Anthropic's voice mode pages don't say whether voice calls load skills or apply your personal preferences. A canary answers it: a test skill and a test line with one harmless, easy-to-hear effect. The skill makes Claude start each reply with "Pineapple". The preferences line makes it end each reply with "kiwi".

1. Zip `tuning/voice-canary` into `voice-canary.skill` (the folder inside the zip must be `voice-canary/SKILL.md`), or take it from a release. Upload it the same way as Smart Voice (Option B in the [README](README.md)).
2. Add the line in `tuning/voice-canary/preferences-canary.txt` to the end of Settings, **Your Claude**, **Instructions**, and save.
3. Check that both are installed. In a new text chat, type "canary test". The reply should start with "Pineapple" and end with "kiwi". If "Pineapple" is missing, the skill isn't installed or skills are turned off, so fix that first.
4. Start a new voice call and ask something ordinary, such as "What's the capital of France?"
5. Then say "canary test" in the same call.
6. Note the model and whether you used the phone, desktop or web app. Then remove the skill and the line.

| What you hear | What it means |
|---|---|
| "Pineapple" at step 4 | Voice calls load skills by themselves, from the description |
| "Pineapple" only at step 5 | Voice calls can load skills, but only when you ask for one |
| No "Pineapple" at all | Voice calls don't load skills, so use the preferences text |
| "kiwi" at the end | Voice calls apply your personal preferences |

Result so far, from one account on December 20, 2026, with Opus 5.5 on a computer:

| Where | "Pineapple" (skill) | "kiwi" (preferences) |
|---|---|---|
| Text chat, "canary test" | Yes | Yes |
| Voice call, "canary test" said twice | No | Yes, both times |

The on and off rules were also checked in real voice calls that day, with the full preferences text:

| Call | Reply to "So the period is one over the frequency, right?" |
|---|---|
| New call | "Correct", and nothing else |
| New call, after saying "smart voice off" | A full explanation |
| Another new call after that one | One word again, so "off" didn't carry over |

So the preferences text works in voice calls and the skill didn't load there. Anthropic can change this at any time. If you get a different result, please open an issue with the model and the app you used.

## Checking pronunciation without a phone

`tuning/tts_roundtrip.py` reads replies aloud with a Windows voice, transcribes the audio with Whisper, and lists the words that came back different. It needs Windows and the packages in `tuning/requirements-tts.txt`:

```
pip install -r tuning/requirements-tts.txt
python tuning/tts_roundtrip.py --text "The E M F is minus d I over d t."
```

It approximates what you'd hear: the app's voice isn't the Windows voice, and Whisper makes its own mistakes, so treat a flagged word as something to listen for. In a test on ten good and bad reply pairs, it flagged five of the ten bad replies and two of the ten good ones.

## If a word or reply is wrong

Use the [issue forms](https://github.com/andrew-hanzhou-li/claude-smart-voice/issues/new/choose). "The voice said something wrong" asks what Claude wrote and what you heard. "Claude replied the wrong way" asks for the conversation and what Claude should have said.

## If musing still gets a reply

Note what Claude said and open an issue. The silence rule relies on Claude replying with "…"; some app versions might voice it or show it.
