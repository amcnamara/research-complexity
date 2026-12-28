# A finite family covering every late rule

Fix a planted table $P$ and a set $U$ of whole suffix chunks of $Q$ positions, with $`32Z\le M=|U|\le33Z`$, as in [the pool](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/pool.md#marginal-and-protected-work). The ambient words are all $M$-bit XOR masks on $U$. Fix **one profile** of their row weights, using all rows of $U$. A zero-weight row is constant and may be omitted. Use the [full-domain machine and cut conditions](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/trace.md#what-counts-as-an-eligible-cut), initially with no pins or further product constraints. Give each row at most $a$ disjoint ordered copies, allowing reversal and arbitrary site-specific two-symbol codes. A literal copy per active row is the case $a=1$. Work cells outside these strips are exterior.

Fix one normalized machine of index $i$, with at most $`2^i`$ states and as many work symbols, $`1\le i\le n`$. A rule designates at most one genuine configuration per comparison input, from arrival on the permanent marker through halt. It can use the whole input and choose an arbitrarily late time. To qualify a target, every comparison word of this profile must have a designated point with the target's state and relative strip description applied to the comparison mask, agreeing also on the initial exterior symbols scanned by the target. This is required even of the YES words. The interpretation may be selected separately for each target. The designated point on a given comparison input is shared by all these tests.

## Finite cover

Let $`1\le a\le\lfloor Q/n^2\rfloor`$, $w=Q/4096$ and

```math
T_i=\frac{Zw}{4096i},\qquad u_{i,a}=\frac{w}{2^{18}ia}.
```

A failure is an eligible rejection from the designated cut with **either** fewer than $T_i$ unit moves left **or** fewer than $Z/1024$ distinct physical edges crossed at least $`u_{i,a}`$ times each on that continuation. The second test has no total motion cap.

There are at most $`2^{132iaZ}`$ sets, each a union of at most $`2^{Z/16}`$ products of allowed block strings. Each product has at most $`2^{M-Z/5}`$ ambient words. For **every** rule all its failures on this profile lie in **one** such set. The sets depend on the machine, base, support, profile and copy cap. They can be fixed before specifying any rules. In particular the number of words in any set is less than $`2^{M-Z/8}`$.

The distinction between a set and a product matters. We will sample against the sets. We use the products to bound their probabilities even when the sample coordinates have dependencies.

## One table for a whole rule

For a rule with failures, put each cut head at relative position zero. Each continuation scans an interval containing zero, using the work positions at the starts of steps. A final landing without further inspection need not be scanned. A terminal cut shared throughout this profile could reject every comparison only if there were no YES. For the profiles used below a YES exists by the [block synthesis bound](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/pieces.md), applied after fixing individual block weights of a large class. Alternatively the [row-prefix construction](https://github.com/amcnamara/research-complexity/blob/44be4971d64a023100ee5077a932cabe68416fc1/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-uniform/masks.md) gives a YES for every such profile.

Use the [two extreme runs](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/edges.md#two-extreme-runs-determine-a-common-representation) among the failures. Interpret the negative offsets by a target scanning farthest left, the nonnegative offsets by one scanning farthest right. On each half keep only the portion from the origin to the corresponding extreme. Every scanned cell of every failure is covered. On every comparison input the chosen functions give the actual initial symbols at these offsets, since the cut is unique for that input. Outside the resulting strip portions these symbols are constant over the profile.

Use $2a$ slots per logical row, $a$ on each half. A slot carries a list of the two symbol values at every logical column, in **logical order**. Pad unused slots and truncated ends arbitrarily. There are at most

```math
(2^i)^{4aM}\le 2^{132iaZ}
```

tables. Gaps, strip order, absolute positions, exterior words and the locations of the head are absent. Each table covers possible configurations of many different rules. All failures of the given rule use the same table. The proof also allows different alphabet names for zero and one at every site.

## Products attached to a table

Fix a table. Here is a description of one product. Treat the row columns cyclically for a common shift modulo $w$, at which blocks of length $w$ start. Give each logical block's weight, mark a set of kept blocks and give their literal values. For each remaining block give the slots in which it is physically present as a complete block, their orientation and in each such slot a list of visits. One visit specifies entrance side and state, then exit side and the state on landing outside. The whole sequence is local to one physical copy. An empty list imposes no visits.

In an unkept block allow all logical strings of its weight which, in every indicated copy initialized by the table, support those local visits in order. Use one string throughout its copies. Each visit starts at its entrance endpoint, updates only according to the actual machine with the permanent marker, and must first leave on the indicated side and in the indicated state. Later visits retain all earlier writes. Retained blocks are singletons. These are independent conditions on the logical blocks. There is no condition coupling visit durations between blocks.

Allow all such records of length at most $Z/16$ bits including the following optional fields, unused for now. One may prescribe individual literals, override specified initial symbol entries at specified slots, and disregard some entire logical rows by keeping all their values. All fields have unambiguous lengths given by fixed slots, counts, or list delimiters. Count binary descriptions up to this budget by padding a prefix-free format with zeros. Keep only products of size at most $`2^{M-Z/5}`$ in the family for the table. This last filter is a mathematical definition. No effectiveness is required.

## Why failures give these short records

In the two half-intervals color each internal strip edge by its larger logical coordinate modulo $w$. Color an edge only if both ends are in the same retained strip portion. Use the actual continuation of the failure.

* Under the total cap choose a color with fewer than $T_i/w$ crossings.
* For the second test call an edge heavy at $`u_{i,a}`$ or more crossings. Choose a color with fewer than $`Z/(1024w)`$ heavy edges. Keep both logical blocks incident to each of them, throughout their copies.

Use the chosen color as shift. Keep blocks touching row ends or wrapping, blocks containing the start and terminal head in a strip, and blocks meeting a truncated end of a strip at either half-interval boundary. Include both incident blocks at a truncation between blocks. There are at most four physical truncations, including those at zero. These choices ensure that every retained portion of an unkept block is complete and has both incident boundary edges in that strip portion. Keeping an extra neighbor at a row or interval endpoint if needed is included in the following bound. The total number of kept bits is at most

```math
(3M/Q+16)w+2Z/1024\lt Z/32.
```

Here $M/Q$ counts logical rows. The shift, weights, bitmaps and orientation flags cost $`O(n+(M/w)(n+a))=o(Z)`$. Every visit to an unkept block has both ends since start and halt were kept. Every entry crosses a chosen-color edge. Charge even two visits per crossing. In the second test all these edges are light and there are at most $2aM/w$ possible such edges. At $5i$ bits per visit including a continuation flag, the two respective bounds are

```math
10iT_i/w=10Z/4096,\qquad
10i(2aM/w)u_{i,a}\le660Z/2^{18}.
```

Each is less than $Z/256$. List endings fit the preceding bitmap bound. Thus even allowing an additional $Z/64$ bits for the optional fields gives a total below $Z/16$ eventually. Repeated crossings outside these blocks do not enter the description.

## Why the size filter keeps this record

The original mask is in the product by construction. For any other mixture in it, take its designated cut. Block weights preserve the profile. Follow the reference failure's exterior and kept portions, substituting the prescribed visits on all complete unkept blocks. The chosen half-interval interpretations supply exactly the initial data needed on the whole of each substituted physical block. The other initial observations agree wherever used by the reference. The head reaches the next endpoint in the prescribed state by induction over handoffs, including adjacent substitutions. The exiting step writes only at its departure cell. A local visit can inspect more of its block than the reference did but cannot require a symbol outside it before exiting. Thus no larger exterior range is needed. This is the [local assembly argument](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/trace.md#why-a-large-group-would-reject-a-product). It forces rejection on every mixture, independently of the exterior and schedule used for any other record.

If the product had log size at least $M-Z/5$, its total deficit on these rows would be at most $Z/5$. The [arbitrary block synthesis lemma](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/pieces.md) would put a YES in the same product, impossible. This proves the cover.

The proof compares alternatives only in the replay for **one record at a time**. In particular the unrecorded exterior need not be identical between two rules contributing to the same table. Counting exterior strings out to distance $T_i$ would lose the constant bound on hits proved next, and a fast suffix of the whole run need not have a short prefix.
