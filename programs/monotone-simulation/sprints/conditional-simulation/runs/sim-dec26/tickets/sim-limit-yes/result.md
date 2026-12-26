# LIMIT handback · equal copies only on the yes side

**Candidate for [obstruction](../../../../../../OBLIGATIONS.md).** The extra factor $`\sqrt{\log N}`$ persists even when the no population is unrestricted. For a schedule of positive integer denominators $`m`$, the scale for forcing divergence of the common score of the **same law** is

```math
T=b^2\sqrt{\frac{\log N}{R}}
\asymp \frac{N}{(\log N)^{1/4}},
\qquad R=(\log_2 N)^{3/2}. \qquad (16)
```

At $`m=\Omega(T)`$ the implication always holds. Below that scale it fails whenever the restricted premise is attainable, using the earlier hand implication from a common gap to positive bands. With growing positive bands supplied, at $`m=\Theta(b^2/\sqrt R)`$ there are actual HC laws with zero common score and diverging normalized restricted score, even testing every denominator up to $`m`$.

## Same weights, populations and costs throughout

Use [the direct linear placement](../sim-limit-hidden/compression.md) at `98bb468c292444954106cef750795ad10545f94f`. At order $`V`$ put $`N=\binom V2`$ and $`b=\lfloor\delta V\rfloor`$ for sufficiently small fixed $`0\lt\delta\le1/200`$. HALF-CLIQUE (HC) asks for a clique on at least half the vertices rounded up. Join the source to a clique of size $`\lceil V/2\rceil-\lceil b/2\rceil`$. Fill to each integer weight $`w`$ from $`\lceil N/3\rceil`$ to $`\lfloor 2N/3\rfloor`$ by prefixes of a uniform order on the edges meeting outside vertices. Condition on no threshold clique involving outsiders at the largest prefix even after completing the core. Apply an independent uniform vertex permutation. Only $`w`$ is visible.

Use one finite input-independent law of single-output circuits per order. Charge binary AND and OR and at most $`\lfloor\log_2 N\rfloor`$ unary NOTs per draw including input negations. Wires, constants, fan-out and sharing are free. Each successive NOT input after freezing every earlier output prefix, including unreachable ones, has a positive unbounded-fan-in description of depth at most two. Require polynomial mean actual size and polynomial mean total size of these descriptions. Positive continuations can have arbitrary depth. All implications concern structural nonuniform size.

Let $`P_Z(w)`$ average acceptance on source $`Z`$ over filling, permutation and draw. Fix a yes distribution $`\mu`$ and a no distribution $`\nu`$ on source graphs over the whole interval of $`W`$ middle weights. Minimize

```math
\frac1W\sum_w\left(\mathbb E_\mu P_Z(w)-\mathbb E_\nu P_Z(w)\right)_+ .
```

Write $`H`$ for the unrestricted minimum. It is the best worst-pair signed gap for a single selector on weights by finite minimax. Write $`Y_m`$ for the minimum when **only** $`\mu`$ must consist of exactly $`m`$ equally weighted copies with repetitions. Write $`F_m`$ for the version with at most $`m`$ positive sources of arbitrary masses, still allowing arbitrary $`\nu`$. Then $`H\le F_m\le Y_m\le U_m`$, where $`U_m`$ requires equal copies on both sides. We do not use monotonicity in the denominator.

## Upper bound and abstract sharpness

Put $`M=\min(m,N)`$, $`A=\min(M,R)`$ and $`J_m=\sqrt{A(1+\log(M/A))}`$, using the natural logarithm without a subscript. The [earlier rounding bound (1)–(4)](../sim-limit-uniform/rounding.md) at `08cddb74b7dcd8e6c26295f29389bb1e90a058fa` gives

```math
0\le Y_m-H\le C J_m/m . \qquad (17)
```

