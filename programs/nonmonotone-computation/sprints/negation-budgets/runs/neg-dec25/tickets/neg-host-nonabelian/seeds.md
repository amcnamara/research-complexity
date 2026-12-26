# One physical graph for the large jump

Use [the cycle example and its masks](lines.md). Fix $`d\ge4`$ throughout. At each of its $d+1$ scales, a single simple bipartite graph of bounded degree on the tagged data supports **all** classes simultaneously. The graph retained on each class expands and has exponential exact monotone cost for PM and for EVEN on independent edge bits. We prove these statements separately. In particular, a large subgroup alone would not give the seed claim.

## A fixed list of primitive permutations

First omit tags. Use $p=(y,s,t)$ as the physical point, with $`x=y\tau(s,t)^{-1}`$. At each mask take the following symmetric list of letters. Make a letter for a disabled coordinate the identity. All letters remain in the list, with multiplicity.

* Toggle an active $S$ bit at fixed $x,t$. In $y$ this right multiplies by the corresponding transvection if selected, and otherwise leaves $y$ unchanged. In characteristic two, both directions give the same involution.
* On the torus in an active $S$ axis use the [eight unit shears](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L95-L108). Their action preserves $y$.
* Toggle an active selector bit or cycle the finite selector $b$ by one in either direction, keeping $y,s$ fixed.

Add an equal number of identity letters for laziness. The common alphabet $`\mathcal A`$ depends only on $d$. All enabled edges are present in the full-mask list, and idling is available there too. At a given mask, all classes are isomorphic with the same action of the letters. Left translation identifies group cosets. Complementing the entire bit string $u$ preserves the selected index and interchanges the two possible frozen selector values. The frozen $S$ fields have no effect on active multipliers.

