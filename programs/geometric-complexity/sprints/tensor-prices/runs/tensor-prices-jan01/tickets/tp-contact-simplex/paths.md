# A physical lower bound for path lifts, including arbitrary excess

CONTACT · [slack](../../../../../../OBLIGATIONS.md) · [direct prices](../../../../TRANSFER.md#1-the-actual-table) · author result, 1 January 2027.

Use $`r=\lfloor n/12\rfloor`$, $`k=3r`$, $`d=\binom k2=\Theta(D)`$. A directed $`s`$–$`t`$ path lift uses the convex hull of all directed paths between its terminals in an acyclic network, followed by an arbitrary real affine map. Charge one nonnegativity inequality per arc. Let $`a_{\rm path}(Q)`$ be the least such charge. This is also the uncapacitated single-source single-sink flow charge, allowing cycles in the presentation, by the reduction below.

**Physical results.** For any $Q$ in the actual ambient space, including all ties, changing optimizers, new cell vertices and losers,

```math
 a_{\rm path}(Q)+f(Q)\ \ge\ \Omega\left(\frac{r^4}{\log^4 r}\right), \qquad f(Q)\le\eta(Q)\le b(Q).                                              \qquad (1)
```

For **simplex containment** the path charge alone is $`\Omega(r^4/\log^2 r)`$. This stronger bound holds if, separately on each full winning cell, the word table admits an exact nonnegative factorization of width at most $`d+r^{1-\epsilon}`$ for fixed $`0\lt\epsilon\le1`$. Proper coloring, agreement between cells and the use of points in $P$ for the dictionary are all unnecessary for this second conclusion.

Here $f$ is fractional support, $`\eta`$ allows excess numerical products and $b$ is exact full-table width. Thus (1) already survives the cheaper support cost. It is a lower bound after all redesigns **within the path lift model**. Refitting by a completely general polyhedron may lower the actual $`a=\mathrm{xc}(Q)`$. I first give the two consequences that survive without this restriction.

## One exposed face with many distinct winners

Let $R$ be the polytope of pair readings. Given any list of at most $`r^C`$ real linear spaces, each of codimension at least $`\delta d`$ in those readings, use [the simultaneous restriction](directions.md#the-simultaneous-restriction) at `2e2a647e07ac3f50ff94697436a01aa85017322e`. Here $`C,\delta\gt0`$ are fixed. It gives a price $z$ tight on word columns indexed by every subset of $`m=\Theta_{\delta,C}(r/\log r)`$ bits. One representative label carries each bit, with at least $`r+2`$ zero fillers. A generic choice of $z$ excludes ties of distinct points whose difference belongs to a listed space, for any prescribed finite list of pairs fixed before choosing the generic probabilities. Take them to include the vertex pairs in the hull-of-sums representation of [the direction bound](directions.md), when testing one.

Write $W$ for the number of vertices of $`R_z`$ winning at prices with full-dimensional cells in $P$. Equivalently count the vertices in that face having a full-dimensional winning cell. They suffice to supply every maximum in a neighborhood of $z$ within $P$, by strict gaps to outside vertices and closure from the relative interior off distinct tie hyperplanes. Different projected vertices have different readings. Fix one original vertex above each. Retain all true contacts of those vertices in the test. Then

```math
 \begin{aligned} \log_2 W &\ge \Omega_{C,\delta}(r^2/\log^3 r) &&\text{if } f(Q)\le r^C ,\\[0pt] \log_2 W &\ge \Omega_{C,\delta,\epsilon}(r^2/\log r) &&\text{under the local exact width bound above.} \end{aligned}                                                              \qquad (2)
```

Allow increasing $C$ to accommodate the list size and cost simultaneously. In particular in the [hull-of-sums statement](directions.md) replace $W$ by $H$, since each summand has a unique projected winner at $z$. Each bound therefore applies to the number of **distinct lists of partial equation values** in every lift, under the corresponding contact premise. These consequences do not require a flow presentation.

### Fractional support at the chosen face

The smaller full subset table survives at $z$. Perturb toward any laws on subsets of the $m$ representative labels, padding each subset with fillers. The chosen columns then read the usual $`g(j)=(j-1)(j-2)/2`$ at the intersection size, multiplied in expectation by the common perturbation fraction. Use one sufficiently small positive fraction for every law. In particular we can implement inside this table every direct instance on $`3u\le m`$ labels with mask size $u$, by using only those labels and those mode $`01`$ words.

Take $`u=\lfloor m/3\rfloor`$ and $`l=\lceil K\log_2 r\rceil`$ with $K$ a sufficiently large constant depending on $C$. Use [OUTER's packing, Sections 1–2](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-outer/grid.md#1-mask-design) at `f158d26149798ca79c0526ac674b76ca22e4c86a`, with size parameter $u$ and local block length $l$. Its hypothesis $`u/l^4`$ sufficiently large holds. This gives $`N=\Theta((u/l)^2)`$ simultaneous positions. For every array $`I=(I_1,\ldots,I_N)`$ of subsets of $`[l]`$ there is one law on $u$-subsets. For each position $j$ and subset $Y$ of $`[l]`$ there is one word whose loss after perturbation is

```math
                              \alpha g(|I_j\cap Y|)
```

with the same positive $`\alpha`$. In brief, the two selectors test unequal slopes and the first unequal intercept digit with equal slope digit. Distinct blocks have at most one common data address. If present, that address excludes the second selector hit, so all foreign masks are tight. The balancing masks have a pin and at most one data hit. The individual marginals of the array laws are fixed. Padding to the larger mask size uses a common extra filler set, so perturbation preserves that property here. The prior construction supplies the entire packing. Only the support charge below and its use inside (2) are needed.

Assign each array to a maximizing vertex counted by $W$. Fix such a vertex. At each position $j$ project its assigned set of arrays onto $I_j$ and retain a realizing array for every value obtained. Restrict the *same* fractional cover at this original vertex to those rows and word columns of that position. By [the rectangle argument](directions.md#the-simultaneous-restriction), at most $`f\,2^l`$ disjoint pairs can occur, even with arbitrary fractional weights and at every tie. For the law

```math
                \Pr(J)=2^{l-|J|}/3^l,\qquad J\subseteq[l],
```

this projection has probability at most $`f(2/3)^l`$. Indeed the numerator counts disjoint columns. Use the independent product of this **one** law over the $N$ positions. The assigned arrays lie in the product of their projections. Their probability is thus at most $`(f(2/3)^l)^N`$ with no independence assumption on the assigned set. Summing over vertices proves

```math
           \log_2 W\ \ge\ N\big(l\log_2(3/2)-\log_2 f\big) =\Omega(u^2/\log r).
```

This proves the first bound in (2). The entire argument uses actual contacts. The prescribed zeros are the one-hit entries within a projected position, unaffected by other positions. The simultaneous test is also consistent with the usual freedom to interpolate a fractional cover from the new cell vertices.

### Exact local width at the same face

Write $`v=\lfloor m/3\rfloor`$. Restrict the logical bits to $v$ triples, setting unused bits to zero. Perturb toward arbitrary distributions on masks selecting one **representative** label in each triple, padded by the zero fillers. On the selected word columns, viewed as functions of the Boolean logical vector $Y$, every row of the original word table is a multilinear polynomial of degree at most two. This uses the *sparse* option of the direction construction. A label is either constant, a logical bit or its complement, since there are two states in each block.

On each of these perturbed rows the word loss at $`\varnothing`$ is the common perturbation fraction. For a triple $G$ and any subset $S$ of a different triple it vanishes at $`G\cup S`$, since the moving masks hit at one or two and the background is tight. Normalize the quadratic coefficients by the constant term. For the chosen moving distribution the normalized coefficient at each cross pair is its actual joint inclusion probability. This follows by expanding $`g(j)=1-j+\binom j2`$ on the selected representatives.

The following small observation allows **nonphysical** dictionary vertices. Suppose
```math
                  q(Y)=c+\sum_i a_iY_i+\sum_{i\lt j}b_{ij}Y_iY_j
```
is any nonnegative function of this form on the logical cube with all the indicated zeros. The following facts hold.

1. Every within-triple pair coefficient is zero. Compute its second difference based at another full triple. All four terms vanish.
2. Every cross coefficient is nonnegative. Compute that second difference based at a third full triple. Only the both-included value can be nonzero.
3. The sum of the coefficients between each two triples is $c$. Use the value zero on each whole triple and their union. In particular if $`c=0`$ every cross coefficient vanishes too.

The first two statements require at least three triples, which holds here. With $`c\gt0`$ all normalized cross coefficients lie in the unit interval.

Fix one full winning cell with an exact local dictionary of at most $`d+t`$ terms, $`t=\lfloor r^{1-\epsilon}\rfloor`$. Use the [coefficient section](../tp-contact/volume.md#a-bounded-section-for-every-exact-dictionary) at `7a35f1ed11b82c8938cae7462d7cb7d0b9386339`. Its hypotheses only require the word loss to be exact on this full cell. For clarity, take all nonnegative combinations of its nonzero dictionary columns in word space which equal a true linear word image of a pair vector of mass one, allowing vectors outside $P$. This is a bounded polytope in coefficient variables. Indeed a recession direction would give nonnegative pair coordinates summing to zero, hence the zero word image, impossible for a nonzero nonnegative combination. The linear word image has dimension $d$ by the pair words. It is in the span of the dictionary by full dimensionality. Thus cutting to this image and imposing mass one takes at most $`t+1`$ equations, and each vertex uses at most $`t+1`$ independent positive columns. There are at most
```math
                         N_t=\sum_{i=1}^{t+1}\binom{d+t}{i}
```
vertices, regardless of the optimizer cell's own vertices. If the factors had first been defined on the finite probability rows, one may interpolate them on the cell of that vertex, including at all its ties. For direct simplex containment alone one can simply use the simplex vertices as a local dictionary with $`t=0`$.

Restrict the section to the above word zeros. It is a face by nonnegativity, so adds no vertices. Every column combination there is still a quadratic on the logical cube because it belongs to the linear word image. All normalized cross readings therefore lie in the convex hull of at most $`N_t`$ points of the unit cube. Indeed the convex weights are reweighted by each vertex's constant term, divided by the mixture constant, exactly as in [the trace calculation](tangent.md#trace-directions-at-a-matched-price). Zero-constant vertices contribute nothing to these coordinates.

Retain two of three representative labels per triple for the cross coordinates. There are $`p=4\binom v2`$ such entries. The [two volume estimates](../tp-contact/volume.md#two-volume-estimates) give root volume at least $`c_0/\sqrt v`$ for a family of the true moving distributions and at most $`C_0\sqrt{\log(2N_t)/p}`$ per full cell. The lower estimate there concerns exactly these ternary choices with fixed marginals. The normalization has removed the common small perturbation factor. Taking a union over the $W$ vertices gives
```math
 W^{1/p}\ge c_1\sqrt{\frac{v}{\log(2N_t)}}.
```
Since $`v=\Theta(r/\log r)`$ and $`\log(2N_t)=O((t+1)\log r)`$, the logarithm of the right side is $`\Omega_\epsilon(\log r)`$. This proves the second part of (2). The argument needs exactness to place the dictionary in a low-codimension section. It does not extend that bound to weighted products with excess.

## Counting the partial equations in a flow lift

Consider a directed acyclic network with $`a_0`$ arcs and any prescribed integral net supplies of total positive part $`\tau`$, using nonnegative flows with optional integral upper bounds. Project by any real affine map to $Q$ or just to $R$. A common flow scale can be absorbed in the map. The argument also allows lower bounds by first subtracting them with the appropriate change in balances, when the resulting capacities and balances have the indicated integrality. Use $`\tau`$ **after** that change. Assume $`a_0\le r^{C_0}`$ for a fixed exponent. Remove unused isolated nodes.

Each vertex of the flow polytope is integral. A cycle in the undirected graph of nonintegral arcs permits a small signed circulation in both directions, contradicting extremality. A nonempty forest there has a leaf, contradicting integral balance at that leaf. Acyclicity of the directed network makes the polytope bounded. Each integral flow splits into $`\tau`$ unit paths from supply to demand, by following positive flow from a source of residual supply and ending at a residual deficit, then subtracting that unit. Equivalently use an extra common source and sink. Every vertex of the output polytope has such a preimage, fixed once.

Order the arcs by the topological order of their tails. Partition this list into consecutive groups of size at most $`\lfloor d/2\rfloor`$, using
```math
                             g=\left\lceil a_0/\lfloor d/2\rfloor\right\rceil
```
groups. Use the local images of the flow-balance kernels as the spaces in (2), projecting also to pair readings. Each has dimension at most $`d/2`$ and there are polynomially many. In each group a path uses a consecutive segment of itself. The group's balance contribution for that path is zero or given by the two endpoint nodes. With at most $`2a_0`$ nonisolated nodes, the number of possible lists for the generating preimages is bounded by
```math
                             H\le (1+4a_0^2)^{\tau g}.
```
Capacity constraints remain local when recombining the groups. The [lift interpretation](directions.md#the-simultaneous-restriction) and (2) therefore give
```math
 \tau(1+a_0/d)\ \ge\ \begin{cases} \Omega(r^2/\log^4 r) & \text{for polynomial } f,\\[0pt] \Omega(r^2/\log^2 r) & \text{for the stated local exact width.} \end{cases}                                                                \qquad (3)
```
At unit demand without capacities this proves (1) and the simplex assertion. Indeed if either term in (1) exceeds $`r^4`$ the claim is immediate, and otherwise the polynomial hypotheses hold. Under simplex containment or near-exact width, one may likewise assume $`a_0\le r^4`$. This charges every arc of the single common presentation. An arbitrary collection of additional Minkowski summands with edge directions in the same polynomial-size list of allowed spaces can be included. They each have just one winning image point at the chosen price, so the vertex upper bound at that price remains $H$.

**Directed cycles with no capacities.** In a single-source single-sink uncapacitated flow lift with bounded image, every directed cycle projects to zero change by feasible augmentation. Inside each strongly connected component, arc readings are differences of vertex potentials. Indeed two directed walks with the same endpoints have equal readings after closing both with the same return walk and splitting into cycles. Subtract the potential differences on all arcs, changing the projected value by a fixed vector from the balances. Now all internal arcs read zero. Contract the components. Every feasible external flow extends inside each component by routing its residual supplies to demands along directed paths. There are no upper bounds there. Thus the acyclic network has the same affine image with no more arcs. If the terminals coalesce the image is a point, already covered by (3) of [the direction result](directions.md#the-simultaneous-restriction) with one vertex. For distinct terminals normalize the positive demand to one.

## What the bound leaves open

An arbitrary lift can have dense equations with many simultaneous contributions from each group. Even a small number of equations can take many distinct partial values. The path argument uses a specific bound for that number. Capacities with large integral demand or unrestricted real balances can also limit the useful range of (3). A lower bound for a particular flow presentation does not transfer by replacing its arc count by the unrestricted extension complexity. The earlier [radial](polar.md) and [insertion](tangent.md) tests still apply, with their different assumptions. The unrestricted $`a+\eta`$, $B$ and $V$ questions remain open above counting order.

## Checks and attribution

Fiorini and Pashkovich, [*Uncapacitated Flow-based Extended Formulations*, v1, Sections 3.1 and 4, Lemmas 2–3](https://arxiv.org/pdf/1306.3119v1#page=5), [Mathematical Programming](https://doi.org/10.1007/s10107-015-0862-9), introduce the path cost and reduce cycles for nonnegative outputs. The potential proof here permits arbitrary signed output coordinates. The [TUPLE flow result](../tp-tuple-budget/flow.md) at `c4945cf85ddd1956ae4112d0e95c2ea9c61abe01` charges short dependencies in general lifts and handles capacitated networks with few nodes, including real balances. The present charge is different. The node count may be as large as twice the arc count, with no separate small-node assumption. It uses small integral demand for capacitated networks.

I rediscovered the induced-matching construction in [OVERLAP](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-overlap/grid.md) at `939d2bacc2accc1f995ca48e74a1c719db7830c4` before locating that record. I use the stronger OUTER packing linked above, with the projection count as in [KERNEL](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-kernel/cross.md) at `b8e237674e6a4b9a8922941cbef5a5e8aaae1d52`, passing to fractional weights and a product law. I make no new grid claim. The new use is after excluding arbitrary subspaces and in bounding the actual equation values. The [packing review](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-packing/review.md) corrects a different argument on triple laws. No sum of separate background gaps enters this proof.

I searched program, history and public records for flow formulations and induced matchings and read the primary flow reduction. On the [same incomplete snapshots](polar.md#checks-and-priority), the flow preprint and journal identifiers resolve to one S2AG citation, no S2AG references, no Crossref citations and one Crossref reference. A cached OpenAlex update has seven cited-by matches. Sparse search results and stale vectors leave priority open. The direct grid and volume applications above are author arguments, without independent review here.

[Paths.lean](Paths.lean) checks the two-coordinate differences, block mass, coordinate bound, recombination of balances and cancellation of internal endpoints. Seven declarations at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. [paths.py](paths.py) tests 34,375 quadratics, 20 satisfying the indicated zeros with eight positive constants, 64 paths, 560 unit-capacity flows at demand two, 3,456 intervals, 2,684 records and 6,720 recombinations. It checks 256 row sets for three-bit disjointness. I also replayed both original grids, including OUTER's 187,616 entry evaluations. The probabilistic, volume, polyhedral and asymptotic arguments are by hand.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-contact-simplex
python3 -B "$d/paths.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Paths.lean")
node graph/github_math.cjs "$d/paths.md"
```
