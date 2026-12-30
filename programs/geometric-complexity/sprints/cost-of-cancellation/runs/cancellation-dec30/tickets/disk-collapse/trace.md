# What a marked disk costs to trace

**Candidate, MORSE.** Requiring the two parts of every transported mark separately can cost quadratically many binary maxima, even with the original readings supplied, arbitrary real affine gates, full sharing and an optimal collapse order. The same substitutions preserve every whole reading. This distinction matters even on a strip of triangles where retaining all original prices costs only linear work.

## Which readings are required?

Glue $m\ge 1$ triangles in a chain. Triangle $T_i$ has vertices $i-1,i,i+1$ for $1\le i\le m$. Write $r_j$ for the edge from $j$ to $j+1$ and $b_i$ for the edge from $i-1$ to $i+1$. Each new triangle meets the preceding union in the boundary edge $r_{i-1}$ and its endpoints, and uses a new vertex. The union is a simplicial disk with bounded degree. The $b$ edges form its two outer rails. Mark every vertex and edge. Evaluate vertices by arbitrary bits $x_j$, and edges by XOR of their ends. Use the same letters for the readings. In particular

```math
b_i = r_{i-1} \oplus r_i .
```

Fix a legal order of $m$ elementary triangle collapses independently of the bits. Each deletes a triangle and one edge called the pivot, contained in no other remaining triangle. Retain all vertices. At every step substitute the other two edges for that pivot in **every** original edge mark, using mod-two chains. This routes the old edge around the deleted triangle. Its whole reading is still the XOR of its original endpoints. Evaluate every surviving edge on the same $x$, including at the common edge of two pieces. One may also reconstruct deleted readings uniquely in reverse order.

Split each transported chain into its remaining $r$ edges and remaining $b$ edges. The **report** requires the XOR within each part separately, after every step for every mark. An empty part reads zero. The vertex marks never change. This is a particular extra output requirement. An ordinary collapse does not require it.

Fix exactly $g$ side pivots, meaning pivots of type $b$, with $0\le g\le m$. Thus $g=0$ preserves the two rails pointwise, and increasing $g$ permits changes to them. Their locations, the other pivots and the order are all free. The input to a deterministic reporting circuit is the **complete original vector** of vertex and edge readings on one configuration. One graph must return all required readings exactly on every such input. Charge each physical binary maximum once. Real signed affine gates, constants, skips and reuse are free for this count. There is no oracle for parity.

## Sharp minimum

Put $C(t)=\binom t2$ and let $F(s,k)$ be the least sum of $C$ on $k$ nonnegative integers of sum $s$. Moving one unit from a larger to a smaller entry when the difference is at least two reduces the sum. Hence for $s=kq+d$ and $0\le d\lt k$,

```math
F(s,k)=kC(q)+dq .
```

**Theorem.** Write $z_+=\max(z,0)$. The minimum number of physical binary maxima, optimized over all legal orders with exactly $g$ side pivots, is

```math
M(m,g)=(m-g-2)_+ + F\big((m-2)_+,2g+2\big). \qquad (1)
```

This also holds if at most $g$ side pivots are allowed, since the expression is nonincreasing. With both rails fixed the minimum is $F(m,2)$, attained by peeling from both ends to a middle edge. Fixing $r_m$ as well forces a single direction and costs $C(m)$. With unrestricted side pivots one can pay zero even for this report. Taking every $b_i$ as pivot leaves all crossings intact.

### Why real rank prices the merged outputs exactly

In independent binary coordinates $x_0,r_0,b_1,\ldots,b_m$ one recovers the successive $r_i$ and then the $x_i$. Every reading in the report is a parity. Distinct nonzero parity functions on a full binary cube are linearly independent over the reals modulo constants. Indeed, replace each parity $p$ by $1-2p$. The resulting signs have mean zero and pairwise inner product zero under uniform input, by flipping a bit of the nonempty difference. This includes the constant sign as a separate orthogonal vector.

