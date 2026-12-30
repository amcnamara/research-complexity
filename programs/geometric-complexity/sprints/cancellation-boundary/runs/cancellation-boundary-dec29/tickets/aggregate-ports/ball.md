# A small common addition with large faces at every integral price in a box

The [aligned dimension test](span.md) is necessary for one pair with a small positive lift. Here is an adverse example for using that test alone to price the negative lift, even if one can change coordinates, take arbitrary linear images and remove shallow terms. The addition below depends only on the box and a fixed pivot. **It does not use the row placements, the number of switches or the target polytope.**

The [earlier segment sum](span.md#a-linear-size-adverse-addition) already covers each normal kernel, but has depth one. [RED's residual test](../aligned-addition/planes.md) at `52440b3f7756e1ac2bcaa0e2320109752d47e68a` shows how to keep installed polygon planes after shallow removal. Here one face approximating a Euclidean ball handles all rank-two images together. This gives a size bound nearly linear in the ambient dimension for a fixed pivot and works for arbitrarily wide coefficient boxes at logarithmic cost in their width. [RED's row construction](../aligned-addition/rows.md) at `13201f2a66fb79392fd692efaed6cf3f72deea1b` covers entire real exposing cones for its prescribed placements. This result uses the integral grid, with no placement restriction.

## Statement and quantifiers

Take dimension $D=N+1$ with $N\ge2$. Distinguish the last coordinate. Fix positive integers $C,h$, a sign $\sigma$ and a mesh parameter $`M=2^p\gt \sqrt{N}`$ with $p\ge1$. Test all integral prices with

```math
 u_D=\sigma h,\qquad |u_i|\le C\quad(1\le i\le N).
```

There exists a rational polytope $T$ with a bounded lift using $O(D(p+\log(2C)))$ inequalities such that $`L_T(u)=u^\perp`$ for **every** tested price. Here $F$ and $L$ refer to entire maximizing faces and their direction spaces. More strongly, take any linear map $A$ with $`\dim A(u^\perp)\ge2`$ and any additional nonempty polytope $Y$ in the image space. Consider every identity of nonempty polytopes

```math
 A F_T(u)+Y=R+\sum_\nu S_\nu .
```

Assume the support of $`S_\nu`$ on all real inputs is computed by a circuit of signed affine operations and maxima, with arbitrary constants, skip connections and reuse. For each physical maximum of arity $a$ charge $\binom a2$ once at its longest maximum-path height $i$, giving totals $`B_{\nu i}`$. Allow an additional uncharged maximum of $`J_\nu\ge1`$ circuit outputs. Then

```math
 1+\sum_\nu\left(J_\nu\prod_i(1+B_{\nu i})-1\right)
       \lt \frac M{\sqrt N}
 \quad\Longrightarrow\quad A(u^\perp)\subseteq\mathrm{span}(R-R).
 \qquad (1)
```

The choice of removal may follow the readout. When the decomposition is made before exposure the same conclusion applies to the readout of the residual maximizing face. In particular $`p=\lceil\log_2^2(2D)\rceil`$ suffices asymptotically against polynomially many polynomial-size networks of fixed maximum depth, including polynomial final lists. The left side of (1) then grows polynomially.

## Two equal supports at every grid point

Use $`e_*=\sigma\mathbf e_D`$ so $`u\cdot e_*=h`$. Round $C$ upward to a power of two $C'$ and take every integer $j$ from $-C'$ to $C'$. For each $i$ use the two polygons

```math
 \begin{aligned}
 a_{ij}&=2jh\mathbf e_i-j^2 e_*,\qquad
 g_{ij}=h\mathbf e_i-j e_*,\\[0pt]
 P_i&=\mathrm{conv}\{a_{ij}:j\},\qquad
 Q_i=\mathrm{conv}\{a_{ij}\pm g_{ij}:j\}.
 \end{aligned}
```

At $`d=u_i`$ both supports equal $`hd^2`$. Indeed the deficits divided by $h$ are $`(d-j)^2`$ and $`(d-j)^2\mp(d-j)`$. In $`P_i`$ only $`a_{id}`$ wins. In $`Q_i`$ both signs at $d$ win, and a neighbor can only repeat the same geometric endpoint since $`a_{i,d-1}+g_{i,d-1}=a_{id}-g_{id}`$ and likewise in the other direction. Thus the maximizing faces are a point and the segment centered at that point with half-vector $`g_i=g_{id}`$. The $N$ vectors $`g_i`$ form a basis of $`u^\perp`$ by their first $N$ coordinates.

Let $\psi$ interpolate the square linearly on the grid $j/M$ of $[0,1]$. Define $T$ by taking all sums

```math
 \sum_{i=1}^N \big((1-\lambda_i)P_i+\lambda_i Q_i\big),
 \qquad 0\le\lambda_i\le1,\quad \sum_i\psi(\lambda_i)\le1 .
```

This union is a polytope by the bounded scaled lifts below. At any tested price **every** permitted weight vector attains the same support. A positively weighted point must individually maximize. Put $`z=\sum_i a_{i,u_i}`$ and $`G t=\sum_i t_i g_i`$. The exact face, including all weights and endpoint ties, is

```math
 F_T(u)=z+G B,\qquad
 B=\left\{t\in[-1,1]^N:\sum_i\psi(|t_i|)\le1\right\}.
```

In fact $`|t_i|\le\lambda_i`$ is necessary, $\psi$ is increasing, and one can take $`\lambda_i=|t_i|`$. On a mesh interval $[l,r]$ the interpolation error is $`(t-l)(r-t)\le1/(4M^2)`$. With $`B_2`$ the Euclidean unit ball and $`e=N/(4M^2)`$ this gives

```math
 \sqrt{1-e}\, B_2\subseteq B\subseteq B_2 .
```

In particular the entire kernel occurs. The approximation is only a tool for the proof. The definition and the lifted polytope are exact.

## A missing direction forces many breaks

If (1) fails in its conclusion, take a price $v$ annihilating $\mathrm{span}(R-R)$ with $`b=(AG)^\top v\ne0`$. The image of $`(AG)^\top`$ has dimension at least two. Choose $w$ such that $`a=(AG)^\top w`$ is orthogonal to $b$ and has the same norm. Along $w+t v$ subtract the affine translation from the support of $`A F_T(u)`$ and divide by $\lVert b\rVert$. The resulting function $f$ satisfies

```math
 \sqrt{1-e}\sqrt{1+t^2}\le f(t)\le\sqrt{1+t^2}.
```

This normalization works at arbitrary aspect ratio, with no bound on the readout coefficients. On an affine interval $[l,r]\subseteq[-1,1]$ write $`x=\sqrt{1+l^2}`$ and $`y=\sqrt{1+r^2}`$. Taking endpoint lower bounds and the midpoint upper bound yields

```math
 (1-e)(x+y)^2\le4+(l+r)^2,\qquad
 2(xy-1-lr)\le e(x+y)^2\le8e .
```

By Cauchy the gap $xy-1-lr$ is nonnegative. Therefore

```math
 (r-l)^2=(xy-1-lr)(xy+1+lr)\le16e .
```

Every interval has length at most $2\sqrt N/M$. Covering $[-1,1]$ requires at least $M/\sqrt N$ affine pieces. Adding $`h_Y`$ cannot destroy a positive slope jump because it is convex. The support of $R$ is affine on this line, by the choice of $v$.

Each removed support has at most $`J_\nu\prod_i(1+B_{\nu i})`$ pieces by [CANCEL's partition count](../deep-summand/depth.md#accounting-for-one-network) at `bb5e533ce46c6439ec5c783fd82d2e5d04d83891`. On each old interval each pair of affine slots produces at most one crossing unless identical. Refine all physical maxima of that height together. Affine gates introduce no new breaks, and a last envelope of $`J_\nu`$ affine slots adds at most that factor. Taking the union of all break sets gives the left side in (1) as an upper bound on pieces, a contradiction.

For a decomposition made before exposure, take maximizing faces of the identity. Supports of the removed faces are the one-sided directional derivatives of the original supports. At every maximum keep the derivatives of all tied winners and maximize among those derivatives. This follows by finite piecewise affinity on the ray and leaves the depths and comparisons no larger. The readout just precomposes each support with the transpose. Thus (1) also controls the aligned residual in that order. Rank one is deliberately excluded. Every one-dimensional image is a segment or a point and its support uses at most one binary maximum.

## Lift and bit costs

Approximation of Euclidean balls by projected polyhedra is classical. See [Ben-Tal and Nemirovski, Theorem 1.1](https://www2.isye.gatech.edu/~nemirovs/ApprLor_fin.pdf#page=3) for second-order cones. Here we use a direct rational lift of the particular interpolation, using the [folded polygon](../deep-summand/depth.md#a-folded-lift) from [Bogomolov, Fiorini, Maksimenko and Pashkovich, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3).

For $`2^r`$ intervals on $[0,1]$, the hull of the square samples uses $2r+2$ inequalities. Start $x=y\in[0,1]$. Replace $(x,y)$ by $(x/2+v,y/4+v)$ with $0\le v\le1-x$. The two endpoints send an old sample at $t$ to samples at $t/2,1-t/2$. Each endpoint map is affine and intermediate points are on this segment, proving the folded hull by induction. The recursion is bounded in every variable.

Use one copy with $r=p$ per coordinate for the point $`(\lambda_i,y_i)`$ and require $`\sum_i y_i\le1`$. The least available $`y_i`$ is $`\psi(\lambda_i)`$ by convexity of the square. For the two polygons take $`r=\log_2(2C')`$ and change the grid variable to $j=2C'x-C'$, using the corresponding affine expression for its square from $x,y$. Use one copy for the centers and one for each sign of the endpoints. These three affine images are weighted respectively by $`1-\lambda_i,\lambda_i^+,\lambda_i^-`$ with nonnegative $`\lambda_i^++\lambda_i^-=\lambda_i`$ (both individual weights nonnegative). Scale each bounded lift by multiplying its constants, including output translations, by its weight. At weight zero all variables vanish by boundedness. At a positive weight division gives the original lift. Summing the three outputs therefore realizes precisely the required convex combinations.

This uses at most $N(2p+2+3(2r+2)+2)+1$ inequalities plus equations, with a linear number of local wires in that count. Write $L=D(p+\log(2C))$. Sparse indexed descriptions cost $O(L\log(2L)+D\log(2h))$ bits. The only large coefficients occur in the final affine transformations of the three signed or central copies, with $O(\log(2C)+\log(2h))$ bits apiece. The coefficients in the folds have bounded denominators. Products of lifts and addition of outputs implement a common summand on both sides, charging each lift separately.

One may even dispense with the fixed pivot for a **polynomially bounded** integral price box. For all nonzero integral $u$ of magnitude at most $C$, use a sum over $2D$ choices of pivot and sign with $h=C!$ and nonpivot bound $Ch$. Some pivot is nonzero, and multiplying the price by $`h/|u_j|`$ at such a pivot $j$ produces the corresponding integral test without changing the maximizing face. Other terms enter $Y$. The total inequality count is $`O(D^2(p+C\log(2C)))`$ with polynomial indexed bit cost in $D,p,C$. This version depends polynomially on the **value** of $C$. For the fixed pivot only its bit length matters.

## An indecomposable version for these row hulls

For our fixed-pivot tests there is an alternative with the same asymptotic cost. Let $\ell$ sum all incident pair entries and all exit entries at one fixed row. Every target point satisfies $\ell=1$. Thus $`L_P(u)`$ lies in $V=\ker\ell$. Choose an exit unit $`e_j`$ at that row. Use the basis $`\mathbf e_i-\ell(\mathbf e_i)e_j`$ for $i\ne j$ in $V$. This leaves the aggregate unit unchanged, and the restricted prices are integral of magnitude at most $2C$ on the nonpivot coordinates. In this basis use the preceding construction with dimension $D-1$, nonpivot count $D-2$ and bound $2C$. Its image in $V$ is the base. It spans $V$ affinely, since two different tested nonparallel prices in the reduced grid give two distinct hyperplanes of directions. Form the pyramid with this base and the apex

```math
 e_j-(C+1)e_* .
```

The apex price is strictly negative while the base has nonnegative support by the anchor calculation. Thus at every tested price the **whole** aligned direction space of this pyramid is $`V\cap u^\perp`$, containing $`L_P(u)`$. The residual result (1) holds with that intersection replacing $`u^\perp`$ and $D-2$ replacing $N$, whenever the image of the intersection has dimension at least two. A single variable between zero and one scales the base lift, with remaining weight on the apex.

This pyramid is full dimensional and indecomposable up to homothety and translation, as in [RED's use of a pyramid](../aligned-addition/rows.md#an-indecomposable-addition) and [Wang and Yost, Theorem 2(i)](https://doi.org/10.1515/advgeom-2026-0006). Indeed each exposed vertex in a Minkowski decomposition has unique summand vertices. Along each edge the differences of those vertices are nonnegative proportions of the edge vector since the exposed summand faces add to a segment. Summing around a triangle forces the same proportions on its three edges. Each base edge and its two apex edges make such a triangle. Connectivity of the edge graph of the base propagates the proportions everywhere. Hence each summand is a translate of the corresponding multiple of the pyramid.

The grid addition and this pyramid both preserve the target support difference and every target tie when added to both sides. In particular the pyramid works in the [compressed](span.md#statement), [fully grouped](availability.md#two-statements), [sparse](sparse.md#finite-claim) and [scalar threshold](threshold.md#interior-prices) charts. For the matching control the same construction works with any chosen non-row pivot, such as a bit. Consequently full measured alignment survives in a supplied term of small ordinary lift cost, even under the specified shallow removals. This gives **no** small lift of the sum with a hard target and no lower bound for every presentation of the same support difference. It leaves open exposing directions outside the tested grid and additional restrictions after the first readout.

## Checks

[Ball.lean](Ball.lean) checks the integer tangent equality cases, the square interpolation error and the midpoint width bound. Its three declarations use `propext`, `Classical.choice` and `Quot.sound` under the [pinned invocation](paired.md#adverse-tests) with `Ball.lean`. Lift construction, exact faces, change of basis and support arguments remain hand proofs.

Run `python3 -B programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports/ball.py`. The [fixed tests](ball.py) check $99$ integer slopes, $1875$ kernel bases, fold samples through $128$ intervals and four rational two-dimensional readouts, including one discarding alternate coordinates. They retain all ties in the boundary tables and witness respectively $31,63,23,7$ distinct uniquely active affine pieces on the sampled lines. The examples do not certify the universal quantifiers.
