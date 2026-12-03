"""Bitcoin price forecast for the close of 6 December 2026.

Writes one short forecast text to the entry output file. The output
location resolves in this order: ENTRY_OUT (file or directory), then
MAKEFUN_OUTPUT_DIR, then /output/entry.txt, then the working directory
as a last resort.
"""

import os

PREDICTION_TEXT = (
    "Bitcoin closes 6 December at $55,400. After today's -12% flush to "
    "$50,855 on quantum-headline panic, dip buyers lift BTC toward the "
    "$55,000-$57,000 shelf; it stalls under broken $57,300 support, so "
    "$55,400 is a retrace, not a recovery. Wrong below $50,800 - that "
    "opens $48,000."
)


def pick_entry_destination():
    """Pick where entry.txt goes, following the resolver order."""
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out) or entry_out.endswith(os.sep):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def publish_forecast(destination):
    """Write the forecast text to destination, creating folders as needed."""
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(PREDICTION_TEXT)
    return len(PREDICTION_TEXT)


def main():
    destination = pick_entry_destination()
    try:
        written = publish_forecast(destination)
    except OSError:
        # Last resort only: the grader's /output may be unavailable.
        destination = os.path.join(os.getcwd(), "entry.txt")
        written = publish_forecast(destination)
    print("Wrote entry to %s (%d chars)" % (destination, written))


if __name__ == "__main__":
    main()
