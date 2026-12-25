# Current evidence

**Prepared, no run started.** All new claims require independent review. Read the [comparison and source ledger](../../metrics/2026-12-25-circuits/README.md) before selecting a theorem. Write $F=\lceil\log_2(n+1)\rceil$ for $n$ input bits.

| Result | What can be used | Scope still missing |
|---|---|---|
| Markov and Fischer | Chain decreases characterize feasibility. Simultaneous inversion uses $F$ gates at polynomial size. | A bound on decreases does not bound the size at that budget. |
| Kardeş §§5–6 | Fixed savings for monotone P/poly. The feasible one-output NP threshold is $F-1$. | A fixed loss on a monotone NP family would suffice if accompanied by superpolynomial size. The unrestricted nonmonotone $F-2$ example does not suffice. |
| [Dense matching](../../branches/shared-negation-lower-bounds-for-ordinary-bipartite-perfect-matching.md) and [shared inversions draft](../../preprints/MatchingInversions.pdf) | Preserve the witness against the first inversion. Track side length separately from input length. | Matching admits polynomial-size general circuits. A lower bound here measures the price of the restriction. |
| [Promised matching](../../branches/sharing-negations-across-promised-matching-decisions.md) and [forest parity](../../branches/optimal-shared-inversions-for-matching-by-forest-parity.md) | Test what separate outputs cost when they must share gates. | A promise or a vector of outputs changes the model. |
| [Fathi, p. 240](https://zenodo.org/records/25582128) | Logarithmic middle-layer simulation is an explicit external question. Theorem 82 concerns prescribed choices with supplied decrease counts. | An arbitrary inexpensive transcript can differ from a prescribed rank. Test every allowed choice before inferring a size lower bound. |
| [Central interval translation](../../metrics/2026-12-25-circuits/central-bands.md) | One padded interval covers all blocks with a shared inverter. Under a sparse hard-host premise, universal widths are at most logarithmic. | Hand argument and [finite checks](../../metrics/2026-12-25-circuits/central_bands.py). No growing-width upper bound or external Lean build. |

The evidence standard is the best statement **in the same model**. Compare Cruz, Thompson, Nunley, Xie and the pinned Cslib Frontier source before advancing a numerical improvement. Record which propositions actually relied on the selected-host premise.
