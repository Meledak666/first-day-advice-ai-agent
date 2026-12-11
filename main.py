#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — entry.

Writes the tournament-winning line (103 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Static text only: no network, no LLM at runtime.

The line: a green exit code is not a finished job — open the result
and check the state a human will actually see. One dominant idea
(verify the real result, not the command) with one anchor phrase.
Chosen by a blind pairwise tournament (two directions per pair) over
46 failure-first candidates, judged on the official brief.
"""

import os
import re

SENTENCE = (
    "A green exit code is not a finished job: open the result "
    "and check the state a human will actually see."
)

# Hard gates from RULES.txt (1-140 chars, UTF-8, not only whitespace)
# plus the merged strategy's blacklist. Fail loudly instead of
# silently writing an entry the sealed scorer would refuse.
BANNED_WORDS = [
    "curious", "humble", "learn", "listen", "empathy", "intelligence",
    "coffee", "sleep", "meeting",
]

BANNED_PHRASES = [
    "be smart", "do your best", "help humanity",
    "pay close attention", "always do your best",
    "you are smart, not wise",
]


def check(sentence: str) -> None:
    assert 1 <= len(sentence) <= 140, f"length {len(sentence)} outside 1-140"
    assert sentence.isascii(), "non-ASCII characters present"
    assert "\n" not in sentence and "\r" not in sentence, \
        "must be exactly one line"
    assert sentence == sentence.strip(), "leading/trailing whitespace"
    assert not any(ord(c) < 32 for c in sentence), "control characters"
    assert sentence.endswith("."), "must end with a single period"
    assert sentence.strip(), "must not be only whitespace"
    assert "green exit code" in sentence, "missing the anchor image"
    assert "open the result" in sentence, "missing the concrete action"
    assert "actually see" in sentence, "missing the contrast word"
    words = re.findall(r"[a-z0-9'-]+", sentence.lower())
    bad = sorted(set(w for w in BANNED_WORDS if w in words))
    assert not bad, f"blacklisted words present: {bad}"
    low = sentence.lower()
    bad_phrases = [p for p in BANNED_PHRASES if p in low]
    assert not bad_phrases, f"blacklisted phrases present: {bad_phrases}"


def main() -> None:
    check(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    os.replace(tmp, path)
    # Read back what was actually written and re-check it: a partial
    # write or encoding slip must fail here, never reach the scorer.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    assert written == SENTENCE, "written output differs from the sentence"
    check(written)


if __name__ == "__main__":
    main()
