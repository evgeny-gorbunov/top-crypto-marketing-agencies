# Contributing

Listings are free and never sold. Suggestions, corrections and removals are all welcome.

## Add or update an agency

1. Edit `scripts/data.py`. Each agency is one `dict` with these fields:
   - `name`, `url` (https, the homepage), `hq`, `founded` (year or `None`)
   - `category`, one of the keys in `CATEGORIES`
   - `best_for`, one line on what the agency is actually best at
   - `region`, `clients` (list, public and verifiable only), `desc` (one sentence, no superlatives)
2. Run `python scripts/build.py`. Commit the data file and the generated files together.
3. Open a pull request. One agency per PR makes review faster.

Or open an issue with the same fields and the maintainer will add it.

## What gets accepted

- The agency is active, has a working public website, and serves crypto, Web3 or blockchain clients as a stated focus.
- Descriptions are factual. "Leading", "best-in-class" and similar are edited out.
- Client names are public on the agency's own site or in named case studies.

## Removals and corrections

If you run a listed agency and want the entry changed or removed, open an issue or email the maintainer. Removal requests from the agency itself are always honoured.

## Ranking

The Top 20 is editorial and the maintainer's own agency is placed first by disclosure. Pull requests that reorder the Top 20 are not accepted; pull requests that add or correct directory entries are.
