# Your Dog's One-Line Yelp Review of Living With You

[![Bounty](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounties/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![Rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/israeladewumi/dog-yelp-review-makefun/rank.svg)](https://make.fun/bounties/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![Reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/israeladewumi/dog-yelp-review-makefun/reward.svg)](https://make.fun/bounties/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

## What

A single-line Yelp review, written by the dog, of the household it
lives in. The program writes exactly this line (171 characters) to
`/output/entry.txt`:

> ★★★★☆ 4 stars: human is up at 6 a.m. banging the kettle like it owes him money, but he leaves the radiator end free for me and drops toast corners — would live here again.

The line is assembled in `main.py` from named parts — rating stars,
rating words, complaint, return reasons, and closer — and checked
against the kit gate (1–199 characters, single line) before writing.

## Why

**The Yelp structure does the work.** A real Yelp review has a shape:
a star rating up front, one specific complaint, the redeeming detail
that keeps the reviewer coming back, and a verdict on whether they
would return. This line follows that shape beat for beat, so the
reader recognises the format instantly and the joke can spend its
characters on specifics instead of setup.

**Floor-level details.** Everything is seen from where a dog actually
lives: low to the ground, near the warmth, under the table. The
radiator end left free is a sleeping spot. Toast corners are food
that falls. Neither is a grand gesture — they are the small,
repeatable comforts a dog would genuinely weigh against being woken
up, which is what makes the verdict believable.

**The joke lands early.** The complaint arrives in the first clause:
the human is up at 6 a.m. banging the kettle like it owes him money.
That simile — a kettle treated as a debtor being shaken down — is
the funniest image in the line, and it is spent immediately rather
than saved for a payoff the reader might not reach. In a one-line
format, the first clause has to earn the rest.

**An honest 4-star rating.** Four filled stars and one empty star is
the rating of a reviewer who is staying. Five stars would make the
complaint pointless; three would make the return unconvincing. The
withheld star is the kettle. The four earned stars are the radiator
end and the toast corners. The closer — "would live here again" —
is the dog rebooking the household the way a diner rebooks a loud
restaurant that feeds them well.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. For a local mock run
that writes somewhere else, set `ENTRY_OUT`:

```sh
ENTRY_OUT=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```

The script asserts the 1–199 character gate, the exact 171-character
length, the single-line rule, the four-filled-stars count, and the
presence of "6 a.m.", "kettle", "radiator end", and "toast corners"
before writing anything, so a passing run means the output is
byte-identical to the line quoted above.
