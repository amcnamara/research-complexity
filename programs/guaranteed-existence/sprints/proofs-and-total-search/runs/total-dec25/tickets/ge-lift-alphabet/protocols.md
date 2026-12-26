# A fixed alphabet gives a linear communication gap

For each sufficiently large $h$, take the [single sparse graph and all its prefix clauses](sparse.md). A word has $`N=3|E(G)|`$ independent logical bits. Report **any** failed clause, with its site and index. This is total even without the prefixes since a perfect matching would cover an odd number of vertices. With prefixes, passing every clause would give a perfect matching. There are $`8|E(G)|-|V(G)|`$ labels, each fixing at most three bits. Every edge bit, prefix error and terminal error is included. Use either of the following two families of inputs, always with $k=66$.

| Scalar decoder | Alice bits | Bob bits | Worst bits to read one logical bit |
|---|---:|---:|---:|
| Full Index on $`m=2^k`$ addresses | $kN$ | $mN$ | $k+1$ |
| Parity of $k$ binary Index reads | $kN$ | $2kN$ | $2k$ |

In the second row the base problem first takes parities on disjoint groups of $k$ physical bits. Both rows use full product domains and exactly the same logical output rule. Each has its own input length $L$ given by the sum of its two columns of bit counts. In each row $`L=\Theta(h)`$, with very different constants.

