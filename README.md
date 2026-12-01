# Hanna's coefficient-positivity conjecture and the growth of its generating function

**Authors:** Haobo Ma, Wenlin Zhang

We prove Paul D. Hanna's conjecture that OEIS A382316 has no negative terms (rev. 11, COMMENTS; FORMULA (1)). The defining equation has a unique normalized formal solution, and every positive-degree coefficient is a positive integer. The same two-series system that proves positivity gives radius of convergence 1 and two-sided bounds of order t^(-alpha) for the logarithm of the generating function at exp(-t) as t decreases to zero, where 2^(-alpha)/(1-2^(-alpha))+3^(-alpha)=1.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24576360](https://doi.org/10.5281/zenodo.24576360)
- Concept DOI: [https://doi.org/10.5281/zenodo.24576359](https://doi.org/10.5281/zenodo.24576359)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [hanna-a382316](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hanna-a382316?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Hanna's coefficient-positivity conjecture and the growth of its generating function. Mathesis, version 2. https://doi.org/10.5281/zenodo.24576360

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/8a9173761a0a8ce40a4238793b5c18e452f76446/D5/S1/Recurrence/Invariants/HannaA382316CoefficientPositivity.lean#L265) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/8a9173761a0a8ce40a4238793b5c18e452f76446/D5/S1/Recurrence/Invariants/HannaA382316CoefficientPositivity.lean#L265) | No public receipt |
| Theorem (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/8a9173761a0a8ce40a4238793b5c18e452f76446/D5/S1/Recurrence/Invariants/HannaA382316CoefficientPositivity.lean#L265) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/8a9173761a0a8ce40a4238793b5c18e452f76446/D5/S1/Recurrence/Invariants/HannaA382316CoefficientPositivity.lean#L265) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
