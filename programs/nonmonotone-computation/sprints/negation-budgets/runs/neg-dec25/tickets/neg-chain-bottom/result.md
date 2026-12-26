# Where the nullity bound stops

**Decision for middle.** Take all ordinary bipartite graphs of side $`n\ge 1`$ with graphic nullity at most a nonnegative integer $D$. Count binary AND and OR gates in a deterministic nonuniform DAG with constants, arbitrary depth and sharing, one output and no negation. The [upper bound](bottom.md) gives a fixed polynomial exponent for every $`D=O(\log n)`$. It settles the question at $`D=\lfloor\log_2 n\rfloor`$. The single gate graph may output either value outside the interval.

For either perfect matching or the predicate that every component has even order, let $`s(n,D)`$ be the least gate count on that interval. **Using the external subcubic separation below**, the full dependence up to constants in the exponent is

```math
\log_2(s(n,D)+2)=\Theta\!\left(\log_2(n+1)+\min(D,n)\right).
```

In particular, even a subsequence with unbounded $`D/\log n`$ prevents one polynomial bound over all lengths. This argument treats initial intervals. The polynomial bound for a logarithmic number of ranks starting at an arbitrary rank remains open here.

## Comparison of bounds

The new upper bound gives the stated logarithm for $`D\le n`$. For larger caps test all Hall inequalities by OR into the columns followed by a threshold for each of the $`2^n`$ row subsets. For even components, require a crossing edge for every odd subset of the $2n$ vertices. An odd union of components exists exactly when some component is odd. These tests cost $`2^{O(n)}`$ including the gates within each test. The thresholds can count prefix cardinalities by maintaining whether at least $i$ ones have occurred, using one AND and one OR per update.

One may also ask for a total monotone answer forced to one above the cap. OR the upper bound with $`[d(G)\ge D+1]`$. In a fixed edge order mark a present edge when an earlier path connects its ends. The count of marks is $`d(G)`$ since each other present edge reduces the number of components by one. Transitive closure per prefix and a threshold take $`O(n^5)`$ gates in total. Thus the extension has the same order of upper bound. All inequalities for the promise apply to it as well.

For the lower bound every one of the $`n^2`$ inputs matters. Compare a permutation containing that edge with its deletion. Both graphs have nullity zero and the answers differ for each predicate. A circuit with $s$ binary gates can read at most $`2s+1`$ different variables, including a possible direct output. This gives the logarithmic term.

