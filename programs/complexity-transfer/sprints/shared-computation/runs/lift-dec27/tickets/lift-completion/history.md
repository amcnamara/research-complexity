# How much of the history has to agree?

[Low ambiguity at shared gates](ambiguity.md) · [Feasible labels under additional masks](paths.md)

A general binary rectangle DAG can be used here, including nodes whose rectangles extend beyond the union of incoming histories. The root is the full product of the two sides. The two children cover each parent and a fixed directional disagreement is valid throughout each sink. The cost $s$ counts physical vertices including sinks. No disjointness, containment in a parent, or formula presentation is assumed.

## Two independently chosen subgraphs

At an internal rectangle $`A\times B`$, one can choose an orientation once and for all. Either Alice can choose a child by her row and Bob may take both, or Bob can choose by his column and Alice may take both. A third option is to send both to one fixed child. In all three options each side remains in its corresponding coordinate set.

Indeed, first restrict the child rectangles to the parent. If either already covers the parent, take it. If both have full column set, the row sets cover and Alice can choose. Otherwise some child misses a column. Its sibling must cover that entire column and so has full row set. If the sibling misses a column too, both have full row set and Bob can choose. If it misses none it covers the parent. Empty rectangles are immaterial. This is the binary cover observation used in the [earlier mask conversion](https://github.com/amcnamara/research-complexity/blob/e641e4d04916179b8d32497e0cf31eded25a1612/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-linear/masks.md#the-circuit-from-a-graph).

Each player fixes all their choices independently and keeps the subgraph reachable from the root under those choices. Call these $`P_x,Q_y`$. Their intersection $H(x,y)$ has exactly one outgoing edge at each common nonsink. Count parallel wires separately and choose consistently by wire. There is exactly one directed path from the root in $H$ ending at a sink. A further common component may **start** at a merge reached by different histories. Ignoring directions, each component has one sink since adjacent vertices have the same eventual endpoint.

All statements also apply directly to a monotone circuit using a fixed family of accepting and rejecting proofs from [the assignment test](ambiguity.md). In either presentation each jointly present vertex and each jointly present edge gives a rectangle in the product, since the two membership tests are separate.

## Check a suffix of the history

Fix an integer $`q\ge0`$. A certificate consists of a directed path of exactly $q$ edges ending at a sink, or a whole root-to-sink path shorter than $q$. It matches if both separate subgraphs contain the entire path, including all vertices. In the zero-edge case check membership at the sink. The two histories before the starting vertex need not agree. This defines a rectangle contained in the specified sink, with its same label. The family covers the product by taking the final portion of the path from the root. Its number $`L_q`$ of rectangles satisfies

```math
L_q\le (s+1)2^q .
```

For each start there are at most $`2^q`$ binary edge strings of length $q$. Shorter complete paths use fewer than $`2^q`$ additional strings. The nonempty matches at a pair count the following **different objects**.

* Each vertex of $H$ whose unique forward path has length $q$ gives one matching certificate. Add one for the root if its path is shorter.
* The distinct matched sinks are the components containing at least one such path, together with the root component if its path is shorter. In particular many paths can give just one sink.
* Different matched sinks can still have the same rail label. A given label is counted once even across those components.

Let $`m_q`$ be the maximum number of matching certificates per pair and $`p_q`$ the maximum number of different matched rail labels. In the linear regime of the [supervisor's rank test](https://github.com/amcnamara/research-complexity/blob/bfd478c8547ada5013b0dc63926db799d98268de/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/2026-12-27-072445-hour-four.md#addendum-on-the-cost-of-overlap), with $`\beta`$ bounded below by a positive constant,

```math
m_q=\Omega\left(\frac{N}{q+\log_2(s+1)}\right),\qquad
p_q=\Omega\left(\frac{N}{(q+\log_2(s+1))^2}\right).
\qquad (27)
```

For the first bound, first-match interpolation on certificates from the addendum gives rank sum at most $`\sum_{j=1}^{m_q}\binom{L_q}j\le (L_q+1)^{m_q}`$. This assignment uses only **matched certificates**. For the second, apply (19) to their labels. It gives a nonnegative assignment to **legal rails** with log rank sum $`O(p_q(1+\log_2(L_q/p_q))^2)`$. Both sums must be exponential by (16). In particular, if $s$ is polynomial and $`q=O(\log N)`$, some pair still has $`\Omega(N/\log^2 N)`$ different labels in this test. All but possibly the single label of the root path must come from components outside the root component. Each such component contains a common directed path of length at least $q$. Paths in distinct components have no common vertex. Applying the same bounds just to columns on which every row has few matches gives an exponentially small exceptional column mass for sufficiently small constants. This last deduction concerns **fixed** independent choices of the two subgraphs.

In the opposite direction, for $q$ at least the maximum path length only a complete root path can match. The first bound then recovers a linear depth requirement. The relevant intermediate quantity in (27) is how much history needs to be checked before overlap can fall, even when there is already a unique common path starting at the root.

## Checking other features of a history

More generally, suppose each terminal has at most $`2^b`$ public certificates. Each certificate has a separate row test and column test requiring at least membership in that terminal, and for each pair some certificate passes. For example, both sides could check that they reach the terminal with a given $b$-bit string of observations of their histories, retaining the possibility that their unchecked parts differ. Then the same proof gives (27) with $b$ in place of $q$. If each terminal has at most one passing certificate on any pair, the **first** bound applies directly to the number of matched physical terminals. If a terminal may have many passing certificates, (19) still applies to the number of different matched terminals, using the raw terminal rectangle as its legal set. In that version one may return a raw terminal even when none of its narrower certificates passes.

For a polynomial graph, a bounded number of different surviving rail labels thus requires $`\Omega(\sqrt N)`$ bits of separate history tests per terminal in this sense. A bounded total number of passing certificates requires $`\Omega(N)`$ bits. These conclusions concern rectangle certificates with independent checks. Joint path following can evaluate a different predicate, as the [unique-history example](ambiguity.md#unique-joint-reach-does-not-give-the-same-conclusion) demonstrates.
