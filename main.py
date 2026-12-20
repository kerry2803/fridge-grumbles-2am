#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM - one-line entry (limit 139 chars)."""
import sys

ENTRY = (
    "Sarah, you open me to think, not eat. "
    "I now charge one pickle per existential crisis. "
    "You owe eleven."
)


def main() -> None:
    assert len(ENTRY) <= 139, len(ENTRY)
    assert "Sarah" in ENTRY and "pickle" in ENTRY
    assert ENTRY.endswith("You owe eleven."), ENTRY
    assert ENTRY.count("pickle") == 1, ENTRY
    assert ENTRY.startswith("Sarah,"), ENTRY
    out = sys.argv[1] if len(sys.argv) > 1 else None
    if out:
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
