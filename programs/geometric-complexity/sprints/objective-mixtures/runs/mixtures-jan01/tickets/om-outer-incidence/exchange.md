# Full support while freezing the exterior pairs

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · strengthening of [the fixed-frequency restriction](interior.md).** The two restrictions in [sections 2–3](interior.md#2-the-smaller-family-inside-one-slice) can in fact be imposed **together**. Retain full-support laws, freeze all singletons and freeze every pair outside the chosen $`4r'+5`$ labels, in any neighborhood of the same center. The price is still at least $`B(n')`$. The new ingredient is a four-label exchange entering the relative interior of the **whole** pair polytope. It leaves the frozen readings unchanged.

## 1. An interior direction

Keep $`T,U,N`$, the four-type law $`\lambda_0`$ and its pair vector $`w_0`$. Let $`\mathcal W`$ be the mass-one polytope of actual pair readings. Choose two distinct labels $`a,c\in T`$ and two distinct fillers $`i,j\in N`$. Let $E$ be any further $`r-2`$ fillers. Using concatenation for adjoining labels, consider

```math
          \lambda_\eta=\lambda_0+
             \eta\big([Eij]+[Eac]-[Eic]-[Eaj]\big).                   \qquad (1)
```

For sufficiently small $`\eta\gt0`$ this is a law. Both masks with subtracted mass have positive weight in the first type. The change fixes every singleton and all but four pair entries. It adds $`\eta`$ on $ij,ac$ and subtracts it on $ic,aj$. Every designated matching loss becomes $`\eta`$, since the respective hit counts are zero, two, one and one.

**Claim.** The pair vector $`w_\eta`$ of (1) is in $`\mathrm{relint}(\mathcal W)`$. The displayed law itself can have many absent masks.

Consider the slack of any valid affine inequality of $`\mathcal W`$ tight at $`w_0`$, written as a quadratic $g$ on mask incidence vectors. It is nonnegative and vanishes on every mask in the four types. We show that unless it vanishes on *all* masks it must be positive at **every** filler-only mask.

First, the value on filler-only masks is constant. For any fixed pair of fillers $i,j$, the difference

```math
                  g(Eij)+g(Eac)-g(Eic)-g(Eaj)                         \qquad (2)
```

is independent of $E$ by cancellation of all quadratic and lower terms involving its labels. Only the first term can be nonzero, by the first two types. Hence every filler-only mask containing this pair has the same value. Consecutive single-label exchanges connect the filler-only masks, and each step retains at least two labels.

Suppose the constant is zero. Average $g$ over permutations within $T$ and within $N$, **keeping every endpoint of $U$ fixed**. The average is nonnegative. On the fixed-size layer write it as

```math
            P(s)+\sum_{u\in U}x_u L_u(s)+\sum_{u,v\in U,\ u\lt v}d_{uv}x_ux_v,
              \qquad s=|M\cap T|,\quad x_u=\mathbf1_{u\in M},        \qquad (3)
```

with $P$ of degree at most two and each $`L_u`$ affine. Indeed symmetric singletons and pairs reduce to counts, count products and binomial coefficients. Substitute $`|M\cap N|=r-s-\sum x_u`$ and reduce squares on bits.

* With no active endpoints the filler-only value and the first two types give $`P(0)=P(1)=P(2)=0`$, so $P$ vanishes.
* With one active endpoint $u$ the third type gives $`L_u(1)=0`$. Both $`L_u(0)`$ and $`L_u(2)`$ are nonnegative by actual masks with those counts. Affinity forces both zero.
* With two active endpoints the remaining coefficient $`d_{uv}`$ is nonnegative. Every two endpoints belong to a triple of the fourth type. The sum of the three coefficients there vanishes, so each is zero.

All these counts can be filled from $N$ for the stated sizes. The average is identically zero and $g$ is nonnegative, so $g$ itself is zero throughout. This proves the strict assertion. It applies to every proper facet slack tight at the center, including ones that are not direct word losses. The other finitely many facet slacks stay positive at small enough step. This proves the claim.

## 2. Consequences on the prescribed block

Take $a,c$ and two members $i,j$ of $H$ from [the chosen block](interior.md#2-the-smaller-family-inside-one-slice). A relative-interior point of $`\mathcal W`$ admits a full-support law. Mix in a sufficiently small weight of the uniform mask average and compensate by a point still in $`\mathcal W`$, using relative interior. Thus the full-support slice with every prescribed reading fixed is nonempty arbitrarily close to $`w_0`$.

For any mapped price $`L_\theta w'`$ strictly inside the specified radius, take positive blends toward a fixed such $`w_\eta`$ within that radius. These are actual full-support prices, with every required frozen coordinate. The designated loss for the smaller word $x$ at blend weight $t$ is

```math
                  (1-t)\theta (w')^\top a'_x+t\eta .                  \qquad (4)
```

For one successful body and fixed dictionary on the full-support slice, pass to $`t\downarrow0`$ by continuity of the deficits and closedness of the finitely generated column-factor cone. The [same transfer](interior.md#3-direct-price-on-full-support-laws) gives the lower bound. No dictionary or body is fixed across different radii. The first implication of [the one-center comparison](center.md) likewise applies to the full-support test here by density.

For [the local indicator version](interior.md#4-a-single-face-and-its-actual-marked-incidences), one can now take only the global winners also winning on relatively open patches in **this smaller slice** arbitrarily near $`w_0`$. The slice has full-support points in its relative interior by (1). Contracting its open patches toward the center by positive factors preserves full support. The same density argument covers the mapped prices, with ties allowed, so $`B(n')\le h_0+2p_0`$ still holds with this smaller list. All choices of one block suffice separately. No addition over blocks or positive lower bound on $t$ follows.

**Remaining condition.** The shared projection must cover the whole patch down to arbitrarily small positive losses. The uniform price above counting order is open. This argument uses the [same model and evidence pin](incidence.md#scope-and-comparison), with no external comparison premise, independent verdict or priority claim.

## Verification

[Exact checks](exchange.py) use $`8\le r\le40`$, two choices of the outside fillers per size, all singleton and 195,624 pair changes. They check coverage of 10,236 active pairs by the fourth type and, through $`m=10`$, 8,128 orientation hit lists. [Lean 4.19.0](Exchange.lean) checks the second difference cancellation, vanishing quadratic and affine terms, the triple implication and the strict step. All five axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The symmetrization on the layer, connectivity, choice of common step, neighborhood and price implications are hand arguments. See [the earlier checks and comparison](interior-checks.md) for the supported reweightings and scope.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence
python3 -B "$d/exchange.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Exchange.lean")
```
