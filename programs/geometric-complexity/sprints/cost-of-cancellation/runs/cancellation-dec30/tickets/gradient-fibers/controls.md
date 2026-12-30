# Two tests on a single wall

**Adverse cases for the [fiber bounds](fibers.md).** Both examples are tractable integral supports. Each has independent real prices in dimension $`d=2m+2`$ for $`m\ge1`$, and $`t\ge2`$ is a free integer. There is one exposed edge between the unit vectors on prices $`u,v`$. Count distinct ternary records on relatively open patches exposing that edge alone. Continue toward the $`u`$ endpoint, always with its same true gradient.

| Graph | Physical maxima | Records on this wall | Backward coefficients on this side |
|---|---|---|---|
| Join, minimum size | $`mt+2`$ | $`2^{mt}`$ | All $`mt`$ base comparisons masked |
| Signed cancellation, within $`m+2`$ gates of minimum | $`2mt+3`$ | $`2^{mt}`$ | Every coefficient nonzero, all gap slopes within each height independent |

The second graph disproves adding conditioned losses even if **every height saves every bit in that height** after fixing its complement. It uses both computations for a large family of distinct gradients elsewhere. We prove asymptotic optimality of its size as $`t`$ grows. Exact minimality is claimed only for the first graph.

## Common folded product

Set $`M=2^t`$, $`c_j=2^j-1`$. Use the consecutive polygon and the [one-comparison recurrence](../path-overlap/chain.md) at `31334b76b48a81bc975402d7b1da71891239b2e1`,

```math
 \begin{aligned}
 S_j(X,Y)&=\max_{0\le i\le c_j,\ i\in\mathbb Z}(iX+i^2Y),\qquad S_0=0,\\[0pt]
 h_j&=[X+c_jY]_+,\qquad
 S_j(X,Y)=c_j h_j+S_{j-1}(X-2h_j,Y).
 \end{aligned}                                                        \qquad (9)
```

The improvement from $`i\le c_{j-1}`$ to $`c_j-i`$ is $`(c_j-2i)(X+c_jY)`$ with strictly positive first factor. Keep both sets of maximizers when the gap is zero. For $`X=2i,Y=-1`$ the index $`i`$ uniquely wins by completing the square. Every comparison there is strict since the first argument remains even and the thresholds are odd. Thus all $`M`$ binary words occur, as these different gradients must have different words. On any fixed word the comparison at level $`j`$ has nonzero backward coefficient $`c_j-2i`$ in the base readout, where $`i`$ is the index given by the remaining suffix of smaller folds. Indeed the remaining formal linear expression is the score of an index between zero and $`c_{j-1}`$, by the reflection rule.

Take $`H(X,Y)=\sum_{a=1}^m S_t(X_a,Y_a)`$ on separate pairs of prices. This is the support of a Cartesian product. All $`M^m`$ tuples are uniquely exposed somewhere, hence every graph needs at least $`mt`$ maxima. Each of the $`2^G`$ binary words gives one formal gradient, and every vertex is exposed on an open set. The graph (9) attains this minimum. Every base gap has $`X_a`$ coefficient $`+1`$ or $`-1`$ since each update either reflects or keeps the first argument.

## Exact minimum with masks

Consider the join support

```math
 J=\max(H,u,v).
```

