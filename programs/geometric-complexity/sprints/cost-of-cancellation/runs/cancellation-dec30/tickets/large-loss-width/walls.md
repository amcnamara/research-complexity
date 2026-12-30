# A large-loss blocker would itself give positive lifts

Write $`C_n`$ for the hull of $`p(x)=(x_i,x_ix_j)`$ over all $n$-bit words, taking each distinct pair once. In cut coordinates on $n+1$ labels, use $`z_{0i}=x_i`$ and $`z_{ij}=x_i+x_j-2x_{ij}`$ with $`x_{ij}`$ denoting the product coordinate. This is an invertible linear map. Let

```math
b_+(k)=\min_Y \mathrm{xc}(C_k+Y)
```

over arbitrary nonempty real polytopes $Y$. Count inequalities in one real polyhedral lift of the indicated sum. Equations are free and fibers may be unbounded. **There is no size bound on the remaining summand** $Y$. In particular a bound on $`b_+`$ need not bound the cost of two lifts together. This quantity is nondecreasing in $k$ by projecting onto any subset of labels.

## First test, zero correction

Fix a single addition $Z$ in the dictionary of $`C_n`$ and a lift of $Z$ with $b$ inequalities. After seeing it, take any chain of whole exposed faces and affine maps from $`C_n`$ onto $`C_m`$, acting on $Z$ by the same normals and linear parts. Let $Z'$ be the resulting image. For the moment there is no other summand or removal. Throughout $`4\le m\le n`$.

Let $`w(n,m)`$ be the minimum such $b$ for which **every** allowed image onto at least $m$ bits has full-dimensional $Z'$ in its terminal dictionary. Equivalently each such image has positive width in every direction, with no quantitative common lower bound required. Then

```math
b_+(n-m+1)\ \le\ w(n,m)\ \le\ b_+(n).                            \qquad (1)
```

Both inequalities still hold if positive width is replaced by width at least any prescribed $W\gt0$ on every Euclidean unit cut price. Also, suppose $Z'$ must have no point simultaneously within a fixed nonnegative deficit of the support on any two orthogonal unit cut prices. This implies the lower bound in (1), since a zero-width price is constant and we could take any optimizer of a perpendicular price. It suffices to test the fixed separation of a right angle.

The upper bound in (1) follows by taking $`Z=C_n+Y`$ attaining the minimum and scaling. At each exposure, additivity of the nonnegative support deficits gives the sum of the **whole** maximizing faces. At each projection translations can be reassigned. Thus the terminal addition contains a translate of the scaled terminal target. Every cut coordinate unit vector is half the sum of the cuts isolating its two endpoints minus the cut isolating their union. Using the zero cut, a price of width $d$ therefore has every entry of magnitude at most $3d/2$. Its Euclidean norm is at most $`3nd/2`$ since there are at most $n$ terminal bits by vertex count. Scaling by $2nW$ suffices.

## Why a padded edge tests the entire core fan

The following elementary form of the weak summand criterion will be useful. Take the full-dimensional cut polytope $P=C_k$ in its edge coordinates and any polytope $K$ in those coordinates. Either

1. $`K=\lambda P+Y`$ for some $`\lambda\gt0`$ and a polytope $Y$, or
2. there is a price exposing exactly an edge of $P$ and a point of $K$.

Indeed, on the relative interior of each edge normal cone of $P$, a generic price avoids the equalities of all pairs of vertices of $K$ whose difference is not parallel to that edge. If there is no second case, the maximizing face of $K$ there is a nonzero parallel segment. This includes the one-dimensional case with price zero. Take $`\lambda`$ to be the least ratio of segment length to target edge length among these finitely many possibilities. On a generic oriented affine line in price space, $`h_K-\lambda h_P`$ has nondecreasing slopes. A jump of $`h_P`$ occurs at one of these generic crossings and the simultaneous jump of $`h_K`$ is at least $`\lambda`$ times as large, by parallelism and the common crossing orientation. All other jumps are nonnegative. Such lines are dense, since one avoids tangencies, intersections of distinct comparison hyperplanes and lower-dimensional cones. By continuity the difference is convex. It is positively homogeneous and piecewise linear, hence the maximum of its finitely many linear pieces. Their gradients have convex hull $Y$ giving the first case. Conversely, a positive summand preserves every edge tie.

