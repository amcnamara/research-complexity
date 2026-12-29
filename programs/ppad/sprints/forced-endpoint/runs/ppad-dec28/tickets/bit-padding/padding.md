# Which crossing statistics survive disjoint two-cycles?

For the [forced bit](../../../../../../CONTROL.md), each new reciprocal blue–red pair adds one to **each directed rank** and two to the edge variation. Subtract the two matrices on the same vertex labels first and the entire signed matrix survives, up to zero rows and columns. Projecting away a tag can change a rank again.

## Observations and baseline

Use the [structure obligation](../../../../../../OBLIGATIONS.md) and [control](../../../../../../CONTROL.md) at `42aa24a52fe90123a9fdf7eb7d71019900045588`. The control already gives the one-tag increment to the raw counts. After reading it, before comparisons, I predicted direct sums, exact cancellation on common labels, and possible failure of the residual rank on longer cycles. These are structural tests on synthetic graphs. All observations are exact and deterministic. Only the complete local tables and wiring are given to a separator. Matrices below describe a single graph and need not be computed by a separator.

Write $`h=2^{m-1}`$. Use blue suffixes $i$ as rows and red suffixes $j$ as columns **in both matrices**. With brackets denoting indicators of mutual edges, put

```math
A_{ij}=[0i\to 1j],\qquad D_{ij}=[1j\to 0i],\qquad H=A-D.
```

Let $`a,d`$ be the sums of $`A,D`$. Each is a partial permutation matrix, since mutuality gives at most one incoming and one outgoing edge per vertex. Its rational rank equals its sum by independence of distinct nonzero coordinate rows. Use unnormalised total variation, the sum of absolute weights of a signed measure on its atoms.

| Atoms or matrix | Statistic | Change for $q$ new disjoint reciprocal pairs |
|---|---|---|
| Crossings retaining direction, signed by direction | $`T=a+d`$ | $`+2q`$ |
| Blue–red pairs after summing both directions | $`V=\sum_{ij}\lvert H_{ij}\rvert`$ | $0$ |
| Entire cut | $`a-d`$ | $0$ |
| Directed ranks over $`\mathbb Q`$ | $`a,d`$ | $`+q`$ each |
| Net rank over $`\mathbb Q`$ | $`R=\mathrm{rank}(H)`$ | $0$ |
| Vertex divergence, all edges included | $`\sum_v\lvert\deg^-(v)-\deg^+(v)\rvert`$ | $0$ |

In fresh rows and columns the new blocks of $`A,D`$ are the very same permutation, with only zeros elsewhere outside the old blocks. After relabelling, both acquire $`I_q`$, and $H$ acquires a zero block. Each new vertex has both incident directions. This proves the table even away from the promise. The ranks are ordinary matrix ranks over vertex labels, independent of any partition of the description bits.

The cut sum equals red divergence by cancellation inside each colour. The given source has divergence $`-1`$, all other endpoints together have divergence $1$, and all non-endpoints have zero. Hence $`a-d=b`$ on the common-colour promise. Among functions of $`a,d`$ alone, invariance under **any** number of reciprocal pairs leaves exactly functions of the difference. Two count pairs of equal difference can be increased to the same pair. This argument requires arbitrary increments, beyond just one fixed tag size. A single selected pair is possible by the guarded construction below with extra coordinates checked for zero, or by the finite controls with one extra pair on a larger cube.

## Literal repetition and fixed locality

Append $`r\ge 1`$ tag bits $z$ after the original vertex $x$. Both maps keep $z$. Use the original map at zero, and flip only the colour of $x$ at every other tag. Iterating the one-bit operation gives exactly this rule by induction. Each layer with nonzero tag is a perfect pairing. Every base mutual edge and every endpoint retains its label extended by zeros. The source satisfies all three original conditions. In particular, the two promises and mixed cases are preserved, including disconnected components.

Set $`n=m+r`$ and $`q=h(2^r-1)`$. The original output at position $i$ may need its own input in addition to its former inputs and all $r$ tag bits. Put $`L=K+r+1`$. Over the two maps the number of named inputs is at most $`2mL+2r`$, costing at most $`(2mL+2r)\lceil\log_2(n+1)\rceil`$ wiring bits. There are at most $`2m2^L+4r`$ table bits before fixed-width padding. For each fixed $r$ this is a constant-locality construction.