**Result.** Separately for either row, for the same relation throughout all three costs, in [Göös, Kamath, Robere and Sokolov, ITCS 2019, Definitions 15–17](https://doi.org/10.4230/LIPIcs.ITCS.2019.38) (GKRS),

```math
\begin{aligned}
\mathrm{PPA}^{cc}(S)&=\Theta(\log L),\qquad
\mathrm{PPADS}^{cc}(S)=\Theta(\log L),\\[0pt]
\mathrm{PPAD}^{cc}(S)&=\Theta(L).
\end{aligned}
\qquad (F)
```

Here the symbols denote minimum cost. Count $`\log_2|W|+q`$ for an implicit graph on $W$ with fixed output per vertex and maximum deterministic communication $q$ for that vertex's proposals. Round up the logarithm for integer bit counts. All costs are worst case. Public graph data and orders can depend on the length. No random coins or free access to decoded bits. The sequence suffices for the asymptotics along the stated lengths. For a family on all equal party lengths $n$, choose $`h=\lfloor n/(63m)\rfloor`$ for full Index or $`h=\lfloor n/(126k)\rfloor`$ for binary Index, ignore padding, and handle the finitely many small lengths by a one-answer problem. Restriction to fixed padding preserves lower bounds.

## Two local protocols

Use a distinguished root and port vertices for individual wire ends at each site. Wires always run between distinct sites or to the root. A site here is a **whole vertex** of $G$. For its proposals read all incident edges and its own prefixes, at most twelve logical bits. The parties now agree on the ordered list of local failed clauses even on an inconsistent prefix word. For each local clause reserve two distinct vertices bearing its fixed label, and include two filler vertices. Ports, fillers and root can bear any public label as long as they never need to report. Use public orders to break every tie.

**PPADS.** Only sites $U,V$ are needed for the main component. Direct a permanent wire from each of the $h-1$ holes to a different pigeon. Supply the remaining pigeon by the root. Direct each edge of $B$ from its pigeon to its hole, active exactly when selected. The vacancy edges are read at the holes but carry no directed wires.

For a site with $i$ incoming and $j$ outgoing active wires, start paths at incoming ports and end them at outgoing ports. Append $`|i-j|`$ vertices to the shorter list. At a pigeon $i=1$ and $`0\le j\le3`$. Whenever unequal, some clause at that pigeon fails. At a hole $j=1$ and $`0\le i\le3`$. If $`i\ge2`$, even an arbitrary vacancy bit cannot repair the collision, so a clause there fails. In both situations use the reserved vertices of the first failure. At a hole with $i=0$ append a filler to the **start** list. This can produce a source at a completely legal hole. It never produces a sink there.

Pair lists in order, inserting every unused site vertex into the first path in public order. There is always a first path because of the permanent wire. All active ports acquire the missing half of their degree. All unused vertices have both predecessor and successor. Each regular sink reports a true label. The distinguished vertex is always a source and has an outgoing edge. At missing proposals use the vertex itself. There are no isolated vertices, so there is no mutual self-loop. Each external wire is proposed by both ends from its own shared logical bit or is permanent. Internal proposals agree by construction. Thus the mutual digraph is precisely the one described. The possible extra sources are allowed in Definition 16 and prevent using this argument for Definition 15.

**PPA.** Use all sites of $G$. Give every site one permanent wire by pairing sites arbitrarily, with the unpaired site connected to the root. This uses odd order. Give every edge of $G$ a separate wire, active on selection. If the active ports at a site including the permanent one have odd cardinality, the selected edge count there is even, so a local clause fails. Append a vertex for the first such label. Pair the now even list into undirected paths and insert all unused site vertices into the first path. This always exists. All ports have degree two. Exactly the appended vertices and root have degree one, and no vertex has degree zero. Two wires between the same sites use different ports. Each internal edge joins distinct local vertices. Both ends propose the same edge, as required in Definition 17.

**All outputs.** For either protocol include a separate three-cycle for **every** clause label, all three vertices bearing that label. Break one predetermined edge precisely on failure of the clause, checked locally. In PPADS orient the cycle consistently and use the missing-proposal rule. It then gives a sink. In PPA the broken cycle gives two degree-one vertices. Hence on each input the set of reportable labels equals the entire relation, including failures at sites ignored by the main directed component. The cycles can be omitted if only the usual correctness requirement is imposed.

These graphs have $O(h)$ vertices and $`q\le 12(k+1)`$ or $`q\le24k`$ in the two rows. This is the cost of local proposals, with no bound on path-following time. Conversely any correct protocol in either model needs a set of labels covering all logical words. A reportable vertex always exists by degree balance or parity, and every logical word is realizable. If the protocol has $r$ different fixed labels, query the union of their at most $3r$ logical variables. The resulting subcubes each refine some violation and give an identity of width at most $3r$ by summing them with unit weight. By (D), $`|W|\ge r\ge d/3=\Omega(N)`$. This proves both logarithmic lower bounds even without the extra cycles.

## A lower bound against arbitrary PPAD protocols

By [the rank calculation (C)](alphabet.md) and [the degree premise (D)](sparse.md), with $`\gamma=2^{-63}`$ and $`m=2^{66}`$ as the effective row alphabet in either case,

```math
\chi_{\mathbb F_3}(S)\ge (8/e)^d\ge 2^d .
```

This is exponential even over the reals by the same argument. The earlier dense family's eventual polynomial partitions over every fixed field are **lost** in this change of graph.

For any proposed PPAD graph, query each vertex's own proposals and the two proposed neighbors' proposals to check actual indegree and outdegree under mutuality, using at most $3q$ bits **per vertex**. A common leaf is a rectangle. Give it the integer weight

```math
1[v=v_*]+\deg^-(v)-\deg^+(v).
```

Outside the root, nonzero weight implies a source or sink. At the root it implies a sink or non-source, including the possibility of weight two. Thus every nonzero leaf carries its fixed valid label by Definition 15. On each input the sum over vertices is one. Reducing modulo three gives at most $`|W|2^{3q}`$ labelled rank-one terms. This is the signed endpoint argument of [GKRS Remark 9](https://doi.org/10.4230/LIPIcs.ITCS.2019.38) with an explicit cost for checking inconsistent proposals. Consequently $`\log_2|W|+q\ge d/3=\Omega(L)`$. The conclusion covers every redesign of the graph and every choice among simultaneous failed clauses.

For the matching upper bound just decode the logical word publicly, at most $L$ bits, and choose the first failed clause. Use the root and one directed three-cycle per label. Open the chosen cycle into a path and connect the root to its first vertex. Now only the last vertex must report, and it bears the chosen label. One can also open all other failing cycles without connecting them, giving only valid additional sources and sinks. This costs at most $`L+O(\log L)`$. Ordinary deterministic communication likewise has linear cost, since its leaf count also bounds the rank count from above.

The proof addresses the communication lift. It does not imply an ordinary class separation, a uniform construction of the graphs, an upper bound for the dense fixed-alphabet case, or a lower bound for plain binary Index on the unchanged sparse prefix clauses.
