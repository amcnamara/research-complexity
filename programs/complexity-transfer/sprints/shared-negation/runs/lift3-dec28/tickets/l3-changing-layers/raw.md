# Change the comparison on required inputs of both signs

This is an input-dependence test of [the full conversion](conversion.md). It keeps the fixed graph, labels, singleton charge, local pair and raw wires. It works for **any** supplied residual $G$ with $`k\le\lceil\ell\rceil`$, including the [reviewed whole-host circuit](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) used by restriction. It costs one more NOT to arrange the test in the original network, subject to the literal inequality below. No saving is inferred from this known example.

## A maximal negative with a positive release

Choose a simple path in the cubic core with more vertices than any tested neighborhood, but only $`O(\ell)`$ vertices. For existence, run depth-first search up to the time a quarter of this expanding core has finished. Every edge out of the finished set runs to the stack, which therefore has linear length by expansion and bounded degree. Take an initial segment of the required length. Only the supplied geometry is used here.

Make a word $n$ with all sixteen ports allowed away from the path. On the path allow exactly those stars satisfying the following rules, leaving the other incidences free.

* The first path edge is one at its first vertex.
* At an internal vertex the two path bits agree.
* The last path edge is zero at its last vertex.

This word belongs to $V$. Use table slopes one on the path and zero elsewhere. The indicated right sides sum to one over the binary field, as does the singleton charge. Their difference has even sum and is supplied by offsets common to the two ends of each edge, by elimination from the leaves of a spanning tree. Thus these are actual common two-entry tables.

There is a subtlety for an internal defect. A star with entering bit zero and leaving bit one cannot connect the first one to the last zero. In that case there need not be a coherent row. What suffices, and what holds for **every** additional star, is exclusion from $V$. Any covering table must vanish on differences of allowed stars at every vertex. Hence off-path slopes are zero, and at an internal path vertex the two slopes must be equal. A new star violating the local constraint forces all incident slopes zero there. Equality down the path makes every slope zero. Since every list is nonempty, all resulting right sides must be zero, contradicting their odd sum. Thus $n$ is maximal in $V$.

Select one particular release star at the last vertex with incoming one and all other bits zero. With this addition, taking one on the whole path and zero elsewhere gives a positive. We may remove arbitrary **nonzero** stars at off-path vertices in both versions. The unreleased words are still negative and the released ones still positive.

All these inputs belong to $Z$. Each tested neighborhood misses a path vertex. The observed portions of the path can satisfy both pins separately, using zero off the path. Thus the free-boundary tests pass. A response at the first vertex would have to put one on the first edge and propagate it at every internal vertex by membership in the direction space. Where the neighborhood omits a vertex, its incident path edges in this response must be zero by the support rule. The response cannot reach the last vertex. Hence $`F_-=0`$ throughout, including after release. This argument uses no lifting or degree assumption.

## Select a branch and split a conjunction

Let $M$ be the AND of the ports in $n$, and $J$ the OR of the other ports. Test the residual

```math
 G'=(M\land J)\lor\big(\neg M\land(G\lor M)\big).
```

For $M=0$ the answer is $G$. For $M=1$ the only possible required negative is $n$, and all required positives have $J=1$. This is a residual on the original remaining promise. If $G$ has $u$ binary gates and $k$ NOTs then $G'$ has $u+P+2$ binary gates and $k+1$ NOTs. The physical last NOT is on $M$. We deliberately included the OR with $M$ to exercise both polarities of the substitute on required inputs.

Partition the ports of $n$ into $q$ nonempty blocks, $`2\le q=o(P)`$. Form $M$ by AND within each block then AND across blocks, unchanged in price. Retain just the $k$ old NOTs of $G$ for comparison. Supply the complement of each block AND by [one group of vetoes](conversion.md#literal-cost), offset zero, budget $q$, and OR the supplied complements to replace $`\neg M`$. This is the same orientation procedure with $D=q-1$, $C=0$. Each substitute is essential in **this layout**. At $n$ forcing any one high causes false acceptance. At a released input with exactly one nonzero off-path star missing in its block, forcing that substitute low causes false rejection. Choose the blocks so each contains at least one such star. This tests both signs inside $Z$.

## Two actual collisions, one partition

Reserve one missing nonzero off-path star. Independently toggle a linear number of other nonzero off-path stars, keeping a linear number present outside this set. Consider only settings of the toggles with exactly half on, rounding down. Record the pair of old NOT words of length $k$ for $G$ at the unreleased and released versions of each setting. There are at most $`2^{2k}`$ pairs, polynomially many, while the middle level is exponential. Two different settings agree on **both** words. In each mode the two inputs have equal weight, hence equal $R$, and $M=0$ on both.

Make one differing toggle a singleton block. Make $q-2$ further singleton blocks out of the common present nonzero stars. The remaining block includes the permanently missing star. This fixes the circuit before use. The number of complete blocks differs by one between the two inputs, in **each** mode. Call that number $`\delta`$. The full old NOT word of $G'$ and $R$ coincide within each pair. The final interval history determines the integer

```math
 \mathcal A(p)+R+\delta
```

where $`\mathcal A`$ is the [weighted word score](https://github.com/amcnamara/research-complexity/blob/be92ba0c94c3661a3eb96aabe6df069bacb40972/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost/interval.md#separate-the-scales-of-the-cuts) and $p$ the retained padded word of $G$. For the direct selector at $k=0$ use just $`R+\delta`$. Thus a new physical NOT input differs in each pair. There is no expression for this new word as a function of the old word and rank, **even restricted to one required sign in the remaining promise**. This is why [the array obstruction](layers.md) cannot be used for the proposed conversion.

Choose $`q=\lfloor P/\ell^\beta\rfloor`$ for either $`\beta=1/2`$ or $`\beta=1`$. For $`H=\max(k,\lceil\log_2(m+q)\rceil)`$, the exact sufficient gates and NOTs for the conversion in this example are

```math
 u+P+2+(q-1)+Q+B+W+E+2\le P^8,\qquad H+3\,\mathbf1_{k\gt 0}.
```

The original price condition is $`u+k+P+3\le P^8`$. Here $Q$ counts just temporary gates of $G$. This tests both scales to infinity and the right $H$ if $k$ is at the chosen scale. The known unrestricted example meets the gate test but has only a constant NOT saving. The added branch is removable, and a compiler can also complement $M$ directly. The test establishes actual changed dependence and the invalidity of an inference from record equality. It supplies no necessity of these blocks for any other implementation.
