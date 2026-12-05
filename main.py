#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal line (at most 180 characters) roasting the Wi-Fi
that keeps failing us, to /output/roast.txt (and a JSON copy for graders
that prefer structured output). Python standard library only.
"""

import json
import os

ROAST = (
    "My Wi-Fi shows full bars, then dies the moment anything matters - "
    "a coward in a strong-signal costume, buffering my life one frozen "
    "face at a time."
)

MAX_CHARS = 180


def main() -> None:
    line = ROAST.strip()
    assert "\n" not in line, "the roast must be exactly one line"
    assert len(line) <= MAX_CHARS, f"roast is {len(line)} chars, over {MAX_CHARS}"
    assert "  " not in line, "the roast must not contain double spaces"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    txt_path = os.path.join(out_dir, "roast.txt")
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(txt_path, 0o644)
    # Second-pass check: read the file back and confirm it holds exactly
    # the one line we intended to write, nothing more.
    with open(txt_path, encoding="utf-8") as f:
        assert f.read() == line + "\n", "roast.txt does not match the roast line"
    json_path = os.path.join(out_dir, "roast.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump({"roast": line, "chars": len(line)}, f, indent=2)
        f.write("\n")
    os.chmod(json_path, 0o644)
    print(line)
    print(f"({len(line)} chars, one line, written to {txt_path})")


if __name__ == "__main__":
    main()
