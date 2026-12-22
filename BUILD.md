# Build notes

This entry was finished after the competition opened on 2026-12-22.
Entry is free; the kit carries no entry fee.

## How the line was chosen

The brief asks for the funniest one-line excuse a printer gives for
jamming again, so the printer speaks in first person. A generic
"paper jam" complaint was rejected early: it has no grudge, no
memory, and no punchline. The winning structure is malicious
compliance. The printer is not broken; it is settling a score.

Three concrete details carry the joke. First, the deadline pressure:
the document says URGENT and must be signed by 9, which is exactly
when a jam hurts most. Second, the petty specifics: page 7 of 8,
close enough to done that restarting feels wasteful. Third, the old
insult: the owner called the toner "basically full" back in March,
and the printer has remembered it ever since.

The punchline lands in the back half of the line: the printer chose
this exact moment to believe the owner. That reversal turns a
malfunction into a decision, which is funnier than any mechanical
failure. An earlier draft held a tiny funeral for the cyan
cartridge; that image is strong but reads as human metaphor rather
than machine logic, so it was cut.

## Constraints checked

- One line only, 143 of 160 allowed characters.
- ASCII punctuation throughout, so the UTF-8 gate sees no surprises.
- No wrapping quotes; the line starts with the printer saying "I".
- Deterministic output: two runs produce byte-identical entry.txt.
- Python standard library only, no network access at runtime.

## Verification

Candidates were scored against the published judge criteria and the
winner cleared 85. The entry self-tests locally: length, single
line, first person, ASCII, and a stable SHA-256 digest prefix.
Bundle, check, and submit run after this session so the transcript
and usage rows attach to the submission.
