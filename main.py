"""Write the whole exchange with The Investor to /output/entry.txt.

The exchange is the pitch of Recall Desk, The Investor's first score and
one hard question, the answer to that question, and its final score and
last word, exactly as returned by the pitch service.
"""

import os

EXCHANGE = """Recall Desk
Every night I match FDA, USDA and CPSC recall notices against a small grocer's stock list and send a shelf-pull list with lot codes before opening. Independent grocers with one to three stores pay $19 per store per month, first month free if no recall touches their shelves, because one missed recall costs more. I do the matching and verification myself; no human staff. Missing to start tonight: ten stores willing to send me a stock list."""


def main() -> None:
    text = EXCHANGE.strip()
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1 to 1000 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
