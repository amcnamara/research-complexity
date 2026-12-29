# Many charges at one unit drop on an actual hard chain

The obstruction here concerns the **upper-end injection** in [the sampled square test](sample.md), if one tries to omit the discard step. Even for a full decision passing *every* simultaneous replacement, an upward edge of label drop one can receive arbitrarily many charges. All labels below are actual NOT-input words on one product, with the complementation and reversal used for physical zero replacements in [the first estimate](first.md). This does not refute the proposed optimum. The example itself pays the full joint price.

## A list and its charges

Take $r=8b$ disjoint supplies with all sources first. The first $4b$ by target order are the early group in the all-pairs proof. Within this group the first $2b$ by source are the ordered pairs of positions $`p_1,p'_1,\ldots,p_b,p'_b`$ forming the label set $I$. The next $2b$ consist of $b$ positions $q_j$ followed by $b$ positions $u_s$. These form the variable group $D$ of [the square calculation](sample.md#one-sided-square-inequality). All these letters denote sources, with a separate matched target for each. Take $`1\le h\le b/2`$ growing, for instance $`h=\lfloor b^{1/4}\rfloor`$.

Use the following complete list in one header block, in increasing lexicographic order in the reversed coordinates. Bits common to the block need not be mentioned in comparisons.

* In an ordinary row all $p_i,q_j$ are one, all $p'_i$ zero. The set $C$ of ones on the $u$ positions has size $h$, or is the full set.
* In a second kind of row choose $i,j$. Starting from the full ordinary row, clear $p_i,q_j$ and set $p'_i$.
* For **each** such row allow every vector $T$ of $b$ bits on the targets of $u$. All other early targets are one. The later matching sites are fixed in this block. Append an unchanged copy of $T$, then common zeros. The same header occurs throughout.

The $p_i$ are usable on every ordinary row for the one rule (2). Indeed a word lacking $p_i$ must have lost a $q_j$ before the target of $p_i$. Each $q_j$ is usable because any word lacking it differs earlier on the $p$ positions. The raised $p'_i$ is usable on its second-kind row since $p_i$ is missing there and no row has both $p_i,p'_i$ zero. An ordinary row with $u_s=0$ and $T_s=0$ has the required alternative at its target just by changing $T_s$, with the copy later. Other blocks cannot witness a prediction here since their headers differ.

Take an ordinary word $w$ with $`|C|=h`$, any $i,j$, and such an $s$. Let $e$ denote a unit vector at the subscripted position. In the notation of the square test put

```math
       y=w-e_{p_i},\qquad v=y+e_{u_s},\qquad x=v-e_{q_j}.
```

The decreasing extension by maximum label above each point has

```math
           F(y)=F(v)=2i-1,\qquad F(x)=2i .
```

To see this, the only possible labels in this fibre are $p_i,p'_i$ since all other nonvariable coordinates are fixed. The full ordinary row with the same $T$ supplies the first label above all three points. The second needs a missing $q$ and can lie above $x$ by choosing $j$. It cannot lie above $v$ or $y$. The argument uses the very labels after **usable** deletions.

Consequently each triple charges $x\to v$, of drop **one**. For this fixed edge replace $s$ by any $s'$ in $`C\cup\{s\}`$ with $T_{s'}=0$, using the ordinary row missing $s'$ from that union. The same edge is charged again with the same label. There are $h+1$ such charges when $T$ vanishes on the union. More generally a fraction tending to one of the target vectors have at least $h/3$ zeros on $C$ and at least $`(b-h)/3`$ zeros outside $C$, by the binomial tail bound. Thus a typical such row has $`\Omega(b^3)`$ triples with multiplicity at least $h/3$ on these unit drops. On it at most $h$ early sites can give a prediction error since only ones in $C$ can have source one and target zero. There are linearly many usable sites of the first two types and available zeros of the third type. Discarding words with a fixed positive fraction of erroneous sites cannot remove this example when $h=o(b)$.

## Place the list before fixing the decision

Use [the single physical selector with special bins](../l3-simultaneous-changes/selector.md) at `bd683333bca2dc320428bf7e6526285a648eb8ea`. Keep its two intervention bins, $`g=\lfloor\ell\rfloor`$, basic bin width $`B=g-\min(r,\lfloor g/2\rfloor)`$, rank $`d=\lfloor |x|/B\rfloor`$ and number $`D_*=1+\lfloor P/B\rfloor`$. The span receiver permits any number of enabled columns from $P$ through $P+g-1$, including arbitrary nullity, by [the checked interval result](../l3-review-images/review.md) at `ae8e3b973120a86cd4d12ca768dcaa5a0c3fa39a`. Use the same matrix of port columns with $P$ independent identities. Enabling the first $P-Bd$ identities yields weight $`P+(|x|\bmod B)`$ and the original answer. Each identity has its own private row with target coordinate zero.

