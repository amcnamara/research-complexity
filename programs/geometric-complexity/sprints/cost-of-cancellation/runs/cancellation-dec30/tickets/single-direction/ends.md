# One unbounded direction costs at most two copies

**Author theorem for the slack obligation.** At one fixed size take any nonempty compact convex price set $W$ with a common winner in a polytope. Translate that winner to zero and work in $U=\mathrm{span}(W)$ by orthogonal projection. Write $C=\mathrm{conv}(X)$ for the resulting target with $X$ finite and $0\in X$, so $`h_C(w)=0`$ throughout $W$. For any compact polytope $A$ write $`h_A(w)=\max_{a\in A}w\cdot a`$.

A witness on $F\subseteq W$ consists of one nonempty polytope $Q$ and nonnegative vectors of length at most $r$ satisfying

```math
 f(w)\cdot g(x+z)=h_Q(w)-w\cdot(x+z)
 \qquad (w\in F,\ x\in X,\ z\in Q).                                   \qquad (1)
```

The same column serves every price, including prices where the translation loses. If several pairs give the same sum, any one column for that sum suffices. We may also include $x\in C$ by fixed convex combinations. Projection leaves all evaluations unchanged. For an input witness we can choose one preimage per projected sum. A witness in $U$ pulls back by using its addition in the original ambient space and its columns at the projected sums.

Suppose finite nonempty $`\eta_m`$-nets $`F_m\subseteq W`$, with $`\eta_m\to0`$, admit (1) at the same width $r$. Every choice can see the entire menu. Assume that along some subsequence there is a fixed finite $B$ and, for each $m$, an affine line at distance at most $B$ from **each point** of $`Q_m`$. The line may change with $m$. There is no axial length bound, bound on the negative lift, or relation between factor spaces.

**Then one witness on the whole of $W$ has width at most $2r+2$.** This includes a fixed axis with arbitrary transverse translations. For the [fractional box](../dense-mixtures/variation.md) take one split of sizes $t,p,q$ and independent edge weights in $[1-\delta,1+\delta]$, $0\lt\delta\lt1$. Each selector may split each weight in any nonnegative parts between the two ends. At penalty $P\gt pq(1+\delta)$ one active selector with empty payload is a common winner. Indeed at one active selector the ordinary loss sums the payments to selected ends of cut edges. Every other selector count loses strictly. Prices are a linear image of the compact convex weight and payment constraints with the penalty fixed. Thus the conclusion holds for **all** those fractional prices, in particular at the finite budget's contrast $\delta\le1/128$. With $n=t+p+q$ and $D=n(n+1)/2$ this meets the requested $O(r+D)$ with an absolute constant.

## Reduce the labels before taking limits

If $U=0$ take the zero addition and zero factors. Otherwise an ambient line projects to a line or a point, the latter contained in any line through it. Translate the projected additions so the axes go through zero. Translations cancel in (1). Choose unit axis vectors $`v_m\in U`$ tending along a subsequence to a unit $v\in U$. The perpendicular components of points relative to $`v_m`$ have norm at most $B$. We never replace $`v_m`$ by $v$ in this bound.

For each menu and each occurring support of a row vector choose one representative price and one maximizing translation there. Its column with $x=0$ vanishes in every coordinate of that support by nonnegativity. The same translation therefore maximizes at every price with that support. Keep the hull of the chosen points. All menu supports are unchanged and the columns restrict. This gives $`N=2^r`$ labels $`z_{mj}`$ after padding by repetitions, a direct version of the compression in [compactness (33)](../dense-mixtures/limits.md). Throughout, interpolate any list of labelled columns by choosing convex weights once per visible sum, independently of the price.

## Keep the labels at bounded depth from each end

For each sign $`\sigma\in\{+1,-1\}`$ choose an extreme label $`a_m^\sigma`$ maximizing $`\sigma v_m\cdot z_{mj}`$. Define

```math
 d_{mj}^\sigma=\sigma v_m\cdot(a_m^\sigma-z_{mj})\ge0 .
                                                                         \qquad (2)
```

Pass to one subsequence with the extreme indices fixed and each depth tending to a finite limit or to infinity. Let $`J_\sigma`$ consist of the finite-limit labels. It contains the chosen extreme. For $`j\in J_\sigma`$ the translated vectors $`q_{mj}^\sigma=z_{mj}-a_m^\sigma`$ are bounded since their transverse norms are at most $2B$. Take simultaneous limits $`q_j^\sigma`$ and put $`Q_\sigma=\mathrm{conv}\{q_j^\sigma:j\in J_\sigma\}`$.

Consider a price $w$ with $\sigma w\cdot v\gt0$ and any menu rows $`w_m\to w`$. A discarded label has

```math
 w_m\cdot(z_{mj}-a_m^\sigma)
 \le 2B\|w_m\|-(\sigma w_m\cdot v_m)d_{mj}^\sigma
 \longrightarrow -\infty .                                            \qquad (3)
```

