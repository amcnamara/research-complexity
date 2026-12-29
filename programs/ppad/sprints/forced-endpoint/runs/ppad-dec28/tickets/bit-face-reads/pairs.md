# A hard family for the unmodified rim with a supplied neighbourhood

The zero-repeat [rim counterexample](rim.md) concerns a particular family. **On the same original grid and filling there is another polynomial-time printable family with proposal locality six for which the linear distinct reread bound holds.** This remains true with a signed address and any fixed-radius array of actual neighbouring labels, even including their binary coordinates, supplied as part of the word to check. The construction below is independent of the caps on the change of names.

## Claim and data

Use [the same model](center.md#data-and-cost), now writing $m'$ for the number of bits of each new vertex, $`N'=2^{m'-1}`$, $`L'=128N'`$ and $`A'=48N'`$. Use the [original rim rule](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex/geometry.md#filling-a-tile) in all tiles. Keep the base change at $`A'+7`$, the half at $`L'/2`$, and the same geometric selector $o$. A word can consist of the bare address or also include the sign, the ordered labels, or the list of labels at all vertices $`(X+i,Y+j)`$ for $`|i|,|j|\le r`$ in a fixed order. Here $r$ is any fixed nonnegative integer chosen before printing. Encode labels in two bits. Allow the corresponding absolute coordinates as well, with an outside marker and zero data off the triangle. Reject every inconsistent word, even at a full address. Adjoin polynomial zero padding, then apply any permitted $H$ as before.

For all fixed $a,b$ and sufficiently large $m'$ in the family, the exact deterministic fixed scan satisfies

```math
D+O_{a,b}\left(\frac{m'}{B_0}\log_2 w+1\right)\ \ge\ \Omega_{a,b}(m'),
\qquad B_0=\Theta_{a,b}\big((m')^{1/(512ab)}\big).
\qquad (6)
```

Here and below constants can also depend on the fixed radius. Thus polynomial width forces linear distinct rereads. At identity constant width and $`O_r(m')`$ repeats suffice. With an inverse table, constant width and $`O_{b,r}(d)`$ reads suffice for full length $d$.

## Local proposals

Use several disjoint copies of the [printable shore graph](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/graphs.md#polynomial-time-generation-independently-of-the-two-locality-bounds). For a growing integer $h$ take levels $`1\le j\le\lfloor h/3\rfloor`$ with

```math
n_j=2^{h-2j}\ \text{vertices per shore},\qquad t_j=2^j\ \text{indices per batch}.
```

Start at sufficiently large $h$. As in [the rim construction](rim.md#four-forms-of-address) use diagonals and shifts along the cycle, with corrected bits $`x_{ij}\oplus[i=1]`$ within each graph. Denote by $x$ the concatenation of the raw edge words. At each vertex test each other corrected incident bit against the diagonal. Thus every vertex has one or two tests.

At each level partition the indices consecutively into batches of size $`t_j`$. A batch includes both shores at those indices. Say it passes on a shore when every test there holds. Write $Q$ for the condition that every batch passes on at least one shore, with choices independent between batches. Write $C$ for passing on **both** shores in every batch. In $C$ each component has just one corrected value by connectivity. These conditions do not test the colour.

Use a vertex word in the following order, most significant first.

| Field | Meaning |
|---|---|
| $c$ | Colour |
| $x$ | Raw edge data |
| $z$ | One flag per condition below |
| $g$ | A bit for spacing |
| $s$ | $`p-2`$ spare bits |
| $e$ | Final bit |

Choose $`p\ge3`$ with $`2^{p-1}\gt 10(r+2)`$. Impose these conditions.

* Require $`c=0`$, each spare bit zero, and $`g=1`$ or $`x_i=0`$ separately for each raw bit $`x_i`$.
* In each batch take every pair consisting of one left and one right test. Require their OR when $`e=0`$, their AND when $`e=1`$.

Pairing gives exactly $Q$ at zero and $C$ at one. For example if some left test fails, all opposite tests in the batch must then pass at zero. The number of paired conditions is at most $`4\sum_j n_j t_j=O(2^h)`$. Consequently $`m'=\Theta(2^h)`$, and each **fixed** level has size a positive constant times $m'$ for all sufficiently large $h$.

Both proposals copy $`c,x,g,s`$. The successor flips $e$. For each condition it writes zero to its flag when the condition passes and the complement of the old flag otherwise. The predecessor copies all flags. Its final bit is zero at $`e=1`$. At $`e=0`$ it is the XOR of the raw diagonal bits of rows one and two of the first graph. This is one whenever $C$ holds. These are truth tables on at most six names for the successor, including the flag itself, and at most three for the predecessor.

**All edges.** Mutuality forces every flag to equal its successor output. This is possible precisely for a zero flag and a passing condition. Conversely then the predecessor sends the final bit back correctly, using the stated implication for $C$ on a reverse step. Thus for each $`(x,g)`$ satisfying the spacing condition, put

```math
T(x,g)=2^{|z|+p}x+2^{p-1}g,\qquad J(x,g)=T(x,g)+1 .
```

There is an edge $`T\to J`$ exactly under $Q$ and a return edge exactly under $C$. No other edge occurs. In particular the origin has $`x=g=0`$, every left test passes, some right test fails and the predecessor fixes it. This is the required valid source with successor one. Every $`Q\land\neg C`$ contributes one negative $T$ and one positive $J$, except that zero is omitted. All other words are internal or isolated. Every answer is blue. Extra words allowed by different batch choices have been included in this count. This is a new family of graphs, with the exact signed correspondence to **their own** noninitial endpoints.

## Geometry and the stencil

The only full addresses are the following, subject to the preceding exclusions.

```math
\begin{array}{c|ccc|c}
&X&Y&o&\text{sign}\\ \hline
T&A'+16T+15&16T+8&1&-1\\[0pt]
J&A'+16J+7&16J+1&0&+1
\end{array}
```

Indeed every such edge departs to the right, turns after one step, and arrives from the bottom. The balanced source tile has no full face. Decoding the vertex is the same shift and subtraction as before. The half is literally its colour. The numbers of negative and positive faces differ by one.

For $`g=1`$ the occupied diagonal indices of different pairs are separated by at least $`2^{p-1}-1`$ even accounting for the origin pair. Routes of any pair stay in the two-by-two square of tiles on its indices. No other routes can come within distance $r$ of a full face. Here the radius is in **lattice units**. The empty balanced tile is identically zero. The base strip and outer sides are also farther away, for large $h$. Thus the **whole actual stencil** for $`g=1`$ is fixed separately on $T$ and on $J$, including the marks of the turn tile whenever visible. The exceptional $`J(0,0)`$ has its own fixed stencil, including the base strip and any outside markers.

Even absolute coordinates of stencil sites have only constants and copies of $x$ on each regular template. Factor out $`16\cdot 2^{|z|+p}`$ in each coordinate after the fixed horizontal translation. The remaining offset before adding a stencil displacement is $`16\cdot 2^{p-1}`$ plus at most 31. It stays strictly within that radix for either direction of displacement. In the high part the horizontal translation adds the fixed prefix 011 above the blue data bits, vertical prefix 000. There is no carry or borrow into $x$. A fixed outside code may be used for exceptional sites. For absolute coordinates one may use $`m'+7`$ bits per coordinate to include the far boundary.

A scan must check **every** supplied bit. At identity one can check the $T,J$ and exceptional templates in parallel by flags, comparing all copies of a raw bit together. Check the conditions for spacing and the flags. Then read incident pairs of edges to test the two shores in each batch, computing $Q$ and $C$ by accumulated conjunctions and the within-batch choice. This costs $`O_r(m')`$ reads at constant width, with a fixed common order. The inverse simulation gives the claimed general upper bound. The proposals, label circuit, template constants and address decoder have $`O_r(m')`$ bounded fan-in gates and $`O_r(m'\log(m'+1))`$ description bits. For the given constant radius the labels can be evaluated directly at every stencil site at the same asymptotic cost. The large graph levels can be generated in polynomial time by the pinned girth construction.

## Cover bound with extra allowed words

We give the modification of the [overlapping layer proof](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/obstruction.md) in detail. In particular we do **not** assume that passing a batch forces every batch to use the same shore.

Fix $a,b$, set $`k=ab`$, $`s_0=2k`$, $`l=64k`$, $`R_0=4kl`$ and $`\eta=2^{-R_0}/512`$. Choose a fixed level $j$ so large that $`s_0^3/t_j\le\eta/2`$. For all sufficiently large $h$ this level occurs. Write $`n=n_j`$, $`t=t_j`$ and $M$ for its edge count. Fix every other component to the common word with corrected values zero. Put $`g=1`$. On this level vary **all** left words or **all** right words with nonconstant corrected labels. Each has $Q$ and fails $C$, so its $T$ face is present. The old zero data are allowed here because the guard prevents the vertex from being zero.

Extend the $T$ template to arbitrary raw words in this level simply by copying the indicated bits and inserting constants, even where there is no such full face. Follow by the actual padding and $H$. Write $E(x)$ for this map of the level data. Each row reads at most $a$ of the $M$ edges. Use the inverse rows for the $X$ data slots to recover every raw bit with at most $b$ reads apiece. These decoders recover the data on **all** extended templates. On **any** accepted word decoding to $`o=1`$, the recovered data necessarily satisfy the batch condition $Q$ of this level, whether or not the other levels stayed fixed.

Partition all read names by [first decoder touches](center.md#the-address-bound) for this level alone, at most $`B_0`$ such marks per block. Record the boundary states, the repeated names' values and at most $b$ bits determining the decoded $o$. Applied to the chosen $T$ words this gives products covering their images, with count $W$ bounded by

```math
\log_2 W\le D+b+\frac{bM}{B_0}\log_2 w .
\qquad (7)
```

Every mixture from one product must be accepted and decode to $`o=1`$, hence satisfy $Q$. The proof needs no further restriction on the other data of such a mixture.

### Force an opposite failure in each live batch

For one shore, say the left, allow a different left labelling in every block of the fixed partition and decode the resulting mixture. Permanently pinned labels must always be zero. Our aim is that all left equality tests hold on **every** such mixture outside a small set of discarded batches. Each test uses at most $`s_0`$ distinct left indices by following its two edge decoders back through the forward rows to their left ends. This bound counts indices across all blocks together. A test is active if some allowed mixture can fail it. Its unpinned support is nonempty when active, by recovery on the common all-zero labelling.

A batch is live if among the opposite vertices in that batch there is a diagonal-shift test whose two left ends are both unpinned. Otherwise discard the batch. Each pinned left vertex meets two opposite diagonal-shift pairs, so at most $`2P/t`$ batches are discarded for $P$ pins. The same calculation works with the shores reversed.

In a round, take a maximal packing of active tests from live batches with disjoint unpinned supports. Let its size be $z_0$. To count it, temporarily force one opposite failure in **each** live batch. Choose one available opposite test there and prescribe consistent labels on the two decoder supports for that test, throughout all blocks. Use a single alternating labelling of the unpinned indices by their parity, and zero on the pins. Both ends of each selected pair are unpinned consecutive cyclic indices and $n$ is even. Thus every mixture respecting this temporary freeze fails every selected opposite test. The supports include the two ends by recovery on all assignments. In particular when there is a live batch, every diagonal assignment respecting the freeze is nonconstant and its $T$ face exists.

This costs at most $`s_0 n/t`$ temporary labels and removes at most that many members of the packing. On the remaining disjoint supports allow all bit patterns independently, holding all other labels fixed consistently with the freeze. In any one covering product at least one pattern of **each** remaining support must be absent among these diagonal assignments. Otherwise take the failing mixture for that test and choose in every block a diagonal image in the product matching its pattern there. The two recovered left bits for the test still disagree. The temporary freeze ensures a right failure in that very batch. This contradicts $Q$.

Writing $`\gamma=-\log_2(1-2^{-s_0})`$, the fraction of diagonal assignments in a product is at most $`(1-2^{-s_0})^{\max(0,z_0-s_0n/t)}`$. Therefore

```math
z_0\le s_0 n/t+(\log_2 W)/\gamma .
```

When no batch is live this inequality holds trivially. Release the temporary freeze and permanently pin the whole original packing's supports to zero. Every still-active test in a still-live batch has lost an unpinned dependency by maximality. Neither activity nor liveness can be gained. After at most $`s_0`$ rounds and a final discard of newly dead batches there are no live active tests. Per shore the final pin count is at most

```math
P\le s_0^2\left(s_0 n/t+(\log_2 W)/\gamma\right).
\qquad (8)
```

Run the argument on the other shore with its own pins. If $`\log_2 W\le \eta\gamma n/(2s_0^2)`$, then each side has at most $`\eta n`$ pins. At most $`2\eta n`$ vertices on that shore lie in batches discarded in its proof.

### Use the surviving comparisons

For completeness, here is the rest of the [marked argument](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extra-labels/padding.md#partition-by-decoder-reads) with the new losses. For each decoded edge $e$ and block $I$, let its demand be the raw edges used by forward rows in that block read by this decoder. A block has at most $`a B_0`$ demanded edges in total. Weight each such edge by the number of decoder demands containing it in that block. Total weight over blocks is at most $`k M`$.

Use the [forest condition](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/graphs.md) with $`\epsilon=1/(64k)`$ and $`B_0=\lfloor n^{1/(512ab)}/a\rfloor`$. In decreasing weight order keep edges greedily without cycles. In every prefix this obtains maximum forest size, losing at most an $`\epsilon`$ fraction in count. Summation by weight differences gives the same bound in weight. Root each tree and delete parent edges in the cheapest child-depth class modulo $l$, losing at most another $`1/l`$ fraction. Include isolated vertices. Components of each block forest now have diameter at most $`2l`$.

Drop every comparison edge $e$ with a demand containing an omitted edge, costing at most $`M/32`$ comparisons. Drop edges incident to discarded vertices on either shore, and edges incident to vertices within original distance $`R_0`$ of any pin. By degree three and the ball bound $`3\cdot2^{R_0}`$ the remaining number is at least

```math
(31/32)M-12\eta n-18\cdot2^{R_0}\eta n\ \gt\ 2n/(1-\epsilon).
```

Some connected component has more than $`a B_0`$ edges, or the forest condition on each would exceed $`2n`$ forest edges altogether. Choose vertices $u,v$ of this component at original distance greater than $`R_0`$, possible by bounded degree and growing $`B_0`$.

In each block put one label on each forest component, supplying both a left mixture and a right mixture. Respect the permanent pins. On the surviving comparison graph every vertex has a well-defined recovered corrected value from its own shore mixture, by the preceding batch argument. Across every comparison edge the two values agree. Indeed all forward rows its decoder inspects take identical inputs from the two mixtures in the corresponding block. The demanded raw edges in that block have the same labels at their two ends and the same offsets. Thus the recovered values at $u,v$ agree.

On the other hand take one incident decoder each for $u,v$ on their own shores. Together their forward lookups involve a set $Z$ of at most $`2k`$ shore vertices including both ends, by recovery on diagonal assignments. Join two vertices of $Z$ if they share a block forest component in any block. The class of $u$ cannot include $v$, since each join travels at most $`2l`$ in the original graph. Nor can a forest component meeting this class contain a pin, even allowing one further join, by $`R_0=4kl`$. In every block give value one to components meeting the class, zero elsewhere. On $Z$ all blocks agree with one assignment giving $u$ one and $v$ zero. The two decoders therefore return different corrected values by diagonal recovery, a contradiction.

This proves the lower bound on $`\log_2 W`$ and hence (6) by (7). The level may depend on the caps but the printed family does not. Taking the [existence graphs](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/graphs.md#linear-exponent-by-existence) instead at the chosen level for fixed caps permits $`B_0=\Theta_{a,b}(m')`$. The explicit polynomial-time claim uses only the first graph scale.

## Uniformity in the observation radius

One can even use **one** family simultaneously for all polynomial radii, with the lower bound measured in vertex length. In the construction take $`p=h^2`$ independently of $r$. This changes the spare and flag fields by at most $`O(h^2)`$ bits and still gives $`m'=\Theta(2^h)`$. For every polynomial bound on $r$ in $m'$ we eventually have $`2^{p-1}\gt10(r+2)`$. The stencil proof uses only this spacing, the empty tiles, and distance from the outer sides for the regular templates. The marked proof partitions by at most $`bM`$ decoder names even when a block has very many other coordinates. Consequently (6) continues to hold. The quantifier over radii is asymptotic for each polynomial bound.

The vertex and labeller descriptions still take $`O(m'\log(m'+1))`$ bits. Now the explicit neighbourhood data can cost $`O((r+1)^2 m')`$ bits per word. Compute the three template lists in polynomial time in that bound, for example by evaluating labels at the origin exception and at one regular pair with $`x=0,g=1`$. For the regular cases translate the coordinates as above. At identity, charge each additional supplied physical coordinate once. Group a copy with its raw bit when checking equality, also testing the exceptional fixed value in parallel. Check all other constants once per supplied slot, retaining just the three possible template flags. Only the subsequent batch and spacing tests can require repeated reads, totalling $`O(m')`$ repeats at constant width. The total number of reads is $`O(d)`$ and the upper bound on the minimum number of repeats is independent of the size of this additional list. A general prescribed bijection still admits the inverse simulation with $`O_b(d)`$ reads. None of these statements implies a lower bound linear in $d$.

## Where the supplied data matter

A scan computing all three face labels from a bare word can decide membership too, so a constant-radius computation charged to the **same** scan cannot bypass the bare lower bound. The stronger statement here also charges supplied neighbourhoods and checks their consistency on every input. In contrast, given promised correct labels of the three vertices at a valid face location, the three labels themselves decide fullness. Three free label oracle probes at a valid location have the same effect. Such promises or oracle calls remove the exact consistency test. Every one of the above families has constant common colour.

[Pairs.lean](Pairs.lean) verifies the general flag criterion, the batch equivalences and the missing-pattern implication after a temporary freeze. The last lemma takes the two supports, a failing mixture, an opposite failure on one consistent assignment and product closure for this pair of tests as hypotheses. [pairs.py](pairs.py) checks finite examples. The cover argument, the asymptotic choice of levels and the stencil analysis are by hand.
