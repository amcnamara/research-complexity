# Many negative columns are necessary even at arbitrarily small relative error

**DUAL · [slack](../../../../../../OBLIGATIONS.md) · fixed-dictionary counterexample.** In the [mixture model](../../../../MODEL.md), deletion of **any one** of a prescribed set of columns can make the entire continuum factor through the very same dictionary. Every signed violation before deletion must use nearly half of those columns with each sign. The violating combination attains the *largest* possible normalized loss, which can be prescribed arbitrarily close to zero.

## Normalization

For a single nonnegative row $S$ and a fixed nonnegative dictionary $F$, consider the least $`\eta`$ for which one nonnegative combination $V$ of its rows satisfies

```math
                       |V-S|\le\eta S.                               \qquad (1)
```

This demands exact agreement at zeros. Equivalently it is the least $`\eta\ge0`$ such that every signed column vector $z$ with $`Fz\ge0`$ satisfies

```math
                  -S^\top z\le \eta S^\top |z|.                       \qquad (2)
```

Indeed (1) implies (2) by pairing and the triangle inequality. If (1) is infeasible, strictly separate the compact box $`[S-\eta S,S+\eta S]`$ from the closed finitely generated cone of payments. The separating functional $z$ is nonnegative on the cone, with strictly negative supremum on the box. The latter is $`S^\top z+\eta S^\top |z|`$. This proves equivalence, including zero columns. Feasibility holds at one and the inequalities in (2) are closed. Apply the same test separately at all mixtures for a uniform error with one dictionary. There is no probability or average error here.

## The example

Start with **any** successful input at cost $`a+b`$ as in the [tie example](tie.md) at `8fbb856bcd4eb2ca8f838a09d0065bd66b3b9340`. Use $`r\ge2`$, $`k=3r`$, $`d=\binom k2`$, and take a new tied simplex with $`m+1=d`$ vertices or cube with $`m+1=2^j`$, $`2\le j\lt d`$. Fix any real $`0\lt\theta\le1`$. There is a body of lift cost at most $`a+O(D)`$ and a dictionary of width at most $`b+2m+O(D)`$ such that