Under the three lower premises use [the interior placement](../../reports/2026-12-29-063129-hour-seven.md#lower-direction-with-the-original-alphabet) at `c68d8b7635d8257066d6dc50971722673a08d8cd` inside $`[5P/8,3P/4]`$ at auxiliary price $P^{25}$. This lies well beyond the two special bins. On the fixed product start at top and save a minimum **raw weight** success of each fresh task. The sequence depends only on the product. Its honest bin numbers strictly drop. Indeed if on a task the least success bin were at least the greatest failure bin, a positive comparison would solve it. At the greatest failure bin fix the corresponding identity permissions in the positive receiver. Accept above the bin, reject below it and use the receiver within it by two positive count thresholds. Its size is below $P^8$. This contradicts the placement. The ascending raw chain thus gives $`M=\Theta(P/\ell)`$ distinct bin numbers, called anchors. No gate sees membership in the product.

The displayed list has

```math
                   H=\left(\binom bh+1+b^2\right)2^b
                         =O(2^{2b})
```

words. Since $8b\le\ell/3$, it fits within $M$. Partition the anchors into successive runs of length $H$, ignoring the final remainder. Some run spans only $O(H)$ bins, since the runs are disjoint and $`D_*/M=O(1)`$. Give exactly the interval from this run's first through last anchor its own header block with two more raw thresholds and two paid NOTs. The two leftover portions of the previous data block continue to use the old ordinary construction on separate lists, with the same physical NOT positions.

Enumerate the new block in **decreasing** physical bin order. Give the anchors the displayed rows in order. For intervening bins retain the last anchor's row but use an increasing binary offset after the copy of $T$, starting at zero at each anchor. This requires at most $2b+O(1)$ positions. Complement all digits for the physical inputs. The actual lists are strictly increasing in physical bin order. Even **deleting the entire set of matched targets** preserves strict order in this block because $T$ is copied. The other blocks have different headers.

## Realize the list on actual wires

Use the first $r$ nonheader positions as sources. Put the matched targets immediately after the sources, the early group first. Reserve $b$ copy positions and the binary offset positions after the targets. The number needed is $`2r+3b+O(1)\lt\ell-L`$ for large $P$. Take the original

```math
   K=\max\{2r,\lceil\log_2D_*+\tfrac32\log_2(1+r)+C_0\rceil\}
```

nonheader NOTs, for a sufficiently large fixed $C_0$. Free positions are set to common bits in this block. In the original data blocks the weighted level on the first $r$ positions and the arbitrary suffix work with these target positions too. A false term at a target with differing source prefixes still has at least two preceding gains. With equal prefixes a gain cannot be at a source. Keep the original formula excluding the matched supply on those blocks.

Inside the new block call all positions except the marked targets stable. Generate the stable inputs from only previous stable outputs and raw thresholds. For stable position $j$ use the OR over physical ranks $l$ with label bit one there of the terms

```math
             [d\ge l]\land
             \bigwedge_{i\lt j:\ i\ {\rm stable},\ w^l_i=0} o_i ,
```

where $w^l$ is the physical label and $o_i$ the physical NOT output. A term from an earlier rank claiming a spurious one is blocked at the first gain of the stable list. For the designated targets use the same synthesis on **all** preceding positions. It realizes the complete list in the honest case. Gate each block's expression by its header flag before the single physical NOT at that position. Use separate positive formulas, sharing only the raw thresholds, header flags and NOT outputs.

For any simultaneous set of interventions all stable positions in the new block are unchanged. All gated-off terms remain off. Decode its unique live rank by the stable inputs and outputs alone, and supply exactly the basic identities to the receiver. In the old data blocks decode by the original full list, and at the two earlier special bins keep the original optional identities. Return the receiver alone. Every marked supply is still directly present and effective for either constant on both signs at one of the earlier special bins. At the new anchors the collision errors are genuine effective changes by (2). Total price is $`P^{6+o(1)}+O(P^2+D_*K^2+r)=o(P^8)`$, with $K+6$ NOTs. The circuit qualifies for every simultaneous trial without hardness assumptions on its use.

Every trial distinguishes all anchors by its stable sublist or its unchanged original data labels. Its word increases along raw chains by the first differing NOT input. Each minimum-weight success is therefore missed by every top guard. It minimizes the honest word too, since the honest word is an increasing relabeling of weight bins. Thus this is a permissible [common descent with the original hard intervals](../l3-simultaneous-changes/pool.md#one-chain-paid-at-a-fixed-polynomial-price). Reversing and complementing yields the displayed collision list on that very chain. All anchors in this header block have offset zero. Filler bins are absent from this chain.

**Scope of the failure.** The new block is a vanishing fraction of the whole chain at this price. The example disproves bounded multiplicity per edge, even allowing any constant times the actual drop plus one. It leaves open a proof by controlling the aggregate weight of the repeated charges. No cheaper upper bound is claimed.
