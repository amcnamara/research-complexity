# A projected depth bound against an unrestricted positive lift

**Exact real-input review statement.** For integers $`n,B\ge1`$, let $`C_n`$ be the hull of the singles $`x_i`$ and unordered distinct products $`x_ix_j`$ of $n$ binary variables. Suppose nonempty real polytopes in that space satisfy $`C_n+Q=R`$. A finite acyclic network computes $`h_Q(w)=\max_{y\in Q} w\cdot y`$ on every real input. Allow arbitrary signed real affine combinations, constants, biases, nonempty finite maxima and arbitrary reuse. Let $d$ count the most maximum gates on any path, including paths from constants. Sum $`\binom{s}{2}`$ over physical maximum gates of arity $s$, counting all input slots, and assume the sum is at most $B$. Set

```math
\ell=\lceil\log_2(2nB+1)\rceil .
```

If $`n-d\ell\ge1`$, **every** polyhedral lift projecting onto $R$ with $b$ inequalities satisfies

```math
b\ge (3/2)^{n-d\ell}.
```

Equations are free. Lift dimensions and real coefficients are unrestricted, and the lift can be unbounded. Consequently polynomial $B$ and polynomial $b$ require $`d=\Omega(n/\log n)`$.

**Attribution.** The cancellation-boundary supervisor supplied the weighted-sum register, squared discrepancy, quadratic grid avoidance and removal of ties after projection, extending the FACE [directional restriction](directions.md) at `be060ebd61fe5310eb9156d82b0eb2715928a859`. The supervisor also identified the resulting depth scale and is treating finite boxes separately. This record applies that projected step to the negative support alone with an arbitrary positive lift, including the mixed-face specialization below. It is author evidence for fresh review.

## Proof

Write $`F_K(u)`$ for the entire maximizing face of $K$. For any linear projection $`\pi`$ and polytopes $A+S=T$, support additivity gives

```math
\pi F_A(u)+\pi F_S(u)=\pi F_T(u).
```

Indeed each individual deficit is nonnegative and their sum vanishes exactly when both vanish. Given a lift of $T$, impose the equation that its output scores $`h_T(u)`$, then compose its output map with $`\pi`$. This is a lift of the right side with no new inequalities. Only the projected set has to be bounded. Neither rationality nor an algorithm for finding the support value is assumed.

For a polytopal support, its one-sided derivative at $u$ along $`\pi^\top v`$ is

```math
\lim_{\lambda\downarrow0}
\frac{h_S(u+\lambda\pi^\top v)-h_S(u)}{\lambda}
=h_{\pi F_S(u)}(v).
```

For each fixed $v$, among finitely many vertex forms only maximizers at $u$ can win sufficiently close to it along this ray. Among these take the largest directional slope. The same argument inducts through any finite network in the statement. Each intermediate function along a fixed ray is affine for sufficiently small positive steps with intercept its value at the base. Affine gates take their linear combinations of derivatives, dropping biases. Maxima take maxima of derivatives over **all** winning inputs at the base. The winning subsets depend on $u$, not on $v$. Reuse each derivative gate everywhere the old gate was used. This does not increase the comparison budget or maximum depth. In particular differentiating at zero with identity projection first gives a homogeneous computation of the same support since $`h_S(\lambda v)=\lambda h_S(v)`$ for $`\lambda\ge0`$.

### One step

Suppose the current target is $`C_N`$ with $`N\le n`$, the current negative support has a homogeneous computation of positive maximum depth, and $`m=N-\ell\ge1`$. Keep the first $m$ bits $x$ and write the remaining bits as $`y_0,\ldots,y_{\ell-1}`$. Let $`\pi`$ select exactly the singles and pairs on $x$. For integer $`w\in\{0,\ldots,2B\}^m`$ take the linear score $`u(w)`$ on correlation coordinates obtained by expanding

```math
-\left(\sum_{i=1}^m w_i x_i-\sum_{j=0}^{\ell-1}2^j y_j\right)^2
```

and reducing every bit square to that bit. Its maximum is zero. Every binary $x$ extends by writing its sum in the register, since $`2Bm\le2Bn\le2^\ell-1`$. The zero generators project onto exactly all the correlation generators. Hence $`\pi F_{C_N}(u(w))=C_m`$ for **every** grid point. No affine inverse on the discarded coordinates is required.

