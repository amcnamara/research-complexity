# Which pairs can share positive signals?

**Candidate for [reuse](../../../../../../OBLIGATIONS.md).** For every bipartite graph, one positive vector of joint size at most $nB$ works with the actual guard on every tested pair, for every pinning. Every graph with at most five edges also has a polynomial bound. Six pairs on four new bits already capture unrestricted last-NOT deletion.

## Bound for the assigned test

Write $`f(x)=H(x,\neg G(x))`$, $`A(x)=H(x,0)`$, $`D(x)=H(x,1)`$ and $`W=\{x:A(x)=0,\ D(x)=1\}`$. Both $H$ and $G$ are positive, and $f$ is increasing on the entire cube. Count all $B$ binary gates jointly, including those of the guard. Charge one additional unary NOT. Use exact nonuniform DAGs with free constants, inputs, wires and unrestricted fan-out. Let $h$ count the binary gates of the continuation $H$.

On a bipartition $U,V$ of the active coordinates take

```math
T_i(x)=A(x\cup\{i\})\quad(i\in U),\qquad
T_j(x)=D(x\setminus\{j\})\quad(j\in V).
```

For a pair $e$ replace its two input bits by the indicators of the zero positions of $T(x)$ there. At any $`x\in W`$, at most one bit is inserted and at most one deleted. The union and intersection of the resulting word with $x$ are still in $W$. Since $`G=\neg f`$ on $W$, comparable pivots agree on $G$, and positivity sandwiches the image between two equal guard values. [Proof and cost](colors.md) give at most $`mh\le nB\le (n+B)^2/4`$ gates for $m$ active positions. All edge tests read the same outputs.

## Beyond a bipartition

* [General graph criterion](criterion.md). Give each signed edge with a one- or two-vertex outside label an endpoint. A specified conflict at a shared endpoint is forbidden. A valid assignment yields (5) at cost (6), polynomial even for growing graphs. Failure yields (7), a transfer from any last-NOT source if isolated data and marker positions are allowed. These are constructive implications. They make no assumption about the truth of general polynomial deletion.
* [Graphs without a four-cycle](walks.md). The criterion passes exactly when each component is bipartite or has at most one cycle. The proof forces a direction around an odd cycle and follows a walk through a second cycle.
* [First failure by edge count](boundary.md). Let $P$ be the least positive size for $f$ on $W$. For all six pairs of four fresh bits use one new guard and one total increasing answer on $`n+4`$ bits with at most $`2B+14`$ binary gates and one NOT. If $`Q_6`$ is the minimum joint size for those tests, then

```math
Q_6\le P\le 4Q_6+19,\qquad P\le S_0(f)\le P+h .
```

Deleting any one tested pair permits a direct construction of size at most $`4(4h'+3)`$ for **every** source with continuation size $`h'`$ on that graph. Six is minimal for failure of this graph criterion. These results leave open whether all tested graphs admit polynomial size.

