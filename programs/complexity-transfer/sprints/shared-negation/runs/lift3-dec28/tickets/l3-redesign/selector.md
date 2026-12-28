# The same decision with or without an address report

Use the [fixed experiment and physical basis](feedback.md) at `c060812c806717c8acbca153a2de1d39121b3dfc` throughout. Here is a counterexample to inferring an address report from **the answer and the full actual NOT transcript** of every cheap circuit. It also tests the price of a report needed by a particular selector once the designer can replace that selector and the consuming computation together.

## Two implementations

Set $`k=\lceil\log_2 P\rceil-16`$ and $`B=2^k`$. For every sufficiently large order on the fixed ordered split host with singleton charge, use any $j$-bit function $z$ of the $2v$ address bits given by an ordinary Boolean DAG of $g$ gates in the same basis. The following alternatives compute the very same total function of the ports, including on gap inputs.

| Width $w$ | Allowed report length $j$ | Physical size, including $k$ NOTs |
|---|---|---|
| 4 | $k-4$ | $2g+O(P^6)$ |
| 5 | $k-2$ | $2g+O(P^7)$ |

For each row of the table one implementation has the binary expansion of $z$ padded on the left to $k$ as its full word of NOT **inputs** on every coherent singleton input. Another uses $z=0$ and has an identically zero word there. Both use only the decision as output. Both fit $P^8$ eventually for $g\le P^8/3$. For example choosing $j$ distinct edges gives $2^j$ distinct words in the first circuit and one in the second. Even the full cube decision function and the circuit description in the second case are fixed across all those address choices.

The constant implementation can use the [reviewed width-four budget](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md) alone. No additional gate or NOT is needed to avoid the report. The zero information about address choices in this observed pair is minimal. This says nothing about optimal gate count. A receiver allowed to read the original ports can recover all the addresses directly.

## Construction and price

Take the [32-cycle grouping](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/independent.md) with $D\le 0.0009v$ crossing incidences. Each group has bounded size, so a monotone enumeration lists exactly the crossing strings extendible through its enabled tuples. The target $F$ asks for nonempty lists and a common crossing assignment in every list's binary affine hull. A coherent row supplies such an assignment. A covering column gives an affine equation after summing the local tests in each group, as internal edge tables cancel. Each equation persists on that hull. Summing across groups would give zero equal to the odd charge. This checks both closures. The same group partition and target are used in both circuits.

Let $R$ sum the local affine dimensions, zero for an empty list. The only change to the [rank recursion](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md) is to use

```math
R+wz
```

as score, **holding the original report fixed** through every recursive restriction. To obtain $z$ on arbitrary inputs, choose one endpoint per edge. At this endpoint OR the eight ports for each possible address bit separately. On singleton inputs these are the two polarities of the selected endpoint's bit. Compute both polarities for every gate of the report by De Morgan duality, exchanging wires at NOTs. This costs at most $28v+2g$ binary gates and no NOTs. On other inputs the two rails may be inconsistent. Only the positive outputs are used as binary digits, and their unsigned value always satisfies $0\le z\lt2^j$. No other meaning is assumed on these inputs.

Since $v\le4096B$, we have $D\le3.6864B$. At width four the shift is below $B/4$, at width five below $5B/4$. Thus $R+wz\lt wB$ in both cases, including at the last original rank. Thresholds of $z$ cost $O(P^2)$ together, for example by expanding its digits into a unary sum with wire multiplicities equal to the place values and using prefix threshold tables. The local rank thresholds cost $O(P^2)$ per call by testing affine independence on bounded groups and adding unary counts. All shifted thresholds needed at one call still cost $O(P^2)$, since for each nonnegative threshold $a$ we can use

```math
[R+wz\ge a]=\bigvee_{0\le i\lt 2^j}([z\ge i]\land [R\ge a-wi]),
```

using true below zero and false above the range. This uses the same original $z$ even when $R$ changes.

Run the balanced selector with $B$ leaves on the original shifted score. At each depth take the OR of each active flag AND its split test, negate the aggregate once, and use both signs for the child flags. There is a unique active node at each depth. The actual NOT-input word is therefore the binary leaf index $`\lfloor R/w\rfloor+z`$. This costs $k$ NOTs and $O(B)$ binary gates beyond the thresholds. All recursive calls share the original index through its one-hot leaf flags. Each call uses those flags to select thresholds at the same start $a$ equal to $w$ times that index.

For completeness, with current live-list indicator $N$ and remaining width $d$, implement

```math
N\land[R+wz\ge a]\land([R+wz\ge a+d]\lor F).
```

At width zero keep just the first two tests. Otherwise use the [two-sign consistency circuit](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-cap/review.md#from-boundary-incidences-to-paid-gates) for the inner answer. Its positive inputs test whether a list has a point outside a particular hyperplane. The absent tests give the affine equations defining the hulls. There are $O(P)$ possible tests and the two-sign circuit costs $O(P^3)$ binary gates by inserting equations into an echelon basis with $O(P)$ pivots of length $O(P)$ and keeping both signs. Use one shared child of width $d-1$ per different complemented test, intersecting its list with that hyperplane. Inside the interval, on a true input every true complement leaves the problem unchanged, so that child returns one even at the top endpoint. On a false input every false complement empties a list or drops the score by at least one and preserves falsity. That child returns zero. Monotonicity in the supplied signs proves the displayed formula by induction, with the outer guards handling the tails. The fixed offset preserves every drop. The root is always in range and computes $F$.

The recurrence is $O(P^2)$ at zero width and $O(P^3)$ plus $O(P)$ calls of one smaller width otherwise. This proves the prices above with every physical producer counted. The interval substitution traces back to [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) for Hamming weights. The affine rank, shared start and group bounds are from Lift2. The paired use of an arbitrary offset here is a candidate deduction.

## A necessary report if the rest is fixed

This change can matter even when the selector is in the output cone. For every coherent assignment form its singleton port word and flip the address at the **unobserved** end of one crossing edge only. Such an edge exists by connectivity and bounded group size at large order. Both inputs have live singleton group lists and rank zero. The same chosen endpoints give the same report. The original is positive. The changed word is negative, witnessed by slope one on that edge and zero elsewhere. Its two addressed contributions differ, so the offset demands after accounting for the charge are even and can be met on a spanning tree.

Any replacement selector returning a common leaf on this pair, for instance one seeing only the ranks and report, must select leaf $z$ if the consuming root guards stay fixed. A larger index rejects the positive at the lower guard. A smaller index accepts the negative at the upper guard. The inner computation cannot repair either error. In particular when $z$ projects onto $j$ freely varying bits, all $2^j$ leaf values are required in this design. Replacing the offset throughout by zero removes that requirement while preserving every answer. This separates a requirement of the consuming computation from a requirement of the task.

The counterexample excludes extraction from a single evaluation's answer and NOT values, even with input-independent advice, for any nonconstant report on the coherent rows. On the constant implementation all such observations agree. For uniform independent chosen address bits the best probability of guessing the whole $j$-bit report from those observations is $2^{-j}$. A fixed list needs all $2^j$ entries for zero error. This does not address new queries to the circuit, arbitrary positive wires, a different observation on the selected descending sequence, or a claim about NOT-minimal implementations only.

[Shift.lean](Shift.lean) checks the two capacity inequalities, the positive threshold expansion and the forced common leaf. [shift.py](shift.py) checks rank endpoints, selector words, shifted guards and opposite-answer pairs. The asymptotic construction and its gate count are hand proofs.
