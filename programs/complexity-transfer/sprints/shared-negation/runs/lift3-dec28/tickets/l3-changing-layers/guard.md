# A single count for the local flags and the required literals

**MERGE · reuse · candidate.** Use the [shared-negation brief](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md), [remaining promise](https://github.com/amcnamara/research-complexity/blob/650a92ed60cd5d5a827a8dcf55d6049786919779/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-000129-remaining.md) and [checked pair](https://github.com/amcnamara/research-complexity/blob/e19221cea2f5b9a84a12e56f9555f32cd008740c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md). At each sufficiently large order fix the ordered split family with first-core singleton charge. On $P=16v$ ports, $U$ consists of supersets of coherent address rows, $V$ of subsets of allowed words of common two-entry edge tables with the prescribed parities. Keep zero error on both full closures. Size charges physical binary AND, OR and unary NOT gates once, including complements at inputs. Constants, wires, fan-out, depth and inputs are free. All circuits are deterministic and nonuniform.

Use the original fixed logarithmic scale with $`\ell=\log_2 P`$, $`w=\lfloor c\ell\rfloor`$, $`R=\lfloor |x|/w\rfloor`$, $`m=1+\lfloor P/w\rfloor`$ and $`k_0=\lceil\log_2 m\rceil`$. The local pair has $`F_+|_U=1`$ and $`F_-|_V=0`$. Keep its raw unary thresholds of $R$, its local computations and its decoding given the final rank flags. Write $`B=O(P^{7/2})`$ for this binary price after removing the selector. No other data are supplied. A circuit $G$ of size $`s=u+k\le P^8`$ with $u$ binary gates and $`k\le\lceil\ell\rceil`$ NOTs need be correct only on $U,V$ intersected with

```math
 Z=\{x:(F_-(x),F_+(x))=(0,1)\}.
```

Write $`h=\max(k,k_0)`$. The construction below avoids evaluating **any** comparison of the original NOT-input word with a tentative word. It allows many equally expensive adjacent layers, arbitrary fan-out and changing subsets of the earlier NOTs. Its additional hypothesis concerns the signals needed to justify just the signed answer.

## Expose the requested complements

Choose up to $q=O(P)$ positive observations $`z_i`$ as inputs to the signed part of the circuit. Each observation is computed from raw wires by the positive part. Taking all raw ports works syntactically. Keep the positive part once. In the signed part keep both polarities of each binary gate by AND/OR duality, swapping polarities at each NOT. Keep the original orientation of every binary gate, and charge $`D\le u`$ more for the opposite orientations in use. This is still a shared graph. Write $`H_x(y)`$ for the resulting output with a separate positive slot $`y_i`$ for the complement of $`z_i`$. It is monotone in these slots. With $`y_i=1-z_i`$ it gives $G(x)$. The transformation also works whenever a positive circuit $H$ of known price with these slots is supplied directly.

On each $`x\in U\cap Z`$ choose a subset of slots actually equal to one in the correct substitution whose being one suffices for acceptance, holding all positive observations fixed. On $`x\in V\cap Z`$ choose a subset actually zero whose being zero suffices for rejection. For instance all the corresponding ones or zeros suffice by monotonicity. Smaller choices follow a certificate at the output, retaining both predecessors of a true AND or false OR and one sufficient predecessor at the other gates. An occurrence with many consumers is still one slot. No certificate is computed at run time.

Let $`T=\sum_i z_i`$. For slot $i$ let $`A_i`$ contain the pairs $(R,T)$ from positive demands for one in this slot, and $`B_i`$ those from negative demands for zero. The two lists need only contain the actual demands. Arbitrary overestimates with $`t\lt q`$ on the positive list and $`t\gt 0`$ on the negative list give sufficient tests too.

## Count conflicts on a grid

On all cells $`0\le r\lt m`$, $`0\le t\le q`$ form the smallest nonnegative integer label $a(r,t)$ subject to these rules.

1. Labels are nondecreasing in $t$ and strictly increase in $r$ at fixed $t$.
2. If $`(r,t)\in A_i`$, $`(r,b)\in B_i`$ and $`t\lt b`$, then $`a(r,t)\lt a(r,b)`$.

Compute by longest paths, giving vertical edges weight one, horizontal edges zero and each extra edge in rule 2 weight one. Put $J=1+a(m-1,q)$. Then $`m\le J\le m+q`$ since $r+t$ works. Only the compatible sequence of horizontal conflicts matters. For example if all extra edges at row $r$ cross one cut between consecutive counts, a path uses at most one such edge there and $`J\le 2m`$. This permits arbitrarily many different interacting slots. Boundedly many cuts hitting those edges per row give $J=O(m)$ likewise.

**Sufficient condition.** If $`J=O(2^h)`$, there is a full separator at $`\lceil\log_2 J\rceil\le h+O(1)`$ NOTs and total size

```math
 u+D+O(P^{7/2})\le 2s+o(P^8).
```

In particular this works unconditionally in the dependence patterns when $`q=O(2^h)`$, even if the $`z_i`$ depend on all raw ports collectively. At larger $q$ the demand condition may still work. There is no assumption here that $G$ can use such few observations or has small $J$ in general.

## Build the circuit

Use the positive counts $T$ and $`T_i=\sum_{j\ne i}z_j`$, and give the selector the unary cuts of $Y=a(R,T)$. For threshold $l$ form the OR of

```math
 [R\ge r]\land[T\ge t]\land[a(r,t)\ge l]
```

over all grid cells. The last comparison is a constant. The formula follows by monotonicity and the actual cell. Select a unique $Y$ flag using the [positive threshold tree with one NOT per depth](https://github.com/amcnamara/research-complexity/blob/be92ba0c94c3661a3eb96aabe6df069bacb40972/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost/price.md#flags-and-lookups). At a fixed depth aggregate the active-node flags AND their respective upper split tests by OR. Take that aggregate and its one physical complement to route the next two children of each node. Padded split tests are constant zero. This produces one-hot flags from the root flag one.

For every row $r$ output the OR over $t$ of

```math
 [Y=a(r,t)]\land[R\ge r]\land[T\ge t].
```

A selected corner is dominated by the actual cell, so equal levels force equal rows by the strict vertical condition. The actual corner works. This supplies precisely the old rank flags on **all** inputs, including the partial last interval.

For each $i$ use as $`y_i`$ the OR over $`(r,t)\in A_i`$ of

```math
 [Y=a(r,t)]\land[R\ge r]\land[T_i\ge t].
```

On a positive demanding this slot, $`z_i=0`$ and its own term fires. On a negative demanding this slot, $`z_i=1`$. A firing term would have $`t\le T_i\lt T`$, forcing $r=R$ by vertical strictness and then $`a(r,t)\lt a(R,T)`$ by the conflict rule. This contradicts the selected flag. No condition is needed on any other slot. By the chosen sufficiency witnesses the signed part therefore gives the right answer on $Z$ where required. Return

```math
 F_-\lor(F_+\land H_x(y)).
```

On either required sign any word outside $Z$ is settled by the local pair. All negative slots can be inconsistent there. Neither the occurrences in the interior of $G$ nor its answers on those words have to be preserved.

## Literal price

Let $K=m(q+1)$, $`N=2^{\lceil\log_2 J\rceil}`$. Use square threshold tables with two binary gates per cell, updating by OR of the old entry and the conjunction of the new bit with the previous lower entry. Use free constants for thresholds past the end. Precompute all $K$ corners $`[R\ge r]\land[T\ge t]`$. Even terms with zero constants are charged. The price beyond $B,u,D$ and the final two gates is

```math
 \begin{aligned}
 E={}&2q^2+2q(q-1)^2 + K+(J-1)(2K-1)\\[0pt]
 &+4(N-1)+2K-m+\sum_{i:A_i\ne\varnothing}(3|A_i|-1).
 \end{aligned}
```

The selector costs $4(N-1)$ **including** its NOTs. It pays one AND per candidate, an OR tree, one NOT and two ANDs per parent at each depth. Equalities to constants use its flags. The next term returns all $m$ old flags. Empty disjunctions are free zero. The total $E$ is $`O(P^3)`$ even with a separate table excluding each input. Thus the literal condition for this layout is

```math
 P^8-s\ \ge\ B+D+E+2-k .
```

If an observation bank has to be added to the original circuit, include its positive cost too. At $`s=o(P^8)`$ the displayed upper fits eventually under the stated hypothesis. At saturation the exact test still matters.

## A failure on the actual remaining promise

The [mixed path face](https://github.com/amcnamara/research-complexity/blob/be92ba0c94c3661a3eb96aabe6df069bacb40972/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost/paths.md) provides a short test under its packing assumptions. Use just one locked and one free piece of logarithmic size. Make the free piece fail. As the locked piece succeeds or fails the required sign changes, with $`(F_-,F_+)=(0,1)`$ in both cases. Leave the other vertices at zero stars. Choose a linear number of unused core vertices outside the paths and adjacent to a different unused core vertex. This is possible because the core is cubic and only logarithmically many of its vertices were used. At each chosen vertex allow an extra port, controlled independently, with a one on one such edge and zero elsewhere. The zero choices still give local solutions outside the pieces. Restricting any solution or response to the original components is unaffected since the extra ports never touch them. A failed locked task still gives a negative by affine inconsistency. The free anchor still lacks a supported response. Thus all completions stay in $Z$. The two fixed payloads differ in weight by $`O(\ell)`$. Their attainable weight intervals still overlap for $`\Omega(P)`$ consecutive weights even if a designated extra bit $z$ is required absent on positives and present on negatives.

Take the raw observations, $q=P$, and replace the residual by the identical Boolean function written as

```math
 (\neg z\lor z)\land\big(G\lor(z\land\neg z)\big) .
```

This adds four binary gates and one shared NOT if a fresh copy is charged. On the indicated positives the negative slot for $z$ has to be one. On the indicated negatives it has to be zero. This holds even for semantic certificates because its opposite value alone forces failure of the formula. Therefore every consecutive pair of these weights **in a common rank** forces a strict horizontal increase. There are $`\Omega(P)`$ such pairs since $m=o(P)$. Vertical edges connect the rows along the nondecreasing counts, so $`J=\Omega(P)`$. With a growing saving this violates the sufficient height bound. The example is conditional on room for the extra gates when a particular residual cap is imposed.

This is a failure of that representation. Removing the redundant expression restores the old decision. It makes no assertion about the height after doing so. The same test rules out inverting **all raw ports exactly on the residual** at low height in this scheme. It leaves different observations and implementations free.

[Guard.lean](Guard.lean) proves row recovery, exclusion at a negative obligation, the proof-set implication and the final Boolean combination. [guard.py](guard.py) checks the physical construction and the one-sided rules. The full circuit and graph arguments are by hand.