**Gap.** On the points of any class, compare this walk to the product walk that updates one factor at a time. The factors are the coset with its lazy elementary generators, each free bit, each free torus with the lazy shear walk, and the finite selector cycle. Give each factor a fixed positive share bounded below in terms of $d$. The coset gap was proved [using property (T)](lines.md#two-bounded-subgroups-with-a-large-join), and the [pinned two-sided bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L366-L375) for the nonlazy torus is $23/24$. Tensoring eigenbases gives a uniform positive gap for this product walk.

A pure $S$ bit toggle is realized by going to a dummy selector, toggling, then restoring the selector. To multiply the group coordinate by a desired generator, move the selector to the required position and index, toggle the relevant bit, move to a dummy, toggle back, and restore the original selector. An index is available in either frozen slice. Selector changes cost boundedly many steps, even with one bit frozen. All other product operations are already primitive. Hence every product edge has a path of length bounded in terms of $d$ inside the class. A vertex sees bounded congestion, since origins of paths through it lie within a fixed radius in a bounded-degree graph and each origin has boundedly many requests. By Cauchy–Schwarz along the paths, the product Dirichlet form is at most a fixed multiple of the primitive one. Here both use uniform measure and every positive primitive transition has probability at least $`1/|\mathcal A|`$. This proves a uniform primitive gap. Laziness bounds the absolute mean-zero eigenvalues away from one.

## A common hard graph before routing

Let $P$ denote the point set of one class before tags. Fix one integer $`k\ge1`$ such that the $k$-step primitive walk has absolute mean-zero norm at most $1/2$ in every class. Each word $w$ of length $k$ acts by a permutation $`\pi_w`$. The list is symmetric under reversing words and inverting letters.

By [the powered-walk estimate](https://github.com/amcnamara/research-complexity/blob/5c9a04ba3d3905f4db751036f4db1b940d21b918/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-scales/Slices.lean#L46-L76), sets of size at most $`|P|/9`$ have at least triple their size in neighbors, in either direction. Hence the [CF blow-up theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/BlowUp.lean#L102-L122) gives a common clone count $`t_0`$ and size threshold. They depend only on the word alphabet. Every class crosses the threshold for large $m$.

The [logical graph](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Pigeons.lean#L39-L62) has vertices $(p,b,j)$ on each shore with $`p\in P`$, a node bit $b$ unrelated to the selector, and clone $`1\le j\le t_0`$. Connect equal points with equal node bits across shores, for all clones. Also connect a left node $(p,0)$ to right nodes $`(\pi_w p,1)`$ and a left node $(p,1)$ to right nodes $`(\pi_w^{-1}p,0)`$, again with all clones. Erase repetitions. The identical labels give a perfect matching.

Separation costs more than $`2^{2|P|}`$ nodes in the CF model. Either predicate accepts every perfect matching and rejects every [surplus input](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Definitions.lean#L117-L126), since a union of components with one extra right vertex has odd order and cannot be perfectly matched. The logical degree is constant. An exact monotone circuit on the actual edge bits yields a separator by reading the corresponding pair inputs and wiring constants for the rest, adding at most $`O_d(|P|)`$ input and constant nodes. This is the [same model comparison](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md#from-the-promise-to-total-inputs) as for the earlier seed. Thus each logical predicate has exact monotone size $`2^{\Omega_d(|P|)}`$.

## Realizing the words by primitive edges

We separate data moves from tag changes. Properly color the point graph of nontrivial full-mask steps by a constant number $B$ of colors, writing $`\chi(p)`$ for the color. One choice is the tuple of all controller bits, the finite selector and the colors in fixed proper nine-colorings of the separate torus supports. Those supports have degree at most eight, and any nontrivial step changes one of the listed entries.

At each point use one left and one right original tag for each $(b,j)$. A name $`\lambda`$ specifies an ordered pair of original endpoint labels and one word of length $k$. For every name, position $`1\le i\le k`$ and color $c$ add two tags $`a_{\lambda,i,c}`$ and $`\bar a_{\lambda,i,c}`$. Put the first on the left exactly when $`\chi(p)=c`$, and the second on the opposite shore. Thus each point has the same full set of tags, with

```math
T=2t_0+k B(2t_0)^2|\mathcal A|^k
```

tags per shore. The shore itself is determined by point and tag. Join all left and right tags at a common point. For adjacent distinct points join equal tags whenever on opposite shores. This is one simple bipartite graph of degree at most $`T+|\mathcal A|`$. Every edge changes only the tag or takes a primitive step at fixed tag. At a chosen mask retain the local edges and the movements along the masked point graph. Each retained class has $`q=2T|P|`$ vertices. Isomorphisms of point classes extend to the retained graphs by permuting the color indices. The only color changes involved are fixed relabelings of frozen fields and possibly complementing the selector bits.

**Expansion.** First consider the comparison graph allowing every left tag at $p$ to reach every right tag at any primitive neighbor $p'$, including $p'=p$. On this graph use the symmetric stochastic walk that changes shores, takes the lazy primitive transition, and resamples the destination tag uniformly. On functions constant on tags at each point of each shore the two shore modes have eigenvalues those of the primitive transition and their negatives. The other modes have eigenvalue zero. Only the constant mode has eigenvalue one, with a uniform gap to the second largest eigenvalue. Applying the quadratic form to an indicator of at most half the vertices gives crossing transition weight at least a constant times the size of the set. Since each edge has weight at most one, this is edge expansion of the comparison graph.

For $`p\ne p'`$, use any fixed name and position with $`c=\chi(p)`$. The corresponding first tag is on the left at $p$ and on the right at $p'$. Thus any comparison edge uses at most two local edges at either end and one physical movement in between. Bounded radius and degree give bounded vertex congestion including endpoints. Every comparison crossing requires a physical crossing, so the retained class graph itself expands.

**Routing the logical edges.** For every logical edge choose one word carrying its left point to its right point, using the reversed inverse word for the inverse action and idle letters for an equal-point edge if needed. Let the trajectory be $`p_0,\ldots,p_k`$ and the name be $`\lambda`$. Join the original left endpoint to the original right endpoint as follows. Omit idle steps with $`p_{i-1}=p_i`$. At each remaining step set $`c=\chi(p_{i-1})`$. In order, insert the following four internal vertices, writing $`a=a_{\lambda,i,c}`$ for brevity.

```math
(p_{i-1},\bar a)_R,\quad(p_{i-1},a)_L,\quad(p_i,a)_R,\quad(p_i,\bar a)_L .
```

These pairs are linked by local edges between steps. The middle movement in each group of four is at fixed tag. With $r$ nontrivial steps the path has $4r+1$ edges, including a direct local edge when $r=0$.

The interiors are disjoint and use whole tag pairs. For a given name and position, each point is a departure at most once and an arrival at most once, since each word prefix acts by a permutation and a starting point with the same name determines the logical edge. If a point serves both roles, the departing pair uses its own color and the arriving pair uses the different color of a neighbor. Other names and positions have separate tags. Repeated points therefore cause no collision. Endpoints meet only with the bounded logical degree.

* Put the logical edge bit on the **first** edge of its path and fix the remaining edges high.
* Match each unused internal pair at its point by a fixed high edge. Fix every other physical edge low.

For PM, covering the internal vertices forces alternation. Either both endpoints use the path, requiring the input bit, or neither does. Both choices are realizable when the bit is high. This gives equivalence to PM of the selected logical edges. For EVEN, a high path connects its endpoints and adds an even number of vertices. With the first edge low, all $4r$ internal vertices attach to the right endpoint only, again an even addition. Unused pairs are even components. Component parity is therefore preserved in both directions.

This is a one-use substitution of logical bits plus two shared constants. It proves exponential monotone cost in $q$ for the retained class graph, whose own edge bits are independent. At any selected mask all classes are isomorphic and disjoint, and other host edges can be set low. This gives the finite conjunction of genuine hard copies for either predicate. It does not require a statement about arbitrary graph covers. The construction is existential, with no uniform generation claim or all-length assertion.

## Checks

[Transport.lean](Transport.lean) proves `Transport.uniform_seed` using the earlier general powered-walk lemma and CF. Its hypotheses are the permutation labels, size threshold and spectral bound on the power. The selector design, gap, physical expansion and restrictions above are hand proofs. [controls.py](controls.py) also checks 6,561 four-step routing layouts on four points with two colors, and both local matching signatures for odd lengths one through fifteen. The finite tests are independent of the proof for unbounded parameters.

Use the same [pinned scratch tree](masks.md#formal-coverage) with the two additional expander targets as for [the original powered walks](https://github.com/amcnamara/research-complexity/blob/5c9a04ba3d3905f4db751036f4db1b940d21b918/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-scales/slices.md#verification-and-prior-comparison). The commands start here and use the earlier source at its exact revision.

```sh
file="$PWD/Transport.lean"
export ELAN_HOME="$scratch/elan"
export LAKE_CACHE_DIR="$scratch/lakecache"
export LEAN_NUM_THREADS=3 MATHLIB_CACHE_DIR="$scratch/mathcache"
work=$(mktemp -d)
prior=5c9a04ba3d3905f4db751036f4db1b940d21b918
git show "$prior:./../neg-host-scales/Slices.lean" > "$work/Slices.lean"
cd "$scratch/frontier"
lake build CslibFrontier.Foundations.Combinatorics.Expander.Zigzag CslibFrontier.Foundations.Combinatorics.Expander.Tensor
lake env lean -R "$work" -o "$work/Slices.olean" "$work/Slices.lean"
LEAN_PATH="$work" lake env lean "$file"
```

The two gauge declarations checked by `#print axioms` use only `propext`. The imported power lemmas and the new matching specialization report only `propext`, `Classical.choice` and `Quot.sound` at Lean 4.38.0-rc2.
