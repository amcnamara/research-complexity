# A prescribed source can reverse the exterior answers

## Statement

Take the [fixed window model](cylinder.md#fixed-inputs-and-cuts) with total weights $`[P,U]`$, $`d=U-P+1\le\lfloor\log^2 n\rfloor`$, and the [direct and plain nested layouts](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/graphs.md#statement-and-scales) with uniform extreme branch pins in either orientation. Suppose a polynomial signed circuit of size $s$ on the window has any polynomial run count $`M\ge2`$. There is another one at **that same count** with the following properties.

* Every direct or nested mixed singleton, at every legal filling, retains both labels at every address. A mixed singleton fixes the pins and graph weight and leaves all data graphs of that weight. The exterior here excludes cones from these placements even after arbitrary data relabelings.
* At every total weight there are an exterior yes and no on the same branch inputs, graph weight and ignored word. Every tested first cut is one on both and every last cut is zero on both. This persists for arbitrary graph vertex permutations, permutations within the two branches, branch exchange and any ignored fillings keeping the images in the window. Branch exchange uses the two identical copies.
* Even **all** suffix cuts after all these operations fail under positive combination. This statement allows additional observations identical on the pair, including the original weight, branch inputs and ignored bits.

Thus the failure concerns what can be extracted after fixing a representation. It survives **any** supplied feasible $`M\ge2`$ at this scale. [The earlier restricted masks](https://github.com/amcnamara/research-complexity/blob/b4934a433432cde99c8dd5f58a340c9c13df6227/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-cones/cuts.md#a-source-whose-cones-miss-every-mixed-graph-layer) used a specified interior schedule, with a reverse order on mixed native inputs. Here the reverse order is outside the placements and persists across different choices of total layer.

## Two orbits

Choose one branch with a single one and the other with a single zero, in either orientation. They are opposed. Neither branch is full or empty, making each word incomparable with all the placed centers. Write $`W=\binom B2`$. Use a clique of size $B$ with all remaining vertices isolated as the yes graph. For the no graph use a spanning bipartite graph of weight $W$ without isolates. A spanning tree in the complete balanced bipartite graph can be augmented to $W$ edges for large $v$, and $`B\gt2`$. Use common ignored bits to reach any required central weight.

We need the same ranks throughout the two orbits. Write $w$ for the entire input. Fix one orientation with low block $x$ and high block $y$ of length $b_y$. An overline on a block means all positions outside it. Use the down-set
```math
D_*=[|x|\le1]\land[|G|\le W]\land
[|w_{\overline y}|\le U-b_y+1]\land[\text{some graph vertex is isolated}]
```
and the up-set
```math
V_*=[|y|\ge b_y-1]\land[|w_{\overline x}|\ge P-1]\land
[|w_{\overline G}|\ge P-W]\land[\text{every graph vertex has positive degree}].
```
Union over orientations separately. These regions are disjoint, with positive tests for $`\neg D_*`$ and $`V_*`$. The two chosen orbits lie in the respective regions.

On the promise the down-set forces at most $d$ zeros in the high branch. The up-set forces at most $d$ ones in the low branch and at most $`W+d-1`$ graph edges. Both regions have opposed branches by [the seed translate and majority bounds](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/graphs.md#the-branch-conditions), which require $`\Omega((\log n)^2(\log\log n)^{3/2})`$ changes from a uniform endpoint to flip that branch.

* On $`D_*`$, test $F$ that at least $B$ vertices have degree at least $`B-1`$. Necessity is immediate. The indicated degrees consume at least $`B(B-1)=2W`$ incidences. All others are therefore isolated, forcing those $B$ vertices to induce a clique.
* On $`V_*`$, the answer is zero. A clique would leave only $`d-1`$ more edges to touch the remaining $`v-B\gt2(d-1)`$ vertices.

All counts together take $`O(n^2)`$ gates by unary threshold recurrences, including $`O(v^3)`$ to count degrees. Write $`H_t=[2r+f\ge t]`$ for the old score comparisons, $`m=M-1`$. Use instead

```math
(V_*\land[t\le2m])\lor
\big(H_t\land(\neg D_*\lor[t\le F])\big),
\qquad 1\le t\le2m+1. \qquad (10)
```

Here $`[t\le F]`$ is $F$ for $`t=1`$ and zero otherwise. This sets rank to zero on the down-set and to $m$ on the up-set, leaving the old score elsewhere. It uses only positive wires.

## Preserving the actual count

Apply [the original graph masks (7) and (8)](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/graphs.md#turning-the-graphs-into-masks) at trim $d$ and [the positive clipping and readout (2)–(4)](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/cones.md#sufficient-local-hypotheses-for-prescribing-ranks) to the comparisons (10). The masks force the common binary graph code on representatives of each label and code at every mixed weight, independently of all prior scores. For extreme branch pins, each raising mask requires a full high branch and each lowering mask requires an empty low branch. None is active on either orbit. This is the reason for moving one bit off each branch extreme.

The resulting circuit costs $`O(M(s+n^2+1))`$ with $`\lceil\log_2 M\rceil`$ NOTs. All $`2M`$ keys occur on each mixed singleton, so the constructed ranks are the actual ones. This also holds if the entire promise is restricted to any nonempty subset of its total layers before recounting, because every central layer has a direct mixed singleton. Arbitrary further restrictions need separate justification.

The yes key has score one, the no key score $`2m\gt1`$. Every suffix bit on the yes is at most the corresponding bit on the no. In (1) both endpoint pairs coincide. This proves the two failures, including for an unrestricted decoder of the two endpoints and the common observations.

## What general positive substitution can do

Suppose instead a positive answer $F$ for the required **whole** window is available. Consider *any* prescribed exact source retaining all keys on all direct mixed singletons, in the sense of both labels at all its ranked addresses. For $`d\ge2`$, take a rank-zero yes at graph weight $W$ on the top total layer. Deleting any one clique edge gives a no on the preceding layer, necessarily still rank zero. Substitute $F$ on this one edge, using constants on every other input. The image has the right label everywhere on the window and the first cut returns $F$. Dually at the bottom total layer take a maximum-rank no at the last mixed graph weight. Adding a missing edge yields a yes of the same rank. One edge again suffices. Each composed cut costs at most the given source size plus the full price of $F$.

For $`d=1`$, a polynomial ordinary source supplies positive circuits for both the answer and its complement on that layer. Supply a complemented input by the test that the other bits already reach the layer weight. Propagate both signs of each gate by De Morgan. Select two constant images of the desired ranks and labels using these two rails at cost $`O(s+n^3)`$ plus the tested cut. The images need not be comparable in this case.

Consequently the relabeling obstruction gives no stronger separation against arbitrary paid positive substitutions. For a shorter target one may use the same argument with a circuit clipped to one outside the lower interval for the first cut, or to zero below the upper interval for the last. Such a substitution gives the requisite bit inequality, with label-preserving images guaranteed only inside the corresponding interval.

## Checks

[Prescribed.lean](Prescribed.lean) checks (10), the opposite scores, weight bounds and the final incidence inequalities, with only subsets of `propext`, `Classical.choice` and `Quot.sound` in Lean 4.19.0 at trust zero. [prescribed.py](prescribed.py) compared 377,316 sparse and 498,683 spanning instances with fixed clique terms and checked 7,730 score resets. The branch, mask and saturation arguments remain hand proofs.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Prescribed.lean")
python3 -B "$dir/prescribed.py"
node graph/github_math.cjs "$dir/prescribed.md"
```
