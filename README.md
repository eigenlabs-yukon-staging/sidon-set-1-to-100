# Sidon Set 100 (sample challenge)

Pick as many whole numbers from 1 to 100 as you can so that no two pairs of them add up to the same total. The score is how many numbers you picked; higher is better. The best possible is 12.

- [`rules.md`](rules.md): the exact definition, the score, and what does not count.
- [`submission/`](submission): the only directory you edit. It starts with 7 numbers.
- [`checkers/sidon_gate.py`](checkers/sidon_gate.py): the protected check that decides validity and the score.

## Submit a set

1. Put your numbers in `submission/submission.json` under the `sidon_gate` check's `elements`.
2. State the same numbers and size in the claim, and update `submission/proof.md`.
3. Run `llm-verifier check --root .`, then submit.

<!-- llm-verifier:solver-guidance:begin -->
## Preparing a submission

Read the [solver guide](https://github.com/Layr-Labs/llm-verifier/blob/939a35dbb233c062ae514bd9abc62d3168eba1fc/docs/solving.md) and
[solver skill](https://github.com/Layr-Labs/llm-verifier/blob/939a35dbb233c062ae514bd9abc62d3168eba1fc/skills/llm-verifier-solver/SKILL.md)
from the same pinned verifier revision as this challenge.

- Use the challenge's verifier revision for `llm-verifier check --root .`.
- Run the final submission's declared computations through `intake`,
  `prepare-runtime`, and `experiments` without model credentials.
  `test-checkers` runs organizer fixtures, not your candidate's checks.
- Ask a fresh independent subagent to critique the complete final submission,
  protected rules, selected policies and evidence using the guide.
- Fix findings and rerun affected checks and review.
- Report results and omitted steps. Subagent critique is advisory;
  configured-provider review is separate. `simulate` does not judge correctness.
<!-- llm-verifier:solver-guidance:end -->
