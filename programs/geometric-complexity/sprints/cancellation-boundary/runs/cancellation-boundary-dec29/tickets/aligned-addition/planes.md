# Keeping an entire direction space after shallow terms are removed

RED · Structural lemma for [the dense row test](../../reports/2026-12-30-015116-rows.md) · [Lean](Aligned.lean) · [Replay](lines.py)

Write $`F_X(u)`$ for all maximizers and $`L(X)=\mathrm{span}(X-X)`$. Fix $`M=2^p`$ with $`p\ge1`$. Use the polygon

```math
H(g,h)=\mathrm{conv}\{ig+i^2h:0\le i\le M,\ i\in\mathbb Z\}.
```

**Residual claim.** Suppose a polytope $X$ has such a Minkowski summand, up to translation, for each independent pair from a list spanning $V$. Separate summand decompositions suffice. Let $A$ be any linear map with $`\dim AV\ge2`$. For **any** other nonempty polytope $Y$, allow a decomposition chosen after seeing the image

```math
AX+Y=R+\sum_{\nu=1}^t S_\nu.
```

Give the exact support of $`S_\nu`$ on all real prices a signed affine and maximum circuit with arbitrary biases and reuse. For that circuit let $`B_{\nu i}`$ sum $`\binom a2`$ over physical maxima of arity $a$ at height $i$ by longest maximum path. Even allow a free last maximum over $`J_\nu`$ outputs. Then

```math
\sum_{\nu=1}^t \left(J_\nu\prod_i(1+B_{\nu i})-1\right)\lt M/2 \quad\Longrightarrow\quad AV\subseteq L(R).
```

Each tested plane also has this property **individually** whenever its image has rank two. Polynomially many components of polynomial comparison size and fixed maximum depth satisfy the budget for $p=m$ and growing input size $m$. Exact removal here means a Minkowski decomposition. No promise that one can identify the components is needed.

## A line with prescribed slope

Select a surviving pair $G=Ag,H=Ah$. If the residual lacks some direction of this plane, take a functional $v$ vanishing on $L(R)$ with $`(a,b)=(vG,vH)\ne(0,0)`$. Choose an intercept whose two evaluations are $(sb,-sa)$ with $`s\in\{1,-1\}`$, possible by independence. On the price line with slope $v$ the polygon values are the upper envelope of

```math
i(sb+ta)+i^2(-sa+tb),\qquad i=0,\ldots,M.
```

Set $`d_j=a+(2j+1)b`$ for $`0\le j\lt M`$. At most one vanishes. Choose $s$ so that $`s d_j\gt0`$ at least $M/2$ times. For each such $j$ put

```math
t_j=\frac{s((2j+1)a-b)}{d_j}.
```

There $`B=-sa+t_j b=-s(a^2+b^2)/d_j\lt0`$ and $`sb+t_j a=-(2j+1)B`$. The score at $i$ minus that at $j$ is $B(i-j)(i-j-1)$. Thus the consecutive vertices $j,j+1$ tie at the top with distinct slopes. Their crossings have distinct parameters, since $B$ and the first evaluation determine $j$. Each break survives any convex addition by nonnegativity of the other slope jumps.

