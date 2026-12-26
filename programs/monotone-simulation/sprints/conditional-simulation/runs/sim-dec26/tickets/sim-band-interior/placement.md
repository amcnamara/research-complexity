# Enabled native graphs at comparable dimensions

For [the comparison (7)](transfer.md#finite-implication), take $j$ copies of HALF-CLIQUE at order $`u\ge2`$, with $`N=\binom u2`$ edge variables each. Write $`L=\lceil\sqrt j\rceil`$. A sufficient condition on the host order is
```math
80Lu\le v. \qquad (12)
```
For fixed $j$ this retains a constant fraction of the original vertices and graph bits. For variable $j$ the dimension is optimal in order for this **disjoint one-edge placement** since $`jN+j-1\le Q`$ is necessary. No ordinary circuit-size premise for any graph bit is used.

## The edge positions

Assign the copies to different cells of an $`L\times L`$ square. Use an independent part of row vertices and another of column vertices. The edge between a row and column carries the corresponding cell's enable. Unused cells are disabled with all their data flags fixed low. At stage $i$ enable exactly the cells numbered zero through $i$.

Make **two** parts per data vertex $x$. Each part records the same Boolean bit of membership in a proposed set. Its zero option is a single vertex. In the left part the one options are indexed by rows, in the right part by columns. Require one options to agree with the appropriate selector, and require membership bits for the same $x$ to agree. For $`x\lt y`$ make exactly the following pair depend on the data of cell $`(a,b)`$.
```math
(\text{left }x\text{ at row }a,\quad
 \text{right }y\text{ at column }b)
\quad\longmapsto\quad G_{a,b}(x,y). \qquad (13)
```
In particular the opposite pairing carries no duplicate variable. Every prescribed edge is between different parts. All other cross edges are present unless forbidden by a stated consistency condition. Leave edges within parts absent.

## An exact count independent of cell

Require exactly $`k=\lceil u/2\rceil`$ membership ones. Give the membership wires names shared by the two parts per data vertex. Pad with zero wires to $`P=2^p`$, $`p=\lceil\log_2 u\rceil`$. Pair up counts in a binary tree. At level $a$ from one through $p$, each sum of two $a$-bit counts uses $a$ full adders with the first carry zero, retaining the final carry. Each adder is one part with at most eight records of its input bits and determined sum and carry. Use the names of shared wires to require pairwise consistency with other records and both membership parts. Disallow any assignment contrary to constants or the prescribed final count. The number of adder parts is
```math
\sum_{a=1}^p a\,P/2^a=2P-p-2\lt4u .
```
All these edges are constant. The full adder identity that the sum of its three inputs equals the output bit plus twice the carry proves correctness up the tree. Legal membership choices of total $k$ always extend.

If the core has $b$ parts and $z$ vertices, then
```math
b\le z\le 2L(u+1)+2u+8(2P-p-2)\le 40Lu\le v/2 .
```
Adjoin a joined clique of size $`\lceil v/2\rceil-b`$, leaving all surplus vertices isolated. A clique of the required size needs **every** core part and every joined vertex. Thus it selects an enabled cell and exactly $k$ names. By (13) it forces every edge among those names in that one graph. Conversely such a clique in an enabled graph extends to a transversal and then to the required clique.

In particular disabling a cell works even for a complete data graph there. Just attaching one optional vertex to a raw copy would not enforce this property when larger cliques are possible. The edge count is a fixed constant plus the sum of all graph weights, including disabled data, plus $i$ at stage $i$. The edge to enable the next cell is the only change between stages. This verifies every placement requirement. Compare [the original row choice against one column per input](https://github.com/amcnamara/research-complexity/blob/ee229cfda766d6b5f10630000506730fa223fc6d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/windows.md#a-graph-for-many-ballots-with-one-edge-per-data-bit) and [Sheshadri v2, Lemma 18](https://arxiv.org/pdf/2608.07611v2#page=30). Here an input **pair** is carried by the two endpoint membership choices so the size depends on $u$ at fixed $j$, without a separate part for each of the quadratically many data bits.

## Checks

[Placement.lean](Placement.lean) proves the full-adder identity, the adder count, the host inequality and the pair test under membership and selector consistency. Lean 4.19.0 at trust zero reports only subsets of `propext` and `Quot.sound`. [placement.py](placement.py) checked 32,764 count trees, all 65,536 data and enable words for four order-three cells, 14,040 size cases and flag uniqueness over 90 cases. Dropping row agreement or column agreement allowed 2,072 false positives each. Dropping right membership equality or the count allowed 2,465 each. These controls check the stated relations and counts. The full graph interpretation and asymptotics are hand proofs.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Placement.lean")
python3 -B "$dir/placement.py"
node graph/github_math.cjs "$dir/placement.md"
```
