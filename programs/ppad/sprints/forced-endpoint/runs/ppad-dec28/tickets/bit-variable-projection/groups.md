# Independent tables after restricting the projected names

This consequence of [the four-stage path](banks.md) permits **live, unrelated arrays** in a circuit with no variable names. Neither the data nor any of the retained query bits is fixed when the circuit is chosen.

Let $`N=2^k`$, let $`0\lt \alpha\lt 1`$ be any fixed rational number and put

```math
             p=\lfloor\alpha k\rfloor,\qquad q=2^p,\qquad g=N/q .
```

**Claim.** If the width in the full projection question is $`O(m\log(m+1))`$, then a polynomial-time uniform family of ordinary binary circuits of size $`O_\alpha(Nk)`$ specifies partial bijections with a fixed zero source and a unique sink returning all of the following answers. There are $g$ independent arrays of $q$ data bits each, with $2q$ arbitrary $p$-bit requests into each array. All $N$ data bits and $2Np$ query bits are free. This size includes **both** proposals and all port tests. The circuits may couple different arrays internally. One may also obtain just one arbitrary array of $q$ bits with $2N$ independent requests. In that variant only the number of independent data bits decreases.

In particular the fixed topology has linear size in the full independent input length for every fixed $`\alpha`$. Its constant can depend on $`\alpha`$. The result does not cover $`\alpha=1`$ and does not charge the topology fractionally to a single array.

## Selection and packing

Use the four-stage graph with the first three block lengths $4N$ and the final block length $4N$. Its indexing fields into those blocks have $k+2$ free bits. As before, all choices of the three lists are legal. The first block contains parity, the second selects parity values, the third reorders and copies those values and the fourth selects answers. Keep the same four clock steps. Apply [the support lemma](restriction.md) on the full independent cube.

Take $`a=\lfloor(k-p)/2\rfloor`$. Choose a fixed small $`\rho\gt 0`$ so that $`\rho\lt (1-\alpha)/4`$ and the binary entropy at $`\rho`$ is below $`(1-\alpha)/4`$. Choose the threshold in the support lemma so that at most $`\rho Nk/2`$ variables are marked, possible with a constant depending only on the width bound and $`\alpha`$. Use the least threshold meeting this test. We will set **every** marked variable to a constant.

For the last block, ignore the leading $a+2$ bits of each query address temporarily. In the remaining $k-a$ positions keep only rows with at most $`\rho k`$ marks. More than $3N$ rows remain. Group them by the pattern of those marks. There are $`o(2^a)`$ patterns since

```math
 \sum_{j\le\rho k}\binom{k}{j}
 \le 2^{k(-\rho\log_2\rho-(1-\rho)\log_2(1-\rho))}.
```

The inequality follows by weighting the terms by $`\rho^j(1-\rho)^{k-j}`$ and summing the full binomial expansion. For large $k$, $`k-a-\rho k\ge p`$. Within each pattern designate the same $p$ unmarked positions to carry the request. Split its rows into groups of $2q$, discarding the final short group. The loss is $`o(2^a q)=o(N)`$. Keep $g$ full groups. This is a partition of queried **rows**, independently of the eventual address values.

For each pattern allocate disjoint leading prefixes. A prefix has space for $`B=2^{k-a-p}`$ disjoint $p$-dimensional subcubes of that pattern, by varying the fixed values of the other tail positions. A pattern with $j$ kept groups needs $`\lceil j/B\rceil`$ prefixes. In total this takes at most $`g/B+o(2^a)=2^a+o(2^a)`$ out of $`4\cdot2^a`$ available prefixes. Allocate one subcube to each group. The $q$ physical positions in that subcube, in the order of the designated $p$ bits, receive its independent array in the **third** block. All other query positions, including every marked one, now have fixed values.

There are more than $N$ extraction rows with an unmarked position, since exhausting an entire row costs $k+2$ marks. Choose one such position in each of $N$ distinct rows and give it the corresponding data bit. Set all other extraction bits to zero. The fixed parity table gives those data exactly. Use the third block's fixed addresses to place them in their assigned subcubes. Set all unused fields to fixed legal values. No conflict graph on the extraction positions is needed here because the query fields, too, are being restricted.

Every target argument and local activation now has bounded support in **all** surviving inputs. Compile it with an ordinary multiplexer as in the restriction proof. Evaluate both proposals in both orders to check their ports. The four-edge graph has a unique answering sink, so the claimed correspondence supplies exactly the desired label there. All choices and the circuit expansion are polynomial-time uniform. Use direct circuits at any small length where the stated packing tests fail. For the single-array variant, supply copies of the same data bits to all groups by ordinary wire splitting in $O(N)$ further size.

## A permutation consequence and its precise limit

Guess the sink and check its two incidences and its decoded answers. This gives the same unique-extension trivalent tensor construction as in [the comparison](destinations.md). It realizes the full product of lookup relations, with the data, queries and answer bits external. There is a useful distinction between a **one-bit test** and a record with $p$ payload bits.

Use the first $q$ requests of each array, fixing unused indices and summing over unused outputs. Pin the requested answers to one and sum over the array bits with weight $-1$ for each zero and $+1$ for each one. Every accessed array bit must be one. Each unaccessed bit contributes $1-1=0$. This tests whether the $q$ addresses exhaust the $q$ possibilities, hence form a permutation. The argument is valid over every field. In another copy of the lookup relation leave the data and first $q$ answers free, sharing the request list. This gives the exact product of $g$ tagged-permutation tests with **one** payload bit. The total volume is $`O_\alpha(Nk)`$.

The full-record comparison would require $p$ payload bits per request at essentially that same volume. Replicating the lookup network $p$ times loses a factor $p$. There is a direct rank obstruction to a particular shortcut. Split a single list between the source records and all destination payloads. Pin its tags to the identity. The matrix of the desired full-record equalities has rank $`2^{qp}`$ over every field. A use of a bit-lookup relation, with any division of its requests into whole records, can be cut with at most $q$ bits by fixing all data bits. Indeed for each data assignment, the individual request tests are a product. Thus if a design uses $b$ such relations with no individual request straddling the split, and the rest factors between the sides given $l$ extra binary wires, it has rank at most $`2^{bq+l}`$. The bound follows by summing the outer products over those assignments. For $g$ lists use the total cut budget and rank $`2^{Np}`$ instead.

This excludes a constant number of these independent tests with only $O(q)$ other crossing bits per list. It leaves designs with record mixing or many wires across the split untouched. In particular it is **not** a lower bound on label-preserving projections. It explains why the permutation consequence does not yet invoke the hard tagged test.

## Verification

[Group.lean](Group.lean) checks the number of discarded rows for any group size (here $2q$), the whole-prefix rounding, the total prefix budget once the pattern count is small, and data extraction given disjoint subcubes. The entropy estimate, the projection-to-network step, the signed sum and the rank bound are hand arguments.
