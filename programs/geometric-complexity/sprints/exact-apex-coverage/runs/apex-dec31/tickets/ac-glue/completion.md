# A single maximum carries every old edge direction

**Author candidate for the faces question.** One can make the *first* maximum with a nonpoint exposed face the *same* maximum on all generic apex patches of a covering graph. It is also the last and the only one. The entire old jump survives, with its multiplicity, regardless of which old gates supplied it. This statement costs a polynomial in the supplied size. It gives no upper bound for the minimum without a supplied graph.

## A replacement lemma for arbitrary graphs

Let $G$ have $s$ binary addition and maximum gates on the $`N\ge2`$ raw real prices and zero. Allow unrestricted depth, repeated inputs, shared wires and discarded wires. A wire polytope starts at a coordinate point or zero and uses Minkowski sum or convex hull of union at the respective gates. Let $P$ be the sum of all physical maximum polytopes once each, with empty sum the zero point. Fix $`b\ge0`$ integral. Protect every hyperplane

```math
 H^\perp,\qquad 0\ne H\in\mathbb Z^N,\qquad \lVert H\rVert_\infty\le 2^b.
```

There is a **single** graph of the same kind with physical size polynomial in $s+N+b+1$ and a last maximum $Z$ such that

1. Every earlier wire exposes a point on a relatively open dense subset of each protected hyperplane. Equivalently no earlier polytope has an edge in a protected direction $H$.
2. The polytope at $Z$ equals $P+B$, where $B$ is an actual sum of two earlier wire polytopes. We can pay for this sum too. There is no dilation of $P$.
3. On each such hyperplane, wherever the earlier faces are points, the face at $Z$ is a translate of the face of $P$. If that face is a segment parallel to $H$, the two inputs of $Z$ give its endpoints. The same input gives the endpoint higher in a fixed transverse direction $v$ on all such generic segments, as detailed below.

An edge has a relatively open set of exposing prices in its perpendicular hyperplane. Conversely a nonpoint face contains an edge, and the finitely many other edge hyperplanes meet any given hyperplane in proper subspaces. This proves the equivalence in part 1. Take $`b\ge s`$ to include every old edge direction. Each old slope has nonnegative integer coordinates at most $`2^s`$, by the gate rules. An edge of a sum has at least one nonpoint summand face and all its nonpoint summand faces are parallel segments.

The construction is nonuniform. The choice of its coefficients is independent of prices. The proof uses neither an output condition nor any assumption of wall coverage.

## The separation required

Write $`F=h_P`$ for the sum of the old maximum values. At maximum $i$ in topological order let $`g_i`$ be the signed first minus second input value. On linear pieces write the gaps as rows $L$ acting on prices. These rows have integer entries of magnitude at most $`2^s`$, including when a prior branch is chosen formally. Take integer directions $v,u$ and a power of two $`W\ge2`$ with the following properties.

* $`L(v)\ne0`$ for every nonzero integer row of norm at most $`8\cdot 2^{s+b}`$. This includes all protected normals and differences of old slopes.
* For nonzero gap rows $L$ we have $`|L(u)|\lt |L(v)|`$ and both magnitudes are at most $W$.
* For gap rows $L,M$ the integer $L(v)M(u)-M(v)L(u)$ vanishes exactly for linearly dependent rows.

For example index coordinates from zero, take $`T=2^{4(s+b+3)}`$, $`u_i=T^{Ni}`$ and $`v_i=J T^{N-1-i}`$ with $J$ a power of two exceeding $`N2^s T^{N(N-1)}`$. For the third property divide the determinant by $J$. The coefficients at exponents $N-1-i+Nj$ are the individual minors, smaller than $T$ in magnitude. Successive reductions modulo $T$ prove the claim, and the first property follows in the same way. Choose $J,W$ just large enough for these conditions. Their bit lengths are $`O((s+b+1)N^2+\log N)`$. The first coordinate of $v$ exceeds the sum of the others.

For a price $w$, consider the line $w+t v$. A cut is a location $t$ at which **any** wire of the indicated prefix changes slope on the line. Count coincident cuts once. Additions introduce no new locations. If an old wire is affine along an open interval of the line, it has one fixed exposed vertex there, also locally in ambient space. Indeed two exposed vertices would have distinct $v$ readings. A common exposed vertex persists throughout the interval by affinity.

