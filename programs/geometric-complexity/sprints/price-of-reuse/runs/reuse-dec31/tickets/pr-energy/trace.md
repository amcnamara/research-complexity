# What optimized energy sees at every price

**ENERGY · [Slack](../../../../../../OBLIGATIONS.md) · author proof.** Use the all-price model in [the brief](../../../../SPRINT.md). The full version of test (2) has a trace formula. It gives three consequences.

* All choices of prices, translations and probability weights reduce to finite lists, even after changing the bodies by dilation. Up to a factor of two, a universal lower certificate by (2) needs the sum of the negative score and a test with the translation fixed to win on its own row. There is an explicit rule for all the crosses in that test.
* A table of real positive semidefinite rank $r$ scores at most $`r(r+1)/2`$. In particular any combination of target losses that are sums of squares of affine functions of the bits contributes at most $`(n+1)(n+2)/2`$, uniformly in the translations.
* The first payload can already give $`n^{4-o(1)}`$ mutually excluded **positive** observations for a common winning translation. A common addition costing $`4d`$ makes every interaction one on that family. This uses adjacent roots of the payload, beyond the square hypothesis.

No upper bound on the cost of a starting pair follows. The [register ceiling](joined.md) and the last example address different freedoms. The former covers simultaneous changes of all losing columns and layouts. The latter identifies a large positive score and an inexpensive reason it can disappear.

## The trace formula

Write $`E(A)`$ for the **reciprocal** of the infimum in (2) over arbitrary lists of positive cells and distributions on them, keeping all crosses. Use zero for the zero matrix. This is the enlarged test on a rectangular matrix. Indexing a chosen list by both rows and columns, the same argument calculates the restricted optimum if only its diagonal is eligible, using diagonal weights. Never relax an eligibility rule when claiming a lower bound on a specific switch family.

For finite nonnegative $A$ one has

```math
 E(A)=\sup_{Y\ge0,\ \mathrm{tr}(AY)\gt0}
       \frac{(\mathrm{tr}(AY))^2}{\mathrm{tr}((AY)^2)} .                 \qquad (9)
```