Indeed the coefficient of the depth stays bounded below by a positive constant. With finitely many labels, eventually the support at $`w_m`$ is attained among the kept ones. No uniform assertion near the dividing hyperplane is needed.

For each sign separately restrict the columns to $X$ times $`J_\sigma`$. Normalize each coordinate to have maximum one over that finite list, rescaling rows inversely, or zero the row coordinate if unused. Extract **both** limiting column lists before choosing any price subsequences. Whenever a kept point maximizes, each normalized row entry is bounded by

```math
 \max_{w'\in W}\|w'\|
 \left(\max_{x\in X}\|x\|+2\sup_{m,j\in J_\sigma}\|q_{mj}^\sigma\|\right).
                                                                         \qquad (4)
```

For a used coordinate take a column with entry one and apply (1) and nonnegativity. Now approximate each strict-side $w$ by menu rows and take a convergent row subsequence, which may depend on $w$. The maximum over the kept finite list passes to the limit. Equation (1) follows for every kept label with the same limiting columns.

**Entire tied slice.** Whenever this strict side is nonempty, fix one price $u$ in it. Every $w\in W$ with $w\cdot v=0$ is the limit of $(1-s)w+su$ as $s\downarrow0$ through positive values. By (4) a subsequence of these strict-side rows converges. With the columns already fixed, continuity of the finite maximum gives all the same equations at $w$. This argument even allows discarded labels to win at every tied menu price. Interpolate on the hull. We have a witness at width $r$ on the closed side $`W_\sigma=\{w\in W:\sigma w\cdot v\ge0\}`$.

At least one strict side occurs since $v$ is a unit vector in the span. If only one occurs, its closure suffices at width $r$. If both occur, each spans $U$. For any $w\in W$ a short segment from a strict anchor towards $w$ stays strict, and the span of those two segment points contains $w$.

## Share one set of columns across the two sides

The two additions can have different supports even along the dividing hyperplane. We use an outer polytope on each side. For $\sigma$ take the projection onto $a\in U$ of

```math
 y\ge0,\qquad
 w\cdot a+f_\sigma(w)\cdot y=h_{Q_\sigma}(w)
 \quad(w\in W_\sigma).                                                  \qquad (5)
```

Only finitely many equations are needed, by a basis of the augmented rows. This projection contains $`C+Q_\sigma`$ by the column lifts, and its support on its own side equals $`h_{Q_\sigma}`$ since $0\in C$. To bound the projection choose a basis $`w_1,\ldots,w_d`$ of $U$ from this side. Add just one inequality,

```math
 \sum_i w_i\cdot a\ \ge\space
 \min_{b\in C+Q_\sigma}\sum_i w_i\cdot b .                              \qquad (6)
```

Each basis evaluation already has an upper bound by (5), so (6) bounds every evaluation from below too. The result $`T_\sigma`$ is a polytope, even if the fibers are unbounded. Containment and own-side support persist. This refines the box step in [the normal cone criterion (17)–(18)](../dense-mixtures/walls.md) here.

Use the following **single** addition and outer polytope, with Minkowski addition of sets.

```math
 Q=\mathrm{conv}\big((Q_++T_-)\cup(T_++Q_-)\big),\qquad
 T=T_++T_- .                                                            \qquad (7)
```

Adding $C$ to either branch gives a subset of $T$, so $C+Q\subseteq T$ by convexity. At every price, including those away from the test,

```math
 h_T-h_Q=\min\{h_{T_+}-h_{Q_+},\ h_{T_-}-h_{Q_-}\}.                    \qquad (8)
```

This follows by adding supports for sums and taking a maximum for a convex hull of a union. Both differences are nonnegative since $0\in C$. On either closed side its difference vanishes. **At a tie both branches attain the very same total support**, regardless of whether the two local supports agree.

Lift $T$ with the two lifts and a free sum equation. For each $b\in C+Q$ fix a single feasible lift in this product. Its vector of inequality slacks is the common column, even when decompositions of $b$ differ. For any tested $w$ the maximum of $w\cdot a$ over the lift is finite, attained and equals $`h_Q(w)`$. Linear programming duality gives nonnegative multipliers on the inequalities and free equation multipliers attaining exactly this value. Evaluating the dual gap on the fixed lift of $b$ gives (1) with no constant remainder. This charges $r+1$ inequalities per side once across **all** prices. No description of $Q$ is charged. There is no requirement that $T=C+Q$ or that supports match on other prices.

For a polytopal $W$ one can even make both factor maps continuous. Subdivide $W$ by the linearity regions of $`h_Q`$ and triangulate compatibly. Choose rows at the vertices and extend affinely on simplices, preserving (1) since its right side is affine there. Likewise triangulate $C+Q$ and interpolate fixed vertex columns. Shared vertex choices ensure consistency on boundaries. No simplex count enters the numerical width.
