# A star per copy gives linear density in native HALF-CLIQUE

**Yes.** Put $`n=\binom v2`$ and $`k=\lceil v/2\rceil`$. One restriction of the $v$-vertex predicate realizes the exact OR of $`\Theta(v)`$ independent sparse matching tests, each with $`\Theta(v)`$ **essential** bits. Each bit labels just one edge. All variable edges for one test meet the same selector vertex. They need no induced matching of positions.

Using the [previous sparse seed premise and OR extraction](https://github.com/amcnamara/research-complexity/blob/b9299179d5636a5f938fc013517374bfea4be87d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/panels.md), for all sufficiently large $v$ and every integer $`q\ge0`$, every exact Boolean HC circuit of size $s$ with at most $q$ NOTs satisfies

```math
\log_2(s+2)=\Omega\!\left(\max\left\{\log_2 n,\min\left\{v,\frac{n}{2^q}\right\}\right\}\right).
\qquad (1)
```

This replaces $`M_v=v/2^{O(\log v/\log\log v)}`$ by $v$ in [the earlier size bound, equation (4)](https://github.com/amcnamara/research-complexity/blob/b9299179d5636a5f938fc013517374bfea4be87d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/shared.md). It gives a linear exponent even at $`q=\lceil(\log_2 n)/2\rceil`$, matching the order from the unrestricted-size monotone DNF upper bound. It leaves the earlier all-polynomial NOT budget unchanged.

## One finite restriction

Take $`1\le h\le\lfloor v/12\rfloor`$. Use a fixed bipartite host on $h$ vertices per shore, of maximum degree three, admitting a perfect matching. Discard every edge in no perfect matching of the full host. This does not alter the matching decision on any subgraph. Each remaining edge is essential, since a perfect matching containing it loses upon deleting that edge. Write $E$ for the retained edges, $`e=|E|`$ and $`h\le e\le3h`$. There is one flag per retained edge. The pruning is a nonuniform choice.

```math
a=\lfloor v/4\rfloor,\qquad t=\lfloor v/(12h)\rfloor,\qquad
u=k-h-1,\qquad B=at .
```

Use the following vertex sets and assign each unordered pair exactly once.

| Vertices | Edges |
|---|---|
| $a$ selectors | All pairs of selectors are zero. |
| $t$ panels of $e$ leaves | A leaf is $`(j,x,y)`$ for panel $j$ and host edge $`(x,y)\in E`$. Two leaves are adjacent exactly when their panels agree and their left and right endpoints both differ. |
| Between selectors and leaves | The edge from selector $i$ to $`(j,x,y)`$ is $`X_{ij,xy}`$. Block $`(i,j)`$ has no other occurrences. |
| $u$ fillers | All filler pairs, and all pairs from a filler to a selector or leaf, are one. |
| Remaining vertices | All pairs incident to them are zero. |

Indeed $`a+te\le v/2`$ and $`u\ge0`$, so $`v-a-te-u\ge0`$ even with ceiling rounding. There are $`Be`$ different free coordinates and $`n-Be`$ constants. In particular the complete set of flags for **each** copy is a star. The centers and the leaf vertices are reused across different blocks, but no pair is reused.

A passing block supplies its selector, the $h$ leaves of a selected perfect matching and all fillers. Conversely a $k$-clique has at most one selector, at most $h$ leaves and at most $u$ fillers. An isolate cannot participate. The sum of the caps is exactly $k$, so all three caps hold with equality. The leaves come from one panel, even when $h=1$. Their distinct endpoints give a perfect matching. Every required edge to the common selector reads a flag of that **same** block. Thus on the entire flag cube

```math
\mathrm{HC}_v(\rho(X))=\bigvee_{i=1}^a\bigvee_{j=1}^t \mathrm{PM}_E(X_{ij}).
\qquad (2)
```

For the density question alone fix $`h=\lfloor v/48\rfloor`$. Then $`t\ge4`$ and $`B\ge4\lfloor v/4\rfloor`$. This single choice eventually covers the floor of half the input logarithm. Taking $`h=\lfloor v/96\rfloor`$ gives at least eight panels and covers the ceiling as well. No changes to the graph input length or output are involved.

**Hostile checks.** With two rows and all four host edges, enabling only the first diagonal flag in one panel and the second in another gives two losses. Permitting cross-panel pairs of disjoint host edges creates a spurious clique. Enabling just the same first flag at two selectors creates another if selectors can meet. Dropping either endpoint condition allows two edges sharing that endpoint. One extra filler lets a full panel pass at zero without any selector.

## Gate and length accounting

The projection holds for every such host. For (1) use the selected host sequence at **every sufficiently large** $h$ from the [prior audit](https://github.com/amcnamara/research-complexity/blob/f15a0436771080a73fd15ea04acf436351fb7098/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md) and its [build receipt](https://github.com/amcnamara/research-complexity/blob/f15a0436771080a73fd15ea04acf436351fb7098/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md). The external premise yields monotone size greater than $`2^{\lfloor 3h/c\rfloor}`$ for the three-slot encoding with one fixed positive integer $c$. Such hosts must have a perfect matching eventually. A circuit for the pruned function gives a circuit of the same size on all $`3h`$ bits by wiring each retained edge to its original slot and ignoring the rest. The lower bound therefore survives pruning. No uniform host construction is assumed.

Charge each binary AND and OR and every unary NOT, including input negations, once per gate. Depth, sharing and redesign are arbitrary. Wires, fan-out and constants are free. Start with **any** exact single-output HC circuit and substitute (2) at no gate cost. If $`2^q\le B`$, set extra blocks to zero. The disjoint-OR extraction of Cruz, reproduced in the [earlier audit](https://github.com/amcnamara/research-complexity/blob/b9299179d5636a5f938fc013517374bfea4be87d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/panels.md#removing-nots-and-rounding-the-bound), gives a monotone circuit for one copy of size at most $s$. Each step fixes a first NOT on one half or restores correctness with at most one extra OR on the other half, sharing the existing subgraph. Zero is a losing block. For any applicable $h$ this excludes all sizes at most $`2^{\lfloor 3h/c\rfloor}`$ through $`\lfloor\log_2 B\rfloor`$ NOTs inclusive.

Both floor arguments defining $a$ and $t$ are at least one, so

```math
B\ge\frac v8\frac{v}{24h}=\frac{v^2}{192h}\ge\frac n{96h}.
```

For each budget take

```math
h=\min\left\{\left\lfloor\frac{v}{12}\right\rfloor,
\left\lfloor\frac{n}{96\cdot2^q}\right\rfloor\right\}.
```

When $h$ reaches the seed threshold, the capacity gives $`2^q\le B`$. This supplies the second term of (1), uniformly in $q$. If $h$ is zero or below threshold that term is bounded by a constant. At every budget all $n$ native variables are essential, by deleting one edge of an otherwise isolated $k$-clique. A connected output cone with $n$ inputs requires at least $`n-1`$ binary gates by counting wires. This proves (1).

A monotone DNF listing all $k$-sets costs $`2^{O(v)}`$. With $`2^q`$ disjoint blocks the smallest has at most $`n/2^q`$ different bits even allowing repeated positive labels. Its monotone DNF costs $`2^{O(1+n/2^q)}`$. These cap the logarithmic size lower bound available from requiring every block to be hard individually. Thus (1) attains that scale when $`n/2^q\ge\log_2 n`$. It does not imply a matching upper bound in the intervening budget range or resolve unrestricted circuit hardness.

## Lineage and verification

* [Bodlaender, Jansen and Kratsch, Theorem 11, pp. 7–8](https://arxiv.org/pdf/1011.4224#page=7) and the [longer version, pp. 13–14](https://arxiv.org/pdf/1206.5941#page=13) use independent instance selectors in a CLIQUE cross-composition. Their selector adjacencies also encode absent edges. Here a leaf names a possible matching edge, so its single positive availability flag suffices. Replicating the leaf panel supplies a second index at the same density.
* [Claude, note 000153, Corollary 5.1, p. 20](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000153-matching-monotone-exponential/matching-monotone-exponential.pdf) uses compatible partial matchings with conjunctions on clique edges. Equation (2) keeps compatibility constant and puts the test on a selector edge. [Thompson, Lemmas 5–6 and Proposition 3](https://zenodo.org/records/25165298/files/Negation_Bounds_for_CLIQUE_via_Edge_Packing.pdf#page=3) gives the OR accounting, an affine packing with repetitions and a disjointness ceiling. [Artsemyeu's pinned theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L183-L234) already gives the near-logarithmic degree-dependent NOT bound. The claim here concerns a larger size exponent at smaller budgets. Priority remains open.
* [Star.lean](Star.lean) checks edge symmetry and (2) for arbitrary slot sets and destination maps. A clique is indexed in arbitrary order by a type with one place per row and filler and one selector place. Given an exhaustive duplicate-free list of this finite type and one row, `Star.projection` proves saturation and recovers one selector, one panel and a present injection, or constructs the clique in reverse. [Counts.lean](Counts.lean) checks room, capacity and the choice of $h$ given $`2n=v(v-1)`$. All five printed declarations passed Lean 4.19.0 with `--trust=0` using only `propext`, `Classical.choice` and `Quot.sound` or subsets. The identification with unordered input wires, interpretation of a full injection as a perfect matching, external seed, extraction and asymptotics remain hand or imported arguments.
* [checks.py](checks.py) compared exact supports for 510 host and parity combinations through three rows, including 404 with redundant edges. It also tested all 65,536 flag assignments on four two-row blocks, ten faulty witnesses and 37,545 integer capacities. From this directory use `python3 -B checks.py` and `lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Star.lean`, then the same Lean command for `Counts.lean`.
