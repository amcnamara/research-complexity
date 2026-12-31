# Strict at some price versus strict at one price

**ELIMINATE · author proof · [signed](../../../../../../OBLIGATIONS.md).** The [sprint](../../../../SPRINT.md) asks whether a large union inside a single normal cone pays for a large deletion in (4). For supplied circuits the implication fails even when **no simultaneous slot substitution preserving the entire function can fix any of the counted gates**. At a minimum the question remains open.

## The separation

Use $m=n+1$ labels with $`n\ge1`$. Write $u$ for all real single and pair prices on $`x\in\{0,1\}^n`$, $z$ for the last bit, and $`a,b`$ for the prices of $`z,zx_i`$. Put $`H=h_n`$ and $`g=G(n)`$. The exact target maximizes

```math
 u\cdot p_n(x)+z(a+b\cdot x).
```

All circuits are finite and acyclic with arbitrary signed real affine maps, bypasses, sharing, fan-out and depth. Count each physical binary maximum once, including minima by negation. On the entire real space any finite uniform absolute error disappears on dividing by a positive scale tending to infinity, evaluated at the scaled input. Gatewise this deletes biases. Thus minimum homogeneous exact circuits exist at the same cost. The construction below is homogeneous and exact without taking a limit.

Take the single face $z=0$. The relative interior $N$ of its normal cone is

```math
 u=0,\qquad t=a+\sum_i[b_i]_+\lt0,\qquad [w]_+=\max(w,0).
```

Indeed the scores at $z=0$ are all equal precisely for $u=0$, by the empty word, singletons and pairs. Then $t$ is the best score for $z=1$. The retained coordinates project the full face to $`C_n`$.

Let $B$ be any positive integer, $`r=\lceil g/B\rceil`$, $`\ell=\lceil\log_2(4r)\rceil`$, $`L=2^\ell`$. There is an exact graph with

```math
 M=2g+3m+3(L-1),\qquad
 \max_{q\in N}|I_q|\le 2m+1+B+3\ell.                         \qquad (5)
```

Here $`I_q`$ counts **every** actual nonzero gap. Among the $M$ gates there are two disjoint copies of $g$ distinguished maxima each, with all the following properties.

1. Each distinguished gap is strictly positive on a relatively open part of $N$ and strictly negative on another. At most $B$ distinguished gaps are strict together. With $B=1$ even their nonzero sets are pairwise disjoint.
2. No simultaneous fixing of slots anywhere, including at the final maximum and in auxiliary comparisons, that preserves the scalar on all prices can fix even one distinguished gate. A fix replaces a maximum by one specified input at all its uses. Auxiliary gates themselves need not be indispensable.
3. With the auxiliary gates and final maximum left alone, even agreement on ambient neighborhoods of **two specified prices in $N$** forbids any nonempty simultaneous fixing among distinguished gates.

Use $B=m$. The elementary $`g\le 2^n-1`$ by the number of linear forms gives $`\ell\le m+1`$. The [reviewed lower bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) gives $`g=\Omega(m^2\log m)`$ asymptotically. Thus $`M=(2+o(1))g`$, within a factor $`2+o(1)`$ of the minimum at $m$ since $`G(m)\ge g`$ by restriction. Both sign unions contain at least $`(1-o(1))M`$ indispensable gates. Yet the strict fraction is $`O(m/M)=O(1/(m\log m))`$ **throughout** $N$. The order $m$ is best possible for the maximum count. The raw gap rows on this $m$-dimensional normal space have rank $m$ by full dimensionality of $`C_m`$ and the linear output on their kernel. Each first rank increase stays nonzero as a row after any earlier choices, so generic prices attain at least $m$. Finitely many proper exceptional hyperplanes also leave the open witnesses in part 1 available for the generic test of (4).

## A clipped comparison with two necessary branches

Fix two physical copies $`A_0,A_1`$ of a minimum homogeneous graph for $H$. In $u+w$ with $w$ a vector on $n$ singles, change just the singles. First use

```math
\begin{aligned}
 p_i&=[b_i]_+,\quad n_i=p_i-b_i,\quad t=a+\sum_i p_i,\quad d=[t]_+,\\[0pt]
 c_i^+&=\min(p_i,2d),\qquad c_i^-=\min(n_i,2d),\\[0pt]
 F&=\max\Big(A_0(u),\ d-\sum_i c_i^+ + A_1(u+c^+-c^-)\Big).      \qquad (6)
\end{aligned}
```

