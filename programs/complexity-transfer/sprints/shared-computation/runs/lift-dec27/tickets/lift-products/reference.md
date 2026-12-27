# A reference column on the original cubic graph

This strengthens the last test in [cubic.md](cubic.md). **There is no need to bound the number of edges omitted by the reference column.** In particular on the original unsplit cubic [WIDTH graph](receivers.md) at charge one except at one vertex, separate maps from the hard full Index source with fixed vertex or wrong-pattern decoders are impossible at the proposed scale. This includes input maps unrelated to an embedding. It leaves open the unrestricted one-bit product lower bound at that charge.

## Restricted upper bound

On a simple graph with $N$ vertices and maximum degree three let $c$ have odd sum. Use one-bit products. Alice holds an edge mask $X$ from a family $`\mathcal X`$ and Bob holds an arbitrary edge mask $Y$. The value is $`X\cap Y`$. Let $W$ be a fixed set containing every vertex of charge zero. Suppose a single fixed edge mask $B$, known in advance, satisfies

```math
\partial(X\cap B)_v=1\qquad(v\notin W,\ X\in\mathcal X),
```

where $`\partial`$ denotes the vector of degree parities. Then an exact binary rectangle DAG needs at most $`O(2^{3|W|}N^4)`$ physical nodes to find a defective vertex. The bound remains within a constant factor for returning the full wrong pattern. Bob's mask family can be restricted arbitrarily. The reference mask need not belong to it.

**Reduction to paths.** Alice reveals her bits on all edges incident to $W$, at most $`3|W|`$ bits. Bob can now report a defect in $W$ if one exists. Otherwise define the changed edges $`Q=B\mathbin{\triangle}Y`$. Outside $W$, actual correctness is equivalent to

```math
\partial(X\cap Q)_v=0.
```

At a vertex with three changed edges the reference and actual masks partition the incident triple. If the actual part is empty Bob can report the vertex immediately. The reference part cannot be empty. In every other case split the vertex into two checks, one on each part, requiring parity one on each. These checks have sizes one and two. The first holds on all rows. Both hold exactly when the actual check passes, and their required parities sum to zero modulo two. At a vertex with fewer changed edges retain its original even check on those edges.

Delete $W$. Move the known Alice bits on the $Q$ edges leaving $W$ to the required parities at their remaining ends by XOR. The total parity now required is odd. Indeed it is

```math
\bigoplus_{v\in W}\partial(X\cap Q)_v
=\bigoplus_{v\in W}\big(c_v\oplus\partial(X\cap B)_v\big)
=\bigoplus_v c_v=1.
```

The second equality uses the reference hypothesis outside $W$ and the even sum of every boundary. Internal edges of $W$ were counted twice. Every remaining edge now touches precisely two checks. The graph of these checks is known to Bob given the disclosure, has at most $2N$ vertices and maximum degree two. Some path, isolated vertex or cycle has odd required total. **Every** violated check on this graph gives a true defect of the original instance. A split reference check can never be violated, and a split actual check directly tests the desired equation.

**Sharing and costs.** For a fixed disclosure Bob picks such a component and orders it consecutively. Use a dummy zero edge at missing ends. For a cycle open at any edge, using that edge as both boundaries. Ask Alice for its value if needed. The required parity of this interval differs from the sum of its two boundary bits.

Use states indexed by interval length, ordered boundary edge names and their bit values. The row set records the disclosed bits and the two named values within $`\mathcal X`$. The column set records the preceding tests on $W$ and empty actual parts and the existence of a consecutive interval with these boundary names and a mismatch against the recorded bits. Include only intervals in the chosen linear traversal, with the two copies of the opening cycle edge at its ends. With these indices each set is a rectangle side. Bob may fix a canonical witness anew at a shared state. He names the middle separating edge and the required parity of the left half. Alice's bit on that edge determines a mismatching half, since the two mismatches add to one. This goes directly to a strictly shorter state containing the case. At length one Bob names the original vertex of the violated check. Every pair in the resulting rectangle has that defect. Reveal the two parties' incident bits there if the pattern is required.

There are $`O(N^3)`$ states per disclosure and $O(N)$ auxiliary nodes per state to split on the possible names, parity and bit, or final vertex. A binary tree for a choice with $a$ possibilities costs fewer than $2a$ nodes. Initial component length, opening edge and bit need only $`O(N^2)`$ additional nodes, with $O(N)$ for early outputs. Allowing enlarged and overlapping children preserves the invariant. There are at most $`2^{3|W|}`$ disclosures with one binary tree to select them. No estimate counts a shared node by its incoming paths.