On this line $`h_R`$ is affine. Each removed support has at most $`J_\nu\prod_i(1+B_{\nu i})`$ affine intervals by [CANCEL's partition count](../deep-summand/depth.md#accounting-for-one-network) at `bb5e533ce46c6439ec5c783fd82d2e5d04d83891`. Indeed on any earlier interval each pair of affine slots can add at most one crossing. Identical slots require none. Refine all gates of a height together, then use the upper envelope of the final affine slots. The union of the removed break sets has too few points. This proves the claim on the plane. Every nonzero image of a listed direction has an independent partner when the image span has dimension at least two.

The same conclusion holds if the circuits approximate each removed support with any fixed finite uniform absolute error on **all real scores**. Evaluate at a positive multiple of the price, divide by that multiple and let it tend to infinity. Layer by layer this removes biases while retaining all ties and gives the exact homogeneous support. This step does not apply to a bounded box.


## Installing planes whose coordinates depend on the face

For three nonempty bounded lifted polytopes $`T_0,T_1,T_2`$ in the dictionary let $`C=M^2+M+1`$. Take $(x,y)$ in the polygon of $`(i,i^2)`$ and form the image

```math
(C-x-y)T_0+xT_1+yT_2.
```

Here take the union over that polygon. This is a single convex polytope. Use three copies of the lifts with constants scaled respectively by the three nonnegative weights. At zero weight boundedness forces the zero vector. At positive weight division recovers the original lift. This construction charges each copy, the polygon and a linear output sum. Vertices of the weight polygon suffice in the convex hull because the displayed expression with the three points fixed is affine in the weights.

When the three slices have equal support at $u$ and expose singletons $`z_0,z_1,z_2`$, the entire maximizing face of this term is

```math
Cz_0+H(z_1-z_0,z_2-z_0).
```

Every weight triple attains the same objective, and positive weights must use maximizers. Unequal support would spoil the equality. This is how we install many possible direction lists without enumerating every row embedding.

A restriction to a maximizing face preserves the interpretation of sums. Also, if a removed component has a cheap support circuit, its maximizing face does too. Differentiate along a positive ray from the given price, retaining all winning slots at each maximum and their directional derivatives. Physical comparisons and depth do not increase. Consequently the residual claim applies whether removal occurs before exposure or after exposure and readout. For removal before exposure it controls the **aligned face** of the remainder.

## Support and cost controls

The [folded polygon](../deep-summand/depth.md#a-folded-lift) realizes the weights with $2p+2$ inequalities. This is the dyadic case of [Bogomolov et al., Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3). Start $`x_0=y_0\in[0,1]`$. Each step takes $`0\le u\le1-x`$ and returns $(x/2+u,y/4+u)$. Its two endpoints on a normalized parabola sample at $t$ are samples at $t/2,1-t/2$. Convexity and affinity at those endpoints give the next normalized polygon. Scale finally by $`M,M^2`$. This takes $O(p)$ bounded-coefficient local wires plus $O(p)$-bit scalings. A coordinate projection leaving two independent directions is enough for the following test.

When the two directions are integer vectors with entries at most $`D_0`$ in absolute value, pick two coordinates giving a nonsingular two-by-two matrix $N$ with those columns. On these prices use $`\mathrm{sign}(\det N)\,\mathrm{adj}(N^\top)(6j,-3)^\top`$ for integers $`0\le j\le M`$. The radius is at most $`(6M+3)D_0`$. The contribution at index $i$ is $`3|\det N|(j^2-(i-j)^2)`$. Hence successive second differences of the support are at least six, including any convex addition. At absolute error at most one they are still strictly positive. Every open interval $(2i,2i+2)$ inside the probe range must contain a break. This gives at least $1+M/2$ pieces even on the integer test, by [CANCEL's curvature argument](../deep-summand/depth.md#accounting-for-one-network). This finite test prices the supplied support. The separate all-directions proof above is what forces each residual space.

[FACE's varying image construction](../vary-selector/windows.md) at `3f4cf0acfbd04c10782285618089db6f81e4c054` finds a surviving plane after a sequence ending in a large correlation image. Here the input is a specified family of simultaneous planes. The slope of the probe can be chosen **after** the residual space is known. No guarantee for general chains of repeated restrictions follows.

## Verification

[Aligned.lean](Aligned.lean) proves the sign count, crossing, distinctness and maximizing inequalities, for real slopes. Circuit counting, convexity, lift and geometric consequences are hand arguments. Lean 4.19.0 reports only standard axioms. [The exact checks](lines.py) cover 1,470 affine lines including all possible zero-gap indices through $p=6$, with 31,832 crossings counted over the lines, plus integer weights and curvature probes.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aligned-addition
python3 -B "$d/lines.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Aligned.lean")
```
