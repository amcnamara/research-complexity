# CHECK · Simultaneous expander packings at every order

**Confirmed for the assigned graph statement.** I checked [packing.md](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/packing.md) with its [algebra construction](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/words.md) and [gap argument](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/gap.md) at `9534a85d2038bda605f03e82ecfe7a342c7d805b`. One simple undirected host on exactly $n$ vertices works for every integer $`\lceil\log_2 n\rceil\le v\le n`$, for all sufficiently large $n$. At each $v$ the disjoint sets cover a constant fraction of the host. Their induced graphs have isomorphic **spanning subgraphs** of constant edge expansion. I give no verdict on a matching application, on alignment across orders or on an algorithm to output the sets.

**Exposure.** I froze the test and [prior exposure](../../results/neg-check-packings.json) at 07:15:15 UTC on 26 December 2026. I had checked ten earlier claims, seen references to the packing application and reviewed matching inputs, including references to the torus construction. I did not recall the present proof. I pinned at 07:20:41 after the supervisor supplied the revision. All eleven default source hashes matched.

## First falsifier and where it fails

Count both directions of every host edge. At sizes growing by factors of at least two, suppose the chosen blocks form a laminar family. Within each block partition into its maximal proper subblocks and remaining singletons. Each piece has size at most half. Expansion charges at least $h$ times the size of each piece in outgoing arcs crossing to its complement inside the block. These charges are disjoint, including between scales, because every strictly smaller block meeting this one is contained in a single piece. Thus $s$ scales with coverage $`\rho n`$ would give $`s h\rho\le\Delta`$.

More generally, partition a block into components of all earlier internal edges restricted to it. As long as each component occupies at most half the block, the same charge works. The construction avoids any guarantee of small components. In a group, edges of earlier coset partitions can generate a connected graph inside a later coset. For instance, the two coordinate directions separately partition a Boolean square into pairs, and together connect the whole square. In the construction, only **one** selection must be made for any requested size. There is no requirement to assign a host edge to just one selection. [Cuts.lean](Cuts.lean) proves the directed charge inequality under the precise piece closure condition.

## The subgroup test

### Expansion with a growing space of generators

I checked this step without a fixed-generator property (T) assumption. The following conservative constants also give a numerical uniformity test. Use a finite nonzero unital associative algebra $R$ over $`\mathbb F_7`$ and a generating linear space $V$ containing one. Write $`U_{ij}`$ for the additive group of elementary matrices $`e_{ij}(a)`$ with entry $`a\in R`$. The six positions with entries in $V$ generate the elementary group. Addition in one position and the commutator of consecutive positions give sums and **ordered** products $ab$. The third index is available for every requested output position. This works also in the noncommutative case.

Take a mean-zero unit vector in the regular representation and let $`\eta`$ be its mean squared displacement for one uniform position and one uniform element of $V$. In a single position the average operator is the projection onto the subgroup's fixed space. The squared distance to it is at most $`3\eta`$, since the mean displacement squared there is twice that distance squared and is at most $`6\eta`$. Thus every listed element moves the vector by at most $`\delta=\sqrt{12\eta}`$.

Decompose under $`U_{13}U_{23}`$. The commuting characters are pairs of linear forms $`(\alpha,\beta)`$, with squared projection masses totaling one. Conjugating by the two adjacent shears changes one coordinate by subtracting the other composed with **left** multiplication by $`v\in V`$. For instance, conjugation acts on columns by adding $v$ times the second entry to the first. Pullback by the inverse subtracts $`\alpha\circ L_v`$ from $`\beta`$. Any event's mass changes by at most $`e=2\delta`$, by comparing squared norms of projections of the two unit vectors.

Use least product length of a nonzero evaluation as depth, assigning length zero to the empty product, whose value is the identity. The zero form has infinite depth. Products span $R$, so both depths are infinite only at the origin. Let $d$ be mass with at least one depth zero. Unit translations in the two column positions give $`d\le8\delta^2`$, since each nontrivial seventh root has distance at least $`2\sin(\pi/7)\gt1/2`$ from one. Off the origin and this event, call the masses for first depth greater than, equal to, or less than the second $a,b,c$ respectively.

