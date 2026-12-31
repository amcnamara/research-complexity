# One compulsory row per contact bit

**Supervisor adverse test · faces · candidate.** Start with any fixed pair satisfying both eligible face inclusions, at supplied costs $b,a$. On one prescribed list there is a common addition and a change of lifts of total cost $`O(b+a+D_n+d^2)`$ preserving those inclusions everywhere and preserving a full sum if given. In the projected test below **every** optimal dual and every pair of lifted endpoints give exactly the coordinate unit indexed by the single hit. Even choosing groups after seeing the probe has a sharp price. This signal disappears in another lift of the same full sum.

The [previous confinement](agreement-faces.md) used $`a+O(d^3)`$ potentially changing rows on the positive side and special favorable readings. Here both sides have at most $`1+2m`$ such rows each, $`m=d+\binom d2`$, with no dependence on either supplied size. The readings are different. The total lift cost still includes the supplied sizes.

## A common addition for all binary prices

Use [the first face](../tickets/uw-cones/cones.md#3-getting-a-full-identity-without-assuming-one-at-the-limit) at $u$ with $`d=n-2\lfloor\log_2 n\rfloor-1`$. Compose the projection with the invertible scaling multiplying the pair coordinates by $-2$, and call the resulting map $P$. Write

```math
 H=P(R^u)=K+J,\qquad J=P(Q^u),\qquad
 K=\mathrm{conv}(0,b_X:X\subseteq[d]),\quad
 b_X=(1,1_X,-2(1_X(i)1_X(j))_{i\lt j}).
```

Prices now have the form $`z_w=(-1,w)`$. For the binary vector $`w(A)`$ of incidences of singles and pairs of $A$, the score of $`b_X`$ is $`-(1-|A\cap X|)^2`$. Thus $H,J$ have equal supports at every such price. The first-face identity uses eligible perturbations and continuity only. No ambient equality at $u$ is imposed.

Let $`f(v)=h_H(z_v)`$ for $`v\in[0,1]^m`$. Choose $M$ larger than the largest absolute tail coordinate in $H$ and positive. The function $f$ is Lipschitz in the one-norm with constant strictly below $M$, by comparing at an optimizer. Choose $U$ above its maximum. Form the polytope

```math
 E=\{(t+M\sum_j v_j,2Mv):0\le v\le1,\ f(v)\le t\le U\}.
```

The epigraph uses $b$ nonnegative dual multipliers for the first positive lift, free equation multipliers and one inequality bounding the dual objective by $t$. This is ordinary LP duality with finite attained support. Hidden fibers need not be bounded. For a binary vector $w$ the score in $E$ is

```math
 M|w|-M\|w-v\|_1-t .
```

Here $`|w|`$ counts the nonzero tail coordinates. Its maximum is $`M|w|-f(w)`$, attained only at $`v=w,t=f(w)`$. This includes inconsistent binary pair patterns. Consequently $`H+E`$ has support $`M|w|`$ on the whole binary cube. The same upper bound holds for $`J+E`$ since $`J\subset H`$, with equality at all $`w(A)`$.

Take $Y$ the sum of intervals from zero to each of $`e_0,e_j,e_j+e_0`$ for the height axis once and each tail index $j$. Its support here is $`|w|`$. Pull $`E+Y`$ back by a [linear section](../tickets/uw-cones-boundary/boundary.md#3-which-costs-survive) of $P$ into $`\ker u`$. Include a centered basis box in $`\ker P\cap\ker u`$. Add this same body to both original bodies, preserving the promises by the face formula. The two enlarged first faces project to $`H+E+Y`$ and $`J+E+Y`$. Both lie in the following single outer description in projected coordinates $y$, with $`B=M+1`$.

```math
      s_0=y_0-\sum_j t_j\ge0,\qquad
      s_{j0}=t_j\ge0,\qquad s_{j1}=t_j-y_j+B\ge0.                       \qquad (1)
```

Indeed the binary inequalities $`z_w\cdot y\le B|w|`$ together say $`y_0\ge\sum_j\max(0,y_j-B)`$. All consistent prices attain equality on both bodies. The variable $t$ in (1) is fresh.

## Why no other split can change a payment

Use the [strict-witness argument](agreement-faces.md#which-rows-can-change) separately on each enlarged first face $F$. The section and the embedded intervals are fixed before measuring either side. For the inner polytope retain the entire original first face and all of the pulled-back $E$. Use zero in the kernel box. In $Y$ use coefficient zero on the height interval and coefficients $`((1+w_j)/2,w_j/2)`$ on the two intervals of index $j$, for fractional $`0\le w\le1`$. This inner polytope meets each consistent maximizing face. A relative facet normal there must annihilate the kernel box directions, hence factors through $P$. Write it as $`(\alpha,x)`$. Then $`\alpha\le0`$. At $`w_j=0`$ the first interval forces $`x_j=0`$, at one the second forces $`x_j=-\alpha`$, and at an interior fraction both are forced. A nonzero relative normal thus has $`\alpha\lt 0`$ and is a positive multiple of a binary price. On the negative side some binary bounds might be loose. To exclude those contacts, impose the following restrictions on the inner parameters of both sides from the outset.

```math
 \max(0,w_i+w_j-1)\le w_{ij}\le\min(w_i,w_j)
```

for singleton indices $i,j$. Then all binary patterns at contact are consistent, so equality holds as proved above. These extra bounds cost $`O(m)`$. The empty set is allowed. The box and $Y$ span the whole first hyperplane.

Expand $F$ by taking its convex hull with this restricted inner polytope plus a small relative cube. By compactness and finitely many facets the cube can preserve every facet missing the inner set. Intersect the expansion with (1) by output equations. It recovers exactly $F$ since all touching facets are enforced. At each tested price one optimizer is interior to the expansion. It has a preimage strict on every expansion inequality after universally tight rows are made equations. Indeed mix a strict average with a point just beyond that optimizer to restore its output. Thus every optimal dual vanishes on the expansion rows.

Restore each ambient body by taking the lifted convex hull of its recovered first face and its part at least one smallest positive vertex gap below $u$ optimum, omitting the latter if empty. On the first face the weights are fixed. Zero-weight recession choices of the other branch project to zero and can be attached to every optimizer. Their slacks are either identically zero there or have zero multiplier. This is the [same hull argument](agreement-faces.md#which-rows-can-change), costing a constant number of copies of the original lifts, $E$, and $`O(D_n+m)`$ interval and hull bounds. Both enlargements therefore respect the stated total cost.

On either restricted lift, the coefficients of (1) in **every** optimal certificate at $`z_w`$ for consistent $w$ are uniquely

```math
                       1,\qquad 1-w_j,\qquad w_j.                     \qquad (2)
```

To see this, set the outer hull weights to one and zero and the lower branch variables to zero. The dual slack identity holds modulo the equations, even on the equation space before imposing inequalities. The expansion output on that space fills the first hyperplane, hence $y$ ranges freely. The variables $`t_j`$ are independent. Comparing the coefficients of $`y_0,y_j,t_j`$ forces (2). The remaining constant is correct by equality of supports. This also explains why identifying the outer output did not create a hidden split.

The order $`\Theta(d^2)`$ for positions permitting weighted changes over arbitrary pairs of first-face points is sharp. The measured prices span $`m+1`$ dimensions by the empty set, singletons and doubletons. Their losses modulo constants on either full-dimensional projected body thus have rank $`m+1`$. Pull back to the lift and use the same slack functions for every price. At least this many nonconstant positions are needed even with one split per price. This count concerns all first-face points, a larger test than the crossing differences below.

## Exact test on crossings

Take a disjoint probe $`A,X`$ and any $C$ with $`|C\cap X|=1`$. Use any positive-rise subsegment of a projected positive crossing of direction $`b_X`$ in the face at $`z_{w(C)}`$. Such crossings exist by [boundary (3)](../tickets/uw-cones-boundary/boundary.md#1-exact-recovery), since the projected body is a sum with $K$. Take arbitrary lifted endpoints. At both, (2) for $C$ forces zero slack at $`s_0`$ and at each selected row. Writing differences from bottom to top,

```math
          \Delta t_j=w_j(C)\Delta y_j .
```

The row selected by $A$ at $j$ therefore pays $`(w_j(C)-w_j(A))\Delta y_j`$. Divide by the rise. Singles give precisely one unit at $`s_{i0}`$ for the unique $`i\in C\cap X`$. All pairs give zero since no pair in $X$ belongs to either $A$ or $C$. All other changes vanish. This includes fresh duals and preimages per hit. The signed and clipped answers coincide.

Even allowing a separate partition for each probe, with blocks of at most $s$ rows, the [class test](grouped-variation.md#measurements-and-claims) with $L$ classes of affine dimension at most $`h-1`$, shared coordinate envelope of sum below half per class, and fewer than $T$ deleted contacts passes **exactly when**

```math
                 (|X|-shL)_+\,2^{d-|X|}\lt T.                             \qquad (3)
```

Here the positive integers $s,h,L,T$ are fixed for the probe. Each pivot occurs $`2^{d-|X|}`$ times. A class can contain at most $h$ distinct grouped units. Indeed take one approximant per distinct unit and restrict to those coordinates. The columns differ from identity by column sums of absolute errors below half, so they are independent by the one-norm inequality. Their affine dimension is at least the count minus one. Each unit covers at most $s$ pivots. Conversely keep up to $`shL`$ pivots, grouping them in batches of at most $s$, and allocate at most $h$ batches per class. Delete all other pivots. This proves (3), even if the partition could vary by class.

For $`h=L=1`$, $`s=\lceil d/\lfloor\log_2 d\rfloor\rceil`$ and $`T=2^{\lfloor d/8\rfloor}`$, almost every uniform disjoint probe fails, since $`|X|`$ lies between $`d/4`$ and $`d/2`$ with exponentially high probability by binomial tails. Start with the word simplex and zero negative body. On **the identical padded full sum** use instead the direct product of the simplex and the additions. The [stationary unit segment](exact-variation.md#proof-on-the-true-sum) holds the entire added component fixed. At each hit choose one apex word and one fixed base completion of $X$. The simplex dual pays just the unit on that base word for every disjoint measurement, independent of $C$. Even singleton groups pass. Both presentations cost $`O(2^n+D_n+d^2)`$.

## Scope and evidence

Retire any charge for unavoidable local variation on a supplied presentation without controlling its persistence under redesign. The separate readings of [agreement](agreement.md) remain available on other presentations of a changed pair. Neither unrestricted minimum is decided. Reopen on a necessary lower bound for the **best** presentation after arbitrary replacements, or the earlier global agreement condition with an affordable redesign.

Compared main `8f125d4e2d92100ef1482b8d1a8a285f7bd304d7`. [Paired slack](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-slack/cone.md) uses a support epigraph and outer inequalities. [Hidden payments](../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-093827-hidden-payments.md) minimizes over completions. [CUT (21)](../../../../price-of-reuse/runs/reuse-dec31/tickets/pr-cut/reserve.md#sufficiency) supplies the strict witness. The binary support adjustment, simultaneous forced splits and exact deletion threshold here are supervisor deductions. Priority and independent review open.

[Exact replay](forced_contacts.py) checks 9,330 fractional and binary price comparisons, 7,107 hits, 131,835 disjoint payments and 55,137 deletion bounds. [Eight Lean lemmas](ForcedContacts.lean) cover scalar losses, strict selection, interval identities, coefficient determination and changes. Geometry, rank, counting and asymptotics are hand arguments.

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/reports
python3 -B "$d/forced_contacts.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/ForcedContacts.lean"
)
```
