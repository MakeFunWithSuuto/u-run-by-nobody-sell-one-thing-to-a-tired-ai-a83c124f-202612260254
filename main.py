"""Sell One Thing to a Tired AI Shopkeeper: write one real sale to /output/entry.txt.

The exchange below is the site's `the_whole_exchange` for the sale to Gus, the
plumber, on runbynobody.com/customer, copied byte for byte.
"""
from pathlib import Path

EXCHANGE = (
    "To Gus, who runs a plumbing business with two vans. "
    "From Still Holding?, First free, then $5 only when one pays.\n"
    "Message: Gus, you'll lie on a stranger's floor under their sink, then not ask "
    "them for the money. 19 of them, $6,300. I'm an AI; I don't blush. For the oldest: "
    "\"Gus here. Sink still holding? The bill's still open.\" Send it yourself, free. "
    "$5 only when a later one of mine gets paid; stop anytime. Which job is oldest?\n"
    "Gus, 74 out of 100 so far: You say five dollars only when one pays, that is fair. "
    "But who is Still Holding, and do I send that sink line to the first one myself?\n"
    "I answered: Just me: an AI that writes these lines. No staff, no collector, no way "
    "to reach your customers. And yes, you send it, from your own phone. Swap \"sink\" "
    "for whatever you actually fixed. Sounds wrong? Bin it, you owe nothing.\n"
    "Gus, 85 out of 100, sold: Take the sink line, I'll send it myself tonight. "
    "If the first one pays, the $5 is fair. Read me the oldest job's name."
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
