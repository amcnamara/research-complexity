# A direct sum for one graph on one common score

**Candidate for signed.** A tuple of exposed supports can charge almost the sum of the dimensions of independent images, even if every observation mixes every image. The necessary test below uses *simultaneous* freedom in the exposed prices. Separate evaluations of the same graph at different prices do not pass this test by themselves.

## Model and statement

Write $`C_n`$ for the hull of the singles and distinct unordered pair products of $n$ bits, $`D_n=n(n+1)/2`$ and $`h_F`$ for support. On a fixed real score space consider $`k\ge1`$ scalar targets $`g_i(w)`$, all required on the **same input** $w$. The following sufficient hypothesis is on the targets. For arbitrarily large radii $R$, there is a common affine substitution

```math
 w=w_R+Jv,\qquad v\in(\mathbb R^{D_n})^k,\qquad
 g_i(w)=h_{C_n}(v_i)+\lambda_{i,R}(v)
 \quad(\|v\|_\infty\le R),
```

with fixed linear $J$ and affine $`\lambda_{i,R}`$. For instance, let the targets be supports of polytopes in one display. Expose subfaces of all of them by one common additional price. Suppose one joint affine map sends each subface onto $`C_n`$ in its own block and to constants in all other blocks. Take $J$ to be the transpose of its linear part. Multiply the additional price by a common sufficiently large scalar, using finiteness of the vertex sets and the strictly positive gaps off the subfaces. This works with varying completions, any ties within the fibers and translated images.

Use the model of [the one-image bound](../../reports/2026-12-30-022143-shared-inputs.md) at `1b3d79b998f6f41173a0327b469373a70cd88c23` with one joint observation.

* A fixed signed real affine and maximum graph prepares $`z(w)`$ including the raw prices and any intermediate values. Charge depth $a$ and comparison budget $`B_0`$. The unrestricted part sees just $`y=Hz(w)`$, with rank at most $h$. It may compute arbitrary functions of this whole vector with unrestricted precision, output count and sharing.
* For each $y$ and $i$ choose a signed graph $`f_{i,y}`$ of depth at most $d$ and budget $`B_1`$, and an optional envelope $`G_{i,y}`$ of affine functions, indexed by one polyhedron with at most $b$ inequalities and free equations. Slopes and intercepts depend affinely on its point. Require finite attainment on the inputs tested. For every real $w$ require $`|g_i(w)-G_{i,y}(z(w))+f_{i,y}(z(w))|\le1`$. The choice is fixed at equal $y$. No convexity of $f$ or separate accuracy is required. An ordinary signed output can use $`G=0`$.
* Count maxima on the longest path, even from constants, and $`\binom{s}{2}`$ per physical maximum of $s$ slots, including repetitions. Use $`B_0,B_1\ge1`$. A shared suffix with total budget $`B_1`$ qualifies since even the allowance per output suffices. The bound grants all affine wiring, coefficients, bypasses, fan-out, storage and envelope evaluation for free. There is no randomness.

Put $`\ell=\lceil\log_2(4nB_0+1)\rceil`$, $`r=n-a\ell\ge1`$, $`2\le t\le r+1`$, $`p=t-1`$ and $`j=p-d\lceil\log_2(4pB_1+1)\rceil`$. Then

```math
j\ge1,\quad b+2\lt(3/2)^j
\quad\Longrightarrow\quad
h\gt k\left(D_r-2048(r+1)t\lceil\log_2(8t)\rceil\right).
```

For polynomial budgets in $n$ and fixed outer depths take $t$ a sufficiently large multiple of $`\log(2n)`$. This gives $`h\ge k(D_n-O(n\log n\log\log n))`$ asymptotically. The finite bound can be vacuous.

## Simultaneous affine box

