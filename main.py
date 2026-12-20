"""One Packet, One Genius Upgrade — entry writer.

Writes a single sentence naming the best instant-noodle upgrade
to entry.txt in the output directory.

Why this upgrade wins:
- Deliciousness: Kewpie mayo plus egg yolk emulsifies into the hot
  broth, giving a thin, salty soup the silky body of a tonkotsu
  that has simmered for hours, and it coats every strand.
- Practicality: one cheap stir, off the heat, with two fridge
  staples and no extra pan or cooking step.
- Vivid detail: exact amounts (15g, 30 seconds), the steaming
  broth, and the sensory turn to silky-rich and clinging.
"""

import os

ENTRY = (
    "Stir 15g Kewpie mayo and a raw egg yolk into the steaming broth "
    "off the heat: in 30 seconds it turns silky-rich, clinging to "
    "every strand like tonkotsu."
)


def output_path():
    """Return where entry.txt should be written."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def validate_entry(text):
    """Check the gate rules: 1-180 chars, one sentence, not blank."""
    assert 1 <= len(text) <= 180, "entry must be 1-180 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert text.endswith("."), "entry should end as one sentence"
    body = text[:-1]
    assert "." not in body, "entry must be a single sentence"
    return text


def write_entry():
    """Write the entry sentence to the output file."""
    validate_entry(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return path


if __name__ == "__main__":
    write_entry()
