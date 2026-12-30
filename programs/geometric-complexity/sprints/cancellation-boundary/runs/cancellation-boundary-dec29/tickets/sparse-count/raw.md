# Projecting before the mixed equalities

Changing the order of projection and restriction changes the answer. On the unrestricted triangular response hull, simply keeping the indicated positions and reciprocal products gives **linear ordinary lifts on both sides of the comparison**. There is also a fixed affine reading of the same number of entries that agrees on every mixed assignment and restores the separation even without first selecting the mixed face. It uses long sums of already measured pairs. We price this distinction below.

## Three different size comparisons

Use the [mask](mask.md) with $N$ labels, $s=9N/2$ matching rows, and $T=N+s$ total rows. Work in the [triangular dictionary](../../../../EXPERIMENT.md#one-graph-of-measurements) with $B=T(2T-1)$ independent binary positions and prefixes. Write $`a_{ij}`$ for the position in row $i$ addressing row $j$. Within a row the other indices are in order. At position $h$ both prefix bits $`S_{h-1},S_h`$ and the position bit are pairwise measured, consecutive position bits are paired, and $`a_{ij},a_{ji}`$ are paired. XORs and products convert by the singleton formulas. We use only these readings.

1. **Dense mixed display.** Taking [COMMON's zero-energy face](../one-host/faces.md#one-energy-on-any-specified-partition) at `8e1ef549228e75845525898c0b52a5d73d57f770` makes each bit row constant and each matching row choose exactly one neighbor with reciprocal pairing where both are matching rows. The displayed mask is then literal deletion and a sum. Our lower bound on positive inequalities also holds upstairs by affine projection and face restriction. But the dense mixed display already has affine dimension at least $\binom s2$, even with two ports, by comparing the all-exit record to each isolated pair. A lift of a bounded image of dimension $d$ needs at least $d$ inequalities, since in the equality space the kernel of the inequality matrix maps to zero or the image contains a line. Thus $`\Omega(n^2\log n)`$ does not exceed the dense dimension cost $`\Theta(n^4)`$. Nor does the sparse upper bound lift back through deletion.
2. **Unrestricted literal display.** For each label $b$ and its port $j(b,t)$ put $`X_{bt}=a_{b,j(b,t)}`$, $`y_{bt}=a_{j(b,t),b}`$. Read $`x_b=X_{b2}`$, all listed flags, $`z_{bt}=X_{bt}y_{bt}`$ at ports one and two, and $`U=\sum_b X_{b3}y_{b3}`$ in the new version. Record the reciprocal product $`a_{ij}a_{ji}`$ for each displayed link $ij$. Before the mixed equalities, every label uses only its own six independent bits. Link products use separate positions from these and from each other. Spare flags are independent. The product of one $64$-state simplex per label and intervals for links and spares therefore gives both versions with at most $70N$ inequalities, projecting the third products to their sum. Every binary pattern projects as specified and every combination occurs. For example $`X_{b3}=y_{b3}=1`$ and $`x_b=0`$ now yield one unit of $U$ despite $`x_b y_{b3}=0`$.
3. **Unrestricted affine display.** Keep all entries in part two except the pair entries. Replace each of those by a fixed affine form of the old readings. The forms below agree with the true pair entries on the entire mixed face. The old version has a $39N$-inequality lift. The new version satisfies the [positive count](count.md) and [bounded-error price test](shell.md), with the same prices in displayed coordinates.

These statements are about polytopes. Applying them to the geometric realization uses the earlier [common routing](../one-host/routing.md) and, for class counts, [single-contour claim](../local-classes/geometry.md) at `3e41f01adc2976ee238afe5efc01905a7b016b00`. The physical host still has order $`T^2=\Theta(n^4)`$ sites and its geometric size is quadratic in $T$ under those premises. Neither changing an output form nor choosing the partition creates a new mark.

## A replacement for a pair entry

On each bit row $b$ take the consecutive position path from the earliest to the latest of its three port positions. Write $`D_b`$ for the sum of XORs on the path. It splits at the middle position in **row order**, which need not be port two. Thus $`|X_{bt}-x_b|\le D_b`$ for each $t$. On the mixed face every $`D_b`$ vanishes.

For a displayed link $\ell$ between matching rows $i,j$, the two relevant positions in row $i$ are its own-label exit $`y_i`$ and its pair choice $`a_{ij}`$. Write $a,b'$ for the earlier and later position bits in this row, with indices $`h\lt k`$. Take the cost

```math
 |a-S_h|+\sum_{w=h}^{k-2}|S_w-S_{w+1}|+|S_{k-1}-(1-b')|.
```

The middle sum may be empty. These are measured XORs with the last replaced by one minus an XOR. On a mixed assignment the prefix is monotone with $`a\le S_h\le S_{k-1}\le1-b'`$. Thus this cost telescopes to $`1-a-b'=1-y_i-a_{ij}`$. Form the cost in row $j$ as well. Add them and the reciprocal XOR $`|a_{ij}-a_{ji}|`$ to give $`C_\ell`$. On every mixed record

```math
 C_\ell=2-y_i-y_j-2e_\ell .
```

On arbitrary raw assignments $`C_\ell`$ is a nonnegative change count on one path from $`y_i`$ to $`y_j`$ with two complemented tests. It has parity $`y_i\oplus y_j`$, and zero requires equal flags.

Assign $`D_b`$ to the unique successor link from the third port of $b$. Put $D(\ell)=0$ for first-port links and $`D(\ell)=D_b`$ on the assigned link. Our only replacement is

```math
 \widetilde e_\ell=1-\tfrac12(y_i+y_j+C_\ell+4D(\ell)).
```

This is integral on raw generators, though it can be negative. It is an affine form on the original readings including singleton and within-row products and matching-row reciprocals. It never uses a bit-row to matching-row product. The old and new output maps therefore differ only by the appended sum $U$. All mixed records see $`\widetilde e_\ell=e_\ell`$.

## Old cost including both signs and ties

Consider the $3N$ bit terminals $`X_{bt}`$ and $3N$ own flags. Keep the two successive terminal-to-terminal path counts for each $`D_b`$, one path count for each $`C_\ell`$ and the old product edges at ports one and two. Interiors of these paths are disjoint. Each bit row is used only by its two consecutive paths. Each port row is used only in its link path. Their only contacts with old products are at terminals. The reciprocal edge inside $`C_\ell`$ is used once.

The graph on terminals has $7N/2$ path edges and $2N$ product edges. It is a forest. Contract the two bit-row edges for each label. The remaining components are exactly the paths in [the matching control](mask.md#why-the-old-display-has-a-linear-ordinary-lift), suppressing the pair node between its flags. Expanding a vertex into a tree, with each incident edge attached once, preserves the forest. Thus each component has twelve terminals, seven path edges and four product edges.

For a path of length $d$ with fixed endpoint bits $l,r$, every count $j$ between zero and $d$ of parity $l\oplus r$ occurs with multiplicity $\binom dj$. Choose the $j$ failed edge tests and propagate from the left endpoint. There are either zero or two complemented tests, so parity is the only condition. Use the interval between the two extreme counts for each endpoint pair. If the effective price on the count is positive use the upper endpoint, if negative the lower, and at zero keep all the stated counts and witnesses.

Charge eight nonnegative joint masses per path edge, one per endpoint pair and extreme choice, allowing duplicates at singleton intervals. Use four per product edge and two per spare flag. Require normalization and equal one-site marginals at all shared terminals. This gives

```math
 8(7N/2)+4(2N)+2(3N/2)=39N
```

inequalities. Exactness follows by the same conditional extension along trees as in [the old proof](mask.md#why-the-old-display-has-a-linear-ordinary-lift), then choosing extreme counts conditional on the endpoints. Intermediate counts are convex combinations on each interval. The terminal means, product probabilities and mean counts give the desired affine output. The lifted tables cost $O(N\log(2N))$ indexed bits, including path lengths.

For an explicit matching comparison one may also give each twelve-terminal component a menu of at most $`2^{12+7}`$ endpoint and extreme assignments. Implement each menu by internally disjoint three-edge paths with common endpoints between opposite bipartition classes. Covering the endpoints in a perfect matching selects both end edges of one path. Every other path uses its middle edge. Put the menu entry's linear price on its first edge. Use two options per spare. This has linear size with a large absolute constant. If an intermediate count wins then both extremes win with the same endpoints, and the intervening counts and their interior choices restore all ties. Auxiliary labels that give equal extreme choices are not distinct raw records.

## Same lower bound without selecting the mixed face first

Use [the primary exposure](count.md#exposure-and-every-erased-coordinate) unchanged in the new output coordinates. Read every $xy$ in that formula as the **actual product** $`X_{bt}y_{bt}`$, with the sum for third ports. Thus the loss from $s$ has the following exact form on raw assignments.

```math
 \begin{aligned}
 s-A={}&\sum_{\rm spares}(1-y)+\sum_\ell C_\ell+4\sum_b D_b\\[0pt]
 &+\sum_{\rm bound\ ports}\big(|X_{bt}-y_{bt}|+x_b-X_{bt}\big).
 \end{aligned}
```

At port two the last difference vanishes. On each bit row the other two differences together cost at worst $`-2D_b`$. Hence this nonnegative integral loss pays at least one for each spare failure, each failed link test, each true bound disagreement and each failed bit-path test. At zero loss all bit terminals agree within a label, every link has equal flags, every binding holds, all spares are set and $`\widetilde e_\ell=1-y_i`$. This gives exactly the same **displayed** correlation face. Every desired input is attained already by an original mixed record.

The sharper price bound in [the count](count.md#a-single-bounded-price-for-each-order-list) also holds on inconsistent raw inputs. Mark the group of every bit-path failure or bound disagreement, and for each positive $`C_\ell`$ mark the group of the link's source only. For internal links mark their unique group. The number marked is at most the deficit. Each unmarked group has consistent copies since all its internal links are good. Each pair of unmarked groups has a correct reader product since its source is unmarked. These were exactly the two consistency properties in the bad-selector estimate. In its exceptional case all defects are on the marked selected groups, so all payload groups are good. The estimate, the optimum and the sharp multiplier follow, including the false tie attained by the mixed witness. The [box argument](shell.md) uses the same tied slopes.

Let $L$ be the total number of edges in the $7N/2$ paths including the reciprocal edges inside the link paths. They have exactly $L-7N/2$ private internal positions. Together with $6N$ terminals and $3N/2$ spares the readout therefore uses $4N+L$ binary sites. At the primary optimum, given the corresponding binary input, path interiors are uniquely determined by zero failures. All other raw bits are free. Thus the raw tie multiplicity per winning input is exactly $`2^{B-4N-L}`$. At an order probe multiply by $t(m+1)$ for all winning inputs. This contrasts with one raw mixed assignment per winner once the mixed face is selected. At a general price every tied endpoint pattern and count contributes the product of its binomial path multiplicities times the same free-bit factor. Distinct full endpoint and count records are counted separately even if the output forgets their difference.

## Cost of expanding this affine map

Each path edge uses a separate measured XOR or its product conversion. Charge $L$ such occurrences, with $O(N+L)$ arithmetic operations and $O((N+L)\log(2N))$ indexed bits. Path labels and endpoints suffice for the shorter implicit specification. The affine coefficients are bounded and have denominator at most two in the XOR expressions. An expanded underlying coordinate occurs a bounded number of times because the paths have disjoint interiors and bounded terminal degrees. Integer prices therefore need only constant extra bits per raw coefficient upon doubling and collecting. Constants and totals use an additional $O(\log(2N))$ bits, since $`L=O(N^2)`$. A support comparison using integral weights must scale thresholds and errors by the same factor. The affine constants are kept in that comparison.

With all bit rows first, $`L=\Theta(N^2)=\Theta(n^4)`$. For a port row owned by $b$ and linked to port row $j$, its prefix segment uses the distance in its own row order between $b$ and $j$, plus one. That is at least their distance in the full order because only the port row itself was skipped. The $3N$ destinations $j$ are distinct matching rows.

A different fixed numbering on this same triangular host gives $`L=\Theta(n^3)`$ for the construction. This assertion allows choosing the bit and matching partition and port positions once for each $n$. It does not reorder a prescribed installation. For each noncycle group edge $ij$, put its two first-port copies together. Each copy occupies four consecutive rows, the bit row and its three port rows. Order the resulting eight-row blocks by increasing $i+j$, breaking ties lexicographically. Append the two extra copies together if necessary, then append the spare rows.

* Every bit path and every first-port link now costs bounded length.
* Within a group, consecutive noncycle neighbors are in increasing numerical order. Their indices differ by at most four because only the group itself and its two cycle neighbors are skipped. Each fixed sum occurs at most $n$ times. Hence the distance between consecutive copies is $O(n)$ except at the padding transition.
* There are $O(n)$ intergroup successor links and at most two exceptional padding links. Even length $`O(n^2)`$ each contributes only $`O(n^3)`$ in total. All other successor links together cost $`O(n^3)`$.

Here is a lower bound specific to **these paths** that holds under every numbering. Use the $4N$ bit and port row indices as vertices of an auxiliary graph. Join the three ports of each label in physical order by two edges. For each link from a port of $b$ to a port of $c$, put an edge from $b$ to the opposite port and one from $c$ to the first port. Sum the distances of all these edges in the physical order with the spares removed. This sum is at most $L+2N$. Each of the $2N$ bit path segments can lose one position by skipping its own row. Each prefix path has the extra step already accounted for.

Each group splits into two connected sets in this auxiliary graph. In one put the bit vertices of even-numbered copies and the port triples of odd-numbered copies, numbering within the group. Reverse the roles in the other set. Each triple is connected. Consecutive copies provide the edges joining these pieces in order. A single piece is allowed. These $2n$ sets partition the vertices. Each has size between $n-3$ and $3(n-1)$. Between any two different groups, their reading link gives two edges, one from each set of the first group to a set of the second.

Consider every cut after $k$ vertices in the compressed order for $N/4\le k\le N/2$. If at least $n/100$ of these sets are split, they give at least $n/100$ crossing edges by connectivity and disjointness. Otherwise the left side has at least $`N/4-3n^2/100`$ vertices in wholly left sets, hence $\Omega(n)$ such sets. At most $N/(2(n-3))+n/100$ sets meet the left side. Since $N\le n(n-3)+2$, a positive fraction of the $n$ groups have both sets wholly right for sufficiently large $n$. Each wholly left set has a crossing edge to every such group. In either case $\Omega(n)$ edges cross. Summing over $`\Theta(n^2)`$ cuts proves $`L+2N=\Omega(n^3)`$, and hence the asserted order. This does not bound unrelated affine readings, new hosts or all implementations of the aggregate.

## Verification

[Raw.lean](Raw.lean) checks telescoping, recovery, the disagreement budget and binary path parity. Its first theorem uses `propext` and `Quot.sound`, its next two use these and `Classical.choice`, and its last uses `propext`. Use the [same invocation](count.md#reproduction-and-scope) with `Raw.lean`.

Run `python3 -B programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/raw.py`. The [test](raw.py) checks $4088$ binary path patterns, $1488$ correlation records, $540$ arbitrary mixed and $540$ unrestricted raw records using the bit-first, interleaved and shuffled orders. It calculates the two prescribed lengths through $n=128$ directly from the endpoints. At that order they are $1536080000$ and $21966048$, respectively. These length calculations do not expand a triangulation. The full wiring, counting and asymptotic proofs are hand arguments.
