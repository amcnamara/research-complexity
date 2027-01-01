# Many wall traces with few marked rows at one endpoint

**Negative test of the inference from trace counts.** For other full-dimensional targets of dimension $D$ the following properties coexist, for every sufficiently large $D$.

* One common addition, a prescribed edge and a nonzero joining price. In every sufficiently small price ball there are at least $`2^{D\log_2 D-O(D)}`$ different boundary traces on the vertices seen on the relatively open edge wall. These traces are on subfaces of one fixed negative face. The choice of representatives above the wall projection does not matter.
* One prescribed endpoint and **one fixed vector of coefficients** on the feasible sublists of the marked rows. The resulting linear combination equals the target indicator on an open neighborhood of the endpoint. Even the partial Euler rule with its fixed alternating signs works.
* In one family, polynomial total cost with only $`O(\log D)`$ marked rows. In a second family, $`O(D\log D)`$ total cost with only $`O(D)`$ marked rows. The second example has exponentially many interior-visible vertices.

These are alternative bodies for a stress test. The conclusion about the **number** of traces in [the published visible-chain bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-100827-visible-chains.md) at `818a7b2b4290e21e407b4fead4c8ea82230b19ee` and polynomial pricing alone do not give a $`D\log D`$ lower bound on marked rows. The examples impose no claim about the specific correlation family or about reproducing its full set of refinements.

## 1. A common geometric test

Let $P$ have affine dimension $r$, in $`\mathbb R^r`$, with distinct vertices $`v_i`$ indexed by all strings $i$ of length $m$, $`M=2^m`$. Choose a polytope $`B_*`$ inside $P$ containing every midpoint $`(v_i+v_j)/2`$ for $`i\ne j`$ and **no** $`v_i`$. We will give two explicit choices. For $`M\ge3`$ this polytope is full dimensional since differences of the midpoints span the vertex differences. Use ambient coordinates $`(x,s,y,t)`$ of dimension $`D=r+3`$.

```math
 \begin{aligned}
 L&=\mathrm{conv}\big(\{o\}\cup(P\times\{1\})\big),
       \qquad o=(0,0)\in\mathbb R^{r+1},\\[0pt]
 C&=\mathrm{conv}\big(\{(0,0,0),(0,0,1)\}\cup
                      (B_*\times\{1\}\times\{0\})\big)\times[0,1],\\[0pt]
 Q&=L\times[0,1]^2,\qquad R=C+Q .
 \end{aligned} \qquad (6)
```

This is the same correct pair for all real prices and all ties. The target is a join times an interval. Prescribe $`z=0`$, the edge $`e=[0,e_y]`$ and $`w_0=-e_t`$. At $`w_0`$ the target face is the join of $e$ with the indicated base at $`t=0`$. The negative face is $`F_0=L\times[0,1]\times\{0\}`$.

For price $`u=(a,h,\eta,\theta)`$ write $`\ell(x)=a\cdot x+h`$ and $`l_i=\ell(v_i)`$. The vertex cone $`N=N_C(z)`$ is given by

```math
 \eta\le0,\qquad\theta\le0,\qquad \ell(B_*)\le0 .
 \qquad (7)
```

Here the last condition holds pointwise. All inequalities are strict in the interior. The open wall exposing exactly $e$ has $`\eta=0`$ with all remaining inequalities strict, and its closure uses the weak inequalities. On $N$,

```math
 l_i+l_j\le0\quad(i\ne j),
 \qquad\text{strict on }\mathrm{int}\,N ,
 \qquad (8)
```

by the midpoints. The apex in $L$ has value zero. In the interior at most one $`l_i`$ can be nonnegative. Consequently the only interior-visible faces of $Q$ are the apex, each base vertex and each edge from the apex, all at $`y=t=0`$. Every one occurs. For a given $i$, use a linear functional strictly exposing $`v_i`$ in $P$. There is a strict gap on $`B_*`$ by compactness and exclusion. Translate the affine score so that $`l_i=0`$ and all other vertices and $`B_*`$ are strictly negative, then use a sufficiently small increase of $h$ for the vertex alone. A constant negative score gives the apex. Both other axis prices can be negative.

**Open edge wall.** On $`W=(e-e)^\perp`$ the orthogonal projection just drops $y$. Set $`\eta=0,\ \theta=-1`$. By using the strict versions of the vertex tests and scaling $`(a,h)`$ by a sufficiently small positive factor, the unique projected winners in an arbitrarily small ball about $`w_0`$ include every vertex of $L$ at $`t=0`$. These are all the possibilities in a small ball. Choose one arbitrary representative in $Q$ for each such projection and call the list $V$. At prices in $W$ the choice of $y$ is immaterial.

