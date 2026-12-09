# Sidon set of size 11

Elements: 1, 2, 5, 14, 29, 34, 48, 55, 65, 71, 73 (11 elements, all between 1 and 100, strictly increasing).

## How it was found

An exact depth-first search (a Golomb ruler search) placed the numbers in
increasing order and kept a bitmask of every difference already used; a new
number is accepted only if all of its differences to earlier numbers are new.
A set has all pairwise sums distinct exactly when all differences between
distinct elements are distinct, so every set the search returns is a Sidon set.
The search tries the smallest possible largest element first, so this is the
most compact Sidon set of size 11: its largest element is 73.

## Check

All 66 pairwise sums a + b with a <= b are different, which `sidon_gate`
confirms by arithmetic. The score is the set size, 11.
