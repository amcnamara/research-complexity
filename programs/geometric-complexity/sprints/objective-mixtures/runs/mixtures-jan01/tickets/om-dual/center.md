# It suffices to test signed variations at the center of each winning face

**DUAL · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** In the [mixture model](../../../../MODEL.md) one can remove the numerical size of every translation loss from the obstruction, at most doubling the minimum total cost. Keep the entire physical body $Q$ and use **all** columns, including losing translations. The test retains the affine dependencies of the vertices, the incidences of their winning faces and the actual target losses. In particular it does not allow a separate signed witness for each factor.

## The test

Fix any nonempty real polytope $Q$ of lift cost $a$, with vertices $q$. Fix any nonnegative $b$-row dictionary $F$ on the columns $`(x,q)`$, with no prior factoring assumption. Write $`G_\lambda(x)=-u_\lambda(p(x))`$ for the target loss, constant across translations, and $`E_\lambda`$ for the entire winning face on $Q$. As in [the direct check](prefix.md#checking-the-model) at `bbfd4ed2fa631d030ac1e80fcbba52c364e445d3`, these losses are nonnegative, affine in the probability mixture and zero at the all-zero word.

Form just one subspace and record the inactive coordinates of each face,

```math
 \begin{aligned}
 H&=\{v:\ \sum_{x,q}v_{xq}=0,\quad \sum_{x,q}v_{xq}q=0\},\\[0pt]
 I(E)&=\{i:\ f_i(0,q)=0\ \text{for every vertex }q\text{ of }E\}.
 \end{aligned}
```

The obstruction is one mixture and one vector with

```math
        v\in H,\qquad (Fv)_{I(E_\lambda)}\ge0,\qquad
        G_\lambda^\top v\lt0 .                                       \qquad (1)
```

Let $`m(Q)`$ be the least $b$ admitting a dictionary with **no** (1). The following comparison holds with the same column indexing under scaling.

```math
 \begin{aligned}
   m(Q)&\le \mathrm{rank}_+(S_{\tau Q}) &&\text{for every }\tau\gt0,\\[0pt]
   \mathrm{rank}_+(S_{\tau Q})&\le m(Q)+a &&\text{for all sufficiently large }\tau,\\[0pt]
   M(n)&=\min_Q\{\mathrm{xc}(Q)+m(Q)\},\qquad M(n)\le B(n)\le 2M(n).
 \end{aligned}                                                       \qquad (2)
```

The reverse cost uses $F$ and one additional copy of the $a$ negative lift slacks. Neither the original scale nor the original dictionary alone is guaranteed to work. Positive scalar dilation preserves $`\mathrm{xc}(Q)`$. No uniformity or bit bound is used. A super-counting lower bound for $B$ therefore entails an equally strong order bound against this restricted type of vector. Conversely it suffices to force (1) at every affordable $`(Q,F)`$.

## Why one center and one scale suffice

For $`E=E_\lambda`$ let $`\eta_E`$ be uniform on the zero-word columns of its vertices, with zero weight elsewhere. These columns have zero total loss. The entries of $`F\eta_E`$ vanish exactly on $`I(E)`$. Given (1), for one sufficiently small $`\epsilon\gt0`$ the signed vector

```math
                       z=\eta_E+\epsilon v
```

has $`Fz\ge0`$ simultaneously. Every negative component of $`Fv`$ has a strictly positive reserve and the index set is finite. The mass of $z$ is one and its signed translation average equals the vertex centroid of $E$. Hence $`T_\lambda^\top z=0`$ since the translation loss is affine and vanishes on $E$. This remains true at **every** dilation under the vertex correspondence. Thus $`S_{\tau Q,\lambda}^\top z=\epsilon G_\lambda^\top v\lt0`$, proving the first bound. If pure rows factor at the chosen scale then the mixture requires positive subtraction, regardless of all signed kernel corrections.

Conversely any such mass-one witness at that centroid gives (1) by subtracting $`\eta_E`$. One can also fix any relative interior point of $E$ in advance, since it admits a representation positive on all vertices. Indeed extend the segment from the centroid a little beyond the point within the face, then mix the extension with the centroid. Even a witness with translation average in the **affine hull** of $E$ implies (1). Subtract a signed mass-one combination of the zero-word vertices representing that average. On $`I(E)`$ its entries are zero. This explains why an average in the full winning face is allowed while the translations in the signed perturbation need not themselves win.

## What absence of a vector buys

Fix a mixture. Absence of (1) is equivalent to

```math
   (F^\top c_\lambda)_{xq}=G_\lambda(x)+d_\lambda(q),
   \quad c_\lambda\ge0,\quad
   d_\lambda\ \text{affine on } Q,\quad d_\lambda|_{E_\lambda}=0 .
   \qquad (3)
```

Here the left side means the $`(x,q)`$ entry. To see necessity, restrict every factor row to a linear functional on $H$. If the restriction of $`G_\lambda`$ lies outside the cone of the rows indexed by $`I(E)`$, separation from a finitely generated closed cone in $`H^*`$ gives exactly (1). Otherwise choose nonnegative coefficients supported on that index set. The difference $`F^\top c_\lambda-G_\lambda`$ annihilates $H$. By the row space description of the annihilator of a kernel this difference is a constant plus a linear functional of $q$ alone. Evaluating at the zero word gives $`d_\lambda\ge0`$ on all vertices and zero on $E$. Conversely, (3) forces every used row to vanish at each zero-word vertex of $E$, by nonnegativity. Pairing with $`v\in H`$ proves absence of (1).

Now consider all vertices of the closed mixture cells where one particular vertex of $Q$ wins. Their union is finite. For these mixtures retain one choice in (3) per row. There is one finite $`\tau_0\ge1`$ such that for all $`\tau\ge\tau_0`$,

```math
                  r_\lambda(q)=\tau T_\lambda(q)-d_\lambda(q)\ge0
                  \quad\text{on }Q.
```

It suffices to dominate the finitely many ratios at vertices where $`T_\lambda(q)\gt0`$. At ties both terms vanish. Each residual is affine and attains zero on $E$. Choose one preimage per vertex in a minimum negative lift, with slack vector $`j(q)`$. By support duality for the affine residual there is $`w_\lambda\ge0`$ with $`r_\lambda(q)=w_\lambda^\top j(q)`$. This uses arbitrary free equations and does not require bounded fibers. With these same $a$ rows replicated over words, (3) plus the residual gives $`G_\lambda+\tau T_\lambda`$. The **entire** row is affine on each closed optimizer cell, so convex interpolation on cell vertices supplies all mixtures with the same $`b+a`$ functions. Exponentially many cell vertices are harmless here because the width counts only the common rows. This proves the second inequality in (2) and the total bound follows by minimizing. It also proves that testing (1) on just these cell vertices suffices, since their interpolated offsets still vanish at the winners of the interpolated price.

The affine correction in (3) is essential in this implication. Requiring $`\sum_x v_{xq}=0`$ separately at every vertex would allow an arbitrary function of the vertex as correction. A nonnegative residual on a vertex list alone does not supply the affine support certificate used here.

## Two structural consequences

**Changing the negative body.** Suppose $Q'$ has an affine map $A$ into $Q$ sending every mixture's entire winning face into the corresponding winning face of $Q$. Then $`m(Q')\le m(Q)`$. Indeed for each vertex $q'$ choose any one convex decomposition of $`Aq'`$ into old vertices and interpolate the dictionary using it at every word. Equation (3) carries over with $`d_\lambda\circ A`$. This conclusion needs neither injectivity nor matching loss magnitudes. In particular it applies anew after every redesign satisfying that map condition.

**Support upper bounds.** Whenever a centered vector exists, another with the same signed average uses at most $`b+2+\dim Q`$ columns. Express its joint image under the rows of $F$, mass, affine coordinates of $q$ on its hull, and the single loss $`G_\lambda`$ using a basis of the joint image columns. Negative coefficients are allowed. For a dictionary factoring all pure rows, *any* failed mixture has a possibly uncentered witness on at most $`b+1`$ columns. Preserve just $F$ and mass by this basis argument. Their values determine the loss pairing by (2) of [MODEL](../../../../MODEL.md). Neither bound controls how many different translations a witness must use from below.

## Scope and verification

The [earlier tangent calculation](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-exchange/contacts.md#proof-using-a-finite-common-padding) at `0d030bbbfef4b6dfd46ca5dd4773cbd84eed4177` also uses cone separation and a single large scale after finite tests. It treats signed combinations of price rows for another joint comparison. Here the common space is on **columns**, and affineness in their actual translations is what permits completion of every losing column with one paid negative lift. The [pair factorization theorem](https://arxiv.org/pdf/1204.0957v3#page=7) compares sandwich complexity and slack rank. The intermediate condition (3) allows independently varying affine corrections, vanishing at all winners. This uses no comparison of unrestricted objective families.

[Center.lean](Center.lean) proves the finite common step, the equivalence at a prescribed mean for arbitrary linear maps encoding the mass and moment, the simultaneous dilation estimate and the residual identity. Lean 4.19.0 at trust zero reported only `propext`, `Classical.choice` and `Quot.sound`. The geometric application, separation, annihilator, lift and count arguments are by hand. Independent review and priority are open. The unresolved question is whether every budget of order $`D\log D`$ admits (1) for all sufficiently large sizes, or any comparable cost suffices to avoid it.

```sh
t=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Center.lean")
node graph/github_math.cjs "$t/center.md"
```