**First missing implication.** Even on a three-vertex path, the vector above can change the guard if all positions are updated at once. See [the explicit control](colors.md#limits). Proving a polynomial vector bound on the complete four-vertex graph for the threshold construction (11), or forcing superpolynomial size there under arbitrary vector redesign, would address the full last-NOT question. No such bound or separation is inferred from bipartiteness.

## Verification and replay

Run from the repository root with Python 3 and the pinned Lean 4.19.0.

```sh
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-bipartite
python3 -B "$d/check.py"
(
  cd lean || exit 1
  for file in Pairs Markers Six
  do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$file.lean" || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
```

[The finite checks](check.py) use truth tables for every monotone $`A\le D`$ and every positive guard yielding an increasing total bit. A bit in a guard column indexes the same truth table at every pinning. The tests check positivity of each vector, the two pivotal bounds on the image and actual guard agreement. They use explicit paths, triangles, a four-cycle, a triangle with a branch and books, with both direct and general constructions. The comparison count includes repeated cases across constructions.

| Raw bits | Cofactor pairs | Compatible triples | Pivot and pair comparisons |
|---|---:|---:|---:|
| $2$ | 20 | 102 | 212 |
| $3$ | 168 | 2,288 | 67,264 |
| $4$ | 7,581 | 571,684 | 86,226,080 |

Further checks verify the assignments on paths, cycles and books through twelve active vertices, cover all 63 proper labeled subgraphs of the complete four-vertex graph by its six omissions, and check 96 source states in (11). Among the 4,096 possible off-diagonal tables in (13), 256 meet the low-pivot constraints and 729 meet the necessary high-pivot constraints. None meet both. The enumeration tests projected values without assuming every table is realized by a circuit.

* [Pairs.lean](Pairs.lean) checks the bipartite proof, the small-label lemma and the implication from a signed assignment to positivity and agreement of (5). Bits are propositions. The two signed relations specify winning endpoints, with the owner written first. Disjoint simultaneous wins of the forbidden kind are excluded by the `Plan.safe` hypothesis.
* [Markers.lean](Markers.lean) checks the ordered sites, pivotal tags, forced signals and reverse extraction at a fixed original data pivot. Its graph takes nonempty edges and allowed labels disjoint from their own edge. For two-element edges the touch condition at a shared vertex is exactly the stated conflict condition. Allowing several winning endpoints per request is equivalent to choosing one since dropping choices preserves safety. This translation between the two formal interfaces is by hand.
* [Six.lean](Six.lean) checks the total identity, monotonicity of the new answer given increasing $A$ and $f$, the pivotal set, positivity of the projection and extraction from all six tests. The guard in the formalization is a single bit at the fixed original word, with the tag contribution evaluated at each tested tag.

All three files passed. The axiom reports for `colorsMono`, `signalsMono`, `ordered`, both `positive` lemmas and `SixPairs.pivots` are empty. The other printed reports use only `propext`, `Classical.choice` and `Quot.sound`. The DAG realizations, gate counts, broadcast upper bounds, graph classification and direct book formula are hand arguments. These checks are by the author. Independent review remains open.

## Earlier results and attribution

The [earlier local test](https://github.com/amcnamara/research-complexity/blob/3fbb560106a30db5990720d68f526938f4c76ab6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-shared-wire/squares.md#the-local-test) already excludes both marked triples when the directions on a tested edge are opposite. The bipartite construction is a direct application to selected edges, with a joint price. The [previous single-guard transfer](https://github.com/amcnamara/research-complexity/blob/82b470f13ff888e15c822ac121649225d9c97688/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-directions/guard.md) used ten pairs, fourteen new inputs, $`2B+36`$ binary gates and an extraction costing $`9Q_{10}+9`$. Its omission control was on prescribed squares. Here the general criterion and the four-tag construction address arbitrary pins. The [earlier deletion test](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/restriction.md) instead limits the local witnesses of a branch.

* [Dunne, Theorems 3.3–3.4](https://assets.cambridge.org/97805214/08264/excerpt/9780521408264_excerpt.pdf#page=10) and [Jukna, Lemma 1](https://web.vu.lt/mif/s.jukna/boolean/ceilings.html) concern replacement of a complemented raw input across networks for a fixed function. Here the required values are joint images of pairs for a supplied internal guard. The thesis proof cited by Jukna was not independently checked.
* The pseudoforest orientation fact is classical. See [Blumenstock and Fischer, v4, Appendix C, Theorem 18](https://arxiv.org/pdf/1811.06803v4#page=22) at $k=1$. The signal (4) uses such an orientation. The [conference version](https://doi.org/10.1007/978-3-030-38919-2_5) was indexed separately. The theorem numbering here refers to the preprint.
* [Kardeş, v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) cover weight bands and fixed savings from the logarithmic budget. A tag weight in (11) leaves every original data word available. The [Cslib Frontier attachment transfer](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.lean#L18-L29) allows a nonmonotone attached function. Here the new answer is increasing. The external Lean source was inspected without rebuilding.

**Priority is open.** Searches covered the program and shared indexes, academic graph and public sources under monotone guard restriction, pseudo-complements, simultaneous pairs, negation elimination and pseudoforest orientation. Local vector coverage varied. The discovery data include partial S2AG CS v2 dated 10 November 2026 with citing years from 2020 and abstracts from 2018, Crossref to arXiv through July 2026 and arXiv metadata through 25 December 2026. Both citation directions returned no local edges for [Dunne's chapter](https://doi.org/10.1017/CBO9780511526633.003) or the orientation preprint. The orientation conference DOI had thirteen incoming and no outgoing local edges. This coverage and selected primary texts cannot rule out prior formulations.
