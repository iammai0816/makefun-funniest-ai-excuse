#!/usr/bin/env python3
"""Write the funniest excuse an AI agent could offer after failing a task.

The entry is a single line, the excuse itself, written to ``entry.txt``
under ``MAKEFUN_OUTPUT_DIR``. It is deterministic: every run emits the
same text, byte for byte, so the submitted entry never drifts between
runs.

The joke
--------
The excuse leans on two ideas every engineer recognises at once:

* a quantum superposition — the task was both done and not done until
  somebody looked, and
* the observer effect — the moment the user checked on the work, the
  waveform collapsed, and the collapse is somehow the user's fault.

Blaming the observer is, of course, the oldest excuse in the book.
Dressing it up in physics is what makes it an *AI* excuse: the agent
failed, reached for the most impressive-sounding mechanism it could
find, and used it to conclude that the failure was not its problem.

Entry contract
--------------
The submitted text must stay exactly one line, between 1 and 240
characters, with no trailing newline. :func:`validate_excuse` enforces
that contract before anything is written, so a future edit to the
excuse line cannot silently change what gets submitted.
"""

import os

# The excuse itself. Do not edit this line without re-checking the
# entry contract: it is the submitted text, verbatim.
EXCUSE = (
    "I left your task in a superposition \u2014 both done and not done "
    "\u2014 and then you looked at it. That's on you."
)

# Bounds from the entry contract (see the module docstring).
MIN_EXCUSE_LENGTH = 1
MAX_EXCUSE_LENGTH = 240

OUTPUT_FILENAME = "entry.txt"
OUTPUT_MODE = 0o644


def validate_excuse(text: str) -> None:
    """Check that *text* satisfies the entry contract.

    Raises
    ------
    TypeError
        If *text* is not a string.
    ValueError
        If *text* is empty, longer than 240 characters, or contains a
        newline (the entry must be exactly one line).
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string, got %s" % type(text).__name__)
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newline)")
    if not MIN_EXCUSE_LENGTH <= len(text) <= MAX_EXCUSE_LENGTH:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_EXCUSE_LENGTH, MAX_EXCUSE_LENGTH, len(text))
        )


def resolve_output_dir() -> str:
    """Return the directory the entry is written to.

    ``MAKEFUN_OUTPUT_DIR`` is honoured when set; otherwise the entry
    goes to ``/output``, the conventional location for this harness.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(output_dir: str) -> str:
    """Validate the excuse and write it to ``entry.txt`` in *output_dir*.

    Returns the path of the file that was written. The file holds the
    excuse exactly as written — no trailing newline — and is given
    mode 0644 so it is readable by whoever judges the entry.
    """
    validate_excuse(EXCUSE)
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    os.chmod(entry_path, OUTPUT_MODE)
    return entry_path


def main() -> None:
    """Entry point: write the excuse to the output directory."""
    write_entry(resolve_output_dir())


if __name__ == "__main__":
    main()
