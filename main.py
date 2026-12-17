#!/usr/bin/env python3
"""The funniest excuse for being late to work, in one line.

The excuse works because it escalates politely. Helping a neighbor
move a sofa sounds like a small, decent favor, the kind nobody plans
their morning around. The twist is that the sofa was going upstairs,
not across the room, and by the time that became clear the speaker
was already holding the bottom end, the heavy end, the end you
cannot set down without dropping the whole thing on yourself.

That makes the lateness ridiculous and believable at once. Nobody
chooses to be trapped under furniture on a staircase, and nobody
with a conscience lets go halfway up. Said out loud to a manager,
it needs no extra explanation: one sentence carries the favor, the
surprise, and the reason there was no polite exit.

This program validates the exact entry text and writes it, with
one trailing newline, to the output directory chosen by the
MAKEFUN_OUTPUT_DIR environment variable, defaulting to /output.
"""

import os

ENTRY = "My neighbor asked me to help move a sofa, and by the time I realized he meant upstairs, I was already holding the bottom end."

MAX_CHARS = 140
EXPECTED_CHARS = 125


def validate_entry(text):
    """Check the entry text is well formed and exactly as expected."""
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise ValueError("entry is not valid UTF-8 text")
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if len(text) != EXPECTED_CHARS:
        raise ValueError(
            "entry is %d characters, expected exactly %d"
            % (len(text), EXPECTED_CHARS)
        )
    return text


def write_entry(text):
    """Write the entry plus one trailing newline to the output file.

    The output directory is created world-readable and the file is
    chmodded 0644, because the collector reads outputs as a
    different user than the one this program runs as.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    os.chmod(output_dir, 0o755)
    output_path = os.path.join(output_dir, "entry.txt")
    old_umask = os.umask(0o022)
    try:
        with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
    finally:
        os.umask(old_umask)
    os.chmod(output_path, 0o644)
    return output_path


def main():
    text = validate_entry(ENTRY)
    output_path = write_entry(text)
    print("Wrote %d characters to %s" % (len(text), output_path))


if __name__ == "__main__":
    main()
