# kite against PRPS on four NVIDIA cards

Timings of two CUDA programs that run Fermat tests on k·2^n − 1, measured on 29 December 2026:

- [kite](https://github.com/primecrunch/kite) 0.1.48
- [PRPS](https://github.com/AstralPrisma/cuda-PRP-sieve-and-check-tools) 3.0 (release v2026.12.25)

Each cell is kite / PRPS, with the number of tests at once in brackets. Each figure is the mean of two runs, and "level"
means within 3%. All 3,510 whole tests gave the expected residue. For n = 1,286,601 and 3,420,001 there was no reference
residue; both programs gave the same one on all four cards.

## Whole tests an hour, with 512-point proofs

Each program at its own best number of tests at once.

| n | RTX 5090 | RTX 4090 | RTX 5070 | RTX 3070 |
|---|---|---|---|---|
| 600,002 | 3,894 (26) / 3,420 (39), kite +14% | 3,037 (33) / 2,328 (33), kite +30% | 2,157 (24) / 1,747 (10), kite +23% | 759 (6) / 723 (4), kite +5% |
| 1,286,601 | 950 (17) / 904 (17), kite +5% | 720 (15) / 717 (23), level | 413 (9) / 443 (9), PRPS +7% | 180.8 (4) / 179.5 (2), level |
| 1,900,002 | 398 (11) / 419 (11), PRPS +5% | 307 (9) / 327 (14), PRPS +7% | 167.3 (6) / 176.2 (6), PRPS +5% | 75.8 (3) / 67.4 (2), kite +12% |
| 3,420,001 | 135.1 (9) / 130.0 (6), kite +4% | 103.7 (10) / 103.6 (6), level | 57.8 (5) / 57.7 (3), level | 24.6 (2) / 23.0 (1), kite +7% |
| 5,520,152 | 52.8 (5) / 42.3 (5), kite +25% | 36.4 (5) / 33.0 (3), kite +10% | 21.3 (3) / 16.4 (2), kite +30% | 7.20 (3) / 7.04 (1), level |

## Whole tests an hour, both at 8 at once, with proofs

| n | RTX 5090 | RTX 4090 | RTX 5070 | RTX 3070 |
|---|---|---|---|---|
| 600,002 | 2,241 (8) / 2,435 (8), PRPS +9% | 1,786 (8) / 1,370 (8), kite +30% | 1,685 (8) / 1,738 (8), PRPS +3% | 754 (8) / 659 (8), kite +15% |
| 1,286,601 | 787 (8) / 825 (8), PRPS +5% | 634 (8) / 571 (8), kite +11% | 413 (8) / 442 (8), PRPS +7% | 144.9 (8) / 127.0 (8), kite +14% |

## Whole tests an hour, without proofs

| n | RTX 5090 | RTX 4090 | RTX 5070 | RTX 3070 |
|---|---|---|---|---|
| 600,002 | 4,589 (26) / 3,587 (39), kite +28% | 3,536 (33) / 2,439 (33), kite +45% | 2,418 (24) / 1,851 (10), kite +31% | 808 (6) / 755 (4), kite +7% |

## Squarings a second

| n | RTX 5090 | RTX 4090 | RTX 5070 | RTX 3070 |
|---|---|---|---|---|
| 600,002 | 770,842 (26) / 652,396 (39), kite +18% | 606,357 (33) / 442,286 (33), kite +37% | 407,646 (24) / 320,893 (10), kite +27% | 141,793 (6) / 133,329 (4), kite +6% |
| 1,286,601 | 361,903 (17) / 339,338 (17), kite +7% | 276,912 (15) / 270,853 (23), level | 155,643 (9) / 164,380 (9), PRPS +6% | 69,215 (4) / 67,634 (2), level |
| 1,900,002 | 218,951 (11) / 227,786 (11), PRPS +4% | 170,958 (9) / 177,077 (14), PRPS +4% | 91,841 (6) / 95,334 (6), PRPS +4% | 42,204 (3) / 36,275 (2), kite +16% |
| 3,420,001 | 132,777 (9) / 125,759 (6), kite +6% | 105,413 (10) / 101,615 (6), kite +4% | 56,459 (5) / 55,522 (3), level | 24,304 (2) / 22,720 (1), kite +7% |
| 5,520,152 | 82,439 (5) / 65,218 (5), kite +26% | 60,150 (5) / 50,942 (3), kite +18% | 33,025 (3) / 25,463 (2), kite +30% | 11,242 (3) / 11,113 (1), level |
| 10,000,029 | 41,902 (3) / 42,383 (3), level | 32,185 (3) / 33,759 (3), PRPS +5% | 16,890 (2) / 17,328 (2), level | 6,608 (2) / 7,260 (1), PRPS +10% |

## Machines

| Card | Power limit | Host CPU |
|---|---|---|
| RTX 5090 | 500 W (the card's default is 575 W) | Ryzen 7 7800X3D |
| RTX 4090 | 450 W | Core i9-10900X |
| RTX 5070 | 250 W | Core i7-11700KF |
| RTX 3070 | 220 W | Core i7-11700KF |

## Method

- Rented machines, one for each card. Compare the two programs within a card, not one card with another.
- The best number at once comes from a sweep of 10-second runs. The final runs go kite, PRPS, PRPS, kite.
- PRPS runs one process for each test, under NVIDIA MPS. kite runs its tests through its own host process.
- Proof files go to memory (`/dev/shm`), so disk speed is not timed.
- The 4090 drew about 370 to 420 W with both programs, below its limit. The cause is not known.
- Three sweep steps for kite at n = 600,002 found no moment when every test was squaring, and are marked as errors in the
  results. One, 39 at once on the 5090, also failed when repeated, so it has no figure.

## Running it

It needs Linux, Python 3, an NVIDIA driver with MPS, and both programs. PRPS is in its own release. kite 0.1.48 can be
built from its source.

```sh
python3 gpu-vs-prps.py --kite ./kite-prst --prps ./PRPS --out out \
  --sizes 600002,1286601,1900002,3420001,5520152,10000029 --full-max 0
python3 table.py out
```

The first command writes `out/results.jsonl` and the second summarises it. The files in `results/` are those from this run, one for each card, with the GPU's
serial identifier removed. The run took between about 1 hour 45 minutes and 3 hours a card.