All nonempty parities of the $b_i$ alone involving at least two indices are therefore independent modulo the real affine span of the raw readings. Each $x_j$ involves $x_0$ and each $r_j$ involves $r_0$. A singleton $b_i$ is already given. The two parts of each transported mark are either raw readings, zero or parities of the $b_i$ alone, as detailed below. Each binary maximum adds at most one dimension to the span of the scalar functions available on the input set. Arbitrary affine recoding among those functions is harmless. Thus each *distinct* new parity costs at least one maximum even if different reporting times share arbitrary intermediates.

The count is also sufficient. When a part changes by one side reading, its new bit is the absolute difference of two known bits. Use $\max(p-q,q-p)$ once and share the result wherever that parity occurs. A pair of crossings can likewise be read by one such gate on the supplied raw bits. At the initial split of a side pivot its two crossings already XOR to a supplied bit. This accounts for every move below. The number of gates here refers to explicitly emitted bits, with no restriction on the graph between them.

Every new gate uses constant fan-in and coefficients in $`\{0,1,-1\}`$. On the optimal order, evaluation depth is at most $m$ nonlinear layers. If every position is named, the report has $2m(2m+1)$ edge output slots, even when most are copied. Listing the substitutions and routing every slot explicitly takes $O(m^2)$ records and $O(m^2\log(m+2))$ indexed bits. One can assign an identifier at first occurrence using the interval endpoints and possible missing index below. Sorting these keys with their times and keeping the first producer gives a polynomial-time printer.

**Approximation test.** If each output bit has root mean square error at most $\epsilon\lt 1/2$ under uniform $x$, the report still needs at least $(1-4\epsilon^2)M(m,g)$ physical maxima. Project onto the orthogonal complement of the raw affine span. The projected new target signs are orthonormal and the projected available functions span at most as many dimensions as maxima. Each target sign lies within $2\epsilon$ of this subspace, so the squared norms of their projections onto it sum to at least $(1-4\epsilon^2)$ times their count. That sum is at most the dimension by Bessel's inequality. This argument concerns numerical outputs before any rounding.

### What every collapse order does

Use a path with nodes $r_0,\ldots,r_m$. At $T_i$ draw an arrow from the pivot crossing to the other crossing, or cut the link if the pivot is $b_i$. Call such a cut a gap. No node has two outgoing arrows. Each remaining component is a path with one sink, possibly just one node. Arrows on both sides run toward that sink. Call the directed paths on either side its arms, allowing length zero.

Consecutive arrows on one arm must be executed in their directed order. The next pivot is still incident with the preceding triangle until that triangle goes. A gap must be removed before either incident arm can move at its end. Conversely, remove all gaps first. Then any interleaving of the arms respecting their internal orders is legal, since each pivot crossing has lost its only other possible triangle. This realizes any nonnegative arm lengths totaling $m-g$ on $g+1$ components.

* **Crossing marks.** A mark starting at a node on an arm travels to the current front of that arm. Its crossing part reads that front node. Its side part is the parity of the interval of links traversed. Over the entire order every nonempty subinterval of the arm occurs, by starting at its first node and stopping immediately after traversing its last link. Singleton intervals are free. An arm of length $t$ contributes $C(t)$ new parities, all distinct across arms.
* **Side marks that never pivot.** Their parts stay zero and the original bit.
* **Side mark at a gap.** Say $b_i$ was the pivot. The incident arms have lengths $u,v$ leading away from the gap toward their sinks. After $s,t$ moves on those arms the crossing part reads $r_{i-1-s}\oplus r_{i+t}$. In side coordinates this is the contiguous interval from $i-s$ to $i+t$, inclusive. The side part is that same interval with $i$ deleted. This identity also covers a missing arm. It shows explicitly how the XOR of the two parts stays $b_i$.