A unit shear makes strictly unequal depths equal, by subtracting the lower-depth form from the higher-depth one. Thus $`a,c\le b+e`$. If the second depth is $t$ and the first at least $t$, choose a length-$t$ product witnessing the second depth. Holding its suffix fixed makes evaluation a nonzero linear functional of the first letter. Exactly six sevenths of letters have nonzero evaluation on that suffix. For those letters, the altered first depth is $`t-1`$. All shorter evaluations vanish, and the old first form cannot cancel at that length. This includes $`t=1`$ and a zero first form. Averaging the event bound over **the same** uniform letters, then swapping roles, gives

```math
6(a+b)\le7(c+d+e),\qquad 6(c+b)\le7(a+d+e).
```

Adding gives $`12b\le a+c+14(d+e)`$, whence $`10b\le14d+16e`$ and $`a+b+c+d\le7(d+e)`$. This controls squared distance to the column fixed space. Relabeling coordinates controls each root separately.

For the three cyclic roots let $`Q_i=I-P_i`$ with $`P_i`$ the full root projections. For a consecutive pair, their commutators lie in a third root central **in that two-root group**. Split into characters there. At trivial character the two projections commute. At nontrivial character $`\chi`$, sandwiching the second root element of entry $b$ between first projections gives zero unless $`\chi(ab)=1`$ for every $a$. Conjugation by the first root leaves the sandwich unchanged but multiplies it by this scalar. Taking $`a=1`$ leaves at most one seventh of the $b$ values. Hence $`\lVert P_i P_j P_i\rVert\le1/7`$ and $`\lVert P_iP_j\rVert\le1/\sqrt7`$. Expanding the squared norm of addition from the two ranges yields $`P_i+P_j\le(1+1/\sqrt7)I`$ on this summand. On both types of summand,

```math
(Q_i+Q_j)^2\ge(1-1/\sqrt7)(Q_i+Q_j).
```

The three left sides sum to $`Q^2+Q`$ for $`Q=\sum_i Q_i`$. Its kernel consists of constants since the cyclic roots generate. The squared distances thus sum to at least $`1-2/\sqrt7\gt1/5`$. Yet for $`\delta\le1/1000`$ the upper bound $`21(8\delta^2+2\delta)`$ is less than $`1/5`$. As the Dirichlet form is $`\eta/2`$, we may take a uniform one-sided gap $`\lambda=1/24000000`$. This argument also applies to any selected algebra with the conditioned generating image.

### Which orders actually occur

For $K$ bands write $`m_b`$ for the number of bits in band $b$, $`c_b\in(0,1]`$ for its rate, and $`M=\max_b m_b`$. Each band uses at most 24 blocks of at most $`\lceil m_b/24\rceil`$ bits. I checked the following points of the [word construction](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/words.md) that are needed for simultaneous selection.

1. **Sharing a parameter does not couple the factor orders.** Independent scalar coordinates give every central factor idempotent even after selection. Multiplication by one isolates any projected generator. Thus the generated algebra is the product of its projected generated algebras, both before and after selection. Elementary matrices supported in one factor give the corresponding direct product of elementary groups. This argument is for generation only. Uniformity uses the equal fiber sizes of the linear parameter map, including its restriction to a subspace.
2. **The restriction is cheap.** Turn off the marker for the selected band $b$ and impose one equation $`u+\beta\cdot v=0`$ per block there. The conditional parameter image is uniform on a linear space containing one. At most 25 linear equations are imposed, even when the bit vectors are long. Including all six positions the unpadded retained fraction is at least $`7^{-25}`$.
3. **Short costs cancel.** At position $j$ of a block of length $t$, the two factor alphabets use indices with $`\alpha_j=0`$ and $`\alpha_j=1`$. Flip coordinates in a set $J$ by negating the corresponding $`v_j`$ and adding their old sum to $u$. This sends the coefficient forms at the flipped indices to the old forms. The operation takes any prescribed block to any other, swapping the short factors exactly when needed. Closure under simultaneous flips away from $j$ is essential for this assertion. The product of the two short orders is fixed. With just the positive factor the short dimension already varies for $`K=t=1`$.
4. **Long directions are real.** A word of length at least the period $`P=K(1+2^{t-1})`$ contains the delimiter and all positive symbols. If $`\beta_j=0`$, the missing symbol indexed by $`\beta`$ excludes every such word from every generator product. If $`\beta_j=1`$, the coordinate $`v_j`$ solves the equation freely, without affecting positive coefficients. This projection is unrestricted. For a newly added word, multiply its markers and delimiters, using the sum of the positive symbols in each symbol slot. The delimiter positions specify the phase modulo $P$, so at this length precisely the new word remains. Closure under nonempty factors holds even at the first extension, because all shorter factors are already present. Killing the last word maps generated algebras onto their predecessors with one-dimensional kernel. The group map is onto by lifting elementary entries. Its kernel contains the seven multiples in one elementary position and has at most $`7^9`$ possibilities across the nine entries.
5. **Inactive bands stay small.** In every other band each run of $K$ letters contains the disabled marker, and a shorter word contains at most one nonmarker. A starting slot modulo $K$ and a length fix the marker pattern. In the exceptional slot there are at most $`t+1`$ dimensions of symbol combinations plus the delimiter. Hence an inactive projected algebra has dimension $`O(K^2(t+2))`$, regardless of extension length. The inactive parameters have no selected block equation.

