# A genuine order with incompatible two-run restrictions

## What fails if we try to keep the keys

Assume that every K3 band of width $d$ at length $n$ has a positive answer of size at most $T$ in the [fixed model](order.md#setup), allowing shorter bands at the ends. Suppose $`1\le d\le(\log_2 n)^2`$. We will use one exact signed circuit on the **entire cube**. For fixed $d$ the hypothesis follows from polynomial ordinary size by [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10). For growing $d$ the positive-band hypothesis is additional. See also the [same-length transfer](https://github.com/amcnamara/research-complexity/blob/8de815fd53e882ff542c7414e50b2aff6591b36c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior/lift.md).

There are $`h=\Theta(n)`$ central weights with the following properties on any fixed opposed cylinder.

1. Every layer separately has exactly **two** recounted runs. Neither endpoint cut suffices. The same holds after arbitrary graph vertex and ignored-coordinate permutations.
2. The union for **any** $s$ selected weights has at least $`2\sqrt{s}`$ runs, counting all its attained keys in the same order. In particular no two distinct layers in this set have a common two-run restriction.
3. The global count is $`M=\Theta(n/d)`$. Size is polynomial in $n,T$, and the readout needs at most $`\lceil\log_2(n/d)\rceil+O(1)`$ NOTs.

These counts even hold on the witnesses at one common graph weight with one ignored prefix at each layer. This is an obstruction to directly grouping layers and applying a theorem requiring a bounded number of runs on their **union**. Arbitrary new positive cuts and a redesign are allowed in other implications.

## Addresses on a square of layers

Pack disjoint cycles of $`d^2`$ consecutive layers from the start of the middle third until fewer than $`d^2`$ remain. Use the same rule on each cycle with disjoint, consecutive address ranges. Within a cycle index the layer lexicographically by $`(i,j)`$, $`0\le i,j\lt d`$, so its offset is $`di+j`$.

Let $`B=\lceil v/2\rceil`$, and let $z$ be the number of graph vertices of positive degree minus $`B+1`$, truncated to $`[0,d+1]`$. Its thresholds are positive and invariant under vertex permutations. For answer $y$ of the whole K3 word assign the local address
```math
a=\begin{cases}
i & z+i\lt d,\\[0pt]
d+j+1-y & z+i=d,\\[0pt]
2d+1+i & z+i\gt d .
\end{cases}\qquad (13)
```
The middle expression is a prescription for the address. It will not require a free complemented answer.

At graph weight $`W+d+2`$, $`W=\binom B2`$, both graph labels occur for each required $z$. Indeed put $`p=B+1+z`$. For yes, plant the clique on $B$ vertices. Touch all $`p-B`$ extra vertices with the $`d+2`$ extra edges to the clique, possible since $`p-B\le d+2\lt B`$ eventually. For no, take the complete balanced $`(B-1)`$-partite graph on $p$ vertices. Here $`p\le2(B-1)`$ and its edge count is
```math
\binom p2-(p-B+1)\ge W+B-2\ge W+d+2 .
```
Retain a spanning tree and trim the rest to the required count. There is room since $`p-1\le W+d+2`$. Leave all others isolated. With opposed branches these are also the K3 labels, and ignored bits suffice at every selected weight. Both labels are therefore available in every row of (13) since $`1\le d-i\le d`$.

## Cost of the actual order

All comparisons of $`2a+y`$ are positive on the cycle. Fix one threshold. At block $i$ use its answer on the $d$ layers for both outer cases. For a position $j$ in the middle case, the score is $`2(d+j+1)-y`$. Its comparison is constant or the complemented answer on that layer. One such complement is available by dualizing the positive block circuit with input complements supplied on the singleton. For bit $x$ the latter test asks if the other inputs already reach the given total weight. Even direct unary threshold counts for each omitted input cost at most $`O(n^3)`$ per layer besides $T$.

Within block $i$ take the OR of the middle comparisons over $j$, gating each by reaching its total layer. Every earlier score is strictly smaller regardless of the off-layer values, since the middle score rises by two before subtracting a bit. Let $`L_i,C_i,H_i`$ be the low, middle and high comparisons thus obtained. Use
```math
L_i\lor([z+i\ge d]\land C_i)\lor([z+i\gt d]\land H_i).
```
A later region has strictly larger address than an earlier one. To assemble the blocks, gate this expression by reaching block $i$ and take OR over $i$. The earlier terms cannot give a spurious one. At the same $z$, a previous high region stays high, a previous middle region must be high now, and a previous low region always has lower address. Thus all earlier block addresses are strictly smaller regardless of their off-block answers.

Allow $`3d+1`$ addresses for each cycle. Tile the prefix and suffix outside the cycles, including weight zero, by intervals of length at most $d$, giving each its own single address with the supplied answer. With $t$ cycles and $h=td^2$ the allocated count is at most
```math
K=t(3d+1)+\lceil(n+1-h)/d\rceil+1 .
```
To make a global score comparison use the comparison in its own cycle or interval gated by reaching that piece, OR the test of being above the piece. Apply [the binary readout](https://github.com/amcnamara/research-complexity/blob/8de815fd53e882ff542c7414e50b2aff6591b36c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior/redesign.md#setting-the-ends-before-preserving-keys) once to this list. The actual NOT inputs are exactly the assigned global address bits. There are no other NOT gates. Even tabulating $`O(n)`$ terms per comparison and computing all singleton complements separately costs $`O(n(T+n^3)+n^2)`$. Hence $`M\le K=O(n/d)`$ at one fixed degree for polynomial $T$.

## Exact recount

At layer $`(i,j)`$ the attained local address and answer pairs in order are
```math
(i,0), (i,1), (d+j,1), (d+j+1,0), (2d+1+i,0), (2d+1+i,1).
```
The two middle entries have identical first and last odd cut bits, namely one and zero. Their positive suffix vectors are in the wrong order for a positive answer. This persists under every vertex and ignored permutation since all compared addresses depend only on total layer, incidence count and answer. The opposed witnesses have common branch words, graph weight and ignored prefix. These observations do not concern arbitrary raw edge inputs. In particular a positive circuit for a single layer is already part of the hypothesis.

For any nonempty subcollection within one cycle let $a$ count the different block indices and $b$ the different offsets. There are $`a-1`$ drops among the low pairs and the same number among the high pairs. There are precisely $b$ drops in the middle. Each offset contributes its yes then its no. Consecutive offsets can share an address where the earlier no precedes the later yes, leaving both drops. The low portion ends with yes and the high begins with no, so there are no extra drops into or out of the middle. This gives exactly
```math
2a+b-1\ \ge a+b\ \ge 2\sqrt{ab}. \qquad (14)
```
There are at most $`ab`$ layers in this subcollection. Different occupied cycles contribute additively since each ends in a yes and the next starts with no. The sum of the square roots is at least the square root of the sum. This proves the asserted bound, and taking all cycles gives at least $`t(3d-1)=\Omega(n/d)`$ global runs by the subsequence property. The prescribed incompatibility is therefore consistent with $`h/M=\Theta(d)`$ even for growing $d$ when the positive premise holds.

## Checks

[Cycle.lean](Cycle.lean) verifies the middle score, the increase across blocks and within the middle, and the arithmetic in (14). Lean 4.19.0 with trust zero reports only subsets of `propext`, `Classical.choice` and `Quot.sound`. [cycle.py](cycle.py) checked 66,062 nonempty subcollections through side four, 158,368 score tests including both extreme off-domain assignments, and 539,978 graph-weight capacities. The graph realizations, readout and asymptotic accounting use the hand proof.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Cycle.lean")
python3 -B "$dir/cycle.py"
node graph/github_math.cjs "$dir/cycle.md"
```
