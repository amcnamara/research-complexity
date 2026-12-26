# Odd marked clusters predict the cost on two cyclic graph families

DEPEND · `cr-cycles` · `reuse` · 26 December 2026 UTC. Candidate hand proof. Extends [the forest result](../cr-reuse/forest.md) and uses [its clipping and parity argument](../cr-reuse/reuse.md) at `b0f7337e9629223424ad051c0fd9e5ed9b0be214`. Same author as that ticket. Independent review and literature priority remain open.

## Decision

For a known finite zero-field ferromagnetic Ising reference $A$ with arbitrary finite couplings, mark any vertices and multiply the density by $`1+\rho(-1)^T`$, then normalize. Here $T$ counts negative marked spins. Let $R$ be the expected number of odd marked clusters under the **actual** Edwards–Sokal marginal of $A$. At fixed $`0\lt\epsilon\lt\rho/2`$ and $`0\lt\rho\lt1`$ the following two sufficient conditions each give

```math
 K_\epsilon=\Theta(\sqrt{1+R}),\qquad
 \inf H_2(\text{label})=(\rho-2\epsilon)\log_2\sqrt{1+R}+O(1).
```

* [Blocks and parallel paths](parallel.md). Replace every edge of a simple skeleton by arbitrarily many paths with fresh disjoint interiors. In each biconnected block only the skeleton cycle rank must stay bounded. Arbitrarily many such blocks may meet at articulation vertices. There is no bound on the cycle rank of an expanded block. The [bounded-rank proof](blocks.md) supplies the residual estimate. Given the decomposition, $R$ uses linear arithmetic work at fixed rank bound.
* [Odd sets and a join](packing.md). On any graph, the price $U$ of a fixed parity join and a weighted packing value $L$ from isolated odd sets bracket $R$. If $`1+U=O(1+L)`$, they certify the formula. For example, on complete graphs with all vertices marked, matching strength $`(\log n)/4`$ and every other strength $`1/n`$, the cost is order $`n^{1/4}`$ labels. This includes a regime with growing simple skeleton rank.

Constants may depend on the fixed bound in the applicable condition and on the tilt and error. Choose one list of normalized Gibbs laws on all visible sites in advance. Allow arbitrary fields and pair interactions, even different complete graphs per label. One global random index chooses the component. Count labels, or separately Shannon entropy in bits, at whole-law total variation at most $`\epsilon`$. Fixed addresses cost $`\lceil\log_2 K_\epsilon\rceil`$ bits. Computation, precision, normalization and private randomness are free. No auxiliary sites or shared partition. The estimates hold with or without limits of components. Learning, inference and the cost of producing exact real weights are separate questions.

### Why one statistic suffices

