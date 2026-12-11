"""A dog's one-line Yelp review of its human household.

The review is assembled from five named parts so the Yelp shape stays
visible in the code: a star rating, the same rating in words, one
floor-level complaint, the reasons to return, and a rebooking closer.
The finished line is written to /output/entry.txt for the kit checker.
"""

import os


# --- Rating -----------------------------------------------------------
# Four filled stars and one empty star: honest, not a rave. A dog that
# gave five stars would have no complaint left to make, and the joke
# needs the withheld star to justify the kettle grievance.
RATING_STARS = "★★★★☆"
RATING_WORDS = "4 stars"

# --- Complaint --------------------------------------------------------
# The grievance is specific and early: a 6 a.m. kettle treated like a
# debtor. The simile lands in the first clause so the humour arrives
# before the reader has to wait for any payoff.
COMPLAINT = (
    "human is up at 6 a.m. banging the kettle like it owes him money"
)

# --- Return reasons ---------------------------------------------------
# Two small, floor-level comforts outweigh the noise: the warm end of
# the radiator is left free, and toast corners reliably fall. These
# are things a dog would actually notice and actually value.
RETURN_REASONS = (
    "he leaves the radiator end free for me and drops toast corners"
)

# --- Closer -----------------------------------------------------------
# The Yelp move: despite the complaint, the reviewer would book again.
CLOSER = "would live here again"


def assemble_line():
    """Join the named parts into the single review line."""
    opening = f"{RATING_STARS} {RATING_WORDS}: {COMPLAINT}"
    turn = f"but {RETURN_REASONS}"
    ending = f"{CLOSER}."
    return f"{opening}, {turn} — {ending}"


def check_line(line):
    """Assert every gate the entry is judged against."""
    # Kit gate: 1 to 199 UTF-8 characters, and not only whitespace.
    # At 171 characters this line keeps 28 characters of headroom, so
    # the joke never has to be trimmed to fit the cap.
    assert 1 <= len(line) <= 199, "line must be 1-199 characters"
    assert line.strip(), "line must not be only whitespace"

    # The gated text is pinned at exactly 171 characters.
    assert len(line) == 171, "line length is pinned at 171 characters"

    # One line only: no embedded newline characters.
    assert "\n" not in line, "line must be a single line"
    assert "\r" not in line, "line must not contain carriage returns"

    # Rating shape: exactly four filled stars and one empty star.
    assert line.count("★") == 4, "expected four filled stars"
    assert line.count("☆") == 1, "expected one empty star"
    assert line.startswith(RATING_STARS), "line must open with the stars"

    # The household details the joke turns on must all be present.
    required_phrases = (
        "6 a.m.",
        "kettle",
        "radiator end",
        "toast corners",
    )
    for phrase in required_phrases:
        assert phrase in line, f"missing required phrase: {phrase}"

    # Structure: rating, complaint, return reasons, closer, in order.
    assert line.startswith(f"{RATING_STARS} {RATING_WORDS}:")
    assert COMPLAINT in line, "complaint missing from line"
    assert RETURN_REASONS in line, "return reasons missing from line"
    assert line.endswith(f"{CLOSER}."), "line must end with the closer"

    # Order matters: the complaint must land before the turn, and the
    # em dash must separate the return reasons from the closer.
    assert line.index(COMPLAINT) < line.index(RETURN_REASONS)
    assert " — " in line, "expected an em-dash turn before the closer"
    assert line.index(" — ") < line.index(CLOSER)


def main():
    line = assemble_line()
    check_line(line)

    # ENTRY_OUT lets local mock runs write to a temporary path; the
    # grader reads the default /output/entry.txt.
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent_dir = os.path.dirname(out_path)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)

    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
