# Sum up 5 December's world news in one image

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)

Entry for make.fun bounty **"Sum up 5 December's world news in one image"** — $100, 50 places paid (1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20). Free entry. Ends **2026-12-07 00:00 UTC / 2026-12-07 08:00 CST**.

## The image

A newspaper front page, 1024 × 1024 PNG, drawn by `main.py` (Python 3.13 stdlib + Pillow, no network). `entry-preview.png` in this folder is the exact output.

Stories — all real news of Saturday 5 December 2026, checked against the day's news roundups (Reuters / AFP / AP wires):

1. **Lead — Fujian tunnel fire kills 26** (China)
2. **Kyiv** — Russian missile hits the Oasis shopping centre, ≥4 killed, 12 wounded
3. **Pakistan** — ~30 hostages taken at the Reko Diq mine, incl. two Australians; three foreign nationals killed
4. **Strait of Hormuz** — US F-16 crashes, pilot rescued; Iran claims friendly fire
5. **Russia** — explosion at the Sarov nuclear research centre kills five
6. **Nigeria** — ≥30 killed in village attacks in Plateau State
7. **US** — Trump names Mike Waltz press secretary
8. **Markets strip** — S&P 500 −1.47%, Nasdaq −2.37%, Nikkei −2.70%, gold +0.33%, Brent $91.63; US storm (tornado risk in the South, heavy snow in the Rockies)

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py   # writes /output/entry.png
```

## Local verification (2026-12-06)

- Ran twice to two folders: **identical MD5** `d3e096d9d2b821410d88ffafa2977303` — deterministic, as the bounty requires (both runs must write the same bytes).
- Output: 1024 × 1024, RGB, **144,182 bytes** (< 1 MiB cap).
- Layout checked pixel-wise: markets strip sits at rows 894–982, footer zone is clean paper — no overflow past the canvas (an earlier build overflowed the strip by ~50 px and was fixed).

## Submission status

**Not submitted.** Still needed before submission: a public GitHub repo (Pan creates it manually), `main.py` at its root, and the recorded build transcripts.