For a fixed word $x$ the bonus after optimizing $z$ is $`[t-\sum_i P_i]_+`$, with $`P_i=p_i`$ for $`x_i=0`$ and $`P_i=n_i`$ for $`x_i=1`$. Formula (6) gives $`[d-\sum_i\min(P_i,2d)]_+`$. If $`t\le0`$ both vanish. Otherwise a clipped penalty alone kills the bonus, and without clipping the expressions agree. Taking the maximum over $x$ proves exactness. When $`t\lt0`$ both branches equal $`H(u)`$ for all $u$.

**Claim about (6).** Any globally correct simultaneous slot fixing retains the final maximum and all $2g$ distinguished gates.

First set $u=b=0$ and $a=1$. The first branch is zero after any fixes. The value must be one, so the second branch supplies the answer alone on a neighborhood, or has been selected permanently. Differentiate there at this price in all retained directions. The target derivative is $H$ since $z=1$ wins with every $x$ tied. The auxiliaries depend only on $`a,b`$. Thus the derivative costs at most the number of unfixed gates of $`A_1`$, sharing each tied maximum and passing the chosen derivative at every strict one. By minimality none in $`A_1`$ was fixed. In particular its unmodified scalar is $H$.

Write $`t'=a+\sum_i p_i'`$ after the first fixes. Here $`p_i'`$ is $`p_i`$, zero or $`b_i`$. On **every** open interval of $a$ at fixed $b$ with the true $`t\gt0`$, the modified $d$ must equal $`t'`$. Otherwise it is zero on a nonempty subinterval by the three possible choices and continuity. With $u=0$ the answer would then be constant there since $a$ enters only through $d$. The required value is $t$, of slope one.

On that interval the second branch has no constant subinterval, for any fixed $u$. Refine into linear pieces by the clipped comparisons and a maximizing word of $H$. For each bit the selected penalty after fixes is either independent of $a$ or $`2t'`$. Consequently the branch slope is $1-2j$ where $j$ is the number of selected moving caps. This is never zero. This argument uses a **single word** on each open subinterval. It works through ties since only finitely many affine pieces occur.

For every $u$ exposing a unique $x$, choose $b$ with $`b\cdot x\lt\sum_i p_i`$, for instance by favoring the opposite first bit. At $`a=-\sum_i p_i`$ each word with $z=1$ strictly loses to $`(x,0)`$, by the strict penalty for $x$ and the smaller $u$-score for every other word. This persists on a nonempty interval immediately to the right, where $`t\gt0`$. There the answer must be constant at $`H(u)`$. The second branch cannot supply it throughout. Hence the final maximum remains, and the first branch must return $`H(u)`$. Such $u$ are dense. Continuity and minimality prohibit fixing any gate of $`A_0`$. This proves the claim.

## Making the strict sets disjoint

All auxiliary operations below depend only on $`a,b`$. Set $v=d-t$ and start with

```math
 R=\min(v,p_1),\qquad S=v-R.
```

These coordinates are nonnegative and vanish for $`t\ge0`$. Every pair $`R,S\gt0`$ occurs on $N$ by setting $`b_1=R`$, other $`b_i=0`$ and $a=-2R-S$.

Use a complete binary tree of depth $`\ell`$. At a node with nonnegative pair $`(R,S)`$ compute $`J=[R-S]_+`$ and $`K=J-(R-S)`$. For $`(V,W)=(J,S)`$ and $`(K,R)`$ send to the respective child the pair

```math
 (\min(V,W), V-\min(V,W)).
```

This costs three maxima. At most one child receives positive total mass, and a zero pair has all three comparisons tied. Every leaf can receive positive mass. To prescribe $`(x,y)`$ with $`x,y\gt0`$ at one child, use $`(2x+y,x)`$ at its parent for the first child and the swapped pair for the second. Recurse backwards. At most $`3\ell`$ tree gates are strict simultaneously, even on boundaries.

In each copy partition its gates into $r$ groups of size at most $B$. Assign two distinct leaves per group, using separate leaves across both copies. For gate $i$ call its two leaf masses $`P_i^+,P_i^-`$, shared with its group. For copy $j$ let $`W_j`$ sum its assigned masses **once per leaf**. At most one assigned mass is positive.

Normalize each copy to gates $`y_i=[g_i]_+`$ with $`g_i`$ linear in its input and earlier $y$ values, and a linear output. This preserves the physical comparisons and their slots. At a common positive scale $`\eta`$ change the returned signal at every gate to

```math
 y_i=[g_i+\eta(P_i^+-P_i^-)]_+-\eta P_i^+.                       \qquad (7)
```