The cost of adjoining the two endpoints to a base support is its minimum plus two. This step also appears in [UNIFORM's minimum argument](../negative-ancestors/coupled.md#exact-minimality-and-common-physical-labels) at `ffd22137fa1b7a29b4ae83b0640fb5c6c6c8c846`. Here is the short proof. In a homogeneous graph take all base prices zero and $`u,v`$ generic and negative. The directional graph in the base prices computes $`H`$ with only the tied comparisons, since each strict comparison takes its selected linear continuation. At least two comparisons are strict. Otherwise on the endpoint plane the strict gap rows of a fixed substitution have a common nonzero annihilator and every tied row restricts to zero by genericity. The line in that direction through the test point keeps every comparison compatible forever, making the output linear on the line. Yet $`\max(0,u,v)`$ is locally zero and positive somewhere on that line. This proves the extra cost, also after removing biases by ray scaling for all-real finite absolute error.

Realize the minimum by $`L=H+[u-H]_+`$, $`J=L+[v-L]_+`$. On $`u=v\gt H`$ the first outside comparison is strict and the last ties. Take any of the $`M^m`$ strict base patterns and choose the common endpoint price high enough. All patches have dimension $`d-1`$. There are no further full patches because no base gap with unit first coefficient vanishes identically on the wall. On the $`u`$ side the sensitivity of $`L`$ to $`H`$ is zero, so every base comparison has $`r_i=0`$ in (2) of the fiber proof. The gap slopes of each fold layer still have rank $`m`$. These comparisons cannot be discarded globally at minimum size.

Even the binary variant with $`H=\sum_a[X_a]_+`$ on $`m`$ prices gives $`2^m`$ records with $`m+2`$ gates by the same proof. The larger folded version is nonbinary. At $`t=\lceil\log_2 m\rceil`$ for large $`m`$ it gives $`G=(1/2+o(1))d\log_2 d`$ and only two bits lost on this edge.

## Nonzero coefficients at every height

Use a single shared hinge $`z=[-u]_+`$ and two physical folded products. Write $`\mathbf 1`$ for the all-ones vector and set

```math
 \begin{aligned}
 A&=H(X,Y),\qquad B=H(X+z\mathbf 1,Y)+z,\\[0pt]
 T&=A+B+[u-2B]_+,\qquad F=T+[v-T]_+ .
 \end{aligned}                                                        \qquad (10)
```

This gives $`F=\max(A+B,u,v)`$ on **all** prices. For $`u\ge0`$ we have $`A=B`$ and $`T=\max(2A,u)`$. For $`u\lt0`$ both products are nonnegative and $`u-2B\lt0`$, so $`T=A+B`$. Also $`B`$ is a support. For every base tuple its linear score is augmented by $`(1+\sum_a i_a)z`$, the maximum of two linear forms. Taking all tuples realizes $`B`$. Thus $`F`$ is an integral polytope support. Its hull has full dimension since on the original coordinates the base sum includes zero and points spanning every coordinate pair, and both endpoints are present. Equality in a maximum retains all winning terms, with convex hull taken on the polytope side. In a sum take every pair of maximizers. These rules cover $`u=0`$, internal ties and multiway ties at the outer maximum.

**Same wall throughout.** The open edge wall is $`u=v\gt 2H(X,Y)`$ since $`A+B\ge0`$. Here $`z=0`$ with strictly negative gap. Both copies use identical comparisons, $`u-2B\gt0`$ and the final gap ties. It follows as for $`J`$ that precisely $`M^m`$ records occur. Inside the neighboring $`u`$ side, $`F=u`$ and the formal coefficients of $`A,B`$ are $`+1,-1`$. Those of their hinge outputs are strictly positive and strictly negative respectively by (9). The coefficient of $`z`$ is $`-(1+\sum_a i_a)`$, and each of the last two hinge outputs has coefficient one. Thus no choice is masked, even for the all-zero tuple. The sign classes have sizes $`mt+2`$ and $`mt+1`$, independent of the word. The single-sign bound with fixed classes leaves room for $`2^{mt+1}`$ records, within a factor two of the exact count.

**Layer ranks.** Use ordinary height, the longest number of physical maxima on a path to the given maximum, inclusive. The $`A`$ chains start at height one alongside $`z`$. The $`B`$ chains start at height two. At every height with both products present, one block compares $`B`$ at level $`j`$ and $`A`$ at level $`j-1`$ for $`2\le j\le t`$. On the chosen continuation, the two states just before level $`j`$ coincide as linear forms, since the derivative of $`z`$ is zero. Write the common first argument as $`xX_a+yY_a`$ with $`x=\pm1`$. The two gap rows on that block, in this order, are

```math
 (x,y+c_j),\qquad
 (x-2\sigma x,\ y-2\sigma(y+c_j)+c_{j-1})
```

for their common bit $`\sigma`$ at level $`j`$. Their determinant is $`x(c_{j-1}-c_j)\ne0`$. Different blocks have disjoint supports. At height one the extra row $`-u`$ is independent of the $`A`$ rows. At height $`t+1`$ just the final $`B`$ rows remain among the folds. Each of the last two gates occupies a separate height with nonzero gap slope, by the $`u`$ and $`v`$ coefficients respectively. Thus within **every** height all the gap slopes are independent on every chosen continuation. Each height is an antichain.

Fixing every other height forces every bit of that height by (3) of the [fiber argument](fibers.md). Summing those conditional losses would force a single word. In fact the record consists of a free $`mt`$-bit word and its repeat, staggered by one height, plus three fixed decisions. For independent uniform base bits each copy determines the other. The two conditional losses refer to the same dependence. The pivots in (4) count a row only when it adds a direction to the preceding span, which costs at most $`d`$ altogether.

**Redesign.** Distinct off-wall gradients bound how much any redesign can save. Set $`u=v=-1`$, hence $`z=1`$. Independently per block choose $`0\le i\le k\lt M`$. For $`i\lt k`$ set $`s=1/(2(k-i))`$, and for $`i=k`$ set $`s=2`$. Use $`X_a=2is,Y_a=-s`$. The first fold product uniquely selects $`i`$ by completing the square. The second chooses the nearest index to $`i+1/(2s)`$, uniquely $`k`$. The outer winner is $`A+B`$ since $`B\ge1`$. The two gradient entries give $`i+k`$ and $`i^2+k^2`$, determining the sorted pair by its sum and product. These are distinct true gradients on open sets. Consequently

```math
 G_{\min}(F)\ \ge\ \left\lceil m\log_2\binom{M+1}{2}\right\rceil
 \ \ge\ (2t-1)m+1,\qquad G=2mt+3 .                                     \qquad (11)
```

The all-real finite-error version has the same lower bound by scaling. This controls the **size** after redesign. We do not assert the same layer ranks for every minimizer. At $`t=\lceil\log_2 m\rceil`$ for large $`m`$, $`G=(1+o(1))d\log_2 d`$, $`G/G_{\min}\to1`$, and the actual fixed-gradient log count is $`(1/2+o(1))d\log_2 d`$. Thus the leading scale of the correlation wall count, full live rank at each height and asymptotically minimum size together still permit $`O(d\log d)`$ gates on a tractable family. A transfer using further correlation geometry or exact minimality in the live case remains open.

## Costs and checks

The two graphs have maximum depths $`t+2`$ and $`t+3`$. With bounded fan-in affine additions and scalar multiplication each uses $`O(mt)`$ wires, label and data indices of $`O(\log(2mt))`$ bits, integer coefficients of $`O(t)`$ bits and polynomial printing time. These bounds concern the displayed graphs. Signed lower bounds allow arbitrary real constants, sharing and free linear operations. The subfamilies use no oracle, lift premise or randomness.

[Guard.lean](Guard.lean) checks the identity in (10) from nonnegativity and agreement for $`u\ge0`$, and the consecutive determinant. Lean 4.19.0 with trust zero printed only `propext`, `Classical.choice` and `Quot.sound`. The [previous formalization](../path-overlap/Fold.lean) at `31334b76b48a81bc975402d7b1da71891239b2e1` treats (9). We use its elementary reflection argument above. All rank, minimality and asymptotic deductions beyond those lemmas are hand proofs.

Run `python3 -B checks.py` here. The exact checks compare all winning fold indices on 2,058 prices including 236 ties, and both joint scalar values on 13,122 tests including 1,027 outer ties. They check 254 wall records for each graph, including every ordered pair within each test list for (5), the certificate property and the weight sum (6). They also test 5,089 off-wall gradients. For the seven-gate version of (10) the code enumerates every formal word and all 128 choices of unconditioned labels, checking (4) on 9,386 nonempty conditioned gradient fibers. These are finite checks, separate from the proofs and from independent review.
