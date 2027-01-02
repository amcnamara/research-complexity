# Finding the hidden pools from a few pair readings

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate construction.** A polynomial list of genuine conditional columns suffices for the sum of any fixed number of comparably weighted, independently relabeled **added laws** of [the tilted example](../cc-moment-superposed/limits.md#the-added-law) at `fb4841f747d14613e82612fa5ea6a9ee64165f40`. The list is quasipolynomial for polylogarithmically many. The entire list is generated from the signed fields. The lift chooses arbitrary nonnegative real weights with one exact sum. Markers may be ordinary pool labels elsewhere. No layout, order, component weight, law or noise bound is supplied.

The added law is one of the two terms in that embedding. The other term there carries a whole smaller signed test. I give separate conditions below for adding genuine old terms. Coverage for a completely arbitrary old term would already give coverage of the smaller test by the cited embedding.

## The laws and the price

Use [the registered grid](../../../../MODEL.md#the-registered-test) with mask size $R$, $`k=3R`$, unsigned width $w$ and input length $N$. Write $`r=s+2`$, $`R=s^3`$, $`n=2R-2r-1`$ and take $s$ sufficiently large. A layout is a partition into

* $F$ of size $`R-r+1`$, with all these labels fixed, including the marker,
* $O$ of size $`3r`$, from which one label is drawn,
* $P$ of size $n$, from which $s$ labels are drawn.

Write $`a=1/(3r)`$, $`b=s/n`$ and $`c=s(s-1)/(n(n-1))`$. The ideal draws are uniform and independent between $O$ and $P$. Their **off-diagonal** pair values are given by this role table, in the order above.

```math
                     C=\begin{pmatrix}
                     1 & a & b \\[0pt]
                     a & 0 & ab \\[0pt]
                     b & ab & c
                     \end{pmatrix}.                                      \qquad (1)
```

In particular the bottom diagonal in this table describes **distinct** members of the pool. It is not the singleton probability. A conditional column fixes any one member of $O$, chooses any two distinct endpoints in $P$, prescribes their two inclusion bits, and completes uniformly to $s$ pool members. These columns are genuine. Allow **every mixture** of such columns in each layout subject to the aggregate proximity specified next. Individual perturbations need not agree across layouts or across choices from $O$.

Let $`u_x`$ concatenate the three role indicators of label $x$ in every layout of a finite mixture with positive weights $`\lambda_j`$ summing to one. Let $d$ denote the row rank of these vectors, and $B$ the bilinear form with diagonal blocks $`\lambda_j C`$ and zero other blocks. The normalized measured pairs $z$ need only satisfy

```math
              |z_{xy}-B(u_x,u_y)|\le\epsilon \quad(x\ne y).              \qquad (2)
```

Use $`\mathcal V`$ for the vectors in the span of the rows with exactly one entry one and the others zero in each triple. A sufficient condition is

```math
             |B(u-v,u-v)|\gt4d^2\epsilon
                   \quad (u,v\in\mathcal V,\ u\ne v).                 \qquad (3)
```

For a given cap $D$ on $d$ the price of a single lift is

```math
       O(N)+ 2^{O(D^3)} k^{O(D+1)} (w+1)^{O(1)}                         \qquad (4)
```

inequalities with polynomial construction time in this bound and the field width. The rank assumption concerns **only the hidden role indicators**. No bound on the ordinary rank of the pair arrays or on the number of masks is used. Before adding the other shapes below the lift accepts only genuine inputs on binary corners. It may also cover inputs without (2) or (3).

For a concrete scale put $`\lambda_*=\min_j\lambda_j`$. If $`\lambda_*\ge4ab`$, then (3) holds whenever $`4d^2\epsilon\lt ab\lambda_*`$. Indeed changing a fixed role contributes at least $`3/4`$ in its own block before weighting, from $`1-2a`$ or $`1-2b+c`$. An exchange of the last two roles contributes $`c-2ab`$ between $`-2ab`$ and $`-ab`$ since $`b\le a`$ eventually. Any fixed-role change gives total at least $`3\lambda_*/4-2ab\ge ab`$. If there is none, the nonzero contributions all have the same negative sign. This also works with many very small weights if any change of the fixed roles has aggregate weight at least $`4ab`$ and all other nonzero changes have enough weight for (3). Comparable weights for polylogarithmically many layouts suffice, with $`d\le1+2\#\{\text{layouts}\}`$. This permits inverse-polynomial aggregate errors already for that regime.

## Why the original tilts qualify

For the [exact tilted law](../cc-moment-superposed/limits.md#the-added-law) begin with unit mass on each $s$-subset of the pool, of total mass $`T=\binom ns`$. For each pool pair its signed correction has a coefficient of magnitude at most $`1/(4n^2)`$ times a combination of the four conditional probability laws with coefficients of magnitude at most one. The sum of absolute masses added is less than $`1/2`$. The normalized probability of any event changes by at most $`1/(T-1/2)\le 2/T`$. This applies to singletons and pairs, including mixed pairs. The calculation also permits arbitrary signs and order of these small corrections.

Divide the counting measure equally among the $`\binom n2`$ pairs. Each status for that pair receives mass at least $`1/\binom n2`$ before the correction. Thus all four weights stay positive. Splitting further by the independent old choice gives exactly the columns above. The estimates hold even with a different perturbation at each old choice if each is normalized separately. Equation (2) holds after averaging. Since $T$ grows faster than every polynomial in $s$, (3) follows in the stated regime.

The [full enlargement](../cc-moment-superposed/limits.md#a-map-on-all-signed-fields) can also change some zero pairs by a tiny positive amount. For genuine old input the mass fraction of this old term is at most $`2/T`$ by the multiplier there. Use the combined layer weights in (1) and allow $`\epsilon=4/T`$ in (2). This recovers the layout list even then. The list includes the added columns but the remaining old pairs must still be paid for. One polynomial option, for an old mixture with bounded positive singleton floor **on each piece of a decomposition using generated supports**, is to use [the homogeneous slots](../cc-rational/support.md#an-explicit-joint-lift) at `fad60265b5a497a5d36efbf3e7bdbb9b8c4219bd`. For a fully generated example take the full old support, or all subsets differing from it by at most a fixed number of omissions. Enumerate the marker among $F$, include the rest of $F$ as fixed mandatory labels and use the proposed old support within $O$. The true old contribution then fits if the asserted floor holds in each such piece. Use the slot tests and pair sum on the **whole** $R$-label mask, with cost per support $`O(k^2+\sum_{j\le 2b_0}\binom kj)`$ for floor $`1/b_0`$, plus the support generation. No test of the actual signed old residual is delegated to a free choice in the lift.

## Recovering binary roles without knowing the weights

Here is a list generator for **all** systems (2) and (3), even with a different hidden bilinear form. There is one successful entry on which every label receives its true coordinates in a common basis. This is an inclusion proof. No successful entry has to be identified.

**One basis and a short set of tests.** For each $`1\le d\le D`$ try all ordered $d$-tuples of distinct anchor labels. Guess a nonsingular binary $d$ by $d$ matrix $H$ of their values at $d$ independent role coordinates. The coordinates need no names. For a successful entry first choose any $d$ independent coordinate columns of the true role table. On these choose $d$ rows maximizing the absolute determinant. This is a basis on all coordinates because the restriction is injective on the row span. Each true label is a combination of these rows with coefficients $`\alpha_i\in[-1,1]`$. Replacing basis row $i$ by the given row multiplies the determinant by $`\alpha_i`$. Also $`\sum_i\alpha_i=1`$ by summing a role triple. These choices are used only to prove inclusion in the enumeration.

For each binary row $`w'`$ of length $d$ consider $`\alpha=w'H^{-1}`$ and impose the bounds and sum just stated. We must ensure a *false* candidate also represents an element of $`\mathcal V`$ before applying (3). Each actual coordinate has a binary column $v$ on the anchors. Its test is

```math
                    (\alpha v)(\alpha v-1)=0 .                           \qquad (5)
```

As homogeneous quadratic plus linear polynomials these tests span a space of dimension at most $`d(d+1)/2+d`$. Enumerate every list of up to that many binary columns of length $d$ and enforce (5) on this list. There is a guess giving a basis of the actual tests. All true coefficients survive it and every surviving coefficient has binary values on **all** true coordinates. The sum-one condition then makes each triple a role. This works even when some binary rows in the span are absent from the data.

**The missing entries.** On this entry let $`A_i`$ be the role vector of anchor $i$, indexed by its position in the tuple. Use the measured off-diagonal anchor pairs to form a matrix $G$ with **formal** diagonal $`\theta_i`$. At a label $x$ outside the tuple keep $`\alpha`$ if

```math
            \left|\sum_j G_{ij}\alpha_j-z_{ix}\right|
                          \le d\epsilon\quad (1\le i\le d).             \qquad (6)
```

Here $`z_{ix}`$ uses the physical label of anchor $i$. For the choice $`\theta_i=B(A_i,A_i)`$ the true code survives by (2). There are at most $`d-1`$ coefficient errors and the measurement error of one pair. If another code $`\beta`$ survives with represented vector $v$, then

```math
            |B(A_i,u_x-v)|\le\epsilon+d\epsilon+(d-1)\epsilon=2d\epsilon.
```

Multiply by $`\alpha_i-\beta_i`$ and sum. The absolute form on $`u_x-v`$ is at most $`4d^2\epsilon`$, contradicting (3) for different vectors. Equal vectors have identical coefficients. Anchor labels themselves use their basis rows, so no singleton measurement is substituted for the unknown diagonal.

**How to run (6) without the hidden reals.** For each $i$ consider both signs of each left expression before absolute value as lines in just $`\theta_i`$, simultaneously for all $`x,\alpha`$. Sort their values at all pairwise intersections and one sample in every intervening or exterior open interval. Include the case of no intersections. At each order list every prefix of the lines, taking both signed lines for a test to be admitted. A threshold equal to a tied value can take the whole tied group. This covers precisely the needed simultaneous comparison for some entry, including threshold zero. Permitting extra entries that split a tie is harmless. Take the product of the $d$ lists. Reject choices without a unique coefficient at each nonanchor label. Different anchors are allowed different thresholds in the enumeration. The successful choice uses the common bound in (6).

For each retained assignment, try all $`3^d`$ assignments of one role to each anchor site. Extend each of the three indicator columns by the assigned coefficients. Keep only binary partitions of the required sizes. Every actual layout now occurs, since the extension is exact on all of its coordinates. All generated layouts can be used at once. An incorrect guess may receive zero mass. Multiple different layers of the same layout can pool all their column weights.

## Pricing the choices and summing the columns

Order comparisons can use decoded integers $Y$ directly because all $z$ differ from them by the same positive factor. Rescale the unknown diagonal and threshold with that factor. Handle decoded zero by all weights zero. Require pair signs. For a fixed basis there are at most $`2^d`$ coefficient vectors and $`L=2k2^d`$ lines per anchor. There are $`O((L+1)^3)`$ choices per anchor, counting intersections, sample intervals and prefixes, with repetitions allowed. Binary matrix and test guesses cost $`2^{O(d^3)}`$. Anchor choices cost at most $`k^d`$. Each final layout gives at most $`4\cdot 3r\binom n2`$ genuine columns.

A Boolean circuit can generate the full list with fixed lengths and validity bits. Form determinants and minors by direct expansion. Their bit lengths are $`O(d\log(d+1))`$. Clear the common determinant in each comparison. Compute line intersections by differences and store them as signed fractions with positive denominators. Ignore parallel pairs. Sorting and midpoint sampling including exterior points at distance one, ranking and every threshold comparison use $`O(w+d\log(d+1)+\log k)`$ bits by cross multiplication, since each uses only a bounded number of consecutive arithmetic layers after the initial sums. Ranks by pair comparisons and scans, schoolbook arithmetic and the direct expansions fit (4), also including generation of every partition. No real threshold is advice.

At a column with $j$ endpoints included, the remaining $`n-2`$ labels have singleton $`(s-j)/(n-2)`$ and joint probability $`(s-j)(s-j-1)/((n-2)(n-3))`$. Use the forced statuses and old choice for the other readings. With common denominator $`L_0=(n-2)(n-3)`$, generate their integer numerators by bits, using zero for invalid columns. For each column use an arbitrary continuous weight $`0\le t\le M=\binom k2 2^w`$. For each numerator bit $u$ and its weighted contribution $v$ impose

```math
            0\le v\le Mu,\qquad t-M(1-u)\le v\le t .
```

Equate each resulting sum with binary place weights to $`L_0 Y_{xy}`$, adding any other paid slot entries at the same scale. At a binary input all bits are forced, so every positive column is genuine and each contribution is exact. The mass bound suffices by the sum of the input pairs. The slot extension above is sound for every word even for fractional entries. In particular no negative cut can survive the common sum. Cancellations, ties and zero are exact. This branch may reject a free input. No mixture-dependent binary decision is left to continuous variables.

Charge $`2N`$ for the cube, wire bounds and at most four inequalities per AND, equations for NOT, two weight bounds per column and four inequalities per weighted bit, or $`O(k^2\log k)`$ per column plus the gates. Coefficient lengths fit $`O(w+D\log(D+1)+\log k)`$. Enumerating and writing dense rows takes polynomial time in the stated budgets. The same construction applies to any polynomially generated list of genuine columns per recovered partition with polynomial-bit numerators and a known common denominator, charging for each extra bit. It has no shift parameter.

## Checks and comparison

Run `python3 -B probe.py` here. [The replay](probe.py) checks an entry guaranteed to occur by the proof, using the layouts only to select the successful guesses. It checks actual endpoint weights on 180 small conditional columns and probes six mixtures with two or three layouts. A pair of layers with each marker in the other's pool has no transposition twins, yet 38 pairs of labels have equal singleton values and different role vectors. Five anchors separate them. One check introduces an old pair of size $`2^{-257}`$ where the original entry was zero. A swapped example checks the line-order cell explicitly. The replay does not generate the entire asymptotic list.

[Probe.lean](Probe.lean) checks the prediction error, contrast, finite separation bound, span of binary tests, fixed-role gap and positivity of status weights. Use [the earlier command](../cc-moment-joint/probe.md#verification) at `9407590b65c4b365badf7c2a3930cc9309087c51` replacing `cc-moment-joint/Probe.lean` by `cc-moment-pools/Probe.lean`. The six trust-zero reports use only `propext`, `Classical.choice` and `Quot.sound` or subsets. The inclusion proof, enumeration, lift and asymptotics are hand arguments.

The maximal determinant bound is the classical [barycentric spanner proof of Awerbuch and Kleinberg, Proposition 2.2](https://www.cs.jhu.edu/~baruch/RESEARCH/Research_areas/Collaboration%2BLearning/STOC%202004/p20-awerbuch.pdf#page=4) from [STOC 2004](https://doi.org/10.1145/1007352.1007367). I checked the original proposition and proof. The [journal version](https://doi.org/10.1016/j.jcss.2007.04.016) has a different title. Local title and citation searches under the two DOIs found incomplete citing lists and no S2AG references. I did not identify a separate arXiv edition. S2AG CS v2 is dated 10 November 2026, Crossref to arXiv July 2026 and arXiv 316 has selected changes through 29 December 2026. I searched the program index for hidden pools, spanners and unknown diagonals and the semantic index for overlap profiles. The legacy shard reported stale. Priority is open.

[Moving cells](../cc-marginal-exchange/span.md) at `260b81ad7121a7f5704391e394ab8da58f92db9c` treats an exchangeable background plus a bounded-rank residual, using an exact off-diagonal elimination. [Ordered completions](../cc-rational-ordered/pools.md) at `a6184c8e1a8934e23d83df33e5a0959fbb7a9790` use a common available set with hidden exclusions. The present statement allows nonexchangeable high-rank laws on **different** pools. It needs separation of ideal roles and an adequate set of conditional columns on the recovered layouts. Independent review is open.