Let $`G_l`$ denote the unrestricted positive factor group after $l$ new words. At position $i$ stop when $`|G_l|\ge 2^{\lceil c_b 2^i\rceil}|G_0|`$ first holds. The preceding bounds give $`c_b2^i\le w_i=\log_2(|G_l|/|G_0|)\le c_b2^i+27`$. At most $`2^i+1`$ additions suffice. The selected subgroup $H$ has log order $`A_b+\sum_i\beta_i w_i`$ for a single baseline $`A_b`$ for that band. The ambient group pays each actual increment once. Charging nine coordinates per **long** direction in place of the calibrated group increment would lose the leading coefficient needed near the top.

For clarity, the short dictionary per factor has at most $`2^{t-1}P^2`$ nonempty words, by counting flips, starting slots and lengths. This is $`O(K^2 2^{m_b/8})`$. The algebra dimension bounds the log group order by $`9\log_2 7`$ times that dimension. Summing the active short, inactive and ambient costs respectively gives

```math
\begin{aligned}
A_b&=O(m_b K^2 2^{m_b/8}+K^3(M+1)^2),\\[0pt]
\log_2|G|&\le\sum_b c_b(2^{m_b}-1)+
O\left(K^2\sum_b m_b 2^{m_b/8}\right).
\end{aligned}
```

An independent rounding check is to scan positions from largest to smallest and take a weight whenever it fits the remaining target. The initial target above baseline is between zero and $`c_b(2^{m_b}-1)`$. At every step the residual is at most the total of the unprocessed weights plus 28. This persists on taking a weight. On skipping it, the residual is less than that weight, which exceeds the sum of smaller-index weights by at most $`c_b+27`$. At the end the entire loss is at most 28, including at the top endpoint.

## A cut proof after simplifying the graph

Put $`D_0=6\cdot7^s`$ for $s$ scalar parameters and round up to the next power of four $D$, allowing equality. Pad by idle labels. The retained fraction among all $D$ labels is at least $`\theta=7^{-25}/4`$. Keep a torus of all $D$ labels at every group point, even the unselected labels. Use the move $`(x,l)\mapsto(xg_l,l)`$ for each selected label, interpreting its edges as undirected. The resulting parts are left cosets times the whole label set. Left translation identifies their spanning graphs. The permutations need not be involutions. Each state has at most eight local neighbors and at most two neighbors in the transport direction.

**External spectral input.** I checked Cslib Frontier at `377e003c2f0a2316cacab66131eab604dc40ad76`, [the four affine moves and inverses](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L94-L108) and [spectralExpansion_gabberGalil_le](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L367-L375). For every positive integral side the normalized eight-move torus has mean-zero norm at most $`23/24`$. I used this public Lean statement as an input, without rebuilding the library. The following counts give a direct indicator proof of the reduction in [packing.md](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/packing.md).

