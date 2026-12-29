# What the projected restriction costs in the mixed model

This note extends the [real-input statement](projected.md) at `d89cc794046f4455e8069670c14ac220c6a9e71b`. It is separate from the review of that revision. The weighted-sum step and projected tie rule were supplied by the supervisor. The [supervisor's report](../../reports/2026-12-29-192116-depth.md) at `720ed8d2bb853df6ec8e6e18545bbf2205740073` also treats unit error on an explicit finite integer box using margins, affine envelopes and scaled probes. The derivative argument here assumes exact real inputs throughout.

## A positive side with a matching representation

Let $`\rho(K)`$ be the minimum number of all-positive rectangles covering positive support slacks of $K$, with all directions as rows and all points as columns. Use one finite representation across the whole matrix. This is a combinatorial cost. The following elementary rules matter for a common pair.

* A cover on vertices extends to all points by fixing one convex decomposition per column. Put a point in a rectangle's column set if some positively used vertex is in that set. Support slacks are nonnegative and affine in the column.
* Projection pulls back directions and allows a fixed preimage for each point. For a face, every secondary maximizing face is also a maximizing face upstairs. Use any such exposing direction in the full cover and restrict the columns. Thus neither affine projection nor a face increases $`\rho`$. Moreover any succession of face restrictions and projections is the image of a single face of the original polytope. Pull each maximizing equation back to the preceding face.
* For a sum take one fixed decomposition per column. A slack is positive exactly when one of its summands is positive, giving $`\rho(A+S)\le\rho(A)+\rho(S)`$. This applies also to products by coordinate insertion.
* A lift with $b$ inequalities gives $`\rho\le b`$ by the active-inequality argument in [the exact proof](projected.md#iteration-and-the-exact-inequality-count). Conversely $`\rho(C_j)\ge (3/2)^j`$ for $`j\ge1`$ by the same disjoint-pair count. For the empty row include it in all rectangles. Every column of a nonpoint polytope has positive slack for some direction, so it is covered there.

Use $`C_n+Q=R`$, or first take the [mixed paired-row restriction](paths.md). In the latter case all the following costs may be bounds on the original sides. Let $`B_i`$ be the sum of the physical slot-pair counts at maximum level $i$ of the negative support computation, levels numbered by longest maximum depth up to that gate. Define

```math
L=\sum_{i=1}^d\lceil\log_2(2n B_i+1)\rceil,\qquad j=n-L .
```

When $`j\ge1`$ the positive side has a face projecting affinely onto $`C_j`$. Indeed process the original levels in order. After levels below $i$ have been bypassed, all surviving inputs at level $i$ are linear in the current coordinates. There are at most $`B_i`$ comparisons there. The [projected step](projected.md#one-step) applies just to these gates. A level with no comparisons needs no restriction. Later gates can be kept in their original levels, even if some are now redundant. After the last step the projected negative side is a point. Translate it away. In particular

```math
\rho(R)\ge(3/2)^j,\qquad
L\le d\bigl(1+\log_2(1+2nB/d)\bigr)\quad(d\ge1),
```

by concavity of the logarithm for $`B=\sum_i B_i`$. This counts reconvergent paths by their physical gates. It remains true with the coarser loss $`d\lceil\log_2(2nB+1)\rceil`$.

For a projection of a face of a perfect matching polytope on $E$ edges, the [matching protocol](count.md#proof) gives $`\rho\le E+\binom E2`$ independent of the ordinary extension complexity. Hence polynomial $E$ and $B$ also force $`\Omega(n/\log n)`$ negative depth. One may add polynomially many such positive factors or a polynomial-inequality lift. This uses neither a signed matching algorithm nor a computational conjecture.

**Tradeoff with the number of active thirds.** Suppose instead that $R$ is an affine image of a face of a mixed hull with $m$ labels and $r$ available third products. Take $K$ and $V$ as in [the counting proof](count.md) for these $m$ labels. Since $`C_j`$ is then an affine image of a face of that mixed hull, the sharper bound is

```math
2^j\le 2^r V(j,K),\qquad
r+L\ge n-\lfloor\log_2 V(j,K)\rfloor .
```

In particular, for polynomial $m,B$ we need $`r+L\ge n-O(\log^2(2n))`$, also trivially when $`L\ge n`$. This is a price on a **replacement** of the positive side. The same conclusion for a differently structured positive side needs its own family bound. For example a matching projection plus a few additional segments still has small $`\rho`$, while an arbitrary list of edge prices depending nonlinearly on the objective need not be any fixed projection.

The [two-port cube construction](../signed-control/result.md) at `ae677341eb9e092af2cb086af7c35bee166b5ec8` supplies a useful comparison. Its common cube has depth-one support, and its numerator projects from matching. Thus that particular pair of representation classes cannot persist across the full clique transfer. The price on matching in this argument is the number of labeled edges in the **single** graph, with an affine readout.

## A necessary number of projected edge directions

Fix any $m$ retained target bits among $n$, $`1\le m\le n`$, and their full singleton and pair selector $`\pi`$. Let $D$ count distinct edge directions of $Q$ visible under this selector, identified up to nonzero scalar in the **original** space of $Q$ for this step. For the mixed model use $Q$ after the common projection to correlation coordinates. If

```math
2mD+1\le 2^{n-m},
```

the same register with grid $`\{0,\ldots,2D\}^m`$ can avoid every visible edge direction. The exposed face of $Q$ may still have many vertices, but all its edges are invisible. Edge connectivity makes its projection a single point. This includes $D=0$ using zero weights and an empty comparison list. Therefore $`\rho(R)\ge(3/2)^m`$.

In particular when $`\rho(R)\lt(3/2)^m`$, **every** such retained set sees more than $`(2^{n-m}-1)/(2m)`$ directions. For polynomial positive lift size choose $`m=\lfloor\log_{3/2} b\rfloor+1`$ once this fits. This forces $`2^n/\mathrm{poly}(n)`$ visible directions even on each logarithmic-size selector. The count concerns distinct directions before the last projection. Parallel projected edges may coalesce. This is stronger than the [shift count](directions.md) but still does not charge the number of inequalities of $Q$. The cheap sum of pyramids there has a direction for every binary pattern. A large supplied edge list cannot substitute for a lower bound against redesign.

## A limit on reducing the number of spare bits

This concerns **any** exposed face of $`C_{m+l}`$ projecting by deletion to all of $`C_m`$. Write its exposing score on generators as a multilinear quadratic in retained bits $x$ and extra bits $y$. Suppose the nonzero coefficients on retained pairs contain a matching of size $a\ge1$. Then for an absolute constant $c$,

```math
2^l\ge \sqrt{a}/c .
```

To see this, fix any register word $y$ and subtract the exposing optimum from the score. Changing variables to $`x_i=(1+\xi_i)/2`$ gives a quadratic on independent uniform signs. Fixing any $`a-1`$ signs leaves an entire matched pair untouched with nonzero mixed coefficient. The remaining polynomial is nonconstant by uniqueness of multilinear coefficients, irrespective of the word. [Kwan and Sauermann, Theorem 1.1](https://arxiv.org/pdf/2312.13826v1#page=3), [published in Compositio Mathematica 161 (2025)](https://doi.org/10.1112/S0010437X25102789), bounds the probability of zero by $`c/\sqrt a`$. Every retained point has a maximizing completion since its correlation vector is a vertex of the projected hull. The $`2^l`$ zero sets cover the cube, proving the estimate.

For example the list of comparison normals consisting of the pair-coordinate units on a matching forces those coefficients to be nonzero for any avoiding exposure with these retained bits. To allow the choice of retained subset, take **all** pair-coordinate units on the input. Any retained $m$ then gives $`a=\lfloor m/2\rfloor`$. Thus even polynomial lists can require $`l\ge\tfrac12\log_2 m-O(1)`$ spare bits in this deletion method. The supervisor's logarithmic loss has the right worst-case order for this task. This is neither a network upper bound nor a restriction on other ways to collapse gates, including non-coordinate projections.

For the **particular integer register** of nonnegative weights one can see a sharper obstruction without any probability theorem. Avoiding all retained single units and all differences of two retained single units requires nonzero distinct squared weights. Hence the sum of the weights is at least $`m(m+1)/2`$, and some binary input needs that much register capacity. This last estimate assumes direct binary storage of that nonnegative sum. It does not apply to a general exposing quadratic.

## Scope of the finite-box comparison

The supervisor's separate [integer argument](../../reports/2026-12-29-192116-depth.md) uses $`\lceil\log_2(4nB+1)\rceil`$, an explicit radius and a $b+2$ bound for an affine envelope. Its mixed pullback must include the shifted integer tests at the stated enlarged radius. Our cover, edge-direction and per-level arguments above use exact faces and real support functions. Unit error or a box alone does not give the face identity for an approximate network. These additional assertions require separate review.
