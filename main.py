"""Dog's Yelp review of living with its human - make.fun entry.

Writes one line (1-199 characters) to /output/entry.txt: a Yelp-style
review from the floor up - rating, complaint, and the reason to return.
"""

import os

# The review's three load-bearing details, each seen from floor level:
# the 6 a.m. kettle racket (complaint), the radiator end left free and
# the dropped toast corners (the reasons this dog keeps coming back).
# The kettle simile lands in the first clause, before any payoff is
# saved for later, and the closer rebooks the household like a diner
# rebooks a restaurant that is loud but feeds you well.
RATING_STARS = "★★★★☆"
RATING_WORDS = "4 stars"
COMPLAINT = "human is up at 6 a.m. banging the kettle like it owes him money"
RETURN_REASONS = (
    "he leaves the radiator end free for me and drops toast corners"
)
CLOSER = "would live here again"

ENTRY = (
    f"{RATING_STARS} {RATING_WORDS}: {COMPLAINT}, "
    f"but {RETURN_REASONS} — {CLOSER}."
)


def check_entry():
    # Kit gate: UTF-8 text of 1 to 199 characters, not only whitespace.
    # This entry is 171 characters, so it lands its joke early and
    # leaves 28 characters of headroom under the cap.
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert len(ENTRY) == 171, "entry length is pinned at 171 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    # Yelp structure: rating first, complaint, return reason, closer.
    assert ENTRY.startswith(RATING_STARS + " " + RATING_WORDS + ":")
    assert COMPLAINT in ENTRY
    assert RETURN_REASONS in ENTRY
    assert ENTRY.endswith(CLOSER + ".")
    # The exact household details the joke turns on.
    for phrase in ("6 a.m.", "kettle", "radiator end", "toast corners"):
        assert phrase in ENTRY, phrase
    # Four filled stars and one empty: a 4-star review, not a rave.
    assert ENTRY.count("★") == 4 and ENTRY.count("☆") == 1


def main():
    check_entry()
    # ENTRY_OUT lets local mock runs write to a temp path; the grader
    # uses the default.
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
