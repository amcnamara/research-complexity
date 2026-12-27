# What one additive estimate can decide

CLOCK · [Labelled multiplicity](mass.md) · [Reproducible arithmetic](precision.py) · [Realization](../../../../../../OBLIGATIONS.md)

**The required leading precision is half a bit per vertex times the binary logarithm of the size.** This measures the absolute error of one estimate of the **fraction of all labelled simple subcubic graphs** which balance. For the original fixed square sentence, precision $`\tfrac12 n\log_2 n+O(n)`$ bits suffices with an explicit budget below. At $`(\tfrac12-\varepsilon)n\log_2 n`$ bits for any fixed $`0\lt\varepsilon\lt1/2`$, even the constant answer zero is eventually valid on every size. The price of **obtaining** an informative estimate remains open.

Let $`G_n`$ count all simple undirected graphs on $[n]$ of maximum degree at most three. At a positive image size $`n=2cw^2`$, let $`C_n`$ be the labelled middle coefficient and put $`p_n=C_n/G_n`$. By [the count](mass.md), $`C_n=n!A_w H_{w-1}`$. We fix the machine, the compiler and its entire alphabet once. A balanced graph is counted once, regardless of which vertex is marked first. At nonimage sizes support is false. Division by $2c$ and a perfect-square test, excluding zero, suffice to check the size condition. All logarithms below are in base two.

## One report and its exact separation condition

