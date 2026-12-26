# Acyclic lines on the same relation

**Claim.** Use the nonuniform two-party definitions of [Göös, Kamath, Robere and Sokolov (GKRS), ITCS 2019, Appendix A](https://drops.dagstuhl.de/storage/00lipics/lipics-vol124-itcs2019/LIPIcs.ITCS.2019.38/LIPIcs.ITCS.2019.38.pdf#page=19). On **every single relation** $R$, with the same inputs, partition and output labels,
```math
1+\mathrm{SoML}^{cc}(R)=
\Theta\!\left(1+\mathrm{PLS}^{cc}(R)+\mathrm{PPADS}^{cc}(R)\right).
```
Thus the communication classes satisfy the intersection equality in this convention. The construction adapts the contraction of paths in [Göös et al., Further Collapses in TFNP, v2, Lemmas 2–3](https://arxiv.org/pdf/2202.07761v2#page=7) ([journal](https://doi.org/10.1137/22M1498346)). We give the costs for simultaneous fixed labels and the exact malformed-source and isolated-vertex rules. We make no priority claim.

## Construction

Fix one input pair. Reports at vertices are deterministic protocol outputs, public at leaves. Costs are maximum local bits plus log vertex count. For PLS let there be $n$ vertices with local cost $a$ and let $A$ be the actual successor relation, keeping only strictly decreasing edges. For PPADS take $k+1$ vertices numbered from zero with root zero, local cost $b$ and mutual edges. Each system is correct on the original relation for **all** outputs allowed by its own definition. Graphs may change with the input. The vertex sets and labels do not.

If $k=0$ the sole PPADS label is valid on every input and suffices. Otherwise extract a partial injection $B$ from slots $`0,\ldots,k`$ to slots $`0,\ldots,k-1`$.

* At a proper root, every actual PPADS edge $`i\to j+1`$ gives $B(i)=j$. No edge enters the root. An undefined slot is a sink and its original label is valid.
* At a sink or nonsource root, use $B(i)=i-1$ for positive $i$, undefined only at zero. The label of zero is valid by Definition 16.

This handles cycles and all malformed proposals. Testing the root costs at most $3b$ via both reported neighbors. Any one forward or inverse entry then costs at most $2b$, by checking mutual proposals.

Put $W=(n+1)k$. For each PLS vertex $v$ make rows of widths $W,W-1,\ldots,k$. In a row of width $r$, positions $i$ run from zero to $r-1$. Write a node as $(v,r,i)$.

1. From each row of width $`r\gt k`$ to the next smaller row, use $B$ on the first $k+1$ positions. Shift every remaining position $i$ to $i-1$. Each row transition is a partial injection, and the ranges of its two parts are disjoint. Give the first $k+1$ positions the corresponding PPADS labels. A shifted position always has a successor and can have an arbitrary fixed label.
2. From row $k$ of $v$, if $A$ has an edge from $v$ to $u$, send position $i$ to position $vk+i$ of row $W$ of $u$. Here $`0\le v\lt n`$. All positions of row $k$ have the PLS label of $v$. If there is no edge from $v$, they are all sinks and the label is valid.
3. Use $(0,W,nk)$ as distinguished vertex. Its incoming position is outside all routing ranges, so it is a source. If it is a sink its own label works by rule 1. Every isolated vertex anywhere in the graph is already accounted for as a sink.

The incoming position determines the unique possible previous block and slot by division with remainder, even when many PLS vertices have the same successor. There is no search over predecessors. Use the pair consisting of the PLS level and the row width as a decreasing lexicographic potential. At most $`n2^a`$ different PLS levels are possible over all public leaves at all vertices. Rank them once in order and encode the pair as the rank times $W+1$ plus the width. This takes $`O(1+a+\log n+\log(k+1))`$ bits even if the original integers are large. Use the node's own name for absent pointers. Strict decrease excludes spurious loops. In particular Definition 13 is met without assuming a prescribed unit drop, a level fixed independently of the input, or a promise of nonisolation.

There are at most $`nW^2`$ vertices. The report at a given node costs at most $3a+7b$ bits, with public leaves. In a first row we need the local PLS level and can test the one possible routing predecessor using two more PLS reports. In a last row we test the actual PLS successor. In the middle rows at most one forward and one inverse entry of $B$ suffice, in addition to the root test. These bounds do not multiply by the number of rows.

Conversely, from a SoML report compute each actual edge incident at a named vertex using at most three reports, including level comparisons and mutual checks. Keeping its actual successor and the potential gives PLS. Keeping the two actual pointers without levels gives PPADS. When a pointer is absent use the same vertex. With both absent this may add a self-loop to a previously isolated vertex. It creates no new invalid output, including at the distinguished vertex, whose label was already valid if isolated. The number of vertices stays the same. This proves both inequalities.

## A published communication question

[De Rezende, Göös and Robere, v1, Open problem 1 (Q4)](https://arxiv.org/pdf/2202.08909v1#page=15) ask in particular whether SoML can be separated from PPA in communication. In the GKRS model the answer follows by taking **just the grid** in [the first transfer](transfer.md), with its own number $N$ of bits and the corresponding gadget size. This is a consequence of later query lower bounds and algebraic lifting.

The prefix construction gives SoML cost $`O(\log^2 N)`$. Over the two-element field the grid still needs polynomial multiplier degree by [Göös et al., v3, Lemma 2](https://arxiv.org/pdf/2205.02168v3#page=16). The rank inequality on the actual grid-node labels gives $`\log_2\chi_{\mathbb F_2}\ge N^{\Omega(1)}`$. A PPA protocol of local cost $c$ on $V$ would give a partition of size at most $`|V|2^{3c}`$. For a fixed vertex $v$, read it and its at most two proposed neighbors. On each transcript give the associated rectangle weight
```math
[v=v_*]+\deg(v)\pmod 2 .
```
These weights sum to one by the handshaking identity. Each nonzero weight has a valid label under Definition 17. This uses the standard undirected graph convention, with loops excluded or counted twice in degree. Thus PPA cost is polynomially large. Adding the parity factor back destroys this characteristic-two obstruction and yields the different intersection separation against PPAD.

The survey's comparison with monotone comparator circuits is one-way. A SoML protocol does not here produce a comparator circuit. This argument gives no separation of those circuit models and no general PPAD lifting theorem.

## Verification

```sh
python3 -B compose.py
lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Rows.lean
```

[Lean](Rows.lean) works on one input pair, given the two actual relations after the checks. `Rows.uniqueNext` and `Rows.uniquePrior` prove the two degree bounds. `Rows.rootSource` checks the extra position, `Rows.decrease` checks the lexicographic potential, and `Rows.sinks` verifies every sink's fixed label assuming the two starting sink properties. The reports list `propext`, `Classical.choice` and `Quot.sound`. Protocol implementation, bit cost, extraction of $B$ and lower bounds are hand arguments.

[Finite checks](compose.py) use all descending PLS successor maps in a fixed topological order and all raw PPADS pointer pairs. At $n=4$ and $k+1=3$ they cover 17,496 cases, 14,472 with an exceptional root. Every case includes an isolated output, so ignoring those would miss part of the test. The code also checks smaller cases including $n=1$, $k=1$.
