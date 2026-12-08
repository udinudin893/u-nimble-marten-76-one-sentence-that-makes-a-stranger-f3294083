"""One sentence that makes a stranger smile.

Writes a single original sentence to <OUTPUT_DIR>/entry.txt
(default /output). Pure Python 3 standard library: no dependencies,
no network access, no randomness -- fully deterministic.
"""

import os

LINE = (
    "You have the exact energy of someone who always finds the "
    "good parking spot, and I hope today proves it again."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, "sentence must be 1..280 characters"
    assert LINE == LINE.strip(), "no leading/trailing whitespace"
    assert LINE.count(".") == 1, "exactly one sentence"
    assert "http" not in LINE and "://" not in LINE, "no links allowed"

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"Wrote {len(LINE)}-character sentence to {path}")


if __name__ == "__main__":
    main()
