# A bound on the number of quick rejections on one support

Fix $P$ as in [the pool lemma](pool.md) and any set $U$ of whole suffix chunks of total length $`32Z\le M\le33Z`$. The ambient cube consists of the $`2^M`$ words obtained by XOR with a mask there and zeros elsewhere. This cube is used for **counting**. There is no assumption that the paired law is uniform on it.

Fix a full-domain machine with at most $`2^i`$ states and work letters each, $`1\le i\le n`$. Take $`w=Q/4096`$ as in [the product synthesis lemma](pieces.md). Under the conditions below the number of genuine NOs in the cube for which **some** eligible cut leaves fewer than

```math
T_i=\frac{Zw}{4096i} \qquad (4)
```

work moves through halt is less than $`2^{M-Z/32}`$ for large $n$. This bound includes all profiles, orientations and placements described below. The constants are uniform over the included indices.

## What counts as an eligible cut

The basic case is marker arrival, with arbitrary work and expense before advancing off the last input symbol. The general case allows a prescribed menu of at most $`2^{Z/4096}`$ configurations per input on its actual run from marker arrival through halt. The menu rule can depend on the machine, planting, named rows, profile and input. Fix this rule for the counting statement. A configuration means a point of the computation, including the tape, state and head. Look only at the actual continuation from that point. The machine receives no index or auxiliary information.

1. Any list of at most $`k=\lceil33Z/Q\rceil`$ distinct suffix chunk names is permitted if it includes every changed chunk. One can include unchanged chunks from outside $U$. Give the mask weights of all named rows. The **slice** consists of all arrangements at these weights, equal to $P$ elsewhere. In particular only arrangements within such a slice are needed for the comparison, including YES arrangements. A target may be described using any valid list.
2. Use disjoint consecutive work strips of $Q$ cells, each a copy of one named mask row in order or reversed. Allow zero copies and up to $`\lfloor Q/n^2\rfloor`$ per row, which covers every fixed bound eventually. The order of strips, gaps and orientation are arbitrary. Each site holds one of a pair of symbols for its bit. These pairs can be different at **every** position, including across copies. The rest is exterior. Rewriting, later computation and space are unrestricted.
3. For a particular target at its chosen cut, at most $`\lfloor Z/4096\rfloor`$ actual mask literals may be pinned. Every member of the slice agreeing there must have **one** menu point with the target's state, strip placement, logical assignments, orientations and per-position codes applied to that member's own bits. On all exterior cells scanned on the target continuation, the initial symbols there must equal the target's cut symbols. Use offsets from the cut head, so a common translation is immaterial. All comparisons have a permanent input marker. The target itself uses the displayed cut. Unvisited exterior data are irrelevant.

