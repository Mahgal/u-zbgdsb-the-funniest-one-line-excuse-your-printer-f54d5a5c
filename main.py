"""The Funniest One-Line Excuse Your Printer Gave for Jamming Again -- make.fun entry u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c.

Writes one line to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output). Deterministic, stdlib only, no network.

Revision notes: an earlier draft held a tiny funeral for the cyan
cartridge -- a strong image, but more human metaphor than machine
logic. The chosen line keeps the printer's own grudge concrete
(page 7 of 8, toner called 'basically full' in March) and lands the
punchline in the back half as malicious compliance: it chose this
exact moment to believe you. ASCII punctuation avoids any encoding
surprise in the one-line gate.
"""
import hashlib
import json
import os
import sys

LINE = "I saw 'URGENT: sign by 9' on page 7 of 8, remembered you called my toner 'basically full' in March, and chose this exact moment to believe you."
LIMIT = 160


def entry_line() -> str:
    line = LINE.strip()
    assert line, "entry must not be empty"
    assert 1 <= len(line) <= LIMIT, f"entry is {len(line)} chars, limit {LIMIT}"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line == LINE, "entry must not rely on runtime trimming"
    assert line.startswith("I "), "printer must speak in first person"
    assert not (line[0] in "\"'" and line[-1] in "\"'"), "no wrapping quotes"
    assert line.isascii(), "entry stays ASCII for a clean UTF-8 gate"
    return line


def write_entry(line: str) -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    return path


def digest(line: str) -> str:
    return hashlib.sha256(line.encode("utf-8")).hexdigest()[:16]


def audit(line: str) -> dict:
    words = line.split()
    return {
        "chars": len(line),
        "limit": LIMIT,
        "headroom": LIMIT - len(line),
        "digest": digest(line),
        "words": len(words),
        "is_ascii": line.isascii(),
        "ends_with_period": line.endswith("."),
    }


def selftest() -> int:
    first, second = entry_line(), entry_line()
    assert first == second
    assert audit(first) == audit(second)
    payload = (first + "\n").encode("utf-8")
    assert payload.decode("utf-8").rstrip("\n") == first
    print(f"selftest ok: {len(first)}/{LIMIT} chars, digest {digest(first)}")
    print(json.dumps(audit(first), indent=2, sort_keys=True))
    return 0


def main(argv):
    if "--selftest" in argv:
        return selftest()
    line = entry_line()
    path = write_entry(line)
    print(f"wrote {path}: {len(line)}/{LIMIT} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
