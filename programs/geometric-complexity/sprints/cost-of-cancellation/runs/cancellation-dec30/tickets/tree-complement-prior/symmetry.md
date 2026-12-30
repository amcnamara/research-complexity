# A cubic obstruction from vertex relabeling alone

Let $P$ be the spanning-tree polytope on $`K_N`$, $`m=\binom N2`$, and $`P+Q=R=\Pi_m`$ the [unit complement identity](paths.md). Fix one root and put $`n=N-1\ge16`$. For each permutation of the $n$ other vertices, require some affine automorphism of the extension inducing that relabeling under its projection. The extension can be unbounded and need not come with a specified group action. Count inequalities, allowing free equations.

**Candidate.** For **each** of $R$ and $Q$ every such lift has at least

```math
 L\binom n2\ \text{ inequalities},\qquad L=\left\lfloor\frac{n-4}{4}\right\rfloor .
 \qquad (1)
```

The same lower bound holds after any common addition $H$ invariant under these relabelings for which, in each edge order, some point of $H$ simultaneously maximizes every prefix sum. This last condition holds if the braid fan refines its normal fan, by continuity from the interior of each chamber. No readout of ordered pairs, paths or trees is required. Other redesigns are addressed at the end.

**Why the group matters.** [Pashkovich, v3, Theorem 7](https://arxiv.org/pdf/0912.3446v3#page=9) ([journal](https://doi.org/10.1287/moor.2014.0659)) gives $`\binom m2`$ under the full symmetric group on the $m$ permuted items. Here the group can be much smaller, acting on **vertices** and hence on incident pairs. [Pokutta, v2, Theorem 1.1](https://arxiv.org/pdf/2606.17017v2#page=2) concerns the tree polytope $P$. The issue here is to force a cost on the other two images without transferring a bound through subtraction.

## 1. From a lift to row coefficients

Take $X$ to be either tested image. For an edge set $S$ define

```math
 s_S(x)=h_X(\mathbf1_S)-x(S).
```

If a lift has $b$ inequalities there are at most $b$ nonnegative factors with

```math
 s_S(x)=\sum_j u_j(S)v_j(x),\qquad
 u_{g j}(g S)=u_j(S)\quad(g\in\mathfrak S_n).
 \qquad (2)
```

The group acts on the indices. For the column values choose one lifted preimage of $x$ and keep it across all rows. We do not need the column choices to respect the group.

Here are details for arbitrary affine automorphisms. In the affine hull use a single slack for each facet. Farkas' lemma expresses each pulled-back inequality as a nonnegative combination of these slacks plus a nonnegative constant. Tightness makes the constant zero. Every slack used with positive coefficient is bounded on the entire extension since the projected image is bounded. Keep all bounded facet slacks, normalizing each to supremum one. An automorphism permutes them exactly, as a facet determines its slack up to positive scale.

All compatible pairs of a vertex permutation and an induced permutation of the bounded slacks form a finite group projecting onto $`\mathfrak S_n`$. Average the row decompositions over this group. The coefficients for a given row are now constant on each orbit of the kernel of the projection. Sum the slacks in each such orbit, keeping their common coefficient. The quotient acts on these orbits and gives (2). This proves the reduction even if the original automorphisms were chosen independently.

## 2. Small orbits see at most two labels

Assume $`b\lt L\binom n2\lt\binom n3`$. Each stabilizer in (2) has index below $`\binom n3`$. The small-index theorem gives a set $W$ of at most two labels such that all even permutations fixing $W$ pointwise stabilize the index.

For the precise dependency, [Kaibel, Pashkovich and Theis, v3, Lemma 20](https://arxiv.org/pdf/0911.3712v3#page=15) ([2012 article](https://doi.org/10.1137/110839813)) with parameter three gives at most **three** labels initially. A smallest such $W$ is unique. For two choices of size at most three the alternating groups on their complements generate the alternating group on the union of those complements. Indeed the complements share at least two labels. The three-cycles on those two fixed labels and each other label of the union generate its alternating group, as can be seen by conjugation to get the cycles through the first label. Thus the intersection is also a choice. The stabilizer must preserve the smallest $W$ setwise, so the orbit has size at least $`\binom n{|W|}`$. This excludes three. Compare the strict-index statement in [Pokutta, Theorem 2.3](https://arxiv.org/pdf/2606.17017v2#page=7).

Call this smallest set the support of the index. Relabeling transports it. An index supported on a pair therefore has at least $`\binom n2`$ translates.

## 3. Prefixes with two four-vertex cliques

Include the full root star in every set below. Among the other $n$ vertices choose $`4(j-1)`$ retired vertices at stage $`1\le j\le L`$. Include all edges incident to them. On eight other active vertices take two disjoint four-vertex cliques and no further edges. Refer to these edge sets as stage $j$ rows. Each stage is one orbit.

For a factor index supported on two active labels, its coefficient on these rows depends only on whether the two labels are **together** or **apart** in the active cliques, once the stage and the factor orbit are fixed. Indeed any two placements of the same kind can be mapped to one another while fixing the two labels individually. Correct parity if necessary by exchanging two unmarked vertices of a clique. Then use (2) to transport between indices in the same orbit. Denote the apart coefficient for orbit $o$ at stage $j$ by $`A_j(o)`$.

Fix a target stage $i$. We may choose a different column for each target, using the same factors. Mark four vertices $`a,b,c,d`$. At each earlier stage $`j\lt i`$, put $`a,b`$ in one clique and $`c,d`$ in the other, adding two fresh vertices per clique. At the next stage retire those four extra vertices. At stage $i$ put the four marked vertices together and the four fresh ones together. These rows are nested. Every lost clique edge meets a newly retired vertex, and $`ab,cd`$ persist.

Order the star first and then the successive differences of the nested sets. The four edges $`ac,bd,ad,bc`$ are all new at stage $i$. Place them consecutively in that order there. Extend to a full order. For $R$ take the point with descending levels, and for $Q$ subtract the greedy star. Both points maximize every prefix. In either case the levels on the nonstar edges are the same descending permutation.

## 4. Why a fresh orbit is needed at every stage

Keep the retired vertices and active eight at stage $i$. Hold two fresh vertices on each side and place $`a,c`$ on the first side, $`b,d`$ on the other. Form four rows $`S_{00},S_{10},S_{01},S_{11}`$ by independently toggling the transpositions $`(a\,b)`$ and $`(c\,d)`$. Take the signed combination with coefficients $`+1,-1,-1,+1`$ in this order.

All four support values coincide by symmetry. In the combination of incidence vectors, an edge must meet both transposed pairs to survive. The vector left is $`2v`$ with

```math
 v=\mathbf e_{ac}+\mathbf e_{bd}-\mathbf e_{ad}-\mathbf e_{bc}.
```

Hence the combination of slacks is $`-2v\cdot x=-8`$ for the chosen consecutive levels.

For the common-addition version, use two strict prices with the four edges consecutive, ordering $`ac,bd`$ above $`ad,bc`$ in the first price and reversing the groups in the second. Choose them with difference a positive multiple of $v$, using identical small offsets within the groups. The two orders have the same designated prefixes. In $H$ choose the simultaneous prefix optimizers $`y^+,y^-`$. They optimize the respective prices by the prefix expansion, so $`v\cdot(y^+-y^-)\ge0`$ by adding the two optimality inequalities. The corresponding difference for the original image has strictly positive dot product with $v$. Therefore at least one of the two sums still gives a nonzero combination of slacks. Use that column.

By (2) some index with positive column value has a nonzero signed combination of row coefficients. If its support misses one transposed pair, toggling that pair cannot change its coefficient. To see this for an odd transposition, compose with a swap of two vertices outside the support within a clique of the source row. This even permutation fixes the support pointwise and produces the toggled row. Thus the index sees one of $`a,b`$ and one of $`c,d`$, and nothing else.

For this index the together coefficient at stage $i$ vanishes by tightness of the target prefix and nonnegativity. Its apart coefficient must be positive by the nonzero combination. At **every earlier stage** the two support labels were apart, and tightness there forces the apart coefficient to vanish. This yields an orbit $`o_i`$ with

```math
 A_i(o_i)\gt0,\qquad A_j(o_i)=0\quad(j\lt i).
```

The $L$ orbits are distinct. Each costs at least $`\binom n2`$ indices. This contradicts the assumption on $b$, proving (1).

## Boundary and checks

The [path formulation](paths.md) is vertex symmetric. For a relabeling let $B$ act on zero-sum vertex vectors written with the root row dropped, and let $D$ be the signed edge permutation accounting for the fixed orientations. Then $`AD=BA`$ and $`Z\mapsto DZB^{-1}`$ sends $`ZA`$ to $`D(ZA)D^{-1}`$. Absolute off-diagonal entries and diagonal entries permute as required. Permute the pair allocations without signs. Thus a symmetric upper bound of order $`N^4`$ is available. The positive side also has a symmetric upper bound of this order by splitting one unit per edge pair, using nonnegative shares, and adding one to each total. This projects to $R$ since every price allocates each pair to the higher priced edge, splitting arbitrarily at ties.

Two distinct restrictions are necessary for this argument. The cheap sorting lift of $R$ evades (1) by breaking vertex symmetry. Even within symmetric common additions, the sum of the segments $`[0,\mathbf e_f-2\mathbf e_g]`$ over all distinct ordered edge pairs can destroy simultaneous prefix maximization. On any two strictly nested nonempty prefixes choose $f$ in the first and $g$ in the difference. The indicated segment has opposite unique winners, and any decomposition of a common winner would have to optimize each segment for both prices. The failure concerns the proof. A full change of pair can instead use $`Q'=\{0\},R'=P`$, eliminating the negative cost entirely. No lower bound for that new negative image, an arbitrary asymmetric lift of $Q$, or a scalar circuit follows from (1).

[Exact checks](stages.py) use $`n=16,17,24,32,48`$, with $`29`$ target orders, $`121`$ tight prefixes and all $`35`$ unordered active splits per target to distinguish the pair patterns. The four-row difference is $`-8`$ each time. [Lean 4.19.0](Stages.lean) proves `TreeStages.count`, the orbit count from nonnegative tight sums, a nonzero contrast, the stated detection conditions and enough injective translates. It reports `propext`, `Classical.choice` and `Quot.sound`. The small-index input, row reduction, graph construction, detection hypotheses and extension to common additions are outside Lean. Independent review and priority are open.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/tree-complement-prior
python3 -B "$d/stages.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "../$d/Stages.lean")
```
