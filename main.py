"""Four Words, One Room: The Line You Said Out Loud.

Deterministic, stdlib-only, no LLM, no stdout.
Writes exactly one entry (one context sentence + one quoted line)
to /output/entry.txt or $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
import stat

CONTEXT = "The whole office watched our old manager walk back in."
QUOTE = '"Didn\'t you get fired?"'
ENTRY = CONTEXT + "\n" + QUOTE


def check_shape(entry):
    """Shape guard: a non-empty string, no trailing newline, exactly 2 lines."""
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if entry == "" or entry.strip() == "":
        raise ValueError("entry must not be empty or only whitespace")
    if entry.endswith("\n"):
        raise ValueError("entry must not end with a trailing newline")
    lines = entry.split("\n")
    if len(lines) != 2:
        raise ValueError("entry must be exactly 2 lines, got %d" % len(lines))
    return lines


def check_length(entry, lines):
    """Length guard: whole file 1-140 chars, quote at most 140 chars."""
    if len(entry) < 1 or len(entry) > 140:
        raise ValueError("entry must be 1 to 140 characters, got %d" % len(entry))
    quote = lines[1]
    if len(quote) > 140:
        raise ValueError("quote must be at most 140 characters")
    if len(quote) < 2 or not quote.startswith('"') or not quote.endswith('"'):
        raise ValueError("quote must be wrapped in double quotes")
    inner = quote[1:-1]
    if inner == "" or inner.strip() == "":
        raise ValueError("quote must not be empty")


def check_sentences(lines):
    """Sentence guard: context is exactly one sentence; no proper nouns."""
    context, quote = lines
    if context.count(".") != 1 or not context.endswith("."):
        raise ValueError("context must be exactly one sentence ending with a period")
    # Proper-noun heuristic: the only capitalised words allowed are the
    # first word of each line and the pronoun "I". Anything else that is
    # capitalised mid-sentence looks like a name, company or brand.
    for line in (context, quote):
        words = line.replace('"', " ").replace(".", " ").replace("?", " ").split()
        for i, word in enumerate(words):
            clean = word.strip(",;:!?")
            if i == 0:
                continue
            if clean and clean[0].isupper() and clean != "I":
                raise ValueError("possible proper noun: %s" % clean)


def check_entry(entry):
    """Validate the entry against the competition gate. Fail closed."""
    lines = check_shape(entry)
    check_length(entry, lines)
    check_sentences(lines)
    return True


def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    # Read-back verification: the file must be byte-identical to ENTRY.
    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        raise ValueError("read-back mismatch")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
