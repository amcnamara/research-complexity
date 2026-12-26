# Selecting from the values on relabellings

Fix the [batched construction](mask.md) and any possible source yes weight $a$. Take $m$ large, $`p\gt4`$ fixed. Suppose **any** [common rank](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/rank.md) with $`L=O(N/R)`$ levels exists. There is then one such rank $r$ for which the following selection rule fails.

See the values of $r$ after **all vertex permutations**. Select any increasing integer rank $s$ on the full cube of the form
```math
s(x)=\Phi\big((r(\sigma x))_{\sigma\in S_V}\big). \qquad (6)
```
Require the same polynomial positive cut and projection-level test conditions of the selected rank. Its polynomial degree can be arbitrarily larger, fixed independently of the order.

The rule may know the whole starting construction, the tests and the experiment when choosing $`\Phi`$. There is no resource bound or monotonicity assumption on $`\Phi`$. The input to $`\Phi`$ at evaluation excludes other features of $x$. Even the following weaker restriction suffices for failure. **Whenever the starting score is the same constant under every relabelling, the selected score depends only on that constant.** Only a designated sequence of constants will matter.

For all large parameters, every such valid selection has
```math
s(\sigma X_i)-s(\tau Y_{i+1})\ge
\left\lfloor\frac{H-1}{f}\right\rfloor
\quad\text{at each actual reset}, \qquad
H=\lfloor K/3\rfloor,\qquad
f=5t^2-4t,\quad t=\lceil R^4\rceil . \qquad (7)
```
Here $`K=\lfloor N/R\rfloor`$, $`R=\log_2 N`$ and $`\sigma,\tau`$ are arbitrary. This is $`\Omega(N/R^9)`$, much greater than $`q=m^{p-4}`$. We use [the exponential matching theorem](https://arxiv.org/pdf/2507.16105v2#page=1) for this rate. Already $`t=m`$ and the classical [Razborov bound](https://doi.org/10.1007/BF01157687) give $`\Omega(K/m^2)`$, still much greater than $q$. These conclusions only require increasing integer outputs with the stated level tests. The cut complexity and output range conditions on $s$ can even be dropped.

The same starting rank works at all admissible gaps $`d\ge0`$, numbers of batches and source laws for the fixed $a$ and construction. The starting capacity is at most $`2L+K`$, or exactly $K$ from $`L\le\lfloor K/4\rfloor`$. This is a counterexample to normalization from an arbitrary witness. A selection allowed to introduce new distinctions inside the indicated constant sets remains an open possibility.

## A sequence of weights that cannot be made constant

We use the notation of [the coding projection](strip.md), including $`k=V/2`$, $`n=k+l`$, the marked count $u$, $Z$ for no isolates, the code $`d(x)`$ and the old pin count $C$. In this proof $f$ counts matching flags on an auxiliary host. Define
```math
P=[u\gt n],\quad Q=[u\gt k+2f],\quad
a_0=\lfloor 0.70 k^2\rfloor,\quad b_0=\lfloor 0.85 k^2\rfloor .
```
Here $`l=O(R)`$, $`l=o(f)`$ and $`f=o(k)`$. Thus $Q$ implies $P$ and $`a_0+H\lt b_0\lt C`$ eventually. All array images satisfy $`Q=1,Z=0`$ by [(3)](strip.md#how-much-room-the-array-leaves).

We need a simple subcubic bipartite host with $f$ essential flags. Split each vertex of the complete $t$ by $t$ bipartite board into an alternating path of $t$ ports on its shore and $`t-1`$ internal vertices on the opposite shore, with ports at the ends. An original edge joins its own ports. This is the [usual degree-three split](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/DegreeThree.lean#L40-L60). The side size is $`h=2t^2-t`$ and the edge count is $`t^2+4t(t-1)=f`$.

With path edges present, matching is exactly the original predicate. Each path must use exactly one external edge by counting its internal vertices. Deleting the chosen port leaves two even paths matchable internally. Each external edge belongs to some perfect matching. Choosing either extreme port gives between the two choices coverage of every path edge, so each of the $f$ flags is essential on the full host. A polynomial positive test in $N$ on **all** the host inputs would restrict by setting path edges high to a test on the original board at the same price. For $`t=\lceil R^4\rceil`$, Theorem 1 of [Cavalar, Göös, Riazanov, Sofronova and Sokolov, v2](https://arxiv.org/pdf/2507.16105v2#page=1) gives size at least $`2^{t^{1/3-o(1)}}`$, superpolynomial in $N$. For $`t=m`$ it suffices to use $`t^{\Omega(\log t)}`$ since $p$ is fixed.

At order $V$, take one selector, $f$ leaves and $`k-h-1`$ universal clique fillers in a main block. Leaf pairs are adjacent exactly for disjoint host edges. Each selector-to-leaf edge reads the corresponding flag. Keep the remaining $`k+h-f`$ vertices separate from the main block, with at least a spanning cycle present there. This separate block has fewer than $k$ vertices. The main block needs all fillers, the selector and $h$ mutually compatible leaves to reach $k$. Thus this is an allowed matching projection on the whole flag cube for any further pins in the separate block.

Throughout, $`Z=P=1`$ and $`Q=0`$. Indeed the separate vertices have degree below $`k-1`$. The fillers and all leaves are marked since a leaf misses at most four other leaves. The number marked lies between $`k+f-h-1`$ and $`k+f-h`$ even allowing the selector's mark to vary. This entire interval lies strictly above $n$ and below $`k+2f`$.

With all flags low the weight is $`(1/2+o(1))k^2`$ using the cycle alone, and $`(1+o(1))k^2`$ with all separate edges high. This counts all $N$ inputs, since the main block has $`k+o(k)`$ vertices and misses only $`O(f)`$ edges internally. Add the remaining separate edges in a fixed order. For every $`0\le i\lt H`$ there is a graph $`z_i`$ at all-low flags of weight $`a_0+i`$ with
```math
z_0\le z_1\le\cdots\le z_{H-1}
```
in edge order. From $`z_i`$ the corresponding projection has weight $`a_0+i+j`$ at flag weight $j$. In particular for $`i+f\lt H`$ its **whole cube** lies in the sequence of weights just described.

## Constructing the starting rank

The new feature relative to [(4)](strip.md#incorporating-the-original-ranks) is that positions at the two ends of this sequence will also be forced by individual graphs comparable to the actual endpoints. This device removes the need for any order hypothesis on $`\Phi`$.

Let $`w_x=|x|`$, write $B$ for [the cut of (1)](mask.md) and put
```math
\alpha=C+q(a+1),\qquad
\beta=C+M^2-q(m+1)+qa+1 .
```
We have $`\alpha\lt\beta`$ eventually. With $`B_0`$ middle values, $`H\le B_0\le K`$, for each $`0\le j\le B_0`$ define positive cuts
```math
T_j=[w_x\ge\beta+[j\gt0]]
\ \lor\ (B\land [w_x\ge\alpha+[j=B_0]]) .
```
The inner square brackets on the right are constants zero or one. In particular the only places where $`T_0=1,T_{B_0}=0`$ are

* $`B=0,w_x=\beta`$, with just $`T_0`$ true, and
* $`B=1,w_x=\alpha`$, with all but the last cut true.

Use the following nondecreasing offsets to repeat the final interior threshold as needed.
```math
\lambda_j=\begin{cases}
\min(j,H-1)& j\lt B_0,\\[0pt]
H & j=B_0 .
\end{cases}
```
On $`D=D_*`$ use the invariant code from [(2)](strip.md#an-interval-with-a-single-polynomial-positive-answer-test), replacing codes at least $`B_0`$ by zero. Write $`U_j`$ for its positive threshold at $j$ there, with $`U_0=1`$ and $`U_{B_0}=0`$. Form
```math
\begin{aligned}
A_j={}&(Q\land(Z\lor T_j))\\[0pt]
&{}\lor(Z\land P\land[w_x\ge a_0+\lambda_j])\\[0pt]
&{}\lor\big(Z\land[w_x\ge b_0]\land
([D\gt D_*]\lor([D\ge D_*]\land U_j))\big) .
\end{aligned} \qquad (8)
```
Every gate here is positive at polynomial price. The $`A_j`$ decrease with $j$ on every input. The code matters only on its promised equality set. Use $`G=A_0,F=A_{B_0}`$ for the two outer regions of (4), compressing $`r_0`$ as there. For $`G=1,F=0`$ assign $`r=L_-+j`$ when $`A_j=1,A_{j+1}=0`$. This realizes all cuts of the starting rank, using the outer cut construction of (4).

Here are **all** middle cases and their tests. Fix any allowed matching projection $`\pi`$. At each single native weight $w$, it has a polynomial positive answer test $`E_{\pi,w}`$ by the fixed-weight substitution. In detail, each essential flag has a representative wire. Ordinary polynomial-size bipartite matching on them suffices by the [classical size bound](https://doi.org/10.1137/0202019), and negative native bits are available positively on this weight. Repetitions do not change this argument.

1. For $`Q=1`$ we must have $`Z=0`$, leaving just $`T_j`$. These middle levels have offsets $`0,B_0-1`$ and weights $`\beta,\alpha`$, respectively.
2. For $`Q=0,P=1`$ we need $`Z=1`$. At and above $`b_0`$ all cuts pass already. Below it we use only the second line of (8). The weights are $`a_0+i`$ for $`0\le i\lt H`$ with offsets
```math
\nu(i)=\begin{cases}i&i\lt H-1,\\[0pt] B_0-1&i=H-1 .\end{cases}
```
3. For $`P=0`$ we need $`Z=1,w_x\ge b_0,D=D_*`$. Here the code supplies the whole middle value and [one positive answer test](strip.md#an-interval-with-a-single-polynomial-positive-answer-test) works throughout.

For a given offset, OR together the first test gated by $Q$, the second by $`Z\land P`$ and the third by $`Z\land[w_x\ge b_0]`$, dropping absent terms. In each of the three cases exactly its own guard passes. This verifies the level test on the full promised set even for unrelated projections. Both outer regions are nonempty by the empty and full graphs. Their defining cuts are independent of $`B_0`$, so the two capacity choices after (5) apply unchanged. The [coding projection](strip.md#one-additional-projection-covering-the-entire-interval) falls into case 3 at every witnessing word. Thus every middle level still has both signs at **every** reset weight.

## Why every selection of the indicated kind loses

In case 2, on all graphs used in the auxiliary matching projections at weight $`a_0+i`$, the old orbit vector is constant with entries $`L_-+\nu(i)`$. Denote the new value at this vector by $`g_i`$. The chain $`z_i`$ forces $`g_i\le g_{i+1}`$ by monotonicity of $s$ on the graph cube, whatever the rule. If $`g_i=g_{i+f}`$ with $`i+f\lt H`$, the entire corresponding projected flag cube is at **one new level**. Substituting this projection into its level test contradicts the matching bound above. Thus $`g_{i+f}\ge g_i+1`$ for all such $i$ once $m$ is large enough for the selected degree. Chaining gives
```math
g_{H-1}-g_0\ge\lfloor(H-1)/f\rfloor . \qquad (9)
```

For each actual initial yes $Y$, set all unprogrammed data entries high, leaving the programmed ones unchanged. The graph $`Y^+\ge Y`$ has weight $`\beta`$ and $`B=0`$ by (1). For each terminal no $X$, retain just $`q(a+1)`$ of its high programmed entries, setting all other data low. There are enough of them by (1). Thus $`X^-\le X`$ has weight $`\alpha`$ and $`B=1`$. Every relabelling of each graph still has these properties, since [the mask proof](mask.md) applies to the entire data cube. Case 1 gives precisely the same constant vectors at $`Y^+,X^-`$ as at $`z_0,z_{H-1}`$ respectively. Therefore
```math
s(\tau Y)\le s(\tau Y^+)=g_0,\qquad
s(\sigma X)\ge s(\sigma X^-)=g_{H-1}.
```
This proves (7). The comparison graphs are used only to invoke deterministic monotonicity. All sampled inputs and all joint laws are exactly those of [(33)](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/game.md#how-much-the-common-rank-must-change).
