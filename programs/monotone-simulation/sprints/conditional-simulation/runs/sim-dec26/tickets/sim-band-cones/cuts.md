# What a polynomial family of cuts can select

Use the [parent model and rank lemma](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/cones.md#necessity-on-comparable-words). On a promise $S$, an exact signed nonuniform circuit computes an increasing bit $f$. Every binary AND or OR and every unary NOT including a literal negation costs one. Constants, wires and fan-out are free. A positive circuit uses no NOTs. Keys are the bits entering NOTs in a fixed topological order followed by $f$, ordered lexicographically with duplicate keys removed. Rank $r$ counts preceding answer drops including the drop into a key. Let $`m=M-1`$ count all drops. For every threshold $t$, $`[2r+f\ge t]`$ is a suffix with a positive circuit no larger than the given circuit by freezing at its first address. This uses [Fathi v1, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) on attained keys. In particular $r$ is increasing on comparable inputs.

## Compatibility and price

For $J$ tests allow different representations, placements and relabelings. For test $i$ let $`\phi_i`$ be positive preprocessing on the desired input. It must map the **whole required domain** into a promise where the signed source has the right label. Within that promise use any yes centers at rank zero and any no centers at maximum rank. The first and last odd score cuts after substitution are

```math
H_i=[2r_i+f\ge 1],\qquad L_i=[2r_i+f\ge 2m_i+1],
\qquad L_i\le f\le H_i. \qquad (3)
```

Here $`r_i`$ includes evaluation at $`\phi_i`$. The following are exact tests of whether the respective combination works.

* $`\bigwedge_i H_i=f`$ iff every no input has rank zero in at least one image. It suffices that the image lie below a rank-zero yes in that source. This forces rank zero by comparison.
* $`\bigvee_i L_i=f`$ iff every yes input has maximum rank in at least one image. It suffices that the image lie above a maximum-rank no there.

This distinction between rank coverage and [geometric coverage](radius.md) is important. An isolated rank-zero no needs no yes above it to make its cut correct. A yes above an input gives no information about rank without a constraint on the center. Compatible outer tests can use just the AND and compatible inner tests just the OR. No input-dependent search for the covering index is charged. For signed prices $`s_i`$ and preprocessing prices $`p_i`$ each answer costs at most

```math
\sum_{i=1}^J(s_i+p_i)+J-1. \qquad (4)
```

A positive interval answer can be clipped low below and high above its entire interval for subsequent use. If local tests are correct only on parts of the domain, (3) needs justification on the rest. One sufficient rule for the AND is correctness on a down-set with positive complement, ORing that complement into its test. For the OR use an up-set with positive membership and AND that wire into its test. Include these guard costs. Arbitrary lists of successful points do not supply these wires.

## Full K3 layers

Fix [Kardeş v1, (6)](https://arxiv.org/pdf/2612.00464v1#page=7) at $`\varepsilon=1`$, $`L=\log_2 n`$, with central promise $`[P,P+d-1]`$ in the middle third and $`1\le d\le L^2`$. Two disjoint majority branches and the graph on $`v=\lfloor\sqrt{n/8}\rfloor`$ vote by majority. Use the extreme opposite branch pins in either orientation for the direct and nested placements. The ignored and allowed exterior fillings can vary arbitrarily between placements.

**Even if every opposite-label word in the entire promise can be a center**, every layer contains both a no with no positive extension in the promise and a yes with no negative restriction there. Use the all-zero and all-one active blocks, respectively, with ignored padding. There is room since the active length is at most $`3n/16`$. Each branch requires more than $d$ edits to change from either extreme by [the branch calculation](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/graphs.md#the-branch-conditions). At least one branch must change to reverse the majority. Comparable words in this promise differ in at most $`d-1`$ bits. This obstruction survives moving the total layer by changing ignored coordinates within the window.

There is also a size bound for unions of cones from the **placements**. On any central layer, the fraction of its no words below even unrestricted placed yes centers is at most $`2^{-\Omega(n)}`$. The same bound holds for the yes words above placed no centers. This holds for polynomially many fixed pairs of opposing branch words or their coordinate permutations, with no bound on the number of corresponding graphs and ignored or exterior fillings.

Indeed each placed center fixes an entire branch of length $`\Theta(n)`$ on the [specified family](https://github.com/amcnamara/research-complexity/blob/ff6f9aaa559e699051efb443e45646eebac321ec/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-faces/face.md#fixed-model). Within its cone the branch word differs in at most $`d-1`$ entries. For a uniform word of a middle-third weight, matching a prescribed pattern on $k$ positions has probability at most $`(2/3)^{k/2}`$ by requiring just its majority symbol, sampled without replacement. Allowing $`n^{O(d)}`$ nearly equal patterns and polynomially many placement types leaves an exponential bound. For the extreme pins a whole branch is fixed exactly throughout each relevant cone, even if both orientations are included.

To condition on either label, each has probability at least $`2^{-o(n)}`$. In both branches pin one recursive child in the same way and the fresh seed uniformly to the desired outcome at each level, ending with a uniform seed. This forces both branches using $`O(L)`$ whole seeds of polylogarithmic length. At a middle-third weight each successive required bit has conditional probability at least $`1/4`$ eventually. Dividing by this lower bound proves the claimed conditional fractions. The argument uses full-layer agreement, including all ignored words. Restricting to one ignored chain is a different measure.

### Counting individual native centers

In either fixed native layout on $u$ data vertices, a single center in the window can cover at most $`\sum_{i=0}^{d-1}\binom Ni`$ points by comparison, with $`N=\binom u2`$. At **every** mixed weight there are at least $`2^{\lfloor u/8\rfloor}`$ graphs of each label. To see this, apply the [four-vertex switches](https://github.com/amcnamara/research-complexity/blob/b7e1b439d93a5d86959be2331202241ed80385f9/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-tight/palette.md#prescribing-the-data-bits-at-every-mixed-weight) with $`\lfloor u/8\rfloor`$ independent recorded bits. All switch strings occur at every mixed weight on each side. Thus polynomially many literal centers cover only a $`2^{-\Omega(u)}`$ fraction in the present regime $`u=\Theta(\sqrt n)`$. A single cut may have exponentially many centers. This count alone would give no obstruction to (4).

## A source whose cones miss every mixed graph layer

The following shows why polynomially many different placements of a saturating source need not suffice, even when (1) or (2) permits complete geometric coverage.

**Hypothesis.** Assume an ordinary polynomial-size signed circuit, size $s$, on the stated K3 promise. Use the [direct and plain nested layouts](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/graphs.md#statement-and-scales) with any fixed lists as there and the extreme branch pins. The nested placement includes its outer graph interval in the middle third. The data vertices and the code edges common to the two layouts are fixed first. Allow every vertex permutation of the data and every legal choice of constant pins within these layouts.

**Claim.** There is one signed redesign of size $`O((d+1)(s+n^3))`$ with $`d+3`$ runs and $`\lceil\log_2(d+3)\rceil`$ NOTs. Every mixed singleton in both layouts, however placed within the promise, retains **every key**. The same redesign has the following failures.

* At each mixed data weight a yes graph lies outside every last-no up-set and a no graph lies outside every first-yes down-set. This works even with centers anywhere on the K3 promise and all allowed placements of the graph.
* At **every** data weight $`W+d\le a\le T-1`$, a yes $Y$ and a no $Z$ exist for which the key of $Y$ strictly precedes the key of $Z$ under every such placement and data vertex permutation. Thus any positive function of all suffix columns fails already on that one layer. The same obstruction works for bands containing it. Here inputs to the combiner may include constants and weight tests. [The parent's different two-layer test](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/extract.md) also allowed many raw edges on a particular block.

The distinction matters. At $W$ all yes graphs are isomorphic. Singleton saturation and the OR over **all** relabeled last cuts would accept each by moving it to a maximum-rank yes, and would reject every no. This gives no polynomial bound on the size of that OR. Geometric failure alone would not imply cut failure.

### Prescribing the order

Use [the parent's interpolation construction](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/cones.md#sufficient-local-hypotheses-for-prescribing-ranks) with maximum address $`m=d+2`$. It requires positive score cuts, so we may supply a provisional integer $r$ without a circuit already using that rank. On zero-based total layer $i$ take

```math
r=i+1+(1-f),\qquad 2r+f=2i+4-f. \qquad (5)
```

Threshold $`2j+3`$ is $`[i\ge j]`$. Threshold $`2j+4`$ is the complemented answer on layer $j$, clipped to zero below and one above. Other thresholds are constants outside this range. Carry both polarities of every gate and substitute a threshold for each negated input. On total weight $`P+j`$ the complement of an input is the test that the other inputs have at least $`P+j`$ ones. This costs $`O(s+n^3)`$ per layer.

Recall the [parent graph masks (7) and (8)](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/graphs.md#turning-the-graphs-into-masks) at trim $d$. A sufficient yes guard $A$ and a local up-set $V$ impose $`r'\ge c`$, for a common increasing code $`0\le c\le m`$. A local down-set $D$ and failure of a necessary guard $B$ impose $`r'\le c`$. Clip $r$ between these bounds. The [positive formula and readout](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/cones.md#realization-and-a-test-for-extraction) give the bits of $`r'`$ as the actual inputs to the NOTs. For each code retain witnesses with both bounds active at every mixed weight for both labels. Then $`r'`$ is the actual rank, since every address has both labels.

The strict interior in (5) ensures two useful implications.

1. A yes of rank zero must belong to $D$, and a rank-$`m`$ no to $V$. Thus avoiding $D$ or $V$ excludes even indirect cone coverage, since each is closed in its respective direction.
2. Where $Y$ avoids both raising guards and $Z$ avoids both lowering guards, at a common total layer $i$ we have

```math
r'(Y)\le i+1\lt i+2\le r'(Z). \qquad (6)
```

This gives the wrong order for every suffix bank, even when each placement uses a different layer $i$, as long as it uses the same layer for both images. All fixed fillings have this property. A suffix on a restricted list also extends to one on the complete list.

### Restricting the guards to actual witnesses

Use one representative graph $R$ of **each** mixed weight $a'$ per code string, label and layout from the [parent multipartite constructions](https://github.com/amcnamara/research-complexity/blob/8cad81080c40e33f656162d8c88671516b3eecdd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse/graphs.md#graphs-giving-both-labels-with-local-positive-answers), with refinements below. Use the same code on common designated bits. Let $G$ denote the data graph currently tested, and $o$ the number of ones outside its data positions, including all other pins. For each representative intersect the old guards for its template with the following extra conditions.

```math
\begin{aligned}
\text{raising } (A\text{ on yes},\ V\text{ on no}):\quad&
R\subseteq G,\quad o\ge P-a',\\[0pt]
\text{lowering } (D\text{ on yes},\ \neg B\text{ on no}):\quad&
G\subseteq R,\quad o\le P+d-1-a'.
\end{aligned}\qquad (7)
```

Also require for a nested raising guard that the weight outside the **global** graph be at least $`P-\lfloor 2Q/3\rfloor`$, as holds for its actual placements. All raising tests and complements of lowering tests are positive. A restricted local answer is still exact on its smaller domain. Combine by the parent's unions, retaining all intended representatives at every allowable filling. The extra $`O((d+1)n)`$ tests cost $`O(n^2)`$ each, including counts. This proves the stated price together with (5) and the readout. Crucially, a raising guard now implies that at most $`d-1`$ data edges were **added** to its representative. A lowering guard allows at most $`d-1`$ deletions.

### Choosing the representatives

Each yes template uses a planted $`b`$-clique inside a balanced complete $`b`$-partite graph with part sizes one and two. At all weights above $W$, include an edge from that clique to a vertex outside it. Each no template uses a subgraph of a balanced complete multipartite graph with parts of size two or three. Make every no representative span all vertices without isolates, by including one incident cross edge per vertex. Keep the prescribed bits. The extra $`O(u)`$ edges fit in both no ranges. The sparse lower size stays below $W$, its upper size is $`N-O(u)`$, and the dense lower size, including all edges required by the parent, stays at most $`(3/4+o(1))N`$. For the direct no templates use **only the sparse range** through weight $`2Q/3+d`$. Its local answer on $V$ is zero for the graph, since fewer than $d$ internal edges are available there. All the parent's nested outsider precautions remain in force.

For direct representatives of either label at weights through $`2Q/3+d`$ impose a further restriction. Form two sides of sizes $`b_v=\lceil v/2\rceil`$ and $`v-b_v`$, using the planted clique as the first side for yes and including all designated vertices on one side for no. Divide each side into halves indexed zero and one. Allow pairs within either side and pairs across the sides only for equal half indices. Call this graph $`\Gamma`$. Intersect it with the corresponding multipartite template. There are still $`(3/4+o(1))Q`$ available edges. The extra yes edge can join across matched halves. The sparse no incidence requirements can all be met inside the sides. Thus the additional restriction is feasible. Outside the specified range use the original envelopes with the extra edge or incidence requirements.

No large nested join can fit in $`\Gamma`$, even after losing $`2d`$ vertices of the join. Indeed a clique larger than one cell touches two cells sharing a side or sharing a half index. All its vertices and common neighbors must lie in the same two cells, of combined size at most $`b_v+1`$. The nested padding clique has size $`b_v-b`$, where $b$ now refers to the smaller data graph. After losing $`2d`$ vertices it still exceeds every cell, and the padding plus data still has $`b_v-b+u-2d\gt b_v+1`$ vertices. This argument applies also to arbitrary relabelings of the join.

### The no missed at every weight

For a mixed weight $a$ in a layout on $u$ data vertices, use these graphs $Z$ with no clique of order $b$.

* At $T$ take the balanced complete $`(b-1)`$-partite graph. It cannot be contained in any yes representative of weight at most $T$.
* At $`T-1`$ use $`b-1`$ parts with one singleton, triples and otherwise pairs. The number of triples is $`u-2(b-1)+1`$. The singleton is universal, so this cannot be a subgraph of any no template. The number of odd parts is larger than $`u\bmod 2`$. Consequently the complement has no matching of size $`\lfloor u/2\rfloor`$, as would be required by the pairs of any yes template.
* Through $`T-2`$ use two singleton parts and $`u-2(b-1)+2`$ triples, the rest pairs. This has weight $`T-2`$. Keep the two universal vertices. Partition the rest cyclically into six nearly equal sets, putting members of each part in distinct sets by traversing the parts consecutively. Keep the clique on each set. These required edges number at most $`(1/6+o(1))N\lt W`$, so fill to $a$ arbitrarily inside the template. Two universal vertices exclude every envelope used for either label.

In each case the independence number is at most six. Thus if testing a direct graph, the outsiders required independent in every nested lowering guard rule that guard out. For a nested graph image, (7) would require a direct representative with at most $`2Q/3+d`$ edges containing the whole nested join. Its $`\Gamma`$ restriction forbids this. Therefore $Z$ avoids $D$ throughout, and also avoids every $`\neg B`$ through $`T-1`$.

### The yes missed at every weight

For $`W\le a\le W+4ud`$ put a clique of order $b$ in one component and all extra edges on at most $`u-b-1`$ other vertices, with an isolate left over. This fits since $`d=o(u)`$. All components have size at most $b$. No spanning no representative can occur in it. For $`a\ge W+d`$, (7) requires a raising representative of weight strictly above $W$, so the extra planted edge also rules out every yes representative.

For $`a\gt W+4ud`$ use a graph containing a $`b`$-clique and at least $`2d+1`$ universal vertices. Its required edges fit below $`W+4ud`$. Even after $`d-1`$ deletions at least two vertices are universal, impossible for either representative type. When this is the direct graph and $`a\le 2Q/3+d`$, use the following specific filling. Start with the two-side shape of $`\Gamma`$, make $`2d+1`$ vertices of the first side universal and retain its entire first clique. Fill to $a$ within this enlarged shape. A nested join is still impossible, since discarding those added universal vertices leaves a join too large for the two-cell bound. Here the same bound applies with $`2d+1`$ discarded since $`u=\Theta(v)`$ in the nested layout.

To check interference, the low direct case cannot contain the connected nested join on more than $`b_v`$ vertices. The high direct case was just checked through $`2Q/3+d`$. Beyond there every nested raising guard fails by the outside weight condition. Finally any nested yes image contains its fixed join. A direct raising guard would put it within $`d-1`$ additions of a representative in $`\Gamma`$, since the global graph weight is in the middle third. Discard the endpoints of those additions. The remaining join violates the two-cell bound. Thus $Y$ avoids $V$ everywhere, and every raising guard from $`W+d`$ on.

This proves both assertions via (6) and the interior provisional rank. The single-layer obstruction concerns positive combinations of suffix columns, including either odd endpoint cut. It places no restriction on a new positive circuit that reads unrestricted raw graph wires.

## Checks

[Cuts.lean](Cuts.lean) checks the two combinations, (5), the interior and ordered rank implications and the final join-size comparison. Lean 4.19.0 at trust zero reports only subsets of `propext`, `Classical.choice` and `Quot.sound`. [cuts.py](cuts.py) checked finite no shapes representing 2,022,466 mixed weights, the 16 possible large-clique cell sets across four ambient sizes, and 320,684 clamped rank cases. The circuit constructions, geometric witnesses and counts are hand proofs.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-cones
python3 -B "$dir/cuts.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Cuts.lean")
node graph/github_math.cjs "$dir/cuts.md"
```