Use these signals at all later occurrences, then subtract $`C\eta W_j`$ from that branch's scalar before the final maximum. The terms outside the positive part are free linear operations. Fix $C$ larger than the Lipschitz bound on the change of either scalar per unit of $`\eta W_j`$. Such a finite bound follows by induction using absolute linear coefficients and the unit Lipschitz constant of the positive part. Take the bound also over every fixing internal to the copies, comparing each fixed graph to **itself** at zero shift. The affine slots are Lipschitz as well and the list is finite.

When a mass is positive we have $`t\lt0`$. Before (7) both original branches equal $`H(u)`$. The affected branch now strictly loses to the untouched one. Else there is no change. This proves all-price equality. On $N$ both copies receive zero input. Their corrected internal readings remain zero by induction, because at most one of $`P_i^+,P_i^-`$ is positive. The actual gap is exactly $`\eta(P_i^+-P_i^-)`$ there. This gives part 1. In (6) the $n$ first comparisons, $2n$ caps, threshold and final maximum together with the seed minimum cost $3m$. For each $i$ at most one cap is strict on $N$, giving (5) after adding the tree and the two copies.

**Persistence of the claim.** Treat (7) and the scalar corrections as the only uses of $`\eta`$. At zero scale even arbitrary fixes in the tree and seed have no effect. For each simultaneous fixing touching a distinguished gate or the final maximum, the claim about (6) gives one actual input of failure at zero scale. At that input failure persists for all sufficiently small positive scales by continuity. Finitely many patterns give one choice of $`\eta`$ for all. This proves part 2 without any coefficient precision assumption.

Choose one positive leaf witness in each copy. At either price, even after any internal fixes, the affected branch strictly loses. Indeed both unshifted fixed branches are zero at that price by homogeneity, and $C$ covers the fixed graphs. The winning branch is unshifted on a neighborhood since the other mass stays positive. Agreement there gives the entire derivative $H$ in the retained variables using only its unfixed gates. The two prices force both copies by minimality, proving part 3. This is a test of a **single proposed global fixing** at two prices. It adds no deletions from different descendants.

## What this does and does not retire

With $k=1$, the strict count in (5) for $B=m$ is $`o(M/m)`$. The right side of [test (2)](../../../../SPRINT.md#the-test-at-a-hard-length) is asymptotic to $`A/m`$ as a fraction for every fixed power $`A\ge4`$, to $`3/m`$ for cubic and near cubic, and to $`2/m`$ for the displayed first diverging gain. Even a fixed positive fraction of the union cannot be realized at one price. The counterexample concerns this cone, even allowing either strict sign, all orderings of tied choices, the full target and the stated slot tests.

**Actual child and limitation.** At a positive assigned leaf the true derivative selects the unaffected copy and needs just $g$ maxima for **all** retained directions. All controls are independent of $u$, and the unaffected copy at zero has derivative $H$. Discarding unreachable gates therefore saves $M-g$ with no replacement. This is a large valid saving on the supplied graph. Also one can remove the entire auxiliary construction by returning to the plain two conditional branches of the target, using $2g+1$ maxima. Slot tests do not imply global minimality. Neither a record minimum nor every other admissible normal cone is covered. No loss bound for arbitrary lifts follows.

## Replay

[Cone.lean](Cone.lean) checks the finite penalty identity, the two-sample implication excluding a flat piece with the stated increments, the zero sibling and inverse routing formulas, and the strict guard comparison. The five axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. The exact circuit interpretation, global fixing argument, Lipschitz choice, limiting argument and counts are by hand. [check.py](check.py) uses integer arithmetic. It tested all 4,096 leaves at depth twelve, 17,000 fixed-word identities, and a two-bit instance with one hinge per copy. It rejected 2,106 zero-scale patterns touching a copy or the root (ignoring inert pulse controls) and 10,218 patterns at scale $`1/256`$ with up to two other controls fixed. These are finite tests, separate from the existence proof.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-eliminate
python3 -B "$d/check.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Cone.lean"
)
```

The starting comparison is the [strict count](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/full-reading/strict.md) and its [two mutually exclusive hinges](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/full-reading/surplus.md) at `81a9c69df9ff40ecefe28213ffb707354b12f65e`. That example retains a smaller matching scalar after pruning. Here the incompatible sets can cover essentially the entire supplied graph, and no globally valid simultaneous fixing may touch those copies. The [bypass](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/bypass.md) and [pruning](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/pruned.md) controls at the same revision distinguish actual influence, slot fixing and redesign. In this example the distinguished gates strict at a positive leaf are in the losing branch. The comparison with the Boolean stability barrier and the remaining minimum question are separate. Priority and independent review remain open.
