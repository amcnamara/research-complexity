# All charges on locally sparse regular hosts

**Claim.** Fix an integer $`d\ge4`$. On uniformly random labelled simple $d$-regular graphs on $N$ vertices, with probability tending to one as $N$ grows through admissible orders, **simultaneously for every odd charge**, the [product lower bound](positive.md) holds. This is an existence statement about hosts. The communication problem remains exact on every input pair. The deterministic argument below uses no random charges. It also gives examples with dense local subgraphs. An adverse four-regular family shows where this test can fail.

## A sufficient condition

Let $H$ be a simple $d$-regular edge expander with fixed positive expansion. Suppose for some constants $`\alpha\gt0`$ and $`0\lt\rho\lt1/16`$ every vertex set of size at most $`\alpha N`$ spans at most $`1+\rho`$ edges per vertex, counted once. The constants do not depend on $N$.

For large enough $N$ the graph is $d$-edge-connected. A smaller shore with cut size below $d$ would have bounded size by expansion and thus fall under the density condition. One vertex costs $d$ edges. At least two vertices would cost at least $`2(d-2-2\rho)\gt d-1`$ edges. In particular deleting a vertex leaves a connected graph, since otherwise the remaining components would each cost at least $d$ edges incident to the deleted vertex. The same holds on deleting two adjacent vertices since there are only $2d-2$ edges leaving that pair.

Fix an arbitrary odd effective charge $c$ and one vertex $r$. Take a uniform edge subset $F$ with boundary $`c\oplus\delta_r`$. Such subsets exist by path pairing. Let $R$ be the graph of zero edges, exactly those outside $F$, retaining all the vertices. Its degree parity vector $p$ is fixed since it is the parity vector of $H$ plus $`c\oplus\delta_r`$. Complementation is a bijection, so $R$ is uniform among the edge subsets with boundary $p$.

**One edge.** Each edge occurs with probability $1/2$ since it lies on a cycle and toggling that cycle preserves the boundary. Therefore the expected number of edges of $R$ is $dN/4$. For $`d\ge5`$ this already gives a realization with edge count minus vertex count at least $N/4$.

**Degree four.** Here the mean edge count is exactly $N$. Remove from $R$ all isolated vertices and all components consisting of one edge. Each removed component increases edges minus vertices by one. Write $L$ for the number of vertices of parity zero in $p$.

* At any vertex the four incident membership bits are uniform subject to its one parity. In fact, for any fixed local pattern of the correct parity, the remaining boundary on the connected outside is even and thus attainable. Any two such completion sets have the same size by translation by the symmetric difference of two completions. Hence a parity-zero vertex is isolated with probability $1/8$.
* At two adjacent vertices the seven incident bits are uniform subject to the two parities, by the same argument on the connected outside. There are $`2^5`$ choices, by first choosing the shared bit and then three bits of specified parity on each side. If both parities are one, exactly one choice gives an isolated edge. At least $2N-4L$ edges have both endpoints of parity one.

Consequently the graph $R'$ after these removals has

```math
\mathbb E\big[\lvert E(R')\rvert-\lvert V(R')\rvert\big]
\ \ge\ N-N+\frac{L}{8}+\frac{2N-4L}{32}=\frac N{16}.
```

This argument works even if the last lower estimate for the number of edges is negative. It needs no independence across different local events. There is a realization of $R'$ achieving at least this surplus, for **each** chosen $c,r$.

**Finding the expander.** In either case work with the surviving graph, with $`n'\le N`$ vertices and at least $n'+N/16$ edges. This is the setting of [Krivelevich, Finding and using expanders in locally sparse graphs, v2, Theorem 1](https://arxiv.org/pdf/1704.00465v2#page=3). Here is the needed edge version directly. Assume $`\alpha\lt1`$ by decreasing it. Split any current part of size above $`\alpha N`$ on a cut of expansion below $`\beta`$, counting only its surviving internal edges, or stop if no such cut exists in that part. Charge the deleted edges to the smaller side. Each vertex can be on the smaller side at most $`1+\lceil\log_2(1/\alpha)\rceil`$ times, since each such step halves the part size. Choose $`\beta\gt0`$ so that

```math
\beta\left(1+\lceil\log_2(1/\alpha)\rceil\right)\lt 1/16-\rho.
```

If all final parts had size at most $`\alpha N`$, at most $`(1+\rho)n'`$ edges would remain, contrary to the deletion budget. Thus the zero edges contain a $`\beta`$-expanding subgraph larger than $`\alpha N`$. Apply the first-hit construction of [positive.md](positive.md), with the degree and embedding premises stated there. This proves $`\log_2 s=\Omega_{d,h,\alpha,\rho}(N/\log N)`$ for vertex-only one-bit product on the full input space. Any fixed finite gadget with an odd two-by-two subtable inherits this conclusion by using its effective charge.

## Why almost every regular graph qualifies

