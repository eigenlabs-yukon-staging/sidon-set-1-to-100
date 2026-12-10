# Bose Finite-Field Sidon Set of Size 12 in 1 to 100

## Claimed Set

$$A = \{1, 10, 22, 28, 39, 41, 63, 73, 88, 89, 93, 96\}$$

This list consists of 12 strictly increasing integers between 1 and 100, achieving the maximum possible size of a Sidon set in $\{1, \dots, 100\}$.

## Algebraic Construction (Bose, 1942, for $q = 13$)

Consider the finite field $\mathbb{F}_{169} = \mathbb{F}_{13}[x] / (x^2 + x + 2)$:

1. **Irreducibility:** The polynomial $x^2 + x + 2$ has discriminant $1^2 - 4(1)(2) = -7 \equiv 6 \pmod{13}$. The nonzero squares modulo $13$ are $\{1, 3, 4, 9, 10, 12\}$, so $6$ is a quadratic nonresidue and $x^2 + x + 2$ is irreducible over $\mathbb{F}_{13}$.
2. **Primitivity:** The multiplicative group $\mathbb{F}_{169}^\times$ is cyclic of order $13^2 - 1 = 168 = 2^3 \cdot 3 \cdot 7$. Direct powering modulo $x^2 + x + 2$ over $\mathbb{F}_{13}$ gives
   $$x^{24} = 3 + 9x \neq 1, \qquad x^{56} = 3 \neq 1, \qquad x^{84} = 12 \neq 1, \qquad x^{168} = 1,$$
   so $x$ is a generator of $\mathbb{F}_{169}^\times$ of exact order $168$.
3. **Bose Sidon set in $\mathbb{Z}/168\mathbb{Z}$:** Define
   $$B = \{k \in \{0, 1, \dots, 167\} : x^k - x \in \mathbb{F}_{13}\} = \{k \in \{0, 1, \dots, 167\} : x^k = c + x \text{ for some } c \in \mathbb{F}_{13}\}.$$
   Since each of the $13$ elements $c + x$ ($c \in \mathbb{F}_{13}$) is nonzero in $\mathbb{F}_{169}$ and $x$ has order $168$, each equals $x^k$ for a unique $k \in \{0, \dots, 167\}$, giving $|B| = 13$:
   $$B = \{1, 21, 26, 39, 65, 80, 86, 87, 89, 97, 116, 120, 132\}.$$
   To prove that all pairwise sums in $B$ are distinct modulo $168$, suppose $k_1 + k_2 \equiv k_3 + k_4 \pmod{168}$ with $k_i \in B$ and $x^{k_i} = c_i + x$ ($c_i \in \mathbb{F}_{13}$). Then in $\mathbb{F}_{169}$,
   $$(c_1 + x)(c_2 + x) = x^{k_1 + k_2} = x^{k_3 + k_4} = (c_3 + x)(c_4 + x).$$
   Expanding and cancelling $x^2$ gives
   $$(c_1 + c_2 - c_3 - c_4)x + (c_1 c_2 - c_3 c_4) = 0.$$
   Because $\{1, x\}$ is an $\mathbb{F}_{13}$-basis of $\mathbb{F}_{169}$, we obtain $c_1 + c_2 = c_3 + c_4$ and $c_1 c_2 = c_3 c_4$ in $\mathbb{F}_{13}$. Hence $\{c_1, c_2\}$ and $\{c_3, c_4\}$ are the root multisets of the same quadratic polynomial $T^2 - (c_1 + c_2)T + c_1 c_2 \in \mathbb{F}_{13}[T]$, so $\{c_1, c_2\} = \{c_3, c_4\}$ and therefore $\{k_1, k_2\} = \{k_3, k_4\}$.
4. **Affine windowing into $\{1, \dots, 100\}$:** Since $\gcd(17, 168) = 1$ (with $17 \cdot 89 = 1513 \equiv 1 \pmod{168}$), the affine bijection $f(k) = (17k + 72) \bmod 168$ preserves distinctness of pairwise sums modulo $168$: $f(k_1) + f(k_2) \equiv f(k_3) + f(k_4) \pmod{168}$ implies $17(k_1 + k_2) \equiv 17(k_3 + k_4) \pmod{168}$ and hence $k_1 + k_2 \equiv k_3 + k_4 \pmod{168}$. Omitting the single element $k = 132$ ($x^{132} = 10 + x$, $f(132) = 132 > 100$) yields the 12 elements of $A$:

| Element $a_i$ | Exponent $k \in B$ | $17k + 72 \pmod{168}$ | $x^k \in \mathbb{F}_{13}[x]/(x^2 + x + 2)$ |
| ---: | ---: | :--- | :--- |
| `1` | `65` | `1177 ≡ 1 (mod 168)` | `8 + x` |
| `10` | `26` | `514 ≡ 10 (mod 168)` | `12 + x` |
| `22` | `86` | `1534 ≡ 22 (mod 168)` | `2 + x` |
| `28` | `116` | `2044 ≡ 28 (mod 168)` | `5 + x` |
| `39` | `87` | `1551 ≡ 39 (mod 168)` | `11 + x` |
| `41` | `97` | `1721 ≡ 41 (mod 168)` | `1 + x` |
| `63` | `39` | `735 ≡ 63 (mod 168)` | `3 + x` |
| `73` | `89` | `1585 ≡ 73 (mod 168)` | `6 + x` |
| `88` | `80` | `1432 ≡ 88 (mod 168)` | `9 + x` |
| `89` | `1` | `89 ≡ 89 (mod 168)` | `0 + x` |
| `93` | `21` | `429 ≡ 93 (mod 168)` | `7 + x` |
| `96` | `120` | `2112 ≡ 96 (mod 168)` | `4 + x` |

Since integer equality $a_i + a_j = a_u + a_v$ implies congruence modulo $168$, all $\binom{12 + 1}{2} = 78$ pairwise sums $a_i + a_j$ ($i \le j$) of $A$ are distinct.

## Complete Verification of All 78 Pairwise Sums

Sorted in strictly increasing order (read down each column, then left to right), all $78$ pairwise sums $a_i + a_j$ ($a_i \le a_j$) are distinct:

| Pair | Sum | Pair | Sum | Pair | Sum | Pair | Sum | Pair | Sum | Pair | Sum |
| --- | ---: | --- | ---: | --- | ---: | --- | ---: | --- | ---: | --- | ---: |
| `1+1` | `2` | `28+28` | `56` | `1+88` | `89` | `22+88` | `110` | `41+88` | `129` | `73+89` | `162` |
| `1+10` | `11` | `22+39` | `61` | `1+89` | `90` | `22+89` | `111` | `41+89` | `130` | `73+93` | `166` |
| `10+10` | `20` | `22+41` | `63` | `28+63` | `91` | `39+73` | `112` | `39+93` | `132` | `73+96` | `169` |
| `1+22` | `23` | `1+63` | `64` | `1+93` | `94` | `41+73` | `114` | `41+93` | `134` | `88+88` | `176` |
| `1+28` | `29` | `28+39` | `67` | `22+73` | `95` | `22+93` | `115` | `39+96` | `135` | `88+89` | `177` |
| `10+22` | `32` | `28+41` | `69` | `1+96` | `97` | `28+88` | `116` | `63+73` | `136` | `89+89` | `178` |
| `10+28` | `38` | `10+63` | `73` | `10+88` | `98` | `28+89` | `117` | `41+96` | `137` | `88+93` | `181` |
| `1+39` | `40` | `1+73` | `74` | `10+89` | `99` | `22+96` | `118` | `73+73` | `146` | `89+93` | `182` |
| `1+41` | `42` | `39+39` | `78` | `28+73` | `101` | `28+93` | `121` | `63+88` | `151` | `88+96` | `184` |
| `22+22` | `44` | `39+41` | `80` | `39+63` | `102` | `28+96` | `124` | `63+89` | `152` | `89+96` | `185` |
| `10+39` | `49` | `41+41` | `82` | `10+93` | `103` | `63+63` | `126` | `63+93` | `156` | `93+93` | `186` |
| `22+28` | `50` | `10+73` | `83` | `41+63` | `104` | `39+88` | `127` | `63+96` | `159` | `93+96` | `189` |
| `10+41` | `51` | `22+63` | `85` | `10+96` | `106` | `39+89` | `128` | `73+88` | `161` | `96+96` | `192` |

## Optimality

Every Sidon set of size $k$ in $\{1, \dots, 100\}$ shifts by $-a_1$ to a $k$-mark Golomb ruler of length at most $99$. Because the shortest $13$-mark Golomb ruler has length $106 > 99$, no $13$-element Sidon set exists in $\{1, \dots, 100\}$, so $12$ is the exact maximum.
