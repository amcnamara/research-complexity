# Disjoint blocks of one planted clique against pairs of vertices

In the [native model](cover.md#model-and-conclusion) write $`s=\lfloor N^A\rfloor`$, $`\delta=N^{-B}`$. For any fixed $`A,B\gt0`$ the complete-board matching bound below gives $`K=\Theta_{A,B}(v/\log N)`$ pairs at price $s$ and gap below $`\delta`$. Each forward substitution uses only one block of $2h$ vertices, a planted clique versus a complete multipartite graph with classes of size two. The others give fixed context. Every marginal is uniform on **one** full vertex orbit, and every reverse link has zero drop.

For $`A\ge4`$ this order is sharp in the disjoint geometry with equal block sizes described below, even if only the final orbit comparisons have to work. The upper bound uses a positive test after all placements have been hidden. The block construction escapes [the planted-position bound](groups.md) since old blocks can survive in the core.

## A source promise with no colour imbalance

On $2h$ vertices, $`h\ge2`$, let $P$ have an $`(h+1)`$-clique and isolates. Let $Q$ be the complete $h$-partite graph with two vertices in each class. Equivalently $Q$ lacks exactly the pairs of one perfect matching. In what follows these letters also denote the uniform laws under all permutations of the $2h$ vertices.

Suppose a positive circuit $G$ accepts every $P$ and rejects every $Q$. Dualize by swapping AND with OR and swapping constants. On an input $X$ the new value is $`1-G(\overline X)`$ by induction on the gates. Take only $h$-by-$h$ bipartite graphs $X$, fixing both within-shore edge sets to zero. No wire is negated. Count the gates once with the original sharing.

* If $X$ contains a perfect matching, then $`\overline X`$ is a subgraph of a $Q$.
* Otherwise [Hall's theorem](https://doi.org/10.1112/jlms/s1-10.37.26) gives $j$ rows with fewer than $j$ neighbours. These rows and $h+1-j$ columns outside their neighbourhood form an independent set. So $`\overline X`$ contains a $P$.

Monotonicity implies that the dual decides perfect matching on the entire board. This is the complement argument in [Andrades, Lemma 5.1 and proof](https://arxiv.org/html/2611.41792v1#S5) at $`L=2h,\ k_{\rm source}=h+1`$, with $h-1$ vertices omitted from the plant. The **statement** there asks only to reject matching sizes below $h-1$. The same containment proof rejects size $h-1$ too because a cover of size $h-1$ still fits. This endpoint matters when substituting an exact matching lower bound. Compare the repository's [total dual restriction](https://github.com/amcnamara/research-complexity/blob/6714910b1ceeca9336ffedf3da5722d1865b4feb/branches/half-clique-on-the-complement-of-a-bipartite-matching-input.md#the-numbered-graph-and-both-polarities) and [earlier adjacent-rank comparison](https://github.com/amcnamara/research-complexity/blob/6714910b1ceeca9336ffedf3da5722d1865b4feb/branches/adjacent-matching-ranks-and-the-cost-of-a-half-clique-pairing.md#the-adjacent-rank-distribution).

[GLOBAL's construction](https://github.com/amcnamara/research-complexity/blob/9c86d220d4322ead1058b9b47dea084b0457990f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-single/native.md#a-balanced-pair-of-orbits-from-matching) also reaches the same length below. There the two shores remain complete, and padding makes every failed Hall rectangle have common dimensions, with $4h-2$ vertices for a board of side $h$. In the full group used here one can thin the positive to just its $h+1$ clique vertices. All Hall shapes then give the same positive orbit on $2h$ vertices.

## External premise and price

Use the complete-board part of [the December 2026 monotone matching manuscript, Theorem 1.1](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000153-matching-monotone-exponential/matching-monotone-exponential.pdf) as an external input. For some $`\kappa\gt0`$ and every sufficiently large $h$, the size required is at least $`2^{\kappa h}`$. The [pinned formal statement](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L108-L113) uses [unrestricted AND and OR with inputs counted](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Definitions.lean#L41-L89). A binary circuit of price $s$ after the restriction costs at most $`s+h^2+2`$ there. The file's [degree-three statement](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L93-L106) used by the mixed construction is a stronger premise. The pure pair only needs the full board. I inspected the statements and did not rebuild that external project.

For $`0\lt\delta\lt1`$ put

```math
L=\left\lceil 8((2h)^2+1)/\delta^2\right\rceil.
\qquad
Ls+2L^2+h^2+2\lt 2^{\kappa h}
\quad\Longrightarrow\quad
d_s(P,Q)\lt\delta.
\qquad (11)
```

Indeed, independently rewire any test of gap at least $`\delta`$ by $L$ permutations of the $2h$ vertices. Threshold the number of positive answers halfway between the two expected counts. For any fixed promised graph the error probability is at most $`\exp(-L\delta^2/2)`$ by Hoeffding. The union bound over at most $`2^{\binom{2h}{2}}`$ graphs allows a fixed choice. Unary counting costs at most $2L^2$. This is [orbit amplification as in Andrades, Lemma 4.1](https://arxiv.org/html/2611.41792v1#S4) with a coarse binary price. Taking $`h=\lceil C\log_2 N\rceil`$ with $`\kappa C\gt\max\{A+2B,4B\}+1`$ suffices eventually.

The same pair supplies the raw [balanced control](https://github.com/amcnamara/research-complexity/blob/f158767e549a98269cd9ced21f1a7b40a8a73080/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-invariant/law.md#why-observing-individual-columns-as-well-does-not-help). Use its $`p=\lfloor u^{1/4}\rfloor`$, $`u=\lfloor \sqrt v/4\rfloor`$, and let $h=p-1$. Add $k-p$ universal vertices. Among the $`m=v-k+p\ge 2h`$ residual vertices put the $2h$-vertex graph and leave the rest isolated within the residual graph. Every negative extends to the balanced $h$-partition of $m$ vertices by enlarging each class from size two and filling all cross edges. A positive has exactly the planted residual clique. Enlarging negatives, optionally thinning the yes to just a $k$-clique, and averaging labels preserve the bound. Here $`h/\log N\to\infty`$. [Both endpoints are forced](ends.md), so this **full** pair by itself cannot be part of any longer list. The original control also follows directly from [GLOBAL's elementary separator](https://github.com/amcnamara/research-complexity/blob/f158767e549a98269cd9ced21f1a7b40a8a73080/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-invariant/separator.md) by the same amplification and its larger padding.

## Keeping every intermediate law

Take $K$ disjoint blocks of size $2h$ with no edges between blocks. Add $`r=k-h-1\ge0`$ mutually adjacent fillers joined to the blocks. All spare vertices are isolated from everything. Require $`2hK+r\le v`$. For example, use $`K=\lfloor(v-k)/(2h)\rfloor`$ with the logarithmic $h$ above.

At round $i$ put $Q$ in the previous blocks and no edges inside the future ones. In block $i$ use first $P$ and then $Q$. Reaching threshold $k$ needs at least $h+1$ vertices in one block, and the planted block suffices. For each of these two positions choose the uniform law of the entire graph under the $v$-vertex group.

For a forward comparison freeze all other blocks in specific placements. Every relabelled host test restricts on the active block to price at most $s$. Apply (11) **inside** that block and average over the whole group. Every placement of each type yields its stated orbit law. In particular this proof does not require a circuit to know the active block. For the reverse link keep the completed $Q$ and add the next plant to the empty block. The same random permutation on these two graphs realizes inclusion with exactly the previous no marginal. No reverse price or gap loss is incurred. The forward edge increase is

```math
2h(h-1)-\binom{h+1}2=\frac{h(3h-5)}{2}.
```

Thus [the squared logarithm per literal pair](growth.md) is attained in order for fixed exponents. If the entire list must be chosen before the exponents, every positive schedule $`K=o(v/\log N)`$ works using $`h=\lfloor(v-k)/(2K)\rfloor`$. Then $`h/\log N\to\infty`$ and (11) holds eventually for every fixed $A,B$.

## A converse after relabelling

For a stand-alone planted block on $u$ vertices with a $p$-clique versus $`(p-1)`$-colourable negatives, one specific $p$-clique test has drop at least $`1/\binom up\ge2^{-u}`$ by averaging. Its price is at most $`\binom p2`$. Thus polynomially small source gaps already cost logarithmically many vertices at adequate price. This argument alone would leave a loophole if the comparison became weak **only after** averaging the whole graph.

Here is a positive circuit on the averaged graphs themselves. Allow $`K\ge2`$ disjoint blocks of a common size $u$, with arbitrary internal edges, $r$ joined fillers as above and spare isolates. Let $`2\le p=k-r\le u`$. The following price suffices for exact separation of the signs on this whole promise.

```math
O(2^{3u}v^4).
\qquad (12)
```

First, degree at least $r+u$ flags exactly the $r$ fillers. Indeed a filler has degree $`r-1+Ku`$, and any other vertex has degree at most $r+u-1$. A vertex is outside the fillers exactly when at least $r$ **other** vertices are flagged. Thus all the residual membership bits are positive on the promise. Keep only edges with both endpoints marked residual. This residual graph has closed neighbourhoods of size at most $u$. We need exactly a residual $p$-clique.

Choose a fixed family of at most $`\lceil 2^u(v+1)\rceil`$ colourings with $2u$ colours such that each subset of size at most $u$ gets distinct colours in some trial. Indeed a random colouring succeeds on a fixed subset with probability at least $2^{-u}$ by exposing one vertex at a time, and there are at most $2^v$ subsets. This is the usual [colour coding](https://math.haifa.ac.il/raphy/papers/color.pdf) argument.

For each residual centre, use its closed residual neighbourhood. All these membership bits are positive. For each colouring accept if **either** of the following holds.

* Some two distinct members have a common colour.
* The graph on occupied colours has a $p$-clique, using an edge when some two members of those colours have a residual edge.

Take the AND over trials, gate by residual membership of the centre, and OR over centres. Any genuine local clique passes every trial. In a trial injective on the neighbourhood there are no collisions and the graph on occupied colours is exact. Hence passing all trials implies a genuine local clique. The collision branch avoids testing absence of duplicate labels. At most $O(v^2)$ gates build one collision test and colour graph by ORs over pairs. Test all subsets of the $2u$ colours at cost $O(2^{2u}u^2)$. The stated bound follows including the centres, trials and degree counts.

For $`u\le\log_2 v`$ this is below $N^4$ eventually. Hence even a gap just below one at that price forces $`u\gt\log_2 v`$, so $`K=O(v/\log N)`$. For one schedule serving **every** price exponent, any infinite subsequence with $`u=O(\log N)`$ fails by (12) at a suitable fixed price. Consequently $`K=o(v/\log N)`$ is necessary in this geometry. The argument uses the identifiable fillers and a bound on **all** residual neighbourhoods. It makes no assertion of this order for unrestricted single-orbit lists.

## Checks

[Pair.lean](Pair.lean) proves the collision-or-clique equivalence from the existence of a separating colouring, and correctness of dual restriction given the two graph containments. Both declarations passed at trust zero with `propext`, `Classical.choice` and `Quot.sound`. Hall's theorem, gate counts, amplification and the lower bound are outside those proofs.

[pair.py](pair.py) compares the two inclusion certificates over all 66,064 boards of sides two through four. It checks 262,144 choices of a marked set, graph and colouring on four vertices, including 8,440 true local triangles that would fail their trial without the collision branch. It also checks the reverse inclusion, weights and filler flags over 200 packed rounds at both parities, and 775 extensions to balanced classes. Run from this directory.

```sh
python3 -B pair.py
~/.elan/bin/lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Pair.lean
```
