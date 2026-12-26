# Transfer to repeated ambiguous scales, including optional full-rank switches

TIMING · `rep-dec25/cr-paired-chain` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate

**Fixed stretches.** When stretch $i$ has two estimated nonnegative alternatives $`P_{i0},P_{i1}`$ on one internal Boolean tree, the [formal identity](chunk.md) is precisely the outer input to [the substitution theorem](../cr-free-range/lift.md#statement) at `a97a9ffb9f41b6ef433508a7bf5a3e7cbe995780`. Take disjoint stretches with fixed internal bond, polynomial estimate width and polynomial log distortion, all relative to the total input size $N$. Positive boundary factors may be absorbed by scaling at the two outer sites. At outer cost $S$ the result costs $`(N+S)^{O(1)}`$ expanded edges. Thus a polynomial answer for the formal identity would cover **any** number of these stretches joined by the assigned full-rank links. The [chunk construction](chunk.md) at `a818dcf81351ba1cde660a1e300728548b2aa459` already gives the polynomial conclusion at $`k=O(\log^2 N)`$. If both alternatives are products of unary functions on the stretch, their literal roots suffice and one can just set the second coordinate to zero. A lower bound on formal multilinear outputs need not transfer to arbitrary Boolean targets, which may choose functions outside the linear span of these local inputs.

**Every switch still free.** The following related result handles input-dependent stretches. In [the optional-switch setting](../cr-switch/scale.md#interval-condition) at `0f7228c1a25039f07451d90463041dfdd584a8a1` let $n$ be the number of data bits. There are also $`n-1`$ independent switch bits. Keep the positive diagonal tables on data bits and positive boundaries. At every gap a bit selects either the identity or $`M=\left(\begin{smallmatrix}1&1\\[0pt]1&2\end{smallmatrix}\right)`$. Absorb boundary factors into the outer data tables.

On each ordinary interval suppose an unambiguous layered graph of width at most $w$ chooses one of the two products of the diagonal entries on its data, within a factor of two of the larger. There must be exactly one accepting run per word giving the selected state. The rounded ratio in (13) of that note is unnecessary here. Allow the remaining intervals to be exceptional. Let $`\nu`$ count the maximum number of pairwise disjoint exceptional intervals on the data sites. Use an ordinary width-two graph on any singleton, by comparing its two constants for each letter. The new bound on **total expanded edges** for one exact compatible vector is

```math
(nw)^{O(1)} 2^{O(\sqrt{\nu+1})}. \qquad (1)
```

The earlier (14) costs $`O(2^\nu n^{41} w^4)`$. Here the outer tree can change and the polynomial exponent in (1) need not match the previous one. The change allows $`O(\log^2 n)`$ disjoint hard comparisons at polynomial width. There are no precision or running-time bounds.

## Choose cuts before reading the bits

Each exceptional data interval $`[l,r]`$ requires a cut at one of the gaps $`l,\ldots,r-1`$. Process these intervals by increasing right endpoint, selecting gap $`r-1`$ whenever no selected gap lies in the current interval. The witness intervals for the selected gaps are disjoint as **gap sets**. Indeed the next witness must start strictly to the right of the preceding selected gap. They may share data endpoints, but every second witness is disjoint even on data. Thus at most $`2\nu`$ cuts suffice. The resulting blocks have no internally exceptional interval. This choice is made for the whole source, independently of the data and switches.

At each selected gap retain the single switch bit as its own block. At the other blocks retain the internal switches along with the data. This gives at most $`4\nu+1`$ blocks. Regard each block as a two-by-two matrix depending on its own observations. The first and last state of each data block index its entry. These are the states of its first and last data sites. In particular off-diagonal entries of a one-site block are zero. The external switch block has precisely the indicated identity or full-rank matrix as its table. Contracting the chain by matrix product and summing the two end indices gives the original scalar, since this just partitions the same hidden assignments.

## Estimate each of the four entries separately

Fix the two endpoints of a data block with $p$ data bits. Its internal full-rank switches split it into stretches connected by copies. A stretch containing both endpoint pins rejects if they conflict. Otherwise every stretch with a pin uses its forced state. In every unpinned stretch use the supplied comparison. Let $Q$ be zero on rejection and otherwise the product of the selected diagonal factors. Ignore the full-rank link entries in $Q$. For the corresponding entry $P$,

```math
Q\le P\le 2^{3p} Q .
```

One legal assignment accounts for the lower bound, since all active full-rank link entries are at least one. For the upper bound there are at most $`2^p`$ assignments, at most a factor two per stretch for the unary weights and at most two per link. An impossible entry is detected exactly.

To implement $Q$ on the chronological tree inside a block, guess the next stretch end and state at its start. Check all internal copies and the ending switch or block boundary. For a forced stretch check the pins. On an unforced one run the graph for that interval and verify its decision against the guess. Weight every data transition by the chosen diagonal entry. For every feasible input only one segmentation, sequence of decisions and accepting computation passes. The start, end, state, pins and graph vertex use $`O(p^2(w+1))`$ states per layer. Thus the estimate is unambiguous, though it may have multiple partial runs. The source entry itself has bond two on the same chronological tree by the usual running state. A switch alone uses a one-bit table.

## The outer identity for this transfer

There are now $s$ consecutive **matrix** blocks, each with four alternatives. This is a different outer polynomial from the two-alternative fixed-link test. Replace every entry by a pair norm $`u_{ij}^2+v_{ij}^2`$ with independent real inputs at that block. Here $j$ denotes an ordered pair of states. Sum over the boundary states of the product of the corresponding entries. This polynomial is homogeneous linear in each entire group of alternatives.

Fix the states on the bonds after every $`b=\lceil\sqrt{s}\rceil`$ matrices, except at the end. There are at most $`2^{s/b}`$ settings. For a fixed setting the products over the remaining consecutive segments are independent, with prescribed boundary labels where cut. Split each segment in halves by single bonds, summing two products over the intervening state at each split. A terminal entry uses an order-two real matrix for a complex scalar. A free end may sum over at most two states, or four if both ends are free. This changes the terminal order by a constant factor.

As in [the successive cuts](../cr-free-range/edges.md#a-uniform-circuit-before-substituting-the-small-pieces), one plus log matrix order takes a maximum at each product and adds at the sum over a bond. The depth inside a segment is at most $`\lceil\log_2 b\rceil`$, so the largest order is $`2^{O(b)}`$. There are at most $`2^{\lceil\log_2 b\rceil}`$ calls per structural node for ancestor labels, each with at most cubic cost in the order. Combine the segments by matrix multiplication and take one column. Concatenating over fixed settings gives a uniform formal outer identity with $`s^{O(1)}2^{O(b+s/b)}`$ edges and outputs. Use the same brackets for all settings.

Apply the [one distinguished block rule](../cr-free-range/lift.md#only-one-block-needs-its-longer-list) just once to this whole polynomial. The scalar costs and stronger difference lists are polynomial in $`n,w`$ by the entry estimates. If $S$ denotes the outer size, its substitution needs polynomial cost in $`n,w,S`$ including outputs, simultaneous joint ranks, the explicit squares even with separate caches, and the final sum. This proves (1). Each matrix block uses one common internal separator layout, obtained from its chronological tree independently of all labels. The resulting tree on all bits works on every word. This argument is independent of any external tensor-price assumption.

## Repeated hard comparisons in this scope

Use the [graph digits](../cr-switch/gap.md#a-family-with-many-distinct-partial-sums-on-every-tree) at `b83b72bda1ed9b3e36eb3ee03a75dbde9d2e0f6c`. For a large multiple $r$ of twelve choose a simple graph with $r$ vertices, at most $`24r`$ edges and an edge between any two disjoint sets of $`r/4`$ vertices. Use vertex bits followed by two auxiliary bits per edge, with the two products on the whole copy equal to

```math
2^{\pm(1+LZ)},\qquad
L=2^{4r},\qquad
Z=\sum_{e=uv}8^{j(e)}(x_u+x_v-y_e-2z_e).
```

Absorb the bias into the first site of **each** copy. Concatenate $`h=\lceil(\log_2 r)^2\rceil`$ copies. Use all optional switches, including those between copies. There are $`n=\Theta(rh)`$ data bits. On each of the $`2h`$ single-sign portions every interval has an immediate choice of the no-smaller product, even at a tie. Designate as exceptions just intervals crossing at least one of these portion boundaries. Thus $`\nu\le2h-1`$.

Conversely the two products on any whole copy differ by at least a factor of four. Any allowed comparison gives the sign of $`1+LZ`$ exactly. In the pinned graph argument a balanced cut of the vertex bits gives a crossing matching of size at least $`r/12`$. On each matched edge vary the endpoint opposite its auxiliary bit $`y_e`$, fixing other vertices to zero. Fill the auxiliaries on every edge by $`y_e+2z_e=x_u+x_v`$. Then $`Z=0`$ and the inside partial sums are distinct integers, since in a matched digit the chosen bit changes the inside contribution by one up to sign and the highest differing digit dominates the sum of smaller digits. Crossing the inside and outside assignments gives $`Z=a_i-a_j`$ for increasing integers $`a_i`$. The decision matrix is triangular of rank at least $`2^{r/12}`$. An unambiguous decision graph has cut rank at most its width, by retaining one decision and counting accepting paths. Hence **every** polynomial-width collection must mark all $h$ whole copies exceptional. This witnesses $`\nu=\Theta(\log^2 n)`$ at the best polynomial width. The exponential dependence in the former bound therefore gives no polynomial guarantee, whereas (1) does.

Pin copies internally and take $M$ between them to recover the full-rank chain of repeated, independently varying scales from the first paragraph. The proof above also covers stretches crossing those boundaries and all extra internal mixes on the same tree. It does not give a polynomial guarantee for the $r$-copy test of `cr-switch` at size $`\Theta(r^2)`$.

## Checks

[Python](transfer.py) tests the gap rule against exact disjoint packing for all 1,099 collections of nonsingleton intervals through five sites. It compares matrix reassembly against the original contraction for 2,728 switch and data words with 42,784 endpoint estimates including 16,616 forced conflicts. It uses the larger diagonal product directly in place of constructing a graph. [Lean](Transfer.lean) checks the factor-two inequality, the resulting finite-sum comparison and distribution at a binary boundary. The three axiom reports at trust zero list `propext`, `Classical.choice` and `Quot.sound`. The graph implementation, the size proof and the transfer of the pinned result are hand arguments.

```sh
python3 -B "$T/transfer.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Transfer.lean")
node graph/github_math.cjs "$T/transfer.md"
```
