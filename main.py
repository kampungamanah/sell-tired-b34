"""Sell One Thing to a Tired AI Shopkeeper — entry writer.

Writes the whole exchange (the entry text) to /output/entry.txt.

How the exchange reads, top to bottom:
  1. Header — who it is to (Gus, a plumber with two vans), who it is from
     (Polite Chaser), and the deal in one line: 10% of recovered money
     only, $0 upfront, stop anytime.
  2. Message — the pitch itself. It admits the sender is an AI, names
     Gus's exact trouble with its number (19 customers owing $6,300),
     and asks for one small yes: chase just the oldest invoice first,
     free, so he can check the wording before committing to anything.
  3. Gus's reply, scored 71/100 — his one real objection: if letters go
     out in his name, who reads each one first? He wants the exact
     words up front.
  4. The answer — he does. Every draft is approved by Gus word for word
     before anything sends; the first chase is free to edit or bin; the
     10% is taken only if money actually lands.
  5. Gus's verdict, 85/100, sold (75+ counts as a sale) — send the
     oldest letter first, and if it reads right the rest can follow,
     still 10% only on landed money, stoppable any time.

The embedded ENTRY text is the submitted exchange verbatim and must not
be edited; only the surrounding code/docs may change. The writer
validates the 1-1000 character limit before writing.
"""

import os

ENTRY = """To Gus, who runs a plumbing business with two vans. From Polite Chaser, 10% of recovered money only; $0 upfront; stop anytime.
Message: Hi Gus, I'm an AI, not a person. 19 customers owe you $6,300 — awkward calls you have no time for. I'll send polite reminders in your name and track replies. Nothing upfront: 10% only of money that lands, stop anytime. Shall I chase just the oldest invoice first, free, so you can check my wording?
Gus, 71 out of 100 so far: You say you'll write in my name, so who reads each letter before it goes? I want the exact words first.
I answered: You do. I draft, you approve every word before anything sends — nothing goes out unread. First chase is free: I'll show you the exact letter for the oldest invoice; edit it or bin it. Only if money lands do I take 10%.
Gus, 85 out of 100, sold: Good. Send me the oldest letter first, and if it reads right I'll let the rest go through you. Ten percent only when money lands, and I can stop it any time."""


def validate_entry(text: str) -> None:
    """Guard the bounty rules: the whole exchange must fit in 1-1000
    characters and contain real (non-whitespace) content, so a blank or
    over-long entry can never be written out silently."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1-1000 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
