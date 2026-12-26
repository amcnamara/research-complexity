# Occupied levels simultaneously at all reset weights

Keep the [array and price convention](mask.md). Write $`k=V/2=1024M`$ for the clique threshold. Let $`K=\lfloor N/R\rfloor`$. The letter $C$ denotes the high pin count outside the $`M^2`$ array entries, not a price constant. Use the whole interval
```math
\mathcal W=\{C,\ldots,C+M^2\}.
```
This covers **all** native weights in every batched experiment for the given construction, irrespective of $T$ or the source weights.

Here is a way to put $K$ consecutive values between the two sides of the [single cut](mask.md) in a valid rank. **Every value occurs with both signs at each weight in** $`\mathcal W`$, in fact at a common flag weight on one additional full-cube projection and on all its relabellings. These are witnesses that levels are occupied. They enter none of the probability laws in the comparison. This separates two uses of the graph cube.

The construction uses the two-option four-cycle code of [SYNTH's single-layer example](https://github.com/amcnamara/research-complexity/blob/2f582a7cb182b1e644781141e3e1dfca23aa88dd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-invariants/layer.md). There the jump and all codes occupy one weight. Here the decisive jump is on the original array experiments. We use a separate region with a fixed count of **edges incident to marked vertices**, and vary the native weight freely outside it. The resulting middle level tests work for all graphs on that region.

## An interval with a single polynomial positive answer test

Let
```math
d_0=\lceil\log_2 K\rceil,\qquad d_1=\lceil\log_2(M^2+1)\rceil,\qquad
l=d_0+d_1+1,\qquad n=k+l,\qquad e=\binom n2-3l .
```
On any input graph mark the vertices of degree at least $`k-1`$. Let $u$ denote the number marked, $v$ the number of edges with both ends marked, and $w$ the number of edges with at least one end marked. Form
```math
D=(N+1)^2 u+(N+1)v+w,\qquad
D_*=(N+1)^2 n+(N+1)e+C . \qquad (2)
```
All three counts are positive and polynomial size in unary. Repeating wires into unary counts gives polynomial positive cuts of $D$. Equality in (2) fixes the three counts separately. All higher and lower comparisons are in lexicographic order.

On $`D=D_*`$, report the marks, the edges retained when both ends are marked and those retained when either end is marked. These are positive coordinates of total weight $`n+e+C`$. All ordinary polynomial predicates of this report have polynomial positive implementations valid on the equality set by the two-rail substitution of [the first proof](mask.md#first-remove-all-data-without-losing-the-prescription). Behavior elsewhere is unrestricted.

In particular, the native answer has one such implementation throughout this set. Every possible $k$-clique lies in the marked graph. Only $`3l`$ edges are missing there. At most $`6l`$ vertices meet a missing edge. The other marked vertices are universal in the marked graph. Consequently the clique test on the report is an ordinary polynomial disjunction over at most $`2^{6l}`$ subsets of the exceptional positions, testing compatibility and the size after all universal vertices are included. The exceptional vertices can be indexed in label order by ordinary counts, with arbitrary defaults off this region. This is a size bound using $`l=O(\log N)`$. It requires no premise about solving general matching on growing weight bands.

For a code, for $`i=1,\ldots,d_0`$ take bit one if some marked vertex with exactly $i$ neighbours outside the marked set has degree $`n-2`$ **inside** it. Read the bits in increasing order from least significant, and map out-of-range values to zero. Write $d$ for the resulting integer in $`\{0,\ldots,K-1\}`$. Its threshold bits on this region are positive at polynomial price by the same report. The definition is invariant under vertex relabelling.

## How much room the array leaves

The array has $`f=1024M-3M-o(M)`$ fillers and between $`384M`$ and $`512M`$ control vertices. The number $W$ of nonisolated vertices is at most $`k+524M`$ eventually by the [part counts](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/game.md#many-forward-pairs-between-control-changes). Among fillers and controls only $`O(M^{3/2})`$ pairs can be missing since each control vertex misses $`O(\sqrt M)`$ others there. These edges are pins. Hence for all large $m$
```math
0.90 k^2\lt
\binom{f+384M}{2}-O(M^{3/2})\le C
\le C+M^2\le\binom W2\lt1.15 k^2 . \qquad (3)
```
In particular $`0.38 k^2\lt C-e\lt0.67 k^2`$. This includes the high selector pins and allows all data edges high. Also $`n\lt W\lt V`$. Each of the $W$ nonisolates has degree at least $`k-1`$ even when the data array is empty, by the degree counts in [the mask argument](mask.md). Thus the array lies above the target in (2) and always has isolates.

## One additional projection covering the entire interval

Take a disjoint union of $l$ four-cycles. In a cycle, in cyclic order adapted so the two opposite pairs are $`(a,b)`$ and $`(c,d')`$, matching requires
```math
(a\land b)\lor(c\land d').
```
Every one of the $`4l`$ flags is essential. We reserve $`d_0`$ cycles for the code, $`d_1`$ for varying the total weight, and one for the sign.

Take $k$ core parts with $l$ doubletons and the rest singletons, giving $n$ core vertices. Designate two singleton anchors. Join all vertices of distinct core parts except for the following prescriptions. Each doubleton uses one cycle. Its first choice sees the two anchors via $a,b$ and its second via $`c,d'`$. No edges are put inside a part.

There are $`k-l`$ outside vertices. Put exactly $`C-e`$ fixed edges between core and outside, as follows.

1. The first choices of the $`d_0`$ code doubletons have respectively $`1,\ldots,d_0`$ outside neighbours. All other doubleton vertices have none.
2. Place the remaining edges between the $`k-l`$ singletons and $`k-l`$ outside vertices with degrees on each side differing by at most one within that side for these remaining edges. For instance take successive cyclic perfect matchings and one partial matching. By (3) every one of those degrees lies between $`0.35k`$ and $`0.70k`$ eventually. The code adds at most $`d_0`$ to each outside degree.

Within the outside vertices select $`2^{d_1}-1`$ distinct pairs among the first $`3M`$ vertices. They fit since $`2^{d_1}-1\le2M^2+1\lt\binom{3M}2`$. For the weight cycle numbered $`j=0,\ldots,d_1-1`$ use its first flag $a$ on a disjoint block of $`2^j`$ of these pairs. All remaining outside pairs are zero. The price convention permits repeated flags.

At every assignment each outside vertex has degree positive and at most $`0.70k+d_0+3M\lt k-1`$. Each singleton is marked by its core and outside neighbours, including both anchors even at the all-zero input. Each doubleton vertex has core degree at least $`n-4\ge k-1`$. Exactly the core vertices are marked on the whole cube. A threshold clique must take one from each part of the core. Such a clique exists exactly if each of the cycle disjunctions holds. This proves the projection on **all** assignments, including mixtures of the code and weight bits.

For any given code and $`w_0\in\mathcal W`$, use $1100$ for a one and $0011$ for a zero on the code digits and the digits of $`w_0-C`$ for the weight cycles. Use $1100$ for yes and $1010$ for no in the last cycle. All words have flag weight $`2l`$. The missing core edges are precisely one within each double part plus two edges to anchors per double part, so $`v=e`$ and $`w=C`$. The native weight is $`w_0`$. Every vertex is nonisolated. Only the designated first choices have outside counts in $`\{1,\ldots,d_0\}`$. They have core degrees $`n-2`$ and $`n-4`$ for one and zero respectively. This proves the promised invariant code and the two-sign occupancy at each native weight.

## Incorporating the original ranks

Let $`r_0`$ be **any** valid common rank with $L$ available values from zero, in the [original sense](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/rank.md). Let $Z$ test that every vertex is nonisolated and let $B$ be the [cut of (1)](mask.md). Form the two positive gates
```math
G=(Z\land[D\ge D_*])\lor([u\gt n]\land B),\qquad
F=(Z\land[D\gt D_*])\lor([u\gt n]\land B).
```
They satisfy $`F\le G`$. The region $`G=1,F=0`$ is exactly $`Z=1,D=D_*`$. On every array image $`F=G=B`$. For $`2\le B_0\le K`$ use the code above with values at least $`B_0`$ sent to zero. Compress the old rank values attained on $`G=0`$ and on $`F=1`$ in their own orders, to $`i(r_0)`$ and $`j(r_0)`$ with $`L_-,L_+`$ values respectively, starting at zero. Each compression has a nondecreasing extension with each cut an old cut or a constant. Both regions are nonempty. Use
```math
r(x)=
\begin{cases}
i(r_0(x)) & G=0,\\[0pt]
L_-+d(x) & G=1,\ F=0,\\[0pt]
L_-+B_0+j(r_0(x)) & F=1 .
\end{cases} \qquad (4)
```
For bottom cuts OR the compressed cut with $G$. At middle offset $t$ use $`F\lor (G\land [d\ge t]^+)`$ where the last test is the positive implementation on the region. For upper cuts AND the translated cut with $F$. Hence these are positive cuts on the full cube, regardless of off-region circuit outputs. Each outer rank value identifies an old level and inherits its test on each projection. On the entire middle region use the single positive answer test above. No joint price over all projections is assumed.

All $`L_-+B_0+L_+\le2L+K`$ values occur. At every actual boundary, for **every** pair of labellings, the terminal no lies above the entire middle region and the initial yes lies below it. In particular
```math
r(X_i)-r(Y_{i+1})\ge B_0+1 . \qquad (5)
```
Here $`X_i,Y_{i+1}`$ are the actual coupled graphs of [the loss test (33)](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/game.md#how-much-the-common-rank-must-change). Equation (5) also holds after uniform relabelling or taking orbit means. The same rank works for all admissible numbers of batches, with the construction and source start $a$ fixed. No hypothesis about forward hardness is needed.

With $`B_0=K`$ this costs $`O(N/R)`$ values independently of the length coefficient $c$. With $`L\le\lfloor K/4\rfloor`$ use $`B_0=K-L_--L_+`$ instead for exactly $K$ occupied levels with at least half in the middle. The regions used to determine these counts do not depend on $`B_0`$. As in [the single-layer comparison](https://github.com/amcnamara/research-complexity/blob/2f582a7cb182b1e644781141e3e1dfca23aa88dd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-invariants/layer.md#substitution-into-any-valid-rank), one may obtain that smaller starting capacity under the all-large-orders hypothesis via [the change of scale](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/scale.md#changing-scale-once) and [the finite converse](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/rank.md#from-absence-of-a-list-to-one-rank), with increased polynomial degrees. No such change of scale is required for the $`O(N/R)`$ result.
