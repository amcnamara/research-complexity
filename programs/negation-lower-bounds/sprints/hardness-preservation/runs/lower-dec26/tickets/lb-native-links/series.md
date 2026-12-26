# Unbounded length at every sublinear price with slack

The [parity example](limits.md#if-the-price-cannot-read-the-active-word) can use a quadratic number of independent flags. In particular the proposed ceiling with arbitrary slack fails **unconditionally** at every fixed $`0\lt A\lt1`$, even for every fixed $`J\ge1`$, one component and one fixed projection. We give a price of $`\Omega(N)`$ below which the two directed gaps are exponentially small in graph order. This result uses only a size bound on the set of input wires reaching the output. It has no consequence against all polynomial prices.

## Extending one host edge

Use the same layered host with $`t=\lfloor v/100\rfloor`$, $`h=2t-1`$, and $`m=6t-6`$ old edges, counting internal self-pairs. Let $`p=\lfloor v/10\rfloor`$. For every edge from row $i$ to column $j$, introduce $`p-1`$ private row-column pairs, in order. Use $p$ forward edges from row $i$ to the first new column, then from each new row to the next column, ending at column $j$. Also use $`p-1`$ edges within the private pairs. Every one of these is its own flag. The maximum degree stays three and the new side is
```math
h'=h+(p-1)m .
```
In any perfect matching either all $p$ forward edges are used or all $`p-1`$ private edges are used. This follows by induction along the path, according as its first column is taken from the old row or from its own pair. Contracting these choices gives a perfect matching of the old host. Conversely any old matching lifts uniquely to these choices. Every old edge is used in some perfect matching and avoided in another. Indeed an arc can be required or avoided by the path, and an internal self-pair is used exactly when the path misses its vertex. Thus every new edge occurs in a perfect matching. Its removal from that matching proves essentiality on the full cube.

## Fitting the longer host at native order

Use one independent part for each **old row**, with a vertex for each of its incident old edges. Join vertices in different parts exactly for distinct old columns. Add a clique of $`k-h`$ fillers, $`k=\lceil v/2\rceil`$. Isolate unused vertices. We need $`m+k-h\le v`$ vertices before isolates. For a row vertex choosing old edge $e$, require on its edges to distinct fillers

* the $p$ forward flags of $e$,
* all $`p-1`$ private flags of every other edge in this row.

This takes at most $`3p-2\le k-h`$ positions per vertex. Set its remaining filler edges high. The same fillers serve every vertex, using different graph edge coordinates. A threshold clique must include every filler and exactly one vertex from each row. Distinct columns give exactly an old matching and the filler edges impose precisely its lift. This proves the positive projection for every input. Only the private flags can need repetition. In fact the old minimum row degree is two, so no private flag goes unused. The $`(2p-1)m`$ independent flags are priced inside the actual $`N=\binom v2`$ coordinates.

## The laws and the directed gaps

Draw $`u_1,\ldots,u_t`$ uniformly subject to even parity on the yes side and odd parity on the no side. Start with all flags high. In each **disallowed arc** of the old switch law, erase one uniformly random forward flag, independently. No private flag or old self-pair path is damaged. A lifted matching exists exactly for a permitted path, hence exactly on the even side. There are $`2t-2`$ disallowed arcs for either sign, so the two laws have the **same** active weight
```math
(2p-1)m-(2t-2),
```
exceeding $`h'`$ by $`pm-(2t-2)-h=\Theta(N)`$. This slack is on the active input. Native multiplicities or pinned edges play no role in it.

Fix any single-output DAG with $s$ binary gates. As in [the first example](limits.md), its output uses at most $`s+1`$ native coordinates. First sample a prospective erasure location independently for **each** old arc, whether prohibited or permitted. Only expose a zero there if the arc is disallowed. For step $i$ let $`r_i`$ be the number of distinct forward flags in its arcs observed by the DAG. The probability of observing any prospective erasure at this step is at most $`\min(1,r_i/p)`$. The events across steps are independent and depend only on the sampled locations.

Condition on all locations. If one step has no observed prospective erasure, flipping just its choice bit swaps parity while preserving all observations. Hence the two acceptance probabilities agree conditionally. On the remaining event bound the absolute difference by one. Both directed gaps are therefore at most
```math
\prod_{i=1}^t\min(1,r_i/p)\ \le\ \left(\frac{s+1}{pt}\right)^t . \qquad (9)
```
For $`s+1\le pt/2`$ this is at most $`2^{-t}`$. Thus even with $`s=\lfloor N^A\rfloor`$ for any fixed $`0\lt A\lt1`$, both gaps are at most $`N^{-J}`$ eventually for any fixed $`J\gt0`$. Repeat this same pair at every position. One index suffices, and the two laws at the ends of each intervening link are exactly the needed marginals. There is no increasing coupling requirement there. An increasing coupling would exclude this example since the weights are equal and the signs differ.

At large prices a circuit can notice more than a bounded fraction of all prospective locations. In particular this is **not** an example of expensive positive simulation on one weight layer. At known active weight $w$ one can replace each negative literal by the positive threshold for $w$ other ones, and then use both polarities of the ordinary matching circuit. The cost is polynomial.
