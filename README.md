# Exact six-color counterexamples to the domination bound in Problem 2 of Babu, Brešar, Lakshmanan S and Samadi

**Authors:** Haobo Ma, Wenlin Zhang

An earlier rook-graph construction gave a negative answer to Problem 2 of Babu, Brešar, Lakshmanan S and Samadi (arXiv:2510.10284v1, §8, p. 17) with an unbounded ratio (K1taikuY0 with OpenAI Codex, 11 December 2026, [4, Theorem 1 and §2]). We determine the exact 2-distance mutual-visibility chromatic number for a different family. The three-vertex path times the Heawood graph requires six colors against the proposed eight. For the product of that path with two k by k arrays joined across copies by row or column agreement, the same minimum holds for k ≥ 4. The square case of the domination formula of Singh and Nozarpour gives the proposed bound 4k−4.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25700286](https://doi.org/10.5281/zenodo.25700286)
- Concept DOI: [https://doi.org/10.5281/zenodo.25700285](https://doi.org/10.5281/zenodo.25700285)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [babu-bresar-lakshmanan-samadi-2025-problem-2](https://mathesis-omega-research.apps.chrono-ai.fun/papers/babu-bresar-lakshmanan-samadi-2025-problem-2?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Exact six-color counterexamples to the domination bound in Problem 2 of Babu, Brešar, Lakshmanan S and Samadi. Mathesis, version 1. https://doi.org/10.5281/zenodo.25700286

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/623779373afa0fc1af9019fd7cdbe279c6f6e65c/D5/S3/Combinatorics/Graph/MutualVisibility/BabuProblem2Refutation.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/623779373afa0fc1af9019fd7cdbe279c6f6e65c/D5/S3/Combinatorics/Graph/MutualVisibility/BabuProblem2Refutation.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
