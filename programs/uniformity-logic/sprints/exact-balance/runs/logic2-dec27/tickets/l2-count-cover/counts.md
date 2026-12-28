# Counting the marks directly and by regions

COUNT · [plain proof](plain.md) · [finite enumeration](cover.py) · [overlap lemma](Overlap.lean)

I predicted that a unique cover of three sources with spare edges could require three exits. Formula (3) and the [prism family](plain.md#why-two-exits-do-not-suffice-for-this-construction) give this obstruction already with two sources. The useful replacement is to keep the third exit, allow an unrestricted exterior and count by overlap components. A second witness creates a different problem, even on a tree.

## A wrong middle at six vertices

Giving each selected win one term for each covering witness replaces $`z^b`$ by

```math
 z^{b-d}(2z-1)^d
```

after the shift in (1), when $b$ marks succeed and $d$ have two witnesses. At order six, a mark with two witnesses uses every vertex. The graph consists of a three-edge path from that mark to its only third-layer point, two more edges from this point to the witnesses and optionally the edge between them. The distance layers preclude every other edge. In each graph the successful marks are the original mark and the two witnesses. Only the original mark has two choices. The two witnesses can be exchanged, and fixing them forces all other vertices. Thus each shape has $`6!/2=360`$ labellings. Their true middle contribution per graph is one and their wrongly weighted contribution is two. All other graphs give no change. The full middle discrepancy is therefore 720 without any assumption about cancellation across other graphs.

## All labelled hosts through eight

[The finite check](cover.py) compares two ways to compute every coefficient, including zero successes. It uses the pinned [class generator](https://github.com/amcnamara/research-complexity/blob/6dd47c3bc254381194bdb59dbec3e65746489e21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-six/coefficients.py), which verifies its own imports, including [LOCAL's vote test](https://github.com/amcnamara/research-complexity/blob/d95a128cded307ea514d76882476d589064c1058/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/controls.py). Class weights count insertion of the largest label with every possible neighbour set. Its deletion gives the unique predecessor. The direct pass evaluates the exact vote and witness multiplicity on the host classes. The assembly pass uses only connected inner classes and singletons, with the following operations.

* Enumerate ordered end assignments, equality of the remote vertices and every coarsening to remote part identities. Attach formal vertices. Count subsets with full coverage and one overlap component, including different selections yielding the same region. This substitutes a finite enumeration for the large layer table.
* For the matching sum keep the equalities within each port and sum over the rest of the data already verified internally. Enumerate the bijections matching both equalities. Sorting port lists merges equivalent states while leaving positions distinct. The memoized recurrence iterates target vertices and their remaining port positions. It yields 3,171 stored matching states and uses 56 aggregated inner terms at cutoff eight. A separate check on two ports of size three with distinct ends on both sides counts all six bijections.
* Sum multisets of inner terms, dividing by the multiplicity factorials that remain from the quotient multinomial and $m!$ in (5). Verify the coefficients of $`A_n`$ against the direct binomial sums, then check the signed shift to $`P_n`$ at every exponent.

| Order | Graphs | True middle | Unit weight per covering witness |
|---:|---:|---:|---:|
| 2 | 2 | 0 | 0 |
| 4 | 64 | 0 | 0 |
| 6 | 12,068 | 720 | 1,440 |
| 8 | 5,651,384 | 660,240 | 1,295,280 |

At order eight the lists in increasing exponent order are

```math
 \begin{aligned}
 ([t^j]A_8)_{j=0}^8={}&(5651384,10022880,14652960,14333760,\\[0pt]
                      &9757440,4344480,1159200,141120,2520),\\[0pt]
 ([z^j]P_8)_{j=0}^8={}&(2381264,423360,1246560,362880,\\[0pt]
                      &660240,211680,241920,120960,2520).
 \end{aligned}
```

The same script reproduces 12 versus 0 successes on [LOCAL's two order-18 controls](https://github.com/amcnamara/research-complexity/blob/d95a128cded307ea514d76882476d589064c1058/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/controls.md#paired-graphs). No winning mark there has a double witness. The direct and assembly passes share the generator and part of the vote code. The agreement is an author check.

## Formal scope

[Overlap.lean](Overlap.lean) represents a graph by an edge list with one orientation per edge. `CoverCut.charges` proves the three inequalities (4) by induction over all edges, with all sixteen endpoint membership patterns at one edge. `CoverCut.overlap` proves the bound of two from cuts at most three, positive internal cuts and the separation consequence of the terminal property. That consequence states that a cut of size three with terminals on opposite sides of an internal split requires at least two internal edges across the split. The positive internal cuts follow in the application from connectedness and proper overlap. The terminal paths, region construction, component verification, enumeration and runtime are hand arguments. Both declarations under Lean 4.19.0 with `Std` use `propext`, `Classical.choice` and `Quot.sound`.

```sh
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-cover
python3 -B "$d/cover.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 --stdin) < "$d/Overlap.lean"
```