There is a genuine obstruction to unbounded literal repetition. At $`x=0^m`$ the predecessor colour is zero at zero tag and one at each single-bit tag. Every tag must be read. The colour coordinate is essential too at any nonzero tag, so this table alone costs at least $`2^{r+1}`$ entries in the stated format. A shared OR gate is outside this model of individual tables.

For **arbitrary** $r$ instead use a single selector among the tag bits. At selector one, keep the whole tag and flip the colour. At selector zero, apply the base map and output the all-zero tag in both maps. The nonzero tags with selector zero fail both return equalities, so they are isolated. There are $`q=h2^{r-1}`$ reciprocal pairs. This time $`L=K+2`$ suffices, with at most $`2mL+4r`$ names and $`2m2^L+8r`$ table bits. For either construction a completely fixed-width representation uses at most

```math
2n\big(L\lceil\log_2(n+1)\rceil+2^L+\lceil\log_2(L+1)\rceil\big)
```

bits plus a length header. The selector may occur linearly often. No bounded input occurrence is asserted. To add only one pair, in the selector-one layer reset every coordinate except selector and colour to zero in both maps and still flip the colour. Only the all-zero suffix survives mutuality there.

## Three ways of forgetting the tag

1. Restrict the truth tables to zero tag and erase tag outputs. This recovers the base maps. At fixed locality it takes one pass over the tables and names, allowing re-encoding of indices. All padding contributions disappear.
2. Sum over the fibres of both vertex labels, retaining multiplicities. With $`t=q/h`$ for the full layers above, the resulting matrices are $`A+tI_h,D+tI_h`$. Both raw counts and $T$ retain the increments, while subtraction restores $H$ exactly. For $`M=A`$ or $D$, the rank of $`M+tI_h`$ is $h$ for $`t\gt 1`$ and $h$ minus the number of even cycles of the partial permutation $M$ for $`t=1`$. Indeed identify suffix labels across the two sides. In the kernel, each missing successor forces a zero and this propagates backwards along each path. On a cycle of length $`\ell`$ one has $`u=(-t)^\ell u`$, giving one free coordinate precisely on an even cycle at $`t=1`$. For instance, the two reciprocal pairs $`1\leftrightarrow6,2\leftrightarrow5`$ on three bits put a transposition in each matrix. These projected matrices need not describe a legal graph.
3. Take only the support after projection. Even the signed answer can disappear. For the one-bit red control $`0\to1`$, one tag gives projected multiplicities $`2,1`$. Booleanising gives $`1,1`$ and zero difference.

## Both sides and checks

For a single edge $`0\to1`$ on three bits the tuple $`(a,d,V,R)`$ changes from $`(0,0,0,0)`$ to $`(4,4,0,0)`$ with one tag. For $`0\to4,5\to6`$ it changes from $`(1,0,1,1)`$ to $`(5,4,1,1)`$. The latter has three other endpoints, all red. In both, the first bit of $`S(0)`$ still gives the answer. Arbitrarily many guarded bits give exponential directed ranks and $T$ in $n$, superpolynomial in the fixed-locality printed length. A fixed-format description puts this answer at the all-zero row of a specified output table. No graph inspection is required for these families.

From the repository root set the ticket directory and run

```sh
dir=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-padding
python3 -B "$dir/padding.py"
(cd lean && ~/.elan/bin/lean "../$dir/Padding.lean")
```

[Python](padding.py) checks 64 padded cases across eight bases and one to four tags, including two mixed controls, exact rational elimination, literal iteration and the projection laws. [Lean](Padding.lean) proves the mutual-edge split for an arbitrary involution, the endpoint equivalence and essentiality of each tag under the stated colour condition. On the pinned Lean 4.19.0, `#print axioms` reports `propext` for `layers` and `all_essential`, and `propext`, `Classical.choice`, `Quot.sound` for `endpoints`. The matrix, size and projection arguments are by hand. These checks carry no independent review or priority claim.
