# Retaining the joint affine predicates

Use the [parent partition](../bit-paired-exclusions/partition.md) at `5f6cba3b3760eef17c89f1a0002e2fb7c4fa29a7` with [the new parameters](printer.md#one-explicit-enumeration) and any fixed retained catalog tuple. Fix a core and a term from [the claim](evidence.md#claim), possibly chosen after seeing the list. Call an index targeted when the print is bad with a certificate for that term. Set aside the fractions already charged in [the family and partial match estimates](load.md). These charges average over all catalogs. We now bound the remaining targeted indices using the affine predicates alone.

We adapt the [joint rank argument](../bit-variable-names/whole.md#which-tests-to-expose) at `a017ae3f7c75cb615388f07117d32f3dc6c78da5` by exposing a whole **record** at once. Disjointness of a triple can correlate its three entries. The independent evaluations occur at different records.

## Per-record estimate

A mask on one record consists of three linear masks on its low name bits. Under a uniform record selector, any fixed nonzero record mask disappears as a linear functional of its $3g$ index bits with probability at most

```math
\pi=c_{d,h}/z,\qquad c_{d,h}=2\tau+48 .
```

In fact each component on an independently variable **index** must disappear. Take the first nonzero component. At levels at least two, condition on the selected catalog numbers. In the given slot with catalog size $r$, at most $`3r/z`$ usable indices annihilate it, and each has probability at most $`16/r`$. At levels zero and one the [field polynomial argument](../bit-variable-names/whole.md#how-a-mask-can-disappear) gives at most $`\lceil\ell/g\rceil\le 2\tau`$ exceptional selector values in the chosen slot. In detail, every block mask is a fixed nonzero binary functional applied after multiplication by a coefficient, since that correspondence is an isomorphism onto the binary dual. Pad a final partial mask by zeros. The concatenated mask vanishes on all indices only when the polynomial of these coefficients vanishes at the slot selector. It is nonzero, with degree smaller than the block count. Translations do not affect this calculation. The independence order $G$ means the product bound holds on up to $C$ prescribed distinct records, conditional on the tuple.

## Partition rule

For each fixed selector string consider the uniform inner parameter cube, using the actual free truth values after translation as coordinates. Keep a larger domain to select predicates. All leading bits, initial truth entries and successor tables on $H$ are zero. At revealed records impose the actual three affine index maps. At all other records use the full low-bit name cube. Intersect this domain with the path equations. The actual inner region, after substituting the hidden maps, is affine. Break ties deterministically using just the catalog, path, term and revealed record selectors.

Start with no reveals or equations. Retain all argument forms of every previously split predicate. At depth below $L$ proceed as follows.

1. If the larger region misses the predicate conjunction, discard it. If it is contained in that conjunction, discard it by [the accepting-region contradiction](completion.md#counting-the-products). In either case no remaining targeted index can lie here.
2. Otherwise choose a point of the larger region and a predicate it fails. Let $W$ be the span of the joint linear masks on the **unrevealed name fields** of the retained and proposed forms. Its dimension is at most $`B=wL`$. For a set $I$ of records let $`W[I]`$ be the subspace supported entirely inside $I$.
3. If $`\dim W[I]\gt R`$ for some set of at most $K$ unrevealed records, take the first such set, reveal its whole selectors and restart without adding equations. Call this a heavy reveal.
4. Otherwise examine the actual substitution of all hidden maps. If a nonzero member of $W$ disappears with support on fewer than $K$ records, reveal one support record's selector and restart. Call this a sparse loss. Declare the path exceptional at its $K$-th sparse loss. If there are losses but none sparse, declare the path exceptional for a dense loss.
5. With no loss the tuple of earlier and proposed observations at the failing point is attainable on the inner cube. The tuple map on hidden names has the same annihilating linear combinations after substitution. Its linear image is unchanged and the constant shift lies in that image. Keep truth and revealed indices unchanged. This is [the parent's realization lemma](../bit-variable-names/Restricted.lean). Hence the failing tuple deletes a nonempty affine fibre of relative codimension at most $w$ from the actual inner region.
6. Keep at most $w$ disjoint children in the larger domain, indexed by the first proposed argument that differs from the failing tuple. Impose the earlier agreements and this disagreement. Keep all proposed forms for subsequent rank checks. The children cover every remaining targeted hit and have total uniform inner mass at most $`1-2^{-w}`$ times the parent's mass. This is one split.

At a restart forget the proposed predicate, retaining the previously split forms. A restart has a unique continuation at fixed selectors and does not change the actual inner region. Repeat the joint check on the remaining hidden records. The dimension of the retained mask span there starts at zero and increases by at most $w$ per split. At a heavy reveal it drops by at least $R-w+1$, since the proposed forms added at most $w$ dimensions and projection kills the supported subspace. Thus there are at most $Z$ heavy reveals and at most $KZ+K$ records revealed before stopping. Every path has at most $B$ equations. These are the bounds used in charging acceptance.

## Counting adaptive exceptions

An exceptional selector string has at least one exceptional path. Before a loss test, all supports of size smaller than $K$ in $W$ together involve at most $KB$ records. Indeed a basis drawn from the sparse vectors spans all of them. The number of their supports is at most $`(1+KB)^K`$. Each support carries at most $`2^R`$ vectors by absence of a heavy reveal.

Record the string of at most $L$ child numbers, insert events at indicated depths and give each event a type. For a sparse loss include the exposed record's rank in the ordered union of supports above. For a heavy reveal the set is determined from the previous choices. Include a terminal dense event if applicable. There are at most

```math
\Pi=(L+1)w^L(C+1)((L+1)(KB+2))^C
```

patterns. Simulate a fixed pattern given only its earlier revealed values. This determines each new record or heavy set and the candidate masks. Ignore silent passes, requiring new indices at each reveal and the absence of heavy sets at losses. This enlarges the set counted and avoids conditioning on checks of unexposed selectors.

For any fixed history the $j$ revealed selectors and their indices are prescribed, so their joint weight is $`2^{-ej}`$ by interpolation as long as $`j\le C`$. Sum these weights over histories. Heavy events multiply the bound by at most one. Each sparse loss multiplies it by at most $`\delta=(1+KB)^K2^R\pi`$. Indeed that record must annihilate a nonzero component of some sparse mask. This is a bound on the number of extensions of a prescribed history, with no assertion of independence after earlier comparisons. At a terminal dense event, take the first $K$ support records of each candidate vector. There are at most $`2^B`$ candidates and room for these extra $K$ distinct indices since $C=KZ+2K$. The extra weight factor is at most $`2^B\pi^K`$.

The fraction of exceptional selector strings for this term and catalog is thus at most

```math
\Pi(\delta^K+2^B\pi^K)=o(1/M)\le 1/(16M).
```

Indeed $`2^R\pi\le c_{d,h}/\sqrt z\le m^{-1/(3\tau)}`$ eventually. Also $`w^L=O_w(m^{a2^w\log_2 w})`$, $`2^B=O_w(m^{aw2^w})`$ and all remaining counting factors are polynomial in $`\log m`$ at fixed parameters. Our $K$ satisfies $`K/(3\tau)\gt a(1+2^w\log_2 w+w2^w)+1`$.

## Remaining hits

For any nonexceptional selector string the surviving depth-$`L`$ regions number at most $`w^L`$ and have total uniform mass at most $`(1-2^{-w})^L\le1/(16M)`$. Use $`2^{-L}`$ for width one and $`(1-2^{-w})^{2^w}\le\exp(-1)`$ otherwise. The affine bias costs at most another $`w^L\beta_*\le1/(16M)`$. This accounts for three charges of at most $`1/(16M)`$ each including the exceptional selectors. Average over retained catalogs. The earlier estimates in [the load calculation](load.md), including the union over every center replacement, cost a fourth $`o(1/M)\le1/(16M)`$. Thus at most $`1/(4M)`$ of the entire list can be targeted by this term. The adaptive partition never needs to be run by the printer.
