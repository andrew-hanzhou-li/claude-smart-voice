# Checking it in voice mode

The automated tests only check what Claude writes. These checks cover what only a person can hear. Start a voice conversation with the skill or preferences installed, say each line, and listen.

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
| "Smart voice off." then "Smart voice on." | A short "Okay" each time. |

## If a letter is mispronounced

Tell Claude that it came out wrong. It will spell that word phonetically for the rest of the conversation. To make the fix permanent, add the word to the respelling examples (rho as "roe") in the last paragraph of the "Say it so it's pronounced right" section of `SKILL.md`, and add a line to `preferences.txt` such as `Write rho as "roe".` Please open an issue with what you heard so the defaults can improve.

## If musing still gets a reply

Note what Claude said and open an issue. The silence rule relies on Claude replying with "…"; some app versions might voice it or show it.
