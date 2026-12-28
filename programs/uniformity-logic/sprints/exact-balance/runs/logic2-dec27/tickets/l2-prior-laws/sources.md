# Cardinality, positivity and the limits of the source match

PRIOR · [Main comparison](comparison.md) · [Separate graph control](aggregate.md)

## Local probabilities versus a lifted constraint

* [Georgiou, Magen and Tulsiani, APPROX 2009, Lemma 1, PDF p. 6](https://www.cs.toronto.edu/~cgeorg/Optimal_SA_Gaps/GMTu-APPROX09b.pdf#page=6) turn consistent ordinary probabilities on sets of at most $t$ variables into a feasible point of their level-$t$ MAX CSP linear relaxation. Constraint satisfaction in the present application requires checking support or the corresponding exact objective as well. Their lemma alone carries no inventory, attached graph extensions or coordinates.
* [Karlin, Mathieu and Nguyen, v1, Definitions 3–4, p. 4](https://arxiv.org/pdf/1007.1283v1#page=4) distinguish matrices for each small set in the Sherali–Adams lift of a linear system from one matrix on all low-degree monomials in Lasserre. In their first convention the ordinary sets have size at most $t$ and those testing an inequality at most $`t-1`$. On a fixed Boolean set the squarefree monomials and the assignment indicators are two bases related by inclusion-exclusion. In the latter basis the moment matrix is diagonal with the assignment probabilities. Positivity on each set is thus automatic from the local laws. Positivity on arbitrary linear combinations across the sets is an additional hypothesis.
* [Raghavendra and Tan, v1, Definitions 3.1 and 3.3, then printed p. 8](https://arxiv.org/pdf/1110.1064v1#page=10) use consistent laws **and** vectors with the indicated joint probabilities as inner products when the union fits their level. They impose the mean of the conditional value probabilities over variable indices for every fixing of up to $`k-1`$ variables. For a type $T$ use their fraction $`c_T=h_T/n`$ with uniform indices. For an answer space refining the type, sum its type indicators. Fixing a whole named answer can give finer information than fixing the type. The analogue here retains that finer conditioning and drops the vector premise. Their display supplies a precedent for an **imposed** count equation, with approximation results for their own problems. It cannot be read as deriving it from an unconditional mean.

For a positive tuple $A$, identify it with its indicator. Write $`H_T=\sum_x\mathbf1_{T_x=T}`$. Then the inventory condition is exactly $`\mathcal L[A(H_T-h_T)]=0`$. Indicators of null tuples cause no division issue since all their available extensions have zero mass. This is the assignment-multiplier test of a linear equality. Likewise a genuinely multiplied version of a quadratic inequality $`P\le0`$ would test $`\mathcal L[AP]\le0`$ for all such indicators through $`k-2`$. These costs use full answers as variables. [The 30-vertex control](aggregate.md#a-balanced-extension-for-every-tuple-still-fails-to-propagate) violates even the first such nontrivial quadratic test while matching all the pair laws of a balanced distribution.

### When an equality propagates by positivity

For $`z=B-n/2`$ we have $`P=4z^2-2z`$. Suppose we additionally know $`\mathcal L[z]=0`$. Then $`\mathcal L[P]\le0`$ gives $`\mathcal L[z^2]\le0`$. If for each required event $A$ the form on the span of $z$ and $A$ is positive semidefinite, the first diagonal is zero and so is the cross term $`\mathcal L[Az]`$. Equivalently apply positivity to $`z+tA`$ for all real $t$. Given these cross terms through $`k-1`$, expand $`Az^2`$ by the constant and individual ballots in one factor of $z$. This gives $`\mathcal L[AP]=0`$ through $`k-2`$. The relevant matrices involve $A$ **together with the sum over all names**. Local nonnegativity alone does not give their positivity. Without a known zero mean even that argument loses its starting point.

### Exact adverse comparison even with positive semidefinite moments

Use the same [degree-at-most-one sentence and labelled blocks](aggregate.md#a-balanced-extension-for-every-tuple-still-fails-to-propagate) with $`N=2m`$, $`n=4N+6`$, $`m\ge3`$, $`Y=\sum_i X_i`$ and $`z=4(Y-m)`$. Make a **different** choice of laws. Let $`r=m+\epsilon`$ for $`\epsilon=1/8`$ or $`1/16`$. For a particular pattern on $d$ blocks with $a$ ones set

```math
 p_{d,a}=\frac{(r)_{\underline a}(N-r)_{\underline{d-a}}}{(N)_{\underline d}},
 \qquad (t)_{\underline j}=\prod_{i=0}^{j-1}(t-i),\qquad d\le m .
```

This is the fractional knapsack construction used with different parameters in the [earlier comparison](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/separation.md#a-fractional-count). The entries are positive. The two child ratios are $`(r-a)/(N-d)`$ and $`(N-r-d+a)/(N-d)`$, which sum to one. Each observed tuple still extends separately to a balanced choice of $m$ active blocks. For every pattern through $`m-2`$ the two factorial moments of the remaining total are $`r-a`$ and $`(r-a)(r-a-1)`$ by the one- and two-step ratios. Hence the formal first and second moments of $Y$ after that pattern are $r$ and $`r^2`$. These calculations also hold for any positive tuple of at most $`m-2`$ named answers, as it fixes at most that many block bits.

| Shift $`\epsilon`$ | Conditional mean of $z$ | Conditional mean of $P$ |
|---|---|---|
| $`1/8`$ | $`1/2`$ | $0$ |
| $`1/16`$ | $`1/4`$ | $`-1/4`$ |

In particular even all available conditional quadratic tests can accept a wrong first moment. This concerns **implication of a count identity** in the broader local model. The block sentence admits balanced graphs and lacks the compiler's signed incidence readings.

The same examples have a positive semidefinite moment extension. [Grigoriev, main theorem (i)](https://logic.pdmi.ras.ru/~grigorev/pub/square_knapsack_journal.pdf#page=5) treats fractional knapsack. The precise reusable facts are in [Lee, Prakash, de Wolf and Yuen, CCC 2016, proof of Theorem C.1, (30) and item 4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol050-ccc2016/LIPIcs.CCC.2016.17/LIPIcs.CCC.2016.17.pdf#page=28). On the Boolean quotient take their $`G_r`$ with $N$ bits and their parameter $`k=m-2`$. Then $`0\le k\le(N-3)/2`$ and $`k\lt r\lt N-k`$. The moment of a degree-$`t`$ squarefree monomial is $`(r)_{\underline t}/(N)_{\underline t}`$. This agrees on positive-literal events with $`p_{t,t}`$, hence on all the reported patterns by inclusion-exclusion. The source proves $`G_r[f^2]\ge0`$ for degree at most $`m-1`$ in $f$. Every named answer indicator on these graphs is constant or a function of one bit, hence affine in that bit. Substitution therefore gives a positive semidefinite Gram matrix through $`m-1`$ answer indicators per monomial. Products beyond the reported level use the functional. No nonnegative probability law on those larger sets is claimed. In this comparison the extra positivity still fails to enforce the missing integral split sign.

[controls.py](controls.py) checks both shifts by exact rational ratios at $`m=3,4,6,12,24`$ for every permitted conditioning count. For $`m=3,4`$ it also checks the full squarefree Gram matrices through degree $`m-1`$ by exact Schur complements, with dimensions 22 and 93 and ranks 15 and 56 for either shift. Separately it checks the proposed cyclic bags, the numerical name budget and the side congruence for sides 1 through 200 and band radii 1, 2, 5, 20 and 100. The width proof in [the comparison](comparison.md#a-fixed-control-even-after-pruning) is by hand. These checks do not run or verify the compiler.

## Other possible transfers

* [Aldous and Lyons, v6, Definition 2.1, (2.1)](https://arxiv.org/pdf/math/0603062v6#page=10) start with a probability law on rooted networks and impose equality of expected mass out and in for nonnegative Borel transports. A family of short named transcripts has no such network law supplied. Agreement of two readings on observed pairs allows the finite sums in [the certificate](aggregate.md#a-sufficient-local-certificate). Extending the identity to all transports would require a separate argument. The [published errata](https://rdlyons.pages.iu.edu/errata/urn.pdf) discuss reversibility and other statements. No reversibility converse is used.
* [Grohe and Otto, v3, Theorem 5.9](https://arxiv.org/pdf/1204.1990v3#page=29) relate feasibility of $`\mathrm{ISO}(k-1/2)`$ to equivalence in $`k`$-variable counting logic for **two given graphs**. [Levet, Rombach and Sieger, v1, Theorem 1.1](https://arxiv.org/pdf/2303.07985v1#page=2) identify a given graph of treewidth $t$ by dimension $`3t+4`$ of Weisfeiler–Leman. [Butti and Dalmau, v1, Theorem 4](https://arxiv.org/pdf/2107.02956v1#page=8) characterize a Sherali–Adams homomorphism relaxation by a chain on structures built from the instance and target. The known input structures in these statements cannot be populated with a single unknown graph merely by choosing separate extensions for different observations.

## Search and reproducibility

The comparison fixes [the original statement](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/result.md) at `b291d19f5068e2a5bee202b845d6df31a5ffa0d4` and follows the pinned links to named marginals and inventory in [the comparison](comparison.md). The aggregate test is a proposed change. Neither the source match nor the control is an independent reproduction of the parent.

I searched scoped evidence and shared history for local consistency and treewidth, marginal extension, hidden coordinates, conditional inventory, Sherali–Adams conditioning, nonnegative cylinders, tree decompositions of balls and adaptive requests. The local history graph was stale. Local and DOI vector results were lexical fallbacks. The artifacts index also supplied vector matches. The academic graph used arXiv release 316 with changes through December 25, 2026, July 2026 Crossref links and the November 10, 2026 S2AG CS snapshot, with CS-to-CS citing years from 2020 and abstracts from 2018. Title searches included global cardinality constraints, junction trees, local distributions, constraint satisfaction, hierarchy width, counting logic and conditioning.

I followed references and citing records under available preprint and publication identifiers. Examples include [the SODA paper](https://doi.org/10.1137/1.9781611973099.33), [the split paper](https://doi.org/10.1007/s10107-012-0609-9), [finite exchangeability](https://doi.org/10.1090/tran/7701), [the valued CSP paper](https://doi.org/10.1137/19M1250121), [the CCC paper](https://doi.org/10.4230/LIPIcs.CCC.2016.17) and [the MFCS paper](https://doi.org/10.4230/LIPIcs.MFCS.2021.27). The local DOI rows for SODA, finite exchangeability, CCC, MFCS and [Vorob’ev](https://doi.org/10.1137/1107014) did not resolve. I used the named primary versions above, including the Russian scan for §4.2, and inspected the primary theorem statements separately. I checked forward matches including the fractional homomorphism comparison, and searched for later corrections and refinements on the web. The OpenAlex refresh added 15 incoming split-paper records but no outgoing references. The SODA refresh returned HTTP 401 and the shared queue also encountered HTTP 429. Aliases, editions and recent citing coverage are incomplete. **No priority claim** follows.

Replay with the [Lean and aggregate commands](aggregate.md#checks) and the additional checks below.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-laws
python3 -B "$D/controls.py"
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
python3 -B graph/ontology.py scholar status
python3 -B graph/ontology.py scholar find "global cardinality constraints"
python3 -B graph/ontology.py scholar cite arxiv:1110.1064 --direction both --all
python3 -B graph/ontology.py scholar cite doi:10.1007/s10107-012-0609-9 --direction both --all
```
