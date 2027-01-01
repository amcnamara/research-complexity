# Exact subset tests inside adaptive affine subdivisions

TUPLE · [pin](../../../../../../OBLIGATIONS.md) · [counting budget](../../../../SPRINT.md#what-would-change-the-answer) · author derivation, 1 January 2027.

**Result.** Suppose the support of the physical addition on the [direct price domain](../../../../../objective-mixtures/MODEL.md) is affine after $h$ successive rounds of affine sign tests, with at most $`n^C`$ tests per round, for fixed $C$. Each round's list may depend arbitrarily on the preceding signs, including ties. For some $`c_C\gt0`$, if $`h\le c_C\log n`$ there is a **single** actual vertex at which a subtable is a positive multiple of

```math
 g(|A\cap B|),\qquad g(j)=(j-1)(j-2)/2,\qquad A,B\subseteq[q],\qquad q\ge\sqrt n .
```

If $`h=o(\log n)`$ one may take $`q=n^{1-o(1)}`$. All sufficiently large sizes are meant. In particular the [independent tuple test](../../../../TRANSFER.md#6-coordinated-recovery) exceeds every polynomial on this class. This includes support functions given by polynomial-size bounded-fan-in affine and maximum circuits of depth $`o(\log n\log\log n)`$. All branch choices and vertex identifications are made after the body is fixed.

There is **no bound here on the depth of arbitrary lifts**. A body of cost $`O(n^2)`$ below needs more rounds, even though one can remove its influence in one step. This distinction matters for $`B(n)=\min_Q(\mathrm{xc}(Q)+\mathrm{rank}_+(S_Q))`$. The bound applies to the exact table and to support alone under the subdivision hypothesis. It gives no unconditional growth above counting order for $B$ or for $V$.

## 1. Price cubes

Let $`r=\lfloor n/12\rfloor`$. For every subset $J$ of $r$ active labels take the actual law choosing $J$ and filling to $r$ from a disjoint pool of $r$ labels uniformly. Other labels are unused. On mode $01$ words selecting any subset $Y$ of the active labels the losses are $`g(|J\cap Y|)`$. Every affine price form restricts on the list to a multilinear quadratic in membership of $J$. Indeed filler singles and pairs have probabilities $`(r-|J|)/r`$ and $`\binom{r-|J|}2/\binom r2`$, and a mixed pair has the singleton probability times the active membership bit.

Use the following invariant on $N$ labels. One actual law per subset, one word per subset, losses a common positive multiple of the indicated table, and every restricted affine price form still quadratic or lower. All earlier sign decisions are fixed on the **whole convex hull** of these laws. Keeping fewer labels by setting others absent preserves the invariant.

## 2. One round

Let $`N\ge1+2sq`$, $`s\ge2`$, $`q\ge3`$. Suppose at most $`M\lt q^{2s-1}`$ affine comparisons remain **in this round**. Retain one pin $p$ and $2sq$ labels. Partition the latter into $q$ blocks with $s$ copies of each sign. For a requested new word $B$ use the old word with the pin, the positive copies of bits in $B$ and the negative copies of all other bits. For every such word these incoming subset rows are tight.

* The pin alone, or the pin with any one other label.
* Any two opposite copies of one bit, with or without one further label, which can be the pin.

Each hits once or twice. The next moving row corresponding to $A$ uses one designated positive copy per bit of $A$ and no pin. At the indicated word it hits exactly $`|A\cap B|`$.

**Linear algebra on the tight rows.** Fix a comparison before the assignment of signs and blocks. Drop only forms identically zero on the retained cube. On indicator inputs $x$ write its readings as

```math
 F(x)=c+\sum_i l_i x_i+\sum_{i\lt j} b_{ij}x_ix_j .
```

If it vanishes on all listed tight rows then $`l_p=-c`$, $`b_{pi}=-l_i`$. For an opposite pair $i,j$ subtract the pin identities from the pinned triple, use the unpinned pair, then subtract that pair from each unpinned triple. With symmetric subscripts this gives

```math
 b_{ij}=0,\qquad l_i+l_j=-c,\qquad
 b_{ki}+b_{kj}=-l_k\quad (k\notin\{i,j,p\}).
```

Construct the following array **before** assigning the copies. Use one column per nonpin label and an extra row zero.

```math
 G_{0i}=c+2l_i,\quad G_{ii}=c,\quad
 G_{ki}=c+2l_k+2l_i+4b_{ki}\quad (k\ne i,\ k\ne0,p).
```

Opposite columns are negatives. In particular equal-sign copies within a block have identical columns. The pin identities are independent of the assignment. If they fail, survival is impossible. If they hold and $G$ is zero the comparison was identically zero, since the diagonal determines $c$, row zero determines all $l_i$ and the rest gives every $`b_{ki}`$.

**Simultaneous choice.** Pick a uniform balanced assignment. For a fixed nonzero row of $G$, nonempty proper support must be a union of whole blocks for survival. For size $2sj$ with $`1\le j\lt q`$ its probability is at most

```math
 \binom qj\Big/\binom{2sq}{2sj}\le \binom qj^{1-2s}\le q^{1-2s}.
```

The denominator includes the choices taking $j$ members from each of $2s$ groups of size $q$. Other proper sizes are impossible. For full support, conditional on the blocks at most two choices of signs per block work, since all entries there are fixed up to reversal. Thus the probability is at most $`(2/\binom{2s}s)^q\le q^{1-2s}`$. Indeed $`\binom{2s}s\ge 2\cdot3^{s-1}`$ by consecutive ratios, $`3^q\ge q^3`$ for $`q\ge3`$ and $`3(s-1)\ge2s-1`$. A union bound fixes copies on which no nontrivial comparison survives.

**The actual rows.** Take one generic strictly positive probability mixture of the tight rows. Every comparison which is nonzero on at least one of them is nonzero on that mixture, by avoidance of finitely many proper hyperplanes in the probability simplex. Mix in each moving row at the same sufficiently small positive fraction. Every nonzero sign persists and every discarded equality stays zero. These signs persist throughout the new convex hull, even if its dimension is small. The tight part contributes zero word loss. The positive copies give the desired table with its new common scale, and the restricted affine forms are still quadratic by substitution. This proves the invariant after one adaptive round. No later choice needs to preserve strict signs which were merely guessed.

## 3. Length and physical price

Choose an integer $`s\ge2`$ with $`(2s-1)/2\gt C`$. At each round take $`q=\lfloor(N-1)/(2s)\rfloor`$, at least $`N/(4s)`$ for large $N$. For example $`h\le\log n/(4\log(4s))`$ keeps every new size above $`\sqrt n`$ for large $n$. If $`h=o(\log n)`$ the total reduction is by a factor $`n^{o(1)}`$.

When the support is affine on the new hull, choose a vertex maximizing at the mean of the retained list. Any such vertex wins on every row because its nonnegative deficit is affine there and has average zero. Pairing that vertex to the indicated words gives the stated subtable. Ties require no deletion and all actual losers remain columns. The [valid-set bound](../tp-tuple/checks.md#lean) gives $`\mathrm{rank}_+(S_Q)\ge(3/2)^q`$. For $`m=r`$, use $`t=\lceil r/q\rceil`$ blocks, zero-padding the last. All disjoint inputs have positive product and a single hit kills precisely its own block. This gives $`(3/2)^{m/t}\ge(3/2)^{q/2}`$ with independent maps. The choices of laws, words, padding and winners require no communication.

For the circuit claim, include all affine gates of fan-in at most two in the depth. Partition layers into consecutive groups of $`u=\lfloor\log_2\log_2 n\rfloor`$. Once previous groups are fixed, inputs to the next group are affine. Unfold the dependencies of any one gate within its group as a binary tree with at most $`2^{u+1}`$ nodes. For each choice of branches at its maxima, the comparisons are affine forms of the original prices. Taking their union over the branch choices at all gates in the group still costs only polynomially many forms, because $`2^u\le\log_2 n`$. One sign round fixes the group, with a fixed branch chosen at equality. Thus depth $`o(\log n\log\log n)`$ gives $`o(\log n)`$ rounds. The same reasoning applies to any fixed fan-in by changing the logarithm base. An arbitrary dense linear combination in one gate cannot be counted as a binary gate.

## 4. Why charging these rounds to a lift fails

A one-dimensional example tests the inference from small lift cost to shallow sign decisions. On a segment of actual prices let $x$ be a pair probability ranging over $`[0,1]`$. Use the affine reading of mass $z$, which is one at actual prices. Set $`u_0=x`$ and $`u_i=|2u_{i-1}-z|`$ through level $s$. On the segment $`u_s`$ has $`2^s`$ monotone linear pieces with slopes alternating in sign. This follows by splitting each earlier piece, which maps onto the full unit interval.

Represent every signal as the difference of two convex homogeneous signals by splitting signs and using the [two-branch comparison lift](../tp-tuple/tuple.md#5-supplying-the-comparison-geometry). Charge the sum of the convex maxima so introduced as the physical support. It costs $`2s`$ inequalities. Whenever the sum is affine on a subinterval, every convex summand is affine there, so $`u_s`$ is affine there too. This body therefore requires $`(M+1)^h\ge2^s`$ for an $h$-round description with at most $M$ affine cuts in a round. At every open interval of fixed earlier signs only $M$ new cut points are possible. Ties at the endpoints cannot provide open intervals.

Take $`s=n^2`$. The example fits the counting budget and defeats the depth inference even though its entire influence disappears by fixing the pair reading to zero in the initial cube. Likewise [the earlier matching sum](../tp-tuple/threshold.md) buys its tests at the price of its own lift. The polynomial comparison body there is not known to fit the present budget. The [chain bound](../tp-tuple/chains.md) controls unchanged projections but gives $`q`$ of order $`\log n`$ with no super-counting consequence. Asking that every direction be distinguished, including ones immaterial to the words, risks charging the wrong operation.

## Prior comparison

[SWITCH](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch/orders.md) already defeats the ordinary pair order by a full subset copy. [DENSE](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/walls.md) at `a05955782ae6ba6f5c0e31d0f017d8a25222dc71` supplies balanced opposite copies and the probability estimate on triples. Its triple conclusion concerns cubic width. Here the pin, filler averaging and variable subset sizes preserve a **full quadratic subset table** through each adaptive round. [DESCENT](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-descent/descent.md) uses tight subset masks with extra product bits to get a numerical rank obstruction. Positive corrections there can change zeros. The folded interval is the standard triangle construction as in [Telgarsky, 2016, Lemmas 3.8 and 3.10](https://proceedings.mlr.press/v49/telgarsky16.pdf#page=8), reflected in the output. No depth result for arbitrary projections is imported. Priority and independent review are open.

## Exact checks

Run `python3 -B programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-tuple-budget/rounds.py`. [The fixture](rounds.py) traversed 155,925 balanced assignments up to irrelevant symmetries for $`q=3`$ and $`s=2`$. The three fixed sign rows with support on four, eight and twelve labels survived 315, 54 and 1,350 times. The bound $1/27$ on the fraction is conditional on compatibility of the blocks in the full-support case, so the unconditional fraction can be strictly smaller. A separate two-round check with $`r=53`$ verified 2,705 and 145 tight incoming subsets against all retained words, ten fixed affine comparisons, the uniform filler coefficients and all 64 final entries. These small sets check the identities and sign preservation. The general existence and cost arguments are by hand.
