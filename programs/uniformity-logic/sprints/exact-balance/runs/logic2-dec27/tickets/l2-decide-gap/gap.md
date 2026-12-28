# What eventual totality buys

DECIDE · [Promise statements and proof of uniformity](selection.md) · [Fixed tables and deadlines](tables.md) · [Verification](checks.md) · candidate

**Answer.** Separate machines suffice for the uniform eventual promise statement with one common exponent. Restricting the sources to tables with an eventual gap is a further assumption on the input family. Under that restriction one can still handle every source whose fractions miss even one point of the open middle interval as a subsequential limit. Whether this suffices for all sources remains unresolved. A fixed family of threshold tests fails on one explicit table, including for the actual overlapping samples in the supervisor's construction.

## A characterization and the remaining implication

Use $`U,S,T`$ and $`p_e`$ from [the quantifiers](selection.md#quantifiers). Write $`K_e`$ for the set of subsequential limits of $`p_e(r)`$ as $`r\to\infty`$. For a class $`\mathcal A`$ of tables, write $`S(\mathcal A)`$ for separate unary promise procedures on that class with one common time exponent. Define

```math
 \mathcal A=\{e:\text{some }\alpha\in(1/3,2/3)\text{ is outside }K_e\},
 \qquad
 \mathcal B=\{e:K_e=[0,1]\}.
```

Then

```math
 U\iff S\iff S(\mathcal B)
 \quad\Longrightarrow\quad
 T\iff S(\mathcal A). \qquad (5)
```

One can further restrict $`\mathcal B`$ on the left to tables agreeing on odd lengths with the **word predicate** of the fixed dense control (1). All implications here are structural, with no sampled input or randomness for the deterministic decision procedures.

**Dense class.** Restriction to a subclass is immediate. Conversely apply the hypothesized procedure for the [embedded table](tables.md#two-ways-to-include-the-original-table) $`E_e`$ at $`L=64(r+1)`$. This table has the required odd behavior and the fraction at $L$ is exactly $`p_e(r)`$. The call costs at most $`C_{E_e}2^{C(64(r+1)+1)}`$. Writing the unary input and correcting the empty length in the fixed machine preserve a common exponent. This proves the dense equivalence. The bounded elimination argument in [selection.md](selection.md#the-two-directions) then supplies $U$.

**One missing point.** Each eventually gapped table belongs to $`\mathcal A`$, so $`S(\mathcal A)`$ implies $T$. Conversely fix $`e\in\mathcal A`$. Some open interval strictly inside $`(1/3,2/3)`$ contains the missing point and is avoided by all sufficiently late fractions. Otherwise shrinking neighborhoods would give a subsequence tending to it. Choose a fixed $`q\ge2`$ and $`1\le i\lt q`$ so that the closed interval

```math
 [(i-1)/q,(i+1)/q]
```

lies in that open interval. Neither these constants nor the last exceptional length have to be found uniformly from $e$.

Use the [threshold table](tables.md#two-ways-to-include-the-original-table) with $`M=2q^2`$, $`h=iM/q`$ and $`L=64(r+1)+M`$. For a uniform seed, the $M$ sample words are uniform and pairwise independent. Indeed, for two shifts $`j\lt k`$, prescribe their window difference and freely choose bits before position $k$. Each equation for the difference then determines one fresh later bit, and bits beyond the windows remain free. The difference is uniform. Conditional on the window string, the independent mask makes the first sample uniform, proving the pair claim.

The fraction of successful sample indices has mean $`p_e(r)`$ and variance at most $`1/(4M)`$. A deviation by at least $`1/q`$ occurs on at most $`q^2/(4M)=1/8`$ of seeds by Chebyshev. Consequently the threshold table's fraction is at most $`1/8`$ below the closed interval and at least $`7/8`$ above it. All sufficiently late images take one of these two cases. Off the image the table rejects, so it meets the source restriction in $T$. Moreover all original promised lengths $`r\ge1`$ map to the appropriate side, even before the onset of totality.

Take the separate procedure from $T$ for that table. Its exponent multiplies by 64 and the factor $`2^{C(M+1)}`$ goes into the table-dependent prefactor. The constants, code and empty-length correction are fixed for $e$. Hence $`S(\mathcal A)`$ holds with a common exponent. This argument uses no convergence modulus and gives no procedure for recognizing $`\mathcal A`$.

## Why a finite set of fixed thresholds fails

Suppose the proposed reduction constructs finitely many fixed tables, expects each to be eventually gapped, and reads the promised labels of those tables at lengths tending to infinity. Its intended use of $T$ depends on each relevant table being in the restricted class over **all** sufficiently large lengths. A promise at just the lengths queried is insufficient.

**Continuous scalar transformations.** On the dense control $D$ suppose a transformed fraction at the queried length is $`f(p_D(r))+o(1)`$ for a fixed continuous $`f:[0,1]\to[0,1]`$. Eventual totality forces the image of $f$ to miss the open middle interval. For if any point mapped into that interval, take a subsequence of the source fractions tending to that point. Its transformed values eventually violate the promise. By the intermediate value theorem the entire image lies on one side. The vanishing error cannot move a value to the other side across a gap of width $`1/3`$. Thus the eventual required label is constant.

A finite vector of such labels is eventually constant and a fixed readout of just that vector cannot give both required labels on the control. This includes fixed independent-sample threshold polynomials. Label-dependent branching in a fixed finite tree of such queries also eventually follows a fixed path. Length-dependent computation outside those labels may itself solve the control. In fact (1) is arithmetically easy.

**Actual sliding windows.** Pairwise independence alone does not make a threshold probability a polynomial in the marginal. The following argument tests the [specified samples and lengths](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#recovering-accuracy-from-the-gap-bit) directly. It applies both to $D$ and to every $`E_e`$, regardless of behavior on even lengths.

Fix $M$ and $`1\le h\le M`$. Take $`W=2^s\gt6M`$, and consider odd lengths $`r=W+m`$ for odd $`m=1,3,\ldots,W-1`$. Across this band the predicate (1) uses just $s$ low-order sample bits. In (3) their **entire joint law** comes from the same finite population of $s$ common mask bits and $`s+M-1`$ window bits. The unused independent bits of the full seed change in number with $r$ but have no effect on that law. For each seed of this smaller population let $`z_j`$ be the little-endian value of the first $s$ bits of sample $j$. Its success indicator is $`[z_j\lt m]`$. Each $`z_j`$ is uniform on $`0,\ldots,W-1`$.

Let $`v(m)`$ count seeds with at least $h$ successes, in a population of size $`P=2^{2s+M-1}`$. Add artificial endpoints $`v(0)=0`$, $`v(W)=P`$. For consecutive grid points $`a,b`$ in $`0,1,3,\ldots,W-1,W`$, a change to success requires some $`z_j\in[a,b)`$. The union bound gives

```math
 v(b)\le v(a)+2MP/W,\qquad 2MP/W\lt P/3. \qquad (6)
```

At the first grid value above $`P/3`$ the count is strictly below $`2P/3`$. Neither artificial endpoint can witness this. So a genuine odd length in **each** sufficiently late band has threshold fraction in the open middle. [Crossing.lean](Crossing.lean) checks this finite argument given the change sets and their marginal bounds. In particular this holds for every fixed $`q,i`$ in the supervisor's family, at actual seed lengths $`2r+2q^2-1`$. Extra ignored bits as in (2) give the same obstruction.

Consequently $T$ guarantees no procedure for **any** of those fixed interior threshold tables on this example. Waiting for a finite prefix of trustworthy grids cannot repair the missing hypothesis. The [interval refinement](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#recovering-accuracy-from-the-gap-bit) tolerates unknown onsets because its promise hypothesis applies even to tables visiting the gap infinitely often. A growing threshold index also cannot inherit a pointwise guarantee for fixed tables merely by increasing slowly.

## Consequence and exact boundary

The unresolved arrow in (5) is whether $T$ supplies separators for all the embedded tables on the left, on each of their promised lengths, with one common exponential slope. Equivalently one must handle arbitrary behavior on their multiples of 64 despite the dense odd subsequence. One can ignore those odd lengths in a dedicated construction, but the original promise then remains on the selected lengths. A source-aware reduction or a length-dependent choice with a charged, justified guarantee could evade (6). There is no separation of the two existence statements here.

Assume the exact graph image and the candidate [aggregate comparison](https://github.com/amcnamara/research-complexity/blob/7a8ec2e40dd724bdea53082bfa275ed605f4f07a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/census.md#the-two-resources), [single-deadline census reductions](https://github.com/amcnamara/research-complexity/blob/89f9e1de27be716996a0f8f5e3fec8776de91c21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-census/uniform.md) and [one-bit comparison](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#statements). At horizon $`X=2^a`$ let $`\rho=1/(4d)`$ for the outer timer exponent $d$. Then $S$ would already characterize the first improvement, a mean absolute prefix error $`o(X^\rho/\sqrt a)`$ on every sufficiently large dyadic horizon with one deterministic polynomial-time unary batch computation. The growth of a prefactor in separate procedures is harmless by bounded elimination. Restricting to eventually gapped tables leaves the arrow above.

The [reviewed power-saving criterion](https://github.com/amcnamara/research-complexity/blob/0a160719bf12b336cfb2687c16a046ca151ffdef/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-prefix/review.md) uses a stronger error bound $`O(X^{\rho-\epsilon})`$ for some fixed $`\epsilon\gt0`$ and gives unary polynomial decision under the image premise. For instance $`X^\rho/a`$ is little-o at the first scale but exceeds every such power-saving scale eventually. This numerical comparison gives no separation of estimators. The single-size question still requires existence of **one** graph of the given size with exactly half the marks successful. Neither an estimator nor an unrestricted decision bound is proved by (5).
