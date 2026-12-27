# Does a third adaptive call save shared parts?

**PATH candidate.** No. With vanishing worst-case relative error, three calls still require $`(1-o(1))2^{u^2}/u!`$ nonempty parts. The leading count is attainable with two nonadaptive calls. The count lower bound holds for **every fixed call cap**. At three calls a separate argument controls the entropy even when the partition has arbitrarily many small parts.

## Statement

For $`u\ge2`$ let $`N=2^{u^2}`$, $`\tau=u!/N`$ and $k$ least with $`k!\ge N`$. A Boolean table $f$ labels the digraphs with loops on $u$ vertices. The source disagreement $\Delta$ is the probability that a uniform graph and its independently uniform relabelling get different bits.

Keep the experiment from [the two-call result](../logic-path-shared/result.md) at `a960b41edc1e033ff9b7106d605be5c38185d9e9`. Before seeing the table, fix a public polynomial-time partition of the $`V=(k+3)!`$ traversal ranks of a directed path into $L$ nonempty parts. A uniform rank $R$ determines a part $B$. Draw $`R'`$ uniformly within that part, independently of $R$ conditional on $B$. The parts have weights $`w_b=|b|/V`$. Both marginals are uniform. Run the same deterministic compiler separately on each rank, accessing $f$ solely through at most three adaptive bit calls per rank and table, including repetitions. There is no extra coin or table preprocessing.

Write $D$ for the resulting probability of different output bits. Require $`D=0`$ iff $`\Delta=0`$ and also the existence of two orders with different outputs iff $`\Delta\gt0`$, allowing orders in different parts. On positive instances let $\epsilon$ be the supremum of $`|D/\Delta-1|`$ over all tables at size $u$. Suppose $`\epsilon\to0`$.

* **Count.** Every such compiler has $`L\ge(1-o(1))/\tau`$. The same count bound holds when three is replaced by any fixed positive integer. The lower bound permits arbitrary finite rank supplies and unrestricted computation between calls.
* **Part weights at three calls.** Let $m$ be the number of source orbits and $`\eta=\epsilon+3\tau+m/N=o(1)`$. Then

```math
\sum_b\big(w_b-(1+\epsilon)\tau\big)_+=O(\eta^{1/4}).
```

* **Entropy at three calls.** The shared information satisfies $`I(R;R')=H(B)\ge(1-o(1))\log_2(1/\tau)`$ bits. The equality holds because $B$ is determined by either rank and the ranks are independent given $B$. A lower bound on the number of nonempty parts alone would allow the weight to concentrate on just a few parts.
* **Attainment.** The two-call construction gives $`L\le(1+O(u^{-2}))/\tau`$ and hence $`H(B)\le\log_2(1/\tau)+O(u^{-2})`$. The leading count and entropy scales both agree with the lower bounds. There is no strict leading saving.

## Why the selector matters

One extra answer can choose which orbit to compare. On [a concrete nine-vertex path test](selectors.md), a selector has expected response $`1/2`$ under simultaneous near-balanced changes, equal to the sum over isolated changes on random constant backgrounds. But its second moment is $`1/4`$ under the simultaneous change and the sum of the isolated second moments is $`1/2`$. The earlier cross-term inequality fails even with ordinary and correlated zero equivalence on every table. This example tests the proof method and has no accuracy guarantee.

[The count proof](slopes.md) uses additivity **at zero bias**. Freeze all addresses occurring frequently within some part. When a count saving is at issue, these addresses have negligible density. Flip other entries independently with probability $t$ on a chosen set of orbits. In each part the mean response is a polynomial of bounded degree. Concentration lets us compare the sum of the squared means with the observed disagreement. The source curve is quadratic. Descending from the highest even coefficients forces all higher response terms to be small in weighted mean square. The initial slopes now identify a dominant orbit for almost every part. Randomly selecting orbits and differentiating once more controls the sum of the isolated errors, even with exponentially many orbits. Relative accuracy on one orbit pays for at most about $\tau$ of part weight.

[The weight proof](weights.md) works without bounding $L$. Pin a reference transcript, then average two complementary invariant backgrounds on the remaining addresses. With three calls this cancels the cubic term. A single-flip calculation forces large squared responses, and the paired identity controls their sum on any set of frequently queried entries. In a part much heavier than $\tau$, a one-orbit test must stay away from half response. Changing a rarely queried bit cannot cross that gap. Together these estimates give the excess mass bound and hence the entropy conclusion. This argument uses ordinary agreement to fix the reference answer on all the invariant tests.