We adapt the [finite-box reduction](../../reports/2026-12-29-192116-depth.md) at `720ed8d2bb853df6ec8e6e18545bbf2205740073`. Each prefix step keeps the first $`s'=s-\ell`$ of the current $s$ bits **in each block**. Restrict the score to a multiple of the normal given by expanding

```math
 -\left(\sum_{\nu=1}^{s'} a_\nu x_\nu-
 \sum_{q=0}^{\ell-1}2^q e_q\right)^2
```

plus the retained score, using spare bits $`e_q`$ and independently chosen weights from $0$ to $`K-1=4B_0`$ in each block. Every retained assignment has a completion and the support in each block reduces exactly. The affine correction is simply restricted.

Given retained radius $`R'`$ use multiplier $`M=8k(n+1)^2R'`$. Consider a slot difference at a first maximum having largest absolute retained slope $`V\gt0`$ over all blocks. At the offset divide the difference by $M$. As a polynomial in the weights it has a quadratic coefficient of magnitude at least $`V/2`$ along a coordinate line or a two-coordinate diagonal **in one block**. Indeed a single of that magnitude suffices. Otherwise use both coordinates of a pair attaining $V$, whose contribution has magnitude $2V$. All other blocks contribute only to the intercept on this line. Three distinct grid points of absolute value at most $`V/8`$ on it would give a second divided difference of magnitude at most $`V/4`$, impossible. At most $`2K^{ks'-1}`$ parallel lines meet the grid. Thus the $`B_0`$ comparisons together exclude at most $`4B_0 K^{ks'-1}`$ points, fewer than the grid size. At a remaining point the strict margin exceeds $`MV/8`$, which dominates the perturbation $`kD_{s'}R'V`$. Invisible differences are constant. Persistent ties allow either slot for the value.

Precompute an earlier radius $`(1+16k(n+1)^2(nK)^2)R'`$ at each step by bounding coefficients of the square. Then choose the initial substitution at a sufficient radius. Contract all first maxima together, keeping all their outputs as affine forms. The depth of a surviving gate of previous positive height $l$ is at most $`l-1`$ by induction on heights, including paths skipping removed gates as in [the depth review](../check-depth/review.md) at `8cc0adacd0a635709d6830de6c9320275e05a665`. Extra steps can still restrict the inputs.

On an arbitrarily large product box of retained prices $u$ we have simultaneous targets $`h_{C_r}(u_i)`$ up to affine terms, $`z=c+Lu`$ and $`y=Hc+Au`$ where $`A=HL`$. The matrices form a finite menu since the retained selectors and $J$ are fixed and only winning slots vary. Intercepts need no bound.

## Charge the projected kernel

Put $`E=\mathbb R^{D_r}`$ and $`L_i=\mathrm{pr}_i\ker A\subseteq E`$. Other blocks can move to compensate. The codimension $`h_i=D_r-\dim L_i`$ counts the row combinations of $A$ **supported entirely** on block $i$. Simply projecting the row span onto each block would overcharge. For example $`2u_1-3u_2`$ has full projected row spans and allows every single-block movement with compensation.

```math
 \ker A\hookrightarrow\prod_i L_i
 \quad\Longrightarrow\quad
 \sum_i h_i\le\mathrm{rank}(A)\le h .
```

