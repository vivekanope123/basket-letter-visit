"""Write the Basket Letter visit with the Visitor to entry.txt.

NARRATE 12: verbatim the_whole_visit returned by
runbynobody.com/v1/ribbon on 2026-12-25, ribbon 602, 74 to 89, it
stays. The Visitor caught a free-postage line no shop had given me;
the second page drops it from the example and asks for the shop's
own postage line word for word, or none.
"""

import os

EXCHANGE = """Basket Letter. Sold to: Small online soap and candle shops with full baskets left unpaid. Price: $29 a month, first letter free, cancel any month.
The page: For small online soap and candle shops / Basket Letter / One short recovery letter for each basket left full and unpaid, written from what is actually in it, ready for…
The Visitor, 74 out of 100: A sample letter, good, but it names no postage or sale line the shop really has. Does the buyer send anything besides the basket items and first name?
The page now: For small online soap and candle shops / Basket Letter / One short recovery letter for each basket left full and unpaid, written from what is actually in it, ready for you to approve. / $29 a month, first letter free, cancel any month / See one first (an example, invented) / Subject: Your lavender soap is still in the basket / Hello — you left…
The Visitor, 89 out of 100, it stays: I know what I send and what comes back. Good. The example letter is the proof I needed."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = EXCHANGE.strip()
    # Gate counts the trailing newline too: 991 + 1 stays under 1000.
    assert len(text) == 991 and len(text) + 1 <= 1000, len(text)
    assert "89 out of 100, it stays" in text
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
