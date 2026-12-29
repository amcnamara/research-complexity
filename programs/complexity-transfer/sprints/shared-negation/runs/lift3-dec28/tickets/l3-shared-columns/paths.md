# Padded paths that survive local checks

Use the [fixed ordered split host](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds), including all split trees, request order, matching, labels and charge at the first core vertex, as in the [brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. This is one connected simple four-regular graph of fixed edge expansion $`h\gt0`$ on $v$ vertices, with $P=16v$ ports. A row is the sixteen bits at one vertex indexed by incident binary addresses. Require acceptance of all masks containing a coherent choice of tuples and rejection of every submask of any column of the common two-entry edge tables with the prescribed parity at each vertex. Other answers are free.

This placement will test a final decision even in the presence of extra checks. The routing is part of the lower-bound experiment. Its choice after the circuit keeps the host unchanged.

## Statement

Fix $`\alpha,\lambda\gt0`$ with $`\alpha+2\lambda\lt1`$. Put $`L=\lceil v^\lambda\rceil`$. Consider any integer weight $`4v\le w\le12v`$ at the bottom of the tested interval $`[w,w+g]`$ inside the cube. Before the placement, specify any fixed polynomial number of sets of at least $L$ rows each. Call them the prescribed sets. Each may also come with a partition into groups of size at most a fixed $K$, including the default of singleton groups.

At every sufficiently large order we can use $`n=\Theta(v^\alpha)`$ terminal rows and a simple graph $J$ on them with degrees one to three. Every vertex cut with both sides of size at least $n/3$ has $`\Omega(n)`$ crossing edges. Only $o(n)$ vertices have degree below three. Each edge of $J$ is represented by a simple host path with at least $L+1$ internal vertices. Different paths share only their prescribed common endpoints. The union uses $o(v)$ vertices.

For every choice of one bit per edge of $J$ there is a positive mask at weight $w$. Each terminal has one tuple giving the chosen bits on its incident paths, with the other bits zero. All remaining rows are fixed across choices. In the experiment we may also use two tuples at some terminals or assign endpoint bits separately. Keep unused incident addresses at terminals zero. With at most $g$ doubled rows the resulting masks have weights in the tested interval. They have three properties.

1. If the two ends of one path insist on opposite bits, even allowing several tuples at either end, the mask is negative.
2. Every observation of at most $L$ complete rows agrees with some positive of the **same** weight. This is true even of the negative masks just described.
3. Every prescribed set includes at least one entire group of full rows, fixed throughout the experiment.

## Which checks can stay in the circuit?

Permit the final decision to be the AND of a main answer and any number of checks, with arbitrary physical sharing. The main answer can also read their internal gates. All physical costs count. Every check individually has to accept the promised positives. On the experimental masks every check passes if, on rejection at the tested weight, it has either of the following explanations.

* Values of at most $L$ rows that force rejection at that weight. The rows can depend on the input. This includes checks selected by adaptive inspection of that many rows.
* Some prescribed set without an entirely full group. The total list of such sets across the checks is polynomial.

For the first case use property 2 and for the second use property 3. This includes all row nonemptiness and all adjacent edge agreement checks, as well as arbitrary polynomial lists of the following global checks. For a fixed slope pattern $s$ require an even sum among possible row parities $`\sum_{e\ni i}s_e a_e`$ of the enabled tuples, with one choice per row. This passes on positives by cancellation. When there are no empty rows, a rejection needs all rows incident with the support of $s$ to have fixed local parity. If at most $L$ vertices are incident, they witness rejection. Otherwise prescribe this vertex set, since a full row there makes either parity possible. This also handles any list of fixed odd-cut clauses with these slopes and arbitrary odd demands. The quantifier is essential. A choice from *all* slopes, made by a computation reading many rows, need not pass.

**Group checks.** The same conclusion covers the paired test of [the later WINDOW control](https://github.com/amcnamara/research-complexity/blob/85e695ffa6f0d166946bb62737eaeb487b90b001/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-coupled-windows/entries.md#what-escapes-even-the-whole-band). For each of polynomially many tests, partition vertices in advance into arbitrary groups of size at most $K$. Within each group take every possible choice of enabled tuples consistent on internal edges. Require that one choice per group gives even total for fixed binary slopes on the crossing edges. A coherent assignment passes. An infeasible group gives a local certificate of rejection. Otherwise only groups touching nonzero slopes matter. If their union has size at most $L$, these rows witness any rejection. If larger, prescribe their union with this partition. One entirely full touched group can toggle a crossing address without changing internal agreements. The parity test then passes. The partitions and slopes can differ across checks.

## Obtaining the paths

Use any auxiliary cubic expander of order $`N=\Theta(v^\alpha)`$ with edge expansion bounded below by a positive constant. For example the [core construction](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#complete-to-the-prescribed-order-and-fix-the-charge) at order $`\lfloor v^\alpha\rfloor`$ provides such an abstract graph, since the cubic core has between half and all of that order. Its vertices index terminals only. The actual paths all lie in the original host of order $v$.

Subdivide every auxiliary edge into $L+4$ segments. Place each subdivision vertex, including original vertices, independently and uniformly on the host. For each segment take a lazy walk of $`t=O_h(\log v)`$ steps conditioned to start and end at its placed endpoints. Use independent seeds given the endpoint choices. The transition matrix $M$ holds with probability half and otherwise chooses a uniform neighbor. Choose $t$ with every entry of $`M^t`$ at least $`1/(2v)`$. Indeed the [energy proof of the gap](https://github.com/amcnamara/research-complexity/blob/a54615ddcad9b046c791bd4360e601ddef82b4e4/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-span-votes/parity.md#use-the-exterior-to-reduce-the-remaining-rank) gives nonconstant spectrum in $`[0,1-h^2/64]`$, so each entry differs from uniform by at most $`(1-h^2/64)^t`$. This is also the routing method of [Lift2](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/review.md#installing-independent-copies). Here it suffices to discard a vanishing fraction of links.

A single segment's law relative to a stationary walk of $t$ steps has density $`1/(vM^t_{ij})\le2`$ on walks with endpoints $i,j$. Segments with no common subdivision vertices are independent, including their endpoints. Any two such segments meet with probability at most $`4(t+1)^2/v`$ by the union bound. There are $`M_0=O(NL)`$ segments. The expected number of meetings of nonincident pairs is

```math
 O(M_0^2(t+1)^2/v)=o(N).
```

With probability tending to one this count is $o(N)$ by Markov, for example using the geometric mean of $N$ and the expectation as threshold. Delete each auxiliary edge involved in any such meeting, and remove isolated vertices. Only $o(N)$ edges and vertices are lost. This yields the asserted balanced expansion and degree properties, since a balanced cut of the surviving graph splits the original vertices into two linear sides even after adding back the deleted vertices on one side.

At each surviving original vertex take the connected union of the first segments of its incident links as its region. These regions are disjoint. In each link take a shortest path in its middle segments between the two regions. It avoids all regions internally. The contact points for different links are distinct since middle segments on different links cannot meet. Within a link nonconsecutive segments are disjoint. To get from the first to the last segment the path must cross each middle segment between disjoint contacts with its neighbors, using at least one edge in each. Equivalently its successive edges in the segment chain can advance by at most one index at a time. There are at least $L+2$ edges. Inside each region join its at most three contacts by a minimal subtree of a spanning tree. Choose the median of three contacts, or one contact for one or two, as the terminal. Its paths to the contacts are internally disjoint and share only the chosen terminal. Concatenating gives the required subdivision on at most $`M_0(t+1)=o(v)`$ vertices.

## Avoiding the prescribed sets

Apply the following argument **before** deleting links. For any prescribed set $Z$ of size $`z\ge L`$, if at least $z/(2K)$ of its vertices are visited by the segment walks, at least $`z/(2K(t+1))`$ segments hit it. The subdivision graph has degree at most three. Greedy selection retains a matching of at least one fifth of the hitting segments. Thus for $`q=\lceil z/(10K(t+1))\rceil`$ this event has probability at most

```math
 \binom{M_0}{q}\left(2(t+1)z/v\right)^q
 \le\left(20 e K M_0(t+1)^2/v\right)^q .
```

Use zero on the left when $`q\gt M_0`$. The matching gives independence, and the single-segment density bound gives the hit estimate. The base tends to zero polynomially and $`q=\Omega(L/\log v)`$. A union over the prescribed sets still leaves probability tending to one. Fix a routing with both good properties. Trimming the paths preserves avoidance.

At each internal path vertex keep the two tuples transmitting equal bits on its path, with other bits zero. Each terminal initially has its single tuple. Elsewhere start with the zero tuple. This costs $v+o(v)$ ports. Among vertices outside the paths and terminals make each row full independently with probability $1/20$. With probability at least half this uses at most $v/10$ full rows by Markov. A prescribed set of size $z$ initially has at least $z/K$ groups. Fewer than $`z/(2K)`$ groups can meet the paths. The remaining groups are disjoint within this set, so the probability none is made entirely full is at most $`\exp(-20^{-K}z/(2K))`$. A union over all prescribed sets costs $o(1)$. Choose a successful padding. The cost so far is below $4v$. Full padding of all exterior rows would give $16v-o(v)$ ports. Choose arbitrary additional exterior ports to reach $w$.

## Signs and simultaneous repairs

Equal endpoint bits give coherent addresses, using zero off the paths. Opposite forced endpoint bits give a cut with unit slope along that entire path only. At its internal vertices the demand is zero by transmission. The two endpoint demands sum to one and all other demands are zero. If $b$ is this odd vector and $c$ the fixed charge, realize the incidence sums $b+c$ by offsets on a host spanning tree by leaf elimination. Use tables $`p_e+s_e a_e`$ for those offsets $p$ and the indicated slopes. The resulting column contains the entire mask.

For the local observation claim choose one enabled tuple independently at each terminal. Every path where these choices disagree has an **unobserved internal vertex** because there are at least $L+1$ internal vertices. Run the chosen values inward from both ends, changing from one to the other at that vertex by replacing one of its two tuples with the required transition tuple. All repaired rows still have two ports. The paths share no internal vertices, so the repairs are simultaneous. Zero on unused edges completes a coherent assignment. This proves property 2 with the required weight and all observed tuples unchanged.
