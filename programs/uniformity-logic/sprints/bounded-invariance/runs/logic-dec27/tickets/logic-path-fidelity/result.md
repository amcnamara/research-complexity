# PATH · approximating disagreement under a uniform relabelling

**Candidate for the path obligation.** Yes, $k+3$ vertices suffice for vanishing relative error, even for the smallest nonzero probabilities. The worst-case error exponent in the number of suffixes per graph is exactly $1/2$. Exact equality needs a longer path.

Let $N=2^{u^2}$ for $u\ge2$ and $k$ be the least integer with $k!\ge N$. Draw a labelled digraph with loops allowed uniformly and relabel it by an independent uniform permutation. Write $\Delta$ for the probability of different Boolean outputs. At $v=k+3$ write $`M=(k+1)!`$ and $r=M/N$. The path program is zero off exact directed paths starting `1,2`. Sample the suffix uniformly and compare against the mate starting `2,1`. The program has no advice or source access beyond two fixed nonadaptive calls per labelling at size $u$. All other work has polynomial bit cost in $u$.

The exchange probability $p$ is exactly zero when $\Delta=0$. The [compiler](compiler.md) has $p\gt0$ otherwise and gives the uniform upper bound below. The [lower bound](lower.md) applies to **every** compiler satisfying the query, prefix and exact-zero requirements, even without the time bound. For all sufficiently large sizes the bounds on worst-case relative error are

```math
\frac{1}{48\sqrt r}\quad\text{(necessary)},\qquad
r^{-1/2+O((\log\log r/\log r)^{1/3})}\quad\text{(achieved)} .
```

Here $`k+1\le r\lt k(k+1)`$. No constant-factor match of the two errors is claimed. The explicit rational [finite certificate](compiler.md#integer-allocation-of-suffixes) is below one at every size. [The same program](compiler.md#path-interface-and-inclusive-transfer) preserves existence and absence of a disagreement through every inclusive unary bound, with no bound in the description. The unconditional swap probability over all $v!$ orders is $`2p/(v(v-1))`$.

## Three distinctions

* **Minority versus probability.** The [previous PATH result](../logic-path-density/result.md) at `c19951696a22f903c88b2ed672190cfbea6974ee` controlled distance $\delta$ to an invariant table within constant factors. On an orbit with minority $m$ and size $a$, its numerator contribution changes from $m$ for $\delta$ to $2m(a-m)/a$ for $\Delta$. Thus $`\delta\le\Delta\le2\delta`$ with a varying ratio. Centering each orbit turns the new relative error into an operator estimate at the scale of the disagreement itself.
* **Comparisons versus records.** The [earlier lossless code](../logic-path/path.md#using-the-full-permutation-of-a-suffix) at `07a08d8508a93024be3a53e7e99bbe3aa02a86b1` needs room for $Nu!$ records. [Exact probability](exact.md) is possible precisely when $Nu!/2$ **divides** the suffix count. One flip on a free orbit forces this denominator. Pairing inverse permutations and indexing involutions attains it. This gives a minimum exact length $`u^2+u+O(\log u)`$ compared with $`k+3\sim u^2/(2\log_2 u)`$ for approximation.
* **Whole blocks versus a biased tail.** Binary expansion of the number of complete graph blocks lets every seed budget use its own [permutation list](walk.md). Fewer than $N$ residual suffixes are charged as self-comparisons. Naive truncation can distort even a perfect list by one third. In the other direction, complementing the table turns directional acceptance into weighted cuts. Singletons and two balanced cuts suffice for the asymptotic obstruction. The [factorial approximation lemma](../logic-path/rounding.md#lemma-on-factorial-thresholds) at the earlier revision supplies a subsequence on which even convergence fails at $k+2$.

## Attribution and scope

The starting gap uses the [indexed implementation](../logic-path-density/generators.md) at the density revision of the construction behind [Kassabov, Theorem 3](https://arxiv.org/pdf/math/0505624#page=3). Near-optimal amplification already appears in [Jeronimo, Mittal, Roy and Wigderson, v2, Theorems 1.2 and 4.19](https://arxiv.org/pdf/2209.07024v2#page=30), [journal version](https://doi.org/10.1137/22M1538739). The [walk calculation](walk.md) specializes the short-interval argument to independent powered coordinates and [the powering construction of Alon et al.](https://johanhastad.se/almostindep.pdf). Related [free expander walks of Hsieh, Mohanty and Zhang](https://arxiv.org/abs/2601.12606v2) address balanced codes. The [cut comparison](lower.md#literature-and-checks) separates clique cut approximation from general worst-case graph and spectral sparsification statements. The additions here concern fixed factorial capacity, two charged answer bits and a prescribed exchange.

Local keyword and semantic searches, academic titles, references and citing records used operator amplification, Cayley expansion and clique cut sparsification, including preprint and published identifiers. The S2AG CS subset was dated 2026-11-10, with citing years from 2020. Local arXiv metadata ran through 2026-12-25. Legacy vectors were stale. Broad academic searches hit a temporary storage limit after partial results. Title and citation queries and direct inspection of primary papers supplemented those results. Priority is unresolved.

## Reproduction and next decision

Run these checks in the ticket directory.

```sh
python3 -B exact.py
python3 -B cuts.py
python3 -B walk_checks.py
python3 -B checks.py
```

From `lean/` run the [paired cut command](lower.md#literature-and-checks) and [budget command](compiler.md#reproduction-and-coverage) under Lean 4.19.0. Eight declarations report only `propext` and `Quot.sound`. They cover finite cut identities, balance, the energy identity and aggregation of relative errors. The norm proof, graph construction, probabilistic estimates, factorial threshold and cost accounting remain hand arguments. The [finite measurements](compiler.md#reproduction-and-coverage) do not establish the asymptotic rate. The constants in that rate can delay its onset substantially.

A fresh review should check independence only within a cycle, the mixed-rank distribution, the paired-cut lower bound and involution indexing. A distinct follow-up is whether the factor $`r^{o(1)}`$ can be removed by controlling Boolean cuts directly without requiring the same norm bound on all vectors. The present result gives no decision lower bound for general inspectors or compilers reading the source description.
