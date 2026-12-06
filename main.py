#!/usr/bin/env python3
"""Best One Line of Python — entry program.

Writes the single line of Python in oneliner.py to /output/entry.txt:
UTF-8, one line, 113 characters (gate: 1-500).

The line itself decodes a JWT's header and payload in one line, no
website needed: paste a token on stdin, get its header and payload
as Python dicts. Standard library only, no network, no randomness,
no environment secrets. Deterministic: the same bytes on every run.
"""

import os

_HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    with open(os.path.join(_HERE, "oneliner.py"), encoding="utf-8") as f:
        line = f.read().rstrip("\n")
    # Gate check, before writing anything.
    assert 1 <= len(line) <= 500, "line must be 1-500 characters"
    assert "\n" not in line, "line must be a single line"
    assert line.strip(), "line must not be only whitespace"
    # The line must run as written: compile it (syntax check only,
    # it reads stdin at runtime, so it is not executed here).
    compile(line, "oneliner.py", "exec")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: keeps the file at the minimum byte count
    # (113 bytes), which wins the official byte-count tie-break,
    # and keeps the output exactly one line under any reader.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    print(f"wrote {path}: {len(line)} characters")


if __name__ == "__main__":
    main()
