# A cut that accounts for reselection and exact zeros

**CUT · [recourse](../../../../../../OBLIGATIONS.md) · author argument, open rate.** A bad split alone cannot certify a failed selection. Test how much each physical recipient could get by itself, including the choice of disjoint intervals. Every such large edge can be realized simultaneously up to a polynomial loss in the **amount**. The network then gives an exact cut in this graph. The second result below converts a small cut into switches whose actual negative payments are **exactly zero** outside a common set. The conversion uses three payload steps and a permitted choice of multipliers. No bound on reuse inside that set follows.

## 1. Common data and the cut

Use the [sprint model](../../../../SPRINT.md) with $`D=n(n+1)/2`$, the hull $`C_n`$ of the bits and distinct pair products and one pair of real lifts of $Q$ and $`Q+C_n`$ for every real objective. The nonempty polytope $Q$ is arbitrary. Count $`a,b`$ inequalities respectively, $`a+b\le n^3`$, including every physical row just once. Allow affine projections, free equations, unbounded fibers and arbitrary redesign. Statements about a chosen pair use its actual costs. No integrality, bounded bit size or randomized approximation enters.

Use the [register prices and probes](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-120034-registers.md) at `b250a9b9da4b1ef6af5550e4ae1d74be4728f8e6`. Treat the historical input conditionally. In fact the argument below needs only the elementary unit and hit calculations, the common price identities and two disjoint-pair estimates specified in Section 3. It does not require the two-hit rank conclusion or the historical assertion about arbitrary splits.

Take $`d=2\lfloor n/6\rfloor`$ data bits, $`m=\lfloor n/3\rfloor`$ payload bits and $`t=\lfloor n/(3\lceil\log_2(d+1)\rceil)\rfloor`$ successive binary registers. Each stage branches over all masks $A$. Write $`T_A=\sum_{i\in A}x_i-u_h`$ at stage $h$. The elementary readings are

```math
 F_j=T_A(T_A+1)/2-T_A y_j,\qquad G=T_A^2.
```

Minimize cumulatively in payload order and then close with $G$. Give the newest reading unit coefficient and the previous price sufficiently large positive weight on all three bodies. Every target word with the counts in completed registers can still use all data and payload bits. Fix one terminal optimizer of $Q$ per leaf and lifted points above these optimizers and their translates by all tested words. Use these same columns at every price, including all untested crosses. Different occurrences can be separate columns. For fixed optimal nonnegative multipliers $`\lambda,\beta`$ and physical slacks $`f,z`$, support additivity and LP duality give

```math
 \lambda_w f(q,c)=H_w(c)+d_w(q),\qquad
 \beta_w z(q)=d_w(q),                                                \qquad (1)
```

where $H$ and $d$ with price subscripts denote losses above the respective minima on the target and on $Q$.

At a prefix use a data subset $J$, completed counts, current register one, later registers and spares zero, payload $`e_j`$. At a disjoint mask the cumulative target gap is one at substep $j$ and zero previously. At a single hit it vanishes for all substeps. For each disjoint cell and each descendant leaf retain every positive-side payment at least $`1/(2b)`$. Some payment is retained since the unit is fully paid. A payer on the current substep is tight on all later winning columns, so a physical row pays on only one substep for this mask at this prefix, even over different leaves. On a single path this yields $`I=tm`$ distinct positive sources by choosing one retained payer per substep.

For each chosen source $i$ take **all** masks with a retained use at its prefix, ordered by decreasing paying multiplier with fixed tie breaks. An allowed switch $e$ is a half-open interval $`(u,v]`$ of this order. Its start mask hits the end data subset once. The end is an actual retained occurrence at mask $v$, including its leaf. Allow every such occurrence as an alternative, keeping the original price and column indices. Write $`p_e`$ for the end payment, $`q_e`$ for the end optimizer and $`w_e`$ for the start price. By (1) and the order,

```math
 \frac{1}{2b}\le p_e\le1,\qquad
 p_e\le\lambda_{w_e i} f_i(q_e,c_e)\le d_{w_e}(q_e)
   =\sum_{\ell=1}^a P_{e\ell},\qquad P_{e\ell}=\beta_{w_e\ell}z_\ell(q_e).
```

For an interval family disjoint **within** this source, split each demand among recipients with shares between zero and their payments. These are exactly the switch constraints. No conservation between distinct demands is imposed. The estimates do not infer independence of the columns.

**Before choosing intervals or shares**, set

```math
 W_{i\ell}=\max_{\mathcal F}\sum_{e\in\mathcal F}\min(p_e,P_{e\ell}),
 \qquad N_i(s)=\{\ell:W_{i\ell}\ge s\},                              \qquad (2)
```