**Boundary traces.** For any face $G$ of $P$ containing at least two vertices, use an affine supporting score zero on $G$ and strictly negative elsewhere in $P$. At least one midpoint in $`B_*`$ has value zero. The corresponding price with $`\eta=0,\ \theta=-1`$ lies on the boundary of the open wall. Reduce $`(a,h)`$ by any common positive factor to stay as close to $`w_0`$ as desired. The trace $`V\cap Q^u`$ consists of the apex representative and exactly the base representatives from $G$. Thus different $G$ give different traces, even though the faces with multiple tied base vertices are **never** interior-visible. This includes the case $`G=P`$ with zero score. For each proper $G$ the selected negative face is a proper subface of $`F_0`$.

## 2. A single coefficient system

In both lifts below $s$ is the scale of the pyramid and $`u_j`$ are affine readings of the scaled bit codes of base vertices. For every point of the lift these are combinations of the codes with nonnegative weights summing to $s$, whose same combination of $`v_i`$ gives $x$. Each base vertex and the apex have preimages with the indicated readings. Mark

```math
 0\le u_j\le s\ (1\le j\le m),\qquad
 0\le s\le1,\qquad 0\le y\le1,\qquad0\le t\le1 .
 \qquad (9)
```

These are $`2m+6`$ actual rows, including the two inequalities per bound. Every other row remains available for feasibility. All the marks are strict somewhere. Duplicate constraints elsewhere in the lift are harmless.

For a given bit string, imposing its bit equalities leaves exactly the corresponding closed apex edge in $L$. Requiring $`s=1`$ as well leaves its base vertex. The row $`s=0`$ leaves the apex. Fix $`y=t=0`$ by the corresponding marks. Thus each of the $`2M+1`$ interior-visible faces has a label. By [the one-vertex criterion](cone.md) the short expansion with coefficient $`+1`$ on these vertices, $`-1`$ on the edges, and zero elsewhere works on **one neighborhood** of $z$. Directly in (4), if some $`l_i\gt0`$ it is alone above the apex by (8). Otherwise the apex contributes one and each tied vertex contributes one cancelled by its edge, even if many tie.

### Even the partial alternating sum works

Use every feasible sublist of (9) with coefficient $`(-1)^{d_B+|I|}`$, where $`d_B`$ is the dimension of the negative lift. Arrange $`d_B\equiv m+1\pmod 2`$ by taking a product with an unmarked invisible interval if necessary at cost at most two. This parity choice is fixed once, before the tests.

For (4), first count with sign $`(-1)^{|I|}`$. The two marked endpoints of a single axis contribute $`-1`$ each time as a **factor** for that axis. A negative price allows just the lower endpoint label, while at zero price the empty label also qualifies together with both singleton labels, giving $`1-1-1`$. The two axes therefore give a factor $`+1`$.

* If the apex wins, each consistent partial bit pattern occurs with $s$ free and again with $`s=1`$. The images either both qualify or both fail, since their base vertices coincide and the first also has the apex. Their contributions cancel. The remaining feasible lists in the pyramid project just to the apex. On all bit rows and the mark $`s=0`$, omitting the $`s=1`$ mark, every list is feasible and the total sign is zero. The consistent bit patterns without a scale mark have signed sum $`(1-2)^m=(-1)^m`$. So the remaining apex lists sum to $`(-1)^{m+1}`$. In particular a contradictory pair of bit marks forces $`s=0`$ and has been counted.
* If the apex loses, exactly one base vertex wins. A qualifying feasible sublist needs $`s=1`$ and the entire matching bit string, because all strings occur. Its sign is $`(-1)^{m+1}`$.

The dimension prefactor gives one throughout $N$. By the polar argument this proves the actual local equality, with identical coefficients including every tie. The claim concerns the selected sublists only. It makes no assertion that this partial signed rule is correct globally. In fact the [whole-space group bound](../cv-translate/faces.md) at `00eb0698031175440f45d71683aa99e186926eb5` precludes that for large sizes in both examples.

## 3. Polynomial total cost and logarithmically many marks

