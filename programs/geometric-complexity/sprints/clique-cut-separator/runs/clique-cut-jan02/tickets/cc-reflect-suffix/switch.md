# A common suffix with every first disagreement available

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** Start with [the positive-shift block construction](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/loads.md#a-sharp-control-at-the-same-positive-shifts). It subtracts the full decrease in a short block known to disagree on a restricted rectangle. On the [registered cut](../../../../MODEL.md#the-registered-test) we can keep any such small block completely equal, vary which other blocks disagree and force the cost of **any common distribution of the decrease that ignores the shared context**. The distribution may be fractional or signed, read all differing values on both sides and use arbitrarily many active products. The limitation is made precise below.

## Section of the actual grid

Use $`k=3r`$, $`r\ge3`$. Take $`2r`$ variable labels, $`r-3`$ fixed fillers and two pins $`p,q`$, leaving one unused label. Use $t$ edge-disjoint four-cycles on the variable labels. They may share vertices. In each cycle number its two perfect matchings by $`0,1`$. Each has a designated first edge. To get $`t=\binom r2`$, partition the labels into pairs and take the complete bipartite graph between each pair of pairs. A word $`z\in\{0,1\}^t`$ chooses one matching per cycle.

Complete every chosen edge to an $r$-clique using the fillers and $p$. Sum their incidence vectors without normalization. For a context $`c=(i,b)`$ let $`ab'`$ be the first edge of matching $b$ of cycle $i$ and put $`S=\{p,a,b'\}`$. **Independently of the word**, subtract the clique on this edge completed with $p$ and add the same clique completed with $q$. Write $`Z(c,z)`$ for the resulting array.

* If $`z_i=b`$, the subtracted clique occurred. The result is a genuine nonnegative sum. It is tight on $S$.
* If $`z_i\ne b`$, the result is forbidden with unnormalized cut loss exactly $`-1`$ on $S$.

Indeed, a single clique with $j$ hits has loss $`(j-1)(j-2)/2`$. The ordinary completion contributes one precisely on $`ab'`$ and zero on every other edge. The replacement subtracts one and adds zero. This is linear in the unnormalized arrays. The arrays are nonnegative even in the second case. The edges between variables are unchanged by the replacement. At a variable vertex the number of selected edges is the number of its cycles, independently of $z$. The two entries incident to $p$ that are decremented were therefore at least one. Other decremented entries were present in every ordinary completion. All entries are at most $`2t+1`$, well inside the unsigned range of the $`w=dJ`$ bit fields.

Only four variable-edge digits per cycle depend on $z$. They are low bits of the positive fields. Only the edges joining the designated endpoints to $`p,q`$ need vary with $c$. The changes on filler edges are the same in every context. At a variable vertex of positive cycle count $h$, name the entry $h$ incident to $p$ by $`(h+s,s)`$, taking $`s\in\{0,1\}`$ so $`h+s`$ is odd. The decrement then changes only the positive low bit. Use the usual names $`(a,0)`$ elsewhere. Thus all changes of context take place in positive low bits as well.

For every **ordered** pair of different words $`z,v`$ and every differing coordinate $i$ there is a promised comparison with the same context on both sides. Use $`c=(i,z_i)`$, put $`Z(c,z)`$ on the required side and $`Z(c,v)`$ on the forbidden side. The two names coincide outside the matching switches. An arbitrary prescribed set of switches can agree as long as some switch remains available to disagree.

## Both squared distances

For the [packed integer](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/packed.md) use any fixed edge order. On this section the location is $`u(z)+a_c`$, a sum of word and context contributions. Therefore the squared difference on every common context is the same $`(u(z)-u(v))^2`$. One can place the context edges first to obtain a literal common suffix for each word. In the complemented Gray digits a changing payload bit affects at most two adjacent places. There is a constant leading sign digit in each translated nonnegative block. No overlap of the changed places of distinct variable edges is required. In fact the two-place neighborhoods are disjoint since the low digits are $`w+1`$ places apart.

For the **original reflected strings**, use the order lemma below to keep $`t=\Omega(r^2)`$ independently of the order of all $N$ physical bits. The interval containing the variable digits has the same internal word in every context. Its total number of ones is constant, because each matching contributes two. Expanding the fold as a weighted sum of consecutive initial sign products gives

```math
 f_1(c,z)=A_c+s_c\big(u(z)+s B_c\big),\qquad s_c,s\in\{-1,1\}.
```

The inner sign $s$ is the fixed product of interval signs. The initial part determines $`A_c,s_c`$, and the final part determines $`B_c`$. Hence again the squared difference is $`(u(z)-u(v))^2`$ for any shared context. Distinct words have distinct locations because the fold is bijective onto its odd integers. Divide by four and rescale the locations if desired. No change of bit order or deletion of duplicate names is needed. The unnormalized losses above concern the original grid even when locations are rescaled.

### Order lemma

In **any** order of the positive low bits there are $`t=\Omega(r^2)`$ edge-disjoint variable four-cycles whose bits lie in one interval, with all positive low bits joining their vertices to $`p,q`$ outside the interval. The interval in the whole string can contain arbitrary other bits. Here and in the counting proof take all sufficiently large sizes.

Color the edges of the complete graph by $`L=2^{20}`$ successive intervals of as equal size as possible. Each color has at most $`k^2/L`$ edges. Call a vertex heavy in a color if its degree there is at least $`k/64`$. The heavy sets $`H_j`$ have sizes at most $`128k/L`$ with sum at most $`64k`$. At most $`4096 k^2/L`$ edges have two endpoints heavy in their color, by summing $`\binom{|H_j|}2`$.

Call a vertex large if its degree in some color exceeds $`31k/32`$. This color is unique. For the $h$ large vertices, pairs with different colors use up at least one missing incidence in the respective colors, hence number at most $`hk/32`$. Each color has at most $`4k/L`$ large vertices by its edge bound, so at most $`2hk/L`$ pairs have the same color. Thus $`\binom h2\le hk/32+2hk/L`$, giving $`h\lt k/8`$.

At least $`k^2/4`$ edges remain after discarding all edges meeting a large vertex or having both endpoints heavy in their color. At each remaining edge, one endpoint has degree below $`k/64`$ in that color, the other at most $`31k/32`$. At least $`k/64`$ vertices are joined to neither endpoint in that color. The endpoints themselves are already excluded. Count choices of two distinct such vertices and average over the pin pair and the $L$ colors. One pin pair and one interval retain $`\Omega(k^2)`$ edges. Selecting $`2r`$ further labels uniformly retains a constant fraction in expectation, so fix such a pool.

Greedily remove edge-disjoint four-cycles on that pool. In the graph left over, each unordered vertex pair has at most one common neighbor. Thus the sum of $`\binom{\deg(v)}2`$ is at most $`\binom{2r}2`$. Cauchy–Schwarz leaves only $`O(r^{3/2})`$ edges. The removed cycles give the required $t$. For simultaneous tests one can use this choice of cycles also for the packed order.

## A rank obstruction to recycling a local decrease

Write the normalized unshifted square on the words of either order as a sum of the usual nonnegative block contributions $`M_j(c,z,v)`$ on common contexts. A fold block contributes only where some digit in it disagrees. The blocks partition the digits. For a fold of length $l$, the sum of the ordinary ranks of these block matrices in any fixed context is at most $`2l`$ by the two directed products per digit, including the common normalization. This uses the [fold recurrence](../../../../MODEL.md#pay-for-one-common-decrease). Each individual block may depend on the context.

Suppose the shifted square at a common $`\epsilon\gt0`$ has a nonnegative product list split into groups, with group $j$ summing to $`Q_j`$ using $`u_j`$ products, $`u=\sum_j u_j`$. For each block assume the following only on the displayed comparisons.

1. The decrease $`M_j-Q_j`$ is unchanged as the eligible context for an ordered word pair is varied.
2. It is zero if all switches in some fixed set $`B_j`$ agree. This holds, for example, for charges supported on a mismatch of the block, taking all switches able to affect its digits.

The functions may otherwise be arbitrary and no positivity of the decrease is needed. Put $`b=\max_j |B_j|`$. Then

```math
 2^t\le 2(2^b-1)(u+2l).                                          \qquad (1)
```

In fact define the decrease divided by $`\epsilon`$ as a matrix $`P_j`$ on **all** ordered word pairs, using its context-independent reading off the diagonal and zero on the diagonal. The sum is the all-ones matrix minus the identity, of rank $`2^t`$. To bound the rank of $`P_j`$, partition the pairs with a difference on $`B_j`$ by the first difference **inside this set**, its direction and the common earlier substring there. This uses $`2(2^{|B_j|}-1)`$ rectangles. On each use the context provided by that difference. The rank there is at most $`u_j+2l_j`$ for block length $`l_j`$, since we restrict the original list to one fixed context. Extending each rectangle by zero costs no extra rank. Sum the resulting bounds. If products are repeated in several groups count every such use. The argument also allows rank budgets for arbitrary replacements of the individual $`Q_j`$ on fixed contexts.

In particular when $`b\le(1-\gamma)t`$ for any fixed $`\gamma\gt0`$, this excludes all polynomial and quasipolynomial widths for such a distribution, at **every** positive shift. It applies to logarithmic blocks in either order. Even selecting a paying switch by the first unequal word digit incurs exact rank $`2^{i-1}`$ on its oriented halves at switch $i$, because earlier substring equality is an identity matrix after duplicates are dropped. This does not force (1) on an arbitrary factorization that redistributes some value on agreements or reads the common context.

## Checks and sources

[Switch.lean](Switch.lean) checks the clique reading, edge indicator, change on replacement and interval cancellation. Its four Lean 4.19.0 declarations at trust zero report only `propext`, `Classical.choice` and `Quot.sound`. [switch.py](switch.py) checks 816 names and 12,384 oriented comparisons for three and four clique members, with shorter fields and interleaving inside and outside the interval. At six switches the first-disagreement ranks are $`1,2,4,8,16,32`$ and equal sharing gives $`32`$ in each oriented test. The order lemma, asymptotic rank bounds and transfer are hand proofs.

The pin idea builds on the [padded cycle test](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/cycles.md). The [distance fold of Hrubeš, Lemma 6](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=6) supplies the basic rank accounting. The threshold selection by a common pin replacement, the order argument and the block comparison are deductions for this grid. No priority or independent verification is claimed.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-suffix
python3 -B "$d/switch.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Switch.lean")
```
