# Growth of the rejection fraction on the actual graph layers

Let $`p_s`$ denote the fraction of graphs with exactly $s$ missing edges on which HALF-CLIQUE rejects. The missing graph then has independence number $`W_s\lt k=\lceil w/2\rceil`$. Put $`Q=\binom w2`$ and use the polylogarithmic $L$ from [the count-vector test](directions.md). There is an absolute $`c_0\gt0`$ such that
```math
p_{s+1}-p_s\ \ge\ c_0 p_s\sqrt{\ln(e/p_s)/w}
\qquad\text{if}\quad e^{-3L}\le p_s\le 1/2 . \qquad (10)
```
In this range $`w/4\le s\le8w`$. Indeed $`W_s\ge w-s`$, while at $`8w`$ the probability of an independent set of size $k$ is at most $`2^w(1-\binom k2/Q)^{8w}=o(1)`$.

## A one-sided product estimate

Here is the version of product isoperimetry used below. It works for arbitrary independent finite coordinates, even when an atom of a coordinate is very unlikely. For comparison with functional tensorization and a two-sided surface estimate see [Bobkov and Götze, Theorem 3.2 and Lemma 3.3](https://www-users.cse.umn.edu/~bobko001/papers/1999_PTRF_BG.pdf#page=15). We give the short argument for the outer boundary needed here.

Put $`J(v)=v(\sqrt{\ln(e/v)}-1)`$ on $`0\lt v\le1`$ and $`J(0)=0`$. For $`0\le f\le1`$ let $`D_i f`$ be the maximum of $f$ over replacements of coordinate $i$ minus its current value. Then
```math
J(\mathbb E f)\le\mathbb E\sqrt{J(f)^2+2\sum_i(D_i f)^2}. \qquad (11)
```

To verify the one-coordinate case let $`M=\max f\gt0`$ and $`A=\sqrt{\ln(e/M)}`$. Take the tangent line $P$ of $J$ at $M$. We have $`J''(z)=-1/(2z\sqrt{\ln(e/z)})-1/(4z(\ln(e/z))^{3/2})`$. For $`0\le v\le M`$ this gives
```math
0\le P(v)-J(v)\le \frac{3}{4A}\int_v^M\frac{z-v}{z}\,dz
\le \frac{3(M-v)^2}{4AM}.
```
The endpoint follows by continuity. The affine function $P$ takes values $`M/(2A)`$ at zero and $`M(A-1)`$ at $M$, both at most $`MA`$. Thus $`P^2-J^2\le 2(M-v)^2`$ on the interval. Use $`J(\mathbb E f)\le\mathbb E P(f)`$. The zero maximum case is immediate.

For the induction, first average out the last coordinate and apply (11) on the others. The first component inside the Euclidean norm is bounded by the one-coordinate estimate. Each other component is bounded by the average of the corresponding original component, since a maximum of averages is at most an average of maxima. The norm of this vector of averages is at most the average of the norm. This proves (11). For an indicator, both endpoint values of $J$ vanish. Only points outside the event that can be moved inside by one coordinate change contribute. With $s$ independent coordinates their probability is at least $`J(\Pr(\text{event}))/\sqrt{2s}`$.

## Sampling a uniform layer

Generate the first $s$ elements of a uniform ordering of the $Q$ edges by drawing independently $`j_i`$ uniform on $`\{i,\ldots,Q\}`$, then at step $i$ swapping entries $i$ and $`j_i`$ of the list. Each next edge is uniform among those remaining. Changing one $`j_i`$ changes the final list by a permutation of at most three labels. Indeed at the affected step both alternatives move only the labels at the pivot and its two proposed partners. Subsequent swaps of positions preserve the same relabeling. Subsets of the same size on three labels differ by at most one exchange. Hence $`W_s`$ changes by at most one. Apply (11) to $`W_s\lt k`$. The outer boundary requires $`W_s=k`$, giving
```math
\Pr(W_s=k)\ge c_1 p_s\sqrt{\ln(e/p_s)/w}
```
when $`p_s\le1/2`$, since $`\sqrt{\ln(e/p_s)}-1`$ is then at least a fixed positive multiple of $`\sqrt{\ln(e/p_s)}`$.

There are at least $`c_2 w`$ isolated vertices except with probability $`\exp(-\Omega(w))`$ throughout the linear range above. The expected number is linear by the [isolate count](https://github.com/amcnamara/research-complexity/blob/ea78850c61ca62736a3b668347292a2175d34f32/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-order/layers.md), and changing one choice in the sampling procedure changes that count by at most four. The bounded-increment martingale estimate therefore gives the exponential tail. This error is negligible for $`p_s\ge e^{-3L}`$. At $`W_s=k`$ the next edge joins two isolates with probability bounded below on the good event. This forces the independence number down by one. This proves (10).

The upper bound $`p_{s+1}-p_s=O(1/\sqrt w)`$ on these layers follows from the four-vertex components in the same linked argument. This is used only to control overshoot when a fixed fraction is first reached.
