# A same-graph restriction with only edge failures

**Stronger structural result.** On every connected simple subcubic graph with at least two vertices and odd total charge, there is a product of two identical private domains where **no vertex can ever be an answer**. Solving the original full search reduces to solving that product, at additive quadratic and constant multiplicative physical DAG cost. The corresponding closed circuit problems interconvert without increasing the number of NOTs. This does not use the path-packing or lifting theorems.

## Three ports per edge

Let $n$ count vertices and $m$ edges. Let $K$ consist of the ternary edge words satisfying one local rule at every vertex.

* An entirely binary star must have correct parity.
* Otherwise there must be at least two wildcard incidences.

Use the full product $`K\times K`$. At a passing star at least one party is entirely binary, since two sets of two or more wildcards would intersect. That party forces correct parity. Hence the only possible answers are failed edges, and one always exists by odd total charge. Call the minimum physical rectangle-DAG size $`D_*`$.

Use three ports per edge. A positive generator picks its one letter on each edge according to any $`x\in K`$. A negative generator at $`y\in K`$ allows on each edge all letters **except** $`\iota(y_e)`$, where $`\iota`$ exchanges zero and one and fixes wildcard. These are exactly the passing letters. Extend upwards and downwards respectively. Call the minimum circuit size $`U_k`$ with the same rules as [the first note](transport.md). A failed edge on a nonempty rectangle fixes both letters there, since incompatibility is a perfect matching. Hence the ordinary binary conversions give

```math
U_0\le D_*\le 2U_0+1.
\qquad (13)
```

There is no promise of compatibility, uniqueness of a failure, or agreement on any other edge. This product is generally smaller than the original one on all private assignments. If $K$ is empty, as for a tree, count a single vacuous root labelled by any edge and take a constant circuit. The scans below then stop on each private input.

## Both directions of the comparison

With $D$ and $T_k$ from [the full game](transport.md), for all $`k\ge0`$,

```math
\begin{aligned}
U_k &\le T_k+54n,\\[0pt]
T_k &\le U_k+2048n(m+1)+81n,\\[0pt]
D_* &\le D\le 128\big(2D_*+4096n(m+1)+162n+1\big).
\end{aligned}
\qquad (14)
```

The first inequality sets a vertex port to zero for tuples forbidden by the local rule for $K$. Otherwise AND the indicated edge ports. This takes at most two gates per tuple. Positive rows lift. Below a negative generator every present tuple passes, and its parity is correct by the same argument as for $`K\times K`$, now used just at that vertex. Restricting all rectangles to $`K\times K`$ gives $`D_*\le D`$ after empty nodes are dropped. The upper bound for $D$ follows from (1), (13) and the second inequality.

## A private operation on each side, implemented on closed words

Visit a fixed vertex $v$. On a private assignment, if the star is fully binary with wrong parity, stop with an invalid assignment. If exactly one wildcard occurs, replace it by the bit giving correct parity there, updating the edge itself. Otherwise leave everything unchanged. Use the same rule on both sides. The two stopping times need not agree.

Here is the corresponding circuit step on an arbitrary **vertex-port word** $w$. It takes a continuation on updated words and produces a circuit on current words. Write $I$ for the OR of the present invalid binary tuples at $v$, and $C$ for the OR of all present tuples at $v$. Use

```math
I\ \lor\ \big(C\land \mathrm{continuation}(w')\big).
\qquad (15)
```

In $w'$ copy ports off $v$ and its neighbors. For each present valid tuple at $v$ emit its updated tuple there, using the private rule. For each incident edge, pair that old valid tuple with each present tuple at the other endpoint displaying the **same old letter** there. Emit that neighbor tuple with the shared letter replaced by the updated one. All other letters stay fixed. At each output take OR over emissions. In this rule valid means only that the tuple is not an entirely binary wrong star. The graph is simple, so each neighbor changes on at most one incidence.

1. A word containing a coherent row has $C$ true. If that row stops, $I$ is true. Otherwise the emissions include the whole updated row, with the same changed letter at both endpoints. Surplus ports only add emissions or force acceptance early.
2. Consider any word below one Bob column. Then $I$ is false, and if Bob stops then $C$ is false. If the continuation is used, every emitting tuple at $v$ passes with correct parity. Each updated letter on either side is the actual common bit whenever it changes. On that edge at least one of the original letters was already binary. All cells at the center therefore still pass with unchanged values against the **same updated Bob word**. In an emitting neighbor tuple the old shared letter matches the central one, so its old common bit is identical. Its new common bit is unchanged as well, and the other edges there are untouched. This verifies every emission even when a different center tuple witnesses each one. Missing or unmatched tuples require no extension.

At most three edges each have $`3\cdot9^2`$ matching pairs. One AND per pair and at most one OR per pair to combine them cost at most 1,458 gates. Center emissions, the two local tests and (15) fit within 2,048 gates total per visit. Each visit uses the previous wires and **one** downstream continuation. Compose (15) by computing updated words forward and applying the two guards per step backwards. No continuation and no NOT producer is duplicated.

Take $`m+1`$ full scans in the same public order. Each private assignment changes at most $m$ times. Unless stopped, one entire scan made no change and found no invalid star, so the final private word belongs to $K$. The terminal circuit takes each edge letter's marginal presence at one fixed endpoint and applies the $U_k$ separator. This costs at most $`3\cdot27n`$ extra gates for the marginals. A surviving positive row gives a whole edge row. Every surviving negative word is below the edge column of the updated Bob word, since each present letter passes. Together with (15) this proves the second inequality of (14).

This proves a same-graph equivalence at the exponential scale. The construction of [cycles for partial assignments](partial.md#a-family-with-no-vertex-answers) instead allows an arbitrary original degree. The [two-copy obstruction](transport.md#quantitative-obstruction-to-the-disjoint-copy-argument) still applies here, since the first map in (14) sends these edge-port words to the ternary vertex-port promise.

## Why keeping all failures matters

If one only asked for correctness on all-passing pairs in this product, there would be **no** correctness condition. For example, on a cubic graph the all-wildcard assignment is in $K$ and the pair of two such assignments fails on every edge. A result using only all-passing pairs as in [the bundle argument](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/bundle.md) cannot directly give a lower bound for this restricted product. The full original game may still have a difficult all-passing subrelation, since the two private completions used in (15) can create failures from original vertex defects.