Edge expansion with a fixed positive constant follows from [Friedman's theorem, Bordenave v4, Theorem 1](https://arxiv.org/pdf/1502.04482v4#page=2) as in [positive.md](positive.md). For completeness the local density estimate follows by a switching count in the uniform simple model.

For a specified list of $`\ell`$ distinct edges with $`\ell\le dN/8`$, its probability of being present is at most $`(2d/N)^\ell`$ for large enough $N$. To see this condition on any prefix with positive probability and consider the next edge $uv$. In each graph containing it choose a directed edge $ab$ outside the prefix, on disjoint endpoints, so that $ua$ and $vb$ are absent. Replace $uv,ab$ by $ua,vb$. There are at least $`dN-2\ell-O(d^2)\ge dN/2`$ choices, excluding the prefix, endpoint collisions and the two forbidden neighborhoods. A reverse operation has at most $`d^2`$ choices of neighbors of $u,v$. Double counting proves the bound at each step, hence also for the list.

For a set size $j$ put $`\ell=\lfloor(1+\rho)j\rfloor+1`$ and take $`\alpha`$ small enough for the list bound throughout. If $j$ vertices can span that many edges, a union bound over them and their $`\ell`$ edges gives

```math
\binom Nj \binom{\binom j2}{\ell}(2d/N)^\ell
\le (eN/j)^j(edj/N)^\ell
\le \left[C_d(j/N)^\rho\right]^j
```

for $`ed\alpha\lt1`$, with $`C_d=e(ed)^2`$. Decrease $`\alpha`$ further so that the bracket is at most $1/2$. Each fixed summand tends to zero and the tail is dominated by a summable geometric series. This establishes the claimed simultaneous result, since the graph condition makes no reference to the charge. The assignment $F$ and the embedding may depend on the charge.

## Dense local subgraphs with opposite outcomes for the transfer

**A sufficient replacement.** The residual criterion lifts through connected vertex blocks of bounded size if each has two edge-disjoint spanning trees. Take a quotient for which the criterion holds for every charge. In each block put the sum of its original charges on the quotient vertex. Solve there up to one defect, place that defect at a chosen physical vertex of the corresponding block, and copy the interblock edge bits. In each block the remaining mismatch has even sum. Route it using the first internal tree. The second tree is entirely zero. Any large expanding zero subgraph in the quotient lifts by replacing its vertices with these second trees and using the zero interblock links.

For clarity, expanding a graph of edge expansion $h$ and maximum degree $D$ into connected graphs of sizes from one to $K$ with one link per old edge gives edge expansion at least $1/(K(1+(D+1)/h))$. For a cut of size $k$, at most $k$ blocks split. Choose an arbitrary representative per block. The quotient cut of representatives has at most $(D+1)k$ crossings, including at most $Dk$ charged to split blocks. On the side containing fewer representatives there are at most $K((D+1)k/h+k)$ vertices. This also proves the claimed expansion of the lifted zero graph.

For example replace each vertex of a qualifying four-regular graph by a complete graph on four vertices and use one outside link per vertex of the block. Two edge-disjoint spanning paths exist since the complement of a four-vertex path in this complete graph is another path. The result is again simple and four-regular and fails the small-set inequality on every block, yet the same universal-in-charge bound applies.

**An adverse replacement.** Take an odd-order simple four-regular expander on $n$ vertices, available by the same spectral premise. For every edge $uv$, remove it and insert a disjoint copy of the complete graph on five vertices missing one edge. Connect its two deficient vertices to $u$ and $v$ respectively. This is a simple four-regular graph on $N=11n$ vertices. Put charge one at **every vertex**. Total charge is odd and each inserted block has odd total charge. If a cut has size $k$, the side with fewer old vertices has $`a\le k/h`$ of them since each old crossing costs at least one physical crossing on its private path. At most $4a$ inserted blocks touch those old vertices. Each other block meeting that side costs a crossing. The smaller shore therefore has at most $a+5(4a+k)$ vertices. The host family has fixed positive expansion.

In every one-defect assignment all but possibly one inserted block must have opposite values on the two links, by summing its five equations. A zero path cannot traverse such a block. Thus each zero component has at most two old vertices and bounded order. The residual criterion itself fails.

More strongly, the [fixed-decoder obstruction](obstruction.md) for [all single-sign gadgets](positive.md) survives. A global complement leaves charges unchanged at degree four. On any one inserted block the set of possible source vertices for fixed host vertex labels has size at most five. Even for complete wrong patterns the set has size at most $`5\cdot2^3=40`$. For a connected full Index source on more than 40 vertices, choose constant Bob tables giving a unique defect at an omitted vertex. Then **every** row passes throughout that block on this column. So the two boundary functions are opposite there, and the one-sign column repair makes them separated XOR on all pairs, agreeing with the true values whenever every vertex in that block passes.

Use the linear separated DAG on the graph with one formal charge-one insertion per old edge, using just the repaired boundary values. The total charge remains odd because each block was odd. The answer is an old vertex. Inspect all four neighboring blocks including their links on the original pair, using at most $`4\cdot11\cdot2L=88L`$ bits where each local letter has at most $L$ bits. If a block fails, output a failing vertex there. Otherwise the old vertex is a genuine defect. The transcript determines the full local pattern too. Including the fixed decoder gives at most $`8(3n)2^{88L+1}`$ nodes for the **source**. This remains a barrier to the transfer, without bounding host complexity from above.

For another boundary case take a simple cubic expander with charge one except at one vertex, so the total is odd. On any assignment with just one defect, outside at most two vertices the zero degree is at most two. No subgraph on linearly many vertices can have fixed positive edge expansion. After at most two vertices of degree at most three are removed, only paths and cycles remain, and a set of half the subgraph can be cut off using whole components and part of at most one further component, costing at most eight edges. This last observation concerns only the residual criterion.

## Verification limits

Run `python3 -B surplus.py` here. [The finite check](surplus.py) enumerates all edge subsets on the complete graph of order five, the octahedral graph and the complete bipartite graph with four vertices per part. There are respectively 16, 32 and 128 parity classes. It verifies the conditional mean edge, isolate, isolated-pair and surplus estimates class by class. On the two-link block it checks 2,048 assignments, of which 64 satisfy the five all-one charges, all with opposite links. These checks do not establish the asymptotic hypotheses or lower bound. The uniform regular result and the replacement arguments are hand deductions, with the external degree and embedding assumptions of [positive.md](positive.md). Literature priority for the combination is unresolved.
