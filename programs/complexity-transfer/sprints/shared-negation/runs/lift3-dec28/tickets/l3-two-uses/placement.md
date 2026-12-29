# A common test of overlapping parity equations

Keep the [ordered split graph](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) and [sprint experiment](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. All labels, requests, split trees, order, matching and the singleton first-core charge $c$ are fixed before the circuit. We use only connectedness, simplicity, degree four and the fixed positive edge expansion of this host on $v$ vertices. A row has sixteen ports for possible binary tuples on its incident edges, $P=16v$ in total. Accept all supersets of coherent choices of one tuple per row, reject all subsets of one column of common two-entry edge tables meeting the parity demands. Other values are free. No error is allowed.

Use two weights

```math
 4v\le w\lt w+g\le12v .
```

The construction is for testing the same decision at these weights. All intermediate weights can be omitted. Specify before placement any polynomial family of prescribed sets of at least $`L=\lceil v^\lambda\rceil`$ rows each, partitioned separately into groups of at most a fixed $K$ rows. Singleton groups suffice for ungrouped sets. We allow all [the earlier additional checks](https://github.com/amcnamara/research-complexity/blob/9b9070f9270e96a698a3d57173fe22a429c68523/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-columns/paths.md#which-checks-can-stay-in-the-circuit) as final conjuncts. Each passes on positives. At each tested weight a rejection must have at least one of the following witnesses.

* Values on at most $L$ rows forcing rejection at this weight.
* A prescribed set with no entirely full group.

The rows in the first alternative can depend on the rejected mask. This covers arbitrary local positive-sound filters, as well as nonemptiness, adjacent agreement and polynomial lists of the fixed slope or bounded group tests explained in the reference. We allow the filters to share circuitry. Any of their gates also used in the main computation must be included in the analysis of that computation.

## Terminals and wires

Take fixed $`\alpha,\lambda\gt0`$ with $`\alpha+\lambda\lt1/2`$, for example $1/4$ and $1/8$. Take $`n=\Theta(v^\alpha)`$ divisible by $8d$, with $`T,d\ge2`$ at most polylogarithmic in $P$. Use any $T$ partitions of the same $n$ positions into blocks of size $d$. One information bit $`x_e`$ belongs to each block occurrence $e$, including its partition index. The number of independent information bits is $N=Tn/d$. Write $`e\ni i`$ for incidence. At each position take the parity

```math
 u_i(x)=\bigoplus_{e\ni i}x_e .
```

Make a subcubic graph with one leaf terminal for each information bit and one for each parity. Split an information wire to its $d$ destinations by a rooted binary tree of equality vertices. At position $i$ combine its $T$ incoming bits by a binary tree of XOR vertices whose top wire leads to its parity terminal. More precisely, each internal node of a full binary tree is a trivalent vertex with one stem and two branches. Join corresponding free branches between the two types of tree for each incidence. The stems at the roots connect to the terminal leaves. Tree interiors are disjoint, and a block visits a given position only once. This is a simple graph of order $O(Tn)$. The trees specify masks in the original host, with no new input variables or free observations for the decision.

Route each edge as a host path with at least $L+1$ internal rows. Paths share only their prescribed endpoints. At equality vertices enable the two constant triples. At XOR vertices enable the four even triples. At internal path rows enable the two equal pairs. Keep the unused coordinates zero in every such tuple. A terminal has just one used edge. Its two possible tuples set that bit to zero or one, with other coordinates zero. Initially enable exactly the one given by $`x_e`$ or $`u_i(x)`$. Use the same exterior padding for all $x$ at weight $w$. These $`2^N`$ masks are positive since the edge values extend through all trees, with zero on unused edges.

### Why the whole graph fits

Apply [the segment construction](https://github.com/amcnamara/research-complexity/blob/9b9070f9270e96a698a3d57173fe22a429c68523/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-columns/paths.md#obtaining-the-paths) **without any deletion**. Subdivide each edge into $L+4$ segments. Place subdivision graph vertices independently uniformly, then sample lazy walks of $`t=O(\log v)`$ steps between these endpoints independently given the placements. The fixed expansion permits every transition probability at time $t$ to be at least $1/(2v)$. Each segment has density at most two relative to a stationary walk. Nonincident segments are independent. With $M=O(TnL)$ segments, the probability that any nonincident pair meets is bounded by

```math
 4M^2(t+1)^2/v=o(1).
```

Thus we retain every edge. Use the disjoint connected regions of first segments at each vertex and trim the middle segments between the regions as in the reference. In a region the median of the at most three contacts in a spanning tree supplies the common endpoint, using a contact for degree one or two. Nonconsecutive segments cannot meet, giving at least $L+2$ edges between regions. All paths together use $o(v)$ rows.

For each prescribed set of size $z$, the [same matching estimate and full padding](https://github.com/amcnamara/research-complexity/blob/9b9070f9270e96a698a3d57173fe22a429c68523/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-columns/paths.md#avoiding-the-prescribed-sets) apply. The probability of visiting at least $z/(2K)$ rows of that set is at most

```math
 \left(20\mathrm e K M(t+1)^2/v\right)^{\lceil z/(10K(t+1))\rceil}.
```

Indeed greedy matching keeps at least a fifth of the segments that hit it, and any such matching consists of independent segments. This bound survives a union over all prescribed sets. Outside the resulting subdivision start with a zero tuple at every row. Independently making each exterior row full with probability $1/20$ uses at most $v/10$ full rows with probability at least half. The probability a given set gets no full group is at most $`\exp(-20^{-K}z/(2K))`$. Choose one successful padding. Even with the four-entry XOR rows the total so far is at most $`v+o(v)+15v/10\lt4v`$. Fill more exterior ports to weight $w$. The available maximum is $16v-o(v)$.

## Mixed inputs and their signs

Allow arbitrary nonempty subsets of the two possible tuples at each terminal, leaving every relay and internal tree vertex unchanged. With at most $g$ doubled terminals we can pad to $w+g$ by **adding** exterior ports alone. The same full groups and original zero tuples stay enabled.

For any observation of at most $L$ rows there is a positive of exactly the same weight agreeing on all observed rows. Choose any enabled information bits, propagate them through the trees, and independently choose allowed parity terminal tuples. For every output discrepancy, change a relay on that last path outside the observation. Replace one of its two tuples by the required transition, with unused coordinates zero. All these paths have disjoint interiors and more than $L$ relays per path. This realizes a coherent choice, preserving all row sizes. Consequently every allowed extra check passes even on the mixed tests.

**Negative certificate.** Select one or more parity positions. Sum their equations over the two-element field, cancelling even multiplicities of information bits. If all selected parity terminals and all surviving information terminals are pinned to single values, and their sum is odd, the entire mask is negative. Doubled information terminals with zero coefficient are harmless.

To see this, use unit slope on every wire of a selected XOR tree, including its incident wires and its output. Use zero on the others. Propagate backwards through each equality tree by taking the sum of the two branch slopes for the stem, and keep each path slope constant. All enabled tuples at internal vertices have slope sum against their bits equal to zero, by equality, even parity or transmission. The only contributions are the selected terminal values just specified. Exterior padding has zero slopes. Write $b$ for this odd vector of row contributions. On the connected host choose binary offsets $`p_f`$ on edges with incidence sums $b+c$ by spanning tree leaf elimination, possible because the total is even. The single common table pair on edge $f$ has entries $`p_f+s_f a`$ for $`a\in\{0,1\}`$ and its chosen slope $`s_f`$. Every enabled tuple meets charge $c$ using these tables.

In particular, changing just one parity terminal to its opposite on a coherent test gives a negative already at weight $w$. The crucial two-position use will leave **one common information bit free** while selecting incompatible values at two outputs.
