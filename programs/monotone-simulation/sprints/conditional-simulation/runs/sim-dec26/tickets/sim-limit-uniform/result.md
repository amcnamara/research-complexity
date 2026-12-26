# LIMIT handback · uniform source multisets

**Candidate decision for [obstruction](../../../../../../OBLIGATIONS.md).** Equal copies raise the support scale for forcing common-score divergence by a factor of $`\sqrt{\log N}`$. For populations with repetitions and exactly $`m`$ copies per label the scale is

```math
T=b^2\sqrt{\frac{\log N}{R}}\asymp\frac{N}{(\log N)^{1/4}},
\qquad R=(\log_2 N)^{3/2}. \qquad (15)
```

At $`m=\Theta(b^2/\sqrt R)`$, divergence of $`b^2U_m/R`$ can force divergence of $`b^2H/R`$ for every law only if no family achieves the premise. This statement uses the earlier hand proof transferring common gaps to positive bands. With growing positive bands supplied there are actual HC laws with $`H_m=H=U_{2m}=0`$ and diverging normalized $`U_m`$. Even testing every denominator up to $`m`$ misses this zero.

## Model and comparison

Use [the direct hidden placement](rounding.md) from [the arbitrary-mass question (14)–(17)](../sim-limit-hidden/result.md) at `98bb468c292444954106cef750795ad10545f94f`. At ambient order $`V`$ write $`N=\binom V2`$, $`b=\lfloor\delta V\rfloor`$ for sufficiently small fixed $`\delta\gt0`$. HC asks for a clique on at least half the vertices rounded up at each order. Both populations are on $`b`$-vertex sources. Join and fill by the safe common prefix experiment, with independent uniform data relabelling. **Only middle weight is visible.** Fix the same populations over the whole interval. At each weight take the positive part of the yes mean minus the no mean after averaging the populations, placement and circuit randomness. Then average uniformly over weights.

Use one finite input-independent law per length. Count binary AND and OR and at most $`\lfloor\log_2 N\rfloor`$ unary NOTs per draw including input inversions. Constants, wires, fan-out and sharing are free. Require polynomial mean size and polynomial mean total size of positive depth-at-most-two unbounded-fan-in descriptions of successive NOT inputs at all frozen prefixes, including unreachable ones. The positive continuation may have arbitrary depth. The results concern structural nonuniform size.

The three minima $`H\le H_m\le U_m`$ use unrestricted populations, populations on at most $`m`$ graphs per side with arbitrary masses, and uniform multisets of exactly $`m`$ graphs per side with repetitions. The common selector value is $`H`$ by finite minimax. All three quantities refer to the same law and source order.

## How much does integrality cost?

Put $`M=\min(m,N)`$, $`A=\min(R,M)`$ and $`J=\sqrt{A(1+\log(M/A))}`$.

* [Rounding (1)–(5)](rounding.md) at `13d4dede0dcf5812b58b89b959da342bc2037f04` proves $`U_m-H\le C J/m`$ for every law. After fractional compression, freeze integer copies. For the remaining fractions use the $`O(R)`$ variation of the source curves, preserve the sum, bin averages and leading singular coordinates, and keep each movement orthogonal in response space to the accumulated error. Each halving costs $`O(R)`$ in squared error in count units. Finish by swaps preserving the sum and controlling the potential in (3).
* [The old groups (6)–(8)](flat.md) at `5b42e1c13d10756c011cf6fae6ac8143123e6fc0` give a control. For $`L=kG`$ marked no types in $`G`$ groups of size $`k`$, with band margin $`h=DR/N`$, one missing copy gives $`U_{L-1}\asymp\min(h,1/L)`$ and $`H_{L-1}\asymp\min(h,k/L^2)`$. The exact order for all $`m\le N`$ includes a minimization over the number of unmarked copies. It never forces loss above order $`\sqrt R/m`$.
* [The dyadic comparison (9)–(14)](dyadic.md) at the same revision gives matching abstract tables of variation $`O(R)`$ with $`U_m-H\asymp J/m`$. The construction also gives the following HC statement. Fix $`m\le N^C`$ for any fixed $`C\ge1`$. Assume a positive HC circuit on every ambient band of width $`D`$, exact throughout that band, with one polynomial bound for all starts and lengths and $`1\le D\le(\log_2 N)^{O(1)}`$. There is one law with polynomial costs even in the worst case and

```math
\begin{aligned}
H=U_{2m}&=0,\qquad H_m=0\ \text{for }m\ge2,\\[0pt]
\min_{1\le u\le m}U_u&\asymp U_m
\asymp\min\left\{\frac{DR}N,\frac Jm\right\}.
\end{aligned} \qquad (16)
```

The crucial population assigns each active no type mass $`1/(2m)`$, with the remaining mass on one slack type. If at least half the no population is marked, each active type incurs absolute discrepancy at least $`1/(4m)`$ for **every** denominator up to $`m`$. A binary tree of intervals makes these discrepancies contribute at many scales. The mean absolute sum in each coordinate on a random path is at least that of a simple walk with step size $`1/(4m)`$. A fixed matrix of signs combines the coordinates. Each signed interval function splits into a difference of increasing profiles, implemented with weight thresholds and their complementary orders. The earlier address guards are unchanged. A uniform clipped band inside each selected interval pays for unmarked no mass. No selector learns any choice of the draw.

## Divergence for a single law

