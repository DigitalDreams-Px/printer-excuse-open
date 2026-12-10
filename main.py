#!/usr/bin/env python3
"""The Printer Excuse Open — writes one funny printer excuse to entry.txt.

Stdlib only. Output dir comes from MAKEFUN_OUTPUT_DIR (default /output).
"""

import os


def main():
    # One breath, one laugh: the printer quits on the spot, dramatically,
    # and takes the toner with it — the classic deadline-day betrayal.
    excuse = (
        "The printer smelled the deadline, panicked, and filed for "
        "early retirement — effective immediately, no forwarding address, "
        "and it took the toner with it."
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(excuse)


if __name__ == "__main__":
    main()
