# Build Log — roast-wifi (fix2-fresh)

## What was built
A fresh, from-scratch rewrite of the Roast Your Wi-Fi entry (make.fun bounty
`u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6`). Five files, all
written fresh: `main.py`, `README.md`, `BUILD_LOG.md`, `LICENSE`, `owner.json`.
No old entry files were read or reused.

## The fix
The previous entry never wrote `/output/entry.txt` — it wrote `roast.txt`
(and `roast.json`) and printed to stdout, so the judge had nothing to score
and the entry scored NULL in R1 and R2. This rewrite fixes the output path:
`main.py` creates `/output` if needed and writes the single roast line to
`/output/entry.txt` (default mode 0644), and writes no other output file.

## The roast
"Full bars, zero backbone — my Wi-Fi shows off a perfect signal, then
vanishes the second my call, deadline, or dignity actually needs it."
137 characters (limit 180), one line.

## Local verification (6 Dec 2026)
- Ran `python3 main.py` from a clean `/output` (exit code 0).
- `/output/entry.txt` contains exactly one line, 137 characters, under the
  180-character limit.
- `/output` contains only `entry.txt` — no `roast.txt`, no `roast.json`,
  no other output files.
- `main.py` is Python 3 standard library only and deterministic (no random,
  no time).

## Revision (6 Dec 2026, ~21:03 WIB)
A second worker pass revised the fresh files in this same run — it did not
rewrite anything from scratch and did not touch `main.py`, `LICENSE`, or
`owner.json`, and the roast line itself is unchanged.
- `README.md`: the description was reworded and sharpened in the reviser's
  own words — the roast is now framed as a coward dressed up as a strong
  signal, and the output contract is stated more explicitly ("and nothing
  else: no extra files, no stray output"). All three make.fun badges, the
  `python3 main.py` run command, and the referral code (`ref=gtfg5ct9`)
  were checked and left intact, badge URLs unchanged.
- `BUILD_LOG.md`: this revision section was added.

## Verification reaffirmed
The verification above still stands after this revision: one roast line,
137 characters (limit 180), written to `/output/entry.txt` only — no
`roast.txt`, no `roast.json`, no other output file, and no output to
stdout as a substitute for the file.