Set $`r=\min(n,\lfloor D/3\rfloor)`$. The precise external input is [Cslib Frontier, § LowerBound, exists_hard_graph](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L67-L81), with [definitions of size and surplus](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Definitions.lean#L50-L116). For all sufficiently large $r$ it supplies a degree-at-most-three host of side $r$ requiring $`2^{\Omega(r)}`$ monotone nodes to accept perfect matchings and reject subgraphs with a closed cut having one more right vertex than left on one side. That side has odd order and is a union of components. It rules out both predicates. A permutation satisfies both.

Restrict the first $r$ pairs to the host and pad by $`n-r`$ isolated matching edges. Every assignment is under the cap because the host contributes at most $3r$ edges and padding adds no nullity. Share the constants and use one input node for each host edge. The resulting separator has at most $`s+3r+2`$ nodes in the external model, which allows arbitrary fan-in. For large $r$, subtracting the linear overhead still leaves $`2^{\Omega(r)}`$ gates. Bounded $r$ is covered by the first lower bound. Taking the maximum gives the displayed order.

This specializes the [earlier interval projection](https://github.com/amcnamara/research-complexity/blob/e88fa28ab5b55ae32027882a0e62939eab948256/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-045058-alignment.md#a-lower-bound-throughout-the-board) to the bottom, where disjoint padding also preserves component parity. The [HOST dependency build](https://github.com/amcnamara/research-complexity/blob/ffae9cd401d69024dd71ee27d32d163ac8db9d04/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md) is separate. I checked the cited source statements and use that external separation only for the lower bound. I did not rebuild that library. No randomness or positive NOT budget is required for this comparison.

## What was tested

From the repository root, using the pinned Lean 4.19.0 toolchain in `lean`, run

```sh
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-bottom
(cd lean && lean "../$d/Isolation.lean")
python3 -B "$d/controls.py"
```

[Isolation.lean](Isolation.lean) treats arbitrary scopes of distinct Boolean variables with exactly-one or prescribed parity. `second` proves that a supported check containing one free position contains another. `rigid` follows this implication along chains and excludes all free positions under the isolation hypothesis. `witness` extracts a single assignment satisfying the vertex checks and respecting the base permissions. Each reports `propext`, `Classical.choice` and `Quot.sound`. The finite unrolling, graph decomposition, existence of the list, size estimates and lower bound are hand arguments. No end-to-end formal circuit theorem or independent verdict is claimed.

[controls.py](controls.py) builds literal binary AND/OR gate lists and replays them against direct packed gate evaluation. The controls use short fixed lists of masks and check the coverage argument separately. They do not materialize the asymptotic list of tables. Labels use permutation containment and connected component mergers. Both outputs accepted every yes graph even above the cap and matched the label under the cap on the following tests.

| Side | Graphs tested | At or below the cap | Matching gates | Even-component gates |
|---|---:|---:|---:|---:|
| 1 | 2 | 2 | 864 | 1,060 |
| 2 | 16 | 16 | 9,920 | 12,720 |
| 3 | 512 | 460 | 47,084 | 60,944 |
| 4 | 65,536 | 48,599 | 145,476 | 188,932 |
| 16, restricted | 8,192 | 8,192 | 674,292 | 940,152 |

At side 16 take $`K_{3,2}`$ and $`K_{2,3}`$ and one possible bridge from the larger left block to the larger right block. The 13 edges vary independently. Replace one edge by an 11-edge path, controlling only the first edge by its bit. Append a 12-vertex tail at a different row. The tail pairs off forcibly in any perfect matching. On the long path a matching uses both outside incidences or neither, and both patterns extend whenever the original corresponding choice is available. Component orders change by even amounts, with the same connections between old vertices as before. Both modifications preserve nullity, at most four, and justify using the side-five truth labels. The circuit uses the 35 available positions, including constant ones. Other edge variables can be omitted since their values are fixed to zero in this restriction.

The base guard alone accepted one false matching input and 49 false even-component inputs. A mask of the first 12 variable edges leaves all these errors. A singleton on the first edge of the long path clears the matching error and leaves 21 parity errors. Adding a second mask containing the next internal edge and one edge on another path clears the rest. This tests overlap with an already fixed class.

The same script checks the fresh-table probability recurrence in exact rational arithmetic on 2,716 class-size profiles, including every integer partition through total size 20 and two uneven larger cases. For class sizes $`a_i`$ summing to $m$, at the prescribed scale the probability that class $i$ supplies the unique hit is $`a_i p(1-p)^{m-1}`$. Multiply by the success probability on the other classes and sum over $i$. Every profile with $t$ classes reached at least $`4^{-t}`$.

## Prior comparison and next decision

* [Clementi, Monti and Silvestri, Theorem 3.1, proof](https://arxiv.org/pdf/cs/0107011#page=8) uses dyadic sampling to isolate a single member of a set in a selective family. See also the [journal record](https://doi.org/10.1016/S0304-3975(02)00851-4). Here a hit removes an entire equivalence class in the proof. Decreasing sizes let one list all scale schedules at cost $`2^{O(k)}\mathrm{poly}(n)`$ even for arbitrarily different class sizes.
* [Bessière et al., §4](https://arxiv.org/pdf/0905.3757#page=4) supply the propagation comparison. [Cavalar et al., Theorem 1](https://arxiv.org/pdf/2507.16105v2#page=1) concerns unrestricted matching. The [earlier sparse Hall test](https://github.com/amcnamara/research-complexity/blob/e88fa28ab5b55ae32027882a0e62939eab948256/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-045058-alignment.md#sparse-inputs) guesses a row subset on the vertices outside isolated pairs. That number may be linear even at nullity one. The [adjacent-nullity construction](https://github.com/amcnamara/research-complexity/blob/380d9dd23831da0885f05810c0ef2e15ead7b0f2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-nullity/nullity.md) pays for each possible location of a deletion per added level. The present circuit guesses parities of a common witness and avoids naming the branching vertices.
* Shared-index searches covered positive forest propagation, feedback edges, matching, graphic nullity and selective families. The academic snapshot reports S2AG CS v2 dated 2026-11-10 with limited citation coverage, Crossref to arXiv through 2026-07 and arXiv metadata through 2026-12-25. I sampled references and citations for the preprints and available DOI records, including [the matching publication](https://doi.org/10.1145/3798129.3800824). The propagation and selector preprints had no indexed outgoing S2AG references. I used the preprint statements for those comparisons. Edition coverage is incomplete and priority remains open.

For review, try to falsify the passage from a schedule chosen for the base domains to **all** of its parity words. The isolation order must work without seeing any word. For a higher starting rank the current proof loses its count of free classes. An extension would need a positive way to control the free classes or equivalent choices by the width alone.
