# Two relabelings attain the required extents

## Statement and price

Use [the fixed model](cylinder.md#fixed-inputs-and-cuts) and an exact signed K3 source of size $s$ and run count $M$ on a central window $`[P,U]`$ of width $d$. Both prices are polynomial. Ranks and cuts here are counted on this window. Fix lower and upper extents $`a,b\in[0,d]`$, with $`g=\max(a,b)\ge1`$. We ask for

* every no in the first $a$ layers to have rank zero in at least one image,
* every yes in the last $b$ layers to have maximum rank in at least one image.

Zero means no request on that side. The lists must respectively accept every yes and reject every no on the window. The following are equivalent with polynomial bounds. Each bound has one degree across lengths and starts. A conversion may increase it.

1. Polynomial lists meet those requirements even just on the exterior of [the bounded branch placements](cylinder.md#a-full-graph-cube-outside-the-cones), with one-sided validity there. In this weakest version even coverage just on the last requested lower layer and first requested upper layer suffices.
2. One positive native answer (5) of width $g$ exists, equivalently [positive native bands at every start](lift.md#native-selection).
3. One redesigned signed source meets both requests on the **whole layers**, preserving the labels on the entire window. One image suffices if we may drop keys.

Moreover at $`d\le\lfloor\log^2 n\rfloor`$, with the parent uniform extreme pins, the redesign can preserve the **same** $M$ and attain both labels at every address of every mixed singleton in both standard layouts. Then just the identity and **one** fixed vertex permutation of the global graph suffice for both lists. The same strengthened result holds for arbitrary central $d$ when $`g=d`$, even for arbitrary opposed pins.

Necessity follows by (3)–(5). For the converse, let $T$ be the cost of the positive K3 answers for the two requested intervals, including whatever controls they need. By (7)–(8), $`T=O(b_*(S+n\log^2(n+2)))`$ from a native answer of size $S$. We give the stronger redesign for

```math
O\big(T+M(s+n^2+1)\big) \quad\text{gates including }\lceil\log_2 M\rceil\text{ NOTs}. \qquad (11)
```

In (11) the NOT count refers to the promise circuit. Recompute each needed positive image by (1), including any relabeling, and charge (2). This multiplies the bound by at most four plus two combining gates. The two answers are separate unless a further choice is paid for. The relabeling is fixed, with no search or advice depending on an input word. The price assumes one source on the chosen window at each length. Ordinary size alone supplies such a source with $`M=d`$ as detailed below.

## Setting the ends before preserving keys

With total weight $w$, let $`F_a,F_b`$ be the promised positive K3 answers at the two ends, using the appropriate start even when the lengths agree. Define

```math
B_0=[w\ge P+a]\lor F_a,\qquad A_0=[w\ge U-b+1]\land F_b .
```

For a vacuous side set $`B_0=1`$ or $`A_0=0`$ respectively. Throughout the promise $`A_0\le f\le B_0`$. Set $`m=M-1`$ and use the following in place of every old threshold $`H_t=[2r+f\ge t]`$ for $`1\le t\le2m+1`$.

```math
\widehat H_t=A_0\lor(B_0\land H_t). \qquad (12)
```

This represents the score of a tentative rank $`\widehat r`$ equal to zero wherever $`B_0=0`$ and $m$ wherever $`A_0=1`$, keeping $r$ elsewhere. These cases are disjoint, even if the two windows overlap. Thus every requested no has the first address and every requested yes the last.

Use [the binary readout](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/cones.md#realization-and-a-test-for-extraction) on the comparisons. With $`p=\lceil\log_2 M\rceil`$, at each depth route the unique live prefix to its right child by the even threshold for that child's least address, with absent children disabled. One shared NOT on the OR of right flags routes the left choices at that depth. At the leaves gate the corresponding odd tests. Thus the actual NOT inputs are the bits of the prescribed address, in order, and the output is $f$. Missing keys can collapse ranks. A no at address zero is still a first no, and a yes at address $m$ still a last yes, so this already proves 3. In particular, when saturation of a prescribed count is immaterial there is no width limit beyond the stated positive premise.

For an ordinary signed source of size $`s_0`$, use both rails of the gates on each individual weight $i$. An input complement there is the positive test that the other bits already have weight at least $i$, costing $`O(n^3)`$ for all inputs by direct counting. This gives a positive answer $`F_i`$ on that weight for $`O(s_0+n^3)`$. The even address comparisons for $`w-P`$ are weight thresholds. The odd one for weight $i$ is $`[w\ge i+1]\lor([w\ge i]\land F_i)`$. Read out as above. Every central layer has both labels, so all $d$ runs are actual. If the original hypothesis is required on the full cube, the same construction can be used inside the extension below.

## Keeping both labels at every address

For the stronger version use the [fixed layouts and masks (5)–(8)](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/graphs.md#statement-and-scales) at trim $d$. Write $u$ for the smaller data order, $`u=\Theta(v)`$ and $`u\le\lfloor v/128\rfloor`$. Denote that fixed vertex set by $S_0$. For $`z\in\{u,v\}`$ write

```math
k_z=\lceil z/2\rceil,\qquad N_z=\binom z2,\qquad
W_z=\binom{k_z}2,\qquad T_z=N_z-(2z-3k_z+3).
```

These are the native threshold, dimension, first yes weight and last no weight. The expression for the last follows from [the balanced multipartite count](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/graphs.md#graphs-giving-both-labels-with-local-positive-answers). In the smaller layout, the data join a padding clique of order $`B-k_u`$. Other vertices are independent, each allowed edges to a fixed list of at most $`B-2`$ core neighbors. All allowed exterior and ignored fillings on the required layer are permitted. Direct uses the full graph. A mixed singleton leaves every labelled data graph at any one weight from $`W_z`$ to $`T_z`$ with those pins.

Use the common code $c$ given by $p$ disjoint designated edge bits in $S_0$ with binary value capped at $m$. For each of the fewer than $`2M`$ strings reserve a choice of graphs using the **same** four vertices per bit. On four vertices with designated first pair, the nonedge parts are $`12,34`$ for zero and $`13,24`$ for one. All switch groups are disjoint. The original clipping rule uses

* sufficient and necessary tests $`A\le f\le B'`$,
* a down-set $D'$ with a positive complement and a positive up-set $V'$,
* positive answers $`F_D,F_V`$ correct on those respective sets.

Raise $`\widehat r`$ to at least $c$ on $`A\lor V'`$ and lower it to at most $c$ on $`D'\lor\neg B'`$. On intersections use $c$. By [the positive formula (2)](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/cones.md#sufficient-local-hypotheses-for-prescribing-ranks), writing $`J_t(e)=[2c+e\ge t]`$, the resulting score threshold is

```math
(A\land J_t(1))\lor(V'\land J_t(F_V))\lor
(\widehat H_t\land(\neg D'\lor J_t(F_D))\land(B'\lor J_t(0))). \qquad (13)
```

Indeed every active constraint uses $`J_t(f)`$ on its domain. These comparisons are positive since for odd $`t=2i+1`$ use $`[c\ge i+1]\lor([c\ge i]\land e)`$ and for even $`t=2i`$ use $`[c\ge i]`$. The parent forces both constraints on every prescribed yes representative using $`A,D'`$ and on every prescribed no representative using $`\neg B',V'`$. Hence the readout attains all $`2M`$ keys in each mixed singleton. Rank is exactly the address, including after restricting to any such singleton.

There are only two ways to lose the requested endpoint behavior in (12). On a no, only $V'$ can force a zero rank to increase. On a yes, only $D'$ can force a maximum rank to decrease. We restrict the masks below so that for one fixed permutation $`\pi`$ of graph vertices,

```math
f(w)=1\ \Longrightarrow\ \neg(D'(w)\land D'(\pi w)),\qquad
f(w)=0\ \Longrightarrow\ \neg(V'(w)\land V'(\pi w)). \qquad (14)
```

Here $w$ now denotes the whole word and $`\pi`$ leaves the other blocks fixed. The masks are unions over layouts, strings and allowed orientations. Thus the two events in either conjunction may refer to **different** templates. Satisfying (14) only for matching choices would be insufficient.

### The down-sets for yes representatives

Use a special four-set in $S_0$ away from all switches. Within it forbid the four edges
```math
12,\ 13,\ 14,\ 23.
```
The pairs $`14,23`$ are parts of the balanced $`k_z`$-partite graph of the [deletion construction](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/graphs.md#yes-graphs-and-deletions). We merely forbid two additional edges. The special set has a legal transversal $`2,4`$. Use the switch parts and their transversals $`1,3`$ for zero and $`1,2`$ for one in each separate switch group. Use pairs on the remaining vertices with at most one singleton. Make the pairs in $S_0$ common to both layouts. If there is a leftover vertex of $S_0$, it may pair outside in the large layout. Call the allowed graph $C_z$ for the chosen string.

These choices plant a transversal clique of weight $`W_z`$ with the requested bits. At the top
```math
N_z-|C_z|=\lfloor z/2\rfloor+2\le 2z-3k_z+3 ,
```
even for odd $z$. Fill to every mixed weight by adding allowed edges. In (7) of the parent use this smaller $C_z$ in the down-set, retaining the planted clique in the sufficient test. The old positive answer on subgraphs of the multipartite graph remains correct.

Let $`\pi`$ reverse the special four vertices and preserve $S_0$ setwise. Its other moves will be disjoint from that four-set. A graph satisfying two down-set constraints, one in each image, contains **none** of the six edges on that four-set. At most one of those vertices fits in a clique. The other vertices already obey one system of forbidden pairs, so the clique size in the relevant data is at most

```math
1+\lceil(z-4)/2\rceil=k_z-1.
```

For two direct constraints take $`z=v`$. If either is nested take $`z=u`$, since even the direct constraint imposes the pairs within $S_0$. In an image with a nested constraint all mandatory zeros hold. Each outsider has degree at most $`B-2`$ and the padding has size $`B-k_u`$, so a global clique of size $B$ would need a clique of size at least $`k_u`$ inside $S_0$. Thus in every case the graph vote is low. Each down-set forces a low branch by its mandatory zeros, excluding a K3 yes. This proves the first half of (14).

### The up-sets for no representatives

For the nested layout first reserve the disjoint pairs from [the outsider argument](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/graphs.md#keeping-outsiders-out-of-the-data-clique) at trim $d$, avoiding also the special four-set. This uses $`O(d\log v)=o(u)`$ vertices. The list-cover proof there is unchanged by four more exclusions. Choose a set $`R_u`$ of $`k_u`$ small vertices away from all reserved, switch and special vertices. Extend it by $`k_v-k_u`$ vertices outside $S_0$ to $`R_v`$.

Divide $`R_u`$ and the extension separately into groups of four with up to three leftover vertices **each**. Require every edge of $`R_z`$ except the two pairs $`12,34`$ in each of its complete groups. Call this required graph $`E_z`$. It restricts identically to $`R_u`$ in the two layouts. Complete $`\pi`$ by swapping vertices 2 and 3 in each complete group and fixing all other vertices outside the special four-set. Then
```math
E_z\cup \pi E_z = \binom{R_z}{2}. \qquad (15)
```

Here are the capacity checks for [the parent no graphs](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/graphs.md#no-graphs-and-additions). They are needed because the lower requirements must fit even at $`W_z`$.

* For each code and for both the dense and sparse templates assign each omitted pair of $`R_z`$ its own part, each leftover vertex of $`R_z`$ a different part. Use separate parts for the reserved pairs and switches. This uses $`k_z/2+O(1)+o(z)`$ parts, below both $`k_z-1`$ and $`k_z-d`$. Fill to the balanced sizes two and three. All edges of $`E_z`$ are cross edges in both templates.
* In the sparse template require $`E_z`$ and the designated ones. At least $`k_z/2-O(1)`$ edges are omitted from $`R_z`$, more than $`p=O(\log n)`$, so the lower requirements fit at $`W_z`$. The full sparse graph with $`k_z-d`$ parts has $`N_z-O(z)`$ edges.
* In the dense template require $`E_z`$ in addition to the designated ones and the original cross edges incident to a representative of each part. There are $`\Omega(z)`$ parts disjoint from $`R_z`$. One unchosen vertex in each gives $`\Omega(z^2)`$ cross edges still optional, less at most $p$ designated requirements. Thus this dense interval starts below the sparse ceiling and extends all the way to $`T_z`$.

These fillings preserve all prescribed bits. Intersect the parent's up-set (8) with the requirement $`E_z`$. This keeps its local answer valid and keeps a representative for each weight. Whenever the two images obey two up-set constraints, (15) forces the large clique for two direct constraints. If either is nested, (15) on $`R_u`$ forces the smaller clique. That nested constraint also supplies all fixed padding and join edges. Its image has a global clique, giving the same graph vote in both images. Since every up-set requires a high branch, a K3 no is impossible. This proves (14).

No additional cost beyond (11) is needed. The new masks use at most a linear number of edge tests per template. The local answers of the parent cost $`O(M n^2)`$ altogether, and (12)–(13) share the new end circuits. For $`M=1`$ the original single cut already answers on the full promise. For $`M\ge2`$ a single relabeling cannot cover the **whole** layers under this saturation condition. An attained maximum-rank no and a rank-zero yes have preimages in each such layer, defeating that first and last cut respectively. This minimality statement concerns relabelings of one saturated source on whole layers.

### When the full window answer is given

If $`g=d`$, use [the lifted positive computation](lift.md#one-shifted-prefix-per-piece), keeping its two branch outputs as well as $f$. One may set $`\widehat r=mf`$ on the promise. Here no old comparisons are needed. Take $`A=B'=F_D=F_V=f`$ in (13). For $D'$ require at most one high branch, the graph containment in $`C_z`$ and, when nested, the mandatory graph zeros. Its complement is positive. For $V'$ require at least one high branch, the edges of $`E_z`$ and, when nested, the fixed padding and join edges. Use the respective unions. All needed tests are positive, and (14) follows as before. On opposed branch placements all the yes and no representatives still attain their codes. No stability, outsider reservations or trim are needed here. For no representatives simply use the balanced dense graph, starting from $`E_z`$ and the designated ones without the representative requirements. This proves the unrestricted-window assertion at any prescribed polynomial $M$.

## Signed exactness off the window

A promise redesign can also be part of one globally exact signed DAG under the ordinary hypothesis. Partition the total weights $`0,\ldots,n`$ into singletons outside the window and the window itself. Compute their boundary thresholds and complements. On the window all these NOT inputs are constant. Select the positive singleton answers from the two-rail construction or the promise circuit as appropriate. The additional cost is $`O(n(s_0+n^3)+n^2)`$, with at most $`n+1`$ additional NOTs by direct complementation. Keeping the extra NOT inputs first in the topological order preserves exactly the promised list up to a common prefix. The count and coverage assertions use ranks **recomputed on the window**. Globally counted cuts cannot have this coverage by [the full-cube obstruction](cylinder.md#full-validity-already-fails-for-one-layer).

## Checks

[Redesign.lean](Redesign.lean) checks (12), both unchanged endpoints under clipping, simultaneous constraints, the case split between layouts, the two four-vertex identities and the odd-order arithmetic. Lean 4.19.0 at trust zero uses only subsets of `propext`, `Classical.choice` and `Quot.sound`. [redesign.py](redesign.py) checked 102,744 gate cases including independent off-domain outputs, 512 template instances and 4,096 joint cases across codes, parities and layouts. Its finite orders deliberately include smaller ratios. The uniform construction, extent quantifiers and size claims remain hand proofs.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Redesign.lean")
python3 -B "$dir/redesign.py"
node graph/github_math.cjs "$dir/redesign.md"
```
