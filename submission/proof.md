# Size-12 Sidon set in 1 to 100

## Claimed set

$$S = \{1, 3, 6, 20, 31, 41, 54, 63, 70, 78, 90, 96\}$$

- **Number of elements:** $|S| = 12$.
- **Range and ordering:** Every element is an integer satisfying
  $$1 = a_1 < 3 < 6 < 20 < 31 < 41 < 54 < 63 < 70 < 78 < 90 < 96 = a_{12} \le 100.$$

## Construction and selection

A strictly increasing set $S = \{a_1, \dots, a_{12}\} \subset \{1, \dots, 100\}$ is a Sidon set if and only if the shifted ruler $R = \{a_i - a_1 : 1 \le i \le 12\}$ is a 12-mark Golomb ruler of length $a_{12} - a_1 \le 99$, meaning all $\binom{12}{2} = 66$ positive pairwise differences $a_j - a_i$ ($1 \le i < j \le 12$) are distinct. (Indeed, $a_i + a_l = a_j + a_k$ with $a_i < a_j \le a_k < a_l$ holds if and only if $a_l - a_k = a_j - a_i$.)

We found $S$ by an exact branch-and-bound backtracking enumeration of all 12-mark Golomb rulers of length at most 99, using 128-bit difference bitmasks and optimal sub-ruler length bounds $G(k)$ for $k \le 11$. Among the resulting rulers, we selected the ruler
$$R = \{0, 2, 5, 19, 30, 40, 53, 62, 69, 77, 89, 95\}, \qquad S = R + 1,$$
whose consecutive gaps are
$$(2, 3, 14, 11, 10, 13, 9, 7, 8, 12, 6).$$
As background motivation for this choice, $R$ has no adjacent elements ($\min_i (a_{i+1} - a_i) = 2$) and its consecutive gaps all lie in $\{2, 3, 6, 7, 8, 9, 10, 11, 12, 13, 14\}$ (maximum consecutive gap $14$, span $95$). The formal claim in `submission/submission.json` is scoped strictly to the Sidon-set validity and cardinality $|S| = 12$ verified below and by the protected `sidon_gate` checker.

## Direct verification of all 78 pairwise sums

There are $\binom{12 + 1}{2} = 78$ unordered pairs $(a_i, a_j)$ with $1 \le i \le j \le 12$. Listing all 78 sums $s = a_i + a_j$ in strictly increasing order shows that no sum repeats:

- `2 = 1+1`, `4 = 1+3`, `6 = 3+3`, `7 = 1+6`, `9 = 3+6`, `12 = 6+6`
- `21 = 1+20`, `23 = 3+20`, `26 = 6+20`, `32 = 1+31`, `34 = 3+31`, `37 = 6+31`
- `40 = 20+20`, `42 = 1+41`, `44 = 3+41`, `47 = 6+41`, `51 = 20+31`, `55 = 1+54`
- `57 = 3+54`, `60 = 6+54`, `61 = 20+41`, `62 = 31+31`, `64 = 1+63`, `66 = 3+63`
- `69 = 6+63`, `71 = 1+70`, `72 = 31+41`, `73 = 3+70`, `74 = 20+54`, `76 = 6+70`
- `79 = 1+78`, `81 = 3+78`, `82 = 41+41`, `83 = 20+63`, `84 = 6+78`, `85 = 31+54`
- `90 = 20+70`, `91 = 1+90`, `93 = 3+90`, `94 = 31+63`, `95 = 41+54`, `96 = 6+90`
- `97 = 1+96`, `98 = 20+78`, `99 = 3+96`, `101 = 31+70`, `102 = 6+96`, `104 = 41+63`
- `108 = 54+54`, `109 = 31+78`, `110 = 20+90`, `111 = 41+70`, `116 = 20+96`, `117 = 54+63`
- `119 = 41+78`, `121 = 31+90`, `124 = 54+70`, `126 = 63+63`, `127 = 31+96`, `131 = 41+90`
- `132 = 54+78`, `133 = 63+70`, `137 = 41+96`, `140 = 70+70`, `141 = 63+78`, `144 = 54+90`
- `148 = 70+78`, `150 = 54+96`, `153 = 63+90`, `156 = 78+78`, `159 = 63+96`, `160 = 70+90`
- `166 = 70+96`, `168 = 78+90`, `174 = 78+96`, `180 = 90+90`, `186 = 90+96`, `192 = 96+96`

Every listed sum is strictly greater than the previous one, and there are $13 \times 6 = 78$ entries, accounting for all $\binom{12+1}{2} = 78$ pairs $(a_i, a_j)$ with $1 \le i \le j \le 12$.

## Equivalent verification of all 66 positive differences

Listing all $\binom{12}{2} = 66$ positive differences $d = a_j - a_i$ ($1 \le i < j \le 12$) in strictly increasing order independently confirms the Golomb ruler property:

- `2 = 3-1`, `3 = 6-3`, `5 = 6-1`, `6 = 96-90`, `7 = 70-63`, `8 = 78-70`
- `9 = 63-54`, `10 = 41-31`, `11 = 31-20`, `12 = 90-78`, `13 = 54-41`, `14 = 20-6`
- `15 = 78-63`, `16 = 70-54`, `17 = 20-3`, `18 = 96-78`, `19 = 20-1`, `20 = 90-70`
- `21 = 41-20`, `22 = 63-41`, `23 = 54-31`, `24 = 78-54`, `25 = 31-6`, `26 = 96-70`
- `27 = 90-63`, `28 = 31-3`, `29 = 70-41`, `30 = 31-1`, `32 = 63-31`, `33 = 96-63`
- `34 = 54-20`, `35 = 41-6`, `36 = 90-54`, `37 = 78-41`, `38 = 41-3`, `39 = 70-31`
- `40 = 41-1`, `42 = 96-54`, `43 = 63-20`, `47 = 78-31`, `48 = 54-6`, `49 = 90-41`
- `50 = 70-20`, `51 = 54-3`, `53 = 54-1`, `55 = 96-41`, `57 = 63-6`, `58 = 78-20`
- `59 = 90-31`, `60 = 63-3`, `62 = 63-1`, `64 = 70-6`, `65 = 96-31`, `67 = 70-3`
- `69 = 70-1`, `70 = 90-20`, `72 = 78-6`, `75 = 78-3`, `76 = 96-20`, `77 = 78-1`
- `84 = 90-6`, `87 = 90-3`, `89 = 90-1`, `90 = 96-6`, `93 = 96-3`, `95 = 96-1`

All 66 positive differences are strictly increasing and therefore distinct. Hence $S = \{1, 3, 6, 20, 31, 41, 54, 63, 70, 78, 90, 96\}$ is a valid Sidon set in $\{1, \dots, 100\}$ of size 12, attaining the maximum possible size stated in `rules.md`.