This uses the fan criterion of [Shephard as stated by Ardila, Castillo, Eur and Postnikov, v2, Theorem 2.4](https://arxiv.org/pdf/1904.11029v2#page=5). The argument above includes the scale. When $K$ has a rational lift of polynomial encoding length, the positive ratio can be chosen with polynomial bit length. Output vertices solve rational systems of polynomial bit size by taking a basic feasible preimage of a uniquely exposing objective in standard form. Free variables may be split. Cramer's rule then bounds their bit lengths independently of the objective. A cut edge changes some coordinate by one, so its ratio is just a nonzero absolute difference in that coordinate.

Set $k=n-m+1$. Project $Z$ onto the $k$-bit core and call that projection $K$. It inherits $b$ inequalities. Expose any core edge and pull the price back to the original space. **All** completions of both endpoints by the $m-1$ spare bits tie. Retaining one core bit on which the endpoints differ and all spare bits, including their pair products, gives precisely $`C_m`$. If $K$ exposed a point, that retained single would be constant on $Z'$. Thus the second case of the criterion is impossible. In fact if the prescribed width is $W$, each of the generic segment ratios is at least $W$ by testing that same coordinate, which is a cut edge to zero. Rescale the projected lift by $`1/\lambda`$ to obtain a positive lift for $`C_k+Y/\lambda`$. This proves the lower bound in (1). It only used principal selection after one price.

## Two actual prefix rows

The weaker two-row condition requires a different test. Suppose that on each allowed image with $m$ bits, **no two** distinct triples with one order per triple have a common exact negative optimizer. This is necessary for the sharp two-row obstruction of [the pinned blocker](../adaptive-triples/blocker.md) at `533cfc3f80189817932e08fedcceeac7f95e59f4`. Indeed with a common optimizer one can choose that very same point on every word and the conditional singleton average of the extra deficit is zero.

Put $`\ell=m-3`$, $`P=\ell^2+1`$, and set

```math
r=1+\lceil\log_2(4P)\rceil .
```

For every integer $k\ge1$,

```math
m+r+2rk\le n\quad\Longrightarrow\quad b\ge b_+(k).                 \qquad (2)
```

In particular $`m=\lceil n^{3/4}\rceil`$ permits $`k=\Omega(n/\log n)`$. We prove this by constructing a **single** admissible escape whenever $b\lt b_+(k)$.

### Freeze a bit of the addition while retaining both target values

Reserve $2r$ disjoint cores of $k$ bits each, $m$ terminal bits and $r$ auxiliary bits. On each fresh core in turn project the current negative face to that core. It still has a lift with $b$ inequalities because all preceding exposures add only optimum equations and we may ignore unused outputs. The first case of the criterion would contradict $b\lt b_+(k)$. Expose the edge from the second case in the current target using only that core's coordinates. All choices in earlier cores and on unused bits remain possible, since successive core scores involve disjoint bits. Select a distinguishing bit of this core. Its value on the target may be either zero or one, each fixing the entire core word uniquely. On the current negative face it is constant and remains so under every further restriction. Its constant need not be a bit.

This constructs $2r$ such bits, denoted $`z_{ib},z_{jb}`$ for $`0\le b\lt r`$. Surplus unused bits can be fixed to zero on the target. All exposures refer to the same original output space.

### Express a score difference using the frozen readings

For the $m$ retained labels take common selectors $s,t$, interchanged labels $i,j$, and remaining labels $`v_1,\ldots,v_{\ell-1}`$. Compare triples $`\{s,t,i\}`$ and $`\{s,t,j\}`$. Every selector orders the payload by the displayed $v$ list and then the interchanged payload label. As in the [center definition](../paired-slack/prefix.md) at `fe781bf8ad72686a1bca5cf448b479f877d7cfb8`, singles and internal pairs have prices $P,-2P$ on selectors and $1,2$ on payloads. The cross price at rank $a$ is $-(2a-1)$. The two raw scores on a binary word differ by

```math
(x_i-x_j)D(x),\qquad
D(x)=P-1-(2P-2\ell+1)(x_s+x_t)-\sum_{a=1}^{\ell-1}(2a+1)x_{v_a}. \qquad (3)
```

In fact the mutual $ij$ pair cancels, and the other two kinds of incident pair give the displayed coefficients. The affine integer $D(x)$ lies between $-4P$ and $P-1$, since the sum of the odd weights in (3) is $`\ell^2-1`$.

Use the $r$ auxiliary bits $`y_b`$ for the signed binary expansion $`D(x)=\sum_b d_b y_b`$, with $`d_b=2^b`$ for $b\lt r-1$ and $`d_{r-1}=-2^{r-1}`$. Impose this equality by maximizing the negative square of its discrepancy, replacing bit squares by singles. Simultaneously require

```math
z_{ib}=x_i y_b,\qquad z_{jb}=x_j y_b
```

by subtracting, for each equation $z=xy$, the nonnegative quadratic $`xy-2xz-2yz+3z`$. It vanishes exactly for that equation. These are linear prices up to constants in the source correlation coordinates. Every terminal binary word has a unique zero-penalty completion on this restricted face. Thus all $`2^m`$ completions tie, and principal selection gives exactly $`C_m`$.

Write $w,w'$ for the two prices, $`\pi`$ for this selection. On the target face the linear equality

```math
(w-w')\cdot\pi p=\sum_b d_b(z_{ib}-z_{jb})                         \qquad (4)
```

holds by (3). It is important that (4) alone would not constrain an arbitrary negative face. Take a further price in the orthogonal complement of the target face's direction space. Avoid every hyperplane of equality for current negative vertices whose difference lies outside that direction space. This finite avoidance retains the entire target face. All displacements of the remaining negative face lie in that direction space. They therefore satisfy the homogeneous version of (4), whose right side vanishes because the $z$ coordinates are frozen. Hence $w-w'$ is constant on $Z'$ and the two prices have the same whole maximizing face there.

Successive prices can be combined into one by sufficiently small positive lexicographic weights. Preserve the first strict comparison on every pair of vertices simultaneously for both original polytopes. No external choice of a winning target word is made. With one point of the common negative face serving all words, all extra deficits on the two rows vanish. If a positive lift is being tested, choose one preimage per translated word across both rows. The image has ambient dimension $`m(m+1)/2`$. Its negative dimension is at most one less, and the positive sum has full dimension. This proves (2).

## Two adverse geometries

**Dispersed copies.** Partition the $n+1$ physical cut labels into $m+1$ groups of sizes differing by at most one, with signs prescribing equality or opposition within a group. Penalize all disagreements with the prescribed relations. All $`2^m`$ consistent cut words survive, and selection of representatives gives the entire smaller cut hull up to switches. The direction space copies each logical edge to its cross block with the products of the endpoint signs and is zero internally. Choose an exposing perturbation within its annihilator avoiding every outside negative vertex difference as before. All negative displacements must be in that space. In particular if every group has at least two labels, this kills a coordinate box in cut units or any sum of terms whose edge directions individually have fewer nonzeros than the smallest cross block. Each edge of a surviving factor face is an edge of that factor. It would have to lie in the repeated direction space. The test says little about a general coupled lift. In contrast, (1) requires only one varying original edge with many free labels.

**A sparse face with a fractional image.** In (2) reserve just one additional bit $g$. Impose $`g\sum_a x_a=0`$ over the terminal singles by a further zero penalty. Now exactly $`2^m+1`$ words survive, as $g=1$ is also possible for the zero terminal word. Replace principal selection by $`\pi p+g c`$ for the average $c$ of the terminal binary generators. The exceptional word goes to an interior fractional point. This projection is not a coordinate selection even on the surviving words. Symmetry interchanging $i,j$ gives $`(w-w')\cdot c=0`$, so (4) and its negative consequence survive unchanged. For (1), with a spare bit and thus core size $n-m$, do the same on the retained bits, choosing $c$ to have the distinguishing single zero and to average all terminal words with that bit zero. A missing core edge still gives a zero-width price. Both versions preserve all ties. The generic perturbation is taken **after** imposing the last penalty.

## Cost conventions

All negative faces and core projections used here inherit the original $b$ inequalities. Pulling back prices through any affine map requires only its linear part. No positive cost is inferred by subtracting the lift size of one term from another. For rational input descriptions of polynomial length these arguments also yield polynomial-length existential lifts on the smaller core. Each missing edge can be witnessed by strict comparisons among original vertices, restricted to the currently surviving ones, with ties expressed by equations. The old vertices have polynomial bit length in the input size. Normalize the strict gaps to at least one and take a basic solution in split variables. Its bit bound depends on the ambient dimension and the row bit bound, even for an exponential list of comparisons. This applies afresh in the original coordinates for every later step, since the current vertices are a subset of the originals. The final lexicographic combination can use weights decreasing by a polynomial-bit factor at each of polynomially many stages. Together with the rational-scale argument above this separates bit existence from uniform generation. Searching for these exposures is not part of the theorem.

## Verification

With `D` set to the ticket directory from the repository root, run

```sh
python3 -B "$D/rows.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Rows.lean")
```

[rows.py](rows.py) passed all 8,176 words for $`4\le m\le12`$ on the prescribed orders, including signed digit recovery, the guarded count and zero difference at the averaged point. [Rows.lean](Rows.lean) checks the score factorization of the varying terms, co-optimization given transfer and frozen readings, and the scaled jump inequality. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound`. The face, fan and cost arguments are hand proofs.
