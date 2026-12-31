# Which directions stay blocked after repeated padding?

**NORMALIZE · structural lower bounds.** Use the notation, two budgets and functional $J$ of [the minimum argument](normalization.md) at `b1c9622dd37546b3a21435f5d6c463856e921cd1`. Assume $`V(n)\le s`$ and $`s+1\lt D^{3/2}`$ at a sufficiently large size. Under a hypothetical subcubic sequence we can use $s=V(n)$ throughout. This note rules out improving a normalized pair within the same budget by changing both scales, allowing arbitrary new lifts. It also gives the exact defect forced on **every** affordable joint factor after any number of positive paddings.

## 1. A line of possible supports

Take the minimum under the **separate** total cap $s$. Set $`a=\mathrm{xc}(Q)`$, $`b=\mathrm{xc}(R)`$. Let $c(t)$ be the minimum cost for the support $`h_Q+t h_C`$, with value infinity if this is not a polytope support. Translations have no effect. Then

```math
 c(0)=a,\qquad c(1)=b,\qquad
 c(u)+c(v)\le s\ \Longrightarrow\ |v-u|\le1.                                \qquad (7)
```

For $`v\gt u`$ the second body is the sum of the first and $(v-u)C$. Dividing both outputs by $v-u$ leaves costs unchanged and gives an admissible pair. Its primary objective is $J(Q)/(v-u)$ since $J(C)=0$. This is smaller for $`v-u\gt1`$ by (3), a contradiction. In particular $`c(u)\gt s-b`$ for every $`u\lt0`$ and $`c(v)\gt s-a`$ for every $`v\gt1`$. The statement applies even if the geometric difference is a weak summand. For the **joint** minimum the same argument applies if the joint width of the two levels is at most $s$. Scaling both blocks does not change that width. Separate presentations with combined cost at most $s$ also meet this latter hypothesis.

More generally, at either minimum suppose that after any operations and redesigns the negative support is

```math
                \alpha h_Q+\beta h_C+w\cdot x
```

at price $w$, with constants independent of $w$. The final positive support adds $`h_C`$. The corresponding original cap forces $`\alpha\ge1`$ by (2)–(3), even when $`\beta`$ is negative. At $`\alpha=1`$ the secondary width forces $`\beta\ge0`$. If there are several operations, these are the coefficients **after** composition. No intermediate cost can be credited back as a negative payment. The same test holds for uniformly converging bounded sequences of support functions with a fixed cap by the compactness argument. It assumes neither continuity of the factors nor a common list of vertices.

## 2. The positive obstruction survives every iteration

