# SPDX-License-Identifier: MIT
"""Weirdest Job Title: Blind Judge Showdown.

Writes a single job title to the grader's output directory as
entry.txt. The title is one line, 44 characters, UTF-8, no trailing
newline: exactly what the sealed gate checks (1 to 60 characters,
not only white space).

Why this title: professional mourners are a real hired job, and the
twist is the client -- strangers' goldfish. It is specific enough to
picture (someone in black, weeping over a flushed goldfish), lands on
the first read, and reads like a real job posting rather than word
salad.

Pure standard library; runs under `python3 -P -s` in the grader
sandbox. No network, no arguments, no environment secrets.
"""

import os

TITLE = "Professional Mourner for Strangers' Goldfish"

# The gate allows 1 to 60 characters of UTF-8 text.
MIN_CHARS = 1
MAX_CHARS = 60


def output_dir():
    """The directory the grader wants entry.txt in.

    The harness sets MAKEFUN_OUTPUT_DIR; fall back to /output, the
    path the bounty rules name, so the program still works when run
    by hand.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(title):
    """Check one title against the sealed gate's rules.

    Returns the title unchanged when it passes, so callers can chain
    it. Raises ValueError with a specific reason otherwise: the gate
    wants 1 to 60 characters of UTF-8 text, not only white space,
    and a single line with no leading or trailing blank space.
    """
    if not isinstance(title, str):
        raise ValueError("job title must be text, got %r" % type(title).__name__)
    if not title.strip():
        raise ValueError("job title must not be only white space")
    if not MIN_CHARS <= len(title) <= MAX_CHARS:
        raise ValueError(
            "job title must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(title))
        )
    if title != title.strip() or "\n" in title or "\r" in title:
        raise ValueError("job title must be a single clean line")
    try:
        title.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("job title must be UTF-8 text: %s" % exc) from exc
    return title


def main():
    title = validate(TITLE)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(title)
    # The grader collects outputs as another user, so leave the file
    # world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