One may just round the minimizing yes population, keeping the no population unchanged. The input is variation $`O(R)`$ of each source response in weight order, from [hidden variation (1)](../sim-limit-hidden/compression.md#why-variation-is-available) and [the slice estimate](../sim-limit-scattered/variation.md) at `96353e2ec5bafdefe6999d9382f765616d216d72`. The rounding preserves total count, controls squared error by spectral constraints and ends by pairwise swaps. The positive part is 1-Lipschitz. For $`m=\Omega(T)`$, (17) bounds $`b^2(Y_m-H)/R`$ by a constant.

In the [earlier abstract dyadic table](../sim-limit-uniform/dyadic.md#four-increasing-profiles-per-sign-row) exchange the classes and replace every entry $`p`$ by $`1-p`$. There is now one no row. Every corresponding signed difference is unchanged, and variation remains $`O(R)`$. Thus $`H=Y_{2m}=0`$ and $`Y_m\asymp J_m/m`$, with no HC supply hypothesis. The old **graph** construction itself has $`Y_m=0`$ at every denominator because one can repeat its comparison yes against its arbitrary no mixture. Swapping the roles by circuit duality changes the target.

## Genuine HC sources

Suppose positive HC circuits are exact on every ambient band of $`D`$ consecutive weights, one polynomial bound across all orders and starts, $`1\le D\le(\log_2 N)^{O(1)}`$. Fix $`1\le m\le N^a`$ for any constant $`a\ge1`$. [Positive tests (1)–(6)](blocks.md) and [mixtures (7)–(15)](mixtures.md) give a single admissible law with

```math
H=Y_{2m}=0,\qquad F_m=0\ \text{if }m\ge2,\qquad
\min_{1\le u\le m}Y_u\asymp Y_m
\asymp\min\left\{\frac{DR}N,\frac{J_m}m\right\}. \qquad (18)
```

The exact comparison uses one no graph and a mixture on $`Gk(P-1)+1`$ displayed yes graphs. Each active yes graph has mass $`1/(2m)`$, with the balance on one slack graph. A source edge count identifies a short block, and two sums of sorted degrees distinguish many yes types within it. A positive edge test among high-degree vertices certifies the label locally. The outside count and a reversed weight order implement two complementary bounds without requiring a global positive test for HC.

Every noncomparator no graph contributes a list-independent term to the specified bounds. So does every unassigned yes graph. Subtracting the two list discrepancies cancels these terms. If the comparator has mass at least one half, every active coordinate differs from its scaled target by at least $`1/(4m)`$ at **every** denominator through $`m`$. A tree of signed intervals accumulates this cost in mean absolute error. If the comparator has less mass, a uniform clipped band charges the remaining no mass. The proof keeps unequal probabilities for the two orientations, takes positive parts only after the hidden averages and charges decoder errors before concluding exact zero.

## Control with the same unrestricted no side

For arbitrary masses on at most $`m`$ yes graphs the corresponding scale is $`b^2/\sqrt R`$. The upper bound $`F_m-H=O(\min(m^{-1/2},\sqrt R/m))`$ follows by [fractional compression (2)–(4)](../sim-limit-hidden/compression.md#a-finite-compression-lemma) at `98bb468c292444954106cef750795ad10545f94f`. The previous example used the no support bound essentially. The following change to (18) gives the matched baseline with the restriction on yes graphs.

Keep the width premise. For $`1\le m\le cN`$ with sufficiently small fixed $`c\gt0`$ take the parameters of [the phase construction](mixtures.md#phase-length-and-number-of-types) with $`k=\lfloor s/2048\rfloor=\Theta(R)`$, $`P=2`$ and

```math
G=\lceil 2m/k\rceil,\qquad
L=2\min\left\{p^2/2,\left\lfloor B_0/(2G)\right\rfloor\right\},
\qquad p=2^{\lfloor(\log_2 b)/8\rfloor}.
```

Here $`2G\le B_0`$ by the choice of $`c`$. We have $`kL=o(b)`$, $`GL=o(b^2)`$ and $`GL\ge D`$ eventually, since $`L=p^2`$ or $`GL\ge B_0/2`$. Omit the slack type and use the uniform target on the $`Gk\ge 2m`$ active types. In (12) use $`x_{gi}=a_{gi}-\lambda/(Gk)`$ for the actual assigned mass $`a_{gi}`$ and comparator mass $`\lambda`$. At least half of the types are absent. If $`\lambda\ge1/2`$ then $`\sum_{g,i}|x_{gi}|\ge1/4`$. There is one internal interval and the two leaves give opposite signs. The sign row bound in (13) therefore gives mean absolute signal at least a constant times $`1/(G\sqrt k)`$, by summing the group norms and using $`\|x_g\|_2\ge\|x_g\|_1/\sqrt k`$. With the same clip mode and a tilt $`N^{-5}`$, (14)–(15) give

```math
H=0,\qquad F_m\gtrsim
\min\left\{\frac{DR}N,\frac{L}{B_0\sqrt k}\right\}
\ \gtrsim\ \min\left\{\frac{DR}N,\frac{\sqrt R}m\right\}. \qquad (19)
```

Indeed $`p^2/\sqrt k\gg D`$. When the cap is inactive, $`G\ge2`$ eventually, so $`G\le4m/k`$ and $`GL\ge B_0/2`$. The bare half-clique against the empty graph and fractional compression give matching upper bounds. Thus the extra factor in (16) compares two tests with exactly the same unrestricted no side. The laws witnessing (18) and (19) are different.

## Quantifiers and the supply of bands

Consider the statement that **every** admissible family satisfies

```math
\frac{b^2Y_m}R\to\infty\quad\Longrightarrow\quad\frac{b^2H}R\to\infty .
```

Suppose first $`m=o(T)`$ and some family attains the premise. If it fails the conclusion, that family already refutes the statement. Otherwise use [the common-score implication (16)](../sim-limit-averages/result.md#decision-rule) with [fixed source populations (11)](../sim-limit-averages/paths.md#fixed-source-distributions) at `f317360fbcbf746bfb0ccd82abd9e96da436311c`. For fixed cost bounds and a sufficiently small fixed reciprocal integer $`\beta`$ it gives exact positive circuits on every band at order $`v=\lfloor b^\beta/128\rfloor`$, with one polynomial degree, when

```math
H\ge C'/b^2,\quad 1\le d\le\binom v2+1,\quad
(d-1)R\le c' b^2H .
```

Allowed widths thus grow. The order map from $`V`$ to $`v`$ is unbounded, nondecreasing and has increments at most one eventually, with $`V`$ polynomial in $`v`$. It supplies every sufficiently large order, including the ambient orders needed in (18). Use enclosing bands to trim to some $`D\to\infty`$ capped by $`\lfloor\log_2 N\rfloor`$. Applying (18) gives a new admissible family with $`H=0`$ and

```math
\frac{b^2Y_m}R\asymp
\min\left\{D,\frac{N J_m}{mR}\right\}\longrightarrow\infty . \qquad (20)
```

For $`m\le\sqrt N`$ use $`J_m\ge1`$. Above $`\sqrt N`$, $`J_m\asymp\sqrt{R\log N}`$. In particular at $`m=\Theta(b^2/\sqrt R)`$ the right side has order $`\min(D,\sqrt{\log N})`$. If $`m`$ only fails to be $`\Omega(T)`$, perform the replacement on a subsequence where $`m/T\to0`$ and keep the original attaining family elsewhere. This preserves one polynomial bound, possibly with a higher fixed degree. It always compares both scores of **one family**. Replacing (18) by (19) gives the same nonvacuity argument for the arbitrary-mass baseline at its smaller scale.

**First missing implication.** Ordinary polynomial size supplies width one by computing missing input polarities at a known weight using positive thresholds, then propagating both polarities. That only gives a bounded normalized rate in (18). This argument leaves open whether ordinary size supplies a diverging restricted score, and whether another method could extract growing bands directly from that score below (16). It gives no improved K3 budget.

## Sources and checks

[Larsen, PartialColor steps 3–4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.48/LIPIcs.STACS.2019.48.pdf#page=9) supplies the spectral partial coloring comparison. [Li and Nikolov, Lemma 9 and Claim 10](https://arxiv.org/pdf/2303.08167#page=7) treat Haar discrepancy for signs. See also the [journal version](https://epubs.siam.org/doi/abs/10.1137/23M1566790). Here multiplicities give variable magnitudes via the earlier [walk proof](../sim-limit-uniform/dyadic.md#average-absolute-discrepancy). [Błasiok and Meierhöfer, Definition 2 and Theorem 3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.4/LIPIcs.CCC.2025.4.pdf#page=3) compare isolated cliques with a random graph distribution. Our local degree tests require the paired weight and outside counts and serve a distributional minimization over **all** sources.

I checked published program records and the historical index, semantic and lexical matches, Lean names, primary statements and citation and reference leads. Searches covered equal-weight approximation, discrepancy, degree sequences and monotone clique tests, including arXiv 2303.08167, 1711.02860, 1811.01102, math/0601369 and 2501.09545. Local coverage used S2AG CS v2 dated 2026-11-10, arXiv 316 with changes through 2026-12-25 and Crossref to arXiv through 2026-07. S2AG citation coverage is partial from 2020. The local historical index warned of staleness. Publication identifiers 10.1137/23M1566790, 10.4230/LIPIcs.STACS.2019.48 and 10.4230/LIPIcs.CCC.2025.4 had no resolved local match. The primary links above identify the versions compared. Priority remains open.

**Verification.** Use `python3 -B blocks.py` and `python3 -B mixtures.py` in this folder. Both passed, including all six-vertex sources, boundary checks, repeated types, unequal address probabilities and exact ties. The two proof notes give counts and coverage. I matched the cited parent files with their revisions and replayed the parent rounding, dyadic, hidden compression, phase, group, tag and source path diagnostics. Compression and rounding used Python 3.13 with NumPy 2.3.4.

**Continuous adverse test.** Run `python3 -B continuum.py`. In the ideal comparison use one sign coordinate, unit address probabilities and $`M_0`$ clips. For comparator mass $`\lambda\in[0,1]`$ and unassigned yes mass $`r`$, allow the net background subtracted at each cell to range independently over $`[-r,1-\lambda]`$. This relaxes the graph constraints but still shares the value across both lists. If $`f^\sigma`$ is the forward discrepancy before that subtraction, the sum over lists and orientations before the mode factor is

```math
\sum_{\sigma\in\{+,-\}}\left(a_0+\max\{a_0,|f^\sigma-x|\}\right),
\qquad a_0=(1-\lambda)/M_0 .
```

The objective is convex and symmetric in $`x`$ about $`(f^++f^-)/2`$. Project that midpoint to the allowed interval. Since both $`f^\sigma`$ are affine in $`\lambda`$, the minimum over $`\lambda`$ occurs at an endpoint or a breakpoint of these piecewise linear costs. I checked 4,597 candidate points over 412 small populations using exact rationals. Interior choices beat both endpoints in 317 cases. With three blocks, two leaves, $`m=4`$ and 53 clips, a yes population split equally between slack and unassigned attains the relaxed minimum $`1/170`$ at $`\lambda=32/85`$ after the mode and phase factors. All lower bounds survived, with five exact ties at $`2m`$. The relaxation tests the inequality and need not itself be realizable on graphs.

The 21 declarations in [Blocks.lean](Blocks.lean), [Core.lean](Core.lean), [Mixtures.lean](Mixtures.lean) and [Support.lean](Support.lean) passed read-only Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0` and warnings fatal. I checked the compiled imports before use and replayed the parent `Counts.lean`, `Rounding.lean` and `Walk.lean`. Axioms reported were within propext, Classical.choice and Quot.sound. `Support.lean` checks absent mass and aggregation for (19). The general spectral and probability arguments, sign matrix, implementation size, placement transfer and asymptotics remain hand proofs. The [previous independent check](../sim-check-scattered/review.md) at `c64a5ad16e66c10e83a4cdf5731da4417c913639` covered the underlying variation estimate in its original scope.

**Review decision.** Test (5)–(6) on both partial ranges with all earlier blocks enabled, then (12)–(15) with comparator mass different from assigned mass. A distinct next question is whether separate weight selectors for individual yes sources against an unrestricted no population can yield growing bands without recovering the common selector of this same law.
