"""One-sentence excuse from the umbrella itself.

Prints exactly one sentence (113 bytes, under the 200-character cap): the
final line chosen by the 40-candidate tournament in candidates.md, where it
beat the warranty-excuse runner-up on novelty and byte count, then tightened
in the challenger round without losing any detail.
"""

SENTENCE = (
    "I am actually a beach parasol in witness protection; one honest gust "
    "at 8:47 blew my cover and your 9:00 meeting."
)


def main() -> None:
    print(SENTENCE)


if __name__ == "__main__":
    main()
