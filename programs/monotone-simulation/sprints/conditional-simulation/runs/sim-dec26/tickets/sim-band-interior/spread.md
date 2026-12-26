# When merging layers loses the polynomial relation between lengths

## Decision

The [square construction](cycle.md) makes a common reversed pair insensitive to relabelling. Its full square still yields many layers per run with a growing but small run cap. Here the failure of grouping is stronger. We use a labelled set of edge positions, with no requirement that one designated graph pair witness every relabelling.

Assume the same supply of positive K3 answers of price $S$ for every interval of length at most $d$, $`1\le d\le\log_2^2 n`$. For fixed $d$ polynomial ordinary size suffices by [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10). For growing $d$ this assumes the additional conclusion being characterized.

There is **one** globally exact signed K3 circuit of size polynomial in $n,S$, with $`M=\Theta(n/d)`$ actual runs and $`\lceil\log_2(n/d)\rceil+O(1)`$ NOTs, with the following properties on **every** opposed cylinder of [the fixed model](order.md#setup).

* Every middle-third layer has two runs with the central yes and no in reverse order. Neither endpoint separates.
* For every nonempty selection of $s$ middle-third layers, its union has a run count $K$ satisfying
```math
K=2s\qquad\text{or}\qquad K\ge L,\qquad L=\Theta(n/d^2). \qquad (22)
```
* Even keeping just the graphs at one specified graph weight, with **any one** legal ignored filling per graph and layer, gives these same counts. Larger lists need at least these counts. In particular the lower bounds hold on the full K3 layers.

Thus at $`K\le n^{1-\delta}`$ for any fixed $`\delta\gt0`$, no group has $`s/K\ge1`$ for large $n$. Even without that cap, a useful group for the [earlier joint-list extraction](https://github.com/amcnamara/research-complexity/blob/ee229cfda766d6b5f10630000506730fa223fc6d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/groups.md#finite-grouping-bound) has $`K\ge L`$. Disjoint ballots with one edge per bit then have arity at most $`Q/K=O(d^2)`$. A price polynomial in $n$ need not be polynomial in that arity. In contrast [the separate recount transfer](transfer.md) at two copies applies with graph bit length proportional to $n$ and width of order $d$ when $d$ grows. This compares using **these keys**. New tests or a redesigned source can do better under the premise.

## Two counts inside the graph

Put $`B=\lceil v/2\rceil`$. Set aside the first $B$ vertices. Among the other vertices reserve one pair permanently absent **on the witnesses**, and put
```math
H=\left\lfloor\frac{\binom{v-B}{2}-1}{8}\right\rfloor,\qquad
L=\left\lfloor\frac{H}{d(d+1)}\right\rfloor,\qquad W=(d+1)L .
```
Eventually $`H=\Theta(n)`$, $`L\ge1`$ and $`W\le H`$. Take disjoint sets of $`4H`$ pairs each among the remaining pairs. Let $z$ count edges in the first set and $u$ count those in a specified subset of $W$ pairs of that set. All these statistics on arbitrary input graphs are ordinary sums of bits.

Use total K3 weight $w$. Set $`q=\lceil(n+1)/d\rceil`$, $`i=\lfloor w/d\rfloor`$, $`j=w-di`$. Split the full weight range, starting at zero, into segments of length $`2H+1`$ with the last possibly shorter. There are a bounded number of segments. Give each a fresh range of $`2q+W`$ addresses in increasing segment order.

In a segment starting at weight $a$ put $`F=w+z`$, $`T=a+3H`$, $`c_j=(j+1)L`$. For the true answer $y$ define the address within the segment by
```math
\begin{cases}
i & F\lt T,\\[0pt]
q+\min(u,c_j-1) & F=T,\ y=1,\\[0pt]
q+c_j+\min(u,W-1-c_j) & F=T,\ y=0,\\[0pt]
q+W+i & F\gt T .
\end{cases} \qquad (23)
```
In particular $`0\lt c_j\lt W`$. There is just one stretch of yes then one of no in the middle range at each weight. Changing the offset by one moves this boundary by $L$ addresses.

## An actual signed circuit

To compare twice the address plus $y$ with any fixed threshold, first make the two comparisons $`P_0,P_1`$ using just the corresponding outer formulas. These are positive everywhere. Each uses a constant, a weight boundary or one supplied block answer gated by reaching its block and ORed with the test of being above it. Always $`P_0\le P_1`$.

On $`F=T`$ **all** input literals can be computed positively. The complement of a bit is the threshold at $T$ of the weighted sum with that bit omitted. Every coefficient of $F$ is one or two. Hence on this antichain we can compute the middle comparison $C$ positively. For example compute $y$ by the supplied block answers with Boolean selection, tabulate (23) by $`w,u,y`$, and duplicate the Boolean computation with each gate and its dual, starting from the two input rails. There is no requirement on $C$ off this antichain.

Use
```math
P_0\lor\big([F\ge T]\land P_1\land(C\lor[F\gt T])\big). \qquad (24)
```
At equality we have $`P_0\le C\le P_1`$ by the address ranges. Away from equality (24) uses the corresponding outer comparison even for an arbitrary value of $C$. Omitting the upper guard on $C$ can leak a spurious one above the antichain. For a threshold within a given segment, gate its local comparison by reaching the segment and OR with being above the segment. Other segments have disjoint ordered scores.

All omissions in $F$ together cost $`O(n^3)`$ even by separate unary counts. The table of $`w,u,y`$ has $`O(n^2)`$ entries and at most $`O(n)`$ supplied blocks suffice. Even duplicating $`O(nS+n^3)`$ gates per comparison over $`O(n/d)`$ addresses is polynomial with one degree. [The binary decoder](https://github.com/amcnamara/research-complexity/blob/8de815fd53e882ff542c7414e50b2aff6591b36c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior/redesign.md#setting-the-ends-before-preserving-keys) uses only the ceiling logarithm of the address allocation in NOTs. Its NOT inputs are the assigned address bits. This proves exactness on the **entire** cube, with $`M=O(n/d)`$.

## All keys at one graph weight

For any middle-third weight in this segment, the middle value $`z=T-w`$ belongs to $`[H,3H]`$. Use this value or either neighbor. For a yes put the clique on the first $B$ vertices, for a no delete one of its edges. Use no cross edges. The remaining vertices cannot contain the required clique, even at even graph order, by the reserved absent pair. Put $z$ edges in the first set and $`4H+1-z-y`$ edges in the second. This fits since $`H-1\le z\le3H+1`$ and $`H\ge2`$ eventually. The graph weight is always $`\binom B2+4H`$. With opposed branch words the graph label gives the true answer. Every ignored filling attaining the selected layer works.

At equality any $`0\le u\le W`$ is possible since $`W\le H\le z`$ and $`z\le3H\le4H-W`$. Hence **every** middle address is attained with its prescribed label. The neighboring values of $z$ give both labels at both outer addresses. These are all possible keys at this weight by (23). The middle yes precedes the middle no, between a low pair and a high pair. Both middle keys pass the first odd cut and fail the last. Recounting gives exactly two runs. Relabelling all graph words within one layer simply permutes the witness space of the stated weight.

## Exact union size

In any occupied segment, let $A$ count distinct block indices $i$ among the selected weights and let $b$ be the largest offset $j$ minus the smallest. The low and high portions each give $A$ pairs of labels in the order zero then one. The middle starts with a nonempty yes stretch, has exactly $`bL`$ shared addresses with both labels, then ends with a nonempty no stretch. Indeed each address strictly below the smallest cut has only yes, each at or above the largest has only no, and those in between see the two extreme layers.

There are $`A-1`$ drops on each side and $`bL+1`$ in the middle, including the final transition to no. This gives
```math
K_{\rm segment}=2A+bL. \qquad (25)
```
Occupied segments add in runs since each ends in yes and the next begins in no. If $`K\lt L`$, all offsets within each occupied segment coincide. Then each such segment contributes twice its number of selected weights. This proves (22). Taking every central weight gives at least twice the number of distinct blocks met, hence $`M=\Omega(n/d)`$. More precisely if $`s\ge\ell K`$ for an integer $`\ell\ge1`$, some segment has at least $`\ell(2A+bL)`$ selected weights. There are at most $`A(b+1)`$ such positions. Thus $`b\ge2\ell-1`$ and $`K\ge(2\ell-1)L`$.

## Checks

[Spread.lean](Spread.lean) proves the exact list count given the label stretches, existence of a suitable subset count, capacity of the second set, (24) and the small-count implication. Lean 4.19.0 at trust zero reports only subsets of `propext`, `Classical.choice` and `Quot.sound`. [spread.py](spread.py) checked 209,700 nonempty unions in one segment, 12,285 unions across segments, 15,060 capacity cases, 51,200 comparison rows and 1,500 complements. It records 1,538 errors when the middle comparison can escape the upper guard. The full graph witnesses, circuit interpretation and asymptotics are hand proofs.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Spread.lean")
python3 -B "$dir/spread.py"
node graph/github_math.cjs "$dir/spread.md"
```
