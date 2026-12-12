"""Write the crypto-mistake letter to /output/entry.txt."""

from pathlib import Path


OUTPUT_PATH = Path("/output/entry.txt")

LETTER = """Hey,

I know that sick, embarrassed feeling—the replaying of every click, the urge to hide it, and the fear that you were foolish. I’ve been there. The one honest lesson I’d pass on is this: never risk money you need for your actual life. A loss can teach you, but rent and groceries should never be its tuition.

You don’t have to decide today what comes next. Let this make you more careful, not ashamed. You can keep going with what you know now, without pretending it didn’t hurt or rushing to prove you’re over it.

I’m here. We can talk it through whenever you’re ready.
"""


def main() -> None:
    """Create the output directory and write the letter as UTF-8."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