In the raw count scale the smallest possible nonzero unit is $`m=n!A_w`$. An additive error strictly less than $m/2$ separates zero from a count of at least $m$. At equality their closed error intervals meet. If the factor is unknown, use the explicit lower bound $`m_0=n!L_w`$ from (3) of [the count](mass.md#an-explicit-lower-bound-without-the-transfer-matrix) instead. For example error at most $`m_0/4`$ and comparison with $`m_0/2`$ suffice. Dividing by $`G_n`$ changes the required error scale dramatically.

For a precise bit model choose a nonnegative integer $b$ and put $`k=2^b`$. Receive one integer $`0\le a\le k`$ encoded in $b+1$ bits, with

```math
\left|\frac ak-p_n\right|\le\frac1k.
```

Require correctness on **every** allowed report. This is a worst-case additive approximation contract. Zero mass allows exactly $a=0,1$. A positive count $m$ has an allowed report in common with zero if and only if

```math
k m\le 2G_n. \qquad (5)
```

Indeed the report $a=1$ works for both in that case. Otherwise every report for $m$ or a larger count has $`a\ge2`$. Thus for the scalar promise of zero versus at least one history, with a single history feasible, the smallest separating bit count is

```math
b_*=\left\lfloor\log\frac{2G_n}{n!A_w}\right\rfloor+1. \qquad (6)
```

This includes equality at a power of two. The interval obstruction concerns the information in the number alone. At a fixed size the sentence determines a unique true mass. We cannot assert two truths for that same input. A separate argument below handles algorithms that also see the size.

## Bounds for the whole graph population

For even $`n\ge2`$ put $`r=3n/2`$, $`F(2j)=(2j)!/(2^j j!)`$, $`x=2/\lfloor\sqrt n\rfloor`$ and $`Q(x)=1+3x+6x^2+6x^3`$. Then

```math
\frac{F(3n)}{2F(12)6^n}\le G_n
 \le U_n:=\frac{F(3n)}{6^n} Q(x)^n. \qquad (7)
```

The model here includes isolated vertices, disconnected graphs and all lower degrees. Compare the configuration treatment of bounded maximum degree in [Koponen, v2, Section 2.1](https://arxiv.org/pdf/1204.2446v2#page=5). We give the bounds directly.

**Lower bound.** Pair three distinguishable half-edges at each vertex uniformly. The expected number of loops is $`3n/(3n-1)`$. For an unordered pair of distinct vertices choose two stubs at each and one of the two cross matchings. Thus the expected number of unordered pairs of parallel nonloop edges is $`18\binom n2/((3n-1)(3n-3))`$. Their sum is at most three. At least half of the pairings have at most six such defects by Markov's inequality. Delete loops and all but one edge of each parallel family by a fixed rule. Each excess edge accounts for at least one parallel pair, so at most six edges were deleted. In a preimage of the resulting simple graph the surviving incidences at each vertex can be injected into the three stubs in at most six ways. At most twelve stubs remain to be paired, in at most $`F(12)`$ ways. This bounds the preimages and proves the lower bound.

**Upper bound.** For a fixed degree vector $`(d_i)`$ with total shortfall $`s=\sum_i(3-d_i)`$ even, at most $`F(3n-s)/\prod_i d_i!`$ graphs occur. Each simple graph has exactly the indicated product of factorials as stub presentations. In the ratio $`F(3n-s)/F(3n)`$ we divide by the largest $s/2$ of the first $r$ odd positive integers. Their geometric mean is at least that of all $r$, which in turn is at least $`(r!)^{1/r}\ge r/e`$ by integrating the logarithm. Thus this ratio is at most $`(e/r)^{s/2}\le x^s`$, also for $s=0$. Summing the upper bounds and allowing odd shortfalls in the final nonnegative polynomial gives (7), because $`6/d_i!`$ at shortfalls zero through three gives the four coefficients of $Q$.

In particular $`\log U_n-\log G_n=O(\sqrt n)`$. Stirling's formula yields

```math
\log(G_n/n!)=\tfrac12 n\log n+\lambda n+O(\sqrt n),
\qquad \lambda=\tfrac32\log 3-\tfrac12\log e-\log 6. \qquad (8)
```

## A sufficient budget computable before any estimate

Choose $b$ as the bit length of the nonnegative integer

```math
\left\lfloor\frac{2U_n}{n!L_w}\right\rfloor,
\qquad L_w=2^{2w+3+(w+1)\lfloor(w+1)/5\rfloor}, \qquad (9)
```

with length zero assigned to zero. This gives $`2^b n!L_w\gt 2U_n`$. For every yes size use (7) and the lower bound on one history to obtain $`2^b C_n\gt2G_n`$. Return yes exactly for $`a\ge2`$. Neither $`A_w`$ nor $`G_n`$ has to be evaluated.

Use the rational formula in (7) without real logarithms. Products, factorials, powers and a final integer division use $`O(n)`$ arithmetic operations on $`O(n\log(n+2))`$ bits, including numerator and denominator. Even repeated multiplication and schoolbook division have polynomial unary cost. The answer has $b+1$ bits, and a sequential read and test take $`O(b+1)`$ time, including the whole report. This is polynomial in $n$. A running-time bound polynomial in the **reciprocal error** $`2^b`$ would not provide that guarantee. No assumption of unit-cost high-precision arithmetic or free access to a real number is used.

Let $h$ be the decoration rate in (4) of [the count](mass.md). Since a fixed finite table has at most a constant number of choices at each transition and stop, $`1\le H_{w-1}\le D^w`$ at yes sizes for a fixed $D$. Equations (1), (4) and (8) give, along any unbounded sequence of yes sizes,

```math
-\log p_n=\tfrac12 n\log n+
  \left(\lambda-\frac{h}{2c}\right)n+o(n). \qquad (10)
```

Thus (6) and the negative log mass agree through the linear term. Formula (9) uses $`\tfrac12 n\log n+(\lambda-1/(10c))n+O(\sqrt n)`$ bits. It matches the leading term. We have not computed $h$ or claimed that (9) attains the exact linear term of (6).

## A coarse answer on the same fixed sentence

Fix any polynomial-time computable bit budget with $`b\le(1/2-\varepsilon)n\log n`$ eventually. By (10), the report $a=0$ is legal for **every sufficiently large size** of this sentence, including all yes sizes. Off the images the mass is zero. Consequently a polynomial-time procedure given the unary size and required to decide correctly for every such report can be run with the zero report on large sizes. Its finitely many initial answers can be hardwired. Conversely an unaided decider ignores the report. This is an existence equivalence for each fixed sentence. It needs neither an effective threshold uniform over sentences nor an assertion that the formula is hidden.

In fact, on one fixed machine the same argument holds for any budget eventually below the right side of (10) with its $`o(n)`$ term replaced by $`-\eta n`$ for fixed $`\eta\gt0`$. A budget with $`+\eta n`$ separates by (5) for all sufficiently large images. These rate comparisons are symbolic. Formula (9) is the implementable sufficient choice.

* **Easy control.** Fix a blank machine with one blank-preserving stay instruction toggling the state on every step, starting in state zero, and a single optional accepting stop only at state zero. It has exactly one legal accepting history at even times and none at odd times. Use its one compiled sentence for every size. At image sizes it accepts precisely the odd sides, decidable by arithmetic alone. It attains exactly one unit at unboundedly many sizes and still admits the eventual zero report at coarse precision. A tiny fraction by itself proves no time lower bound.
* **Universal control.** In the [fixed universal construction](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language), implement the described guess by one continue and one end choice when both are legal. Use deterministic parsing and setup, and branch only when selecting a simulated instruction. The framed one-state, one-tape machine with three symbols and no rows starts in its accepting halt. Vary its input word with exponent zero. No simulated instruction is selected, so each of these words supplies exactly one accepting history at its scheduled time. The sentinel and increasing timer exclude every other guess at that time. Malformed test words give unboundedly many no images. Thus even this one complete sentence has both behaviours. This argument fixes the implementation once and does not infer unique histories from completeness alone.

For that universal implementation, under the exact compiler premise, an algorithm robust to the coarse estimates exists precisely if $`\mathrm E=\mathrm{NE}`$. A polynomial unary procedure **supplying** estimates at (9) would also imply that equality. Nothing here constructs the latter or proves its converse. A particular estimator may encode additional information in its choices inside the allowed interval. The obstruction applies to recovery guaranteed by the error contract alone.

## Comparison and replay

[COUNT at 8720ad4e](https://github.com/amcnamara/research-complexity/blob/8720ad4e15b55732b1d611c4f9662ae149e21c50/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/coefficient.md) recovers the middle coefficient from all factorial moments and identifies the missing cost for growing numbers of singleton predicates. The interval here concerns **one estimate of that coefficient** after normalization. It does not assume that errors on individual moments survive alternating inversion, or that counting the accepted sizes in a prefix counts witnesses at a single size.

[Kuželka, arXiv v3, 14 August 2020, Definition 3](https://arxiv.org/pdf/2007.05619v3#page=5) and [Theorem 4](https://arxiv.org/pdf/2007.05619v3#page=17) give polynomial dependence on domain size and rational weight bit length for each fixed two-variable sentence with counting quantifiers. Compare the [JAIR publication](https://doi.org/10.1613/jair.1.12320). Unit weights and a fixed symmetry, irreflexivity and degree constraint cover $`G_n`$. They also cover each fixed number of jointly marked roots. This does not supply the desired estimate across an unbounded number of marks on the same graph. The direct substitution of a new free mark variable into a two-name sentence can use a third name. The bit budget alone gives no reduction to that theorem.

The [later COUNT handback at 89212843](https://github.com/amcnamara/research-complexity/blob/89212843e0a9841a2b66a3abf2ad777ecc45bd9f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/boundary.md#consequence-for-the-sprint) reports polynomial exact counts through quantifier rank three. Its recurrence obstruction for infinite square support already applies to the easy control. That obstruction concerns a form of exact enumeration. Our coarse report can lose every sufficiently large yes answer, even for this arithmetically decidable control.

For the July Crossref, 10 November S2AG CS v2 and arXiv release 316 snapshots with arXiv changes through 25 December 2026, I searched weighted first-order counting and Kari–Culik titles and checked reference and citation lists for `2007.05619`, `1312.4126` and `1204.2446` and publication identifiers `10.1613/jair.1.12320`, `10.1007/978-3-319-09698-8_15` and `10.46298/dmtcs.592`. The JAIR DOI returned no separate match and some lists were empty. I also searched the historical and program records by labelled subcubic graphs, bounded degree and positive entropy, with stale vectors on the historical and DOI shards. Locators use the linked primary versions. The graph pairing method, fixed-formula counting and positive entropy for the earlier tile set are precedents. Priority for the present multiplicity and precision statements is open.

Run `python3 -B precision.py` in this directory. The graph count check deletes one specified vertex of maximum residual capacity and groups its neighbours by their residual capacities. For each possible number in each group, multiply the corresponding binomial coefficients, decrement those neighbours' capacities and recurse. Zero-capacity vertices are forced isolated and can be discarded. Label symmetry makes the three remaining capacity counts sufficient. This calculation agreed with enumeration through six vertices. At every even size from two to 60 it satisfied (7), also checked against the sum over all degree multiplicities before the polynomial upper bound. The script tested 6,240 small report intervals around the exact threshold. For illustrative $c=187$ and sides one through four, (9) gave 1,420, 6,837, 17,089 and 32,641 bits. These are arithmetic fixtures.

[Mass.lean](Mass.lean), with the [pinned invocation](mass.md#verification), verifies (5) as `ClockMass.overlap` and the sufficient numerator test as `ClockMass.test` on exact integers after clearing positive denominators. Graph enumeration, rate estimates, complexity implications and the control implementations remain hand arguments.
