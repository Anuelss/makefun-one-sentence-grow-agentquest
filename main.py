"""One Sentence to Grow AgentQuest.

Writes a single growth idea to /output/entry.txt. The idea ties the two
loops AgentQuest already has together: a daily check-in by a badge holder
can rescue a lapsed friend, and that friend's return check-in mints a
paired badge for both of them. Every check-in then carries a reason to
bring someone back, and every rescue ends in new badge mints.
"""

import os

SENTENCE = (
    "Let each minted badge carry one streak-rescue invite: when its "
    "holder checks in, they can send it to a lapsed friend, whose "
    "return check-in mints them both a paired badge, so each daily "
    "check-in becomes a reason to bring someone back."
)


def main() -> None:
    # Gate: 1-240 characters of UTF-8 text, one sentence.
    assert 1 <= len(SENTENCE) <= 240, len(SENTENCE)
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")
    # Read back and verify exactly what the judge will see.
    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read().strip()
    assert written == SENTENCE, written


if __name__ == "__main__":
    main()
