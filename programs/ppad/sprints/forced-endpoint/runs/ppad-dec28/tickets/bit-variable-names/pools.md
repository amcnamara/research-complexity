# Varying legal names and extending a local test

The [previous printer](../bit-canonical-padding/list.md#generating-distinct-products) at `30a50e324c906eee8ae9973c49c3a146d8511704` used the same three input names in every background row. Here each of the three slots gets a different pool of names. Each pool is sparse, but its projection to any sufficiently small set of bit positions is the entire binary cube. This allows information about a name to be exposed in stages.

## Parameters and the printed fields

Use the [locality-three encoding](../bit-canonical-padding/blocks.md#domain-and-notation) and the [canonical normalization](../bit-canonical-padding/canonical.md#interface-and-clocks) at the parent revision. Choose $n=2^b$ by rounding the required linear core dimension up to a power of two. This increases the dimension by less than a factor two. Retain $`m=n^d`$ with a fixed integer $`d\gt1/\epsilon`$, $`0\lt\epsilon\lt1`$, and let $k=m-n$. Write

```math
\ell=bd,\qquad m=2^\ell,\qquad h=\lfloor b/2\rfloor.
```

Letters in this note refer to **absolute one-based printed names after offset by** $n$. Legal product background names range from $n+1$ to $m$. The full field has $`\ell+1`$ bits, including the leading bit needed to print $m$. The constructed names and the later counted completions all avoid $m$, so that leading bit is zero. All bits are paid for. We take $b$ sufficiently large in terms of fixed parameters.

## Three disjoint pools

Let $r$ be the largest positive integer satisfying

```math
\sum_{i=0}^{r-1}{\ell-1\choose i}\lt 2^h . \qquad (1)
```

In particular $`r\ge \lfloor h/(16d)\rfloor`$. For $`j=\lfloor h/(16d)\rfloor\ge1`$, the sum through $j$ is at most $`(e\ell/j)^j`$ by expanding $`(1+j/\ell)^\ell`$. Since $`\ell\le3dh`$ and $`x\log(e\ell/x)`$ increases up to $`\ell`$, this is bounded by $`(48ed)^{h/(16d)}\lt2^h`$ for $`d\ge2`$. Thus $r$ grows linearly in $h$ at each fixed $d$.

Build an $`h\times\ell`$ binary matrix $G$ with the identity in its first $h$ columns. Always append the first column which is not the sum of a subset of at most $r-1$ earlier columns, including the empty subset. Condition (1) guarantees a choice. Any dependence among at most $r$ columns would express its last column as such a sum. This is the elementary [Gilbert–Varshamov column argument, pp. 43–44](https://web.mat.upc.edu/sebastia.xambo/CC/cc.pdf#page=49). Comparing each candidate with the enumerated sums takes at most $`O(2^{2h}\ell^3)`$ bit operations for the entire matrix by direct scans.

For slot $`j\in\{1,2,3\}`$ and vector $`v\in\mathbb F_2^h`$, print the integer

```math
a_j(v)=\mathrm{int}(vG)\mathbin{\mathrm{xor}}(n+j).
```

Use the first $h$ bits as high bits, with the separate zero leading bit outside the $`\ell`$ positions. Because $`\ell-h\ge b+2`$, the high bits recover $v$. At $v=0$ the name is $n+j$, and for $`v\ne0`$ it is at least $`2^{\ell-h}\gt n`$. All are less than $m$. Equal names would give equal indices from the high bits and then equal slot numbers from the offsets. The pools are therefore disjoint, and independent index choices always give an ordered triple of distinct legal names.

For every set of at most $r$ of the $`\ell`$ low positions, each bit pattern occurs equally often in each pool. This follows from independence of the corresponding columns, followed by translation. In particular the restriction on actual names does not constrain any such projection.

## The loop

Let $H$ be the background coordinates corresponding to the union of these pools, together with the last coordinate corresponding to name $m$. Then

```math
p=|H|=3\cdot2^h+1=O(\sqrt n).
```

The first three background coordinates belong to $H$. All $2k$ rows have arity three, use the three pools in order and take value zero at zero. Set the successor tables on $H$ identically to zero. All remaining noninitial truth entries are free. For any background input $u$, the successor vanishes on $H$ and the predecessor reads only $H$. Hence $`P(S(u))=0`$ identically. Only the loop at zero is mutual. The independent product with a core preserves every original edge, including edges off the source path, exactly once with zero suffix. Every other vertex is isolated. In particular both source validity and the full set of endpoint labels are preserved, even when labels mix.

This argument permits arbitrary choices of all $6k$ index vectors. Membership in the union of the three pools is a restriction on the **printer**. The certificate implication in the transfer must extend beyond those pools.

## What a new test can see

Call a slot one of the three name fields of a particular row in one of the maps. Work on a path where some printed bits of each slot have been read. Lock a slot by revealing its entire $h$-bit index as soon as the number of **distinct** low bits read there exceeds $r-w$, for a fixed positive test width $w$. Assume $r\ge2w$. Tests are allowed to depend on at most $w$ raw name bits at once. Repeated observations cost no new distinct bits.

**Projection lemma.** Consider any assignment of legal low-bit names agreeing with all observations, with the whole name fixed in each locked slot. For any one further test it can be imitated by pool indices agreeing with all observations and all the bits it sees. Indeed a locked slot keeps its index. In each unlocked slot the old positions plus the new positions number at most $r$. Projectivity gives an index with exactly those bit values. The choices in separate slots are compatible by disjointness. This argument applies to one test at a time, so it gives no assertion that the entire new assignment belongs to the pools.

If a path reveals at most $B$ direct bits, at most $`\lfloor B/(r-w+1)\rfloor`$ slots are locked. With $`h\ge32d`$ we have $`h\le64d(r-w+1)`$. Counting all the index bits on locking therefore costs at most $`(1+64d)B`$ binary decisions including the original bits. The cost of pinning touched records in the completion count is separate.

[Projection.lean](Projection.lean) checks the imitation argument from projectivity, the exposure charge from the two bounds and the implication from common unordered triples to common ordered triples for disjoint slot alphabets. [pools.py](pools.py) constructs example matrices and checks complete projection ranks, labels, and an obstruction using an entire parity of a name.

## Freezing touched records instead

There is a simpler variant when the price allows one full record per row touched by an earlier name test. Freeze these records to the values at one chosen point of the path. At **every** slot of those records use its chosen index when imitating a new test. All other slots have no name history, so the new test can use up to $r$ bit positions **in each such slot**. This is the projection lemma with every touched slot locked and width parameter $r$. It needs no extra branching on indices. All previously asked affine forms involving names retain their values provided their truth contributions are retained as well.

For tests of fixed raw width $w$, even the smaller choice $`h=\lceil\log_2(1+\sum_{i=0}^{w-1}{\ell-1\choose i})\rceil`$ works here. Then $`r\ge w`$ and $`2^h=O_w(\ell^{w-1})`$, while $`\ell-h\ge b+2`$ still holds eventually. The column construction, disjointness and loop proof are unchanged. The earlier estimate on the ratio of $h$ to $r$ is unnecessary for this variant. The larger pools also admit tests using a linear fraction of the bits in each name.

## Incidence examples and a boundary

An equality of two complete names is the conjunction of their bit equalities. A disjunction of a constant number $c$ of such equalities expands to a conjunction over **all** choices of one bit position per equality. The corresponding predicate says at least one selected bit comparison agrees. If every full equality fails, choosing a witnessing bit of disagreement for each falsifies the expansion. This costs at most $2c$ raw input bits at each test, even though their number of tests can grow. Fixed names may replace either side. Thus these predicates express a prescribed contact, a common input anywhere in two ordered triples, membership in a bounded set of names or containment of one triple in another. Equality of unordered triples needs just three such membership conditions. Taking the first row as reference expresses the earlier common-name test across the whole print. [pools.py](pools.py) also checks the disjunction expansion on 262,144 binary examples.

This use of equality is positive. One unrestricted **inequality** of two whole names is a long disjunction of disagreements. Nor is the parity of arbitrarily many bits of one name a test of bounded raw width. In fact the lowest bit of slot one, plus the parity of the prefix selected by the last column of $G$, is constant in that pool. The resulting parity has weight greater than $r$ by column independence. It provides an adverse test for a larger class.
