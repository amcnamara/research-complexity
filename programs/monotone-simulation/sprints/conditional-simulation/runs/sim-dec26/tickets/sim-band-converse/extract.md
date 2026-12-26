# Relabeling the suffixes still misses two layers

**Extraction test.** Assume polynomial signed size on a middle-third K3 window $`[P,U]`$ of width $`2\le d\le L^2`$, in the [fixed model](graphs.md#statement-and-scales). Take extreme branch words. A single polynomial redesign can saturate even on mixed singletons in the direct and plain nested layouts, with $`M=d`$, yet have both obstructions below.

1. On **any two distinct full K3 layers** of the window, even all suffix tests under permutations preserving the two branch sets up to exchange, all raw graph and ignored bits, and both branch weights are insufficient for positive extraction.
2. In **each layout** there is one full mixed block such that on **any two of its graph layers**, a positive circuit supplied all suffix tests after arbitrary data vertex permutations still needs access to **more than** $`N-32u`$ distinct raw data edges. Here $`N=\binom u2`$ in that layout. All constant pins and the total graph weight through increasing tests may also be given. Access counts the union of distinct raw data coordinates used outside the suffix bank, including any relabeled copies.

These conclusions allow even an unlimited number of gates over the indicated positive inputs. In 1 the two weights can be supplied by any encoding of the two *branch* weights. In 2 the extra tests of total graph weight have to be nondecreasing. Neither test limits arbitrary positive circuits with access to all original bits. In particular 2 is a restriction on **which inputs must be consulted**, with only a linear consequence for gate count in a binary basis.

## Starting order

Start with rank $`r=|w|-P`$. To realize it at polynomial price use [the parent's singleton construction](https://github.com/amcnamara/research-complexity/blob/b7e1b439d93a5d86959be2331202241ed80385f9/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-tight/weight.md#a-circuit-with-the-complete-list). Explicitly, represent each gate of the supplied signed DAG in both polarities using De Morgan's laws. For the answer on total weight $i$, replace each negative input literal by the threshold requiring at least $i$ ones among the other positions. This is exact there, with cost $`O(s+n^3)`$ per weight including the signed size $s$ and all the threshold gates. Clip below to zero and above to one with two weight tests. These give all odd cuts of $`2r+f`$, the evens being weight thresholds. Both answers occur at every promised weight using ignored padding. The [binary readout](cones.md#realization-and-a-test-for-extraction) gives the rank exactly with $d$ runs. Apply [the graph construction](graphs.md) at $`h=d`$, with the small refinements below. This costs $`O(d^2(s+n^3))`$ in all.

For any two words $y,z$ on distinct promised layers in increasing weight order, suppose

```math
(A\lor V)(y)=0,\qquad (D\lor\neg B)(z)=0 . \qquad (10)
```

Here $B$ in (10) is the necessary guard from [the interpolation formula](cones.md#sufficient-local-hypotheses-for-prescribing-ranks). It is unrelated to the global clique target, called $`b_v`$ below. By clipping,

```math
r'(y)\le r(y)\lt r(z)\le r'(z).
```

The order holds whatever happens to the two labels. Hence **every** suffix test on the resulting keys is nondecreasing on this pair. If the original pair is a yes followed by a no, no positive function of such tests and other similarly ordered wires can return both original labels.

### A pair using only the branches

A branch contains a yes word with exactly $j$ full seeds and all others empty, by using one recursive yes child and the last seed at each level, with the notation of [the branch proof](graphs.md#the-branch-conditions). It has a no word of the same weight by putting all $j$ full seeds inside just one recursive child of the top majority. Indeed that child has $`2^{j-1}-1\ge j`$ seeds eventually. Both words are nonempty and incomplete.

Use two such yes branches for the lower word and two such no branches for the upper. Give them the same graph and nested ignored prefixes to place them on the desired layers. This is possible since the active length is below $P$ and the ignored length exceeds $U$. Under any indicated permutations both branches of the lower word remain incomplete and both of the upper remain nonempty. All $`A_i,V_i`$ require one branch completely full and all $`D_i,\neg B_i`$ require one completely empty. This proves (10) even if a permuted branch changes truth value. The two branch weights match and all raw nonbranch bits are ordered. This proves 1, also with the unmodified extreme-word masks.

## Two refinements for the graph test

Here use both the direct and plain nested layouts from [the graph proof](graphs.md), with no additional layouts needed. Keep their upper and lower masks except as specified. For each data order $u$, put

```math
b=\lceil u/2\rceil,\quad w=u-b,\quad t=\lceil u/16\rceil,\quad
W=\binom b2,\quad \beta=W+\binom t2+1 .
```

* In each yes template keep the clique $J$ and choose, inside its complete multipartite envelope $C$, a second disjoint clique of order $t$ with one edge joining it to $J$. Take the second vertices of $t$ nonsingleton parts, and a joining edge between different parts. Write $R$ for this connected graph with $`b+t`$ vertices and $`\beta`$ edges. Strengthen $`A_i`$ by AND with

```math
[R\subseteq G]\ \lor\ [\text{weight outside the data edges}\ge P-\beta].
```

At every data weight up to $`\beta`$ the count suffices. Above it, fill starting with $R$ and ending at $C$. This preserves every designated bit, since $J$ and $C$ already agree on those bits.
* In each dense no template enlarge its required edge set $E$ to size at least $`\lceil4N/5\rceil`$ within the same complete no graph. The sparse construction still covers the gap because it reaches $`N-O(u)`$ and the old bound on $`|E|`$ is $`(3/4+o(1))N`$ or less. The dense local test still works with this stronger $`V_i`$.

Both changes cost $`O(n^2)`$ per template. Use nested lists of the full allowed size $`b_v-2`$ all containing the same two padding vertices. Recall $`b_v=\lceil v/2\rceil`$. The masks still saturate **all** allowed fillings. For the particular nested block witnessing 2, turn on every allowed incidence to these two vertices. This costs at most $`2v`$ of the adjustable ones. The middle-third placement leaves room since the fixed core and data occupy at most $`(1/2+1/128)^2 Q+o(Q)\lt Q/3`$ edge positions. These two vertices are then universal in the global graph.

## The adverse pair for any set of raw probes

In either layout take one full block with last graph weight

```math
a_0=\binom b2+\binom w2 .
```

These $d$ weights are mixed, with $`a_0/N\to1/2`$ and $`d=o(u)`$. Use a constant legal filling throughout. In the nested case take a fixed outer middle-third interval of $d$ graph weights and use the two universal vertices just specified. Endpoints align to $P,U$.

Suppose at least $`32u`$ data edges are unobserved outside the suffix wires. For any two block weights $`a\lt a+\Delta`$, build a yes $Y$ at $a$ and a no $Z$ at $`a+\Delta`$ with $`Y\setminus Z`$ confined to the unobserved edges. The pair depends on the observed set. The signed source and block do not.

Split the vertices into groups of sizes $b,w$, each divided in turn into two nearly equal cells. Reserve two vertices of the first group as future universal vertices. Require one unobserved pair across the cells of the first group, away from the reserved vertices, and three disjoint unobserved pairs across the cells of the second group. Require at least $`2u`$ more unobserved edges between cells **within** the respective groups, avoiding all ten specified vertices.

These choices are possible. First greedily take four disjoint unobserved pairs, losing at most $`2u`$ edges per pair, and two other vertices. Assign their cells as stated. There remain at least $`22u`$ unobserved edges disjoint from these vertices. Fill the prescribed cell sizes uniformly at random. Each remaining pair has probability tending to $`1/4`$ of joining different cells of the same group, hence at least $`1/8`$ eventually. Averaging gives the required split.

Start with two disjoint complete graphs on the groups. From the unobserved edges just found, reserve exactly

```math
2w-\Delta
```

for deletion, including the four prescribed pairs. This number is between four and $u$ eventually. Form $Y$ by omitting $`a_0-a`$ other edges between the two cells of the second group. There is room since these cells give quadratically many edges. The first group remains complete. Form $Z$ from $Y$ by carrying out the reserved deletions and **adding** all $`2w`$ edges from the two future universal vertices to the second group. This gives exactly the desired change in weight. Every observed coordinate is ordered from $Y$ to $Z$.

In $Y$ each component has size at most $b$. In $Z$ the first group has a missing edge. Any clique meeting the second group has at most two vertices of the first and at most $`w-3`$ of the second because of the three disjoint missing pairs. Hence $Z$ is a no. It has two universal vertices, and its four cells remain cliques, so its independence number is at most four. All these properties survive vertex relabeling.

## Checking both layouts in the one signed source

For the data order under test, $Y$ cannot contain the connected $R$ and its weight exceeds $`\beta+d`$ eventually. Its outside weight is therefore below $`P-\beta`$. This defeats every corresponding $`A_i`$. The dense $`V_i`$ requires at least $`4N/5`$ data edges, and the sparse $`V_i`$ implies a no graph by (8), so neither applies. On $Z$ all $`D_i`$ and all $`\neg B_i`$ fail. They require a subgraph of a balanced multipartite template with at most one singleton part. Such a graph cannot have two universal vertices.

Check the **other** layout's masks as well.

* On the direct block the nested $`A_i,V_i`$ require the entire fixed padding clique and joins, a connected set on $`b_v-b_u+u\gt b_v`$ vertices for nested order $u$. That is impossible in the direct $Y$. For nested $`D_i,\neg B_i`$ the outsiders must form an independent set, impossible in the direct $Z$.
* On the nested block the global graph weight is in the middle third of $Q$. The direct outside-weight alternative fails since $`Q/3\gt\beta_v+d`$, using the direct value of $`\beta`$. The direct connected test requires two disjoint cliques with $`b_v+\lceil v/16\rceil`$ vertices in total. Each can contain at most one outsider, and the core has at most $`b_v+v/128`$ vertices. Thus the direct $`A_i`$ fail. The direct dense $`V_i`$ fails by weight and the sparse one by the presence of the global clique. The two universal padding vertices force all direct $`D_i,\neg B_i`$ to fail on the no image.

This gives (10) under **every** permutation of the data vertices in the block being tested. The inequalities refer to actual ranks of the whole signed source. A suffix of a subsequence of attained keys extends to a suffix of that list by its first included key, so recomputing suffix boundaries on a block also fails. Even additional choices of the legal fillings preserving the two universal vertices in the nested test do not affect these rank inequalities on full blocks with those same data weights. The original observations are a yes and a no with comparable observed coordinates, proving 2. For instance, a test inspecting all but a vanishing fraction of the edges can still fail if it omits $`32u`$ of them.

## Checks

[Extraction.lean](Extraction.lean) checks the rank order with the two inactive directions, the weight adjustment arithmetic, the averaging inequality and the final clique size contradiction. Lean 4.19.0 at trust zero reports only subsets of `propext`, `Classical.choice` and `Quot.sound`. [extract.py](extract.py) verifies 2,184 paired graph witnesses at six orders and four patterns of hidden edges, including the exact weight difference, containment of observed ones, the missing pairs, universal vertices and four intact cells. It uses a fixed seed for the finite splits. The existence proof, counts of relabelings allowed and guard checks are hand arguments.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-converse
python3 -B "$dir/extract.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Extraction.lean")
node graph/github_math.cjs "$dir/extract.md"
```
