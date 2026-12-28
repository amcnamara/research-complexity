# An unconditional alternative with many actual witnesses

A large graph of [relaxed proof interactions](patterns.md) can reflect incompatible choices or choices that all give the same output. The following stronger alternative uses **actual proofs** and charges the loss of **distinct projected answers** at every restriction. It applies even when the two clamped sources are internal, ordered along one path, and of unbounded fan-out.

Fix one original graph, pair and polarity choice. As in [the matching bound](matching.md), hold the output designation fixed. Let $P$ be its eligible pins, $T$ the terminal slice and $`U=|P|+|T|`$. Suppose there are $`M\ge1`$ distinct supported tables. A restriction fixes some pin decisions and retains only some terminal rows for counting differences. Support **still requires zero on every original off-slice address**. The masks under consideration at a restriction are all supported extensions of the fixed decisions.

Fix any integer $`h\ge1`$. There is one nested sequence of restrictions, with one of the following outcomes.

* A restriction has a product of feasible mask decisions, and on every retained row at least one output fiber is a subcube of that product. Ignore constant rows. For the two graph counts of [equation (21)](patterns.md#counting-subcube-membership-patterns), their maximum satisfies

```math
 p_*\ \ge\ \sqrt{\frac{M}{2\cdot16^{h-1}}} . \qquad (23)
```

* There are $h$ successive interactions described below, using disjoint sets of two or three pins. The final restriction still gives at least $`M/(2\cdot16^h)`$ distinct projected answers.

At each interaction let $m'$ be the then-current number of different projected tables. For **each pin recorded there, each of its two values is required by more than** $`m'/(2U)`$ **distinct tables**. Required means that every surviving realization of that projected table has that pin decision. This refers to the restriction where the pin was recorded. Later restrictions may fix that pin. There are two types of interaction.

1. **Off-slice failure of a single exchange.** Two supported masks in the restriction admit a hybrid made by copying just one free pin from the second into the first. The hybrid gives one at an actual off-slice address. Its positive proof visits that pin and another free pin at which the second mask differs from the hybrid. Record this pair. Off-slice addresses need not be distinct across stages.
2. **Two difficult outcomes on a terminal row.** All remaining choices are supported. At one retained terminal address, for each bit there is a mask producing that bit for which no single free decision suffices to force the bit. Take actual proofs at the two masks. They meet at a free pin used with opposite decisions, and each uses at least one further free pin. Record the common pin and one further pin from each, counting a repetition once. In addition, more than $`m'/(2U)`$ disjoint pairs of projected tables differ on this row alone. Remove this row from the projection, so such rows are distinct.

## Proof by restriction

Start with the full projected set. At any stage repeat either of these operations whenever possible.

* Fix a free pin to one of its values if this loses at most a fraction $`1/(2U)`$ of the current projected **tables**.
* Drop a terminal row if projecting it away loses at most that fraction of the current number of tables.

There are at most $U$ such operations over the **whole sequence**, even if interspersed with the interactions. Their combined multiplicative retention is at least $`(1-1/(2U))^U\ge1/2`$. When neither applies, every remaining pin has the stated necessity property. Indeed the tables lost upon setting it to zero are exactly those requiring one, and conversely. Removing a row merges only pairs differing on that row alone, giving the stated count of such pairs. These tests are existential. They do not give an efficient procedure for pruning.

Every current free pin now takes both values on legal choices. If the family of legal choices is not the full cube of free decisions, take a cube edge from a legal choice to an illegal one. Such an edge exists by changing the differing coordinates one at a time. Write $e$ for the flipped pin. The illegal choice has a positive proof at some outside address. The proof visits $e$, since otherwise it replays on the adjacent legal choice. Choose a second legal mask with the illegal value at $e$. Again some visited decision differs, now at a free pin other than $e$. This proves the first type of interaction. Among the at most four restrictions fixing these two pins, keep one with the largest number of projected tables. It keeps at least a quarter since their union covers all current tables.

Otherwise every remaining choice is legal. If the two fibers of some nonconstant retained row are both non-subcubes, take each in turn. A nonempty binary family that is not a subcube omits a point in the product of its one-coordinate projections. That omitted point, in the opposite fiber, therefore agrees individually at every free decision with some member of the original fiber. In particular no single decision at that point certifies its bit. Do this in both directions.

Every proof at either of the two points needs at least two distinct free pins, since a proof seeing fewer replays on the other fiber. To see the common pin, descend the two opposite requests together. At an AND, the one proof visits both children and the zero proof visits a zero child, so use that common child. At an OR use the one child chosen on the positive side. At a NOT both requests reverse. Identical pin decisions either let both descend or fix the same constant, the latter impossible. The primary assignment is identical. Thus a common pin with different decisions must be encountered, necessarily free. This argument uses original pin names even under unfolding.

This gives the second interaction. Fix the two or three recorded pins to some setting retaining at least an eighth of the projected tables by the same covering argument. Project away the row, losing at most another factor two. Both kinds of interactions therefore retain at least a sixteenth and remove their pins permanently.

If neither interaction is needed, the residual family is a product with at least one subcube fiber on each nonconstant row. Use that fiber as the exceptional subcube in (21). Its proof needs only this semantic property, regardless of the gate forms. If fewer than $h$ interactions occurred, at least $`M/(2\cdot16^{h-1})`$ distinct projected tables remain. The upper bound by $`p_*^2`$ gives (23). The lower bound by $`p_*`$ still counts **real original answers**, since these are projections of actual supported extensions.

## Scale of the obstruction

For $`M\ge 2^8`$ take $`h=\lfloor(\log_2 M)/8\rfloor`$. Either one residual product has $`p_*\ge M^{1/4}/\sqrt2`$, or one sequence has $h$ disjoint interactions retaining at least $`\sqrt M/2`$ distinct projected answers. In the latter case each recorded pin value at its stage is necessary for more than $`\sqrt M/(4U)`$ different projected answers, and each recorded terminal interaction has more than that many pairs. For the guarded question $`U=O(SL)`$. Superpolynomial variation would thus require a superpolynomial graph count in a product restriction, or $`\omega(L)`$ interactions with superpolynomially many genuine witnesses at each stage. One can keep the more frequent type of interaction for a count of at least $h/2$ on the same nested sequence.

This result distinguishes an obstruction visible in **tables that would actually be lost** from the mere existence of many syntactic changes. It imposes no independent choices at different cuts, and it makes no assumption that a tagged interaction survives deleting other restrictions. Neither abundance of interactions without the witness counts nor logarithmic fan-out in one chosen presentation settles the general question.