## Consequence for fixed decoding

Consider a connected loopless full Index Tseitin source with $t$ vertices, arbitrary odd charge and arbitrary table range. Let each host vertex have a fixed list of source vertices, at least one of which must be defective whenever the host vertex is. Write $L$ for the sum of the list lengths. A fixed decoder of vertices gives $`L\le N`$ and fixed decoders of incident wrong patterns give $`L\le4N`$, by taking the union of labels at each vertex.

Some source vertex occurs at at most $L/t$ host vertices. Use constant Bob tables realizing it as the sole defect, possible by pairing the even charge difference along paths. Let $B$ be Bob's resulting host mask. For **every** mapped Alice input all host vertices except those listing this particular label pass on $B$. With $k$ charge-zero vertices, this gives a fixed $W$ of size at most $k+L/t$. The upper bound applies to the entire Cartesian image of the inputs under the separate maps. Pull it back by preimages of both sides of every node. Neither map needs to be injective.

If a fixed label is available for each wrong pattern, inspection at the chosen vertex fixes the decoded label. For lists with a promised local decoder of size $T$ at each host output, compose that DAG on the promise by intersecting it with each corresponding pulled-back sink rectangle. Thus the **source** has a DAG of size

```math
O\!\left((1+T)N^4 2^{3(k+L/t)}\right).
```

A fixed decoder costs $T=1$. For lists of bounded length on a bounded-degree, fixed-alphabet source one can alternatively inspect all listed stars at constant cost. The bound uses full covers throughout. If the source needs $`\exp(\Omega(t))`$ nodes and $`\log N=o(t)`$, then $`k+L/t+\log(1+T)=\Omega(t)`$. In particular $`t=\Theta(N/\log N)`$ and $k=1$ rule out the fixed decoders above even on the **original** WIDTH graph. The same holds for $`k=o(N/\log N)`$ and more generally for any such subcubic host. For complemented products translate to the effective charge in [positive.md](positive.md). The argument uses the binary product representation on the whole image. It does not assert this stronger cubic obstruction for every finite one-sign table.

The exponential source premise can be taken from the [external rational degree and full Index comparison](positive.md), or from the separate [bundle candidate by tabulation](constants.md). This deduction uses the all-rows reference column of full Index. The [one-wildcard problem](one-row.md) need not supply one. There is no conflict with the sparse-charge lower bound, which has few ones instead of few zeros.

## Limits of covering the unrestricted domain this way

If the exceptional set varies by row, Alice can disclose it too. With $k$ fixed charge-zero vertices and at most $b$ additional exceptions, one fixed reference costs

```math
O\!\left( N^4\,2^{3k}\sum_{i=0}^{\min(b,N)}\binom Ni2^{3i}\right).
```

Even allowing either side to play Alice, exponentially many fixed references can be necessary to cover the domain with few exceptions. On a simple cubic graph with $k=1$ choose $`p\ge(N-1)/10`$ charge-one centers at pairwise distance at least three by greedily excluding balls of radius two. Give the row mask an independent, uniform nonempty subset of the three edges at each center and include all other edges. Every star is nonempty since each noncenter has at most one center neighbor. Give the column an independent mask by the same rule.

At each center any fixed reference gives odd product parity on at most four of seven choices. For a mask to have at most $b=o(N)$ failures against this reference has probability at most

```math
\sum_{j=0}^b\binom pj(4/7)^{p-j}
=\exp(-\Omega(N)).
```

This follows by choosing possible exceptions, using independence on the remaining centers and the binomial bound. The same estimate holds for the opposite side, so a union of $`\exp(o(N))`$ such restricted pieces cannot cover this product. This is a limit on that particular covering argument. It gives no lower bound against arbitrary rectangle DAGs.

## Replay

[Reference.lean](Reference.lean) checks the local change, size of the two parts, equivalence of the split and parity update. [Paths.lean](Paths.lean) contains the interval descent. Run both from `lean/` with `~/.elan/bin/lean` and their paths relative to that directory. Lean 4.19.0 uses at most `propext` for these declarations. Run `python3 -B reference.py` in this directory. [The check](reference.py) exhausts all 22,528 triples of row, eligible reference and actual column on the four-vertex complete graph with one zero and that vertex exceptional. There are 11,264 early defects there, 896 empty actual parts, 10,144 path cases and 224 cycles. The enumeration makes 3,676 splits including those before an early stop. The graph proof, reduction and bounds are hand arguments pending independent review.
