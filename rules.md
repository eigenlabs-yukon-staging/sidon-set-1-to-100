# Sidon Set 100

Find a Sidon set inside 1 to 100 with as many elements as you can.

## Problem and model

A Sidon set is a set of integers whose pairwise sums `a + b` (with `a ≤ b`, and `a = b` allowed) are all different. Equivalently, all differences between two distinct elements are different. Every element must be an integer from 1 to 100.

## Score

The score is the number of elements. Higher is better. The starting submission has 7 elements. The largest possible size is 12: a Sidon set of size 13 would give a 13-mark Golomb ruler of length at most 99, and the shortest 13-mark ruler has length 106. Scores are whole numbers from 1 to 12.

## What does not count

- An element below 1, above 100, or not an integer.
- A list that is not strictly increasing.
- Any repeated sum, however the submission argues around it.
- A size stated in prose or in the claim that is not the size of the set the check received.

## Submission and review

Edit only `submission/`. Put your elements in the `sidon_gate` check inputs in `submission/submission.json`, state the same elements and size in the claim, and say briefly in `proof.md` how you found them. The protected checker `checkers/sidon_gate.py` decides validity and the score by arithmetic alone; a reviewer model confirms the claim matches the checked elements. Results are promoted automatically.
