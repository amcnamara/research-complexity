# Short paths survive two global positive tests

**PRIOR · compare · conditional deduction.** The [reviewed control selection](https://github.com/amcnamara/research-complexity/blob/6bd8f078b76469b958f451ccfbde9d7a86f8e2c1/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-controls/review.md) can be used before the [short-path return](paths.md). The reviewed implication is for its pinned placement. The following uses its counting argument on a different image with a stronger restriction on the inputs to the tests. This combination has no independent review.

## Smaller supplier duty

Keep the [fixed model and alphabet](regions.md#fixed-installation), the three lower premises and the one all-owner cube $Q$. Fix $`a_0\ge8`$. Give two monotone bits $H,J$ computed together by at most $`P^{a_0}`$ binary gates with access to every raw port. Require

* $H=0$ on $`V\cap Q\cap Z`$,
* $J=1$ at every word in $Q$ containing a logical row with nonzero edges in vertex-disjoint paths of length at most two, using only labels zero and one.

These guarantees must hold **across all weights** in the indicated sets. They can be different tests at each order. Even allow at most $`P^{a_0}`$ additional arbitrary monotone functions, each on a fixed support of at most $`\xi P/\ell^2`$ raw positions for sufficiently small fixed $`\xi\gt0`$. Counting such helpers as free strengthens this necessary condition. The receiving circuit below has no free helpers.

Restrict the duty of $`R_3(P,a,w)`$ further to the words on which $H=0,J=1$. Call the new minimum $`R'_3`$, still charging all physical gates of the actual supplier on raw ports. Then for a possibly smaller fixed $`\gamma\gt0`$,

```math
 H_h(m,w)\le R'_3(P,a,w)\le R_3(P,a,w),\qquad m+h\le\gamma P/\ell^2 .
```

Here $`H_h`$ is the arbitrary sparse span interval minimum in [the original comparison](paths.md#a-supplier-on-the-fixed-host), with the same interior margins at the supplying order. The one-copy return, including (2) there, works with the new supplier cost and the elementary rescaling. A bank of monotone acceptance filters with global negative soundness and rejection filters with global positive soundness is included by taking an OR and an AND, respectively, counting their combining gates. No outputs of these filters are received as advice.

## Why the selection still works

For a data predicate $X$ take two hard direct tasks $A,B$ as in the [control size argument](https://github.com/amcnamara/research-complexity/blob/6bd8f078b76469b958f451ccfbde9d7a86f8e2c1/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-controls/review.md#control-size-and-wiring). At a sufficiently large constant times $`\ell`$ owners the packing, fixed-alphabet Index lifting and connected rational Tseitin degree premises give hardness exceeding any prescribed fixed power. Choose $B$ harder than $`P^{a_0+5}`$, with at most $`C_B\ell`$ bits. Then choose $A$ harder than $`P^{a_0+C_B+6}`$. Both are ordinary span predicates with a unit target and at most four entries per column.

In disjoint spaces with targets $`b_A,b_B,b_X`$ add two permanent columns $`e+b_B`$ and $`e+b_A+b_X`$ at a fresh target unit $e$. Exactly one is selected. The resulting test is $`B\lor(A\land X)`$. Keep each data input once. For a nonconstant $X$ there are at most $h$ nonempty data rows after dropping redundant empty equations, so the last permanent column has at most $h+2$ ones. Constant $X$ needs only constant output for the inequality. In the physical return the data predicate takes both signs.

Duplicate each **control** column $`D_*=\lfloor\kappa P/\ell^3\rfloor`$ times with separate single-position permissions. Pin all but a selected representative of each group off later. For sufficiently small fixed $`\gamma,\kappa`$ the total number of columns plus nonzero entries is within the elementary budget for the signed subdivision, since there are $`O(\ell)`$ original control columns. Apply [the encoding](paths.md#encoding-the-left-side-of-1) to this augmented predicate. All assignments and padding are in $Z$ and every success admits the required two-edge paths. All failures are in $V$. This is why the two weaker test domains above suffice.

To recall the shared-support cost, choose one representative uniformly and independently per duplicate group. For a single helper meeting $n_i$ positions in group $i$ let $Y$ be its number of selected control positions. For $`b=2^{a_0+2}`$,

```math
 \mathbb E b^Y=\prod_i(1+(b-1)n_i/D_*)\le\exp\left(2(b-1)\xi\ell/\kappa\right).
```

For $`2(b-1)\xi/\kappa\lt\ln 2`$, the sum of expectations over all helpers is below $`P^{a_0+1}`$ eventually. Some **one** choice leaves fewer than $`\lceil\ell\rceil`$ control hits on every helper, even with overlapping supports. Once the data and padding are fixed, use a positive truth table expansion on the remaining control bits for each helper, at most $`(\lceil\ell\rceil+1)2^{\lceil\ell\rceil}`$ gates. Both restricted test outputs cost at most $`P^{a_0+3}`$ eventually.

At maximal data and padding OR $H$ over all failing settings of $B$. This costs at most $`P^{C_B}(P^{a_0+3}+1)`$ and rejects every failing $A$. It misses some passing $A$ by hardness. Keep this setting. At minimal data and padding, $J$ passes every passing $B$. It must pass some failing $B$ by hardness. Keep that setting. Monotonicity gives $H=0,J=1$ simultaneously throughout the data and padding cube and the augmented predicate equals $X$. This uses the [earlier common-choice lemma](https://github.com/amcnamara/research-complexity/blob/048c645543e3139364f836c8bb047f89fa86f63c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-late-corrections/Controls.lean).

The selected control settings add only $`O(\ell)`$ fixed ones to the baseline calculated with control inputs off. Positions for all duplicate controls were already budgeted. All elementary margins and the aligned padding gates therefore remain valid. The control and helper tests select fixed wires and constants at design time. There is no multiplication of the actual supplier cost by a control enumeration.

**First failed premise.** Neither corner need be in a prescribed narrow interval. The same selection cannot be justified from interval-only soundness. In particular this transfer does not dispose of the [shared ambiguity tests](bands.md), whose monotone bits can give incorrect answers above the selected interval. The new deduction uses the reviewed control argument, the local wire facts in [Runs.lean](Runs.lean) and a hand check of domains and physical cost. The strengthened domain, raw margins and joint implementation are outside the review verdict.