## Uniform upper bound and scope

Use [the earlier sampler and compiler](../logic-path-shared/compiler.md) at the pinned revision unchanged. A graph cell lies inside one orbit. On each active rank compare its cell representative with a graph moved by the permutation word supplied by the local slot. Their exclusive OR vanishes on every invariant table across all parts. Each positive bit exhibits unequal replies on one orbit. The correlated disagreement is positive whenever $`\Delta\gt0`$ and has uniform vanishing relative error. Inactive ranks, unused sizes and structures other than directed spanning paths return zero.

The bound map is $`v(0)=0`$, $`v(1)=2`$ and $`v(u)=k(u)+3`$ thereafter. It preserves disagreement through every unary bound and the complementary invariance test. One fixed compiler is independent of that bound. The partition key, ranking, evaluation overhead and exact conditional sampler take polynomial bit time with $`O(u^2)`$-bit rank arithmetic. The sampler takes the first rank and one fresh independent uniform rank with no further randomness or queries. Each evaluation adds at most twice the supplied source clock on length $`u^2`$. The upper bound retains the [indexed expansion inputs](../logic-path-density/generators.md#source-and-what-is-being-imported) and [padded norm estimate](../logic-path-fidelity/walk.md#starting-from-the-prior-comparisons). The lower bounds are statements about oracle calls and rank correlation. They imply no running-time lower bound for an unrestricted inspector.

## Literature and verification

[Kaniewski, Lee and de Wolf, Theorem 9 and its forward proof](https://arxiv.org/pdf/1411.7280v1#page=6), [ICALP 2015](https://doi.org/10.1007/978-3-662-47672-7_62), represent a randomized decision tree's expected output by a nonnegative sum of literal products. This gives the polynomial representation within each part. Their characterization has no requirement on the weighted sum of disagreements of two conditionally independent outputs on the same table. Even the source statistic itself has an unrestricted two-query expectation representation by direct sampling of a graph and a relabelling.

[Bavarian et al., Theory of Computing 2020, Definition 1.1](https://people.csail.mit.edu/rivest/pubs/BGHKX20.pdf#page=2) minimize disagreement subject to separate prescribed output marginals. Here the bit marginals can vary with the compiler. The prescribed quantity is disagreement for every unknown table, to relative error even at one defect. [Kumar, Li and El Gamal, equation (1)](https://arxiv.org/pdf/1402.0062v1#page=2), [ISIT 2014](https://doi.org/10.1109/ISIT.2014.6874815), give the common entropy for exact generation of a specified law. For a fixed rank law the part realizes that minimum by data processing. The rank law here is a design choice, so a bound for a specified law would leave the optimization over partitions open.

Local program, historical and academic searches covered decision trees, polynomial degree, shared randomness and correlated sampling. The S2AG CS snapshot of 2026-11-10 restricts both endpoints to CS and citing years to 2020 onward. Crossref to arXiv data were dated 2026-07 and arXiv metadata ran through 2026-12-25. Legacy local vectors were stale. The correlated sampling preprint and journal article resolved to different citation records. The reference and citation searches under both identifiers had sparse coverage, supplemented by direct reading of the primary sources. Priority remains open.

Run `python3 -B selector.py` and `python3 -B tests.py` here. [Selector checks](selector.py) compare the two moments exactly. [Finite checks](tests.py) cover four unequal parts, every assignment on the moving pairs at two vertices, 64 orbit cuts and 16,384 choices of a part and a frozen set. The prior [cell checks](../logic-path-shared/cell_checks.py) and [compiler checks](../logic-path-shared/checks.py) supply the finite upper controls. The asymptotic expansion regime is beyond these computations.

Lean 4.19.0 checks seven declarations in [Curve.lean](Curve.lean), [Cuts.lean](Cuts.lean) and [Replies.lean](Replies.lean). The proof notes give commands and axiom reports. The probabilistic reductions, asymptotic estimates and the earlier uniform construction await independent review. In particular check the second orbit selection in (8) and the use of a different high-frequency set in each part in (12)–(15).

A distinct next test concerns **four** calls and entropy when $L$ is comparable to or larger than $N$. The fixed-depth proof already settles the count. A leaf asking for two ones and two zeros defeats the complementary quadratic identity (11). Does such a fourth-degree response allow nonvanishing excess weight while keeping uniform relative accuracy?
