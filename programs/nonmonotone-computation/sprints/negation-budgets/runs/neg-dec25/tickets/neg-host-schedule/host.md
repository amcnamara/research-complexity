# An advice-free sparse matching host with exactly the requested bits

For every positive edge budget $e$ we give a finite, simple bipartite graph of maximum degree three and exactly $e$ edges. The same elementary integer loops work at every length. Every edge is covered by a perfect matching. There is an absolute $`\lambda\gt0`$ such that for all large $e$ the graph has a union of components on which EVEN has monotone log size at least $`\lambda e`$. EVEN accepts a spanning subgraph when all component orders are even, counting isolated vertices. It is increasing, since adding edges only merges components. The same hardness and relevance statements hold for PM.

The point is the data used by the generator. A bare assertion of one hard graph at each length allows even [noncomputable choices](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/result.md#why-a-choice-of-host-is-insufficient-for-uniformity). The earlier [common blueprint](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/prefix.md#the-block-and-its-specified-matching) permits one finite table for a logspace machine. The construction here needs **no table, unspecified integer, test for hardness or search for essential variables**. The unknown constants occur only in the lower bound.

## Graph for a pair of indices

For each state count $`s\ge1`$ and word length $`h\ge0`$, put

```math
R=s9^h,\qquad c=s(5R-4),\qquad
z=\left\lfloor\sqrt{\left\lfloor e/2^{s+h+1}\right\rfloor/c}\right\rfloor .
```

Omit the pair when $z=0$. On each shore take old labels consisting of a point $(x,y)$ modulo $z$ and one residue modulo $s$. Use a nine-letter alphabet of the identity, the four [unit-shear moves](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L94-L102) and their inverses. The forward moves send $(x,y)$ to $(x+y+b,y)$ or $(x,y+x+b)$ with $b=0,1$. Each of the $R$ colors is a word of exactly $h$ letters together with a state increment. It gives a permutation $`\sigma_j`$ by applying that word to the point and adding the increment modulo $s$.

Use the [path split](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/DegreeThree.lean#L37-L53) of these colors. Each old label has ports $`0,\ldots,R-1`$ and links $`0,\ldots,R-2`$ on both shores. Join port $j$ at a left label $u$ to port $j$ at $`\sigma_j(u)`$ on the right. At each label join each link $i$ on each shore to ports $i$ and $i+1$ on the opposite shore. This graph is simple even if several words give the very same permutation. Their ports differ. Each port has one external edge and at most two link edges. There are $`(2R-1)sz^2`$ vertices per shore and exactly

```math
\big(R+4(R-1)\big)sz^2 = cz^2
```

edges, each with its own input bit. To obtain a perfect matching, use all external edges of one color $j$. On both shores pair link $i$ with the opposite port $i$ when $`i\lt j`$ and port $i+1$ otherwise. These matchings together cover every edge.

Take disjoint unions over the pairs. The total edge count is at most $e$ because $`\sum_{s\ge1,h\ge0}2^{-s-h-1}=1`$. Append one isolated pair per unused bit. Concatenate blocks in increasing $s$, then increasing $h$, then the isolated pairs. [palette.py](palette.py) specifies all within-block vertex and edge orders, including least-significant digit first for the words. The loops need only $`s+h+1\le\lfloor\log_2 e\rfloor`$ and may include zero-size boundary cases. Base-nine counters, products, divisibility tests and integer square roots on polynomially bounded quantities use $`O(\log(e+2))`$ space. The generator emits edges without storing the graph.

Any edge in any block extends to a perfect matching of the whole graph by completing the other blocks. With exactly that matching high the output accepts. Deleting the chosen edge leaves two isolated vertices and makes both EVEN and PM reject. This also applies to a fresh isolated pair.

## Why a hard block is present at every large length

Use the external cslib-frontier development at `377e003c2f0a2316cacab66131eab604dc40ad76`, December 25, 2026, with the [prior source and verification record](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md#sources-and-versions). The relevant premise is upstream of the existential degree-three theorem. By [expansion of the walk](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Expander.lean#L124-L134), [blow-up hardness](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/BlowUp.lean#L102-L122) and [the finite description](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Explicit.lean#L38-L69), one nonempty finite state set and one finite table of word and state permutations work on every sufficiently large square torus. On side $z$ their union requires more than $`2^{2z^2}`$ monotone circuit nodes to separate perfect matchings from subgraphs with a closed union of components having one more right vertex than left.

Take $s$ to be that state count and $h$ the maximum word length. Number the states by residues. For **each edge** of that union, pad its word by identities, then use the increment taking the source state to its prescribed destination. An arbitrary shuffle need not be a single translation. The increment can differ by edge because containment of edge sets suffices. Separation hardness passes to the larger union by restricting the input domain. Apply [the split theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/DegreeThree.lean#L119-L124) **after** this containment. There is no need to embed a smaller port path into a larger one.

This pair occurs with $`z^2=\Theta(e)`$ at every sufficiently large $e$. For example $`z=\lfloor\sqrt{e/(2^{s+h+1}c)}\rfloor`$ and the floor of a real at least one is at least half that real. The fixed pair need never be found. On the corresponding split block alone, with $`a=cz^2`$ actual input edges, any zero-NOT test of size $k$ for EVEN or PM must satisfy

```math
2^{2z^2}\lt a+k+2 .
```

Indeed a perfect matching gives components of size two. The closed surplus union has odd order, so some component has odd order and no perfect matching is possible. Apply [`Host.seed_cost`](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/Stock.lean#L11-L35) with one position per edge. This charges all $a$ inputs and two constants. To expose this block in the whole seed set every edge elsewhere high. Every other block has a perfect matching. Neither this choice of block nor those constants are needed to generate the language or its upper-bound circuits.

## Checks

[Universal.lean](Universal.lean) checks identity padding, containment using arbitrary numberings and `universal_split`, including the external separation premise and the split. Finite words have $`9^h`$ choices, so a numbering of words and increments exists at $R$ colors. The count, uniform enumeration, matching witnesses, geometric shares and predicate interpretations are hand arguments. Run `python3 -B check_palette.py` from this directory. [The checks](check_palette.py) covered 26 blocks, including coincident moves, and 557 exact seed lengths. They do not test a numerical hardness threshold.

In the [pinned scratch environment](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md), take `scratch` to be absolute. Starting here, run

```sh
file="$PWD/Universal.lean"
export ELAN_HOME="$`scratch/elan" LAKE_CACHE_DIR="`$scratch/lakecache"
export LEAN_NUM_THREADS=3 MATHLIB_CACHE_DIR="$scratch/mathcache"
cd "$scratch/frontier"
lake env lean "$file"
```

Lean 4.38.0-rc2 passed. The axiom report lists `propext`, `Classical.choice` and `Quot.sound`.