maximizing over disjoint families. Each summand is attainable on its own switch by assigning this amount first and filling the remainder from the other payments. The entire maximum is attained for that one recipient. For a graph with neighborhoods $`N_i`$ define

```math
 \Phi(N)=\min_{X\subseteq[I]}
 \left\{L(I-|X|)+\sum_{\ell=1}^a\min(B,d_X(\ell))\right\},
 \qquad d_X(\ell)=|\{i\in X:\ell\in N_i\}|.                        \qquad (3)
```

Here $`L,B`$ are positive integers. This counts the most edges one can keep with source cap $L$, edge cap one and recipient cap $B$. Indeed the directed three-layer network admits an integral maximum flow. Starting from zero, augment along a residual path by its minimum capacity until none exists. Integral increase and the source bound give termination. The reachable cut then has all outgoing arcs full and incoming arcs empty of flow. Given the sources $X$ on its near side each recipient can be placed independently at cost $`\min(B,d_X(\ell))`$. This supplies the directed integrality argument in addition to the classical [Ford–Fulkerson cut principle, Theorem 1](https://www.cs.yale.edu/homes/lans/readings/routing/ford-max_flow-1956.pdf#page=2).

For the complete bipartite graph on $I$ sources and $L$ recipients with $`B\lt I`$, take $`X=[I]`$ to obtain $`BL`$, attained by keeping all edges of $B$ sources. Even if all sources could pay one shared recipient, they could also each have a private one. With unit demands and both capacities one on each test, choosing the shared recipient gives one edge at unit caps whereas choosing the private recipients gives $I$. These are incidence checks only.

## 2. Simultaneous attainment

For $`a\ge1`$, let $`F(s)`$ be the largest capped selection over all disjoint families and legal splits on the fixed lists, counting edges that actually receive at least $s$ in total. For every $`s\gt0`$,

```math
                  \Phi(N(a(s+2)))\le F(s)\le\Phi(N(s)).              \qquad (4)
```

The right side follows from (2). For the left side fix a source and any $k$ desired recipients. Each recipient has a disjoint list of weights in $`[0,1]`$ totaling $`W_{i\ell}`$. When $`W_{i\ell}\gt2k`$, it can reserve $k$ successive groups each of weight at least $`W_{i\ell}/k-1`$. Accumulate to that threshold and start again, spending at most $`W_{i\ell}/k`$ per group. Take the interval hull of each group. Select a hull of smallest right endpoint, remove its owner and delete every intersecting hull. At most one hull per other recipient is lost because each such hull contains the selected endpoint. Induction supplies one group per recipient simultaneously. These groups have disjoint hulls. Assign the indicated amounts first and fill each remaining demand. For (4) take all neighbors at $`a(s+2)`$ and ignore the empty case. The choices across sources coexist. One can replace $a$ by $L$ in (4) by taking just the selected neighbors per source.

The hull selection is the interval case of [Aharoni, Briggs, Kim and Kim, v1, Theorem 3.20](https://arxiv.org/pdf/1909.13143v1#page=11), dated 28 September 2019. The intersection graph of the hulls is chordal by the same earliest-endpoint argument, and each recipient supplies an independent $k$-set. Keep distinct hull occurrences as separate vertices. The prior theorem supplies one independent representative per set. It does not give the weights, the split capacities or the expansion of (3).

A second proof used in [Lean](Cut.lean) takes prefix maxima $`D_\ell(v)`$ from (2) through mask position $v$, starting at zero. These are nondecreasing with jumps at most one, since at most one disjoint interval ends at a given position. If all $k$ targets satisfy $`W_{i\ell}\ge k(g_\ell+1)`$ with $`g_\ell\gt0`$, cut the first block as soon as any remaining score has increased by its target $`g_\ell`$. Every other score has increased by at most its target plus one. Repeat on the remaining list. In a reserved block $`(l,r]`$, an optimal family through $r$ loses at most $`D_\ell(l)`$ on the left and at most one unit on a straddling interval. Thus at least $`g_\ell-1`$ survives wholly inside. Both proofs allow extra labels for different restrictions of the eligible switches on the same order.

The two sides of (4) use different thresholds. This matters for an exact numerical claim. For exponential thresholds and polynomial width it only costs a polynomial factor and an additive constant. In particular along a sequence, impossibility of any fixed positive fraction of $`IL`$ at every exponential threshold implies $`\Phi(N(2^{\epsilon d}))=o(IL)`$ for every fixed $`\epsilon\gt0`$.

### Counting what the failed cut omits

Fix $`T=2^{d/512}`$ and $`r_0=\lfloor d/512\rfloor`$. Write $`N_i=N_i(T)`$. If $X$ minimizes (3), set $`H=\{\ell:d_X(\ell)\ge B\}`$. There is an exact budget

```math
 \Phi(N)=L(I-|X|)+B|H|+\sum_{i\in X}|N_i\setminus H|.               \qquad (5)
```

Thus if $`\Phi(N)=\rho IL`$, at most $`\rho I`$ sources are absent, $`|H|\le\rho IL/B`$ and at most $`\rho IL/(r_0+1)`$ sources in $X$ have over $`r_0`$ exceptional neighbors. For **any** disjoint family at any source, the sum of truncated payments outside its whole neighborhood is at most $`aT`$. This does not bound unclipped payments on individual switches, nor the rank after throwing away small entries. Next we remove the latter problem on a large supply of columns.


## 3. A hit in two of three orders

Let $`\mu`$ be uniform on the $`3^d`$ disjoint ordered pairs $`(A,J)`$, and $`\nu`$ its Bernoulli $`1/3`$ marginal on either coordinate. Write $`A\to J`$ for $`|A\cap J|=1`$. Mark any subset of disjoint pairs and give the marked masks three total orders. For a mark count the distinct masks hitting its column and preceding its mask in **at least two** orders. For each positive integer $k$ the mass of marks with fewer than $k$ such predecessors is at most

```math
                     O(k\,2^{-d/24}).                                \qquad (6)
```

Use the two elementary inputs from [ordered hits, Section 1](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-114534-ordered-hits.md) at `f00da035f2bd23cf7398409b9a059fe4570c3a2f`. A rectangle without hits has disjoint mass at most $`(2/3)^d`$ by [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3), 25 February 2016. For any rectangle one also has $`\mu(E\times F)\le\nu(E)^{3/4}\nu(F)^{1/2}`$ from the one-bit fourth moment and its tensorization there. The latter input is the local note's calculation. The un-ordered rectangle estimate alone does not cover two agreeing orders.

First suppose no counted hit exists anywhere. In each order group consecutive masks up to marginal mass at least $`1/K`$, with $`K=\lfloor 2^{d/6}\rfloor`$, allowing a short last bin. There are at most $`K+1`$ bins per order and their masses are at most $`2/K`$ since each atom has mass at most $`(2/3)^d`$. A mask has a triple of bin indices. For each triple $v$ put all marked columns occurring in that triple on one side of a rectangle. On the other side put all marked masks whose triple is strictly smaller in at least two coordinates than $v$. There is no hit in this rectangle. Discard marks in the union of the rectangles, of mass at most $`(K+1)^3(2/3)^d`$.

For a fixed column any two remaining triples share a coordinate. Otherwise one of them would be strictly smaller in at least two coordinates, so that mark would have been discarded. Choose one remaining triple for each nonempty column. The remaining marks are covered by three strips per column, one bin in each order. In one order, the column sets assigned to the respective bins are disjoint. With row and assigned column masses $`\alpha_g,\gamma_g`$, the rectangle moment bound and Cauchy–Schwarz give

```math
 \sum_g\alpha_g^{3/4}\gamma_g^{1/2}\le
 \left(\sum_g\alpha_g^{3/2}\right)^{1/2}\le(2/K)^{1/4}.
```

The total is at most $`(K+1)^3(2/3)^d+3(2/K)^{1/4}=O(2^{-d/24})`$. Finally keep masks independently with probability $`1/(2k)`$. Keep a mark with fewer than $k$ predecessors if its mask survives and none of those predecessors survives. Its survival probability is at least $`1/(4k)`$. No counted hit remains, proving (6). An ordering by majority need not be transitive and is never assumed to be one.

## 4. Exact support after a failed cut

**Choice of tests.** Fix the finite terminal optimizer columns before choosing the final cumulative weights. This is possible since the successive minimizing faces do not depend on the weights once they suffice. At each new step take first a sufficient previous weight and optimal multipliers. Add a still larger positive multiple of the previous price and its optimal multipliers. These remain optimal by nested faces and (1). Choose that multiple large enough that **every strictly positive negative payment at the previous price on any of the fixed columns becomes at least one**. There are only finitely many positive numbers to amplify. Repeat through the tree, choosing one price and multiplier list per node. Thus for earlier and later substeps of a mask and every fixed negative column,

```math
         P_{\rm early,\ell}\gt0\quad\Longrightarrow\quad
         P_{\rm late,\ell}\ge1 .                                   \qquad (7)
```

On probes winning the preceding price the extra term vanishes. All final retained uses and orders are taken **after** these choices. This step makes a favorable choice allowed in the sprint. It is not asserted for arbitrary fixed multipliers.

**Common path.** Sample a path by independent Bernoulli $`1/3`$ masks, drawing one conditionally disjoint $J$ from $`\mu`$ at each stage. On the actual leaf at that stage's cell pick a retained payer for each substep. For any three payload indices in increasing order and any triple of payer identities at a prefix, mark all disjoint cells where the three payers are retained together on **some common descendant leaf**. Conditional on the prefix, the probability of selecting a tuple with marked mass below $`1/T`$ is at most $`m^3 b^3/T`$ by a union bound. Summing over the stages costs $`tm^3 b^3/T=o(1)`$. Fix such a path with every selected tuple of mass at least $`1/T`$. This works before choosing a cut. The same argument works inside a historical high-probability subtree if the marks and lists use only admitted cells and leaves witnessing the path choices.

**Claim.** For *every* set $H$ of negative rows, at each stage consider the selected sources satisfying

```math
                         |N_i\setminus H|\le r_0.                    \qquad (8)
```

With at most two exceptions in that stage, each such source has the following property for **every** $`U_i\subseteq H`$ of size at most $`r_0`$. There are disjoint intervals of total demand greater than $T$ on its order. Each interval can use any of at least $`k=\lceil T\rceil`$ distinct starting masks hitting **one and the same retained end cell and leaf**. More precisely, reserve the hull from the earliest of the starts through the end, count the demand once, and require disjointness of these hulls. Every offered switch satisfies

```math
                  P_{e\ell}=0\qquad(\ell\notin H\setminus U_i).      \qquad (9)
```

This is about raw physical payments on the corresponding columns. It is stronger than zero shares in one split.

*Proof.* Suppose three selected sources at different payload indices fail and fix one offending $`U_i`$ for each. Start with their common marked cells of mass at least $`1/T`$, fixing one witnessing leaf per cell. Use the three orders of the sources. Define, for each source on its entire order,

* $`E_i=N_i\setminus H`$.
* $`D_i(v)`$ is the sum over $`\ell\notin N_i`$ of the individual prefix maxima in (2) through $v$. It is nondecreasing, at most $`aT`$. Appending an allowed interval $`(u,v]`$ increases this sum from $u$ to $v$ by at least $`\min(p_e,P_{e\ell})`$ for every such $`\ell`$.
* $`Z_i(v)`$ is the maximum disjoint demand through $v$ for the bundles of $k$ starts satisfying (9). By the assumed failure it is at most $T$.

Color each mask using, for each of the three orders, the support of the paying-price negative multiplier on $`E_i\cup U_i`$ and the integers $`\lfloor4bD_i(v)\rfloor,\lfloor4bZ_i(v)\rfloor`$. The total number of colors is at most

```math
 \left(2^{2r_0}(1+4baT)(1+4bT)\right)^3
          \le \mathrm{poly}(n)\,2^{12d/512}.                        \qquad (10)
```

In one color let a mask hit an end column and precede its mask in two of the orders. Both switches are legal at the common leaf. For the later **payload substep** of these two sources, every term outside its neighborhood is strictly below $`1/(4b)`$ by its $D$ bin and the demand threshold. Every term on its exceptional set is exactly zero. Indeed a positive multiplier there is also positive at the end by color agreement, so the end column has zero slack there. Consequently every term outside $H$ at this later price is below one. By (7) every term outside $H$ at the earlier substep is exactly zero. The earlier source's own color kills $`U_i`$ as well.

If an end had at least $`3k`$ such predecessors, at least $k$ would agree in the same pair of orders. In the earlier payload order, append the whole bundle after its earliest start. This increases $`Z_i`$ from that start to the end by at least $`1/(2b)`$, impossible in a single bin. Now (6) bounds each color's mass by $`O(k2^{-d/24})`$. With (10) the total is at most $`\mathrm{poly}(n)2^{(13/512-1/24)d}\lt1/T`$ eventually. This contradicts the chosen triple mass. Neither $H$ nor the exceptional sets needed to be fixed before the path choice.

### What this transfers

For the minimizing cut (5), at least

```math
                 I-\rho I-\rho IL/(r_0+1)-2t                        \qquad (11)
```

sources have this property. Take $`L=\Theta(n/\log n)`$ as requested or even $`L\le r_0`$. A cut of relative size $`o(1)`$ leaves $`(1-o(1))I`$ such sources. In the graph restricted to switches with raw support in $H$, each of these sources has more than $`r_0`$ recipients in $H$ with individual maximum at least $`T/a`$. Otherwise exclude all those recipients as $`U_i`$ and choose one start per bundle. Summing the remaining individual maxima gives less than $T$, contradicting the demand. By Section 2, a single split on disjoint families realizes this linear number of recipients per source, each above $`T/a^2-2`$ for large $n$. This step only uses one switch per bundle. To retain other families simultaneously, apply the same hull selection with separate labels and the resulting factor in the amount.

For DESIGN, all columns $`\pi_{e\ell}=P_{e\ell}/d_{w_e}(q_e)`$ from (9) vanish identically off $H$. Their transpose has rank at most $`|H|`$. Adding at most $L$ columns on each omitted source costs at most $L$ times the number omitted in (11). This rank accounting applies to the indicated **selection**. A threshold cut does not control the residual rank of arbitrary other columns.

For JOINT, keep every price, every original end translate and all crossed evaluations in (1). On any common averaged negative lift, a zero product in (9) forces the same zero on every positive-weight component at the same price. The starts of a bundle therefore give the same support exclusion on every such component. Unrelated crossed entries can still have contributions outside $H$. In particular one cannot replace the entire negative slack matrix by the terms of $H$ on the strength of (9).

**Remaining step.** If (3) retains a fixed positive fraction of $`IL`$ with $`B=o(n/\log^3 n)`$, (4) gives the desired lower rate by counting at most $B$ edges per physical recipient. Otherwise (11) is a restriction on how concentrating witnesses can look. It does not rule out $`H=[a]`$ when $a$ itself is small. Nothing here limits how many selected sources can use an identical subset inside $H$. The unrestricted bound remains the [reviewed baseline](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md).


## 5. Checks and attribution

At $Q$ a point every negative loss is zero. No switch of positive demand can be present. A polynomial positive lift then fails already by [the ordinary correlation lower bound](https://arxiv.org/pdf/1307.3543v6#page=2) since the positive body is a translate. For $a=0$ a nonempty bounded output of affine equations is a point. The selection divisions above use $`a\ge1`$ only.

For the sprint energy check the all-ones and identity tables of order $k$ give uniform energies one and $`1/k`$. With unit diagonal and off-diagonal $`1/k`$, uniform energy is $`1/k+(k-1)/k^3\le2/k`$. These are arithmetic controls. The [crossed-zero ceiling](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-dual/packing.md) at `cfa743b5c00cb39f33df80df8afdfb892c67c53c` concerns adding logarithmic cover charges between separated groups. Equation (9) gives no separation between groups. The [midpoint test](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-partners/midpoints.md) at `5a8294a4310366f74885b3b86eb1f2d6d132784d` precludes requiring a common partner across two prices in its padded setting. Every share here may change from switch to switch. The [earlier exclusion test](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-common/result.md) at `0d59c4841f9060da5870f226057de4f1018cafdb` allows a different order for each excluded set on its selector data. Here each register source retains its multiplier order. The [baseline review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) is at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`.

I searched the program, local and semantic paper indexes for payment switches, interval packing, disjoint recipients and rainbow independent sets. The historical index reported staleness. Academic graph coverage was S2AG CS v2 of 10 November 2026, arXiv release 316 with changes through 29 December and Crossref to arXiv July 2026. I checked references and citations under [1909.13143](https://arxiv.org/abs/1909.13143) and [the journal DOI](https://doi.org/10.1002/jgt.22989), also [1307.3543](https://arxiv.org/abs/1307.3543) and [its DOI](https://doi.org/10.1007/s00454-014-9655-9). The 1956 [flow DOI](https://doi.org/10.4153/CJM-1956-045-5) did not resolve locally. Early references are incomplete. The theorem locators above use the linked primary PDFs. Journal numbering for the preprints was not checked. No priority claim.

[Cut.lean](Cut.lean) proves the disjoint prefix quota selection for arbitrary scores with jumps at most one, the strip implication and the two scalar zero transfers. Lean 4.19.0, trust zero, reports only `propext`, `Classical.choice` and `Quot.sound`. The geometric choices, conversion to switch intervals, combinatorial and asymptotic arguments are hand proofs awaiting independent review. [Exact replay](cut.py) compares 2,048 network values with exhaustive selections, tests complete reuse, the energy controls, 216 quota families, 43 residual strip families and 9,216 ordered mask cases. No large-instance inference uses enumeration.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-cut
python3 -B "$d/cut.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Cut.lean")
node graph/github_math.cjs "$d/cut.md"
```
