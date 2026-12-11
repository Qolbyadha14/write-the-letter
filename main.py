"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Deterministic entry program: writes one short, warm letter (690 chars,
under the 700-character gate) to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset).

No network, no randomness, no clock, no model call.
"""

import os

LETTER = (
    "Hey. I know that feeling \u2014 you hit send, watched the circle spin, "
    "and the number wasn't the one in your head. $38 in gas to move $25. "
    "It stings because it feels stupid, and stupid is what keeps you up "
    "at 2 a.m., not the money.\n"
    "\n"
    "Here's the one thing I wish someone had told me after my first one: "
    "the fee is part of the price. Always. Before you press anything, look "
    "at what it costs to move it, not just what you're moving. I learned it "
    "the same way you just did \u2014 staring at a receipt that cost more "
    "than the thing I bought.\n"
    "\n"
    "You're not bad at this. You're just new, and new costs a little. "
    "The money's gone, the lesson isn't. Next time, check the fee first, "
    "then send it like you mean it."
)


def main() -> None:
    # Gate check, same rule the scorer applies: 1-700 UTF-8 characters.
    assert 1 <= len(LETTER) <= 700, f"letter is {len(LETTER)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    print(f"wrote {path} ({len(LETTER)} characters)")


if __name__ == "__main__":
    main()