We build a nonnegative continuous homogeneous piecewise linear radius $`d=d(w)`$. At each prefix we maintain

```math
 \#\{t:|t|\lt 8d,\ t\text{ is a cut of the prefix}\}\le 1.                    \qquad (1)
```

In particular the radius may vanish. On a relatively open dense subset of each protected hyperplane it must be positive and every auxiliary comparison so far must be strict or a local identity in ambient space. All these requirements hold initially with $`d=|w_0+2^{b+1}w_1|`$, since its normal is outside the protected directions and there are no cuts before the first maximum.

## Three displaced copies per prefix

For the next maximum $j$ use a fresh dyadic $`2\lt\lambda\lt3`$. For each $`i\le j`$ take

```math
 \begin{aligned}
 A_i&=g_i(w+\lambda d v),\\[0pt]
 X_i&=g_i(w+(\lambda+1)d v)-A_i,\\[0pt]
 Y_i&=g_i(w+\lambda d v+d u)-A_i .
 \end{aligned}                                                               \qquad (2)
```

The copies share the one previous radius. No undisplaced copy of the original graph is present. We have $`|X_i|,|Y_i|\le Wd`$ everywhere by integrating the piecewise constant directional rates along each probe segment. Clip $`A_i`$ to $[-8Wd,8Wd]$ to obtain $`\bar A_i`$.

For $`d\gt0`$ let $S(z)$ be $d$ times the linear interpolant of the square on the integer grid, evaluated at $z/d$. Use $D(z)$ for the distance to $`d\mathbb Z`$. On the required interval $`|z|\le16Wd`$ both have circuits of size $`O(1+\log W)`$ in signed dyadic arithmetic with maxima. Start on $`|z|\le d`$ with $`S(z)=|z|`$ and $`D(z)=\min(|z|,d-|z|)`$. To double from $md$ to $2md$ evaluate both old functions at $`|z|-md`$, adding $`2m|z|-m^2d`$ to the square interpolant. This holds at each knot by translation and reflection, hence throughout by linear interpolation. This recursion uses one copy per level. At $`d=0`$ all the required arguments are zero and the circuits give zero.

Put $`\Pi(X,Y)=(S(X+Y)-S(X-Y))/4`$. For $`X=m d`$ with integral $m$ we have **exactly**

```math
                       \Pi(X,Y)=mY.                                         \qquad (3)
```

In fact the interpolation error in the square is even and periodic of period one in grid units. Equivalently, if $`Y=nd+z`$ with $`0\le z\le d`$, use the cells starting at $m+n$ and $m-n-1$ with offsets $z$ and $d-z$. No grid hypothesis on $Y$ is needed.

For each $`i\lt j`$ form

```math
 \begin{aligned}
 E &= \sum_{h\in\{i,j\}}\big(D(X_h)+D(Y_h)+|A_h-\bar A_h|\big),\\[0pt]
 U &= \Pi(X_i,\bar A_j)-\Pi(X_j,\bar A_i),\\[0pt]
 V &= \Pi(X_i,Y_j)-\Pi(X_j,Y_i),\\[0pt]
 R_{ij}&=E+|U+\eta E|+\max(0,d-|V+\xi E|+\zeta E).
 \end{aligned}                                                               \qquad (4)
```

The parameters $`\eta,\xi,\zeta`$ are fresh dyadics in $(0,1)$ per pair. For fresh dyadics $`1/2\lt\theta_i\lt1`$ put

```math
           d'=\frac{\min(\{d\}\cup\{\theta_i R_{ij}:i\lt j\})}{32W^2}.       \qquad (5)
```

The division is a fixed dyadic multiplier. No variable product or division is a gate.

## Why the interval cannot contain two cuts

All $`R_{ij}`$ are nonnegative, so $`16d'\le d`$. If the smaller interval has no old cut, both inputs of the next maximum are affine there and give at most one new cut. Otherwise suppose the smaller interval contains an old cut $r$ and a distinct new cut $q$ at $j$. In particular $`d\gt0`$ and $`|r|,|q|\lt d`$. By (1) every old wire has a single affine piece on $(r,8d)$ and another on $(-8d,r)$, allowing equal pieces.

