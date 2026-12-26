# Matching can recover the input information it needs from fixed filters

**Decision for middle.** For perfect matching (PM), at any set of allowed graphic nullities, the [rank and parity interface](https://github.com/amcnamara/research-complexity/blob/74036c8437a524ba69a0c909c61bf316a9653d47/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-shift/shift.md#interface) in its version allowing positive functions of cycle data, with exactly-one vertex checks and arbitrary positive final logic has the full power of ordinary monotone circuits at polynomial size. This holds even with **no feedback and no extra parity masks**. The construction adds $`O(n^6)`$ binary gates to any ordinary positive circuit on the same promise. It is a relative simulation. It does not supply the starting circuit for a growing central interval.

If one counts only sites and gives away the final positive logic, $`n^2`$ sites suffice on the **whole cube**, even without the rank wires. In particular the paired first-drop bound for EVEN cannot hold for PM. The gate cost of combining answers is essential.

## Rules and costs

Use $`n\ge1`$ vertices per shore, independent edge bits $`x_e`$, and $`d(G)=|E(G)|-2n+c(G)`$ with isolates counted. A static site keeps an edge when $`x_e\land b_e`$ holds. Each $`b_e`$ can use arbitrary positive logic of restricted-nullity thresholds $`[d(G\cap R)\ge t]`$ on fixed sets $R$ and total edge count thresholds. The final positive logic can also read these thresholds. In the broader version of the interface, any positive function of the list of present simple cycles is an allowed signal. For the paid simulation this is a semantic constraint on the signal, with its positive implementation on the original graph charged in full. In a feedback version the filters may use earlier site bits as well.

At a site apply exactly-one local support at each vertex of the filtered graph. Each of the $`N=n^2`$ positions initially permits zero and permits one if retained. A check supports a value at a position if there is an allowed tuple with that value satisfying the check. Intersect the supports until stable and require every domain and every check to be nonempty. As before one may add parity checks on the chosen edge set, branching on both answers, with later masks depending on earlier guesses, taking the union of passing domains within a schedule and intersection across schedules. The construction here needs only vertex checks.

Count binary AND and OR, with arbitrary shared wires, constants, fan-out and depth. An ordinary positive DAG has no NOTs. A *paid* circuit charges all logic including the realization of the sites, their schedules, the filters and the decoder. This counts the actual DAG, including any sharing across sites. If individual rank thresholds are supplied for free they can also be implemented at polynomial overhead per distinct signal used. In a fixed order mark each retained edge whose ends were already connected. There are exactly $d$ marks since every other retained edge merges two components. Maintain connectivity for every vertex pair, adding paths via the new edge in either direction using the previous matrix. Each update costs $`O(n^2)`$ gates. Count the marks with prefix thresholds, using one OR and AND per threshold update. A restricted threshold thus costs $`O(n^4)`$ gates. Treating arbitrary functions of the entire rank list as free would be a different resource convention.

## The one-edge test

For each possible edge $e$ use a fixed filter deleting every other edge at the row of $e$. Denote its unmasked answer by $`p_e(G)`$. Pointwise,

```math
[\,e\text{ belongs to some perfect matching of }G\,]
\ \le\ p_e(G)\ \le\ x_e.
```

A perfect matching using $e$ survives the filter, and its own values support one another in every round. If $e$ is absent, the filtered row is empty and its check fails. No completeness of local support for arbitrary subgraphs is assumed. The left inequality can be strict.

Let $P$ be the graph of these $`n^2`$ output bits. It contains **every** perfect matching of $G$ and is a subgraph of $G$. For each paired yes graph $H$ and no graph $T$, choose a matching in $H$ and some edge of it missing from $T$. That site's answer drops from one to zero. Consequently a common list of $`n^2`$ fixed sites sees a drop on every pair, under any distribution. For example, if an argument only bounds the largest drop probability, this largest probability is at least $`1/n^2`$. With free positive combination the OR, over permutations, of the AND of their site bits decides PM exactly. Even the usual shared subset recurrence costs only $`O(n2^n)`$ combining gates, still exponential.

The tests alone may change nullity. For example the graph with rows `110`, `110`, `100` has a four-cycle but no matching and an isolated column. All sites reject. To preserve the promise, let $`C_e`$ indicate that $e$ lies on a cycle. This is a positive function of the allowed rank data since it is the OR over simple cycles through $e$ of the tests for positive nullity on that cycle. Its efficient gate implementation uses $`x_e`$ AND connectivity of the endpoints in $`G-e`$. This computes exactly the same cycle signal.

Define $Y$ by

```math
y_e=p_e(G)\lor C_e(G).
```

Then $`P\subseteq Y\subseteq G`$, and only bridges of $G$ may have been removed. A surviving original bridge stays a bridge because deletion cannot create another path. Each such deletion decreases the edge count and increases the component count by one. In particular

```math
d(Y)=d(G),\qquad \mathcal M(Y)=\mathcal M(G),
```

where $`\mathcal M`$ denotes the set of perfect matchings. In fact $`d(Y\cap R)=d(G\cap R)`$ for every fixed $R$, by the same proof. This argument does not claim preservation of total edge count. That count may still be read directly by the interface.

## Simulation

Feed $Y$ to any positive DAG $A$ correct on the specified nullities. Its output is correct on the original input. A vertex-only site costs $`O(N^2)`$ binary gates. Each strict round removes a permission out of $2N$, and all omitted-position tests in a round use $`O(N)`$ gates by sharing prefix and suffix attainable counts zero and one at each vertex. See [CHECK's independent cap verification](https://github.com/amcnamara/research-complexity/blob/9cfcb06b00ddaf331d80cb61cdf6ba888d435c12/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-bottom/review.md#why-local-checks-suffice-with-the-right-masks). The sites together cost $`O(n^6)`$. Per-edge reachability by transitive closure costs $`O(n^5)`$ in total. Share $A$ exactly as given.

For an unbounded site count argument one can also supply the entire rank list as abstract oracles. The efficient paid construction above uses the broader cycle-signal convention. There is a real difference if the positive decoder may instead read only a polynomial list of individual rank thresholds.

If feedback is allowed, the final answer itself may come from one more unmasked site. Gate every raw edge by $`A(Y)`$. At zero the empty graph fails, and for a required yes input the entire graph passes. No mask or depth restriction on **internal Boolean wiring** is needed for this last use. Conversely, every paid implementation, with or without feedback, is itself an ordinary positive DAG on the original variables. An input-independent finite distribution with pointwise success transfers with the same probability and the stated additive cost per outcome because $Y$ is deterministic and belongs to the same promise.

## A stricter syntax for the cycle input

Suppose a preprocessing circuit for $`C_e`$ may use only positive combinations of fixed restricted-nullity thresholds and total edge-count thresholds. For $`n\ge3`$ it needs at least $`((n-1)!)^2`$ distinct restrictions for this one bit on the full cube.

Compare any Hamiltonian cycle through $e$ with the complete bipartite graph missing $e$. The total edge count increases and $`C_e`$ drops. Thus some restricted threshold drops. Its edge set must contain the entire cycle, since every proper subset of a cycle is acyclic. Its threshold must be one. Removing $e$ from the restriction must leave a forest, which already contains the spanning path of the cycle minus $e$. No other edge can occur. So the restriction is uniquely the given cycle. There are $`((n-1)!)^2`$ choices, by orienting the fixed edge from its row to its column and ordering the remaining vertices of each shore independently.

This is a lower bound on computing **this auxiliary signal** from those replies alone. It gives no lower bound on computing the decision by other means, on a short band, or with additional site outputs. The one-edge pair argument works even in the stricter syntax and uses no rank queries at all.

## Effect on shifted intervals

The [hour-one projections](https://github.com/amcnamara/research-complexity/blob/bc4fd78957ffbffc9c9334210a157a9be69849d2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-052058-hour-01.md#why-the-shifted-case-remains-central) apply to the ordinary circuit before the simulation. Put $`c(n)=\lfloor n^2/8\rfloor`$. For any start $a$ on side $n$, use side $4n$, a disjoint connected pad on the extra $3n$ pairs, its diagonal in a spanning tree and $`c(4n)-a=2n^2-a`$ additional chords. There is room since $`(3n-1)^2\ge2n^2`$ and $`a\le(n-1)^2`$. Thus a positive upper bound at $`c(n)`$ transports to every starting nullity at the same span that fits. To go from edge weight to nullity first use the two extra rows and columns of that report. The added spanning tree contributes zero nullity and its two leaves force their partners. These are projections of positive circuits. For applying the interface again use the conversion on the desired nullity promise. The one-edge test by itself does not transport a weight promise.

The graph-only clearing argument in the [cap review](https://github.com/amcnamara/research-complexity/blob/9cfcb06b00ddaf331d80cb61cdf6ba888d435c12/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-bottom/review.md#independent-count-of-the-required-steps) needs at most $`\max(0,2D-1)`$ mask steps for absolute nullity at most $D$. A complete clearing by leaf and singleton-mask steps requires at least the initial nullity many masks since leaves preserve it and any edge deletion loses at most one. The simulation here never tries to clear the graph. It passes partial evidence to a positive decoder whose cost remains to be bounded.