Let $u$ be the size of a smaller shore and $p$ its simple edge boundary in a part. Round the indicator in each label fiber to majority, breaking ties arbitrarily, and let $m$ count changed states. On one fiber of size $D$ with minority $r$, the directed exits from that minority, with multiplicities, number at least $`8r(1-r/D)/24\ge r/6`$ by the local gap. Each simple edge accounts for at most eight exits. Hence $`m\le48p`$.

Let $a$ be the smaller rounded shore, counted in states. Then $`u\le a+m`$. Applying the base gap to the rounded cut shows at least $`\lambda\theta a`$ selected directed disagreements. Indeed the smaller number of base points is $`a/D`$, the number of retained labels is at least $`\theta D`$, and the two-sided disagreement count gains the factor two that cancels the half-density loss. Changing $m$ states affects at most $`2m`$ directed transitions since the selected transport is a permutation on those states. Each simple transport edge accounts for at most two directed transitions, since its label is part of the endpoints. Thus

```math
\lambda\theta a\le 2p+2m,\qquad
\lambda\theta u\le 2p+(2+\lambda\theta)m\le146p.
```

Loops never contribute. This also shows why keeping only a small fraction of the labels without a uniform lower bound on that fraction would be problematic.

## Order ranges, including the two ends

Write $w$ for the preliminary host order, $`N=\lfloor\log_2 w\rfloor`$ and $`x=\log_2 v`$. The preliminary goal is $`\log_2 w\le v\le w`$, so $`\log_2 N\le x\le\log_2 w`$. The label cost $`\log_2 D=O(KM+K)`$ follows by counting the independent scalar, delimiter, marker and block parameters. The baseline for a part is $`a_b=A_b+\log_2 D`$.

* **Middle.** Take $`K=\lfloor\log_2 N\rfloor-3`$, $`m_b=b`$, $`c_b=1`$. The whole log cost including labels is at most $`2^{K+1}+O(K^4 2^{K/8})\le 2^{K+2}\le N`$ eventually. When $`K^{12}\le x\le 2^K`$, take $`b=\lceil\log_2 x\rceil`$. Dividing the baseline bound by $`2^b`$ gives $`O(b K^2 2^{-7b/8}+K^5 2^{-b})=o(1)`$ uniformly. Thus $`a_b\le 2^{b-1}\le x`$, and $`x\le a_b+2^b-1`$ since the labels alone cost at least one bit. This reaches $`N/16`$ because $`2^K\gt N/16`$.
* **Small.** Repeat with $`K'=\lceil13\log_2 K\rceil`$. Its whole log cost is $`O(K^{13})=o(N)`$. Eventually $`(K')^{12}\le \log_2 N`$, while $`2^{K'}\ge K^{13}`$. The interval therefore overlaps the middle range and covers the smallest request.
* **Large.** Use one band with $`m=\lceil\log_2(N+1)\rceil`$ and $`c=(N-\lceil N^{2/5}\rceil)/(2^m-1)`$. The rate is in $`(0,1]`$ eventually. Write $`T=N-\lceil N^{2/5}\rceil`$. Both the part baseline and the ambient log excess over $T$ are $`O(m 2^{m/8}+(m+1)^2)=o(N^{2/5})`$. The host fits, the baseline is below $`N/16`$ and adding the nominal weights reaches at least $T$.
* **Top.** Put $`p=\lfloor N/2\rfloor`$, $`r=\lfloor\sqrt p\rfloor`$. Use the product of tori of orders $`4^1,\ldots,4^r,4^z`$ with $`z=p-2(r+1)-r(r+1)/2`$, positive eventually. The $`16^{r+1}`$ tuple labels account exactly for the remaining factor to reach $`4^p`$. Keep everything or prescribe one idle coordinate among the first $r$, retaining half the labels in the latter case. Each other coordinate has eight identity choices and the eight shears. The lazy walk has spectrum in $`[0,1]`$ and mean-zero norm at most $`47/48`$. A nonconstant tensor eigenvector uses at least one such nonconstant factor, so the product has the same bound. With a frozen coordinate take its values as separate parts. The same cut proof works, since both the gap and fraction exceed the constants above. Part logs are $`2p-2i`$ for $`0\le i\le r`$. The highest misses $`\log_2 w`$ by less than two, and $`2r\ge\lceil N^{2/5}\rceil`$ eventually. This covers the entire last interval from $T$ with loss at most two from below.

