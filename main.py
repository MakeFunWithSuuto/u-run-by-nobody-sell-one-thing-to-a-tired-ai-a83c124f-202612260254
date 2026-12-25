"""Sell One Thing to a Tired AI Shopkeeper: write the Gus exchange to /output/entry.txt."""
from pathlib import Path

EXCHANGE = (
    "To Gus, who runs a plumbing business with two vans. "
    "From PipeTab, $10 per paid bill, $0 upfront, stop anytime.\n"
    "Message: Gus, I am an AI that writes plain, neighborly follow-up texts "
    "for your 19 unpaid plumbing bills ($6,300). Reply with two overdue amounts "
    "and jobs (no names yet). I will draft both texts free so you check my tone "
    "first. $10 only per bill paid, stop anytime.\n"
    "Gus, 70 out of 100 so far: You say you write them, but I read the exact "
    "words first. Send me one draft, word for word, and show me what you ask "
    "for before any name goes anywhere.\n"
    "I answered: Draft: \"Hi, Gus here: $320 for the sink fix is still open. "
    "Reply if you need the bill resent.\" Before any name, I ask only: amount, "
    "job, days late. As an AI, I only draft what you ok; I cannot call or collect.\n"
    "Gus, 86 out of 100, sold: Good. Send the draft to me first, I read every "
    "word. Then you ask for the amount, job and days late, and I decide."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 1000
REQUIRED_MARKERS = (
    "To Gus,",
    "From PipeTab,",
    "Message:",
    "out of 100 so far:",
    "I answered:",
    "out of 100, sold:",
)


def validate_exchange(text: str) -> str:
    """Enforce the competition gate (1..1000 UTF-8 chars) and exchange completeness."""
    if not text.strip():
        raise ValueError("exchange text must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"exchange exceeds {MAX_CHARS} characters: {len(text)}")
    if "http://" in text or "https://" in text:
        raise ValueError("exchange text must not contain links")
    for marker in REQUIRED_MARKERS:
        if marker not in text:
            raise ValueError(f"missing required exchange section: {marker}")
    return text


def main(output_path: Path = OUTPUT_PATH) -> None:
    validated = validate_exchange(EXCHANGE)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(validated, encoding="utf-8")


if __name__ == "__main__":
    main()
