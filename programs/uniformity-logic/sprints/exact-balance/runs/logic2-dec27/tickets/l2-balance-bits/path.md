# Following one computation at polynomial precision

Work with the [weighted measures and the initial path](geometry.md#the-physical-clock) for a fixed corner and full initial path. The guess is the scheduled $j$. Write $b$ for the mass of a further retained base, with no normalization. Use [absolute errors](loss.md#absolute-errors) throughout.

## The lists to be charged

Use precisely [the decision predicate](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/decisions.md#decision-sources). Mark a first-column representative after the guess whenever the physical source state and scanned symbols permit more than one indexed instruction in the table. The observed tag specifies these fields. Count a choice even if one alternative could be blocked by an exit. This covers every remaining nondeterministic action on the fixed scans, including skips and failed selections. Genuine computations encounter at most $j$ such sources. On a valid frame with table $e_0$, word $x$ and suffix of length $u$, at most $`|e_0|`$ decisions occur per pass and at most $`2^u`$ passes are attempted. Hence

```math
 |e_0|2^u\le 2^{2|e_0|+2|x|+2+u}\le j.
```

Validation on invalid frames is deterministic. The bound holds also on a genuine prefix through a present enabled decision. See [the actual scan choices](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans) and [choice accounting](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/clock.md#run-the-full-tape-induction).

Consider two forms of base, always keeping the same initial path, the full readings on the listed names and all comparisons.

* List $q$ distinct marked representatives in strictly increasing observed order, $`0\le q\le j`$. Set $`r=s`$, meaning that all times are before the cut. Give this base rank $`s+j-q`$.
* List $`j+1`$ such names. Keep the numerical time reading of the **last only** as the cut $`0\le r\lt s`$, and take $`q=j`$ earlier names. Give this base rank $r$.

Call the $q$ earlier names $`z_0,\ldots,z_{q-1}`$. No exhaustiveness condition enters the definition. To prove small mass on a rejected side use [descent](loss.md#a-bound-for-improving-a-retained-list). For the current base let $Z$ be the maximum mass over bases of smaller rank with the same initial path, or zero when absent. Take the temporary error scale

```math
 e=Q+Z .
```

An extra marked representative before the cut, different from the $q$ names, has small mass at this scale. In the first form simply add it in observed order. At length $`j+1`$ measure the last time. In the second form use just the earlier $j$ names and the extra name. Measure the new last time with the old cut retained. It must be strictly smaller than $r$ except on mass $`O_*(Q)`$. Project onto the new base. Each such extension costs at most $Z$. The comparisons needed here are justified by [the measured time test](geometry.md#the-physical-clock) and the tied first-column unit. Failure to include a required time reading, invalid order, or two distinct tied representatives costs $`O_*(Q)`$. Even if an extra name is already mentioned elsewhere, the projection still keeps all required data. The number of refinements has polynomial logarithm.

This gives **approximate exhaustion**. Our task at this base is to prove $`b=O_*(e)`$ with a common factor. Even though the temporary scale depends on the rank, that factor must be independent of every base mass.

## Conditional assertions without division

A measurement at time $t$ sums over first-column representatives with that index, including their horizontal prefixes. The total at any external observation $E$ extending the base is $`p(E)+O_*(Q)`$. All tested cells in one row tie to this one reading. A transfer uses two adjacent measured representatives and the vertical correspondence between them. The estimates in [the geometry proof](geometry.md) apply at both ends and after fixing an individual summand. We will keep the following assertions simultaneously at each source time, compared with a single genuine machine configuration.

1. A different state or head symbol at a time reading has small mass. To check a head symbol, add the head of that tape by its unit estimate. The common tag in the row must respect that symbol. There are a fixed number of tapes. Errors on a small witness bound the same errors after any further allowed readings by projection.
2. On each physical tape take the two stacks ordered away from its head. For all external readings through the larger cap, stack length and marker mass equal their true values times $p(E)$ up to small error. For all external readings through the smaller cap the same holds for all the [short moments](prefix.md#inputs-for-one-stack). The caps are on the total number of retained names. The exponent in the error bound does not depend on $E$.
3. For each earlier listed name $`z_i`$ let $`H_i(t)`$ be the mass of reading time $t$ for that name, with the base fixed. Let $`A_i(t)=\sum_{v\lt t} H_i(v)`$. For the number $`u_t\le q`$ of decisions already used, require
```math
 A_i(t)\simeq b{\bf1}_{i\lt u_t} . \qquad (1)
```
These are sums over separate readings. We never read $q$ numerical times jointly.

Small here means an absolute error at the working step. We account explicitly below for repeating the estimates. Initially $`u_0=0`$, the previous masses vanish, the start state and heads are checked at the first column, both sides are blank and the lengths are zero and $`s-1`$, using the tied-row count. Each error is $`O_*(Q)`$.

## Which choice occurs at this time

Suppose the configuration assertions hold at $`t\lt r`$. A representative with this time but erroneous state or reads is rare by assertion 1 and the local checks. The [stable reading](prefix.md) applied to assertion 2 also rules out errors on either neighbouring symbol or presence, at the current scale. Thus up to small exceptional mass the indexed tag is enabled, agrees with the true reads and has legal movement. Exits agree since the two side lengths determine the endpoints. The initial setup actions through End are fixed by the retained path and index comparison. If no legal tag of the required kind exists, the unit total at this time already bounds $b$ by the errors.

At a deterministic unmarked tick, every $`H_i(t)`$ is small. The action is determined and (1) persists with unchanged count. At a compulsory choice,

```math
 b\le\sum_{i\lt q} H_i(t)+O_*(e_{\rm step}).
```

Indeed, in the unit sum at this time all but the exceptional readings are marked before the cut, so approximate exhaustion applies. Here $`e_{\rm step}`$ includes the inherited errors and $e$. For clarity take one upper bound $`\epsilon`$ on the absolute errors in (1), the preceding inequality, and the following two relations, writing $`u=u_t`$.

```math
 A_i(t)+H_i(t)\le b+\epsilon,\qquad
 H_i(t)\le A_u(t)+\epsilon\quad(u\lt i\lt q).
```

The first uses the total for a given listed name by its unique time test. For the second, measure entry $u$ with entry $i$ at $t$. The former must have time strictly below $t$. Summing that joint reading first by the earlier time gives the bound, since the test for the latter name has mass at most the retained mass. The cut reading, if any, stays fixed. No division by the mass of a hit occurs.

For $`i\lt u`$ the first inequality and for $`i\gt u`$ the second give $`H_i(t)\le2\epsilon`$. If $`u=q`$ we get $`b\le(2q+1)\epsilon`$. Otherwise

```math
 b\le H_u(t)+(2q+1)\epsilon .
```

All but a small mass of the representative readings must therefore use entry $u$, whose full indexed instruction is fixed. If this instruction is impossible, $b$ is small. Otherwise this determines a single genuine action. Advancing (1) with $`u_{t+1}=u+1`$ costs at most $`(2q+3)\epsilon`$ in each entry. [Decision.lean](Decision.lean) verifies these implications and the final list count. Time comparison alone would not allow choosing an arbitrary reading of an entry once and treating its time as fixed thereafter.

## Transfer at fixed external readings

Here is the error version of [the physical tape transfer](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/motion.md#the-one-step-comparison) with the [shared time reading](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/rows.md#experiments-at-a-time). Use it for each transition taken above. The chosen action is common up to small exceptional mass on the base. A contrary action in a larger term still projects onto that exception.

At each external reading $E$, insert the head, its destination and the two measured rows. Simultaneously include a tuple of the required cells and their images. Sum each vertical incidence in either direction by the inverse join. On a good comparison the order is preserved, head movement is to the indicated neighbour or a stay and only the head writes. Repeated cells are allowed when indicated, and distinct cells cannot collide by the inverse test. Thus on a stay the two stacks are unchanged. On a move one loses the old neighbour, now the head, and the other acquires the old head as nearest cell with the prescribed new letter. The new head symbol is therefore forced up to small mass by the old top test or the write on a stay. The next state is forced by the common tag. This justifies assertion 1 at the next time using one comparison for each alleged violation.

For assertion 2, keep $E$ **unchanged** throughout the reindexing. With a single cell, the difference of lengths between longer and shorter stack is $`p(E)`$ up to small error. The marker difference is that contribution times the marker indicator of the extra letter. This gives the next count assertion through the larger cap. For the moments through the smaller cap let $N$ now be the true marker count on the shorter side of the comparison, $`K_\ell`$ its unnormalized moment and $`K_\ell^+`$ the longer side's. For a constant or letter feature $f$ write $`f_*`$ for its value at the extra site, taking zero on blank. The [moment identities](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/motion.md#identities-for-the-sums) become

```math
 \begin{aligned}
 K_\ell^+(f)&\simeq K_\ell(f)+p(E) f_*\binom{N}{\ell},\\[0pt]
 K_\ell^+(\mathrm{position})&\simeq K_\ell(\mathrm{position})+K_\ell(1).
 \end{aligned} \qquad (2)
```

Indeed each existing pivot keeps its farther choices. For the extra pivot, count ordered distinct choices on the shorter stack by the larger-cap count after each added observation. Each step multiplies by $N$ less the number already taken, with an absolute error on each term. After zero the remaining tuples are rare by projection. Divide by $`\ell!`$. For position the extra pivot contributes zero, and every old pivot gains one possible nearer site, giving just the shorter constant moment. In a pop the new shorter count is already available. Recover the new constant and letter moments first, then subtract the **new** constant moment for position. In a push use the equations forward. The genuine stack changes by these same identities without error.

For every reindexing the omitted terms arise from a missing inverse, bad order, failed representative insertion, wrong letter or wrong action. Each either has an existing small projection or is bounded by insertion at the very summand in question. The coefficients and number of summands satisfy [the absolute error rules](loss.md#absolute-errors). Nothing from this calculation is added to the retained base for the next tick.

## Termination and uniform loss

If the cut is a marked row $`r\lt s`$, the genuine prefix now has the asserted state and reads there unless $b$ has already been bounded by errors. Every listed name measures below $r$ up to small mass by comparison, so (1) gives $`u_r=q`$ or bounds $b$ by errors. The retained cut tag and the true state and reads force a further enabled decision by testing each head and endpoint at this same measured time. An impossible tag again costs the mass $b$. But $`q=j`$ decisions and one more violate the genuine branch bound. Thus this type of base has small mass.

For $`r=s`$ include the last measured row, at $`s-1`$, as an accepting stop with no new transition. The clock and the enforced stop tag demand this. The same count argument gives $`u_s=q`$ up to the alternative of small $b$. Therefore the other type of base either has small mass or yields an actual accepting run of exactly $`s-1`$ transitions. This is an existence implication. Only one such run is needed.

Here is why selecting the alternatives above gives a **uniform linear estimate**.

* Start at absolute error $`E_0\le K e`$ with $`K\le2^{P(n)}`$. If $`E_t`$ bounds all current assertions, the next step and any terminating bound on $b$ cost at most $`K'(e+E_t)`$. Take the common bound over all external readings, letters, genuine prefixes and choices of tape. For the top test use [whole-list descent](prefix.md#only-a-small-determinant) with **input** $`e+E_t`$. Its local minor and polynomial rank give one uniform $`K'`$ of the stated form. Neither of them depends on the accumulated loss in $`E_t`$. The same holds for the marker counts in (2), with at most $m$ repetitions, and the comparison and decision sums. The constants include the factors $`2q+3`$. At any impossible step, the specified unit contribution would be missing or present twice up to those same errors. If the measured total is already too small to force an action, that fact itself bounds $b$.
* Iterate for at most $`s\le n`$ steps. The factor on $e$ still has polynomial logarithm by [rule 4](loss.md#absolute-errors). Thus on rejection every base in either form has $`b\le K''(Q+Z)`$ for one uniform $`K''`$ with polynomial logarithm. Neither a sequence of divisions by conditional probabilities nor any estimate on the minimum nonzero probability was used.
* Descend the **outer** list rank at most $`s+j+1`$ times. Thus every base, including the empty decision list at the original fixed path, has mass $`O_*(Q)`$. The choice of smaller-rank base may replace earlier observations. It retains the initial path throughout. This is why the proof needs only one chain of decreasing ranks for a charge, despite the many possible incompatible transcripts.

All expenditures are on sums of absolute errors. In particular, the known cost of some rare decision readings can be arbitrarily bad in **relative** terms.
