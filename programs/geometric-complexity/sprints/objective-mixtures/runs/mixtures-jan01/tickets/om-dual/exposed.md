# Separate repairs stay expensive when every attacked vertex wins uniquely nearby

**DUAL · [slack](../../../../../../OBLIGATIONS.md) · stronger adverse case.** The [separate repair example](separate.md) at `e72062f7b0dd619d574a717aa84eccfa35704f9c` used a marker invisible to the prices. Here every vertex used by the signed violations is the **unique** winner at another full-support mixture, as close to its test mixture as desired. The obstruction survives even if one keeps only vertices uniquely exposed by mixtures.

## Claim

Take $`r=\lfloor n/12\rfloor\ge3`$, $`k=3r`$, $`d=\binom k2`$, $`u=r-2`$, $`g(j)=(j-1)(j-2)/2`$. Put

```math
             R_u=\mathrm{rank}_+\big[g(|I\cap J|)\big]_{I,J\subseteq[u]},
             \qquad (3/2)^u\le R_u\le2^u.
```

The bounds follow from the [same disjoint-pair count](tags.md#passing-every-factor-at-once) and the number of rows. Given any successful input of cost $`a+b`$ in the [mixture model](../../../../MODEL.md), any positive relative tolerance and any positive neighborhood radius in the probability simplex, there is a body of lift cost at most $`a+O(D)`$ and a dictionary of width at most $`b+O(D)`$ as follows.

* All pure rows factor exactly. At every mixture there is a nonnegative payment on the whole table within the tolerance entrywise. It is exact on every column at every winning vertex, including the ties.
* After seeing the complete dictionary, add any translation-only rows, and arbitrary joint rows having a common nonnegative word representation of width below $`R_u`$ on the indicated rectangle, in the sense of [equation (1)](separate.md#an-exact-price-for-separate-word-and-translation-repairs). This includes fewer than $`R_u`$ adaptive word-only rows. Even allowing new coefficients for every old and new factor, exact payment fails. One mass-one signed vector with $`\ell_1`$ norm at most two passes **all** the factors and pairs negatively with the true row. The vector uses one losing vertex at a uniform two-mask mixture. The vertex is uniquely exposed within the given radius.
* One additional joint factor of nonnegative word width exactly $`R_u`$ repairs the entire table. With free translations the number of purely word-dependent repairs lies between $`R_u`$ and $`\mathrm{rank}_+(G)`$, hence is $`2^{\Theta(n)}`$. There is no lower bound here on the number of unrestricted joint additions beyond one.

The starting input may minimize $`B(n)`$. The resulting dictionary costs at most $`B(n)+O(D)`$. This is a barrier to a restricted augmentation argument. The body itself has an inexpensive working dictionary relative to the input budget. No complexity bound is assumed for the hull obtained by deleting nonwinners.

## The marked words and anchor mixtures

Reserve a switch label and a separate pin label. Use $u$ free labels and $`2r`$ fillers. The marked words have distinguished bits $`(0,1)`$ and payload either $`J\subseteq[u]`$ or just the pin. Unused bits are off. For each $`I\subseteq[u]`$, start with the pin and $I$ and pad to size $r$ by fillers in two ways, exchanging a single filler. Their uniform average is the anchor mixture. Write $`a^I`$ for its pair inclusion vector. Each entry belongs to $`K=\{0,1/2,1\}`$ and at least one entry equals $`1/2`$. Choose such an index $`j(I)`$. The vectors are distinct since the pairs with the pin read each free membership.

On marked words $`G_{a^I}`$ is the row of the matrix defining $`R_u`$, with the pin word as an extra all-zero column. Let $`y^\circ`$ denote the pair vector of a reference mask consisting of the switch and $`r-1`$ fillers. Its deficit is identically **one** on these words. For any pair vector $y$ let $s$ be the switch frequency, an affine function of $y$. The segment from $`a^I`$ to $`y^\circ`$ has parameter $s$ running from zero to one.

Project the old body $`Q_0`$ to a fixed linear section of its readings as in [the model check](prefix.md#checking-the-model). Thus distinct vertices have distinct affine readings on the mixture image. For each $I$ there is a neighborhood of its anchor in which only old winners at that anchor can maximize, by the finitely many strict gaps. Choose one $`0\lt\gamma\lt1/4`$ so the mixtures at parameter $`\gamma`$ on all the above segments lie strictly inside those neighborhoods and within the requested radius.

Write $`G_y(x)=L_0(x)+\sum_i y_i L_i(x)`$, $`N\ge1+2\max_{i,x}|L_i(x)|`$, $`M=N+1`$. Choose $`\delta\gt0`$ with $`2\delta\lt\gamma`$ so the marked anchor matrix has no matrix of nonnegative rank below $`R_u`$ within entrywise distance $`4\delta`$. This uses finite-dimensional compactness as in [the uniform gap proof](separate.md#a-uniform-gap-before-the-dictionary-is-chosen). Finally choose $`0\lt\epsilon\le\delta/2`$ with $`2\epsilon/\delta`$ at most the requested tolerance. The exposure radius can be chosen before these two scales. This yields examples at any prescribed radius and does not require a single vertex to be both strictly losing and a limit of winning points.

## A summand that changes the winner

For each pair coordinate $i$ and each knot $`j\in K`$, take the convex hull of three points with readings

```math
         M D_{ij},\qquad -M D_{ij},\qquad b(s)=(s/2-\delta)/d,\qquad
         D_{ij}=y_i-(1-s)j-s y^\circ_i.
```

All are affine in the pair frequencies and therefore have representatives in the original price space. Let $P$ be the sum of all these triangles and $`Q=Q_0+P`$. A product with a three-weight simplex for each triangle adds at most $`9d`$ inequalities. Use the following selection $`p_I`$ in $P$. For $`a=a^I_i`$ take $`b(s)`$ when $`j=a`$ and $`M\,\mathrm{sign}(a-j)D_{ij}`$ otherwise.

* At the anchor, $`D_{ij}=a-j`$. Only the $`j=a`$ terms lose and they lose exactly $`\delta/d`$ each.
* At parameter $`\gamma`$, $`D_{ij}=(1-\gamma)(a-j)`$. For $`j=a`$ the third reading is strictly positive and the first two vanish. Otherwise the indicated endpoint has reading at least $`M(1-\gamma)/2\gt b(\gamma)`$ and strictly beats the opposite endpoint. Every choice is unique.

Consequently $`p_I`$ wins uniquely in a relative neighborhood of this latter mixture. Perturb within it to a mixture with all weights positive and a unique old winner, retaining the radius and the old anchor-winner condition. This is possible by avoiding the finitely many proper affine ties of the projected old vertices. Denote that old vertex by $`q_I^0`$. The sum $`q_I=q_I^0+p_I`$ is now uniquely exposed on $Q$. The selections $`p_I`$ differ since distinct anchor vectors differ at some coordinate, and the strict optimizer of each triangle at the exposing mixture rules out equality of the two sums. The $`q_I`$ are distinct by the same strict exposure. At the anchor their actual translation loss is precisely $`\delta`$.

## Paying the continuum

On all columns except the rectangle of marked words at the selected $`q_I`$, use the original joint solution on the old summand and ordinary translation slacks of $P$. At any vertex of the sum a vertex decomposition exists. On the marked rectangle use the very same old factors at the **zero word** with $`q_I^0`$, paying exactly its old translation loss. Set the usual $P$ slacks to zero there. This preserves the common old coefficients and works with arbitrary lift fibers by the support argument in the model check.

The remaining factors are supported on that rectangle. For coordinate $i$ abbreviate $`a=a_i^I`$, $`D_i=D_{ia}`$. Let $`T_i`$ be the sum of the three losses in $P$ for coordinate $i$, one for each knot. Its value depends on the mixture and $a$ only, once $i$ is fixed. The term with $`j=a`$ gives

```math
           T_i\ge M|D_i|-b(s),\qquad
           G_y(x)=(1-s)G_{a^I}(x)+s+\sum_i D_i L_i(x).                \qquad (1)
```

Use **one** joint function $`G_{a^I}(x)+\delta+\epsilon`$ with coefficient $`1-s`$. As in [the separate payment](separate.md#a-single-dictionary-with-no-factor-per-marked-vertex), group selected columns for each $i$ by $a$ and whether $`i=j(I)`$. Use on each group $`N+L_i`$, $`N-L_i`$ and one. The first two with coefficients $`\max(D_i,0)`$ and $`\max(-D_i,0)`$ pay $`N|D_i|+D_i L_i`$. The group constant has coefficient

```math
                 T_i-N|D_i|+b(s).
```

This is at least $`|D_i|`$ by (1). The remaining scalar needed on the rectangle is exactly

```math
                   C=s(1/2+\delta)-(1-s)\epsilon .                   \qquad (2)
```

This follows by summing the group payments, since $`d b(s)=s/2-\delta`$. Use the rectangle indicator with coefficient $`\max(C,0)`$. If $`C\lt0`$, then $`s\lt2\epsilon`$ and $`\sum_i T_i\ge\delta-s/2\gt\delta/2`$. Thus the overpayment is at most $`\epsilon`$, the relative error is at most $`2\epsilon/\delta`$, and the affected translations lose. For pure rows with $`s=0`$ deduct $`\epsilon`$ from the group constant at the designated position $`j(I)`$ instead. There $`|D_i|=1/2`$ since the pair vector is binary. This absorbs exactly the excess and preserves nonnegativity. Pure rows with $`s=1`$ already have $`C\ge0`$. The group labels are fixed before the mixture is chosen, with at most six groups per coordinate. The added width is $`O(d)`$.

**Exact repair.** Use one new function $`G_{a^I}(x)`$ supported on the marked rectangle, with coefficient $`1-s`$. Turn off the earlier joint function, omit the pure deduction and use $`s/2+\delta`$ for (2). The sum is exact by (1). The added function has word width $`R_u`$ on the marked rectangle and extending by zero elsewhere preserves this width. Purely word-dependent additions must use the same values at all translations. For them use the full pure target rank $`\mathrm{rank}_+(G)\le\binom{k}{r}`$ as an upper bound, paying all target deficits by linearity and all translation losses by the lift slacks. The two upper bounds concern different types of additions.

## Simultaneous obstruction

On the marked rectangle take the common word functions of all additions as in [the separation proof](separate.md#one-signed-vector-against-every-added-factor). With fewer than $`R_u`$, strict separation of some anchor row box gives a vector of norm one passing every common word function and pairing below $`-4\delta`$ with that anchor row. Add mass at the **pin word** to bring its mass to two and divide by two. This passes every common word function, has norm at most two, and pairs below $`-2\delta`$ with that same row. Mix with the pin word to give mass one, norm at most two and pairing $`-\delta-\epsilon/2`$.

Put this vector at $`q_I`$ alone. Old factors there are constant on the marked words. The slope functions pass by the norm bound, and the joint function sees $`\epsilon/2`$. Every translation-only factor sees its value at $`q_I`$. Every addition in the stated representation passes. Yet at the anchor the true pairing is $`-\epsilon/2`$. This excludes arbitrary choices of coefficients, including signed kernel corrections. At the weaker threshold $`(3/2)^u`$, the [explicit construction](separate.md#explicit-scale-and-a-single-negative-column-below-the-exponential-threshold) applies using the pin word for padding, $u$ in place of $r$ and the marked word domain. There is no anchor approximation error since the anchor rows already equal the desired table. This also gives a version with just one negative word.

## Evidence

[Exposed.lean](Exposed.lean) checks six local facts including the switch, strict choice at other knots, both payments and the clipping bound. Lean 4.19.0 at zero trust reports only `propext`, `Classical.choice` and `Quot.sound`. [exposed.py](exposed.py) checks $`r=4`$ with a point input, four anchors, five marked words and 506 price cases per anchor, including all 495 pure masks and a full-support exposure for each selected vertex. The signed controls have loss $`-1/200000`$. The compactness threshold, all-size incidence, perturbation, full geometry and cost remain hand proofs. These are author checks, with no independent or priority claim.

```sh
t=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual
python3 -B "$t/exposed.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Exposed.lean")
node graph/github_math.cjs "$t/exposed.md"
```
