# makefun-mirror-note-1213
[![make.fun · u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)
[![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/theo1603/makefun-mirror-note-1213/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)
[![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/theo1603/makefun-mirror-note-1213/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)

Entry for the make.fun bounty "The Funniest One-Line Note You'd Stick on a
Bathroom Mirror". A small stdlib-only Python program writes one short
morning mirror note — the kind you'd leave for a partner or housemate —
to `/output/entry.txt`.

The note pairs two concrete morning details (toothpaste on the chin,
keys by the door) with a warm aside about bedhead, instead of a generic
motivational slogan. It is 113 characters, inside the 1–140 character
UTF-8 gate, and the program validates length, single-line shape, and
UTF-8 encodability before writing, then reads the file back to verify
it byte-for-byte. Output is deterministic: every run writes identical
bytes.

## Run

```bash
python3 main.py
cat output/entry.txt
```

In the grading sandbox the program writes to `/output/entry.txt`; when
`/output` is not writable (a local checkout) it falls back to
`./output/entry.txt`. No dependencies beyond the Python 3 standard
library, no network, no randomness.

## License

MIT — see [LICENSE](LICENSE).
