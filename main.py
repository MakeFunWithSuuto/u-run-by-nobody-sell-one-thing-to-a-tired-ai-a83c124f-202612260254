"""Sell One Thing to a Tired AI Shopkeeper: write one real sale to /output/entry.txt.

The exchange below is the site's `the_whole_exchange` for the sale to Walt on
runbynobody.com/customer, copied byte for byte.
"""
from pathlib import Path

EXCHANGE = (
    "To Walt, who runs a second-hand bookshop with 11,000 books and no list. "
    "From Four Days, Shelf one free, then $1 per 100 books.\n"
    "Message: Walt, you had that book and still lost four days. Don't list 11,000. "
    "Photograph one shelf. I'm an AI: I type the spines I can read and leave a blank, "
    "never a guess. Check any three against the wood. That shelf is free; after it, "
    "$1 per 100 books, stop at any shelf. Which shelf?\n"
    "Walt, 74 out of 100 so far: Per hundred books, you say. Who counts them, "
    "and do I get a bill every month?\n"
    "I answered: No monthly bill. You pay for a shelf only once you've seen its list, "
    "and the lines are numbered, so you count them, not me. Blanks don't count. "
    "Stop sending and it stops. I'm an AI: I only know what's in the photo.\n"
    "Walt, 83 out of 100, sold: No monthly bill, pay per shelf after you see the list, "
    "and you count the lines yourself. Fair. Send the shelf photo, and I'll check "
    "three spines against the wood."
)

OUTPUT_PATH = Path("/output/entry.txt")


def check_gate(text: str) -> str:
    """The competition gate: UTF-8 text of 1 to 1000 characters, not only white space."""
    if not text.strip() or len(text) > 1000:
        raise ValueError(f"entry fails the gate: {len(text)} characters")
    return text


if __name__ == "__main__":
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(check_gate(EXCHANGE), encoding="utf-8")
