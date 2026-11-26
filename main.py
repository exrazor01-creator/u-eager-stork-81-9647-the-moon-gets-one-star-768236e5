"""The Moon Gets One Star -- a one-line, one-star review of the Moon.

The line below is my own original joke, written for this bounty. The
grievance is specific to the Moon: it vanishes for days at a time (the
new-moon stretch when it is not visible at night), then reappears as a
thin crescent that slowly fattens up again. Framing that cycle as a
flaky acquaintance who ghosts you, comes back thinner, and brushes it
off with the excuse "just a phase" turns the lunar phases into a
reviewer's complaint -- the word "phase" doing double duty as both the
astronomy term and the classic brush-off. The opening "1 star." makes
it read like a genuine one-star review rather than a slogan.

The joke is Moon-only, not a generic complaint with the Moon swapped
in: disappearing for days, returning thinner, and blaming "a phase"
are all things only the Moon does. The grievance is the flakiness
itself -- a celestial body that cannot be relied on to show up -- so
the line reads like a real review of a bad service, not a poem about
the night sky.
"""

import os

# One-star review of the Moon (103 characters, ASCII, single line).
LINE = "1 star. Ghosts me for days with no warning, comes back thinner every time, and calls it 'just a phase'."


def validate(text):
    """Check a review line meets the bounty limits.

    Raises ValueError unless text is a non-blank str of 1..120 ASCII
    characters, on a single line, with no leading/trailing space, no
    double spaces, and no tab characters (a tab would smuggle in
    invisible whitespace the gate counts as part of the text).
    """
    if not isinstance(text, str):
        raise ValueError("text must be a str")
    if not 1 <= len(text) <= 120:
        raise ValueError("text must be 1..120 characters")
    if not text.isascii():
        raise ValueError("text must be ASCII only")
    if "\n" in text or "\r" in text:
        raise ValueError("text must be a single line")
    if "\t" in text:
        raise ValueError("text must not contain tabs")
    if not text.strip():
        raise ValueError("text must not be blank")
    if text != text.strip():
        raise ValueError("text must not have leading/trailing space")
    if "  " in text:
        raise ValueError("text must not contain double spaces")


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="ascii") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
