# Keeping every other pair witnessed

A direct path from a NOT output to a later NOT input can exist without a comparison on a specified chain forcing that path. Here is a way to force **all** the allowed paths on the same chain. Fix any ordered matching $M$ on $`k\ge1`$ positions as in [the list problem (1)](packing.md). In this note use positions $`0,\ldots,k-1`$. Say $`i\to j`$ is hit if some two words give (1) for that pair. Let $A=N(M)$.

**List claim.** There is an admissible list of length at least $A/4$ with a designated sublist of at most $2k+1$ rows. Keeping just these rows already gives both values at every bit and hits every forward pair outside $M$. Any intermediate length up to the constructed length is available by thinning, as long as the designated rows are kept. The same construction works with any supplied admissible list length in place of $A$. In particular it works on the explicit [largest color class](packing.md#one-sum-and-one-parity-per-group).

## Joining two families

Write $q$ for the mate of 0 if present. Remove 0 and also $q$ if present, keeping the remaining matching and order. From the original list keep a most frequent joint setting of the removed positions and project them out. This retains at least a quarter of the original size, or half if 0 is unmatched. The projection remains admissible since both removed bits were fixed.

* **First bit one.** Reinsert the removed positions with values one in all these projected words. Include also the word $z$ with ones just at the removed positions. It is least in this branch and loses no one in comparisons within the branch. The only gains that could be new from reinsertion would have to occur at fixed positions, which is impossible.
* **First bit zero.** On all remaining matched pairs allow just $00,10,11$ and allow arbitrary other bits, including $q$ when present. An earlier word having a one at the matched end already contains its start. Thus no prohibited comparison within this branch is possible.
* **Across branches.** The first gain is at 0. The only possible prohibited drop would be at $q$. The later branch fixes that bit to one. Sorting the union therefore works for every pair of words.

The second branch need only supply the designated rows below. No free extra marker position has been used.

## Explicit simultaneous tests

Keep $z$, the all-zero word and the word with first bit zero and every later bit one. Comparing the last word to $z$ hits all allowed arcs from 0 at once. These three rows already give both values at every position.

For each $`i\gt0`$ keep two rows with first bit zero. In the first put ones everywhere else except at $i$ and at its mate if that mate comes later. In the second put ones exactly from 1 through $i$ inclusive. Both obey the rule of the zero branch. In the first, any later mate that would have needed a zeroed start has also been zeroed. In the second, a one at any end has a one at its earlier start, aside from the removed pair. The two rows agree before $i$, gain only at $i$, and drop at every later allowed target. This gives the claim.

Consequently adding simultaneous hits costs at most two bits of list capacity. Requiring a linear number of designated rows can be necessary. If every consecutive pair is allowed, a list hitting all of them has a binary prefix-tree split in each of the first $k-1$ positions since a sole gain must be the first change. This needs at least $k$ leaves.

## The physical gates

Let $x$ be the raw Hamming weight, $`g\ge1`$ integral, $`D=1+\lfloor P/g\rfloor`$. Given $D$ increasing admissible words $`w^0,\ldots,w^{D-1}`$, implement the [Lift2 list criterion, formula (3)](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-synth/contexts.md#exact-criterion) at `ced9308d926552ac8bc2299f93a186d533e376c9`. With $`N_j`$ the earlier positions except for the forbidden predecessor if present, take

```math
       p_j=\bigvee_{b:w^b_j=1}
          \left([x\ge gb]\wedge\bigwedge_{i\in N_j:w^b_i=0}n_i\right),
       \qquad n_j=\neg p_j.                                         \qquad (10)
```

Use a fresh positive cone per input, sharing raw positive thresholds and the individual NOT outputs. At $`d=\lfloor x/g\rfloor`$ the true term for $`w^d_j=1`$ passes, by induction. If $`w^d_j=0`$, an earlier term with a one there has some earlier gain by lex order. At least one such gain is allowed by (1). The corresponding complemented signal is zero and kills the term. Later terms fail by weight. Thus $`p=w^d`$ exactly. Every raw chain traversing all weights realizes that one list, including the possibly incomplete last bin.

Decode a word by conjoining $`p_i`$ for its ones and $`n_i`$ for its zeros. Exactly one flag passes. Follow with prefix ORs for the padding controls. None of these gates feeds back into (10). All binary gates and $k$ physical NOTs together up through this stage cost $`O(P^2+D(k+1)^2+k)`$ with the positive unary threshold table. No disallowed direct path is created. For a hit from $i$ to $j$, the earlier row provides a term in (10) containing $`n_i`$ and passing at its own rank. More generally the rise of $`p_i`$ is the only exposed complement that can fall on that comparison, so any realization of the same word requires this direct path. This is a statement about one actual chain and one installed graph.

[Witness.lean](Witness.lean) checks exclusion under the union and the comparisons at every allowed pair. [physical.py](physical.py) uses [the published binary gate replay](../l3-omitted-arcs/selector.py) at `212b39e6d88f33b26c9d0a94d87458b1cef65727`. For 2,139 orders with up to ten matched endpoints, including a free first bit, it checks all row pairs, both values at each coordinate, the physical paths and 121,848 raw weights. It then takes a 100-bin list from the nested example, once with a free first bit and once with a first bit matched to the last. All 512 and 544 allowed arcs respectively have hits. At $P=498$, $g=5$, the gate counts through prefix flags are 259,199 and 260,194. These finite checks stop at the interface to the full decision.