For $`m=\Omega(T)`$ the normalized loss $`b^2(U_m-H)/R`$ is bounded by (4), so restricted and common divergence are equivalent. If a quantitative gain is specified, subtract $`C J/m`$ before using the [earlier band implication (16)](../sim-limit-averages/result.md#decision-rule) in its [fixed-population version (11)](../sim-limit-averages/paths.md#fixed-source-distributions) at `f317360fbcbf746bfb0ccd82abd9e96da436311c`.

For $`m=o(T)`$ suppose some admissible family has $`b^2U_m/R\to\infty`$. If its $`b^2H/R`$ fails to diverge it is already a counterexample. Otherwise the earlier transfer gives every-start exact positive bands at order $`v=\lfloor b^\beta/128\rfloor`$ with one polynomial degree. It requires $`H\ge C'/b^2`$ and permits widths $`d\le\binom v2+1`$ with $`(d-1)R\le c b^2H`$, for a fixed sufficiently small reciprocal integer $`\beta`$. Consequently the available width grows. The integer order map $`V\mapsto v`$ is unbounded with increments at most one eventually, and $`V`$ is polynomial in $`v`$. Hence these bands are available at every sufficiently large order, including the **original ambient orders**. Trim with enclosing bands to some $`D\to\infty`$ capped at $`\lfloor\log_2 N\rfloor`$. Apply (16) to construct an admissible family with $`H=0`$ and

```math
\frac{b^2U_m}R\asymp\min\left\{D,\frac{NJ}{mR}\right\}\longrightarrow\infty . \qquad (17)
```

Indeed $`J\ge1`$ suffices at $`m\le\sqrt N`$, and $`J\asymp\sqrt{R\log N}`$ above $`\sqrt N`$. At $`m=\Theta(b^2/\sqrt R)`$ the order in (17) is $`\min(D,\sqrt{\log N})`$. If $`m`$ merely fails to be $`\Omega(T)`$, use a subsequence where $`m/T\to0`$ and keep the original premise family elsewhere. This still refutes the universal rule whenever its premise is attainable. The degree can increase to another fixed degree. The argument compares both scores of a single family in every counterexample.

**Scope boundary.** I have no existence proof for a diverging restricted score from ordinary polynomial HC size. That hypothesis supplies width one by using thresholds for missing input polarities at a known weight and propagating dual rails. It therefore gives only a bounded normalized gain in (16). The obstruction concerns recovery of the same common selector value. Whether another reduction could extract growing bands from the premise remains open. This establishes no new K3 budget.

## Attribution and verification

[Larsen's STACS paper, PartialColor steps 3–4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.48/LIPIcs.STACS.2019.48.pdf#page=9) uses leading spectral directions and controls the cross term with previous error. Here (2) also uses the variation estimate, fixed count and bin constraints. [Franks, Theorem 1.4](https://arxiv.org/pdf/1811.01102#page=2) proves a root-mean-square lower bound of order $`\sqrt{\log n}`$ for a six-permutation family. A lower bound in that norm alone would leave the mean absolute objective unresolved.

[Li and Nikolov, Lemma 9 and Claim 10](https://arxiv.org/pdf/2303.08167#page=7) compute the absolute discrepancy of the Haar matrix with sign coefficients. Their [amplification in Lemma 5](https://arxiv.org/pdf/2303.08167#page=4) uses all subsets to bound maximum discrepancy. The [journal version](https://epubs.siam.org/doi/abs/10.1137/23M1566790) describes this product construction. The locators above refer to the preprint. We allow variable magnitudes, average over $`\Theta(R)`$ sign rows via [the Euclidean section estimate](../sim-limit-hidden/groups.md#the-matrix), and realize the signed profiles on hidden HC draws. The sign estimate is classical. See [Artstein-Avidan et al., Theorem 9](https://arxiv.org/pdf/math/0601369#page=16).

I compared the program and historical index, semantic paper matches and lexical Lean results, checked primary statements and consulted citation and reference leads for spectral partial coloring, permutation discrepancy, Haar discrepancy and uniform approximation. Sources included S2AG CS v2 of 2026-11-10, arXiv 316 with updates through 2026-12-25, Crossref to arXiv through 2026-07 and targeted external searches. Identifiers included 1711.02860, 1811.01102, 2303.08167 and their arXiv DOI forms, 10.4230/LIPIcs.STACS.2019.48, 10.1137/23M1566790, 10.1109/FOCS.2012.84 and 10.1007/BF02773829. The first two published DOIs and the last had no resolved local corpus match. Earlier references are incomplete, the local historical index warned of staleness and the indexed Mathlib differs from the checked toolchain. Priority remains open.

**Local checks.** Run `python3.13 -B rounding.py` with NumPy 2.3.4 and `python3 -B` on each of `flat.py` and `dyadic.py`. All passed, including 64 multistage rounding cases, 369,808 count allocations for the earlier groups and 31,066 small dyadic populations. I matched the parent files to their pinned revisions and replayed the hidden compression, groups and phases, the source paths and the type tests. The 16 declarations in `Rounding.lean`, `Counts.lean` and `Walk.lean` passed read-only checks with Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0` and warnings fatal. I verified the compiled imports before use. Axioms reported were within propext, Classical.choice and Quot.sound. The proof notes detail the coverage, including the scalar tree comparison in (11). The general spectral rounding argument, sign row existence, circuit realization, earlier forward transfer and asymptotics remain hand proofs. The [prior independent review](../sim-check-scattered/review.md) at `c64a5ad16e66c10e83a4cdf5731da4417c913639` covered the underlying variation estimate within its original scope.

**Review decision.** Check (10)–(14) with repeated no types and mixed marked mass, including selection probabilities that differ between the two orientations. Then check the extra equality in the rounding stage and exact count in the last swap. A distinct next test is to require equal copies only on the yes side and allow arbitrary masses on the no side. The present lower example already has a single comparison yes and uses the no denominator essentially.