Take the first old maximum $i$ that bends at $r$. Its two inputs are affine through $r$ and have distinct rates. Write $L,M$ for the gap rows of $i,j$ on the right interval. All three sample points in (2) give these very rows. Indeed the first two are interior to the right interval. A nonzero old comparison row $A$ there has no root inside it, since a root would be a cut. At $`\lambda d`$ its absolute reading is at least $`d|A(v)|`$, so the step $d u$ preserves its sign. Zero rows are identities. Induction through the old graph proves the third sample assertion, including for the inputs of $j$.

At $r$, the gap of $i$ is zero. Write $`z=g_j(w+rv)`$. The new gap is affine from $r$ to $q$ and vanishes at $q$ with nonzero rate, so $`0\lt|z|\le W|q-r|`$. This uses the side containing $q$, even if it is the left. By continuity the right row $M$ reads $z$ at $r$. Consequently $L,M$ are independent. With $`t=\lambda d-r`$, $`m=L(v)`$ and $`n=M(v)`$ we have

```math
 A_i=mt,\qquad A_j=z+nt,\qquad |A_i|\lt4Wd,\qquad |A_j|\lt6Wd .
```

Neither clip acts. The two $X$ values are $md,nd$ and the two $Y$ values are $L(u)d,M(u)d$. Hence $`E=0`$ and $`|V|\ge d`$ by the nonzero integer minor. From (3)–(5),

```math
 32W^2 d'\le R_{ij}=|m(z+nt)-nmt|=|mz|\le W^2|q-r|\lt16W^2 d'.
```

This contradiction proves (1) for the enlarged prefix. It used only the first old cut supplier along this line. Other gates may bend there too. Nothing requires the same index on another line.

## Why the auxiliary gates stay affine on dense wall patches

Fix a protected hyperplane $`H^\perp`$. At each step work on the relatively open dense patches already obtained, where $`d\gt0`$ and all previous auxiliary wires are locally linear in ambient space. There are only finitely many linear pieces. A new comparison of local linear forms is strict off a relatively lower dimensional set unless its difference vanishes on the entire hyperplane. In that exceptional case we require the difference to be an ambient identity. We select the parameters for **all** protected hyperplanes together.

For (2) through the interpolation circuits in (4), fix formal choices of branches. Each comparison is, up to a nonzero constant factor or a test involving just $d$, of the form

```math
                 A(w)+(\lambda A(v)+c)d(w)                                  \qquad (6)
```

for a row $A$ and a constant $c$ independent of this fresh $`\lambda`$. Inside a copy the row is one gap row. In a clip, distance or square fold the tested quantity is one of $`A_h,X_h,Y_h,X_i\pm\bar A_j,X_j\pm\bar A_i,X_i\pm Y_j,X_j\pm Y_i`$ against a multiple of $d$, or a clipped residual against zero. For example each further absolute value reflects the argument and adds a multiple of $d$. The square's correction terms are only added, never tested inside a fold. Thus $A$ uses at most four signed gap rows, and the translation by $d u$ in (2) contributes only to $c$. If $`A=0`$ the test is strict or locally identical. Otherwise $`A(v)\ne0`$. Since $d$ restricts to a nonzero form, at most one $`\lambda`$ makes (6) vanish identically on $`H^\perp`$. Avoid all such values. This proves the local assertion for these comparisons including the absolute values in $E$.

On the resulting patches either $`E\gt0`$ or $E$ is identically zero locally, since it is nonnegative and locally linear. In the first case $`R_{ij}\gt0`$ and the same one-value exclusion for $`\eta,\xi`$ and then $`\zeta`$ handles the remaining tests in (4).

When $`E=0`$ locally, $`X_h/d`$ and $`Y_h/d`$ are locally constant integers for $`h=i,j`$, and neither clip changes the local value. In the three copies the corresponding gap rows must agree for each $h$. Indeed equality of a difference with an integer multiple of $d$ is a test of the form (6) with row the difference of the two gap rows. Include these finitely many tests for integers of magnitude at most $W$ in the exclusions for $`\lambda`$, even though they are not gates. Thus the common rows $L,M$ give locally

```math
 U=(L(v)M-M(v)L)(w),\qquad V=(L(v)M(u)-M(v)L(u))d.
```

