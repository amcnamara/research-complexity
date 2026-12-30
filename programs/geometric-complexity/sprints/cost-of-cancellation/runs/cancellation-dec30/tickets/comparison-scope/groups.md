# When keeping tied terminal choices costs quadratically many vertices

**Candidate comparison.** On a directed graph with $`k=2m`$ terminals in pairs, all at fixed cost $`1/2`$, the full set of minimum cut **values** needs only the $`k`$ labeled vertices. Keeping the sets of terminals deleted by optimal cuts needs $`m^2+m`$ vertices. This holds against arbitrary directed output graphs with the same labels and costs and unit-cost nonterminals.

Use [Capello, Theorem 12](https://hexagonmath.org/pdf/2612.09890v1#page=10) as the source of the graph and the unweighted lower bound. The question here is what happens under a fixed discount and when preserving terminal choices as well as values. The next calculation gives the exact answer on a larger family. It makes no claim of priority.

## Fixed prices, all requests

Partition the terminal labels $`Y`$ into groups $`U_i`$ of at least two labels each. Write $`k=|Y|`$. Choose any loopless directed relation $`E`$ on the groups. For each $`(i,j)\in E`$ introduce a private nonterminal $`c_{ij}`$, with arcs into it from all of $`U_i`$ and out of it to all of $`U_j`$. These are the only arcs. Fix a cost $`0\lt w_y\le1`$ at each terminal, pay one per nonterminal and write $`w_i^*=\sum_{y\in U_i}w_y`$.

An output must be one finite digraph chosen after the graph and prices and before **all** ordered subset requests $`A,B\subseteq Y`$, allowing overlaps. Paths from surviving sources to surviving targets are forbidden, including zero steps. All vertices can be deleted. A trace is the intersection of a deletion set with $`Y`$. Equal trace families mean equality of sets, with neither names of nonterminals nor multiplicities required.

The exact minimum vertex counts are

```math
\begin{aligned}
V_{\mathrm{value}}&=k+\#\{(i,j)\in E:\min(w_i^*,w_j^*)\gt1\},\\[0pt]
V_{\mathrm{trace}}&=k+\#\{(i,j)\in E:\min(w_i^*,w_j^*)\ge1\}.
\end{aligned}
```

The second cost includes preserving values. In particular the complete off-diagonal relation and uniform half prices on pairs give the opening example. At unit prices both formulas specialize on that relation to the count in Capello. If the graph must preserve **unit** values too, the cheaper half-price output need not be admissible. This distinction agrees with the [discount formula](controls.md#consequence-for-tied-terminal-choices).

## Upper bounds

Shortcut each center omitted by the corresponding formula by putting in all arcs from its source group to its target group. For any deletion of retained vertices, terminal reachability agrees by replacing each shortcut with its two arcs and conversely. In the original graph, replace a deleted omitted center by deleting its cheaper endpoint group. This blocks every passage through that center and never increases cost, even if some of the group has already been deleted. In the trace version the change would **strictly** decrease cost. So no original optimum uses an omitted center in that version, and the remaining optimal cuts agree exactly. The two upper bounds follow. This charges vertices only. Shortcuts can use many arcs.

## Lower bounds

Call a group active if its total exceeds one for the value problem, or is at least one for the trace problem. Use four tests on the same proposed output.

**1. Recover direct paths.** Force deletion of a label set $`F`$ by adjoining it to both sides of a request disjoint from it. Subtract its known cost, and remove it from the reported traces if applicable. We have the requested guarantees on the remaining graph. This is the weighted instance of [Capello, (7.1)](https://hexagonmath.org/pdf/2612.09890v1#page=9). Between two distinct labels, delete all other labels. The remaining cut value is positive exactly when a path exists without an internal terminal, called a direct path here. Positivity of all costs is used. Thus the output has direct paths for every ordered pair across a relation arc and none between distinct members of the same group.

**2. Force an internal vertex.** For an arc $`(i,j)`$ of active groups, keep only the labels in these groups by forced deletions. The residual request $`U_i`$ to $`U_j`$ has value one. In the input one can delete $`c_{ij}`$ and a cheaper cut could neither delete a center nor exhaust either group. For values alone each group costs strictly more than one. In the output no terminal-only cut of cost one can work, by the direct paths. For traces, even at equality the original optimum with empty residual trace must be represented. Either way the output has a singleton nonterminal cut. Consequently the set $`P_{ij}`$ of nonterminals common to **every** direct path from $`U_i`$ to $`U_j`$ in the original output graph is nonempty. Such paths never used the predeleted terminals.

**3. Exclude a common source or target.** Suppose $`P_{ij}`$ and $`P_{i\ell}`$ share a vertex for distinct targets. Keep only the three groups. The vertex alone cuts $`U_i`$ from $`U_j\cup U_\ell`$, since any surviving path would have a direct passage from its last source label before its first target label. In the input a deletion costing at most one cannot block both distinct centers without deleting terminals. In the value case it cannot exhaust an active group either, and so the value exceeds one. In the trace case the value is at least one, with no cost-one cut having empty residual trace. Both cases contradict the output singleton. Reverse the directions for a common target. This test is essential. Identifying two centers with a common source can pass the individual pair tests.

**4. Exclude the other collisions.** If $`P_{ij}`$ and $`P_{j\ell}`$ share $`p`$, splice a direct path out of $`U_j`$ up to $`p`$ to a direct path into $`U_j`$ after $`p`$. Take distinct labels in $`U_j`$ as endpoints. Erasing cycles yields a forbidden direct path, even for $`\ell=i`$. This is the last test in Capello's proof.

It remains to handle four distinct indices. Suppose $`p\in P_{ij}\cap P_{r\ell}`$. Concatenate any prefix to $`p`$ of a direct $`i`$ to $`j`$ path with any suffix from $`p`$ of a direct $`r`$ to $`\ell`$ path. Here indices abbreviate groups. Erasing cycles gives a direct $`i`$ to $`\ell`$ path. Test 1 forces $`(i,\ell)\in E`$. Choose $`q\in P_{i\ell}`$ by test 2. Every such concatenation contains $`q`$, because erasing cycles cannot introduce it. Therefore **all** the first prefixes contain $`q`$ or **all** the second suffixes contain $`q`$. Otherwise concatenate two avoiding it. This puts $`q`$ in $`P_{ij}`$ or $`P_{r\ell}`$, contradicting test 3 in either case.

All required sets $`P_{ij}`$ are pairwise disjoint. Counting one vertex from each proves the lower bounds. In particular the proof does not need a four-group request of value four. Four vertex-disjoint paths can cost only two to block at half prices, so the unit-cost rectangle count would lose precisely the needed conclusion.

## Attribution and limits

[He, Li and Wahlström, Lemma 21](https://arxiv.org/pdf/2011.13485v2#page=9) and [Capello, Proposition 11 and Theorem 12](https://hexagonmath.org/pdf/2612.09890v1#page=9) precede the private centers, rectangle and diagonal arguments. [Boneh and Krauthgamer, v1, Theorem 1.1](https://arxiv.org/pdf/2207.01459v1#page=3) already give a deterministic polynomial-time $`O(k^2)`$ **edge** bound for unit vertex cuts on quasi-bipartite digraphs. The input above has this structure. The narrow difference here is the fixed-cost boundary at one, the three-group tests with the four-index splice, and the two exact counts. The proof is self-contained. The counts follow directly from the four tests and the two shortcuts.

Taking the minimum over redesigned graphs is important. On a path, losing one witness under a particular shortcut would leave open a different representation preserving all ties. Here the lower bound already allows a new graph. It does require all ordered subset requests, the prescribed terminal prices and unit nonterminal costs. It says nothing about the cost of a single scalar circuit, arbitrary weighted auxiliary vertices, edge multicut or the correlation family. The first missing implication for a scalar lower bound would be an obligation to preserve these terminal traces in this output model.

## Finite checks

Run `python3 -B programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/comparison-scope/groups.py` from the repository root. [The script](groups.py) imports [the reachability check](ties.py). For two paired groups it checks all four relations, 25 price vectors in quarters and all 256 ordered subset requests. The values-only shortcut changes 184 trace comparisons out of 25,600. For three paired groups the 64 relations, three price patterns and twelve forced pair or triple requests give 2,304 more tests. The prescribed trace shortcut preserves even the actual optima in these tests. On four paired groups at half prices, the direct, pair and triple tests together detect all 66 ways of identifying just two centers of the complete example. These are finite checks. The argument against arbitrary outputs is the proof above and has no independent verdict.

[Lean 4.19.0](Splice.lean) checks `GroupCuts.split` and `GroupCuts.count`. Take `I` to be the active groups, `V` the output nonterminals, `E` the active relation arcs and `R` the families of internal vertex sets of direct paths with distinct terminal endpoints. The formal count assumes the following consequences of the tests above. Each arc has a path, every nonempty family has a common vertex, shared vertices obey the same-source and same-target exclusions, and the diagonal obstruction holds. When the outside groups differ, splicing paths through a common vertex gives a direct path whose interior is contained in the union. Under these premises Lean proves the last collision exclusion and the injection bound. The graph interpretation, pricing tests and upper bound remain on paper. Both `#print axioms` results are `propext`, `Classical.choice` and `Quot.sound`.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/comparison-scope
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j 1 --trust=0 -DwarningAsError=true "../$d/Splice.lean")
```
