# Two kinds of direct coverage

Use the [block transfer (14)–(17)](blocks.md) with $`L=\log_2 r`$ and assume eventual ordinary polynomial native HC size. All the following old answers accept their stated low true words of weight $a$ and reject **every** false word through weight $`a+g`$. Apply [the reverse lift](reserve.md#in-the-other-direction) to win every lift of a covered word at **zero** negative price, including with the full positive count decoder. If such words comprise an inverse-polynomial fraction of the adversarial subfamily, this meets its coverage target. No change to the fixed outside or upper gap is made.

## Many nearby words

Fix any old word $C$ and

```math
1\le T\le 2^{A\sqrt L}
\qquad (18)
```

for fixed $A$. There is one polynomial entry covering every low true word within distance $T$ of $C$. Take $`B=\lceil 2T^2\rceil`$ blocks. For any given set of up to $T$ discrepancies, independent uniform block assignments place them in distinct blocks except with probability at most $`\binom T2/B\le 1/4`$. Some $`r+1`$ fixed partitions therefore work for all discrepancy sets, using the union bound over $`2^r`$. For each partition use the prediction test in (17) on the erased coordinates with predictor $C$ and $`D_0=g`$. When the discrepancies are separated, **every** union of at most $g$ erased blocks contains at most $g$ errors. The low word thus passes that partition. All answers are sound independently of separation. OR over the partitions.

One may also OR over polynomially many centres. This extends the radius of [the two-sided ball test of ROOT at 8606f12bf, (1)–(3)](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/near.md) for this particular gap by first using its block argument at a larger block count. For the zero or one centre the endpoint phenomenon is related to [SparseWindow, `exists_sparseBand`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.lean). The statement here allows a mixed centre at an arbitrary weight.

## A condition on competing cliques

Choose a family $`\mathcal A`$ of allowed $k$-sets of old vertices. Membership in it must have polynomial ordinary circuit size, uniformly bounded in degree. It may be all $k$-sets. Given a low word $x$, define the conflict set of $Q$ by

```math
F_x(Q)=\binom Q2\setminus x.
```

Let $`u_x(t)`$ be the number of **distinct unions** of these sets, taken over subfamilies of $`\mathcal A`$, of cardinality $t$. No short description of the union family is assumed. Call a true low word eligible when some allowed $Q$ has no conflict and, for fixed $`A,c\gt0`$,

```math
u_x(t)\le 2^{A t\sqrt L}
\quad\text{for every integer }t\gt cL .
\qquad (19)
```

One polynomial entry covers **all eligible low words**. In particular the old graph outside the useful witnesses need not be close to a single prediction. The entry does not test membership in the adversarial subfamily or the bound (19).

To prove this, take $`B=\lceil 2^{(A+2)\sqrt L}\rceil`$ blocks. For a fixed eligible word use a random partition as above. A particular $t$-set is hidden in a specified choice of at most $g$ blocks with probability at most $`(g/B)^t`$. Thus the probability that any conflict union of size above $`cL`$ is hidden in any such choice is at most

```math
(B+1)^g\sum_{t\gt cL}2^{A t\sqrt L}(g/B)^t=o(1).
\qquad (20)
```

The prefactor is $`2^{O(L)}`$ and the sum is at most $`2^{-\Omega(L^{3/2})}`$. Fix $`r+1`$ independent partitions collectively good for every eligible word, as in the first test.

For a given erasure $E$ and honest stable word $z$ outside it, form the set $R$ of erased edges belonging to at least one allowed $Q$ with **all its nonerased edges high**. On a low word the missing positions in $R$ are exactly the union of $`F_x(Q)`$ over those surviving choices. On a good partition this union has at most $`cL`$ positions for every erasure. Keeping all stable bits and only $R$ from the erased ones preserves the actual allowed witness. Apply the first test of [the local construction](blocks.md#a-sufficient-local-behavior) with $`D_0=\lceil cL\rceil`$. Its rejection is unconditional on (19), since it accepts only on truth of a subgraph. This is why the union quantity, as opposed to an individual near-clique count, enters the argument.

The ordinary cost of the flags for $R$ uses [the projection bound of TABLE at 9d3a41d80](https://github.com/amcnamara/research-complexity/blob/9d3a41d8038fe94252204b648d3453160c151214/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/count.md#a-fixed-circuit-for-approximate-sizes). Each flag is an existential predicate on a $v$-bit membership word with polynomial Boolean tests of membership, incidence, size and all nonerased requirements. A verifier of size and input length $P$ has a record graph of order $`O(P+r)`$ with fixed signs for parameters and free witness records. Gate consistency and the required output force the predicate. Padding to an even native order by singletons and isolates gives price $`O((P+r)^{2A_0}+P+r)`$ when ordinary native size has exponent $`A_0`$. Charge all $r$ flags and their duals per block test. This use of larger lengths requires the eventual ordinary premise. The number of surviving choices can be exponential without any enumeration of their names by the positive circuit.

## Example with no distinguished side

Let $`v=2k`$. Two disjoint $k$-cliques cover all vertices. Allow arbitrary additional cross edges of maximum cross degree at most $`k/4`$ and keep any one old weight. Neither the sides nor the choices of extra edges have to be given. Take all $k$-sets as allowed.

For each candidate $Q$ mark the vertices in its smaller side, breaking ties deterministically. Each marked vertex is incident in $Q$ to at least $`k/4`$ missing cross edges. Every conflict touches a marked vertex. In a union of size $t$ there are at most $`8t/k`$ distinct marked vertices, by counting endpoints. All edges in the union lie among at most $`(8t/k)v=16t`$ incident positions. A nonempty union has $`t\ge k/4`$. Taking even all $`2^v`$ choices of the marked set, then all subsets of its incident positions, gives $`u_x(t)\le 2^{24t}`$. This satisfies (19) eventually. Every mixed candidate has a conflict, so only the two sides are actual witnesses.

In the subfamily with no cross edges, a fixed $k$-set is a witness for exactly one of $`\binom{2k}k/2`$ graphs. A polynomial menu of fixed witnesses has exponentially small coverage there. Distinct graphs in that subfamily differ on at least $`4(k-1)`$ edges, since moving $j$ vertices each way changes $`4j(k-j)`$ pairs. Thus centres of radius (18) also cover at most one graph each eventually. This example distinguishes the sufficient conditions. No intrinsic difficulty of that subfamily is asserted.
