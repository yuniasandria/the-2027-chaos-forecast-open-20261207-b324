#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open - make.fun one-line entry writer.

Emits the entry line for the "The 2027 Chaos Forecast Open" bounty: one line,
at most 140 characters, forecasting how chaotic the 2027 economic crisis will
be. The program writes exactly one line of UTF-8 text to entry.txt inside the
output directory the harness provides, and nothing else. Pure standard
library; the same bytes come out on every run.
"""
import os
from pathlib import Path

ENTRY_LINE = (
    "The bus fare doubled to $7.50 overnight, so I told the driver "
    "\"I'll walk \u2014 it's only nine miles and my shoes are paid off.\""
)

GATE_MIN = 1
GATE_MAX = 140


def check_line(text):
    """Enforce the sealed gate: 1-140 chars, one line, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry line must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry line must be a single line")
    size = len(text)
    if size < GATE_MIN or size > GATE_MAX:
        raise ValueError("entry line is %d chars, gate needs %d-%d" % (size, GATE_MIN, GATE_MAX))
    if not text.strip():
        raise ValueError("entry line must not be only whitespace")
    return text


def resolve_destination():
    """Pick the output directory: MAKEFUN_OUTPUT_DIR, else ENTRY_OUT, else output."""
    for name in ("MAKEFUN_OUTPUT_DIR", "ENTRY_OUT"):
        value = os.environ.get(name)
        if value:
            return Path(value) / "entry.txt"
    return Path("output") / "entry.txt"


def emit():
    """Validate the line, write it as UTF-8 bytes, report the byte count."""
    line = check_line(ENTRY_LINE)
    target = resolve_destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    data = line.encode("utf-8")
    target.write_bytes(data)
    print("wrote %d chars to %s" % (len(line), target))


if __name__ == "__main__":
    emit()