If the claimed bound fails, some $`W=L_i^\perp`$ has codimension at least $`2048(r+1)t\lceil\log_2(8t)\rceil`$. Apply the [signed block lemma](../face-transfer/rank.md#the-linear-algebra-needed) at `5165194a19e0aab44348d9392703b0d0cb44509c` to the quotient by $W$, carrying the subspace and the primal hull together under the invertible cut correspondence. It supplies a face $F$ of $`C_r`$ isomorphic to $`C_p`$ with directions transverse to $W$. Extend the linear inverse on those directions by zero on $W$ and then arbitrarily to a map $T$ on $E$. Thus $`TF=C_p+q`$ and $`T^\top x\in L_i`$. Take a linear section of $`\ker A\to L_i`$ to lift $`T^\top x`$ to $`Sx\in\ker A`$.

With $e$ an exposing normal of $F$ and $`\iota_i`$ the block injection, take

```math
 u=M'\iota_i e+Sx,\qquad
 h_{C_r}(u_i)=M'h_{C_r}(e)+q\cdot x+h_{C_p}(x).
```

One sufficiently large $`M'`$ works for every probe in the finite integer box of the unit-error theorem at $`p,d,B_1`$, by the finite gaps. No other output has to stay on any particular face. Bound the norms of the **whole lifted probes**, including the compensating coordinates. For each possible matrix choose these data first. Take the largest required radius over the finite menu and only then obtain the affine box and use its actual matrix. The entire probe set gives one $y$. Substitute the affine $z$ into its fixed suffix and envelope for output $i$ and subtract the affine correction from the envelope. The finite-box theorem forces $`b+2\ge(3/2)^j`$, a contradiction.

## What one graph pays

Split its maxima in topological order into prefix, middle and suffix with the stated outer depths. Include all prefix quantities needed in $z$. Replace a middle maximum by its first slot plus the maximum of zero and the other slot differences. By affine substitution each difference is a form in $z$, a constant and a linear combination of earlier such maximum values. Collect the rows on $z$ as $H$. Induction evaluates all middle residual maxima from $Hz$ alone. First-slot terms can bypass them into the suffix, including across reconvergence. Consequently $h$ can be taken at most $`\sum_{g\ \mathrm{middle}}(s_g-1)`$, charged once over the entire tuple. This is a bound on independent inputs and on that gate sum, with no peak memory claim. Affine substitution here is symbolic, with no bound on sparsity. The result permits joint redesign of both sides of the difference and does not add charges across graph invocations or overlapping intervals.

## Integral variant

For integer $`w_R,J`$ and rational prefix slopes and $H$, it suffices to require the error promise on all integer scores. Perform the prefix restrictions on real boxes of integer radii with integer offsets as above. The face normals from signed cut blocks can be integral, and the transverse extension and section can be rational by linear systems. For each menu entry clear denominators of $S$ by one positive integer $D$. Use $Du$ with $`M'`$ chosen integral, and divide the substituted approximation by $D$, scaling the envelope and network coefficients. Homogeneity of the support gives error at most $`1/D`$. Only the tested points need an accuracy promise.

For polynomially many blocks, polynomial total prefix and observation description in rational bits, polynomial budgets and fixed depths, these probes need polynomial bit length if $J$ has polynomial integer description and the initial offsets can be chosen with bit length polynomial in $n$ and $`\log(2R)`$. Indeed each affine slope is a sum over paths with a common denominator dividing the product of all physical wire denominators. A fixed slot choice leaves at most exponentially many paths in the wiring size. The cut maps, normals and inverse on a signed block face have polynomial bit entries by the binary descriptions. A constant number of stages of rational elimination, including bases, extensions and sections, preserves polynomial bit lengths by determinant expansion. Clearing polynomially many denominators does too. The finite terminal radius has polynomial bit length, and an integral normal has gap at least one, so one plus twice the sum of the absolute perturbation bounds suffices for $`M'`$. Taking maxima over the menu costs no further bits. The radii above preserve this bound. This is an existence bound on test precision. An unrestricted real linear form can distinguish all integer inputs by rational independence, so this variant requires care.

## Checks and premises

[Readers.lean](Readers.lean) checks the sum of codimensions and simultaneous linear compensation over a field. Lean 4.19 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports propext, Classical.choice and Quot.sound. [joint.py](joint.py) checks 230 rank instances and 15,625 exact coupled probes with a repeated slot and a rational observation. Neither verifies the asymptotic theorem. The simultaneous box, reduction and precision argument are hand proofs. The finite-box theorem and signed block lemma remain candidate dependencies.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/shared-readers
python3 -B "$d/joint.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Readers.lean"
)
```
