# One table per value and one description per partition

Use the notation and packet decomposition in [the local lemma](packets.md). Fix the planting, support, weight profile and paired cube as in [the draw construction](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/pairs.md#make-the-constant-part-small), before choosing the final list. A comparison input ranges over the **entire** weight profile. Rows with zero mask weight are constant even if their names were omitted. A summary is a map on this profile to at most $2^b$ values, with $`0\le b\le H`$. Its fibers form one common partition. The argument needs no way of computing the map on the tape.

## Two budgets

Fix $i$ from the padded enumeration. For a nonnegative integer $D$ suppose we have a family of at most $2^D$ summaries. After the list is public, any **one** of these summaries may be selected. Assume that for each possible shift and each summary value the corresponding fiber, relative to the profile, is a union of at most $`2^{Z/64}`$ products on the packets. One may instead take products on the small shifted blocks. Fix one witnessing cover for every required fiber in advance. A summary determines these covers by convention, so there is no further enumeration of covers.

This uses a larger transcript allowance than the sufficient $Z/256$ in [the protocol version](packets.md#a-protocol-version). We verify the larger allowance below. A deterministic protocol of at most $`\lfloor Z/64\rfloor`$ public bits on the packets, or one such protocol on the small blocks for **each** shift, suffices. Transcripts need only determine the summary, and different shifts may use different protocols. The value on the comparison input, and hence the set on which stability is promised, must be independent of the shift.

There are two useful special cases.

* A common binary $`b\times M`$ matrix costs $D=bM$ bits. The corresponding fibers admit the [packet partial sums](packets.md#two-partitions-of-the-same-positions), with $gb=o(Z)$ uniformly through $b=H$. Extra constant columns contribute nothing. Affine offsets do not change a partition.
* A complete binary tree of depth $b$ with a linear query at each internal node costs $`D=M(2^b-1)`$ bits. Use the transcript itself as the value. Each leaf prescribes at most $b$ linear equations applying along its path. The same packet covers therefore work. Earlier termination can be padded by zero queries. The entire tree is chosen before the draw. This includes the first case by asking the same query throughout each level. Stability on a coarsening of the leaf partition also implies stability on each leaf.

## A test containing all failures of one rule

Call a member a failure when an eligible point gives a rejection with either

* fewer than $`T_i=ZQ/(2^{24}i)`$ work moves through halt, or
* fewer than $Z/1024$ distinct physical edges crossed at least $`Q/(2^{30}i)`$ times apiece on this continuation.

Do not cap total work in the second test. Fix a summary and a rule giving one actual point per comparison input, at or after arrival at the permanent marker. Require the target's state, layout, codes and scanned exterior as in [the parent](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/tables.md), now only throughout its fiber. In particular the rule can examine the whole comparison word when designating its point. No pin is granted. Use one ordered copy per active row with arbitrary position-dependent symbol pairs, reversal, gaps and placement relative to the cut head.

Work inside one nonempty fiber of failures. For each failure select one qualifying interpretation. A nonterminal continuation scans an interval around the cut head. Take the leftmost and rightmost reaching failures and use their descriptions on the negative and nonnegative offsets respectively. Every offset actually used by any failure is covered. On **every** comparison word in this fiber, each used symbol at the common designated point is given by these descriptions. The two extreme descriptions work together because there is just one point for that input. Treat uncovered constant rows as exterior. Store two slots per logical row for the two extremes, recording each symbol pair in logical order and padding. The log cost is at most $`4iM\le132iZ`$. No common exterior has to be enumerated.

Use [the local visit records](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/tables.md#why-failures-give-these-short-records) for the small blocks with copy cap one. To make the cost and the quantifiers explicit, color internal strip edges by the larger logical coordinate modulo $w$. Choose a shift with fewer than $T_i/w$ crossings in the first test or fewer than $`Z/(1024w)`$ heavy edges in the second. Keep both blocks incident to each selected heavy edge. Also keep row ends, wraps and the blocks needed for clipped ends, start and halt as there. The kept bits cost at most $`(3M/Q+16)w+2Z/1024\lt Z/32`$. The local lists of entrance and exit states and sides, including continuation flags, cost at most

```math
\max\left(10iT_i/w,\;10i(2M/w)Q/(2^{30}i)\right)\lt Z/256 .
```

Record the shift, weights of **all** small blocks, kept flags, occupied slots, orientations and list endings in $`O(n+(M/w)(n+1))=o(Z)`$ bits. Use no optional fields. The total fits a padded $`\lfloor Z/24\rfloor`$-bit record by the parent counts. If a designated halt itself qualifies, every word in the fiber is already in the same rejecting state at its designated point. For this case use a dummy table and records fixing just the small block weights at shift zero. A case flag fits the slack. There cannot also be a nonterminal failure in that fiber.

A record defines a fine product. Each unkept logical block may take any string of its weight supporting the indicated local visits in all its recorded copies in order, retaining the intervening writes. The kept literals are fixed. The weight fields ensure the profile. On the intersection with the specified fiber the [actual replay](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/tables.md#why-the-size-filter-keeps-this-record) works. Start at the designated comparison point and follow the reference failure outside the substituted blocks. At each entrance the local sequence exits with the required side and state. Its last step writes only at the departing site. A complete substituted block may use more of its own interior but no extra exterior before leaving. Adjacent substitutions hand the state directly to one another. Thus every word of this intersection rejects. Using the product without imposing the fiber would be unjustified.

For the finite test belonging to a table and value, take all the candidate records, intersect each product with the prescribed cover of that fiber and fix the seam bits as in [the local lemma](packets.md). Keep only resulting packet products of size at most $`2^{M-Z/5}`$. Even when a fiber cover is relative to the profile, intersecting with the weight-preserving product enforces the full promise. Every product needed for a genuine failure passes the size filter by (1) there. For any other retained product the square bound still follows from its packet structure alone. All tests are defined before choosing representatives. There is no need to distinguish which tests can be realized by a decider.

Use one table per value, including arbitrary padding for unused values. Take the union of their filtered tests. This **one** test includes every failure of the rule on the profile. For a family of summaries there are at most

```math
2^{D+132i Z\,2^b} \qquad (2)
```

such tests. The matrix description is paid once. The symbol tables are allowed to vary independently across values. The count includes no list of input-dependent rules.

## Sampling against these tests

Keep the parent's $H$ literal labels on left endpoints and disjoint columns of $`s=\lceil 2^{R-Z/512}\rceil`$ surviving words for each of the $2^H$ labels. Their [existence](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/pairs.md#keep-every-label-well-supplied) precedes the sampling step. The fraction in any column belonging to any single test in (2) is at most

```math
\frac{2^{b+Z/24+Z/64+66Z/4096}\,2^{(M-Z/5)/2}}{s}
\le 2^{b-\rho Z},\qquad
\rho=\frac{1/5-1/1024}{2}-\frac1{24}-\frac1{64}-\frac{66}{4096}-\frac1{512}
=\frac{371}{15360}\gt\frac1{48}.
```

The terms count values, records, cover members, seam assignments, paired intersections and the loss within a column. No independence among the bits of a surviving word is used.

Take one independent uniform representative per column **for the existence proof only**. By [the transversal bound](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/base.md#sampling-a-transversal), the probability that some test in (2) has at least $r$ hits is at most

```math
2^{D+132iZ\,2^b}\left(2^{H+b-\rho Z}\right)^r
\le 2^{D+132iZ\,2^b-rZ/48} . \qquad (3)
```

Here $H+b\le 2H=o(Z)$. This estimate also holds for $r\gt2^H$, when the event is empty. In particular the following thresholds each make the final exponent at most $`-5iZ\,2^b`$.

* For all binary parity trees together, $`D\le 33Z\,2^b`$. Take $`r=8192i\,2^b`$, since $`8192/48-132-33\gt5`$.
* For a general family take $`r=8192i\,2^b+64\lceil D/Z\rceil`$. This absorbs $D$ independently. In particular a single protocol fixed before selection needs no description charge, even with arbitrarily complicated local functions.

One may prescribe one such family for each integer $`0\le D\le33Z\,2^H`$, each included index and each $`0\le b\le H`$. Their total number has logarithm $o(Z)$. Include the parity trees separately. Sum (3) and also the [two original sampling errors](https://github.com/amcnamara/research-complexity/blob/1fd12d08a5391b3990724462c6104ef0079415a4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw/pairs.md#keep-every-label-well-supplied) over these parameters and the parent's copy caps. The sum tends to zero. Use one successful selection at each seed. Thus **one law** retains the two original comparisons and the new bounds. No assertion that every previously successful selection also passes the new tests is needed.

For the final draw only the uniform $H$ bits selecting a label are sampled. The bound is per rule with a single common summary selected before those bits, even when both rule and summary are chosen knowing the entire list. Choosing a fresh summary for each target would change the quantifiers. The proof uses a fixed padded enumeration, with at most one description per index, decided before the list. It never unions over all machines with $2^i$ control states at a given size.
