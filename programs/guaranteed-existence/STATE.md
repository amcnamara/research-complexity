# What is established and what to check first

**Prepared, no run started.** The following questions appeared in the cited versions. Recheck later papers and errata before treating them as still open. Search the [citation ledger](../../metrics/2026-12-25-circuits/seeds.tsv) by DOI, including the JACM version and the ICALP and ITCS records. The [document manifest](../../metrics/2026-12-25-circuits/documents.tsv) pins available texts.

## Benchmarks

1. [Göös et al., `2.5 question 3, Theorem 3 and `3](https://arxiv.org/pdf/2205.02168v3) ([journal](https://doi.org/10.1145/3663758)) ask whether unary Nullstellensatz polynomially simulates integer Nullstellensatz on CNFs. Use their twin literals, degree and size conventions. Charge the bit length of each binary integer separately. Report effective construction time if available. A single certificate with a huge coefficient gives no lower bound on alternative proofs.
2. [Potechin and Zhang, `4 question 2, Definition 30 and Appendix C](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) ask about superpolynomial total coefficient lower bounds or improved upper bounds for the ordering principle. Their construction costs $2^n-n$. The [long version](https://arxiv.org/pdf/2205.03577) reports real LP value 52 at six labels. This is below 58. Their question 1 distinguishes surplus pigeons, with and without functionality. A result for either example needs a small binary comparator to address question 3 above.
3. [Buss, Fleming and Impagliazzo](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/TfnpProofSystems/TFNP.pdf) give a Polynomial Calculus characterization and general criteria using reflection or a universal family. Check the actual problem and the costs of the reductions. A request to find *any* such characterization is obsolete.
4. [Li, Pires and Robere](https://doi.org/10.4230/LIPIcs.ITCS.2024.74) describe intersection classes. [Alekseev and Gaevoy](https://doi.org/10.4230/LIPIcs.ITCS.2026.8) give direct polynomial-size simulations from Resolution together with unary SA or unary NS to the corresponding reversible systems. An argument paying an exponential width overhead may already be subsumed.

## Model boundaries

For a fixed contradictory formula the search input is an assignment. Return a clause it violates. In the query model of Göös et al., unary NS corresponds to PPAD, unary Sherali–Adams to PPADS, reversible Resolution to SOPL and its terminal variant to EOPL. Preserve degree plus log size and the cost of individual queries. Check the exact system before using the parity analogue over the two-element field. A directed endpoint and parity of an undirected graph are different guarantees.

| Local evidence | What survives | What needs proof |
|---|---|---|
| [Ordering principle](../../metrics/2026-12-25-total-search/ordering.md) | Exact nonnegative dual baseline and a necessary cancellation inequality, pending review | A signed dual satisfying every refinement or an economical primal |
| [Cubic matching audit](../../metrics/2026-12-20-cubic-matching-v3-audit.md) | Polynomial Calculus reasoning in its stated field and encoding | A costed translation before changing field, dynamic rules or auxiliary variables |
| [Normal witnesses](../../branches/normal-channel-search.md) and [readout bounds](../../branches/normal-search-signatures.md) | Oddness and restricted decoder controls | A directed reduction accepting every valid output. Oddness alone supplies no PPAD hardness. |

The practical test for a proposed improvement is whether it changes one of these external comparisons while holding the underlying relation fixed.
