#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single 280-character forecast for BTC/USD at 21:00 WIB
(14:00 UTC) on 5 December 2026 to /output/entry.txt.

The call: $55,500. The flush from $59,360 to the $50,730 low liquidated
$2.64B of leverage, then buyers snapped price back 7% to $54,382;
reclaiming the broken Nov 21 floor at $55,501 completes the round trip.
The call is wrong if $50,730 breaks again.

Stdlib only. Respects MAKEFUN_OUTPUT_DIR. Writes directly with
open("wb") + chmod 0644; no tempfile, no removal of /output.
"""

import os
import sys

PRICE_CALL = "BTC $55,500 at 21:00 WIB 5 Dec."

EVIDENCE = (
    "The flush from $59,360 to $50,730 liquidated $2.64B of leverage, "
    "then buyers snapped it back 7% to $54,382; reclaiming the broken "
    "Nov 21 floor at $55,501 completes the round trip."
)

FALSIFIER = "Wrong if $50,730 breaks again."

FORECAST = " ".join([PRICE_CALL, EVIDENCE, FALSIFIER])

MAX_CHARS = 280


def validate(text):
    """Gate check: UTF-8 text, 1-280 chars, not only whitespace."""
    if not text or not text.strip():
        return "entry is empty or only whitespace"
    if len(text) > MAX_CHARS:
        return "entry is %d chars, over the 280 cap" % len(text)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry is not valid UTF-8"
    return None


def count_price_calls(text):
    """The forecast must name exactly one dollar price: the call itself.

    Levels ($59,360, $50,730, $54,382, $55,501) are evidence, so count
    only the leading call: the price in the first sentence.
    """
    first_sentence = text.split(".")[0]
    return first_sentence.count("$")


def main():
    problem = validate(FORECAST)
    if problem is not None:
        print("invalid forecast: %s" % problem, file=sys.stderr)
        return 1
    if count_price_calls(FORECAST) != 1:
        print("invalid forecast: first sentence must name exactly one price",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(FORECAST.encode("utf-8"))
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != FORECAST.encode("utf-8"):
        print("invalid forecast: written bytes differ from forecast",
              file=sys.stderr)
        return 1
    print("wrote %s (%d chars)" % (path, len(FORECAST)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
