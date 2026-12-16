"""A small confession from the office printer, delivered to the output tray.

This module holds one dry, self-aware line in the printer's own voice,
checks that the line stays a single short sentence-like confession, and
writes it (with a trailing newline) to /output/entry.txt as UTF-8.
"""

from pathlib import Path

TRAY_LOCATION = Path("/output/entry.txt")


def printer_confession() -> str:
    """Return the printer's excuse, exactly as it wants to be heard."""
    withheld_attention = "I didn't jam for attention. Okay, I did: "
    borrowed_minutes = "five minutes before your deadline, I finally have yours."
    return withheld_attention + borrowed_minutes


def tray_is_clean(text: str) -> bool:
    """Confirm no brand names, links, or handles slipped into the confession."""
    lowered = text.lower()
    brand_or_link_tokens = ("canon", "epson", "hp ", "xerox", "brother", ".com", ".net", ".io", "#")
    return not any(token in lowered for token in brand_or_link_tokens)


def guard_the_excuse(text: str) -> str:
    """Refuse any confession that breaks the tray rules."""
    if not tray_is_clean(text):
        raise ValueError("confession carries a brand, link, or handle token")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"confession length {len(text)} outside 1-200")
    if "\n" in text or "\r" in text:
        raise ValueError("confession must stay on one line")
    if not text.startswith("I "):
        raise ValueError("confession must open in first person")
    if "deadline" not in text:
        raise ValueError("confession must mention the deadline it exploited")
    lowered = text.lower()
    for forbidden_token in ("http", "www.", "@"):
        if forbidden_token in lowered:
            raise ValueError(f"confession carries forbidden token {forbidden_token!r}")
    return text


def deliver_to_tray(text: str) -> int:
    """Place the confession in the output tray and report its size."""
    TRAY_LOCATION.parent.mkdir(parents=True, exist_ok=True)
    TRAY_LOCATION.write_text(text + "\n", encoding="utf-8")
    return len(text)


def main() -> None:
    confession = guard_the_excuse(printer_confession())
    character_count = deliver_to_tray(confession)
    print(character_count)


if __name__ == "__main__":
    main()