These four graphs are chosen **before** $v$. Repeat each graph of order $`d\le w`$ in consecutive full copies. They occupy $`d\lfloor w/d\rfloor\ge w/2`$ vertices. Take the simple union on the same $w$ vertices, of degree at most 40. At the requested scale one constituent supplies parts of common order $`v/2^{28}\le q\le v`$. Even if induced edges of the union vary between copies, the selected spanning graphs are identical under the coset or coordinate identifications and copy translations.

### Every integer and every vertex of the host

In a clique replacement give every vertex between one and $B$ clones, with complete bipartite connections on old edges. If the old expansion is $`0\lt h_0\le1`$, the new expansion is at least $`h_0/B`$. For a cut of smaller size $u$ choose one representative per cluster. Let $a$ count representatives on the less represented side and let $p$ count split clusters. Then $`u\le B(a+p)`$. At least $p$ internal clique edges and at least $`h_0 a`$ distinct representative edges cross. These edge sets are disjoint. The degree becomes at most $`B(d+1)-1`$ for old degree $d$.

Take $`C=2^{28}`$ and $`w=\lfloor n/C\rfloor`$. Superpose a spanning expander on the preliminary vertices by doubling as needed the points of a torus of order $`\lfloor\sqrt w\rfloor^2`$. The deficit is at most $`2\lfloor\sqrt w\rfloor`$, less than this order eventually. Its degree is at most 17 and its expansion at least $`1/96`$ by the simple torus count and replacement estimate. Replace all $w$ vertices by clusters of size $C$, increasing exactly $`n-Cw`$ of them by one. This is possible once $`w\ge C`$.

For $`\lceil\log_2 n\rceil\le v\le w`$ the preliminary lower cutoff is met. Since $`q\le v\le Cq`$, start with one clone per vertex and distribute the extra $`v-q`$ among the clusters in the same abstract order for each copy. Each resulting set induces at least the desired spanning replacement. They cover at least $`w/2`$ vertices. Above $w$ take one set from the spanning expander using the actual cluster capacities, which sum to $n$. This includes $`v=n`$. For example valid absolute choices are

```math
\Delta=58(C+1)-1,\qquad
\rho=\frac{1}{2(C+1)},\qquad
h=\frac{\min\{1/96,\lambda\theta/146\}}{C+1},
\qquad \theta=\frac{7^{-25}}4 .
```

## Uniformity audit

