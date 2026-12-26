# Filtering twice on the promise

Use [the modified examples](bank.md) at synchronizations and after complete steps, with or without one deletion inside $C$. Allow all choices and labellings. The [earlier test (13)](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/control.md) now accepts a no obtained by deleting a main pair. Every remaining edge inside $`S\cup C`$ still sees the entire high clique of $S$ and the remainder in its closed common set. Both endpoints still meet the degree threshold. Every edge between $S$ and the stationary bank sees another high clique of the required size, since the stationary labels are complete. This adds more than the one lost edge.

## A different two-level test

Let $`h=s+66d`$. Define a positive map $`F_{t,k}`$ on arbitrary labelled graphs as follows. In the **current graph**, put

```math
\begin{aligned}
B_i &= [\deg(i)\ge t],\\[0pt]
A_i &= [\deg(i)\ge h-1]\land
   \left[\sum_{u\in N[i]}B_u\ge k\right],\\[0pt]
F_{t,k}(X)_{ij}&=x_{ij}\land A_i\land A_j .
\end{aligned}
\qquad (15)
```

Use closed neighborhoods. Every term is increasing under edge additions. Take

```math
X_1=F_{s+116d-1,s+64d}(X),\qquad
X_2=F_{h-1,h}(X_1),\qquad
R=\left[|E(X_2)|\ge\binom h2\right].
\qquad (16)
```

The extra operation is evaluation on the **filtered graph**. The original observations use degrees in $X$. In (16) degrees and neighborhoods are recomputed on $`X_1`$.

## Why it works on this promise

First take an intact example. In the first round the high labels are exactly $S$, the remainder and the stationary bank. Each remainder or stationary label has residual degree $`116d`$. All other active residual degrees are at most $`105d`$, since mains, helpers, matching and other bank vertices have at most $`93d`$ and the four support sets see at most $`64d,32d,18d,81d+24d`$ labels respectively. Members of $S$ have full degree $`s-1+704d`$.

The following labels pass the first round.

* All of $`S\cup C`$ see $S$ and the remainder in their closed neighborhoods. Helpers each miss a remainder group. The supports in this component fail the degree bound.
* Every stationary label and every member of the matching sides $P,Q$ sees $S$ and the entire stationary bank. Every variable position misses its forbidden stationary label. No private position sees the stationary bank.
* A support in the bank component can also pass if it sees every stationary label and has enough neighbors. Retain all such supports. No other label passes.

In $`X_1`$ the high labels for the second round are exactly $`S\cup C`$ and the stationary bank. Indeed $`S\cup C`$ is complete, and a stationary label sees at least $`s+64d-1+2d=h-1`$ neighbors. A matching label sees at most $`s+64d+d`$ neighbors. A surviving support sees at most $`s+64d`$. These last two bounds are strictly below $`h-1`$.

Only $`S\cup C`$ sees at least $h$ high labels in its closed neighborhood in $`X_1`$. The outside component sees at most $`s+64d`$. Consequently $`X_2`$ consists exactly of the clique on $`S\cup C`$ and isolated labels. On any promised deletion, by monotonicity the final edge set is a subset of that clique and the deleted edge cannot survive. Hence (16) is exact on this promise. In particular there is no need for an assumption about which labels survive a deletion.

## Price and limitation

Use a prefix count table of at most $`2m^2`$ binary positive gates for all thresholds on $m$ bits. One round needs degree tables, closed membership conjunctions, count tables, one conjunction per label and two per edge. The final threshold uses at most $`2n^2`$ more gates. Thus the joint price of (16) is at most

```math
2\big(2v(v-1)^2+v(v-1)+2v^3+v+2n\big)+2n^2 .
\qquad (17)
```

Allowing this composed comparison as one test gives two levels with an always-enabled raw guard named zero at level one and another named $n$ at level zero. The bit itself witnesses the nontrivial cut. This uses positive gates throughout, without an ordinary circuit assumption. On a graph consisting of just an isolated $h$-clique the first high set is empty, so (16) is zero on a yes and the only enabled name is too large. **Full-cube exactness remains open for this extension.** The promise result alone makes no claim that this particular Boolean function cannot be rewritten using other tests.
