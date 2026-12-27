# The price of erasing half of every fixed batch

This sharpens [the free causal control](causal.md#a-matching-causal-relaxation-on-all-live-words). It uses the conditioned walk and replay argument of CHARGE at [`cadf3cfb1727fdee46ad6fb5d6550804ae837d87`](../mag-charge-rounds/lower.md) and [`d63c99bdb3e4552b416356b2bfd91a5a9acaab00`](../mag-charge-rounds/upper.md). The change is to require exactly half of **each batch** to be read, with no requirement of one reading from each pair. This eliminates the charge for simultaneous exceptions at the two ends of one pair.

Take a power of two $`1\le R\le n^{1/4}`$. In each block fix in advance $R$ disjoint ordered batches of $W=B/R$ raw positions each. In each round choose $W/2$ positions per block to read, using only the answers and earlier completed rounds. The other $W/2$ positions have constant readings. Require the count for every formal answer string and every history. Use free processing, exact projection lists and exact decision as in the causal control. The lower bound applies to every such schedule. The upper bound chooses the schedule and provides the required outputs even on absence, with arity $O(B)$, pins $O(QB)$ and query nesting $`O(n/\log n)`$. Rounds of free computation are separate from query nesting.

**Candidate.** The optimal price in this relaxation is

```math
 Q=\Theta\!\left(\frac{T\log n}{\log(2R)}\right).
 \qquad (25)
```

For the lower bound apply [CHARGE's equation (2)](../mag-charge-rounds/lower.md#the-test-in-one-block) to the positions of the first batch in each block. Set all other positions to zero. For any fixed string, in each first batch the skipped half is fixed. Give the sampled positions independent fair bits. If $j$ sampled positions in total are skipped, every compatible transcript class on these supports has size at least $`2^j`$ since later readings are all zero. At most one word per class can have the hypothesized true answer string, by recovery. Thus its probability is at most $`\mathbb E 2^{-j}`$. By independent supports and (2) this is $`2^{-\Omega(Ls\log n/\log(2R))}`$. Sum over the strings. This uses the cited walk estimate as a separate hand argument.

## A covering menu with room for additional readings

Work in a block with a nonempty catalog of size at most $`2^H`$, $H=6n^2\log n$. For bounded $R$ the answer can give the full index, with arbitrary fixed half readings. Hence assume $R$ exceeds a sufficiently large absolute constant. Put

```math
 \ell=\log R,\qquad b=W\lceil R^{7/8}\rceil,\qquad
 K=\lceil96H/\ell\rceil,\qquad D=\lceil16HB/b\rceil .
 \qquad (26)
```

We have $b\lt B/4$ and $K\le W/8$ eventually. Prepare a fixed menu of masks selecting exactly $W/4$ positions per batch. Any set of at most $K$ positions must lie inside one mask. A uniform independent choice within each batch covers such a set with probability at least $`8^{-K}`$ by successive sampling. A union bound over at most $`2^B`$ sets gives a menu of $`\lceil(B+1)8^K\rceil`$ masks. Its index length is $O(H/\ell)$, and the number of masks is at most $`2^H`$ for large enough cutoff on $R$. These masks are indexed by places in the schedule, before permuting raw labels.

Uniformly permute the block into the schedule. Call the first $b$ and last $b$ positions the ends, and the rest the middle. They are unions of whole batches. A first mask, padded by a fixed rule to $W/2$ per batch, specifies the end readings. Only the $b/2$ leading readings are used to start decoding the middle.

Two events hold with probability tending to one.

1. Any two catalog words agreeing on the middle differ in at most $K$ places. For any fixed larger difference the probability of containment in the ends is at most $`(2b/B)^K\le R^{-K/16}\le 2^{-6H}`$ for large enough cutoff. Sum over word pairs.
2. For **every** first mask, any two words agreeing on its padded leading readings are within distance $D$. The miss probability is at most $`\exp(-Db/(2B))\le\exp(-8H)`$. Sum over word pairs and at most $`2^H`$ masks.

## One reference and the counters

Fix a true catalog word $x$ and one possible first mask. Expose the entire leading part of the permutation, then the middle one position at a time. Use the first word $y$ in a fixed order agreeing with the leading readings as reference throughout the middle. Call a position active if $x$ disagrees with $y$. For this analysis stop if the current leading cell has diameter larger than $D$, a test known immediately after the leading exposure. Otherwise there are at most $D$ active positions on the whole block. Do not condition the random order on either global event above.

Just before each middle position is exposed, use the uniform cell of catalog words agreeing with the leading readings and the true middle prefix so far. For each unexposed position count this step as high if at least a $1/R$ fraction disagree there with $y$. At the start of a middle batch mark positions with at least $W$ accumulated high steps. Freeze the marks for the entire batch. A reader computes them by replaying the completed batches in order, after decoding those batches. No information from the current batch enters its choice.

At each step at most $DR$ positions are high by the diameter test. Thus the number of marks at a batch start is at most

```math
 BDR/W=DR^2=O(HR^{17/8})=o(W)
 \qquad (27)
```

uniformly for $`R\le n^{1/4}`$. Every marked position in the batch can be read, leaving at least $W/4$ slots for a second mask.

At most $H/\ell$ actual active positions occur when low. Each costs a factor below $1/R$ in the true successive conditional fractions, whose product is at least $`2^{-H}`$. For an active position that is high and unmarked, let $I_j$ indicate that the next exposed position has these three properties at middle step $j$, and write $p_j$ for its conditional probability. Use zero after stopping. There are always at least $b$ unexposed tail positions. Each active position can spend at most $2W$ steps high while unmarked, since at its last such batch start its counter is below $W$. Consequently, on every history,

```math
 \sum_j p_j\le 2WD/b=O(HR^{-3/4})=:V .
 \qquad (28)
```

For $`k=\lceil16H/\ell\rceil`$ and $z=k/V\gt1$, the product of $`z^{I_j}\exp(-(z-1)p_j)`$ has expectation at most one by conditional multiplication. Hence $`\Pr[\sum_j I_j\ge k]\le(eV/k)^k\le R^{-k/2}\le2^{-8H}`$ after increasing the absolute cutoff. Sum over words and first masks. Fix a permutation satisfying both initial events and this bound of fewer than $k$ high unmarked hits for every such choice. On every true history, at most $K$ active middle positions are unmarked. This last statement refers to the marks frozen before the respective batch.

## Using two names

For the ends, take the first catalog word agreeing with the **true entire middle**. Its differences from $x$ have size at most $K$ by event 1. Choose the first mask to cover these differences. This choice is made by the answer functions on the raw block. The reader needs only the mask name before the middle.

For that first mask choose a second one covering the at most $K$ unmarked active middle positions over all batches. In each middle batch read its second-mask positions and all its marks, padding to exactly half. Use a fixed half on impossible histories if the cell is empty or the union is too large. With the true names, the computed marks agree by induction with the true-prefix calculation. Every omitted middle position equals $y$ there, so each batch is fully decoded and its counters can be replayed. Once the middle is known the reader knows the reference for the ends. When the last readings arrive every unobserved end position agrees with that reference. The leading readings used to initialize the middle are part of the same end schedule. No position is read twice.

The two names and an absence bit cost $O(H/\ell)$ answers per block, and can all be issued in parallel. Use default half readings for an invalid name or absence. As in [the exact causal implementation with free processing](causal.md#a-matching-causal-relaxation-on-all-live-words), output the local index or absence and spend $O(LH/n)$ further queries merging. This proves the upper side of (25). CHARGE's changing reference and collision record solve the stricter pair problem. Here a single reference suffices because all marked positions can be read simultaneously.

## A polynomial row count in the physical graph

The [structural countermodel](cuts.md#a-countermodel-to-three-structural-deductions) was given with $`h=\Theta((\log n)^2)`$. All three negative conclusions there continue to hold if $h$ is the least power of two at least $`n^{1/8}`$. Indeed, for $w=B/h$ and $K=n^3$ as in (18),

```math
 h\sqrt{K/w}=O(n^{-5/16}/\sqrt{\log n})=o(1).
```

The reach length $`\lceil(\log n)^{3/2}\rceil`$ is still $o(h)$ and the parity argument is unchanged. The explicit two-word collision remains. This is a graph test only.

At $R=h$ in this polynomial range (25) is of order $T$, even with exactly half the positions omitted per batch on every word and string. With the original polylogarithmic number of rows (25) diverges relative to $T$. The distinction matters when using only the number of rows and predictable omissions per row. This relaxation gives no two-exit implementation of the counters, the masks or the intermediate decoding. In particular it does not assert (17) is such a reader, nor that the full gate budget permits the strategy.