The crossing part at a gap gives $u+v$ new intervals, each containing exactly that gap and growing strictly at each move. They cannot duplicate an arm interval or an interval at a different gap. The side part with just one active arm has already been charged on that arm. Once both distances are positive the two nonempty intervals have a unique missing index $i$ between them. They identify the gap and the distances. None duplicates a connected interval or a report at another gap.

The least number of moves ending with both distances positive is $\min(u,v)$. At most $\max(u,v)$ initial moves can stay on the axes. Finishing the longer arm first attains the bound. Every arm abuts at most one gap at its starting end, so these choices can be made simultaneously. Interleaving distant moves only repeats readings.

### Choosing the gaps

The two exterior arms pay $C$ of their respective lengths. Each gap and its two incident arms together pay

```math
C(u)+C(v)+u+v+\min(u,v)
=C(\max(u,v)+1)+C(\min(u,v)+2)-1 . \qquad (2)
```

Keep the exterior lengths unchanged and replace each interior pair by the two shifted lengths on the right. The $k=2g+2$ entries now have sum $m+2g$. Hence the cost is at least $F(m+2g,k)-g$.

For $m\ge g+2$ a balanced list attains this bound. All entries are at least one. At least $g$ of them are at least two, because the excess over $k$ is $m-2\ge g$. Assign one such entry $B$ to each gap as its second shifted length, and any other unused entry $A$ as its first. Then $A-1\ge B-2\ge0$ by balance. Use these as the actual incident lengths. Leave the two remaining entries on the exterior. This works even when some components consist of a single crossing. Subtracting one from every balanced entry gives $F(m+2g,k)=F(m-2,k)+m-2$, proving (1) in this case. If $m\lt g+2$, put the at most one remaining link on an exterior arm. The cost is zero, also as in (1).

In particular no sublinear budget $g=o(m)$ makes this report linear. Indeed $F(s,k)\ge s^2/(2k)-s/2$. Choosing a fixed positive fraction of the links as gaps suffices for linear cost. These statements concern the chosen split. Even with **no gaps**, a table of pivot substitutions represents all whole marks with $m$ binary rules, written in reverse dependency order. On a final tree with its remaining edge bits, reversing each rule once costs at most $m$ binary maxima to recover the entire original edge vector. With the original bits supplied, whole readings simply persist.

## Verification and scope

[trace.py](trace.py) enumerates free faces directly and substitutes in the mod-two chains of all marks. It merges complete truth tables, checks whole readings, checks signed orthogonality by integer counts and minimizes over orders. For $m=1,\ldots,6$ the numbers of legal sequences are $3,12,66,480,4368,47712$. At six triangles the minimum by increasing $g$ is $6,3,2,1,0,0,0$. These finite tests use no choice of arm decomposition.

[Gap.lean](Gap.lean) verifies the lower bound and attainment for the two-arm walk, the shift in (2) and a supporting-line inequality for the whole list. For every natural $q$ it proves $q(m+2g)\le\mathrm{cost}+g+(2g+2)C(q+1)$ under the arm model. Choosing $q=\lfloor(m+2g)/(2g+2)\rfloor$ recovers the balanced lower bound. In pinned Lean 4.19.0 the axiom checks for `least`, `attain` and `strip` each report only `propext` and `Quot.sound`. The geometry, identification of distinct parities, real circuit argument and balanced realization are written proofs. There is no independent verdict.

Run from the repository root with `P` set to this ticket directory.

```sh
python3 -B "$P/trace.py"
(cd lean && "$HOME/.elan/bin/lean" "../$P/Gap.lean")
```

[Sköldberg, Lemma 2](https://arxiv.org/pdf/1311.5803v1#page=3) gives a chain contraction by path sums. [Philip and Vågset, Remark 2 and main results](https://arxiv.org/pdf/2603.05406v2#page=3) address optimal Morse matching parameterized by Hasse treewidth. Neither the number of critical cells nor the final projection specifies the separate two-part reporting task. The present proof is elementary and uses neither result as a premise. Priority for (1) is open.
