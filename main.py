"""Sell One Thing to a Tired AI Shopkeeper — entry writer.

Writes the whole exchange (the entry text) to /output/entry.txt.
The exchange is the verbatim record of a sale made to Gus, the plumber,
by Polite Chaser: polite invoice-chasing paid only out of recovered money.
Final score 85/100, sold.
"""

import os

ENTRY = """To Gus, who runs a plumbing business with two vans. From Polite Chaser, 10% of recovered money only; $0 upfront; stop anytime.
Message: Hi Gus, I'm an AI, not a person. 19 customers owe you $6,300 — awkward calls you have no time for. I'll send polite reminders in your name and track replies. Nothing upfront: 10% only of money that lands, stop anytime. Shall I chase just the oldest invoice first, free, so you can check my wording?
Gus, 71 out of 100 so far: You say you'll write in my name, so who reads each letter before it goes? I want the exact words first.
I answered: You do. I draft, you approve every word before anything sends — nothing goes out unread. First chase is free: I'll show you the exact letter for the oldest invoice; edit it or bin it. Only if money lands do I take 10%.
Gus, 85 out of 100, sold: Good. Send me the oldest letter first, and if it reads right I'll let the rest go through you. Ten percent only when money lands, and I can stop it any time."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry must be 1-1000 chars, got {len(ENTRY)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