* Every violation of exactness needs at least $m$ **negative** and $`m+1`$ **positive** entries at specified distinct columns. A mass-one violation at a single mixture attains both numbers and passes every additional nonnegative translation-only factor.
* Deleting any of the $`2m+1`$ specified columns permits exact payment of every row using the restricted dictionary. Adding a single factor instead also permits exact payment without deletion.
* The best uniform relative error in (1), or equivalently (2), is exactly $`\theta/(2m-\theta)`$. Moreover each exact row admits nonnegative **underestimates** from the same dictionary which agree on any prescribed $`m-1`$ columns simultaneously. Those columns can vary with the row.
* The [dense mask requirement](support.md#both-support-requirements-can-be-tight-at-once) at `767ba38cd313e5210b24f398e47412b33a575a9d` is compatible with all these conclusions. The simplex gives this failure at total cost at most $`B(n)+O(D)`$ by choosing a minimizing input. For the cube, if $m$ dominates $`b+D`$, both signs together approach the full width plus one bound. For instance start with the point body, one factor per pure row, and use $`j=2k`$ at large $k$.

These conclusions concern **exactness of a particular dictionary**. In particular, a proof producing only a single negative column, even adaptively, cannot cover all failures near the unknown optimum. The example does not exclude exact redesign at the same order.

## Changed factors

Use the same body and local region as in [the tie proof](tie.md#one-region-with-a-cheap-residual). Index the new vertices by $`q_0,\ldots,q_m`$. On this block alone set

```math
     c_i=(x_*,q_i),\quad 0\le i\le m,\qquad
     w_i=(0,q_i),\quad 1\le i\le m,\qquad
     p=\sum_{i=0}^m 1_{c_i}.
```

Here the distinguished bits of $`x_*`$ are $`(0,1)`$ and its other bits vanish. It has constant target loss one. The word at $`w_i`$ always has zero loss. The readings of vertices within the new block are distinct, and the two types of columns are distinguished by their loss at the center. Thus no coincidence of these marked sum readings is needed.

Keep the old block unchanged. On the new block retain the residual $`R_y=G_y-p`$, the local expansion (1) of the tie proof, the constant and the lift slacks. In its external reserve (2) replace $`1_{x=0}/m`$ by $`\sum_{i=1}^m1_{w_i}/m`$. The resulting function stays nonnegative since the correction only decreases. Replace the earlier marked factors with the following $`2m`$ rows, extended by zero on the old block,

```math
        U_i=p+1_{w_i},\qquad L_i=p-\theta 1_{c_i},\qquad 1\le i\le m.
```

All are nonnegative. Outside the band use the mean of the $`U_i`$ with the changed reserve. Their extra term cancels exactly and all other payments from the tie proof are unchanged. This preserves every pure row, all losers and boundary ties. Inside the band the residual, the old block and all translation losses can already be paid. Only $p$ remains.

If $`w_i`$ or $`c_i`$ for $`i\gt0`$ is deleted, use $`U_i`$ or $`L_i`$ respectively. If $`c_0`$ is deleted, use $`\sum_i L_i/(m-\theta)`$. Each payment equals $p$ on all surviving columns. Appending $p$ also suffices everywhere. For an underestimate agreeing on $`m-1`$ requested columns, choose any $`L_i`$ whose exceptional column was not requested.

## The compulsory signs and sharp error

Let $`Fz\ge0`$ and $`S_y^\top z\lt0`$. The mixture lies in the band and the other terms have nonnegative pairing, so $`P=p^\top z\lt0`$. The marked factors give

```math
       z_{w_i}\ge-P\gt0,\qquad
       z_{c_i}\le P/\theta\lt0,\qquad
       z_{c_0}=P-\sum_{i=1}^m z_{c_i}\ge (1-m/\theta)P\gt0 .
```

Inside the band using the mean of the $`L_i`$ for $p$ gives a full payment $V$ between $`(1-\theta/m)S_y`$ and $`S_y`$ entrywise. Multiplying that payment by $`2m/(2m-\theta)`$ proves (1) at the claimed error. Exact payment outside suffices.

At the center all marked translations tie. Set $`u=1/(m+1)`$, $`e=u/(m-\theta)`$, and take only the masses

```math
            z_{w_i}=u+e,\qquad z_{c_i}=-e,\qquad z_{c_0}=u
            \qquad (1\le i\le m).
```

The translation marginal is uniform on the new vertices, so total mass is one and every translation-only row passes. The old block sees zero and the local residual factors vanish at these columns. The external reserve sees $`K-(u+e)\ge0`$ since $`K\ge2`$. Here $`P=u-me=-\theta e`$, the $`L_i`$ see zero and each $`U_i`$ sees $`u+(1-\theta)e\gt0`$. Thus **one** vector passes the entire dictionary. Its loss ratio is

```math
     \frac{-S_*^\top z}{S_*^\top |z|}
        =\frac{me-u}{me+u}=\frac{\theta}{2m-\theta}.
```

This proves sharpness even if the dual test is restricted to vectors with the center's fixed translation average. In the simplex case the optional $`p+1_{q=q_i}`$ rows from the tie proof can also be kept. Each sees $`u-\theta e\ge0`$ since $`m\ge2\theta`$. The same proof there forces a strictly interior barycenter for every mass-one witness of zero translation loss.

**Distinct word labels if desired.** One may distinguish the marked words within each type by different unused bits whenever $`m+1\le2^{n-k-2}`$. In particular this is possible in the simplex and the stated large cube example. Use $p$ on exactly the marked unit-loss columns and $`R_y(x,q)=G_y(x)-p(x,q)`$ on all new columns. The two residual expansions apply entrywise with coefficients common across columns, and the same $`O(D)`$ functions may now depend on both $x$ and $q$. The residual still vanishes identically at the marked columns, all of which have the same direct target profiles as before. This option does not assert distinct target profiles within one type.

## Evidence

[Balanced.lean](Balanced.lean) checks the direction from entrywise approximation to signed control, compulsory signs, rescaling, the equality case and the reserve deletion identity. Lean 4.19.0 with zero trust reports only `propext`, `Classical.choice` and `Quot.sound`. [balanced.py](balanced.py) uses the word profiles of [tie.py](tie.py), checks all changed payments and deletions at 44,544 column instances, and evaluates the signed masses for $`m=2,7,14,31`$ and $`\theta=1,1/3,10^{-9}`$. These local tests include layouts beyond the two physical examples. Strong separation, the continuum, distinct word variant and cost conclusions are hand arguments. No independent or priority verdict.

```sh
t=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual
python3 -B "$t/balanced.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Balanced.lean")
node graph/github_math.cjs "$t/balanced.md"
```
