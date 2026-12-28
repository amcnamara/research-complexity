# Allowing the disjunction to change with the word

DECIDE · [Pair protocol](protocol.md) · [Finite checks](Singles.lean) · candidate for independent review

A fair comparison allows the **one** label test to select its row using the counted word too. The disjunction exponent stays at $`\chi=(1+\sigma)/2`$ in the range of (1). Thus the [gain with two labels](maps.md#choice-of-exponents) survives in the same observation model. The comparison uses exact labels and adversarial choices of intermediate **replies**. It needs no intermediate source fractions.

## What a cell observes

Use the positions, cell counts and exact supports of [the finite problem](protocol.md#fixed-positions-and-exact-labels), now with $`E=\Theta(W^{1-\gamma})`$. Fix every experiment before seeing the replies. For each outcome in a finite population at a cell, the positive test is an arbitrary disjunction of exact label bits, possibly a constant. Count the fraction of outcomes on which it succeeds. Force a zero at fractions at most $`1/3`$, a one at fractions at least $`2/3`$, and allow either reply in between independently at each cell. The only additional errors are arbitrary changes at up to $E$ common positions per input. The decoder has the layout and received bits. Require exact recovery of every support of size at most $d$.

For example take an arbitrary set of full or empty lengths and count binary words. Even if an alternative checks many incidences at **one** length, their joint truth on these inputs reduces to one label bit. This observation applies when only positive incidences are used, with no inspection of a source description or other dependence on the support. Variable choices among labels and arbitrary unions of alternatives are allowed. On the same full or empty instances, the pair construction uses at most two distinct labels per alternative, with no amplification error. It succeeds by (13) under these same conventions.

Take $`i\notin B`$, $`|B|\lt d`$. Compare supports $B$ and $`B\cup\{i\}`$. Their forced replies must conflict at cells in at least $`t=2E+1`$ different positions. Otherwise first make every compatible pair of replies agree, then [split the remaining positions](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/positions.md#the-distance-that-the-promise-supplies) into two allowed error sets. This would give a single received array. Monotonicity makes every forced conflict low on $B$ and high on the extension.

In one cell let $A$ be the success event on $B$, and $`X_j`$ the success event on the singleton $j$, including constant successes in both. For $`j\in B`$ we have $`X_j\subseteq A`$. The extension succeeds on $`A\cup X_i`$. Thus any conflicting cell has

```math
 \Pr(A)\le1/3,\qquad \Pr(A\cup X_i)\ge2/3,\qquad
 \Pr(X_i)\ge1/3,\qquad X_i\ne A. \qquad (34)
```

## No loss on counted words

If the outcomes are equally likely and number $`2^\ell`$, the number $`1/3`$ is unattainable. Put all labels with $`\Pr(X_j)\gt1/3`$ in **one fixed pool** per cell. At (34) it contains $i$ and no member of $B$. Thus the resulting ordinary disjunction layout satisfies the necessary separation against every set of fewer than $d$ competitors in the same $t$ positions. In particular [the two charges in (3) of the common-position proof](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/positions.md#two-necessary-charges-together) apply to $`V=mW`$ without changing a constant. This gives a necessary condition. The new pools need only exist for this counting argument.

## Equality at a third

Here is a version retaining the order bound even for arbitrary finite populations. Discard zero-weight outcomes. Call $j$ large if $`\Pr(X_j)\ge1/3`$. Give large labels the same color precisely when their events coincide. Call a cell available for $i$ against $B$ if $i$ is large, the large labels of $B$ have at most one color, and none has the color of $i$. Condition (34) implies availability. Indeed every large $`j\in B`$ has $`X_j=A`$ by containment and positive weights. Either of two reductions now works.

* Name each event class in a cell by a distinct $n$-bit string. Use both signs of each bit as disjunctions of the large labels with that bit value. At every conflict there is a side containing $i$ and avoiding $B$, even when the base has no large label. This preserves the positions at cost $`2n`$ per cell.
* For a constant cost in the bound, count availability directly. In **any** order of the labels, charge a cell at a step if available for the next label against all preceding ones. No cell is charged more than twice. The second charge requires two different colors, which preclude any third charge. Also, if unavailable, the cell stays unavailable after enlarging the base. At most two labels of the base suffice to witness this. Use none if $i$ is small, one for the same color, or two for two different colors.

Consequently

```math
 dt\le 2V,\qquad
 dt+\sum_{j=0}^{d-1}\left\lfloor\frac{d-1-j}{2}\right\rfloor\le 2V
 \quad\text{if }2\lfloor 2V/t\rfloor\le N . \qquad (35)
```

For the first bound take any $d$ labels in order. Each has at least $t$ available cells by the projected conflict requirement. For the second call a cell private to $i$ if available against all other labels together. Every private cell for a label gets charged at its step in any ordering of the universe, so at most $`\lfloor 2V/t\rfloor`$ labels have $t$ or more private cells. The first inequality and the room condition allow a choice of $d$ labels with fewer than $t$ each.

Order those labels. After $j$ steps let $u$ be the number of available cells for the next label. It is at least $t$. If below the corresponding summand $`t+\lfloor(d-1-j)/2\rfloor`$, choose $`u-t+1`$ available nonprivate cells. For each such cell add at most two other labels witnessing unavailability, possible by nonprivacy. The enlarged base has size at most $`j+2(u-t+1)\le d-1`$ and leaves fewer than $t$ available cells. This contradicts separation. Summing proves (35).

Here $`2V/t=O(N^{\sigma+\gamma})=o(N)`$. The sum of floors equals $`\lfloor(d-1)^2/4\rfloor`$. Hence $`d=O(\sqrt V)`$. Fixed disjunctions are a special case, so the [earlier sweep construction](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/positions.md#packing-a-sweep) attains the order. In particular changing the row with the word, on its own, cannot account for the exponent improvement.

[Singles.lean](Singles.lean) checks the event growth, dyadic strictness, the signed reduction and availability for equiweighted populations, the two-label blocking lemma, the impossibility of a third charge and the integer increment in (35). The passage to arbitrary positive weights and the global counting are hand arguments. No width bound for unrestricted deciders follows, even for full or empty sources. A decoder exploiting the generating machine need not face all these supports with the same observations.