Take $`r\ge4`$, $`m=\lceil3\log_2 r\rceil`$ and $`M=2^m`$. Use the $M$ points $`(j,j^2,\ldots,j^r)`$ for $`1\le j\le M`$, indexed by the strings of length $m$. The moment hull $P$ is full dimensional by Vandermonde independence. Every $`l=\lfloor r/2\rfloor`$ of these points form a face. Indeed the polynomial $`-\prod_{j\in J}(t-j)^2`$ is an affine score on the displayed coordinates for $`|J|=l`$ and vanishes exactly at the prescribed nodes. This is classical cyclic-polytope neighborliness, compare [Barvinok, Theorem 15.2](https://sites.lsa.umich.edu/barvinok/wp-content/uploads/sites/1434/2025/05/polynotes669.pdf#page=31). In particular all points are vertices, also by using singletons. Take $`B_*`$ to be the hull of **all** distinct-pair midpoints. It misses each vertex by extremality. The log trace count from Section 1 is at least

```math
 \log_2\binom{M}{l}\ge l\log_2(M/l)
 \ge D\log_2 D-O(D).
```

Use the simplex lift of $L$ on $`M+1`$ vertices. The code readings are the indicated sums of simplex weights, ignoring the apex. Together with two intervals the ordinary negative lift costs $`a_0=M+5`$. Mark the four axis rows and explicitly add the $`2m+2`$ other rows in (9), then pay for parity if needed. This gives $`a\le M+2m+9`$. The target uses a simplex on the midpoints plus the two endpoints, times an interval, of cost $`c=\binom M2+4`$. Use its product with the ordinary lift of $Q$ on the positive side, at cost $`b=c+a_0`$. All equations are free. The sum is at most $`\binom M2+2M+2m+18=O(D^6)`$. The marked subset costs $`2m+6=O(\log D)`$ and any sufficient subset needs at least $`\log_2(2M+1)`$ marks by (3). No comparison of unmarked constraints has been charged as a mark.

## 4. Both lifts together at the counting scale

Now let $`r=m+1`$ with $`m\ge2`$ and take

```math
 P=\mathrm{conv}\{(x,|x|^2): x\in\{0,1\}^m\},
 \qquad |x|=\sum_i x_i .
```

The bit coordinates supply every code and make each displayed point extreme. The zero word, unit words and a doubleton show full dimension. As in the [earlier squared-size control](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-045327-startup.md) at `a87172cab578d9420cabbd9796f929329804ba3e`, each permutation $`\pi`$ gives a different face of tied prefixes. Use height coefficient one and bit coefficients $`-(2j-1)`$ at position $`\pi(j)`$. The first $l$ costs sum to $`l^2`$ and every other $l$-set costs strictly more. This is the triangular-height comparison of [Castillo–Ferroni v1, Theorem 3.1](https://arxiv.org/pdf/2608.27247v1#page=6) in squared-size coordinates. The boundary trace log is at least $`\log_2(m!)\ge D\log_2 D-O(D)`$ by integration of the logarithm.

For the inner body take the part of $P$ with

```math
 \sum_i\min(x_i,1-x_i)\ge1/2 .
```

Every vertex is excluded. Every required midpoint is included since some coordinate is a half. These conditions cost $`2m+1`$ additional inequalities by taking $`t_i\le x_i`$, $`t_i\le 1-x_i`$, $`\sum_i t_i\ge1/2`$. The witnesses $`t_i`$ are bounded both ways, using the sum bound and the other upper bounds.

**Inequality ledger for this control.** Use the known comparator formulation of the squared-size hull in the cited control. With $`s_m`$ comparisons it costs $`p_0=2s_m+m+1`$ inequalities. At the sorted end the possible words with their heights use $`m+1`$ simplex weights. At each comparison preserve the sum and require the high output to dominate each input. The input pair then lies on the segment between the output pair and its exchange. This preserves membership backwards by convexity and permutation invariance, keeping the height. Every generating word is present by its sorted path, proving exactness by convexity. The wires stay bounded. This is the argument of [Goemans, pp. 3–4](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=3) with the invariant extra coordinate, compare [Kaibel–Pashkovich v1, Proposition 5](https://arxiv.org/pdf/1011.3597v1#page=8). The established Ajtai–Komlós–Szemerédi bound gives $`s_m=O(m\log m)`$.

Scale the bounded lift by $`s\in[0,1]`$ to give $L$. Homogeneous equations and inequalities at zero scale leave only zero because the recession cone is trivial. For the target join use three nonnegative weights summing to one, on the two endpoints and the bounded $`B_*`$ lift at its own scale. This gives

```math
 a_0=p_0+6,\qquad
 a\le a_0+2m+2,\qquad
 c=p_0+2m+6,\qquad b=c+a_0 .
```

Here $`a_0`$ includes the scale and both interval factors. The extra $`2m`$ bit bounds use the scaled bit coordinates and the remaining two rows cover a possible parity change. Thus $`a+b\le3p_0+4m+20=O(D\log D)`$. Exactly $`2m+6`$ rows are marked. The necessary $`\log_2(2M+1)`$ is of order $D$ here.

Both examples have a point-negative redesign of cost $c$ for their own target. The counterexample to the inference already holds on the displayed pair **with** the large traces. No trace lower bound is claimed for all possible redesigns of these control bodies.

## Checks and limits

[Integer checks](star.py) via `python3 -B star.py` enumerate all marked subsets of the pyramid for one through three code bits, with 11, 41 and 155 feasible labels. They compare the short and alternating weights on 290 winning sets, including every subset tied with the apex even when that tie need not occur. The two single-axis cases are checked separately. They also check 2,500 specified cyclic traces on 16 nodes in dimensions four, six and eight, 872 ordered-prefix traces for two through six bits, and all 2,666 midpoint tests at those sizes. The cyclic sample uses a smaller number of nodes than the asymptotic choice.

[Star.lean](Star.lean) checks uniqueness above the apex from the weak midpoint constraints, uniqueness at or above it for the strict constraints, and the tied short sum with fixed signs in `jump`. The three added reports in [replay](replay.py) use at most `propext`, `Classical.choice` and `Quot.sound` with `--trust=0`. The full Euler grouping, geometry, pricing and count estimates are hand deductions with the cited comparisons. No independent review or priority verdict is claimed.
