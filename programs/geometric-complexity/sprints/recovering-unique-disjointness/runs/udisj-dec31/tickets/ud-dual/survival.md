# Retaining a Minkowski summand after all bounds tighten

[Optimized support test](dual.md) · DUAL · Author proof. This lemma supplies the motion used in the coordinate example. It concerns one deliberately chosen lift.

Let $P$ be a real polytope whose support is computed by $G$ binary maxima and homogeneous linear combinations with arbitrary signs and reuse. Fix $`0\lt d\le1/2`$. We build a polytope $H$ with $2G$ inequalities. Over an arbitrary base lift with visible output $x$ and affine $`0\le f(x)\le1`$, add $H$ using **two** copies of that system, scaled by $`f(x)`$ and $`1-f(x)`$. The added positive cost is $4G$. Any number of these additions can be made independently on the same base.

**Claim.** For any finite nonempty list of feasible lifted columns, tighten every inequality on the full list. If the range of $`f(x)`$ on the list is at least $2d$, then at **each selected column**, with its base point and one copy held fixed, the possible outputs of the other copy have $P$ as a Minkowski summand. The choice of which copy to vary can depend on the column. With a prior common exposed-face equation at price $u$, the corresponding summand is $`F_P(u)`$. Under a subsequent linear projection take the image of that summand. The range premise is on the actual lifted base points even when a projection has been taken.

## 1. The triangular representation

Following the [triangular construction and review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) and the [gate capacities in (10)](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/common-remainder/construction.md), at `a67ea3e85d1a3e60fcef65454731b4c9cf0ede79`, write the computation as

```math
 r_i(w)=\max\left(0,w\cdot v_i+\sum_{h\lt i}a_{hi}r_h(w)\right),
 \qquad h_P(w)=w\cdot v_0+\sum_i l_i r_i(w).
```

Indeed keep the second input of each maximum as a bypass and apply the positive part to the difference. For an intercept vector $b$ let $`K(b)`$ be the image under $`Vz=\sum_i v_i z_i`$ of

```math
 0\le z_i\le b_i+A_i z,\qquad A_i z=\sum_{j\gt i}a_{ij}z_j.                 \qquad (1)
```

Whenever each interval is nonempty for every feasible suffix, its support is

```math
 h_{K(b)}(w)=\sum_i b_i r_i(w).                                          \qquad (2)
```

The intervals successively bound all coordinates starting at the last. Eliminate them in **increasing** order in the objective. At step $i$ the coefficient of $`z_i`$ is the preactivation inside the positive part. Maximization gives $`(b_i+A_i z)r_i(w)`$ with the entire remaining suffix still available. This proves (2), including ties. If (2) applies for $b$ and $b-l$, equality of support functions gives

```math
 K(b)=P+\big(K(b-l)-v_0\big).                                            \qquad (3)
```

The second body in (3) is used only to prove containment of motions. No lift for it is attached to the witness.

## 2. Padding for simultaneous tightening

Work backwards, defining

```math
 B_i=\sum_{j\gt i}|a_{ij}|N_j,\qquad
 c_i=\frac{2B_i+|l_i|+1}{d},\qquad N_i=c_i+2B_i+|l_i|.                   \qquad (4)
```

On any later coordinates in $`[0,N_j]`$ one has $`|A_i z|\le B_i`$. Thus (1) with $b=c$ has every width positive and at most $`N_i`$ by reverse induction. Put $`H=K(c)`$. Scaling the intercepts to $`\alpha c`$ for $`0\le\alpha\le1`$ gives $`\alpha H`$ by homogeneity, including the all-zero system at scale zero. In either copy all coordinates of every feasible point are bounded above by $`N_i`$. At a fixed $x$, addition of the two images gives exactly $H$ by convexity. Replacing their two scales by $`1/2,1/2`$ gives a product lift with the same inequality count.

Fix a column. One copy has scale $t$ there at least $d$ above its own minimum $s$ on the list, since the two excesses sum to the range of $f$. Use this copy. Let $p,q$ be the coordinatewise minima of its lower and upper slacks, and let $y$ be its variable vector at any column of scale $s$. In particular

```math
 0\le p_i\le y_i,\qquad 0\le q_i\le s c_i+A_i y-y_i.
```

At the current column keep the base fixed. Translate the surviving variables by setting $`z'=z-p`$. The tightened constraints become (1) for $z'$ with intercepts

```math
 b_i=t c_i+A_i p-p_i-q_i .
```

The bounds at the low column imply

```math
 (t-s)c_i-B_i \ \le\ (t-s)c_i-A_i(y-p)+(y_i-p_i)
 \ \le\ b_i\ \le\ c_i+B_i .                                            \qquad (5)
```

Both $p$ and $y-p$ lie in the coordinate box used in (4). On any suffix in that box the widths for **both** $b$ and $b-l$ are at least $`d c_i-2B_i-|l_i|=1`$ and at most $`N_i`$. Reverse induction therefore proves the prerequisite of (2) for both intercepts. The copy at this fixed base has tightened image $`Vp+K(b)`$ and (3) proves the claim without any restriction on fresh duals. Neither columnwise dual choices nor a single dual shared across columns enter (5).

## 3. Exposure, projection and simultaneous use

For a prior common exposure at $u$, impose the one supporting equation on the total output. Every selected column maximizes the original total at $u$. Before tightening, the attainable outputs of this copy at the fixed base form $`tH`$, independently of the other copy. The selected contribution must therefore maximize $u$ on $`tH`$. Ignore just the face equation temporarily. Its tightened set $`Vp+K(b)`$ lies inside $`tH`$ and contains that contribution. Restoring the equation takes **exactly** its maximizing face at $u$. Faces add in (3) since the two deficits are nonnegative and can vanish together. The same reasoning works for any number of independent copies, keeping the other variables of the column fixed. Moving each chosen copy within its maximizing face simultaneously preserves the equation. A linear projection preserves all resulting sums.

In particular, if $P$ has a segment summand $`[v,v']`$ tied at $u$, the tightened image contains a translate of this whole segment **through the selected point**. Decompose that point in the sum, keep the other contributions and move the segment component. This is stronger than finding such a segment somewhere in the tightened body. Multiplying the two copies' output by $M\gt0$ multiplies this movement by $M$ without changing the count.

## 4. Formal boundary

[Reserve.lean](Reserve.lean) checks the shift of variables, the box bound, the post-tightening widths in (5) with either readout adjustment, endpoint realization, attainment and the support difference in `survives`. The hypotheses include the suffix dependence, the bounds in `Pad`, the two inequalities at the low column and a fixed-price balance identity. For the latter, setting $`u_i=w\cdot v_i+\sum_{h\lt i}a_{hi}r_h`$ gives

```math
 w\cdot Vz+\sum_i (A_i z)\max(0,u_i)=\sum_i z_i u_i
```

by exchanging the two finite sums. The file also checks the choice of copy and the scalar two-endpoint inequality. Lean 4.19.0 at trust zero with warnings fatal reports only `propext`, `Classical.choice` and `Quot.sound` for all ten printed declarations. The choice (4), gate compilation, identification by support functions, face and projection arguments, and the application to a particular family are hand proofs.

```sh
d=programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-dual
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Reserve.lean")
```