In item 3 one can require the conclusion only on a further product constraint of the kind below. Taking the whole slice suffices for [the original tagged layout](https://github.com/amcnamara/research-complexity/blob/cb1f05a645d0f8c70f54a65a6ac82886f7181211/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-witness/tags.md). In particular codes fixed throughout a profile qualify when the rest of that cut condition holds. The present test even permits choosing the code table after seeing the target, provided it works across the promised alternatives. It is essential that the target's observations be reproducible under those alternatives. A separate interpretation of each isolated word would not suffice.

**Optional extra information.** For each common shift of the logical $w$-blocks within rows, predeclare at most $`2^{Z/64}`$ products of local block sets. Intersect them with the given slice. These families can depend on the machine, planting, names, weights and shift. For each shift the target may specify a product containing it. Require item 3 only for the members of that product agreeing on the pins. This must work for every shift with the **same actual cut, layout, pins and target run**. The witness cut for a comparison word can depend on the shift. Only the label at one shift will be charged. See [the summary controls](limits.md).

## Group the executions

Consider a fast rejection meeting these conditions. If there are several witnesses, pick one. Record its named rows and weights. Give the pins by subset rank and their values. The name and weight fields cost $`O(kn)=o(Z)`$ bits. With $`kQ\le34Z`$, the log of the number of pin choices is at most
```math
\log\sum_{p\le Z/4096}\binom{kQ}p2^p
\ \le\ \frac Z{4096}\log(2\mathrm e\cdot34\cdot4096)+O(\log Z)\lt Z/128.
```

Give the state, the relative head extrema through halt and the terminal relative position. Each costs $O(n)$ bits. Record only strips intersecting this range, giving relative starts, assigned row names and orientations. Every such start lies in $`[-T_i-Q,T_i]`$. All this costs $`O(k(Q/n^2)n+n)=o(Z)`$ bits even if the preparation put the head at an enormous absolute distance. Include **no** per-position code table. The scanned region is contiguous because the head is local. Outside the recorded strips, all scanned cells are exterior for this comparison.

For every physical edge between consecutive logical bits of a strip, label it by the larger logical coordinate modulo $w$ with coordinates numbered from zero. Different strips have disjoint internal edges. Sum the actual later crossings by label. There is a label $`\sigma`$ with fewer than $`T_i/w`$ crossings in total. Use the associated logical grid of blocks beginning at indices congruent to $`\sigma`$ modulo $w$ cyclically in each row. Give the shift and the extra product label for that shift. Give every logical block's weight. The shift and weights cost $`O((1+kQ/w)n)=o(Z)`$ bits, the product label at most $`Z/64+1`$.

Leave aside the following logical blocks in **all** copies.

* Those touching an end of a row or wrapping around that row, at most three per row.
* Those containing the initial or terminal head position in a copy, at most two more.

For each physical copy of each remaining block record the ordered visits to that physical region, including all returns. An entry gives side and entering state. An exit gives side and state on landing outside. A crossing step writes only at departure. With a permanent marker no input values or waiting times are needed. The excluded start and halt blocks ensure every listed visit has both ends. A halting transition landing inside a block excludes that block. Visits can be empty.

All these visits enter across edges of label $`\sigma`$. Even charging both incident regions per crossing gives fewer than $`2T_i/w`$ visits. With a continuation bit per entry, two states and two sides cost at most $5i$ bits per visit. Final delimiters in placement order cost $`O(k(Q/n^2)Q/w)=o(Z)`$. Thus visit data cost at most $`10Z/4096+o(Z)\lt Z/256`$. No global interleaving or absolute visit time is encoded.

The number of groups is at most $`2^{Z/32}`$ eventually, since
$`1/128+1/64+1/256\lt1/32`$. The calculation charges no additional index for choosing the actual cut. The cost of multiple possible cut configurations on comparison inputs is paid next.

## Why a large group would reject a product

Suppose there are at least $`2^{M-Z/32}`$ quick negatives. One group $C$ then has at least $`2^{M-Z/16}`$ words. They all have the same pins, block weights and product label. Every two members therefore qualify as comparisons for one another. Their recorded positions agree, as offsets from each head. For each comparison input take the arrays of its initial symbols at those positions of the recorded strips at its menu points. By item 3 these arrays satisfy the hypotheses of [the sample lemma](anchors.md). Each code is for its own target. On the subfamily in (3), every target's codes applied to a donor's actual bits yield exactly the donor's initial symbols at the corresponding sites.

Refine once more by fixing the actual words in all the blocks left aside. This costs at most
$`(3k+2)w\lt Z/32`$ bits. The surviving family $G$ has
```math
\log |G|\ \ge\ M-\left(1/16+1/12+65/4096+1/32\right)Z
\ \gt\ M-Z/5. \qquad (5)
```

Take in each named logical block the set of all strings that occur there in $G$, and allow every combination across blocks. In the blocks left aside the sets are singletons. This product preserves the pins and the selected product constraint. It preserves every row weight because individual block weights were recorded. It gives words in the cube, since named chunks outside $U$ had weight zero, and unnamed chunks are unchanged.

Fix a reference in $G$ and any such combination. By item 3 its input reaches a menu point with the reference interpretation and exterior. From that point the following execution is forced.

* Run the reference on the exterior and unchanged blocks. Its initial exterior symbols agree wherever scanned, including when the head moves into new territory.
* For each remaining logical block take one member of $G$ supplying the selected block. For each of its recorded physical copies use that member's local visits, in order. By (3) the initial tape there agrees. Later visits use the contents left by earlier visits in the same region. This works for every copy using the same selected logical word. Unrecorded copies are never visited.
* Follow the reference order of handoffs. The side and entering state are the next prescribed ones. The local path supplies the prescribed exit and hence the next location and state. This includes adjacent replacements. The reference starts and ends outside the changed regions. Durations may change. Induction over the finite reference handoffs therefore gives the rejecting verdict.

This argument is the local projection and assembly principle of [the pinned path lemmas](https://github.com/amcnamara/research-complexity/blob/46519fb13419f5ab9ae49c0b35bc353bf615cdfa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-intervals/Visits.lean). Determinism and actual reachability make the path compulsory. Even one positive in the product contradicts full-domain correctness.

If fewer than $M$ positions lie in named rows, projection there still determines every word of $G$. If the named rows include extra zero rows, omit these rows from the circuit entirely. On the named rows in $U$ the Cartesian product has at least $`|G|`$ elements and ambient bit length at most $M$. Its deficit is thus less than $Z/5$ by (5). The [synthesis bound (2)](pieces.md) puts a YES in that very product, a contradiction.

This proves the claimed absolute count. The proof groups fast negative words directly. It does not analyze a uniform conditional arrangement at a selected weight, or assume the original product ever chooses just such an arrangement. The charge is on one actual continuation after its own cut.

## Replay and its scope

[menus.py](menus.py) checked the sample union bound on 144,640 tuples across all 255 nonempty subfamilies of the three-bit cube. The strict hypothesis held in 960 tests. It also checked the exponent margins above. For a marker example it used 1,296 masks, two writable copies per logical row, reversal and input-dependent choices among eight encodings. It verified 2,268 full replays across 522 classes, including 972 hybrid combinations outside their original classes. Omitting code matching changed the trace or outcome on 240 comparisons. The adverse cases test a missed symbol, per-site menu choices and a one-bit constraint lost by mixing. These are finite tests of records and local substitution. They make no claim about MCSP on tiny inputs.

[Anchors.lean](Anchors.lean) covers the finite sampling and symbol lemmas. I reran the separate path assembly dependency at the pinned revision. Projection has no axioms. Assembly, exchange and gaps use `propext` in Lean 4.19.0. Its paths allow empty exterior work between two region visits. Assign the handoff landing and state to this interface. Translating real executions to these paths and counting descriptions and sizes remain hand arguments.

```sh
r=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27
d=$r/tickets/tape2-layout-pool
python3 -B "$d/menus.py"
python3 -B "$d/formal.py"
git show "46519fb13419f5ab9ae49c0b35bc353bf615cdfa:$r/tickets/tape2-check-intervals/Visits.lean" |
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -DwarningAsError=true --stdin)
node graph/github_math.cjs "$d"/*.md
```