The lower bound restricts likelihood thresholds to fair cluster colors **within the reference**. The upper bound uses a single integer linear statistic fixed before the label is chosen. The weighted clipping estimate applies to all proposed components together, including those spanning many counts. The same list achieves both upper bounds. See [the two estimates and transfer](blocks.md#two-sufficient-estimates).

There is also a deterministic way to recover the witness in the first family. For two marked sites alone $`R_{\{i,j\}}=2\Pr(i\not\leftrightarrow j)`$. Repeat the count calculation for all pairs to obtain both prices and spin correlations. Minimize over pairings of marked vertices with optional singletons. This equals the unrestricted join minimum because disconnection is a pseudometric. Add a dummy vertex for singleton edges, decompose a join into trails between odd vertices and cycles, discard cycles and shortcut each trail. Two singleton prices sum to two, at least any direct pair price. Equivalently use one dummy copy per mark in a perfect matching, allowing zero-cost dummy pairs. Add the selected linear forms with signs chosen successively so their inner products with the prior partial sum are nonpositive. All those inner products use only the same reference correlations. The linear-work claim for $R$ does not include this search or pricing the levels.

## Adverse tests

The frozen prediction used the true $R$ on arbitrary graphs. The results settle the two conditions above. Two tests show why natural simplifications fail.

* [Matched partition laws](matched.md). The same single block and same marked sites have identical marked partition laws under independent opening with probabilities $`\tanh J_e`$. With $m$ paths per link, one source eventually needs one label and zero entropy. The other needs $`\Theta((9/8)^{m/2})`$ labels and entropy linear in $m$. The proof keeps every internal spin visible to the proposals.
* [A limitation of the second condition](packing.md#a-failure-of-the-regional-certificate). In another ring every regional lower certificate has $`L=o(1)`$ although $`R\sim(21/20)^m`$. The first theorem still applies. This failure concerns a proof method. Neither test refutes the true marginal criterion.

The remaining implication for arbitrary graphs is to control both the lower tail and the price of a prechosen statistic beyond these classes. A sufficient target is $`\mathbb E[(1+F)^{-1/2}]=O((1+R)^{-1/2})`$ and $`W_\phi=O(1+R)`$. A failure of either estimate alone would leave open other representations or converses. The broader `reuse` obligation for general collective tilts remains open.

## Verification and reproducibility

Run in this directory with Python 3.14.0, no third-party libraries.

```sh
python3 -B -W error cycles_check.py
python3 -B -W error packing_check.py
```

* [Cyclic checks](cycles_check.py) compare exact bond and spin sums, the first two moments from two-terminal tables, the frozen statistic on every spin configuration and the short-path charges. The four rings use 294 markings in total, including every marking on an eight-site heterogeneous test with a zero coupling. The two finished counts on triangles glued at one vertex have covariance $`-2/27`$. The matched formula agrees exactly with repeated series and parallel composition for seven sizes through $`m=16`$, $`N=658`$.
* [Dense checks](packing_check.py) compare the independent upper graph, true law and a fixed join on three complete-graph tests. Overlapping regions use a rational version of the Hölder step. A fourth case has two marked paths with every chord and interpath edge. These are finite checks of the ingredients. They do not optimize general mixtures.
* [Lean](Charges.lean) proves the finite conditional variance charge (11) given (10) and the endpoint parity hypotheses. It also proves the finite density comparison. Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, command `lake env lean --trust=0 -DwarningAsError=true /absolute/path/to/Charges.lean` in the pinned Mathlib project. All four printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. [Earlier clipping formalization](../cr-reuse/Clipping.lean) has separate coverage. Graph decomposition, tensorization, (10), join bounds, regional estimates and the full cost transfer remain hand arguments.

## Comparison and next decision

* [Edwards and Sokal (1988)](https://doi.org/10.1103/PhysRevD.38.2009) give the coupling. [Grimmett and Janson, Theorems 3.1–3.3](https://arxiv.org/pdf/0709.3039#page=7) couple even subgraphs and random clusters, including conditioning to make specified parities feasible. The historical [terminal-sign record](../../../../../../../../branches/coherent-current-sectors-for-the-terminal-sign.md) at `956d99050bf7caac34831782a8f2c2a006a9749d` also uses parity eligibility. The present argument needs the number of violations in the unconditioned marginal and a statistic fixed across all draws.
* [Aspnes, Beigel, Furst and Rudich, Theorem 3.1](https://www.cs.yale.edu/homes/aspnes/papers/stoc91voting.pdf) supplies the parity threshold estimate. [Gomory and Hu, *Multi-Terminal Network Flows*](https://pages.stern.nyu.edu/~rgomory/academic_papers/11_flows.pdf) supply the cut tree with fundamental minimum cuts used on the bounded core. The [nonsymmetric Efron–Stein inequality](https://doi.org/10.1214/aos/1176349952) supplies variance tensorization. For (15) see [Finner's inequality, Theorem 5.3.11](https://ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/mit18_225_f23_lec17-18.pdf#page=21) and compare [Gavinsky et al., Theorem 1.1](https://arxiv.org/pdf/1205.1478#page=2) on indicators sharing independent variables. These are inputs to the deductions above.
* Searched program and cumulative records, semantic matches, the offline scholarly graph and public text for odd clusters, Ising parity, correlation bounds, marked components and concentration. Some semantic indexes were stale. Offline coverage includes S2AG CS dated 2026-11-10, arXiv metadata through December 25 and Crossref-to-arXiv through July. Checked incoming and outgoing links under both arXiv and DOI for [Random Even Graphs](https://doi.org/10.37236/135) and [the read-family bound](https://doi.org/10.1002/rsa.20532). Outgoing coverage was empty there. Several older DOIs, including the cut tree, coupling, variance and [published threshold article](https://doi.org/10.1007/BF01215346), did not resolve in that local citation snapshot. Differences between editions and literature priority remain open.

**Recommendation.** Request independent review of (8), especially the orientation in (13) when paths share hubs, and the price separation (14). A distinct successor would test a uniform implication on simple bounded-degree expanders with inhomogeneous strong interactions where neither certificate is comparable. A counterexample must separate actual label prices at fixed error. No change to the other investigations follows from this candidate.