The [padding test](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `86e6345adaa72ef9607c703d3154ba84b74c1f48` after $j$ iterations gives $`Q_t=Q+tR`$, $`R_t=(1+t)R`$ with $`t=2^j-1`$. Use any real $`t\ge0`$ below. For the separate minimum the known cost account is at most $a+2b$ total, by using one product and scaling one output. Thus every repetition together stays within $2s$, possibly above $s$.

Removing $`\lambda Q_t`$ from both sides leaves positive support

```math
 h_C+(1-\lambda)h_{Q_t}=(1-\lambda)(1+t)h_Q+
                                  (1+t-\lambda t)h_C .                     \qquad (8)
```

For $`0\lt\lambda\lt1`$, divide by the coefficient of $`h_Q`$. The level is $`1+\lambda/((1-\lambda)(1+t))\gt1`$. By (7), **the positive body itself now costs more than $s-a$**, regardless of the redesign, the cost of the residual negative, or how small the removal was. At $`\lambda=1`$ this is ordinary $C$. Equivalently, at a total minimum $s=V(n)$ the cost strictly exceeds $b$ for every positive removal.

There is one signed comparison exposing this obstruction inside **each** positive factorization of width at most $s-a$ of the padded sum. Divide its output slacks by $1+t$ to get a factorization for $R$ with the same left factor. Use an independent negative lift of $Q$ costing $a$ and apply (4)–(5) of [the minimum argument](normalization.md#3-two-signed-lists-with-exact-price-balance). Some $f$ with $`U_R^\top f\ge0`$ has $`g_R(f)=0\lt g_Q(f)`$, where

```math
 g_X(f)=f^\top h_X-h_X(W^\top f).
```

Include the row set required there by taking the original support multipliers at any extra prices, or by combining incident facet rows. Now $`g_{R_t}(f)=0`$ and $`g_{Q_t}(f)=g_Q(f)\gt0`$. Thus the very same signed comparison is negative on the proposed remainder in (8) at any positive removal, by evaluating a maximizing column at $`W^\top f`$. It can depend on the chosen lift.

## 3. How much of the positive body can the joint factors remove?

Now begin at the **joint** minimum and take any factorization of the padded pair of width at most $s$, with left factor $U$. Such widths are available for every $t$. On the facet rows of $R$, take the matched vertex columns with original slacks $`S_i,T_i`$. The padded columns are $`S_i+tT_i,(1+t)T_i`$, so the original generators suffice. These lists generate the padded bodies, and additional price rows follow by combinations of incident normals. The two separate lifts still cost at most $2s$.

Use the same rows including those for (2) and all facets of $R$. Define

```math
 \theta(U)=\inf_{U^\top f\ge0,\ g_{R_t}(f)\gt0}
                    \frac{g_{Q_t}(f)}{g_{R_t}(f)} .
```

For **every** such replacement,

```math
                   0\le\theta(U)\le\frac{t}{1+t}.                          \qquad (9)
```

Equality on the right is attained by every left factor inherited from the unpadded pair. The upper bound alone does not guarantee that a fresh factor choice can reverse all the padding.

Here is why this infimum measures removal exactly for fractions $`0\le\lambda\lt1`$. The two gaps are nonnegative on $`U^\top f\ge0`$ since both full slack blocks factor. If $`\lambda\le\theta(U)`$, the function $`h=h_{Q_t}-\lambda h_{R_t}`$ on all prices is sublinear. Indeed for any prices $p,p'$ use nonnegative combinations of facet normals of $R$ incident at a maximizing vertex for each price separately. These combinations give the correct support values on both terms. Adding their coefficient lists gives an eligible $f$ with $`W^\top f=p+p'`$, so the gap inequality gives $`h(p)+h(p')\ge h(p+p')`$. Positive homogeneity is automatic. The piecewise linear function $h$ is therefore a polytope support. All of its slack columns belong to the cone of $U$ by separation, since the gap inequality now holds against every signed $f$ with $`U^\top f\ge0`$. Conversely this membership and the support identity force those inequalities by taking an optimizer at each $`W^\top f`$. The new positive term is $`(1-\lambda)R_t`$ and retains its factorization. The facet rows still suffice since this sum is a positive scaling of $R$.

If $`\theta(U)\gt t/(1+t)`$, including an empty infimum, a fraction strictly between that value and $`\min(1,\theta(U))`$ leaves a pair of joint width at most $s$ with coefficient $`(1-\lambda)(1+t)\lt1`$ on $`h_Q`$, impossible by Section 1. For an inherited factor the gaps satisfy $`g_{Q_t}=g_Q+t g_R`$ with $`g_Q\ge0`$ and $`g_{R_t}=(1+t)g_R`$. This proves equality. One can take an attaining comparison for any replacement. Subdivide the feasible cone of $f$ by the finitely many normal cones of $R$ containing $`W^\top f`$. On each subdivision both gaps are linear and nonnegative. A finite generating list there suffices by taking the least ratio on generators with positive denominator.

## 4. Decision boundary

These statements distinguish the two possible scalings. Undoing all positive padding returns to the old budget. Shrinking the **negative** body instead, even infinitesimally, forces the positive endpoint outside its old allowance. When $Q$ is a point the pair cannot meet the cap by (3). At a budget above the normalized one a replacement is a new possibility, with its actual cost. No bound uniform over larger caps is inferred. The [earlier dilation test](../../../../../recovering-unique-disjointness/runs/udisj-dec31/reports/2026-12-31-005113-dilation.md) at `7640c81f7cd1f9186b8feccc37c0f4814f85907b` expands columns **inside** a fixed positive body. This argument concerns changing its support while paying for every replacement.

The first open step is to force a cost of order $`D^{3/2}`$ for the endpoint obstructions themselves. The scalar argument does not do this. The claims above are hand proofs under the reviewed rank input of [Section 2](normalization.md#2-a-minimum-attained-without-a-diameter-bound).

[Removal.lean](Removal.lean) checks the scalar implication in (7), the strict sign for a tight comparison in (8), and the inherited ratio and maximality bounds in (9). The support and rank arguments are by hand. Lean 4.19.0 with the dependencies of [the first note](normalization.md) prints only `propext`, `Classical.choice` and `Quot.sound` for all four declarations.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-normalize
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Removal.lean")
node graph/github_math.cjs "$d/padding.md"
```