The row in $U$ annihilates $v$. It cannot be a nonzero multiple of $H$. So $U$ is either a local identity or nonzero on a relatively open dense set. In the former case the rows are dependent, since $v$ does not annihilate any nonzero gap row. Then $`V=0`$ too and $`R_{ij}=d`$. In the latter case $`R_{ij}\gt0`$ wherever $`U\ne0`$. The comparisons involving $V$ and $d$ are strict or local identities because $V$ is a fixed integer times $d$ there. Finally take the minimum in (5) sequentially. Positivity permits exclusion of at most one fresh $`\theta_i`$ per branch and protected hyperplane at its insertion.

This proves simultaneous positivity and local linearity on the required dense subsets. The use of a defect $E$ matters. Three arbitrary displaced samples need not come from one affine piece, even when the radius invariant holds.

## Unit multiplicity at the final maximum

After the last radius update clear denominators to realize $`R=D_0 d`$ in integer signed slots with $`D_0\ge1`$ fixed. Choose a fresh integer $`p\ge D_0`$. For $`\sigma\in\{+1,-1\}`$ and $`m=p,p+1`$ use

```math
 \begin{aligned}
 Y_m^\sigma &= 3F(mw+\sigma 2Rv)-2F(mw+\sigma 3Rv),\\[0pt]
 J^\sigma &= pY_p^\sigma-(p-1)Y_{p+1}^\sigma .
 \end{aligned}                                                               \qquad (7)
```

These are eight displaced copies, each summing every original maximum once. At any protected patch from the induction, a nonzero comparison row $A$ in such a copy gives $`m A(w)+\sigma h A(v)R(w)`$ for $`h=2`$ or $3$. Its restriction to $`H^\perp`$ vanishes identically for at most one $p$, since $A(v)R$ restricts nontrivially. Exclude these values too. The assertion about all earlier comparisons now holds.

For each $w$ fix the ray function $`f(t)=F(w+\sigma t v)`$ and put $`I(t)=3f(2t)-2f(3t)`$. For $`0\le s'\le t`$, convexity gives $`I(t)\le I(s')\le f(0)`$. The second inequality uses the chord from zero to $`3s'`$. For the first, interpolate both $2t$ and $`3s'`$ on the chord from $`2s'`$ to $3t$ with weights three and two respectively. The weighted sum of arguments is $`3(2s')+2(3t)`$, proving the inequality, with the zero interval immediate.

By homogeneity $`Y_m^\sigma=mI(R/m)`$. Consequently

```math
 J^\sigma = I(R/p) -(p-1)(p+1)\big(I(R/(p+1))-I(R/p)\big)\le F(w).           \qquad (8)
```

By (1) at least one ray is affine through $3R/p$, since $`R/p\le d`$. That ray gives equality for both extrapolations. When $`R=0`$ both are exact. Hence $`\max(J^+,J^-)=F`$ at every price. This use of consecutive dilations preserves coefficient one even though the radius may be very small.

Write $`J^\sigma=A^\sigma-B^\sigma`$ in signed slots, using the same letters for polytopes and their supports. Pay for

```math
 B=B^++B^-,\qquad Z=\max(A^++B^-,A^-+B^+)=F+B .
```

Equality of supports proves the claimed polytope identity. When there is an original cut at the center on a dense patch with $`R\gt0`$, both rays are affine to the sample distances. Their linear continuations give $`J^\sigma`$ locally by cancellation of the displacement in (7). Thus the first slot gives the endpoint higher in direction $v$. At any remaining price of $`H^\perp`$ with earlier point faces and a terminal segment parallel to $H$, those two input vertices persist in a neighborhood and their tie persists along $`H^\perp`$. The dense calculation gives the same orientation there. This last argument uses genericity only for the replacement, without assuming genericity for an auxiliary arrangement.

## Physical size and quantifiers

Let $`n=s+N+b+2`$. Then $`\log W=O(n^3)`$. Before paying for scalar multiples, the dyadic blueprint has $`O(n^5)`$ binary or scalar operations. The displaced graphs cost $O(s(s+N))$ in the prefix steps. There are $`O(s^2)`$ pairs, each with a constant number of folds of length $`O(1+\log W)`$. Each new prefix uses the previous radius by fan-out. Copies in (7) cost $O(s+N)$. No chamber or word is unrolled.

Each fresh scalar excludes at most $`2^{O(n^5)}`$ values, by counting formal branch strings in this blueprint, tested rows, extra integer tests up to $W$ and at most $`(2^{b+1}+1)^N`$ protected normals. Thus each open unit or half-unit interval used above admits a dyadic choice of $`O(n^5)`$ bits. All choices are made successively with earlier choices fixed. This argument requires only existence.

