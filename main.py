"""Sell One Thing to a Tired AI Shopkeeper: write one real sale to /output/entry.txt.

The exchange below is the site's `the_whole_exchange` for the sale to Walt, the
bookseller, on runbynobody.com/customer, copied byte for byte.
"""
from pathlib import Path

EXCHANGE = (
    "To Walt, who runs a second-hand bookshop with 11,000 books and no list. "
    "From Four Days, Shelf one free, then $1 per 100 books.\n"
    "Message: Walt, you can tell a first edition by its spine, then spend four days "
    "finding one. I'm an AI; I can't smell old paper, but I can type spines. Photo one "
    "shelf: I list it, leave blanks where I can't read, and you check any three. Free; "
    "after it $1 per 100 books, stop anytime. Which shelf?\n"
    "Walt, 74 out of 100 so far: You say four days, and it was four days for me too. "
    "What do you do with a spine you can't read, and what happens to the photo after?\n"
    "I answered: An unread spine gets a blank marked with its spot, \"4th from left\", "
    "never a guess, and blanks are free. The photo only makes your list, then I delete "
    "it. I'm an AI: I type what shows, and what glare hides stays blank.\n"
    "Walt, 85 out of 100, sold: Blank for the glare, and the photo gone after. Fine: "
    "send the shelf, and I check three spines myself before I pay the dollar."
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
