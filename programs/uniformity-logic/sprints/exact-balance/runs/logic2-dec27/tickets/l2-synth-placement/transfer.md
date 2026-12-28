# From a small mean deficit to prescribed winners

SYNTH · [Realization](../../../../../../OBLIGATIONS.md) · [Opposite draws](pairs.md) · [Finite algebra](Place.lean) · [Tests](named.py)

## Result and metric

**A change of weights gives polynomial loss even on the worst fixed set.** Assume the [mean ceiling](https://github.com/amcnamara/research-complexity/blob/d49ad9d0221f07e53aa8f09d2bb105d67c82a987/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/mean_vote.md) with its size and level conditions for the [ordered one-isolate model](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#common-data) on the universal scans. Use $`n,N,H,J,T,U,L,g,h,b`$ and the positive deficit tables $`\Delta`$ of [the pairing lemma](pairs.md#the-available-positive-measure). In particular $n$ is even, $`N=n-1`$, $`H=n/2-1`$ and $`J=n/2`$. The input $p$ is invariant under all permutations fixing the isolate, with every structural test and every restriction exact. Take

```math
 1\le t,\qquad bt+h+2\le K\le n,\qquad
 \chi={\bf1}_{bt\gt n/4},\qquad
 \epsilon_r=(10r/n+2\chi)g,\qquad \delta=(15/n+2\chi)g .
 \qquad (1)
```

Fix any partition of the nonisolate names with $H$ prescribed winners. At level $t$ we produce nonnegative tables $`q_S`$ invariant under the partition stabilizer. Each positive answer has the prescribed votes at the queried centres, the same simultaneous ball extension test, the sole isolate convention and **all** the original row comparisons and local tests. No common graph is asserted. Write $`r=|S\setminus\{1\}|`$, $`m_S=\sum_E q_S(E)`$ and let the bar denote permutation averaging over the larger group, renaming the query sets as well as their answers. Use $`\|f\|_1=\sum_E|f(E)|`$.

```math
 \begin{aligned}
 |m_S-1|&\le\epsilon_r,&
 \|\overline q_S-p_S\|_1&\le\epsilon_r,\\[0pt]
 \left\|\left.q_{S\cup\{x\}}\right|_S-q_S\right\|_1&\le\delta
 && (x\notin S,\ |S|\lt t).
 \end{aligned}
 \qquad (2)
```

Here restriction sums over all extensions including comparisons. If $`\epsilon_t\le1/2`$, normalize each table separately to $`\widehat q_S=q_S/m_S`$. Under total variation, half the sum of absolute differences, the last two bounds become $`\epsilon_r`$ and $`2\delta`$ respectively. **There is no averaging of the choice of $S$ or $x$ in these bounds.** For $`bt\le n/4`$ this gives $`10rg/n`$ on re-averaging and $`30g/n`$ per restriction. At zero the projection is exact. Positive $g$ precludes an exactly correct normalized re-average even on a singleton. The winner probability of every nonisolate then differs by $`g/(2N)`$, by invariance and (1) of [pairs.md](pairs.md).

## Reserving queries and capacity

For a full observed answer $E$ let $V$ be all visible nonisolate names, including the rim of every ball. Every nonisolate centre is visible. A nontrivial ball cannot contain the isolate, by consistency with the table also querying name one. We must know the colours of $V$ to place the answer. We do not recursively colour the names seen while checking those colours.

* If $`\chi=0`$, retain every observation. Use at most $`(b-1)r`$ centre queries for the balls and all their visible nonisolate votes. A ball smaller than $`b=3\cdot2^R-2`$ already fits. A ball attaining $b$ has all three neighbours of its centre of degree three since $`R\ge2`$ and every branching bound is attained. Omit one such neighbour from its list of queries. Its vote is forced to be zero by the [tail test](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md#changing-the-cell-test), since a winning nonisolate has degree one or two. The degree is certified inside the ball and preserved in extensions. Take the union of the lists, each containing its own centre. Repetitions only lower the cost. No particular choice of omitted name affects the law.
* If $`\chi=1`$, discard an observation if any of its balls displays an edge between two vertices each with three exhibited neighbours. A retained ball has at most $`b/4`$ vertices. From layer one onward each vertex can have at most two children in a breadth-first tree. If it has two, neither can have two. Each two layers therefore give at most a factor two. Layers $`2i+1`$ and $`2i+2`$ have size at most $`3\cdot2^i`$ and $`6\cdot2^i`$. Summing gives at most $`1+9(2^{\lceil R/2\rceil}-1)\le b/4`$ at the compiler radius $`R\ge10`$.

For either choice every retained $V$ satisfies $`|V|\le n/4`$, leaving each capacity at least $`n/5`$ after placement, for the large sizes here. We can afford the $r$ extra votes in (3) of [pairs.md](pairs.md), with the isolate charged separately if present. In particular the augmented observations use at most $`bt+1`$ names, even if all auxiliary draws miss the rim.

**Why a discarded ball is expensive.** Both endpoints of its exhibited edge are uncovered. A degree-three vertex in a checked cell is either a hub with only degree-two neighbours or the attachment of a side leaf with neighbours of degree at most two. See the [exact neighbourhoods](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md#exact-neighborhood-checks) and the [corner modification](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md#changing-the-cell-test). The tips with outside joins have degree two. The same exclusions apply when any potential owner and the displayed edge are read together. Fix the two endpoint names from the observation. By the [conditional incidence count](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/reweight.md#recovering-the-two-counts-that-come-first), corners plus uncovered nonisolates plus twice the failed eligible positions have conditional mean $`1+L_E[n-2B]`$. The two uncovered names force $`L_E[n-2B]\ge1`$, also after any further readings used here. There is ample slack to retain the two endpoints and apply the two-name recount.

In particular for a centre pattern $c$, a discarded-answer indicator $D$ and the weight $`F=F_{a,l}`$ of [pairs.md](pairs.md#a-weight-that-balances-every-list-of-centres),

```math
 0\le \frac{L[D I_c F]}{\pi(c)}
 \le\frac{\Delta[D I_c F]}{\pi(c)}
 \le\Delta[Z_{r,r}]\le2g .
 \qquad (3)
```

The first inequality comparing the functionals follows on the observations specifying the centre balls and the extra draws. Omitted comparisons are summed. The bound is for the union of all discarded answers at once. No discarded rim needs to be queried.

## Placement and re-averaging

For a retained $E$ put $d$ equal to the prescribed pattern on $V$, $c$ its restriction to the nonisolate centres and $`F_c`$ their weight. For any specified pattern $d$ on $v$ names, with $w$ winners, let $`\pi(d)=(H)_w(J)_{v-w}/(N)_v`$. Set

```math
 q_S(E)=\frac{L[{\bf1}_E I_d F_c]}{\pi(d)}
 \qquad (4)
```

and give discarded answers zero. Here $`I_d`$ tests all the votes of $d$. In particular $`I_d`$ includes the centre indicator required in (3) of [pairs.md](pairs.md). Expand the numerator as a sum of ordinary joint events with positive multipliers. Each positive output has an actual positive extension in the input and satisfies the prescribed local tests. The construction commutes with permuting labels and the partition together.

Use the following calculation from [PRIOR](https://github.com/amcnamara/research-complexity/blob/8470a4dc0a4550dfed4d1e6c201875eb7b4a9277/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-order/placement.md#returning-the-visible-names-to-prescribed-classes). Sum (4) over all retained answers, first writing the numerator as a sum over possible visible colourings with an indicator of matching the partition. Average over permutations fixing the queried names pointwise. For a colouring agreeing at the centres the mean indicator is $`\pi(d)/\pi(c)`$. All other colourings contribute zero. The weights are unchanged by this averaging. For each answer sum its omitted votes and comparisons by restriction. Thus the total equals $`L[(1-D)I_c F_c]/\pi(c)`$, with $`D=0`$ when $`\chi=0`$. This also works with $`\Delta`$ and with any invariant additional test or count factor valid in the budget. In particular the corresponding placed deficit has total at most $2g$ by [the paired moment bound](pairs.md#why-a-balanced-pattern-is-cheap).

Without discarding, the total is $`L[Z_{r,r}]`$ for **every** pattern. Its distance from one is at most $`10rg/n`$ by telescoping (6) of [pairs.md](pairs.md#changing-the-weight-at-a-new-centre) and averaging prefix patterns, since $`\sum_c\pi(c)=1`$. Apply (3) to get the normalization claim. In this comparison the undiscarded total refers to $`L[I_c F_c]/\pi(c)`$ before placing any rim.

Averaging instead over all permutations fixing just one matches the whole visible colouring with probability $`\pi(d)`$. Its denominator cancels, so on retained $E$ the re-average is

```math
 \overline q_S(E)=\sum_c L[{\bf1}_E I_c F_c].
 \qquad (5)
```

The sum uses the pattern actually observed at the centres. On the original input, telescope over prefixes of the queried centres again, now keeping each full answer separately. At a step with prefix pattern $`c'`$ apply (6) of [pairs.md](pairs.md) to this partition into answers, multiply by $`\pi(c')`$ and sum over $`c'`$. This costs at most $`10g/n`$ per name including signs inside the individual entries. The discarded contribution to (5) costs at most $2g$ by averaging (3) over $c$. This proves the second bound of (2).

## Removing one name

Consider one extension by a nonisolate $x$ and fix a retained parent $E$. Write $`V_0=V\cup\{x\}`$ and use its prescribed colouring $`d_0`$. Let $`c'`$ be the child centre pattern. Apply (4) to retained child answers and sum over them, using permutations fixing $`V_0`$ and the isolate pointwise. They fix $E$ and permute its possible children with their orders. A child colouring extending $`d_0`$ matches with probability its own placement probability divided by $`\pi(d_0)`$. This gives exactly

```math
 \frac{L[{\bf1}_E I_{d_0} (1-D') F_{c'}]}{\pi(d_0)},
 \qquad (6)
```

where $`D'`$ tests discarded child balls. First sum out the surplus votes for each particular child answer and then the disjoint children. The auxiliary draws in $`F_{c'}`$ may hit these surplus names. On a hit use the common value, including zero contribution for a conflict. The sum is then the same marginal with the draw retained. Newly visible sets need not agree across children.

Compare (6) to (4) in three steps, in the following order.

1. Restore the discarded children in (6), keeping only the votes of $`V_0`$ fixed. Summing the added mass over retained $E$ costs at most $`2\chi g`$. Indeed average over permutations fixing the **child centres** pointwise, leaving only their prescribed pattern. Dropping the retained-parent requirement increases this sum, which is bounded by (3) on the child. This argument never imposes votes on the discarded part of the child rim.
2. Replace $`F_{c'}`$ by $`F_c`$. Apply the two signed differences (5) of [pairs.md](pairs.md) separately. Each has a fixed sign after integration and absolute value represented by a positive $`\Delta`$ expression. For each such expression average over permutations fixing the child centres pointwise as in step 1. The denominator reduces to $`\pi(c')`$. Drop the retained-parent requirement. The total absolute cost is at most $`10g/n`$ by (6) of [pairs.md](pairs.md).
3. If $x$ was visible, $`d_0=d`$ and we are done. If fresh, let $A$ be the target capacity of its colour, $`a_V`$ the count of that colour prescribed on $V$, and $X$ its formal nonisolate total. All $`N-|V|`$ fresh names have equal weighted mass for that colour by the stabilizer fixing $V$ and the isolate. Sum over them to insert $`X-a_V`$. The placement denominator changes by $`(A-a_V)/(N-|V|)`$. Thus the signed difference from (4) is exactly

```math
 \frac{L[{\bf1}_E I_d F_c(X-A)]}{\pi(d)(A-a_V)}
 =
 \frac{\sigma\,\Delta[{\bf1}_E I_d F_c]}{2\pi(d)(A-a_V)},
 \quad
 \sigma=\begin{cases}-1&\text{winner},\\[0pt]1&\text{loser}.\end{cases}
 \qquad (7)
```

Sum absolute values over fresh cases only. Since $`A-a_V\ge n/5`$ and the full placed deficit is at most $2g$, the cost is at most $`5g/n`$. Freshness is relative to the parent balls, even if $x$ could be an auxiliary draw. Symmetry applies to the **sum** over draws.

All three steps fit the budget. In (6) a parent needs at most $`(b-1)r`$ queries besides the isolate, then one new centre and at most $`r+1`$ extra draws, so at most $`b(r+1)+1`$ altogether. The original retained children obey the same bound. The deficit uses the slack in (1) of [pairs.md](pairs.md). A discarded parent can have no retained child, because the test is applied to individual balls. Adding the isolate changes neither the auxiliary draws nor the visible nonisolate names. Its isolated ball is compulsory and has no row comparisons. Restriction is exact in this case, also after normalization. This proves (2).

## Normalization, computation and scope

For a nonnegative table of mass $`m\gt 0`$, normalization moves it by $`|1-m|`$ in the sum of absolute differences. Apply this inside the group average and use (2) to obtain the claimed total variation for (5). For two nonnegative tables $`f,f'`$ of positive masses $`m,m'`$ use

```math
 \left\| f/m-f'/m'\right\|_1
 \le\frac{\|f-f'\|_1+|m-m'|}{m}
 \le\frac{2\|f-f'\|_1}{m}.
```

Apply this with the parent mass $`m\ge1/2`$. A restriction preserves the mass of the child.

For larger $`\epsilon_t`$, (2) still holds for the unnormalized construction. A uniform, simpler global conclusion is that **normalized tables passing all the local tests exist with both total variations at most $6g$**, for every $g$. Indeed when $`\epsilon_t\le1/2`$ use $`2\delta\le6g`$ and $`\epsilon_t\le3g`$. Otherwise $`6g\gt 1`$. Choose separate positive answers for each set as follows. Use one winning tail ball from a fixed sufficiently large [arithmetically accepting schedule](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/controls.md) for every queried nonisolate winner and a single edge component for each queried loser. Take disjoint copies on the prescribed centres and unused names. In a true square the cell incidences preclude adjacent degree-three vertices, so each copy fits $`b/4`$ names. Use the original induced ball itself as a component. It remains the required ball and has no isolate. Add name one and a path on the remaining names. There is ample room since $`bt\le n`$. The queried centres are not checked roots, and the empty order passes. Average over the partition stabilizer. This fallback asserts local validity only. If support in the input is required, use the small-error construction. An input consisting only of paths beside the isolate contains no winning nonisolate.

One can sum (4) on the given finite tables. A branch of the summation reads the original ordered answer, requests the still needed visible votes, and sums over distinct extra draws. Any overlap uses the same ballot. Include order comparisons in the input and sum the unspecified ones. There are at most $`n^{O_R(t)}`$ such labelled terms across the output at fixed radius. Indeed $`O_R(t)`$ named vertices, bounded incidences and one total preorder take $`O_R(t\log(n+2))`$ bits per record. No enumeration of full permutations is needed. The ratios of descending factorials take $`O_R(t\log(n+2))`$ bits per coefficient. Given explicit rational tables of at most $P$ bits per entry, even multiplying all relevant denominators and using ordinary exact arithmetic costs $`n^{O_R(t)}(P+1)^{O(1)}`$ bit operations. This is an upper bound on converting listed data. It gives no bound on finding the input laws or on arbitrary size decisions.

[Place.lean](Place.lean) verifies the finite cancellation for child weights given the matching fraction, the fresh-name identity, the sum of fresh charges and the discarded-mass bound under its unit loss. [named.py](named.py) tests auxiliary laws on seven nonisolates with named radius-one balls, a veto bit and order. It compares (4) with and without opposite draws, also testing a separate toy deletion rule. There were 276 visible, 270 fresh winner, 440 fresh loser and 424 isolate cases in the weighted comparison. Re-averaging over all 35 partitions matched 648 entries. In 84 comparisons normalization left positive restriction error. The finite controls do not implement the universal compiler. The use of its geometry and mean inequality, the full permutation arguments, positivity of local products and the transfer theorem are hand proofs.
