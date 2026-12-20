# Speech hazards: what text-to-speech reads wrong

This is the reference behind the skill's pronunciation rules and `grade_speakable.py`. Text-to-speech reads the characters it gets, so a reply can be correct on screen and still sound wrong. The hazards below are grouped by the shape of the text rather than by subject, because the shape is what the voice reacts to. A chemistry formula and a chess move fail for the same reason: a digit touching a letter.

Each group gives examples from many subjects and the spoken form. Whether a given voice really gets a given example wrong can only be confirmed by listening in the Claude app (see `TESTING.md`).

## 1. Characters that aren't letters, digits or sentence punctuation

| Kind | Examples | Say instead |
|---|---|---|
| Math operators | = ≠ ≤ ≥ ± × ÷ √ ∞ ∝ ≈ | "equals", "is at most", "plus or minus", "the square root of", "approximately" |
| Calculus and sums | ∫ ∂ ∇ ∑ ∏ | "the integral from a to b of", "the partial of", "the gradient of", "the sum from i equals one to n of" |
| Sets and logic | ∀ ∃ ∈ ⊂ ∪ ∩ ∅ ¬ ∧ ∨ ⇒ | "for all", "there exists", "is in", "union", "intersection", "the empty set", "implies" |
| Number sets | ℝ ℕ ℤ ℂ | "the real numbers", "the natural numbers" |
| Greek and special letters | θ ρ μ Δ ℏ ℓ | "theta", "rho", "mu", "capital delta", "h bar", the word for what ℓ stands for |
| Superscripts and subscripts | x² v₀ H₂O Ca²⁺ ¹⁴C | "x squared", "v naught", "H two O", "C a two plus", "carbon fourteen" |
| Marks after numbers | ° ′ ″ % ‰ | "degrees", "feet", "inches", "percent" |
| Currency | $ € £ ¥ | "dollars", "euros", "pounds", "yen", said after the number |
| Code punctuation | != == -> && || :: // ** | describe the code, or name each symbol when asked: "exclamation mark equals" |
| Music | ♯ ♭ ♮ | "sharp", "flat", "natural" |
| Formatting | # * _ ` | > [1] • emoji | drop it and speak the content |
| Arrows | → ⇌ ← | "gives", "is in equilibrium with", "goes to" |
| Phonetic symbols | /ˈkiːnwɑː/ | ordinary respelling: "keen-wah, stress on keen" |

## 2. A digit touching a letter

The voice reads the glued token as one made-up word, or spells it in the wrong grouping.

| Area | Examples | Say instead |
|---|---|---|
| Chemistry | H2O, CO2, C6H12O6, U-235 | "H two O", "C six H twelve O six", "uranium two thirty-five" |
| Variables with indices | x1, v0, a2 | "x one", "v naught", "a two" |
| Units glued to numbers | 5mg, 10kΩ, 3GHz, 2x | "5 milligrams", "ten kilohms", "three gigahertz", "twice" |
| Products and models | i7, PS5, M3, B12, A4 paper | "an i seven", "P S five", "vitamin B twelve" |
| Resolutions and quality | 1080p, 4K | "ten eighty p", "four K" |
| Games | e4, Nf3, A1 | "e four", "knight to f three", "A one" |
| Number formats | 3e8, 0xFF, 0b1010, 401k | "three times ten to the eighth", "hex F F", "four oh one k" |
| Times | 3pm | "three in the afternoon" |

Ordinals and decades ("21st", "1990s") are fine.

## 3. Digits joined by punctuation

These shapes have several readings, and the voice picks one.

| Shape | Examples | Say instead |
|---|---|---|
| Slash | 1/2, 12/25, 120/80, 24/7, km/h | "one half", "December twenty-fifth", "a hundred twenty over eighty", "all the time", "kilometers per hour" |
| Colon | 3:1, 4:30, 16:9, John 3:16 | "three to one", "four thirty", "sixteen by nine", "John three sixteen" |
| Dash | 5-10, 3-1, 555-1234, 2024-25 | "five to ten", "three to one", the digits in groups, "twenty twenty-four to twenty-five" |
| Several dots | 3.12.1, 127.0.0.1, 4.2.1 | "version three point twelve point one", "one twenty-seven dot zero dot zero dot one", "section four point two point one" |
| Quote marks | 6'2", 27" | "six foot two", "twenty-seven inch" |
| x between numbers | 1920x1080, 2x4 | "nineteen twenty by ten eighty", "two by four" |

## 4. Numbers that are names, not amounts

The voice reads every digit string as an amount, so "4090" becomes "four thousand ninety". People say these the way the name is spoken.