Here $Y$ has transposed shape and the denominator is the trace of the square. Start with the unnormalized weights from [RED's addition argument](../pr-red/addition.md) at `8a27dd147ae6701d6a63ca69ad7410a59c439e9e`. Give cell $`(i,j)`$ mass proportional to $`Y_{ji}A_{ij}`$. Repeats combine, since interactions use only the matrix entries. Before clipping the denominator is

```math
 \sum_{i,k,j,l}Y_{ji}Y_{lk} A_{il}A_{kj}.
```

Terms of $Y$ at zero cells can be erased without increasing this expression. The mass is the numerator before squaring. Clipping replaces the product of crosses by its minimum with $`A_{ij} A_{kl}`$. This proves one inequality.

For the reverse use [RED's support reduction](../pr-red/rank.md) at `6183ba30ea7091596228c78566d8d457f106a10b`. In brief, take a clipped minimizer of smallest support. If two distinct supported cells interact at one, their contribution among themselves is the square of their combined mass. Their interactions with the rest are linear in the division of this mass. Moving it all to one member cannot increase the objective for at least one choice of member. This contradicts minimality. So there is no clipping on the support, and choosing $`Y_{ji}`$ to be the probability divided by the cell value proves (9). One cannot simply omit clipping for a specified distribution.

For nonnegative matrices $L,R$ of compatible shapes,

```math
                       E(LAR)\le E(A).                              \qquad (10)
```

Indeed the two traces for $`LAR,Y`$ are exactly the traces for $`A,RYL`$ by cyclic permutation, including for rectangular maps. Duplications and positive rescalings preserve the score when the original list can be recovered. We also use two consequences of the [addition argument](../pr-red/addition.md). Scores on disjoint classes of eligible cells give a sum **upper** bound by dropping interactions between classes and applying Cauchy. The same holds for a nonnegative sum of matrices, by splitting the trace in the numerator of (9), dropping mixed terms in the denominator and applying Cauchy.

## A ceiling from positive semidefinite factors

Suppose $`A_{ij}=\mathrm{tr}(P_i Q_j)`$ for real positive semidefinite matrices of order $r$. This is the model of [Fawzi, Gouveia, Parrilo, Robinson and Thomas, v1, Definition 2.2 and Theorem 2.9](https://arxiv.org/pdf/1407.4095v1#page=6). Then

```math
                            E(A)\le\binom{r+1}{2}.                    \qquad (11)
```

First reduce to an entrywise square $`A_{ij}=(u_i^\top v_j)^2`$ of pairings in $`\mathbb R^r`$. In fact write each factor as a sum of vector outer products, expand the rows and columns into those vectors, then sum back by (10). The theorem cited above gives the familiar forward implication from an entrywise square to a factorization. Here (10) also handles summing the expanded factors.

On any selected list write $`u_e,v_e`$ for the corresponding vectors and $`y_e`$ for the unnormalized weights. Form the real symmetric matrix

```math
 B_{ef}=\sqrt{y_e y_f}(u_e^\top v_f)(u_f^\top v_e).
```

The two quantities in (9) before taking the quotient are $`(\mathrm{tr}B)^2`$ and $`\mathrm{tr}(B^2)`$. For real coefficients $`c_e`$ put $`X=\sum_e c_e\sqrt{y_e}v_e u_e^\top`$. Then $`c^\top Bc=\mathrm{tr}(X^2)`$. This is nonpositive when $X$ is skew-symmetric. The map taking $c$ to the symmetric part of $X$ must therefore be injective on the positive eigenspace of $B$. Thus at most $`r(r+1)/2`$ eigenvalues are positive. Since the trace is nonnegative, omitting negative eigenvalues and applying Cauchy to the positive ones proves (11). This uses the trace form in RED's real rank argument on the **unsquared** readings. The positive eigenspace replaces positive definiteness of the whole matrix.

A useful version allows a sum $`G=\sum_s G_s`$ with block orders $`r_s`$ and $`0\le G\le A`$. If $`G_e\ge\lambda A_e`$ on the eligible cells for $`0\lt\lambda\le1`$, then the restricted reciprocal energy is at most $`\lambda^{-2}\sum_s \binom{r_s+1}{2}`$. Use (9) on those cells, comparing both traces by nonnegativity. This applies to the enlarged table with *all* its crosses, including observations at different optimizers.

For example let $H$ be the target gaps of prices whose gaps on the cube are sums of squares of affine functions. The column vector on a translated word is $`(1,x)`$, independent of its translation, and on a negative tag it is zero. The row matrix sums the coefficient outer products. Convex mixtures of words just mix their column outer products. Therefore for the joined table with the repeated negative loss $S$,

```math
 E(S+H)\le E(S)+\binom{n+2}{2}.
```

No common winner is needed. One can also mix such rows with other rows by putting zero on the others in this summand, charging their remaining target losses separately. For a list with just one diagonal per row it suffices to have the square minorant on that row, exact at that diagonal and bounded on every tested column. In this statement take $G$ to be the sum of the negative table and the minorant, bounding their scores separately. This differs from merely separating each loser from the affine hull of the winners. The latter gives no quantitative minorant with a uniform fraction.

Compare the earlier [crossed-zero bound](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-dual/packing.md), which bounds sums of logarithms of cover sizes, and [Lee and Theis, v4, Theorem 1.1](https://arxiv.org/pdf/1203.3961v4#page=2), which minimizes rank and positive semidefinite rank at prescribed support. Here there can be no zeros at all, and the actual entries matter. A cap on (2) need not cap (3), the self-scaled bound or nonnegative rank.

## All prices, including those chosen after a dilation

Fix a nonempty polytope $Q$, $`C=C_n`$ and $`R=Q+C`$. Take one real lift each of $Q,R$ with $a,b$ inequalities, free equations, affine outputs and arbitrary fibers. Let $W$ consist of inward normals of the facets of $R$, which is full dimensional since the zero, unit and two-bit words affinely span. For each vertex $q$ of $Q$ use a negative column and all columns $`(q,x)`$ for words $x$. Define

```math
 S_{w,(q,x)}=w\cdot q-\min_Q w,\qquad H_{w,(q,x)}=w\cdot p(x)-\min_C w,
 \qquad J_t=tS+H,\qquad t\ge1 ,
```

where $`\min_Q w`$ denotes the minimum of the linear price. On the negative tag use the same $S$ and set $H$ to zero. This is the full table of $`tQ,C+tQ`$. At every scale it is available with $`2a+b`$ physical inequalities in total, since $`C+tQ=R+(t-1)Q`$. Actual replacements are allowed. Each physical inequality gives one product by duality with fixed preimages on its block and zero on the other, so $`E(J_t)`$ lower bounds the actual combined cost. No multiplier or preimage can be chosen separately for a cross. An upper bound on this enlarged score survives requiring any particular original switch witnesses. A lower bound on the joined score can use positive observations directly, independently of the historical switch theorem.

Use the geometry of [CERT on contacts](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-cert/contacts.md) at `6a1705c37dde58562a2cfc0702eb9bfea9b8d10c`. For any additional price choose one minimizing $`r=q+c`$ on $R$ and express the price as a nonnegative sum of inward facet normals tight there. Both components minimize every constituent price. Thus the same row combination works on both $S,H$ at every scale. Every column with another translation or another target point is a convex combination of generating columns, fixed across prices. This proves by (10) that the supremum over **all** finite lists is exactly $`E(J_t)`$, even if the selection is made after seeing $t$. Compare the separate [rank statement](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-check/review.md) at `b1bf8cbb3f80c021e0587c32aba64319b0f11f85`. No converse from optimal energy to physical cost is used.

Call a cell a contact when $`S_e=0`$. On the positive contacts ($`H_e\gt0`$) define the following symmetric kernel $`K^*`$. For each pair of cells use both crossed cells, say $u,v$.

1. If $`S_u=H_u=0`$ or $`S_v=H_v=0`$, set the value to zero.
2. Otherwise if $`S_u+S_v\gt0`$, set it to one.
3. In the remaining case use $`\min(1,H_uH_v/(H_eH_f))`$.

Let $`E_*`$ be the best reciprocal energy on these contacts, zero if there are none. Then for each $`\epsilon\gt0`$ and **all sufficiently large** $t$ depending on the bodies and $`\epsilon`$,

```math
 \max\{E(S),E_*\}\le E(J_t)
    \le (1+\epsilon)^2 E(S)+E_* .                                    \qquad (12)
```

The lower bounds hold at every scale. The negative tag gives $`E(S)`$ including its repeats. On contacts the kernel is at most $`K^*`$, and equals it eventually since every divergent positive product eventually clips and the lists are finite. On the other cells $`H_e\le\epsilon t S_e`$ for large $t$. Their crosses dominate the corresponding entries of $`tS`$. Thus their score is at most $`(1+\epsilon)^2 E(S)`$ by (9). Partitioning eligible cells gives the upper bound. This proves (12) without exchanging limits in $n$ and $t$.

There is a specific consequence for the search. In an optimal contact support of minimum size, if either cross is off contact the other **must vanish on both summands**, by the mass merger above. On this support the whole kernel equals the target kernel. For a point $Q$ the negative term disappears and the contact test is the full target test. For changing partners, the extra incidence condition can preclude precisely the large target families. The signed limit of CERT concerns linear tests on products. The rule here uses the two opposite crosses alone.

For a putative sequence with $`a+b=O(D\log D)`$, dilation keeps the combined cost within that order, hence below the cubic cap eventually. Equations (10) and (12) force any universal super-benchmark proof by (2) to overcome the contact condition or obtain the gain already from $`E(S)`$. Conversely a super-benchmark lower bound on $`E(S)+E_*`$ for every pair would suffice, by taking the maximum and losing at most a factor of two. No disjointness of these charges is assumed.

**Ordinary padding.** Also set $`Q'=Q+tR`$, $`R'=(1+t)R`$, $`t\gt0`$, with combined cost at most $`a+2b`$. For each vertex $r$ of $R$ choose $`r=q_r+c_r`$. The points $`q_r+tr`$ generate $`Q'`$, since every price has a winning vertex of $R$ and each component then wins separately. With $A$ the facet slacks of those vertices of $R$ and $B$ those of $`q_r`$ at the same prices, $`0\le B\le A`$. The full score after padding equals that of

```math
 [\, (1-s)A+sB\mid A\,],\qquad s=1/(1+t),
```

by (10) and the generating argument on both blocks. This is the paired list in [CERT's pullback](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-cert/pullback.md) at `3324fb7bf48fa2039365502fc37fd705236f1232`. Between $`(1-s)[A\mid A]`$ and $`[A\mid A]`$ entrywise, its score lies between $`E(A)`$ and $`(1-s)^{-2}E(A)`$ by the positive block and (9). Hence the infimum of the full joined energy **score** over all $Q$ equals the infimum of the positive score alone. No such conclusion for a designated set of negative switches follows.

## The first ordinary payload can exceed the square ceiling

Use two disjoint data banks. Credit [RED's two-bank construction](../pr-red/rank.md) at `6183ba30ea7091596228c78566d8d457f106a10b` for the tensor and its source. There the tensor is realized on **negative** switches by installing many vertices and changing the encoding. Here on the **positive** side it is already a single ordinary payload of the target.

For one bank take sets $`L_s,R_s`$ on $b_0$ bits such that

```math
 h_{st}=|L_s\cap R_t|\in\{0,1\},\qquad h_{ss}=0,\qquad
 h_{st}+h_{ts}\ge1\quad(s\ne t).
```

As an external input, [Shigeta and Amano, v2, Theorem 1](https://arxiv.org/pdf/1311.6192v2#page=3) and its [final count](https://arxiv.org/pdf/1311.6192v2#page=5) give $`p^{2h-1}`$ labels with $`b_0=O(hp^h)`$. A bit represents an ordered biclique. The sets indicate membership on the first and second sides. Double coverage uses opposite orientations, proving the upper bound on each directed count. The explicit sum for the count makes the constant uniform in $`p,h\ge2`$. As in RED take $`p=h=\lfloor\log_2 n/\log_2\log_2 n\rfloor`$. Then $`p^{p+1}=o(n)`$ and $`(4p-2)\log_2 p=(4-o(1))\log_2 n`$, so both banks fit in the prescribed $d$ data bits.

For label $`e=(s,s')`$ use the mask formed from $`L_s,L_{s'}`$ in the separate banks. On column $`f=(t,t')`$ probe $`R_t,R_{t'}`$ with register one, first unit payload and all unused bits zero. The first payload's target minimum is zero. At $`u=h_{st}+h_{s't'}`$ its gap is

```math
                 (u-1)(u-2)/2=(1-h_{st})(1-h_{s't'}).
```

Thus the diagonal is one. Between distinct labels at least one crossed value is zero, including the case of **two** hits. Any translation that wins all these prices leaves the table unchanged. In particular this works for a point $Q$. The reciprocal optimum is the order $`p^{4h-2}`$, by uniform weights and the diagonal bound. At every such probe choose a fixed lifted sum point and a retained payer of size at least $`1/(2b)`$, possible by the unit gap. These payers are pairwise distinct since a shared positive product would contradict a crossed zero. This is a direct positive test. No switch order using two hits is asserted. It excludes a common winner for the whole family on a pair under the cubic cap.

The failure of the square hypothesis is visible on this very list. Even applying an affine minorant squared separately to each row, exact on its own diagonal, would give the quadratic upper bound on its score. The earlier [zero argument](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-dual/packing.md) at `cfa743b5c00cb39f33df80df8afdfb892c67c53c` does not supply such a reading for the adjacent-root probes.

For a stress test use CYCLE's direction in the [opening comparison](../../reports/2026-12-31-125734-startup.md) at `4cf6c05e99da0178d6dfac0bd390e278762c5b1b`. With $k$ the weight-two bit, add $`[0,E_k+E_{ki}]`$ for every data bit $i$ on both sides, charging $`4d`$ altogether. Its price is $`1-2\mathbf1_{i\in A}`$ on mask $A$. Different labels have different masks since identical masks would give two zeros in the directed count condition for distinct one-bank labels. Use **any** winning translation for each column on its own row, as required for the contact test. On a different mask the translation loses at least their Hamming distance. Diagonals stay one and both crosses are at least one. Hence every distribution on this family now gives score one. The identity of the bodies holds at every price and lifts may be replaced. No claim follows about arbitrary alternative probes on the new pair. With a point as the initial body the starting positive cost is already large.

## Evidence

[Trace.lean](Trace.lean) verifies the mass merge inequality, nonnegative pullback preserving both traces, and the denominator expansion. Lean 4.19.0 with trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](trace_checks.py) checks 41,472 list changes, 2,048 weighted real positive semidefinite examples of order two and 531,441 ordered pairs of positive probes before and after adding the box. The last check uses an explicit three-digit instance of the ordered construction. The optimization, spectral proof, geometry, limiting argument and asymptotic application are by hand. No independent review is claimed.

I compared the shared program, local and paper indexes under clipped energy, contact tests, fooling sets and positive semidefinite rank, including semantic searches. The cumulative local index flagged staleness. I checked the primary versions linked here and in [weights](weights.md), [pins](pins.md) and [the weighted comparison](joined.md), with offline reference and citation searches by preprint and identified published records. These include the [positive semidefinite rank paper](https://doi.org/10.1007/s10107-015-0922-1), [ordered partitions](https://doi.org/10.1016/j.dam.2014.10.029), [self-scaled bounds](https://doi.org/10.1007/s10107-015-0937-7) and [Braun and Pokutta](https://doi.org/10.1007/s00453-016-0132-0). I used the displayed preprint statements, including v4 for Lee and Theis, for which I did not resolve a separate journal edition. The offline index reports partial S2AG CS v2 dated 10 November 2026, Crossref to arXiv through July 2026, arXiv metadata through 29 December 2026 and selected updates. Several reference lists are empty and the external search was targeted. No priority conclusion.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-energy
python3 -B "$d/trace_checks.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Trace.lean")
node graph/github_math.cjs "$d/trace.md"
```
