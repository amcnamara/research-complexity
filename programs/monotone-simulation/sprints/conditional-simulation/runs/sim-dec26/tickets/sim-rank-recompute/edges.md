# A single edge filter changes the promise result

Use the [new examples](graphs.md) at every synchronization and after every full step, allowing all histories, all labellings and either an intact core or one missing edge in $C$. The same result holds if the deletion is made at a synchronization. Write $`z=|Z|=66d-2`$.

## The earlier control

On the [previous family](https://github.com/amcnamara/research-complexity/blob/807a7bd6ea63fced0976bbfd851104892c861768/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-filtered/control.md#why-it-works-on-this-promise), two vertex rounds in [its equation (16)](https://github.com/amcnamara/research-complexity/blob/807a7bd6ea63fced0976bbfd851104892c861768/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-filtered/control.md#a-different-two-level-test) isolate the clique on intact inputs. On an isolated $h$-clique the first cutoff $`s+116d-1`$ exceeds every degree, so the test rejects a yes. On our new examples every active vertex has residual degree at least $`D-1`$, even allowing a deletion. Thus the first degree cutoff passes everywhere on the nonisolates. The closed counts are then degree plus one and both vertex rounds keep everything. A deletion still leaves more than $`\binom h2`$ edges. This failure is now on a no **within** the new promise.

## Filter each edge by its own common set

For any input graph $G$ and pair $i,j$, write $`L_{ij}=N_G(i)\cap N_G(j)`$ using open neighborhoods. Consider two monotone operations, each retaining a subset of the input edges. Here $T$ denotes an edge filter.

```math
\begin{aligned}
T(G)_{ij}&=x_{ij}\land [|L_{ij}|\ge h-2],\\[0pt]
A(G)_{ij}&=x_{ij}\land \left[|E(G[L_{ij}])|\ge\binom{h-2}{2}\right].
\end{aligned}
\qquad (16)
```

Both preserve every $h$-clique. Also $`A(G)\subseteq T(G)\subseteq G`$, and surviving edges of either have both ends of input degree at least $`h-1`$. On a present edge the second support counts four-cliques containing that edge. The sum of the bits of $A$ is a permitted final pair score using the cutoff zero. Preprocessing by $T$ is the new operation. The decision on an edge examines its **two rows together**.

On every intact example the following is exact.

```math
A(T(G))=A^2(G)=W_*,
\qquad (17)
```

where $`W_*`$ consists of the clique on $`S\cup C`$ and all present edges inside $`S\cup Z\cup P\cup Q`$ except for every partner edge between $P$ and $Q$. In particular the hole inside $Z$ remains. Here $P,Q$ denote whole actual sides.

## Upper bound for the second pass

For an active edge to survive $T$ requires at least $`H-2=66d-2`$ **active** common neighbors even allowing all of $S$. Let $U,V$ be the two supply sides, serving prefixes and the remaining clients respectively. The following counts are upper bounds, so we can include neighbors even when their own edge to the observer might fail.

* An edge between the supply sides has no active common neighbor. A $U$-client edge sees at most one component's $`32d`$ prefixes in common. For a $V$-client edge the common vertices must themselves be clients of $V$. A label in $Z$ sees at most $`z-1`$ of these, a core cyclic helper at most $`48d`$, and a private low or high label, matching cyclic helper or single private vertex sees none. Only edges from $V$ to the core remainder can survive among active supply incidences. This leaves residual degree at most $`64d`$ at any supply label.
* The private low and high labels, matching cyclic helpers and single private vertices now have at most $`5d`$ residual neighbors. Already at the first pass their edges to actual endpoints or prefixes fail. There is no shared supply, and the smaller row has at most $`5d`$ other active neighbors outside supply.
* A core prefix and a core cyclic helper have no common supply and at most $`48d`$ remainder, $`2d`$ main and $`6d`$ prefix neighbors in common. Thus they lose their edge. A core prefix has at most $`48d+2d+6d`$ residual neighbors left and a cyclic label at most $`48d+d`$.
* A matching prefix has, even before filtering, at most $`50d-2`$ neighbors in $Z$, $`2d`$ actual endpoints and $`6d+d/4`$ other prefixes. The last bound includes the possible extra leading joins between groups. The sum is less than $`H-2`$. No actual endpoint sees a supply label, so every matching prefix loses all actual endpoint edges and cannot itself reach residual degree $`H-1`$.

Only $`S,C,Z,P,Q`$ can therefore meet the required degree for the second pass. Moreover, **even the eliminated small rows cannot contribute** to the common set of a partner edge in $`T(G)`$. The private and matching prefix incidences just ruled out are absent, and each actual side is independent. So that common set is contained in $`S\cup Z`$, of size $`h-2`$ with one missing edge. The induced threshold fails. This proves $`A^2(G)\subseteq A(T(G))\subseteq W_*`$.

## Lower bound for the second pass

First, $`A(G)`$ keeps the clique and **all** present edges inside $`S\cup Z\cup P\cup Q`$, including partners.

1. Take an edge between $S$ and $Z$, between $S$ and an actual endpoint, within $Z$, or between $Z$ and an actual endpoint. It sees at least $`h-6`$ common labels in $`S\cup Z`$, even discarding both observers and both ends of the hole. At least five actual endpoints are common, since each has at least $`d/4`$ partners and every label of $`S\cup Z`$ sees both sides. Choose $`h-1`$ common labels with at most five actual endpoints. They miss at most eleven edges, one hole and at most ten among the five. The margin $`\binom{h-1}2-\binom{h-2}2=h-2`$ covers this.
2. A present partner edge sees all of $`S\cup Z`$ in common. It also sees at least one common prefix, since each endpoint sees the opposite lists and nonempty own segments. Its links to $S$ alone pay for the hole.

The first argument uses only edges guaranteed by this first pass, including the partners. Thus it applies again on $`A(G)`$. The clique also survives again. This proves (17).

## Exact counts and failures away from the promise

The weight in (17) is independent of the position and history.

```math
L_*=\binom h2+sz+\binom z2-1+2d(s+z).
\qquad (18)
```

One edge filter followed by the pair test $`[|E(A(T(G)))|\ge L_*]`$ therefore gives an exact promise bit. After a deletion the output is contained in the corresponding intact output and loses at least the deleted clique edge. The bit gives rank one on promised yes inputs with an always-enabled name zero, and rank zero on promised no inputs with an always-enabled name $n$. The one nontrivial cut uses the bit itself, so $`K=b=2`$ suffices. This threshold rejects an isolated $h$-clique.

A second test, $`[|E(A^4(G))|\ge\binom h2]`$, also works. In $`W_*`$ every actual endpoint has degree $`s+z=h-2`$ and thus loses all its edges in the third pass. In that output $Z$ has degree at most $`s+z-1=h-3`$ and loses all edges in the fourth. Exactly the clique remains on an intact input. This test preserves **every** yes, including isolated cliques.

Both tests accept false positives. On a balanced complete eight-partite graph with $`v=8m`$ and $`h=4m\gt8`$, the clique number is eight. Each edge sees six whole parts inducing $`15m^2`$ edges, enough for either filter. Both are fixed. For the first threshold at admissible sizes use $`L_*\le\binom{h+68d-2}{2}\lt\binom{5m}2\lt28m^2`$, the last quantity being the graph weight.

With the [binary positive counting table](price.md), bounds for one round are

```math
C_T=n(v+2v^2+1),\qquad C_A=n(4n+2n^2+1).
\qquad (19)
```

Use a conjunction of two bits per common label or five per candidate induced edge, then the count and the central gate. The two comparisons cost at most $`C_T+C_A+2n^2`$ and $`4C_A+2n^2`$ respectively, with free fan-out. Neither needs a small ordinary source. This separates the operations on this promise. A barrier for the richer edge preprocessing would need other examples or a different argument.