At every maximum with no maximum ancestor the incoming functions are linear forms on the current coordinates. Include a difference $a$ of two input slopes at the same such gate precisely when $`\pi a\ne0`$. There are at most $B$ such comparisons across all these gates. For each the polynomial $`a\cdot u(w)`$ has homogeneous degree-two part

```math
-\sum_{i=1}^m a_i w_i^2 -2\sum_{1\le i\lt j\le m} a_{ij}w_iw_j .
```

All register contributions have degree at most one. The displayed monomials are distinct, so the polynomial is nonzero. Their product over the list is nonzero over the reals, of total degree at most $`2B`$ (empty product one). It cannot vanish on the entire grid with $`2B+1`$ distinct values per variable. This follows inductively from the univariate root bound by viewing the polynomial as a polynomial in the last variable, then applying induction to its coefficients. Choose one surviving grid point for the whole computation.

Differentiate at that normal along $`\pi^\top v`$. At each first maximum all winning slopes have **identical projections**. A difference visible after projection could not have tied. Hence every such gate reduces to one incoming linear form on the new inputs, even when multiple different old slopes tied. Deeper maxima keep the full tied set as above. All paths containing a maximum pass through a first maximum when extended back to an input or a constant. Keeping only winning wires and bypassing these first gates decreases maximum depth by at least one. No comparison is charged separately for different consumers. We have the projected common pair for $`C_m`$, a negative support with depth down by at least one, and a positive lift with at most the same $b$ inequalities.

### Iteration and the exact inequality count

Apply the step until the negative computation has depth zero, at most $d$ times. The size assumption ensures every required $m$ is positive. A homogeneous linear support determines a singleton, since the inequalities in opposite directions force every coordinate. Thus a translate of $`C_j`$, $`j\ge n-d\ell`$, has a lift with at most $b$ inequalities. This includes the case of initial depth zero.

For precision about unbounded lifts, here is the [Kaibel–Weltge Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) rectangle argument in this convention. Undo the translation in the output map, and choose one lift per binary generator $p(x)$. For nonempty $A$ use the support row with single coefficients one in $A$ and pair coefficients $-2$ inside $A$. Its maximum is one and its slack is $`(1-|A\cap x|)^2`$. Upstairs take the inequalities tight throughout the corresponding maximizing face. These cut out the face. Indeed take a relative interior point there. If another feasible point satisfies all its active inequalities at equality, one may step a small distance from the interior point away from that point while preserving feasibility, by the strict margins on the other finitely many inequalities. A strictly worse point would then improve the maximum.

For each lift inequality take the rectangle of rows where it is so tight and chosen columns where it is slack. Include the empty row in each rectangle. No lifted column can be tight on all inequalities, since a ray from such a point through any feasible point would stay feasible. A distinct output exists for $`j\ge1`$, contradicting boundedness of the output. Thus even the empty row is covered without an extra inequality. The rectangles cover all $`3^j`$ disjoint pairs and avoid singleton intersections. Each contains at most $`2^j`$ disjoint pairs by the counting lemma in that proof, also checked in [Buckets.lean](Buckets.lean) as `PortBuckets.rectangle`. This proves the claimed bound with equations free. Finally either $`d\ell\ge n`$, or $`d\ell\ge n-\log_{3/2} b`$. Polynomial budgets yield the depth consequence.

## Transfer and scope

For any common pair of the [mixed construction](paths.md) first take the stated exposing direction and projection. The derivative identity gives the required support of the projected negative face with no larger network budgets. The positive side uses one output equality. Thus the same bound applies to the original mixed positive lift, with $n$ counting **correlation inputs**, not mixed labels. At the quadratic label scale this gives $`\Omega(\sqrt m/\log m)`$ depth in the number $m$ of mixed labels for polynomial budgets.

The proof needs a single network for the negative support across real directions. It does not convert a small arbitrary LP for the negative side into a shallow network. It uses no assumption on the computational complexity of optimizing the positive lift. A finite input set alone does not justify derivatives. The exact statement makes no finite-box, approximation or unrestricted virtual lower-bound claim.

[Projected.lean](Projected.lean) checks the grid selection given the nonzero quadratic hypotheses and equality of projected winning slots given avoidance. Run the [Lean command](count.md#formal-boundary) with `Projected.lean`. All three printed theorems use only `propext`, `Classical.choice` and `Quot.sound`. The geometric and network arguments remain human proofs. Run `python3 -B projected.py` here to check small registers, 160 lists of comparisons, a failure on a smaller grid, a non-affine carry and a tied auxiliary segment collapsing only after projection.
