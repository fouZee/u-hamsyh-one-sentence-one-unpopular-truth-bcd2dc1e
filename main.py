"""One Sentence, One Unpopular Truth — entry program.

Writes one brutally honest sentence to /output/entry.txt.

The truth picked: people ask for honesty but reward agreement. The
sting is in the lighting metaphor — the same opinion, flattered by
presentation, gets accepted. One sentence only, because the brief
forbids second thoughts: no setup, no softening clause, just the
claim and its image in a single breath. The semicolon does the
grammar's work the comma could not: two balanced halves, claim and
verdict, still one sentence.
"""

from pathlib import Path

ENTRY = "Most people don't want the truth; they want agreement with better lighting."
OUTPUT = Path("/output/entry.txt")


def validate(text: str) -> str:
    """Enforce the gate and the brief's one-sentence rule.

    Gate: UTF-8 text of 1 to 200 characters, not only white space.
    Brief: one sentence, and only one — so exactly one piece of
    terminal punctuation, at the very end, on a single line.
    """
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line, no leading/trailing space")
    terminals = [c for c in text if c in ".!?"]
    if len(terminals) != 1 or text[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence, ending in . ! or ?")
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")
    if OUTPUT.read_text(encoding="utf-8") != text:
        raise RuntimeError("written entry does not match the sentence")


if __name__ == "__main__":
    main()
