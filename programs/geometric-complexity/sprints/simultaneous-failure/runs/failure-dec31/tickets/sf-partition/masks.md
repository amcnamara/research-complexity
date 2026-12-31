# Local zero patterns can agree on every translated word

**PARTITION · lower bound on the number of rows needed for local separation.** This tests a possible repair of the [boundary obstruction](boundary.md) at `66681e70dea602319ab8bc9d7204b014924460ad`. Even simultaneous existential choices on both lifts can fail to distinguish a losing word. This ends the disjoint local charge on arbitrary supplied presentations. The [cubic question](../../../../SPRINT.md) remains open.

## What the group is allowed to certify

Use the [same real lifts and common flag](flag.md) at `d4c9a3ce842877664036ec14304cceef430820ff`. An anchor is a pair of feasible lift points with outputs $`q,r=c+q`$, for $`c\in C_n`$. At a tested starting price we use anchors with $q$ and $c$ both maximizing. They need only win the first price. In particular they may survive any number of later restrictions.

Read any subset of the original $a+b$ physical inequalities, from either lift, recording **zero versus strictly positive** slack at the anchor. Call the record separating if there is no single feasible negative lift point satisfying the negative record such that for every $`c'\in C_n`$ some point of the positive lift above $`c'+q'`$ satisfies the positive record, where $`q'`$ is the fixed negative output. This test can demand a common translation for the entire hull. It includes a test merely excluding one wrong word at every compatible translation. Dropping strict requirements only makes exclusion harder.

