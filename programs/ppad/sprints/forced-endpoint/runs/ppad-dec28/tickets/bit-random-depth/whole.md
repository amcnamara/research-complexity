# A cubic error exponent for whole observations

Use the [same model and clock family](bits.md) except that a probe now returns **both** maps on one arbitrary word. The goal here is the colour. With at most $R$ seed values, maximum depth over all tapes and inputs, and $`0\lt\varepsilon\le1/3`$ error on each input, let $`A=\log_2(1/\varepsilon)`$. The optimal depth on this family is

```math
\Theta\!\left(\min\left\{k,\ 1+\frac{k}{1+\varepsilon R}+A^{1/3}\right\}\right).
```

For unlimited randomness delete the fraction. At zero error the depth is $`\Theta(k)`$. The [earlier deterministic lower bound](../bit-binary-uses/depth.md) at `cf15e77f64cc51babab082a306d1ecd6664875d9` gives depth greater than $kn/(16m)$ by simulation with map bits, and a fixed distinguishing list costs $O(k)$. Taking the heaviest seeds as in the [map-bit proof](bits.md#lower-bounds) gives the term $`\Omega(k/(1+\varepsilon R))`$. Constant depth is necessary since both colours occur with identical public information. The remaining term needs a different distribution.

## Detecting ancestors in the last layers

Choose $1\le t\le k$. Take $t$ independent uniform masks below $8n$, with pool bits zero. Mark every data row where either of its data XORs ever returns one. All marked rows are live. For any fixed set of $s$ live rows the probability of missing all of them is $`2^{-2st}`$. To see this, condition in each trial on all clock and live bits. Each XOR uses a different inactive spare, whose independent mask bit must equal the corresponding conditioned bit. All these bits are below $8n$.

Now spend $t-1$ more whole observations propagating marks. Supply ones exactly on the currently marked data positions and keep all previous marks. Every live row with a marked parent is thereby marked, and no inactive row can be added. Thus any initial mark in the last $t$ layers reaches the unique last signal. Indeed each cell of one of those layers has a path to that signal by the adjacent-parent rule. For the final whole observation use the same mask rule and inspect the guard XORs. Answer short on any one, long otherwise. A long instance is always correct. A short-instance error requires missing the whole final triangle on the initial masks. Its probability is at most

```math
2^{-t^2(t+1)}\le 2^{-t^3}
```

since there are $t(t+1)/2$ cells. This uses $2t$ whole probes. The random part can use $mt$ bits and the propagation is deterministic.

**Finite support.** An initial miss depends only on the ordered input-name pairs at the data outputs in the last $t$ layers, since the same signal and spare positions can be ordered by **role** in the triangle. There are at most $`m^{2t(t+1)}`$ lists of these names. Union bound only over legal lists. With $R$ independent initial tapes, set $`j=\lfloor\varepsilon R\rfloor+1`$. The chance some list is missed on $j$ or more tapes is at most

```math
m^{2t(t+1)}(eR/j)^j\,2^{-jt^3}.
```

Choose $`t\ge16\log_2(m)/j`$ and $`t^3\ge4\log_2(e/\varepsilon)`$. Then $`2t(t+1)\log_2 m\le jt^3/4`$, and the other positive term in the logarithm is also at most $`jt^3/4`$. This proves existence of one public list of size at most $Rmt$ bits. It uses one uniform seed and no input-dependent setup. Take the ceiling of the larger threshold or one if larger. When this exceeds $k$, use the deterministic bound. This gives the asserted order and the unlimited-coin bound follows directly from the initial miss estimate.

## The fixed distribution

Here $`1\le t\le\lfloor k/6\rfloor`$. We will give a single finite distribution depending on $k,t$ against which **every** deterministic tree of at most $t$ whole tests has average error at least $`2^{-62t^3}`$. The tree may know the entire distribution. Treat early leaves as padded with arbitrary tests and extend any unspecified histories arbitrarily.

There are $`s=t(t+1)/2`$ cells in the last $t$ layers, renumbered as stages $1,\ldots,t$. Let

```math
M=2^{18t},\qquad J=2^{t+2}.
```

1. Fix the earlier data layers with their spares, a particular guard index $g$ and the two incoming spares for each cell of stage one. A cell of that stage reads the fixed preceding layer. Give each of the $s$ cells a disjoint block of $M$ candidate data indices outside those positions.
2. In each block draw a uniformly random ordered triple of different candidates, independently across cells. Use the first as its live position. Use the other two as inactive spares for its outgoing reads, in a fixed order. Each cell has at most two such reads. At the tip reserve one spare for the possible guard. Entries of the triple not read remain unused inactive positions. Every live record therefore has the two parent-spare pairs prescribed by the family.
3. For **each candidate position** allocate two separate private sets of $J$ pool names for its two data outputs. In each set draw a uniform unordered pair of distinct names independently. These latent pairs are used in the print if the candidate is inactive and ignored otherwise. Give the long predicate at $g$ its own independent pair from a separate private set of size $J$. Use disjoint fixed pool pairs for all remaining inactive records and ordinary guards.
4. Toss an independent fair coin. For long, use the pool predicate at $g$. For short, use the XOR of the tip and its reserved spare there. The short graph ignores the latent long predicate.

All draws are independent except for the stated sampling without replacement within each tuple or pair. Blocks, sets and fixed parts can all be public. To check space, $s\le t^2\le 2^{2t}$, so $`sM\le2^{20t}`$ data positions and $`(2sM+1)J\le2^{21t+4}`$ private pool positions suffice. Since $`n=2^{4k+8}\ge2^{24t+8}`$, there is room also for the fixed positions, at most $`3k(k+1)/2+2`$ further data indices and $6n$ further pool names. The private sets are disjoint even for draws later ignored. Every outcome obeys the two-use cap and has exactly the one promised answer. In particular the distribution makes no planted off-path exceptions.

## Counting placements for an adaptive tree

Fix a deterministic tree. We first sample only the candidate pool pairs from step 3. Define an auxiliary experiment to **count** suitable triples for these samples. This experiment can select placements with knowledge of masks. The actual distribution has already specified uniform triples independently of the tree.

Keep the predicate output at $g$ zero throughout the experiment. Until a block's stage it answers both data tests of every candidate by its latent pool pairs. After the tree has chosen its stage-$d$ word and **before** returning that whole answer, do the following for each cell of stage $d$.

* A surviving candidate has had both pool replies zero on the $d-1$ preceding tests. Look among the survivors for three distinct indices whose supplied data bits agree across all $d$ masks, including the new word. If possible take the lexicographically first such triple. Otherwise flag failure and take the first three indices anyway. Use the cell's own block and public history for this rule.
* Commit the triple as in the distribution and start using its live data record on this very test. All other candidate data records of that block continue with their latent pool answers.

On success, all earlier replies at a newly live record remain valid. For stage one there are none. At a later stage each of its two input pairs consists of a parent and that parent's outgoing spare. The two columns agreed through the test when that earlier parent was selected, precisely the required $d-1$ tests. Thus the new record also would have given both zeros throughout those earlier queries. Public outputs and the inactive records are unchanged even on inconsistent input words. Finally the tip and its guard spare agree through all $t$ tests.

### There are enough survivors with probability at least one half

Fix a block of stage $d$. Before its selection, condition on the latent pairs of **other** blocks and the history through $a$ earlier probes, for $a\lt d-1$. For any positive-probability history the possible pairs in this unselected block are a product of sets, one for each private set. In fact the supplied words are fixed by the history. All choices outside the block are determined by these words, their recorded replies and the fixed outside pairs, including choices made after a failure. No earlier choice sees an unexposed pair here. The only restrictions on this block are the individual XOR replies of the two data outputs at each candidate. Conversely any choices consistent with those replies reproduce that history by induction. In particular, conditionally the pairs are still independent and uniform in their respective allowed sets.

For a surviving candidate each pair has given only zeros. Within its private set partition the $J$ names by their columns of $a$ input bits. The pair is uniform among all pairs within one class, with classes weighted by their pair counts. Let $D$ count such unordered pairs. There are at most $`2^a`$ classes. Cauchy–Schwarz gives

```math
D\ge \frac{J^2/2^a-J}{2}\ge 3J/2
```

using $`a\le t`$. The next supplied word is fixed, and splits each class in two. A class of size $z$ loses at most $`z^2/4`$ pairs. Summing, at least $`D/2-J/4\ge D/3`$ pairs remain. Consequently a current survivor stays a survivor with conditional probability at least $1/9$ for its two replies together. These events are conditionally independent across survivors.

If there are $Z$ survivors, the next count has mean at least $Z/9$ and variance at most $Z$. Chebyshev bounds the chance of fewer than $Z/18$ remaining by $324/Z$. Initially there are $M$. Up to the first excessive loss in this block we have $`Z\ge M/18^t\ge 2^{13t}`$. A union bound over at most $`st\le t^3\le 2^{3t}`$ block steps bounds the probability of any excessive loss by $`324\cdot 2^{-10t}\lt1/2`$. This reasoning uses only steps strictly before a block's selection. It does not require independence of different blocks' loss events.

When all counts survive, even at selection time more than $`2\cdot2^d`$ candidates remain in every relevant block. Some three have the same column through the current word by pigeonhole. Hence the construction of triples succeeds with probability at least $1/2$ over the latent pairs.

### Returning to the original distribution

Fix any successful latent sample. At least one complete tuple of triples has been found, and the long predicate has a matching private pair through all $t$ tests since $`J\gt2^t`$. Under the distribution the probability of hitting these particular choices, conditional only on the candidate pool sample, is at least $`M^{-3s}J^{-2}`$. The original experiment draws its independent colour even on this event. With either colour the tree sees the same full history constructed above, since both possible guard replies at $g$ are always zero on it. Thus its error probability is at least

```math
\frac14 M^{-3s}J^{-2}\ge 2^{-62t^3}.
```

This is a lower bound on a fraction of **independently sampled** descriptions for every fixed tree. Averaging over its input-independent tape gives the same distributional lower bound for a randomized tree of depth $t$. A guarantee on every input therefore needs $`A\le62t^3`$ whenever the depth is in this range. Above the range we already have depth at least $k/6$. Combining the bounds proves the claimed order.

The upper bound here is for one bit. The lower bound also applies to a whole endpoint. The separate [map-bit procedure](bits.md#upper-bound-including-full-search) uses adaptive stopping at different records and cannot simply be divided by the number of outputs per whole observation.
