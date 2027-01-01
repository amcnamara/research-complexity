# Separating the same vertices and faces in both directions

DUAL · [slack](../../../../../../OBLIGATIONS.md) · Fixed uncentered [SWITCH body](../om-switch-local/local.md), reversed pair slots and [direct mixture family](../../../../MODEL.md) with $`r\ge3`$. Use the [price checks](payment.md#1-price-and-controls) and [one-scale reduction](marked.md#1-the-face-of-correct-signs-is-detected-by-one-zero) at `f7c28147865415e9b3fa165e5c2cd4de1f065f66`. Retain its unsimplified comparison premise, $g$ maxima, $l$ polynomially many incoming scales and assignment of each marked vertex $z$ to one slot $`i(z)`$.

## 1. Three physical tests and a cube test

At each slot $i$ use just the following objects in $H$.

* $`Z_i`$ consists of the marked vertices assigned to $i$.
* The active faces are **all** $`H^w`$ where $w$ is an actual mixture with $`A_i(w)\gt0`$.

They are disjoint by [the scale identity](marked.md#1-the-face-of-correct-signs-is-detected-by-one-zero). Empty lists are harmless. Let $F$ be the bounded comparison flow lift with projection $`\pi:F\to H`$ described below. Write $`F_w=F\cap\pi^{-1}(H^w)`$.

**Equivalence.** The following conditions are equivalent at polynomial cost.

1. The full joint table on every word, mixture and vertex of $H$ has polynomial nonnegative rank at some real $`\gamma\ge1`$.
2. For each $i$ a polytope $`R_i\subseteq H`$ of polynomial lift size contains $`Z_i`$ and misses every active face.
3. For each $i$ a polytope $`Q_i\subseteq H`$ of polynomial lift size contains every active face and misses $`Z_i`$. Its one common lift admits an **affine choice of preimages of $`\pi(s)`$ over each entire $`F_w`$** for active $w$. The affine maps can differ from face to face.
4. Use instead branch probabilities in the $g$-cube. For each $i$ a polytope in the cube with a polynomial lift contains every active branch face with an affine choice of preimages there, and misses the **whole** branch face at every vertex of $`Z_i`$, including fractional choices on tied gates.

The orientation in 2 needs no affine requirement. In 3 the preimages may depend on the original flow $s$, even at a fixed physical point. For sufficiency one may even use any polynomial-size polytope projecting onto $H$ in place of $F$, charging its size. These are tests of the supplied body. They do not replace its negative vertices in the table.

**Comparison with SWITCH.** The [outer gate test](../om-switch-outer/gates.md#1-exact-cost-on-gate-choices) at `a08e058cc67c210a301fb87a89d3c42767aad8fc` keeps complete patterns for open winners and excludes partial faces for marked facet normals. Here active mixture **faces** are all retained, with a scale-dependent list of excluded vertices. The affine condition in 3–4 is part of the equivalence. A result giving only pointwise inclusion in this orientation would require an additional argument.

## 2. The orientation retaining the assigned vertices

Write $`b_*`$ for the minimum in condition 1 without any polynomial restriction. From an optimal contact cone as in [the contact criterion](contact.md#1-an-exact-contact-condition), adjoin the comparison epigraph to get a common lifted cone $P$ of cost $`b_*+2g`$. In the notation of [the shifted-scale proof](marked.md#1-the-face-of-correct-signs-is-detected-by-one-zero), one $`\epsilon\gt0`$ works for all $`z\in Z_i`$ and all $i$ in

```math
       t-z^\top y\ge\epsilon A_i\quad\text{throughout }P .
```

Use as $`R_i`$ all points of $H$ satisfying this inequality throughout $P$ in place of $z$. By cone duality their lift costs at most $`b_*+4g`$, using nonnegative multipliers on the inequalities of $P$ and original membership in $H$. Every active face is missed by evaluation at the true graph.

Conversely, for each nonempty $`Z_i`$ impose $`t-h_{R_i}(y)\ge\epsilon A_i`$ on the comparison epigraph. Its lift uses the supporting multipliers on a lift of $`R_i`$ and one bound. At the finitely many extreme actual rows of closed mixture cells, use the strict gap for active slots and zero allowance otherwise. Choose one sufficiently small $`\epsilon\gt0`$. All actual graph points are now admitted by interpolation. At contact with a winner in $`Z_i`$ the scale must vanish, and unmarked winners already have correct signs. This proves 2 equivalent to 1. It is also the strict sandwich interpretation of the [positive blocks](marked.md#2-strict-rank-on-genuine-positive-gap-blocks).

## 3. What must be forced at a tied gate

Write the epigraph inequalities after convex splitting as

```math
 r_{ab}(U)=u_a-L_{ab}(y,u_{\lt a})\ge0,\quad b=0,1,\quad
 U=(y,u),\qquad t=\sum_a u_a .
```

Here $`L_{ab}`$ is linear with nonnegative coefficients on the earlier $u$ variables. The true graph evaluates each maximum at equality. The [comparison lift identity](../om-switch-outer/gates.md#1-exact-cost-on-gate-choices) gives nonnegative branch flows $`s_{ab}`$ with

```math
 \begin{aligned}
  s_{a0}+s_{a1}&=1+\sum_{j\gt a,b} [u_a]L_{jb}\ s_{jb},\\[0pt]
  t-\pi(s)^\top y&=\sum_{a,b} s_{ab}r_{ab}(U).                       \qquad (1)
 \end{aligned}
```

Here $`[u_a]`$ denotes a coefficient. The flow equations specify $F$, with $`\pi(s)`$ the flow-weighted sum of coefficients on $y$. Every total is at least one and bounded by reverse induction. At a true graph point the optimizing face consists exactly of flows vanishing on all losing branches.

Let $`B_w`$ be the corresponding cube face of probabilities $`p_{a0}+p_{a1}=1`$ with zeros on losing branches. At a vertex $z$ use $`B_z^*`$ defined at a generic interior point of $`N_z`$, so it fixes exactly the gates with one strictly winning branch there. At all other gates the comparison ties identically on that cone by linearity and genericity. Every flow in $`\pi^{-1}(z)`$ vanishes on its strictly losing branches. Every choice of one winner per gate there represents $z$ after allocating all the flow on the choices, by strict exposure of the vertex.

A difficulty with retaining the positive faces is that forcing $`r_{ab}(U)=0`$ on the **strictly winning** branches at $z$ alone may still permit overestimates at a tied gate. Use the following extra linear inequalities once per gate. For gate $a$ give a fresh witness $`D_a`$ in the same linear space as $U$, with

```math
 \begin{aligned}
   |r_{jb}(D_a)|&\le r_{jb}(U) &&(j\lt a,\ b=0,1),\\[0pt]
   r_{a0}(U)+r_{a1}(U)&\le r_{a0}(D_a)-r_{a1}(D_a).                  \qquad (2)
 \end{aligned}
```

These are linear identities and bounds on auxiliary vectors. They add no prices. Every true graph point admits $`D_a=U`$ or $`-U`$ since at least one current slack is zero. The cost is $`2g^2-g`$ inequalities.

**Tie implication.** Suppose $U$ satisfies (2) and the epigraph inequalities, with zero slack at every strictly winning branch at $z$. Then both slacks vanish at every gate tied there. To see this, fix one winning branch per gate there. Induct over gates. At a tied gate $a$ all preceding selected slacks vanish at $U$ by induction, hence at $`D_a`$ too. These earlier equations express each earlier maximum variable linearly in the input. With this substitution the difference $`r_{a0}-r_{a1}`$ is linear in the input and zero on an open set by the identical tie. It is therefore zero at $`D_a`$. Now (2) kills both nonnegative slacks. This proves the implication. All selected slacks vanish, so the graph is true and $z$ wins by (1).

## 4. From arbitrary joint width to affine preimages

Use the same $P$ as in section 2 and impose (2). For slot $i$ take a separate copy and add $`A_i\ge1`$. Use a variable $s$ in $F$ for condition 3, or in the probability cube for condition 4. Couple them by

```math
                        r_{ab}(U)\le K s_{a,1-b}.                   \qquad (3)
```

Project to $`\pi(s)`$ or to the cube, respectively. The projections are bounded polyhedra. For an active face, take any one actual graph representative of that comparison face with positive $`A_i`$. Scale its lifted witness to make $`A_i=1`$. Every nonzero slack there is on a losing branch. The opposite branch then has mass at least one **throughout** the optimizing flow face, and exactly one throughout the probability face. One finite $K$ works over the finitely many active faces. If the same physical face occurs at different mixture points, its flow face is the same by (1). For a fixed active face the witness just chosen stays constant while $s$ varies. This supplies the required affine map, including all ties on the face.

At any preimage of an excluded $`z\in Z_i`$, or at any point of $`B_z^*`$, (3) forces zero slack at each branch strictly winning at $z$. The tie implication gives true contact with $z$. This contradicts $`A_i\ge1`$ by [the scale identity](marked.md#1-the-face-of-correct-signs-is-detected-by-one-zero). The charged cost per slot is at most $`b_*+2g+(2g^2-g)+1+4g`$. In particular the projection in condition 4 excludes every fractional completion on that negative face.

## 5. From affine preimages to a joint lift

Let the parameter polytope $D$ be $F$ with map $`\phi(s)=\pi(s)`$ in case 3, or the cube with the identity map in case 4. Use the following nonnegative gap on $D$ at fixed epigraph variables.

```math
  \Delta(U,s)=\begin{cases}t-y^\top\pi(s) &\text{in case 3},\\[0pt] \sum_{a,b} r_{ab}(U)s_{ab} &\text{in case 4}.\end{cases}                                                     \qquad (4)
```

On the true graph its zeros are exactly the corresponding optimizing face. In case 3 only the first formula is needed, so any polynomial-size polytope lift of $H$ with its own projection works, using its full preimage faces in the hypothesis.

Write all rows of the given lift in the form $`B_j q+C_j v\le b_j`$ for projected point $q$ and auxiliary $v$. Replace equations by pairs here. One can first remove extraneous equations by affine parametrization, retaining at most the ambient output dimension in additional equations by expressing the output coordinates as affine functions of the free parameters. This keeps the number of rows polynomial even with uncharged equations and arbitrarily many free variables.

Use the comparison epigraph and $`A_i\ge0`$. For each slot with exclusions give an affine function $`V_i(s)`$ with **variable coefficients**, constrained by

```math
    B_j\big(A_i\phi(s)\big)+C_j V_i(s)
          \le b_j A_i+K'\Delta(U,s)
      \quad\text{for every }s\in D\text{ and every row }j .           \qquad (5)
```

For fixed $`K'`$ the coefficients of this affine inequality in $s$ are linear functions of the lifted variables. Duality on the fixed bounded $D$ expresses validity by at most $`\mathrm{size}(D)+1`$ inequalities per row, with free equations for matching coefficients. This is the affine containment principle of [Sadraddini and Tedrake, Theorem 1](https://arxiv.org/pdf/1903.05214#page=4), used here with the extra allowance from (4). We do not assume affine selection from ordinary containment.

For an actual extreme row of a closed mixture cell with $`A_i\gt0`$ use the given affine selection over the optimizing parameter face, extend it affinely to the whole space and multiply by the scale. At $`A_i=0`$ take the zero function. All inequalities then hold at gap zero. At the other vertices of $D$ increase $`K'`$ to absorb any positive violations. There are finitely many parameter vertices, cell extremes, slots and inequalities, so one finite $`K'`$ suffices. Affinity in $s$ gives all $D$. Interpolation on the closed cells gives all actual rows, with no lower bound on the continuum of positive gaps.

At contact with a winner $`z\in Z_i`$, take a preimage of $z$ in case 3. In case 4 take a deterministic pattern from $`B_z^*`$. It represents $z$, so all its chosen slacks are zero by (1) and positivity of every gate total. In either case (4) is zero. If $`A_i\gt0`$, division of (5) by $`A_i`$ gives a preimage of the forbidden point, impossible. Thus the [contact condition](contact.md#1-an-exact-contact-condition) holds at every winner, including unmarked ones. The cost is polynomial, proving both converses.

## 6. Two adverse checks

**An overestimate at a tied gate.** In the direct $r=4$ control let $x,y$ be two disjoint pair frequencies. Take the three maxima

```math
          u=\max(0,x),\qquad v=\max(u,x),\qquad w=\max(v,y).
```

On $`x\gt y\gt0`$ the first and last gates have strict choices while the middle ties. At actual frequencies $`0\lt x\lt y`$ the epigraph choice $`u=x,\ v=w=y`$ respects the two strict choices, even though the old vertex loses. The middle witness in (2) would bound the positive sum of the two middle slacks by zero. [Exact tests](affine.py) find 330 such false contacts over $`y\gt x`$ and 66 genuine tested choices, plus 14,157 flow identities.

**A prescribed extension can lose affine selection.** The supplied [norm comparisons](https://hexagonmath.org/pdf/2612.00451v1#page=18) take a maximum of each input coordinate and its negative. At a pure mixture at least two zero pair entries give two tied comparisons in the first round. The first scale is positive, and their probabilities vary on a whole square inside the active cube face. To any lift containing this face append a variable $t'$ with

```math
           t'\ge0,\quad t'\ge x+y-1,\quad t'\le x,\quad t'\le y
```

for those two probabilities $x,y$. This does not change the projected set since $`t'=xy`$ always works. But at the four corners it forces the values $0,0,0,1$, contrary to the equal sums on opposite corners of every affine function. The grid check covers 289 square points. This applies even to a single active face used as its own polytope. In that restricted test it avoids all the corresponding forbidden faces by (1) and the zero-scale property. The same projection already has another lift admitting an affine choice. Thus failure of one prescribed lift does not rule out condition 4.

[Faces.lean](Faces.lean) checks inheritance of zeros, the tied implication given the linear identity on the earlier equalities, sign choice, convex interpolation, division at contact and the square obstruction. Its six reports used only `propext`, `Classical.choice` and `Quot.sound` at trust zero. The general geometric comparisons and cost counts are by hand. Besides the comparisons above, I checked the primary containment statement and sampled the graph under arXiv `1903.05214` and DOI `10.1109/CDC40024.2019.9029363`. The reference lists there were empty. The [source and index limitations](marked.md#verification-and-comparisons) apply. Priority and independent review remain open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers
python3 -B "$d/affine.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Faces.lean")
node graph/github_math.cjs "$d/affine.md"
```