Use the independent common segment stress test from [the boundary calculation](boundary.md#enough-distinct-prices-on-the-same-selector-face), with the directions in the general position specified below and with sufficiently large lengths. Then:

* In the independent interval presentations, **every** separating record at **any nonzero** starting price needs more than $`M/2`$ rows when $`M\ge4D`$. No restriction on the earlier pair or on either lift of its noninterval part is needed.
* With **arbitrary replacement of both lifts** at $`a+b\le KDL`$, $`K\ge1`$ fixed, every separating record needs more than $`D/128`$ rows outside at most a fraction $`L^{-D/64}`$ of the starting sign cells of each selector bank, eventually. The exceptional set may depend on the lifts. All subsets, anchors and continuations at all other cells are covered. One common vector also approximates the **entire** positive slack vector relatively on every target point, to any fixed $`0\lt\epsilon\lt1`$ specified before the lengths, even a size-dependent one. This vector may depend on the record.

These claims give each record its own alternative negative point. It need not be optimal for the starting price. They do not justify using separate negative points in a lower bound that explicitly requires one shared optimizer across several groups.

## Independent presentations

Let $`Z=\sum_{j=1}^M[0,Tg_j]`$, with any $D$ directions independent. Write $`Q=Q_0+Z`$, $`R=R_0+Z`$ and $`R_0=C_n+Q_0`$. On the two interval products at an anchor, all but at most $`D-1`$ factors have identical forced endpoints, since the price is nonzero and the two outputs maximize. If at most $`M/2`$ physical rows are observed, at least $D$ of those strict factors have no observed row in either copy. Fix such a basis.

Move just those factors to their midpoints in both copies. This keeps the output difference equal to $c$ and preserves every observed status. Keep the negative point fixed there. The available positive variations in those factors contain $`C_n-C_n`$ for large enough $T$, since their centered box has interior and there are finitely many bases. Thus all differences $`c'-c`$ are available with no change to the observed rows. This verifies the first assertion even for exact values on the observed coordinates.

## A count that survives arbitrary replacements

Here the comparison concerns the images only. In addition to the conditions on $`g_j`$ in [the sign test](boundary.md#enough-distinct-prices-on-the-same-selector-face), require that any $`D+1`$ affinely independent binary patterns $`v\in\{0,1\}^M`$ give affinely independent projected endpoints

```math
                   z(v)=\sum_j v_j g_j .
```

This is a finite open generic condition. For each such tuple the determinant on differences is a nonzero polynomial in the directions, since some linear map takes those independent differences to a basis. The product of these finitely many nonzero polynomials is nonzero and cannot vanish on an open set. Hence all the strict sign cells survive the requirement. The directions and lengths precede any lift replacements.

Take a fixed pair of convex subsets of the negative and positive lifts, respectively. A record determines such a pair by its zero and strict inequalities. Suppose the sets contain corresponding anchors in more than $`2^{D-1}`$ different starting sign cells. The patterns contain $`D+1`$ affinely independent members. Otherwise at most $`D-1`$ coordinate readings would be injective on their affine hull by linear elimination and could distinguish at most $`2^{D-1}`$ binary patterns.

Use one anchor in each of those $`D+1`$ cells, indexed by $i$. Since the segment signs are strict for each starting price,

```math
 q_i=Tz_i+u_i,\qquad r_i=Tz_i+u_i+c_i,\qquad u_i\in Q_0,\quad c_i\in C_n .
```

Overbars denote the arithmetic means. The negative anchor mean is in the specified convex set. For the positive set, consider the whole simplex of the selected lifted points. We claim that its output contains

```math
           \bar r+(c'-\bar c)/\tau\qquad(c'\in C_n),\qquad
                         \tau=\epsilon/(D+1).                          \qquad (5)
```

For each affinely independent tuple above, the minimum over unit prices $w$ of $`\max_i w\cdot z_i-w\cdot\bar z`$ is strictly positive by compactness. Equality would make $w$ constant on an affine basis. Take the minimum $`\delta\gt0`$ over the finite set of these tuples. Choose $B$ bounding both the norms of $`u_i+c_i`$ and the norms of $`\bar u+\bar c+(c'-\bar c)/\tau`$ over the bounded input bodies. For $`T\delta\gt3B`$, the maximum reading on the positive anchors exceeds the reading on (5) at every unit price. Indeed the former is at least $`T\max_i w\cdot z_i-B`$ while the latter is at most $`Tw\cdot\bar z+B`$. Separation proves (5). This choice of lengths needs no information about the lifts, masks or subsequent restrictions.

Mix a lifted point giving (5) in that simplex with the positive anchor mean, using weights $`\tau,1-\tau`$ respectively. The output is $`c'+\bar q`$. Each slack with mean $s$ on the anchors has value between zero and $`(D+1)s`$ at the point giving (5), by nonnegativity. Its mixed value lies in $`[(1-\epsilon)s,(1+\epsilon)s]`$. All specified zero and strict statuses hold. The two convex sets therefore contain witnesses for the whole translated hull.

In particular, any one separating record applies to at most $`2^{D-1}`$ cells. With $`k=\lfloor D/128\rfloor`$ and $`d=\binom p2\ge D/32`$, the fraction covered by **any** separating record of length at most $k$ is bounded by

```math
 \frac{2^{D-1}}{L^d}\sum_{j=0}^k 2^j\binom{a+b}j
 \le\frac{2^{D-1}(512\mathrm e K L)^{D/128}}{L^{D/32}}
 \le L^{-D/64} .
```

Use $`k\ge D/256`$ and the same weighted binomial estimate as in (4). The factor $`2^j`$ pays for the observed statuses. The proof also works for any predeclared family of pairs of convex sets by replacing the sum with the family cardinality. Unpriced extra equalities depending on the challenge need their own count.

## Why overlap does not fix this charge

In a family of separating records give each nonnegative weight, allowing adaptive choices, and require total weight through any physical inequality at most one. If each record costs more than $k$ rows, summing over physical rows bounds the total weight by $`(a+b)/(k+1)`$. On the nonexceptional starts this is at most $`128KL=o(m)`$ at the [subcubic stress-test scale](boundary.md#enough-distinct-prices-on-the-same-selector-face), including all costs of the common addition. Thus even a fresh fractional packing at each of the $pt$ cells falls short of $`\Omega(pmt)`$. In the independent presentations with $`M\ge\max\{s,4D\}`$ for original total cost $s$, the weight at **every** nonzero start is at most $`2(s+4M)/M\le10`$. Scaling existing interval lengths costs no additional physical rows.

The obstruction does not bound the rank inside one large record. Nor does it rule out jointly transmitting numerical information between records, exploiting the exceptional prices after replacement, or a proof limited to minimum bodies. It supplies no initial pair at subcubic cost.

**Checks.** [Masks.lean](Masks.lean) verifies the strict reading comparison with slack in the bound, the centering identity, relative slack bounds, the untouched count and fractional packing. All five declarations used only `propext`, `Classical.choice` and `Quot.sound` at Lean 4.19.0 with trust zero. [masks.py](masks.py) checked 1,720 independent quadruples, 6,880 translated words and all 4,368 five-element sets of binary patterns of length four. It verifies extrapolation at $`\tau=1/64`$ and the corresponding slack weights for $`\epsilon=1/16`$ with integer determinants. The genericity, geometry, mask union and asymptotics remain hand proofs. This is a consequence of the segment sign test and convexity. No new external premise, novelty determination or independent verdict.
