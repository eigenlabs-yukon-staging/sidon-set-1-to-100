# Sidon set of size 12 in 1 to 100

Elements (12 strictly increasing integers in 1 to 100):

`{1, 5, 19, 27, 36, 38, 39, 63, 68, 78, 84, 91}`

## Discovery

Subtracting 1 from each element of a Sidon set starting at 1 produces a Golomb ruler `0 = g_0 < g_1 < ... < g_{k-1} <= 99` whose pairwise differences `g_j - g_i` (`i < j`) are all distinct. Using a bitmask branch-and-bound search over 12-mark Golomb rulers of length at most 99, we found the 12-mark Golomb ruler of length 90:

`{0, 4, 18, 26, 35, 37, 38, 62, 67, 77, 83, 90}` shifted by `+1`.

## Arithmetic verification

1. **Range and order:** All 12 elements are integers satisfying `1 <= 1 < 5 < 19 < 27 < 36 < 38 < 39 < 63 < 68 < 78 < 84 < 91 <= 100`.
2. **All 78 pairwise sums `a + b` (`a <= b`), strictly increasing:**
   - `1+1=2`, `1+5=6`, `5+5=10`, `1+19=20`, `5+19=24`, `1+27=28`, `5+27=32`, `1+36=37`, `19+19=38`, `1+38=39`, `1+39=40`, `5+36=41`, `5+38=43`, `5+39=44`, `19+27=46`, `27+27=54`, `19+36=55`, `19+38=57`, `19+39=58`, `27+36=63`, `1+63=64`, `27+38=65`, `27+39=66`, `5+63=68`, `1+68=69`, `36+36=72`, `5+68=73`, `36+38=74`, `36+39=75`, `38+38=76`, `38+39=77`, `39+39=78`, `1+78=79`, `19+63=82`, `5+78=83`, `1+84=85`, `19+68=87`, `5+84=89`, `27+63=90`, `1+91=92`, `27+68=95`, `5+91=96`, `19+78=97`, `36+63=99`, `38+63=101`, `39+63=102`, `19+84=103`, `36+68=104`, `27+78=105`, `38+68=106`, `39+68=107`, `19+91=110`, `27+84=111`, `36+78=114`, `38+78=116`, `39+78=117`, `27+91=118`, `36+84=120`, `38+84=122`, `39+84=123`, `63+63=126`, `36+91=127`, `38+91=129`, `39+91=130`, `63+68=131`, `68+68=136`, `63+78=141`, `68+78=146`, `63+84=147`, `68+84=152`, `63+91=154`, `78+78=156`, `68+91=159`, `78+84=162`, `84+84=168`, `78+91=169`, `84+91=175`, `91+91=182`.
3. **Equivalently, all 66 positive differences `b - a` (`a < b`), strictly increasing:**
   - `1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 44, 45, 46, 48, 49, 51, 52, 53, 55, 57, 58, 59, 62, 63, 64, 65, 67, 72, 73, 77, 79, 83, 86, 90`.

Since all `12 * 13 / 2 = 78` pairwise sums are distinct (and confirmed by `sidon_gate`), the set is a valid Sidon set in 1 to 100 with `set_size = 12`, which attains the maximum possible size in this challenge.