Use the pinned convention of unary $n$ and $`O(\log n)`$ work bits with a write-only output. The external algorithmic input is [Reingold, Theorem 4.1](https://www.cs.cornell.edu/courses/cs682/2008sp/Handouts/Reingold05.pdf#page=11), deterministic logspace undirected connectivity. This is needed only for uniform generation in the reviewed proof.

1. Use integer comparisons for powers and ceilings, including $`\lceil\log_2(K^{13})\rceil`$ and the least integer whose fifth power reaches $`N^2`$. Label padding and the choice of blocks require only counters. No real logarithm of a group order is evaluated.
2. For the two multiband instances and the one-band instance the sum of all ambient dictionary dimensions is $`O(K^2\sum_b m_b 2^{m_b/8}+\sum_b 2^{m_b})=O(N)`$ in each, including during trials. Enumerate distinct short words by flip, phase and length, checking duplicates by rescanning earlier indices. Long words have unique phases at a fixed length. Compare letters of a concatenation by indexed reads. Storing matrices uses one constant-size field entry per basis word per matrix position. Storing the entire dictionary as explicit strings would be unnecessary.
3. Enumerate **all** three-by-three matrices over the ambient product, including singular ones. The list has $`7^{O(N)}=n^{O(1)}`$ entries. Testing adjacency uses scans of the parameter vectors and multiplication table, with $`O(N)`$ work bits. Right multiplication by each transvection is invertible on this entire set and the inverse is on the list, by negating the parameter vector. Thus the identity component is precisely the desired group. A connectivity computation can read this virtual graph by recomputing each requested input symbol.
4. To calibrate a positive factor, count that component for each trial length and for zero extension. Compare by the exact integer power-of-two multiplier. These **local** computations use prescribed trial lengths and no calls to the global construction. The global enumeration can recompute all the local lengths. The nesting depth is bounded, so a stack of counters and connectivity work tapes still costs $`O(\log n)`$. Component counts, indices, copies and all torus coordinates fit the same bound. Finally scan unordered pairs of distinct final vertices and output an edge once if any constituent supplies it. A fixed default on a finite initial segment is allowed. No packed set or target order enters this procedure.

## Verification scope

**Formal checks.** I replayed the statements from [Shears.lean](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/Shears.lean) and [Weights.lean](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/Weights.lean). The pin reports Lean 4.38.0-rc2. Unmodified proofs hit two compatibility failures on this checkout's 4.19.0. [replay.py](replay.py) verifies the hashes, reduces a function application before `linarith` and spells out the range endpoint contradiction in temporary copies. The statements are unchanged. These check the finite averaging, outside mass, three-projection scalar inequality and weight rounding. My [Cuts.lean](Cuts.lean) checks the earlier-edge count, the two-disagreement edit bound for a permutation, and the scalar label and clique cut estimates given their hypotheses. All passed with trust zero and warnings as errors. Printed axioms were subsets of `propext`, `Classical.choice`, `Quot.sound`. The structural algebra and group argument, spectral reductions, instantiation of the cut hypotheses, size ranges, packing and uniformity argument remain hand proofs.

**Finite controls.** [spans.py](spans.py) builds bases over the seven-element field by homogeneous degree, right multiplying by the projected letter span. It checked 18 pairs of dictionaries, 102 hyperplane restrictions, 36 marker deletions and 1,496 unrestricted long directions. For the algebra with basis $`1,X,Y,XY`$ and all other nonempty words killed, each of 342 positive finite-depth forms dropped by one in 294 of 343 directions. This checks the order of multiplication. [graphs.py](graphs.py) checked 33,275 cuts on crossing cosets and 131,279 cuts on exact orders in a 17-vertex example. It drops loops and repeated edges, verifies disjointness and compares the retained edge sets under the chosen identifications. These are small controls of the operations. They do not enumerate the large groups or establish the asymptotic bounds. The pinned [words.py](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/words.py) also passed its dictionary and synthetic weight controls.

From the repository root, using a built Lean 4.19.0 Lake project in `../math` with mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-packings
python3 -B "$d/replay.py" ../math
python3 -B "$d/spans.py"
python3 -B "$d/graphs.py"
node graph/github_math.cjs "$d/review.md"
node --test graph/test_markdown_math.cjs
```

### Comparison and decision

[Kassabov, Lemma 2.7](https://arxiv.org/pdf/math/0502237#page=15) and [Ershov and Jaikin-Zapirain, section 3](https://arxiv.org/pdf/0809.4095#page=9) are close precedents for controlling character measures and angles between invariant spaces. Uniformity here requires averaging over the entire growing space of letters. [Reingold, Vadhan and Wigderson, section 6.2, Theorem 6.4](https://arxiv.org/pdf/math/0406038#page=27) analyze degree reduction by a replacement product. The present walk retains a subset of the possible transport labels at each scale and keeps every label vertex. [Oveis Gharan and Rezaei, Theorem 1.3](https://arxiv.org/pdf/1511.02786#page=6) seek a large induced expander in a given graph. Here the host must support many disjoint copies with a common spanning graph for every requested order.

**Priority remains open.** I searched the shared program, history and public indexes, semantic search, academic titles and web sources under induced, universal and multiscale expanders, logarithmic space, subgroup expansion and replacement products. I checked arXiv and published citation neighborhoods where available. The S2AG CS snapshot is dated 10 November 2026 with citing years from 2020, Crossref-to-arXiv extends through July 2026 and the arXiv update through 25 December 2026. Some vectors were stale. Several lattice and graph product entries had no resolved citation neighborhood, and the conference and journal records were uneven.

**Decision for extract.** The laminar edge objection does not rule out these simultaneous packings. A proposed obstruction based on edge reuse must control how earlier blocks connect the interior of a later block. This review establishes the graph input only. Any transfer to another problem must verify that its own restriction and resource requirements hold on these unaligned copies.
