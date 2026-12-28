# A draw with literal labels and controlled intersections

For the extension, construct a **single** list of $2^H$ survivors at each seed with three properties.

* Every entry has the same row profile. Each entry belongs to one cube $C$ of orientations of opposite pairs across the two halves of each row. Any $p$ true literals of an entry hold on at least a $`2^{-p}`$ fraction of this cube. Membership in $C$ is **only** a restriction on the draws and an aid in the proof. The cut comparisons still range over the entire required part of the weight profile.
* The $H$ draw bits can be read as $H$ fixed literal mask coordinates. Those values alone need not certify any verdict.
* For each $i,a$ of [the finite cover](tables.md#finite-cover), against **any predeclared** two collections of at most $`2^{132iaZ}`$ and $`2^{396iaZ}`$ tests, respectively, the list can be chosen to hit each test fewer than $4096ia$ and $16384ia$ times, respectively. A test is a union of at most $`2^{Z/24}`$ products, each of size at most $`2^{M-Z/5}`$ on the $M$ logical bits. Each product uses one common cyclic shift of the blocks of width $w=Q/4096$. The tests can depend on $C$ and use different shifts in different products. Fix both collections before selecting representatives. There is no claim of simultaneous avoidance of all small subsets chosen after the draw law is known.

## Make the constant part small

Use the same [parameters and survivor construction](base.md#inherited-pool), this time choosing $`\varepsilon=2^{-28}`$ in [the parent law](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/law.md#order-of-choices). Its loss parameter is then $`\alpha=2^{-40}`$. This changes fixed constants in the earlier movement estimates. They remain independent of the length. The original planting, gate conventions, full-domain machine model, distance and exceptional exponent scale are unchanged. The earlier two-run conclusion still holds for **every** choice from the surviving set $G$ on good seeds.

Choose a largest weight class $A$ in $G$. The log loss from the full cube is at most $`2^{-33}Z+1+(M/Q)\log(Q+1)`$, hence less than $`2^{-28}Z`$ eventually. In row $j$ let $b_j$ be the smaller of the two symbol counts and $`f_j=Q-2b_j`$. Write $`F=\sum_j f_j`$. The fair-binomial tail gives

```math
\log\binom Q{b_j}\le Q-f_j^2/(2Q).
```

Indeed a sum of $Q$ fair signs has moment generating function $`(\cosh u)^Q\le \exp(Qu^2/2)`$ by the power series. Take $u=f_j/Q$ and weaken the natural exponential bound to base two. As $`|A|\le\prod_j\binom Q{b_j}`$, Cauchy-Schwarz yields

```math
F^2\le (M/Q)\sum_j f_j^2\le 2M(M-\log|A|)\lt 2^{-20}Z^2 .
```

In particular $F\lt Z/1024$. A row with unequal counts contributes exactly its excess majority positions to $F$.

## Match opposite bits across the halves

In each row fix the minority symbol, using one for a tie. Choose $b_j$ positions from each half uniformly and independently, match them by a uniform bijection and put the majority symbol in all remaining positions. A free binary orientation puts the minority at one endpoint of each pair and the majority at the other. The resulting cube has $R=(M-F)/2$ free bits. The orientations are independent under uniform measure on this cube. Either half of every row, taken together across rows, determines the whole mask.

For a fixed row put $b=b_j$. The number $v$ of minority positions on the left has distribution $`2^{-b}\binom b v`$ under this random matching and random orientation. Under a uniform weight arrangement it has probability

```math
\binom b v\binom{Q-b}{Q/2-v}/\binom Q{Q/2}
\le (Q+1)\,2^{-b}\binom b v .
```

This counts a random half of the positions of a fixed arrangement. By symmetry both experiments are uniform conditional on $v$. Thus the matching experiment gives every subset at least $`(Q+1)^{-M/Q}`$ times its probability under the uniform profile. Some fixed $C$ satisfies

```math
|A\cap C|\ge 2^{R-2^{-28}Z-(M/Q)\log(Q+1)}
\ge 2^{R-Z/4096}.
```

Use an arbitrary fixed order for this and all subsequent existence choices. Pins true of any member prescribe at most one orientation per pinned coordinate with no conflict. Their fraction under the uniform cube is at least $`2^{-p}`$, even if two pins use one pair. This statement concerns an auxiliary comparison word and makes no assumption of such a lower bound on the actual selected list.

## A product occupies little of this cube

Let $D$ be one of the allowed products, letting each block range over any subset of its binary strings. For the chosen shift count all positions in blocks that meet both row halves, including a block that wraps through zero. Their number $J$ is at most $`2wM/Q\le 66Z/4096`$. We claim

```math
|D\cap C|^2\le 2^J |D| .
```

For an ordered pair of words in the intersection, take the left halves from the first and the right halves from the second. Reset the crossing blocks to a fixed allowed choice, saving the $J$ displaced bits. If there are no words the claim is immediate. Otherwise the result is in $D$ by its product property. The saved bits undo the reset and the half projections then recover both originals. This is the injection checked by [Projection.lean](Projection.lean). Neither the mixed word nor the reset result is required to lie in $C$.

A uniform orientation therefore has probability at most

```math
2^{-(Z/5-F-J)/2}
```

of belonging to $D$. A bound using only the cardinality of $D$ in the full ambient cube would lose almost $M/2$ bits here.

## Keep every label well supplied

Identify orientations with subsets of the $R$ left endpoints by their literal values. Let $`m=\lceil 2^{R-Z/512}\rceil`$. There are $H$ left endpoints on which **every** pattern occurs at least $m$ times among the survivors in $C$.

Indeed, if every $H$-set had a pattern with fewer than $m$ representatives, remove those representatives for one such pattern per set. The remaining family shatters no $H$-set, meaning no $H$-set has every intersection pattern. By the [Sauer–Shelah bound](https://www.cs.columbia.edu/~djhsu/coms4995-s20/lectures/sauer-notes.pdf#page=1) the original size would be at most

```math
\sum_{v=0}^{H-1}\binom Rv+\binom RH m\lt 2^{R-Z/4096}
```

eventually, since $`H\log(R+1)=o(Z)`$. The contradiction proves the claim. [Projection.lean](Projection.lean) proves the finite implication using Mathlib's `Finset.card_le_card_shatterer`.

Take $m$ representatives per label as disjoint columns. In any column the fraction in a given test is at most

```math
2^{Z/512+Z/24-(Z/5-F-J)/2}\lt 2^{-Z/24}.
```

Apply [the simultaneous transversal bound](base.md#sampling-a-transversal) to all the indicated tests. For each $i,a$ the total upper bound on failure of the sampling step is

```math
2^{132iaZ}(2^{H-Z/24})^{4096ia}
+
2^{396iaZ}(2^{H-Z/24})^{16384ia}
\lt 2^{-30iaZ}
```

eventually. Summing over the included indices and caps still gives less than one. Use the first collection for [the original tables](tables.md), restricting their record length to $Z/24$ bits. With the optional fields omitted their actual length is at most $`(1/32+1/256)Z+o(Z)\lt Z/24`$. Reserve the second collection for the larger comparison. Fix one successful list. This keeps the base result, including the heavy-edge assertion. Only the final $H$ bits choosing a label are drawn after the planting.

## Checks

[pairs.py](pairs.py) compared 219 row patterns with the exact probability calculation, including tied and constant rows. It tested all 2,430,000 nonempty-block products, shifts and perfect matchings across halves in an eight-cell row with width two. The square bound was tight 3,096 times. Omitting the crossing-block allowance failed 4,258 times. Among all families on four bits it checked 61,169 positive multiplicity guarantees, including 14,893 with more than one representative per pattern. The two [Lean lemmas](Projection.lean) report `propext`, `Classical.choice` and `Quot.sound` under Lean 4.19.0. The pairing distribution, tail estimates and application to actual machines are hand arguments.

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw
python3 -B "$d/pairs.py"
python3 -B "$d/formal.py"
node graph/github_math.cjs "$d"/*.md
```
