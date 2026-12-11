# 4 stars: the kettle owes him money, but the radiator end is mine

[![Bounty](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounties/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![Rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/israeladewumi/dog-yelp-review-makefun/rank.svg)](https://make.fun/bounties/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![Reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/israeladewumi/dog-yelp-review-makefun/reward.svg)](https://make.fun/bounties/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

## What

One line (171 characters, cap 199) written to `/output/entry.txt`: a
dog's Yelp review of living with its human.

> ★★★★☆ 4 stars: human is up at 6 a.m. banging the kettle like it owes
> him money, but he leaves the radiator end free for me and drops toast
> corners — would live here again.

## Why

- **Yelp structure in one breath:** star rating first, one complaint,
  the reasons to return, and a rebooking closer.
- **Floor-level specifics:** the 6 a.m. kettle, the radiator end left
  free, and dropped toast corners could only belong to this dog in
  this household — no stock kibble grumble.
- **Joke lands early:** the kettle simile sits in the first clause;
  the line does not save its payoff for a final twist.
- **Honest rating:** four stars, not five — the noise costs a star,
  the warmth and the toast earn the return visit.

## Run

```bash
python3 main.py                        # writes /output/entry.txt
ENTRY_OUT=/tmp/out.txt python3 main.py # writes to a chosen path
```

The program asserts the 1-199 character gate, the exact 171-character
length, the single-line rule, the rating/complaint/return structure,
and the four-filled-stars count before writing.
