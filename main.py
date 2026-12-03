"""Entry for the make.fun bounty "The Router's Alibi".

Prints the router's one-line excuse for dropping the connection at the
worst possible moment: mid-answer in a job interview, when it decided to
pull the plug "to save" its owner — and is still blinking orange in the
corner, pretending that was the plan all along.
"""

import os
from pathlib import Path

ENTRY = "I heard 'tell me about yourself' a third time and pulled the plug to save you — you're welcome, I'm still blinking orange in the corner."


def main() -> None:
    stripped = ENTRY.strip()
    assert 1 <= len(stripped) <= 140, f"entry length {len(stripped)} outside gate 1-140"
    assert "\n" not in stripped and "\r" not in stripped, "entry must be a single line"
    print(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
