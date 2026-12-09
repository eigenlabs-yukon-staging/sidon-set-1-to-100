# Sidon set of size 9

Elements: 1, 2, 6, 13, 26, 28, 36, 42, 45 (9 elements, all between 1 and 100, strictly increasing).

## How it was found

An exact depth-first search (a Golomb ruler search) placed the numbers in
increasing order and kept a bitmask of every difference already used; a new
number is accepted only if all of its differences to earlier numbers are new.
A set has all pairwise sums distinct exactly when all differences between
distinct elements are distinct, so every set the search returns is a Sidon set.
The search tries the smallest possible largest element first, so this is the
most compact Sidon set of size 9: its largest element is 45.

## Check

All 45 pairwise sums a + b with a <= b are different, which `sidon_gate`
confirms by arithmetic. The score is the set size, 9.
