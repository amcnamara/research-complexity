# A depth hierarchy on degree-three bipartite assignment

There is a stronger adverse control than iterating the [complete sections](depth.md). Keep a sparse graph at intermediate levels. This changes the order needed per level from quadratic in the remaining order to **linear** in it for fixed word length.

## Exact test

Use the [same model](depth.md#model-and-descent) of arbitrary real affine gates and finite maximum gates with arbitrary reuse. Depth counts maximum gates along paths. The budget $B$ sums $\binom f2$ over all physical maximum gates of arity $f$. Write $H(G)$ for the hull of perfect matchings of a graph on its own edges.

**Candidate.** For all $d,L\ge1$ there is a simple bipartite graph of maximum degree three with

```math
 E=4(7L+1)^d,\qquad n=4+\frac{6}{7}(E-4)
```

edges and total vertices respectively. Its assignment support has a depth $d+1$ computation with $O(E)$ gates, slots and unit signed coefficients. At depth at most $d$ it needs $`B\ge 2^L`$, even with unrestricted real coefficients. This lower bound holds also for the support after adding **any** polytope in these coordinates. The ordinary description has $E$ nonnegativities, $n$ degree equations and $O(E\log E)$ indexed bits. These costs are for the face on its own coordinates. A dense face mask in the complete graph uses $`O(n^2)`$ bits.

In particular, for each fixed $d$, the bound is $`\exp(\Omega_d(E^{1/d}))`$. The direct hierarchy holds even for exact agreement on the unit cube. For the latter statement about assignment itself, take the derivative at the all-half vector, where every matching ties. Rescale by $2/n$ if desired. The scaled function on this cube has range $[0,1]$ and Euclidean Lipschitz constant at most $\sqrt{2/n}$, since each matching has $n/2$ selected edges. There is no reliance on a narrow input precision promise in this exact argument. The common-addition version here uses all real scores.

## Expanding one edge

Replace each edge $e$ of an old graph by a chain from one of its ends to the other. Use $L+1$ single connector edges. Between successive connectors insert a slot consisting of two internally disjoint three-edge paths with the same ends. Number the alternatives zero and one. Vertices of different replacements are private except for the original ends. The replacement uses $7L+1$ edges and $6L$ private vertices. Old degrees are unchanged. The private degrees are two or three. All routes across it have odd length, so a bipartite graph stays bipartite. Starting with a square and expanding $d$ times gives the claimed formulas by summing the geometric series of edge counts.

Within a three-edge alternative, both outside indicators equal some $a$ and the middle is $1-a$. At one slot, calling the connector indicators $p,q$, the two remaining matching equations are

```math
 p+a_0+a_1=1=q+a_0+a_1 .
```

Thus connectors on the whole chain have the same value $`x_e`$. The original vertices require exactly a perfect matching in these old indicators. For $`x_e=1`$ every middle edge is selected, with one possible completion. For $`x_e=0`$ choose exactly one alternative per slot to use its outside edges. Before imposing restrictions the number of complete matchings above a given old matching $M$ is

```math
 2^{L(|E_{\rm old}|-|M|)}.
```

Every one of those matchings has **its own** class in the [triangular host](geometry.md). The count concerns forgetting new matching coordinates, with no multiplicity over a full matching.

For a word $`w\in\{0,1\}^L`$ forbid the first edge of the alternative different from $`w_j`$ at slot $j$ **on every chain**. Use the negative sum of the forbidden indicators. All old matchings attain zero by unique continuation. In the resulting face the first connector on each chain projects to the corresponding old coordinate. All other edge values are constants, that coordinate or its complement. This gives an affine inverse and preserves every tied reading by score substitution, including every prefix reading under the [matching endpoint map](fibers.md). At each successive restriction there is again one completion. The unprojected $n$-vertex host still has the original local geometry.

A nonzero displacement in this face varies some old indicator by $a\ne0$. On that edge at each slot the first edges of the two alternatives have displacements $-a$ on the word's choice and zero on its opposite. So one changing edge reads out every letter. The $`2^L`$ face direction spaces meet pairwise only at zero, including for real linear combinations of differences. The two spaces could share positions with equal **constant** entries. These entries give no displacement.

## Upper and lower comparisons on one fixed face

For a chain let $`C_e`$ be the sum of connector prices and $`D_e`$ the sum of both middle prices over all slots. In each slot $j$ let $`g_{ejb}`$ be the two outside prices of alternative $b$ added together minus its middle price. With $`x_e=1`$ the unique score is $`D_e+C_e`$. With $`x_e=0`$ the best score is

```math
 t_e=D_e+\sum_j\max(g_{ej0},g_{ej1}).
```

The tied choices for an unused edge form the product of the slot argmax sets, even for negative gains. A used edge has no branch choice. The full support is the sum of the $`t_e`$ plus the old support on prices $`D_e+C_e-t_e`$. All its winners are obtained from **all** old winners at these prices with the indicated completions. This is a structural identity for this sparse assignment control. The square costs one binary maximum. Each expansion adds one layer of simultaneous binary maxima and a linear number of signed additions in the expanded edge count. Summing over layers gives the upper bound with shared intermediates. The indices cost $O(E\log E)$ bits. For $b$-bit integer prices each induced price is a difference of two sums of prices in the underlying disjoint replacement of its edge, by conditioning on the edge state. This bounds their bit lengths by $O(b+\log E)$. The accumulated partial sums of offsets also fit this scale, even allowing an additional factor $d$ in magnitude.

For the direct lower bound, if $`B\lt 2^L`$, apply the [one-layer descent](depth.md#model-and-descent) to the $`2^L`$ faces. If the target is $H(G)+T$, choose the normal using the **assignment** faces and the computation of the sum. The derivative is then the smaller assignment support plus the support of the projected exposed face of $T$. No bound is needed on $T$, and exposure can leave ties of any dimension on $T$. Repeat for $d$ levels. The square plus a nonempty summand is never a point. Its support cannot have depth zero. These arguments use exact real inputs and no randomness.

## Complete assignment and matching consequences

A graph with a perfect matching gives a face of the complete matching hull by forbidding missing edges and fixing all unused vertices in pairs. The bipartite graphs give faces of complete assignment the same way. This initial restriction and projection onto graph edges costs no additional depth or comparisons by the derivative rule. The number of available rows at the matching endpoint, or the number of rows per side of assignment, is now $N$.

* For fixed $d$ choose $`L=\lfloor c_d N^{1/d}\rfloor`$ for a sufficiently small positive constant. The new bound $`\exp(\Omega_d(N^{1/d}))`$ holds on both complete families and survives any common addition. At $d=1$ the [factorial bound](depth.md#complete-sections) is stronger for the target itself.
* With $`B\le N^a`$ choose $`L=\lceil(a+1)\log_2 N\rceil`$ and $d=\lfloor\log N/(2\log(7L+1))\rfloor$. The expanded graph has at most $4\sqrt N$ edges and fits for large $N$. This forces $\Omega(\log N/\log\log N)$ maximum depth. The sparse graph by itself admits a linear-size computation within one level of the excluded depth.
* For **complete perfect matching** $`M_N+Q=R`$ with $`r_+`$ positive inequalities, apply the second case of descent to $`h_Q`$. Start with the complete graph on even $\ell\ge4$ vertices in place of the square. The edge count is $`\binom{\ell}{2}(7L+1)^d`$ and the total vertex count is no larger than this. A depth of at most $d$ with $`B\lt 2^L`$ forces $`r_+\ge\mathrm{xc}(M_\ell)`$. At polynomial $`r_+,B`$, take even $\ell$ of order $`(\log N)^2`$ and the previous $L,d$. The graph still fits and [Rothvoß, Theorem 1](https://arxiv.org/pdf/1311.2369#page=3) gives a contradiction. For fixed $d$ take $L$ and even $\ell$ each a sufficiently small constant times $`N^{1/(d+2)}`$, rounded down. Then $`\max(r_+,B)\ge\exp(\Omega_d(N^{1/(d+2)}))`$. The upper comparison above starts from a square and makes no linear-size assertion for the complete base.

These matching restrictions also occur on **both** mixed projections, by fixing all bits to zero, reserving an even linear number of rows for matching and sending unused rows to a fixed exit. Pair indicators are retained. No path here is added to a marked loop. Replacing a pair by many row choices uses rows of the same preselected dictionary with the same quadratic physical cost and unique classes. Every argument survives the XOR change with singles by the transpose rule. An arbitrary linear lift can use a different representation. The low cost of assignment itself rules out inferring high ordinary cost from these depth tests.

## Related arguments and checks

The exact descent is from [FACE](../face-transfer/directions.md). [The simultaneous folded polygon test](../deep-summand/depth.md) at `bb5e533ce46c6439ec5c783fd82d2e5d04d83891` obtains a stronger rate in the size of an **added** lift, robust under convex addition by a line test. Here no addition is needed. The graph itself is bipartite, binary and has maximum degree three. [Safran, Theorems 3.1 and 4.1](https://arxiv.org/pdf/2608.23877#page=7) already gives exponential adjacent-depth separations for ReLU networks, including distributional approximation and an exact cube comparison at specific depths. This argument concerns matching supports, arbitrary finite maxima with the slot-pair charge, a sparse graph at each level and an optional second term given by a lift. It makes no general priority claim for depth hierarchies.

[Branches.lean](Branches.lean) checks existence and uniqueness of each forced slot, propagation through every length and recovery of the whole word from the branch displacements. The first three proofs use `propext` and `Quot.sound`. The last also uses `Classical.choice`. Use the [pinned Lean command](rank.md#verification) with `Branches.lean`. The projection from the full graph, circuit descent and growth rates are hand arguments.

Run `python3 -B programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/local-classes/branches.py`. The [check](branches.py) exhausts $256$ and $32768$ edge subsets of one- and two-slot chains with three and five valid patterns respectively, with all boundary states admitted for testing. It checks $1296$ local signed tie cases and second-level expansions of the square for $L=1,2,3,5$ after a one-slot first stage. The $32$ words at $L=5$ yield $704$ distinct displacement supports on the eight old matchings, none shared across words. There are $25$ score probes per word, including the full tie.
