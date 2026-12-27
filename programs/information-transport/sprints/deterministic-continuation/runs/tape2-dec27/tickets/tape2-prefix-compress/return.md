# Dense intervals common to all accepting columns of a row

**PREFIX · candidate for [update](../../../../../../OBLIGATIONS.md).** The aggregate lower bound can be localized much further. A single collection of intervals must be used again on every displayed YES continuation of a deterministic prefix. There are short blocks inside them with a surviving change, an actual later edit and heavy traffic at every edge. This holds for genuine MCSP. [The auxiliary decider](compare.md) matches the orders of retained space and later motion.

Use the [guarded family and machine conventions](../tape2-prefix-guards/guards.md#earlier-work-moves) at `5c7b66a1619ec5eb7a5687129f8af64e00191fdf`. Write $`N=2^n`$, $`S=\lfloor N^\mu\rfloor`$, $`L=\lfloor\log_2 S\rfloor`$, $B=SL$, $`k=\lfloor L/16\rfloor`$, $`R=2^{4k+5}`$, $D=N/R$, $`q=\Theta(\sqrt B)`$, $`P_0=\Theta(B)`$, $`b=\Theta(RB)`$. Use the unmasked half with leading-zero $Z$ and $y=0$ as the designated field, exactly $N/8$ input positions. The source is fixed before the machine.

## Result

Fix a machine and a constant $`A_0\gt0`$. Cut just after advance $N-b$, before the next inspection. Let $P$ count all unit work moves through this cut. Outside mass $`2^{-\Omega(B)}`$ of the original fair field seed, the following holds for all large $n$, simultaneously for both experiments, every payload $u$ and every selection $A$. Suppose $`P\le A_0N`$. On one prefix history consider any nonempty list of at most $`2^k`$ accepting continuations through halt, each of input length $b$ after the cut. A deterministic exact MCSP decider has one such list containing **all** displayed matches, namely $`v=u,T\subseteq A`$.

There are $`\Omega(D/B)`$ pairwise disjoint intervals of $`\Theta(B)`$ sites within the earlier work span, the **same intervals for the entire list**. Each has $`\Omega(B)`$ designated input advances departing there before the cut. On **each** listed execution there are $`\Omega(B)`$ disjoint blocks in each such interval, each of a fixed constant number of consecutive sites. Every block satisfies all three properties.

1. At the cut it contains unequal neighboring tape symbols, hence a nonblank site.
2. Some symbol in the block changes after the cut. Restoration counts, a write of the same symbol does not.
3. Every internal and both bounding edges are crossed at least $`\gamma B`$ times after the cut, for a fixed $`\gamma\gt0`$. No later input advance departs in the interval.

The blocks may depend on the continuation. The edited and nonblank sites need not be the same. Thus on **one** execution there are $`\Omega(D)`$ nonblank sites at the cut, $`\Omega(D)`$ distinct sites edited later and $`\Omega(DB)`$ later work moves on internal block edges alone. We can also assign $`\Omega(B/R)`$ different later moves to each of $`\Omega(N)`$ distinct designated advances within distance $O(B)$ of its departure site. No move is reused. If even one listed continuation has $O(DB)$ later moves, $`\Omega(D/B)`$ common intervals can be required to have $`\Omega(RB)`$ designated advances **each**.

Constants may depend on the machine, fixed parameters and cap. All times include pauses, fresh work and the single verdict. These charges are lower bounds on constituents of the same computation. Do not sum edits with moves or sum over continuations. The proof needs only soundness on arbitrary words with a log positive catalogue bound $O(B)$, so applies to the [comparison](compare.md#positive-set) too. Local nondeterminism is allowed for any accepting path separately, and for a list sharing the entire history through the cut. Independent guesses need not share that history.

## Choosing the physical copies

A slice fixes $`X,D_1,D_2,r_1,r_2`$ throughout the designated field. There are $J=R/2$ slices. A slice consists of $`D/(4P_0)`$ contiguous runs of $`P_0`$ positions, one for each such $Z$. It has one whole $q$-chunk for each of $M=D/(4q)$ polynomial names, with no duplicates. Charge a run the work motion from the departure site of its first advancing step to that of its last along the intervening path. The charged time intervals are disjoint, including across slices. At least $J/2$ slices have total charge at most $`4A_0 D`$. Fix any such slice.

Let $g$ bits encode a symbol. Use [the parent projection parameters](../tape2-prefix-guards/guards.md#count-names-once-then-charge-each-physical-walk), here denoting group entropy by $H$ and tile width by $`w_0`$,

```math
d_0=\lceil4/\mu\rceil,\quad K=\lfloor q/(4d_0)\rfloor,\quad
H=\lfloor Kq/2\rfloor,\quad w_0=\lfloor H/(64g)\rfloor .
```

Any $K$ distinct names see at least $`K(q-Kd_0)\ge H`$ distinct seed bits. Indeed each pair of polynomials agrees at at most $`d_0`$ points and the name determines the formal polynomial injectively. In particular $`H,w_0=\Theta(B)`$.

Choose one translate of the width-$`w_0`$ grid with $`C\le P/w_0`$ earlier boundary crossings, by averaging. This translate works for **all** slices. Chunks with departures in more than one tile number at most $C$, since each requires a crossing during its own segment. We have

```math
C=O(N/B)=o(M),\qquad nC=o(D),
```

by $`Rq/B=o(1)`$ and $`nR/B=o(1)`$. Importantly, the number of tiles meeting the chosen slice at advancing sites is at most

```math
U\le 2D/(4P_0)+4A_0D/w_0\le C_* D/B .
\qquad (1)
```

Each contiguous run can occupy at most two tiles plus its charged walk length divided by the width. Long walks **between** these runs are irrelevant to (1). Using the whole prefix span here would lose the factor $R$.

Use only tiles containing at least $`\rho B`$ departures of intact chunks from this slice, for a sufficiently small fixed $`\rho\gt0`$. Dropping the others loses at most $`\rho BU`$ letters. Flag as exceptional any tiles containing either earlier extreme, the cut head, or, on **any** listed continuation, the halt site or a post-cut advancing departure. This flags at most $`3+2^k(1+b)=o(D/B)`$ tiles. An exceptional tile could contain many earlier advances. We will therefore account for it by a lost **final portion**, never by deleting its chunks.

## Describing the cut in a tile

Count a terminal action at the landing site if necessary. Consider a nonexceptional tile and one listed future. Call an edge cheap if it has fewer than $`\gamma B`$ later crossings. Include both bounding edges. Use the middle between the first and last cheap edges in spatial order. One cheap edge gives an empty middle and two exterior pieces. With no cheap edge take the whole tile as one exterior piece. Every edge of an exterior piece is expensive except possibly the endpoint touching the middle.

Record the middle endpoints and the ordered later visits inside it. The head starts and ends outside. Each visit enters, holds the input stationary and leaves. Give entry and exit sides and states and the held letter, allowing the marker. These are constant fields, with fewer than $`2\gamma B`$ visits when the middle is nonempty. Later replay can use the donor's visits there in order. Arrival does not write the destination. Any write on exit is on the departing side.

Set aside at most one cell per exterior piece next to a cheap edge. Partition the rest into blocks of length $`a_0`$, a large fixed integer at least two, leaving a short remainder. Give the exact cut symbols of set-aside and remainder cells. Every full block now has **all** incident edges expensive. Classify its cut and this future as follows.

* If the cut string is constant, send that one symbol. The reference steps work there.
* If no symbol changes later in the block, send the finite relation of possible stationary passages on its cut string. For each entry side, state and held input symbol, give all exit sides and states attainable by a finite visit leaving the input stationary and never changing any work symbol there. There are constantly many bits independent of $`a_0`$ and $n$. This covers a nondeterministic machine as well. Every reference visit exits. Its outcome is available on matched donor contents on each return since the chosen passages leave those contents unchanged.
* Otherwise the block has all three required properties. Send its exact cut symbols.

Cases are taken in order and include a constant-size tag. A tile with fewer than $`\sigma B`$ blocks of the third kind admits a description of cost at most

```math
c_1(n+a_0)+c_2\left(\gamma B+w_0/a_0\right)+g a_0\sigma B .
\qquad (2)
```

The constants are independent of $`a_0,\gamma,\sigma`$. For a fixed machine first make $`a_0`$ large, then $`\gamma,\sigma\gt0`$ small. Together with (1) this lets us make the sum of (2) for one future per tile at most any preassigned positive constant times $D$ for large $n$.

The first and last cheap edges and the unchanged-block argument build on [MOTION](../tape2-motion/access.md#four-ways-to-select-blocks) at `f81b2e9aa778c0aaf1a389262361f95bb6c2efb2` and [PREFIX](../tape2-prefix/result.md#how-much-must-each-part-of-the-tape-explain) at `2314ea47bf190742ada296cf53fb3d2025854276`. Here a donor supplies the entire final portion of a tile. Only the **later** replay switches suppliers between a cheap middle, exact cells and unedited blocks. Hence there is no prefix crossing bill for the constant-size block boundaries. We do not augment the state by the growing suffix cursor. Exceptional tiles absorb all later advances.

## A different comparison for each label

Call a nonexceptional tile good if it has at least $`\sigma B`$ blocks of the third kind on **every** listed future. Label each other nonexceptional tile by a witnessing future for (2). Use an arbitrary listed label for good and exceptional tiles. Labeling is on the one reference history.

Group the eligible intact chunks **separately by label**, in each list in order of tile and then input position. Take groups of $K$ and one possible remainder per list. At least $M/2$ chunks are eligible by (1) and the choice of $`\rho`$. With $G$ full groups,

```math
G\ge M/(2K)-2^k,\qquad GH\ge c_0 D,\qquad G=O(D/B)
\qquad (3)
```

for a fixed $`c_0\gt0`$. Indeed $`2^k K=o(M)`$. This fixes the constant in (2), say total at most $`c_0 D/64`$.

Use [the representative portions](../tape2-prefix-density/density.md#one-representative-per-name-allowing-partial-copies) at `79972a714f7be3dd35087fe12e14b4300e4bdde8`. A tile belongs to only one label. Between successive groups sharing the tile put a mark just after the earlier group's last selected advance there, including remainders when placing marks. There are at most $G$ marks. Each group owns its entire portions of tile histories between marks, including all intervening earlier visits regardless of slice, omitted chunks or pauses. Drop a full group from substitution if it owns the final portion of a good or exceptional tile. Each such tile loses at most one group. Earlier portions on these tiles remain usable. A remainder stays fixed.

For each retained group form a record with the following data.

1. Give the shift, cut, label index, slice, selected physical chunks, tile portions, boundary flags and ordered prefix visits per portion. Split at marks, tile exits and the cut. Give both endpoint positions, controls, input cursors and exposed letters including marker as necessary. A placeholder suffices on the landing at the cut before inspecting the suffix. Include the updated whole-tile snapshot on each incident mark, even if the marked step is a crossing. Prefix counts and relative positions take $O(n)$ bits each by the motion cap. Stays need no timestamp.
2. For each owned final portion give (2) on its assigned future. Its contents come jointly from the last donor. The record does **not** require the suffix. Later visits in the middle consume nothing. Give all list lengths or delimiters so the records are unambiguous. The label index is just an ordinal of $O(n)$ bits.

There are at most $C+G+1$ prefix visits in total. Counting marks twice, the sum of retained record lengths is at most

```math
2g w_0 G+O_{\mathcal M}\big(n(C+G+1+KG+U)\big)+c_0 D/64
\ \le\ GH/32+o(D)+GH/64 .
\qquad (4)
```

In particular $`nKG=O(nD/q)=o(D)`$. The held input field on a later visit has constant cost because it describes only the current letter.

### Why the products are legal

For a record $E$, take the set $`\mathcal P_E`$ of patterns on the group's selected chunks over **all** its occurrences under the hypotheses, including different lists, trajectories and grids. Fix a reference history, and now fix **one label**. Substitute the retained groups with this label independently using arbitrary patterns and realizing donors. Keep all other prefix portions fixed. The [separate products argument](../tape2-prefix/result.md#one-prefix-and-separate-products) applies with the following interfaces.

* Each prefix visit begins with the donor's own local tape by common initialization, agreement on the preceding snapshot or the donor's previous visits there. At a mark the snapshot restores agreement even across a change of donor. Departing transitions write only their old sites. Endpoints match, so consumed input ranges fit in reference order. During chains of empty ranges, exposed symbol agreement propagates to the advance consuming the letter. At the cut the state and work position agree. The chosen reference suffix is still unread.
* Only changed final portions need a later substitution. In each such tile, follow that donor's middle visits in order at the reference interfaces. The reference input cursor can be different from the donor's because the held symbol agrees and the visit never advances. In a block described by the finite relation use a realizing traversal for each reference passage. Run the reference on exact cells, all other tiles and arbitrary fresh work. These transitions interleave at the stated interfaces even if two replaced intervals are adjacent. No later advance or halt departs in a substituted tile. Thus the resulting path accepts on the reference suffix.
* Patterns differ on disjoint designated ranges, so the product counts different full words. Hybrid words need not preserve any structure. Soundness and the log catalogue bound $`Z_0=O(B)`$ give $`\sum_E\log_2|\mathcal P_E|\le Z_0`$ over retained groups **of this label**, counting occurrences. Summing these numerical bounds over labels gives at most $`2^k Z_0=o(D)`$. No motion or time is summed over executions.

This is why even a large literal suffix need not be transmitted in every group. A group from another occurrence only supplies its matching portions, not a proposed global suffix.

## Exceptional mass and physical allocation

For a fixed record the chunk positions, hence projected seed coordinates, are fixed. Occurrence has original seed probability at most $`|\mathcal P_E|2^{-H}`$. Summing over all binary strings of length at most $H/4$ excludes at most $`2^{1-H/4}`$ mass on which such a short record has fewer than $`2^{H/2}`$ patterns. This one exclusion covers arbitrary accepting witnesses, all slices, lists and labelings. We never condition on having small motion.

On a remaining seed the products allow at most $`2^{k+1} Z_0/H=o(G)`$ short retained groups. If fewer than $G/4$ eligible tiles were good, at most $G/4+o(G)$ full groups would be dropped. At least $G/2$ retained groups would then cost more than $H/4$ each, contradicting (4). Thus each of the at least $J/2$ slices of bounded run motion has $`\Omega(D/B)`$ good eligible tiles. This proves the common-interval claim. In particular there are $`\Omega(D)`$ disjoint constant blocks on each execution with the joint properties.

For each incidence of such a slice and tile, choose $`\lfloor\rho B\rfloor`$ distinct designated advances there. The choices across incidences are disjoint in input positions. This yields $`\Omega(JD)=\Omega(N)`$ advances and at most $O(RB)$ in one tile. On any one future a good tile provides $`\Omega(B^2)`$ different later moves on the internal block edges. Divide these among its chosen advances. Each receives $`\Omega(B/R)`$ moves since $B/R$ tends to infinity. Every allocated move is within the same tile. When some future costs $O(DB)$ later moves, the total number of distinct good tiles is $O(D/B)$. Each is incident to at most $J$ slices. The $`\Omega(JD/B)`$ incidences force $`\Omega(D/B)`$ tiles with $`\Omega(J)`$ incidences each, giving the stated higher density.

This proves a spatial strengthening of [the earlier clipped sum](../tape2-prefix-guards/guards.md#earlier-work-moves). The factor $R$ remains in the time order. The [comparison](compare.md) shows why this proof, which uses the true domain only through the log catalogue and soundness, cannot recover that factor.

[Traffic.lean](Traffic.lean) verifies the exterior edge condition, repeated substitution under equality of unchanged passage relations, and the finite final counting step. In the latter use (4) at most $GH/16$ for large dimensions and at most $G/4$ exceptional tiles plus short groups together. The local visit model, interface and product arguments, projection, size estimates and asymptotics remain hand proofs.