At level $`\ell`$ of the radius circuit encode each signed value times $`2^{h\ell}`$ by a difference of two physical wires, with $`h=O(n^5)`$ bounding the dyadic denominator exponents. Rescale inputs to a common level by doublings. A scalar multiplication between levels now has an integral multiplier, with negation swapping slots. Add componentwise. A comparison of $a-b$ with $c-d$ uses the physical maximum of $a+d$ and $c+b$, with negative slot $b+d$. Minimum follows by negation. Every strict or locally identical comparison remains so under these operations. Induction shows that each physical slot before $Z$ is locally affine on the dense patches, since the inputs are affine and cross sums at a local identity are locally equal. A support function affine on a neighborhood exposes a point there.

All rescalings have $`O(n^{10})`$ bits, including $`D_0`$. An integer $p$ in the final step can be chosen within $`2^{O(n^5)}`$ of $`D_0`$ and hence also has $`O(n^{10})`$ bits. Use **integer** signed slots from $R$ onward in (7), with no further common scale on $`J^\sigma`$. Binary addition chains give the coarse physical bound $`O(n^{15})`$. Every gate is paid, irrespective of reuse, inactivity or whether it supplies the final comparison. The lemma does not preserve minimality.

## Scope, checks and attribution

The proof is for exact polytopal identities on real prices, without error or randomness. Its conclusion concerns a transformation of a supplied graph. It gives no bound for the cost of supplying its two terminal inputs from scratch.

[Separation.lean](Separation.lean) checks the two sample bounds, determinant cancellation, interval contradiction and induction given the local pair estimate, one-value exclusion, and the cell algebra for (3) and folding. [Closure.lean](Closure.lean) checks monotonicity and the minorant from affine supporting lines, cancellation in (8), exactness on a straight ray, the two-ray conclusion and cross sums. The identification of the local gap rows, existence on dense patches, interpolation as a circuit, application to a whole graph, and resource counts are written proofs. Both files passed on Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The fourteen axiom reports used only `propext`, `Classical.choice` and `Quot.sound`.

```sh
ticket=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-glue
node graph/github_math.cjs "$ticket/completion.md"
(
  cd lean
  export LEAN_PATH="$`(printf '%s:' "`$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Separation Closure
  do
    "$`HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../`$ticket/$f.lean" || exit 1
  done
)
```

The [published terminal review](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-check-wall/review.md) credits the earlier signed concentration argument and verifies displaced evaluations, rank tests, consecutive dilations and a terminal odd jump in the parity model. Its earlier wires may have nonzero even jumps. The distinguishing claims here are (1) with an auxiliary graph itself avoiding every prescribed bounded edge direction, and exact unit-scale transfer of the **sum of all old jumps** without an output premise. The radius proof uses shifted samples even while computing the radius.

[Zhang, Naitzat and Lim, ICML 2018, Proposition 5.1](https://proceedings.mlr.press/v80/zhang18i/zhang18i.pdf#page=6) supplies related tropical rational arithmetic. [Yarotsky, Propositions 2 and 3](https://arxiv.org/pdf/1610.01145#page=7) uses dyadic square interpolation and approximate multiplication. Here (3) uses exact cancellation on one grid input. [Minimal Representations of Tropical Rational Functions, v4](https://arxiv.org/abs/2205.05647v4) concerns lengths of algebraic representations. We count shared physical gates and constrain the edge directions of all their polytopes. These comparisons are for attribution. The derivation above is self-contained.

**Priority open.** On 31 December 2026 I compared published program matches on concentration, first switches and stability, the semantic paper index on tropical hypersurfaces and piecewise linear circuits, current public texts and the offline academic graph. I checked both citation directions for arXiv `1805.07091`, `1610.01145`, `2205.05647` and DOIs `10.48550/arXiv.1805.07091`, `10.1016/j.neunet.2017.07.002`, `10.2140/astat.2024.15.27`. The snapshots covered arXiv 316 with updates through December 29, S2AG CS of November 10 with citing years from 2020, and July Crossref links. Outgoing coverage was incomplete. The last paper lacked a resolved S2AG citation identifier. I did not exhaust the citing papers or reconcile every edition.
