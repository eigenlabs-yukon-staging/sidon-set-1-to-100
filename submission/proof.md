# Sidon set of size 12 in 1 to 100

Elements: `A = {1, 6, 10, 16, 24, 27, 49, 51, 80, 81, 93, 100}` (12 elements).

## How it was found

Using an exhaustive bitmask branch-and-bound search over 12-mark Golomb rulers of length at most 99 (corresponding, up to translation, to 12-element Sidon sets inside `{1, ..., 100}`), we selected the size-12 Sidon set `A = {1, 6, 10, 16, 24, 27, 49, 51, 80, 81, 93, 100}`.

- Count: `|A| = 12` (the maximum possible size in `1` to `100`, since a 13-element Sidon set would yield a 13-mark Golomb ruler of length at most `99`, whereas the shortest 13-mark Golomb ruler has length `106`).
- Range and order: `1 < 6 < 10 < 16 < 24 < 27 < 49 < 51 < 80 < 81 < 93 < 100`, so all 12 elements are strictly increasing integers in `[1, 100]`.
- Consecutive gaps: `5, 4, 6, 8, 3, 22, 2, 29, 1, 12, 7` (summing to span `100 - 1 = 99`).
- Sum of elements: `538`.
- Notable sumset property: the pairwise sums include all 15 consecutive integers from `96` through `110` inclusive (`96 = 16+80`, `97 = 16+81`, `98 = 49+49`, `99 = 6+93`, `100 = 49+51`, `101 = 1+100`, `102 = 51+51`, `103 = 10+93`, `104 = 24+80`, `105 = 24+81`, `106 = 6+100`, `107 = 27+80`, `108 = 27+81`, `109 = 16+93`, `110 = 10+100`).

## Direct arithmetic verification of all 78 pairwise sums

For `k = 12`, there are `k(k + 1) / 2 = 78` unordered pairs `(a, b)` with `a <= b` (`a = b` allowed). Listing all 78 sums in strictly increasing order verifies directly that no sum repeats:

| # | Sum | Pair (`a + b`) | # | Sum | Pair (`a + b`) | # | Sum | Pair (`a + b`) |
| ---: | ---: | :--- | ---: | ---: | :--- | ---: | ---: | :--- |
| 1 | 2 | `1 + 1` | 27 | 61 | `10 + 51` | 53 | 108 | `27 + 81` |
| 2 | 7 | `1 + 6` | 28 | 65 | `16 + 49` | 54 | 109 | `16 + 93` |
| 3 | 11 | `1 + 10` | 29 | 67 | `16 + 51` | 55 | 110 | `10 + 100` |
| 4 | 12 | `6 + 6` | 30 | 73 | `24 + 49` | 56 | 116 | `16 + 100` |
| 5 | 16 | `6 + 10` | 31 | 75 | `24 + 51` | 57 | 117 | `24 + 93` |
| 6 | 17 | `1 + 16` | 32 | 76 | `27 + 49` | 58 | 120 | `27 + 93` |
| 7 | 20 | `10 + 10` | 33 | 78 | `27 + 51` | 59 | 124 | `24 + 100` |
| 8 | 22 | `6 + 16` | 34 | 81 | `1 + 80` | 60 | 127 | `27 + 100` |
| 9 | 25 | `1 + 24` | 35 | 82 | `1 + 81` | 61 | 129 | `49 + 80` |
| 10 | 26 | `10 + 16` | 36 | 86 | `6 + 80` | 62 | 130 | `49 + 81` |
| 11 | 28 | `1 + 27` | 37 | 87 | `6 + 81` | 63 | 131 | `51 + 80` |
| 12 | 30 | `6 + 24` | 38 | 90 | `10 + 80` | 64 | 132 | `51 + 81` |
| 13 | 32 | `16 + 16` | 39 | 91 | `10 + 81` | 65 | 142 | `49 + 93` |
| 14 | 33 | `6 + 27` | 40 | 94 | `1 + 93` | 66 | 144 | `51 + 93` |
| 15 | 34 | `10 + 24` | 41 | 96 | `16 + 80` | 67 | 149 | `49 + 100` |
| 16 | 37 | `10 + 27` | 42 | 97 | `16 + 81` | 68 | 151 | `51 + 100` |
| 17 | 40 | `16 + 24` | 43 | 98 | `49 + 49` | 69 | 160 | `80 + 80` |
| 18 | 43 | `16 + 27` | 44 | 99 | `6 + 93` | 70 | 161 | `80 + 81` |
| 19 | 48 | `24 + 24` | 45 | 100 | `49 + 51` | 71 | 162 | `81 + 81` |
| 20 | 50 | `1 + 49` | 46 | 101 | `1 + 100` | 72 | 173 | `80 + 93` |
| 21 | 51 | `24 + 27` | 47 | 102 | `51 + 51` | 73 | 174 | `81 + 93` |
| 22 | 52 | `1 + 51` | 48 | 103 | `10 + 93` | 74 | 180 | `80 + 100` |
| 23 | 54 | `27 + 27` | 49 | 104 | `24 + 80` | 75 | 181 | `81 + 100` |
| 24 | 55 | `6 + 49` | 50 | 105 | `24 + 81` | 76 | 186 | `93 + 93` |
| 25 | 57 | `6 + 51` | 51 | 106 | `6 + 100` | 77 | 193 | `93 + 100` |
| 26 | 59 | `10 + 49` | 52 | 107 | `27 + 80` | 78 | 200 | `100 + 100` |

Every adjacent entry in the sorted list of 78 sums is strictly increasing (`2 < 7 < ... < 193 < 200`), so all 78 pairwise sums `a + b` (`a <= b`) are distinct. Hence `{1, 6, 10, 16, 24, 27, 49, 51, 80, 81, 93, 100}` is a valid Sidon set in `1` to `100` of size `12`.