| Kind | Examples | Said as |
|---|---|---|
| Model and part numbers | RTX 4090, Boeing 737, 74HC00 | "forty ninety", "seven thirty-seven", "seventy-four H C zero zero" |
| Phone and emergency numbers | 911, 999, 1-800 | "nine one one", "one eight hundred" |
| Street and room numbers | 1600 Pennsylvania Ave | "sixteen hundred Pennsylvania Avenue" |
| Routes and highways | I-5, Route 66 | "I five", "Route sixty-six" |
| Course and section numbers | ECE 10A, Section 230 | "E C E ten A", "section two thirty" |
| Product generations | Wi-Fi 6E, Thunderbolt 4 | "Wi-Fi six E", "Thunderbolt four" |

Years usually come out right ("1999"), and so do plain amounts ("about 8 billion").

## 5. Joined capitals

| Kind | Examples | Problem | Say instead |
|---|---|---|---|
| Letter-by-letter initialisms | ATP, RMS, CPU, DNA | read as one word, or unpredictably | "A T P" |
| Initialisms that are words | US, IT, WHO, AND, OR | read as "us", "it", "who" | "U S", "I T", "W H O" |
| Acronyms said as words | NASA, laser, scuba | usually fine | "Nasa" |
| Mixed readings | SQL, JPEG, GIF, LaTeX | voice can't know the convention | the conventional spoken form ("sequel" or "S Q L") |
| Roman numerals | WWII, Henry VIII, Louis XVI, Type II, LVIII | read as letters or words | "World War Two", "Louis the Sixteenth", "fifty-eight" |
| Codes | PST, CA, NW | read as words or letters | "Pacific time", "California", "northwest" |

## 6. Mixed-case and lowercase abbreviations

Examples: pH, pKa, mRNA, dB, kHz, mAh, eV, iOS, tbh, idk, emf, rms, gcd, lcm. The voice treats them as words. Say them as letters with spaces ("p H", "m R N A", "T B H") or in full ("decibels", "kilohertz", "greatest common divisor"). Watch for lowercase copied from the user's transcript: "emf" in the transcript is still "E M F" in the reply.

## 7. Shortened words and abbreviations with periods

Examples: cos, sin, ln, lim, max, avg, approx, vs, e.g., i.e., etc., cf., et al., St., Dr., Ave., Fig., Eq., No., tsp, tbsp, lbs, oz, ft, mph, bps, Q3, FY24, YoY, w/, b/c. Write the full word: "cosine", "for example", "Street" or "Saint", "teaspoons", "third quarter", "year over year".

## 8. Single letters that are also words

"a" and "A" are read as the article ("uh"), and "I" as the pronoun. So "a sin θ" sounds like "uh sine theta" and "ad - bc" sounds like the word "ad". Say what the letter stands for ("slit width", "force over area") or space symbol letters ("a d minus b c"). Say "the letter a" only when the user asks about the letter itself.

## 9. Notation whose structure is lost

Each token can be speakable while the structure is still lost by ear: nested fractions (1/(2πRC)), exponents, integrals with limits, sums, matrices, set-builder notation, P(A|B), N(0, 1), O(n log n), chemical equations with states and arrows, chess and music notation (4/4, ii-V-I), citations (Smith et al., 2020) and legal references (§ 230(c)(1)). Say them in the order a teacher would read them aloud: "one over the quantity two pi R C", "the probability of A given B", "big O of n log n", "section two thirty, part c, paragraph one".

## 10. Words with two pronunciations

Heteronyms: lead, read, live, wind, tear, close, minute, object, record, present, bass, bow, row, Polish, desert, content, invalid, wound. Ambiguous abbreviations: St. (Saint or Street), Dr. (Doctor or Drive), min (minute or minimum), M (mega, milli, million or molar), C (Celsius, coulomb or carbon), K (kelvin or thousand), T (tesla, tera or ton). Rephrase when the context doesn't settle the reading. Only listening can confirm what the voice chose.

## 11. Names and loanwords

Examples: Euler ("oiler"), Cauchy, Leibniz, Riemann, Dijkstra, Nguyen, quinoa, gnocchi, pho. A text reply can't force a voice to say these right. Respell only when the user asks how something is said, or says the voice got it wrong.

## How the skill handles all of this without a list

A list can't cover every term, and the model will phrase things in ways nobody predicted. So the skill uses five general tools:

1. Principle: write the exact words a person would say out loud, spelled the way they'd say them.
2. Read-aloud check: before sending, read the reply the way the voice will, one character at a time, knowing nothing about the subject.
3. Shape rules: a few rules about the shape of the text (groups 1 to 8 above), which apply to any term in any subject.
4. Escape hatch: when unsure how something is said, use the full name or rephrase around it.
5. Feedback loop: when the user says a word came out wrong, respell it for the rest of the conversation.

The grader works the same way: `grade_speakable.py` checks the shape of a reply, so a new test case from any subject needs no new grader code.

What text rules can't fix: groups 10 and 11, and any case where the voice engine itself misreads a plain word. The full fix would be a speech-markup or pronunciation-dictionary option in the voice app, which a skill can't control.
