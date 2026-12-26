# Expansion and matching on one fixed cubic host

**Confirmed for both assigned assertions.** I checked [the construction and interval transfer](https://github.com/amcnamara/research-complexity/blob/2f96ed89f1c5a3b22b2af637fe89772e3ea0d565/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-core/lift.md) of `lb-native-core` at `2f96ed89f1c5a3b22b2af637fe89772e3ea0d565`. All 14 recorded file digests matched the pinned Git objects. The conclusion is finite and needs no circuit lower bound. It applies even to sources with isolated vertices.

Let a simple bipartite source have $h$ vertices per shore and $`m\ge h\ge1`$ independent edge flags. For the matching predicate on spanning selections, one simple cubic bipartite host suffices with

```math
H=60m+3h,\qquad M=3H,\qquad W=7H/3=140m+7h .
```

Its $M$ variables are all essential on its full cube. For each $`0\le a\le m`$ a constant and positive wire substitution using every source flag once preserves the answer at every weight $w$ and gives weight $`W+w-a`$. All images have minimum degree at least two, stay connected after any single vertex deletion and have at least $`1/2244`$ times the smaller vertex count in edges across each cut.

For $`0\le D\le m`$ the same substitution turns a positive separator of admissible matching inputs at $W$ from admissible nonmatching inputs at $`W+D`$ into one circuit correct on the entire source band $`[a,\min(a+D,m)]`$. Its binary AND and OR cost is at most the original $S$, allowing arbitrary nonuniform design, depth, sharing, constants, wires and fan-out. I give no verdict on any further strengthening or application.

**Prior exposure.** This was a returning CHECK session. I knew the odd path split, earlier matching and multislice arguments, expander and restriction techniques, and prior native and Hall work recorded in the freeze. I froze the tests below from the statement before opening new evidence for this assignment. After disclosure I used `git show` at the specified revision.

## Trying to bypass a forced edge

I tested the smallest source, stars with isolated rows, and an upper triangular source with all diagonal edges, the full first row and the superdiagonal. Its only perfect matching is the diagonal, by successively forcing the last remaining row. With indices starting at zero, deleting diagonal entry $`(j,j)`$ for $`0\lt j\lt h-1`$ leaves every vertex incident to some edge. Yet the rows from $j$ onwards have one fewer neighbor than their number. This tests whether the new edges repair a Hall obstruction even at maximum padding.

The [attachment rule](https://github.com/amcnamara/research-complexity/blob/2f96ed89f1c5a3b22b2af637fe89772e3ea0d565/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-core/lift.md#two-kinds-of-attachment) rules out a repair. In the selected graph only rows on each first cycle $`A_i`$ and columns on each second cycle $`B_i`$ have contacts outside their own cycles. The other 29 vertices of each cycle force its entire opposite shore to match internally. Every optional edge and every path attachment is therefore unavailable to a perfect matching. All the cycles can be matched internally.

Here is a direct negative certificate independent of tracing a target matching. For a deficient set $U$ of source rows with selected neighbors $N$, take the following target rows.

* All rows of the second cycles.
* All ports of row paths indexed by $U$.
* All links of column paths indexed by $N$.

Their neighbors lie among the second-cycle columns, the links of those row paths and the ports of those column paths. In particular, a chosen old edge from a row of $U$ always reaches a port in one of the counted column paths. Each path has one more port than link. Hence the row count exceeds this upper bound on neighbors by $`|U|-|N|\gt0`$. This works with **all** optional edges present. It covers an isolated row as well. Hall's theorem supplies such a set for every nonmatching input.

Conversely, a source perfect matching uses one interior port in each path. Remove these used ports. The remaining two even segments of each path pair consecutively. Together with the selected data edges and alternating cycle matchings this is a target perfect matching, even with **no** optional edges. This also explains the pinned reverse argument. Every link must match inside its path, leaving exactly one port for an old edge. With no interior port there is no such exit.

## Fixed host and exact count

I counted the [physical positions](https://github.com/amcnamara/research-complexity/blob/2f96ed89f1c5a3b22b2af637fe89772e3ea0d565/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-core/lift.md#all-physical-positions) before choosing any weight. There are $`58m`$ cycle vertices per shore. A source vertex of degree $r$ needs $`r+2`$ ports on its own shore and $`r+1`$ links on the other. Thus each shore gains $`m+2h`$ ports and $`m+h`$ links. Its end ports and links require $`m+3h\le4m`$ attachment slots.

Each of the 29 positions per label provides one first-cycle row and one second-cycle column. Two positions are local joins, eight realize the permutation arcs, four serve attachments or pinned-low joins, and fifteen are optional. Distinct positions have distinct endpoints even for repeated permutations and fixed points. Unused reverse contacts pair second-cycle rows with first-cycle columns at zero. Each path end has one path edge and one attachment. A zero-pinned bijection between ends of opposite shores completes these degrees. Such ends belong to different paths and cannot be data ports. The link and interior port degrees already equal three. These rules give simple edges throughout.

| Role | Number of positions |
|---|---:|
| Always present cycles, paths, attachments and ten joins per label | $`116m+(4m+4h)+(2m+6h)+10m=132m+10h`$ |
| Distinct old flags | $m$ |
| Optional joins | $`15m`$ |
| Always absent unused slots, reverse joins and paired ends | $`(3m-3h)+29m+2h`$ |

The sum is $`180m+9h=M`$. Every cubic bipartite graph decomposes into three perfect matchings by edge counting for Hall's condition at each positive regular degree and successive removal. On the word consisting of the matching containing a specified edge, deleting that edge changes the answer. This proves full-cube essentiality even for edges pinned low in every substitution.

With $`R=8m-3h-a`$ fixed optional positions high, $`4m\le R\le8m`$ and the image weight is $`132m+10h+R+w=W+w-a`$. At $`h=m=1`$ the host has 63 vertices per shore and 189 flags. Its 142 forced ones and four or five optional ones give the asserted shift around 147. The one-label case needs no expansion between labels.

## Trying to break expansion and connectivity

It suffices to test the base with **all** data and optional positions low. This contains both cycles of each label, ten joins per label, the paths and every attachment. It is contained in every word used in either assertion. Its minimum degree is two, including at missing data edges and path ends. Adding edges cannot lower a cut boundary or destroy connectivity after a vertex deletion.

A danger is a high-degree source vertex creating an arbitrarily long path. For example, take the full first row and the diagonal at $h=3000$. With no selected old edges, the 6,001 strict interior vertices of the first row path would have just two boundary edges if links had no attachments. This violates the required bound since $`6001\gt2\cdot2244`$. The actual path has 3,001 links attached outside that cut. A cut following those links into other labels needs a global argument.

**All label sizes.** I checked the [eight-permutation argument](https://github.com/amcnamara/research-complexity/blob/2f96ed89f1c5a3b22b2af637fe89772e3ea0d565/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-core/lift.md#selected-expansion-and-connectivity) with a looser rational estimate. For a fixed set of $`1\le s\le m/2`$ labels let $`j=\lfloor s/2\rfloor`$. If fewer than $`s/2`$ of its outgoing arcs leave, there is a list of $j$ exceptions outside which every image stays inside. Within any one permutation successive requirements cost at most $`s/m`$ each by sampling without replacement. Independence is used across the eight permutations. The binomial theorem gives

```math
\binom{8s}{j}\le 16^j(17/16)^{8s}\le 8^s,
```

since $`(17/16)^8\lt2`$. At least $`7s`$ images are prescribed to stay. Using $`\binom ms\le(3m/s)^s`$, the failure probability summed over all sets of size $s$ is at most

```math
(3m/s)^s 8^s(s/m)^{7s}
=\big[24(s/m)^6\big]^s\le(3/8)^s .
```

Summing gives at most $`3/5`$. Thus a single tuple exists for each $m$. Every permutation has equal flows in both directions across each cut. Counting both ways gives at least the smaller number of labels in crossing arcs. Every nontrivial label cut has at least two. The tuple is fixed before the flags, weights and circuit.

**Physical cuts.** Group the 116 cycle vertices of a label with its attached path vertices. Place each interior port with its preceding link. The group is connected using only cycle edges, local joins, attachments and path edges. At most eight attached vertices bring at most eight additional ports, giving size at most 132 independent of path length.

I used whole groups instead of choosing representatives. On a physical cut choose the side with fewer **fully contained** groups. Write $s$ for this count and $p$ for the number of split groups. Then $`s\le m/2`$. The chosen side has at most $`132(s+p)`$ vertices even if it is physically larger. Consider only permutation arcs crossing the label cut of those $s$ whole groups. Let $F$ count the ones also crossing the physical cut. Each omitted arc has an endpoint at a split group, costing at most 16 per split group. Each split group independently supplies a physical crossing edge internal to its connected subgraph. These witnesses are distinct and disjoint from the counted arcs. Therefore the boundary size $b$ satisfies

```math
s\le F+16p,\qquad F+p\le b,\qquad
132(s+p)\le132(F+17p)\le2244b .
```

This remains valid when there are no whole groups on the chosen side. [Certificate.lean](Certificate.lean) checks the set unions, injection of witnesses, exclusion of double counting and arithmetic under these covering, incidence and expansion hypotheses.

**Deleting one vertex.** There is also a check via bridges. The cycles and two local joins at each label form a connected graph with no bridge. The label graph is connected by the cut bound. Each permutation arc lies on a permutation cycle. The remaining arcs of that cycle and paths inside labels provide a detour, also for a two-cycle with distinct physical edges. For a fixed point use just the connected label. Thus the joined cycles are connected without bridges. Each full path and its two end attachments add another path between distinct vertices of this connected graph, creating no bridge. The remaining link attachments preserve this property. An articulation vertex would need at least two incident edges to every component left after deletion, since a single one would be a bridge. Two such components require degree at least four, impossible here.

## One circuit for the interval

Order optional edges once. Denote the image of $x$ with exactly its first $j$ optional edges high by $`X_j(x)`$. Substitute **only** $`X_R`$ into the target circuit. For $`|x|=a+t\le m`$ with $`0\le t\le D\le m`$, the comparison indices satisfy

```math
3m\le R-t\le R\le R+D-t\le9m\le15m .
```

For this same input the three nested words have weights $`W,W+t,W+D`$ and identical matching status. On a yes word the smallest forces acceptance at the middle. On a no word the largest forces rejection there. This is the [two-weight step](https://github.com/amcnamara/research-complexity/blob/2f96ed89f1c5a3b22b2af637fe89772e3ea0d565/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-core/lift.md#a-pair-of-weights-already-covers-a-band). There is no requirement to extend a source word beyond $m$, and no circuit chooses a pad using $t$. Even for $`a=m`$ or $`D=0`$, the single substitution works without any change of gates or copying of a shared subcircuit.

## Reproduction and limits

From the repository root, using Lean 4.19.0 and the sibling mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run the following.

```sh
python3 -B programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-expansion/controls.py
export LEAN_PATH="$(python3 -c 'import os; from pathlib import Path;print(":".join(str(d.resolve()) for d in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean") if d.is_dir()))')"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-expansion/Certificate.lean)
src=2f96ed89f1c5a3b22b2af637fe89772e3ea0d565:programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-core
{
 git show "$src/Core.lean" |sed -e '/^-- An adverse/,/^-- The middle/{ /^-- The middle/!d; }' -e '/^-- For a fixed original word/,$d'
 printf '\n#print axioms allPaths\n#print axioms counts\n#print axioms cut\n#print axioms sandwich\nend NativeCore\n'
} |(cd lean && LEAN_PATH='' "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --stdin)
```

[The controls](controls.py) use the digest-checked constructor from [the pinned fixture](https://github.com/amcnamara/research-complexity/blob/2f96ed89f1c5a3b22b2af637fe89772e3ea0d565/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-core/graphs.py) with separate cycles. The fixture checks all single deletions in the base. The additional checks reconstruct groups from contacts, remove all permutation arcs for internal connectivity, inspect the physical arc endpoints, and check all label cuts on seven instances. There were 7,080 deletions and 99,128 nontrivial label subsets. Four explicit diagonal lifts at zero optional edges and 17 explicit Hall witnesses at full optional padding passed. The long path calculation is a separate cut count.

For all numerically feasible $`h,m`$ through $m=16$, the code checks the three weights and order for every band case. On a nested list a positive response is a threshold, including the two constants. Bit masks test all such thresholds, yielding 87,562 tuples and 18,103,349 threshold instances. These are finite controls.

Lean checked `ExpansionCheck.charge` and the relevant portion of [Core.lean](https://github.com/amcnamara/research-complexity/blob/2f96ed89f1c5a3b22b2af637fe89772e3ea0d565/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-core/Core.lean) at trust zero with warnings fatal. The four printed parent results cover simultaneous path equations, counts, cut arithmetic and the ordered-response implication. All printed axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. The graph construction, its satisfaction of the hypotheses, existence of permutations, and circuit interpretation are hand proofs.

## Prior comparisons and decision

The [earlier cubic host](https://github.com/amcnamara/research-complexity/blob/5d7d0a0fa31878cc3c21bd23e9c484099730ce13/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-connected/cycles.md) guarantees ambient expansion. Its central selected edge count can be below the number needed for connectivity. The [degree-three split](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/DegreeThree.lean#L39-L60) and [Aoshima et al., v1, Lemma 9](https://arxiv.org/pdf/2608.18617v1#page=7) provide related path and matching comparisons. I checked the split definition against the cached December 25 Frontier archive.

[Abboud and Wallheimer, ESA 2024, Theorem 3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol308-esa2024/LIPIcs.ESA.2024.4/LIPIcs.ESA.2024.4.pdf#page=6) and [the full version, v2, Proposition 18](https://arxiv.org/pdf/2403.08394v2#page=21) include bipartite perfect matching in reductions to expanders. The displayed construction adds degree-one partners. Here saturation by cycles protects the matching answer while maintaining the selected minimum degree and connectivity for all assignments. None of these sources is an additional premise.

On December 26, 2026 I searched the program, historical and public indexes for cubic matching, projection and expansion. Some local records and vectors were stale. I compared primary statements and sampled citations and references via the local CS snapshot of November 10 (citing years from 2020, abstracts from 2018), July Crossref links and arXiv metadata through December 25. The 2023 and 2024 expander reductions resolved under preprint identifiers 2211.12833 and 2403.08394. The conference DOI lookups did not resolve in that CS index. Priority is open.

**Decision.** The finite host and interval implication are usable at the stated size. Applying them to a lower bound would require a separate hardness statement for the appropriate source weights and gate model. No such statement is certified here.
