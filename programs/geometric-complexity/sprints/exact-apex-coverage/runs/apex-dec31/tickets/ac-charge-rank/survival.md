# Almost full rank under every direct pullback

**The best direct rank test can miss all but an exponentially small fraction of the cost available to a redesign.** In the [wall model](transfer.md#statement) put $`r=\lceil\sqrt k\rceil`$, $`n=k-r`$. For all sufficiently large $k$ there is one exact graph with $g$ physical maxima satisfying all three statements.

1. No strictly cheaper global pruning at size $k$ covers. This allows bypassing arbitrary collections of maxima simultaneously and discarding unused gates.
2. Every admissible original wall table, including rational mixtures on ties, has rank $g$ modulo raw coordinates.
3. For **every** high center and every common rational pullback satisfying the [cone condition](transfer.md#statement), expose all faces and bypass the strict maxima. Every admissible table of the result satisfies

```math
                           \rho\ge(1-2^{-\Omega(k)})g.                \qquad (1)
```

The third assertion even follows from the **value** columns. The rank here is taken directly after the prescribed exposure. Additional optional bypasses after substitution can change the result drastically, as shown below. The example separates two necessary conditions for a comparison minimum from genuine minimality. It is larger than a minimum. It complements the [example where a rational map succeeds](folding.md).

## A fixed assignment of sparse sets

Let $`N_j=1+j(j+1)/2`$, $`K=2^k`$, $`m=\lfloor2^{k/8}\rfloor`$, $`D=K`$. Choose disjoint sets of full words $`A_i,B_i`$, $`1\le i\le m`$, called colors. Leave other words uncolored. We first give their required property and prove simultaneous existence.

For any admissible center $c$ and map $T$, put

```math
 S=\{z:H_z\cdot c=0\},\qquad v_z=T^\top H_z,\qquad
 Z=\{z\in S:v_z=0\}.
```

Here $`H_z=(1,-p(z))`$ with $`p(z)`$ listing singleton and unordered pair products. Use $`2^{n-2}`$ disjoint triples of smaller labels. For each suffix $s$ use

```math
                    u=10s,\qquad v=01s,\qquad w=00s.
```

These are simultaneous tight labels at the smaller price with gaps equal to the Hamming distance on the suffix plus the product of the first two bits. Only these three are tight. Write

```math
         C_s=\{z\in S\setminus Z:
                  v_z\in\mathrm{span}(H_u,H_v,H_w)\}.
```

The sets $`C_s`$ are disjoint because any six distinct normals are independent, by the [two-slice proof](folding.md#which-comparisons-cannot-be-bypassed). Each of the three rays has a nonzero representative in $`C_s`$ by the cone condition. We require for every $i$ at least one suffix $s$ for which the **only** colored words in $`C_s`$ are a word of $`A_i`$ mapping to a positive multiple of $`H_u`$ and a word of $`B_i`$ mapping to a positive multiple of $`H_v`$. This condition is imposed for every admissible choice of $`c,T`$ on the same coloring.

**Size of a cluster.** By the full rank of $T$, the normals indexed by $`Z\cup C_s`$ span at most $`N_k-N_n+3=O(k^{3/2})`$ dimensions. A set of labels realizing all words on $t$ positions would project onto a span of dimension $`N_t`$. Consequently these labels shatter at most $`O(k^{3/4})`$ positions. By [Sauer's theorem](https://doi.org/10.1016/0097-3165(72)90019-2) their number is bounded uniformly by

```math
                           b_k=2^{O(k^{3/4}\log k)}=2^{o(k)} .
```

**Number of requirements.** The membership tests for $S$, $Z$, every $`C_s`$ and every individual ray within the triples use at most $`2^{O(k)}`$ linear equalities on at most $`N_k(1+N_n)=O(k^4)`$ real parameters of $`c,T`$. For the ray tests use membership in its line and exclude zero. Positivity follows from cone inclusion. Every pattern of vanishing forms is determined by a basis of the vanishing forms from that list. Thus at most $`2^{O(k^5)}`$ patterns occur. This bounds the number of distinct requirements without any bound on input precision.

**Simultaneous choice.** Assign colors independently per full word, probability $`p=2^{-k/4}`$ for each of the $`2m`$ individual colors. For a fixed pattern and suffix, fix one representative on each of the first two rays. The probability they receive the prescribed two colors and every other label in $`C_s`$ is uncolored is at least

```math
                         p^2(1-2mp)^{b_k}\ge p^2/2
```

for large $k$. For that pattern the events on different suffixes are independent. The failure probability for one group and pattern is at most $`\exp(-2^{n-3}p^2)`$. This beats the union bound over all patterns and groups. We may also require every fiber of the ordinary projection onto the first $n$ bits to have an uncolored label. The failure probability for that extra requirement is at most $`2^n(2mp)^{2^r}=o(1)`$. Fix a successful assignment once. There is no randomness at evaluation. Each color is nonempty, since the origin and ordinary projection are admissible.

For a given $`c,T`$ call $i$ good if $`(A_i\cup B_i)\cap Z=\varnothing`$. At most $`b_k`$ groups fail this test. The good set may vary with the pullback.

## The graph

Use signed variables implemented with [two ordinary slots](transfer.md#counting-physical-gates). For a colored word $z$ the leaf is $`L_z=W^{j(z)}h_z`$, where $`h_z=H_z\cdot w`$ on full prices, the exponents are distinct integers from $0$ to $`K-1`$, and $W$ is a power of two immediately above $`24(D+3)8^k`$.

In each color use a balanced binary tree of depth at most $k$ on its leaves with operation

```math
              B(x,y)=4(x+y)-|x-3y|-|y-3x|.
```

Denote the two resulting functions for group $i$ by $`f_i,g_i`$. Each absolute value uses exactly one maximum. For nonnegative arguments the output is nonnegative and zero precisely when at least one argument vanishes. For arbitrary fixed bypasses of the two comparisons, the possible output expressions on a linear piece are

```math
                       8x,\quad 8y,\quad 2(x+y),\quad 6(x+y).          \qquad (2)
```

In particular if both arguments are positive, every bypass still gives a positive value. With only $x$ zero, getting zero forces both signs giving $8x$. With only $y$ zero the two signs are reversed. The unpruned function equals $8x$ in a whole neighborhood of $`x=0,y\gt0`$, including deviations to negative $x$.

For each group include $D$ distinct comparisons realizing the negatives of

```math
                       P_{ij}=\min(f_i,jg_i),\qquad 1\le j\le D .
```

At each colored word $`z\in A_i\cup B_i`$ include one terminal comparison

```math
                       \max\left(0,-h_z-\sum_{j=1}^D P_{ij}\right).
```

Share the sum across every such terminal in the group. At an uncolored label use just $`\max(0,-h_z)`$. All signs denote differences of slots. A physical bypass of a cross-sum comparison corresponds exactly to the signed choice of the indicated argument. The second slot is independent of that choice, although it can depend on earlier comparisons.

If $C$ is the number of colored words then

```math
                      g=K+2(C-2m)+mD.
```

The addition cost is $`O(K k^3+mDk)`$. For example share each successive power of $W$ times each raw coordinate using $`O(k)`$ doublings per step. Form leaf rows by summing the corresponding coordinates. The tree has constant addition cost per node and the multipliers through $D$ take $`O(k)`$ additions each. Each comparison is counted once. Trim additions outside all comparison ancestries.

On a simple $z$ wall every leaf but possibly the one for $z$ is positive. In its own color the unpruned function is a positive multiple of $`h_z`$ locally, by induction from (2). The opposite color is positive. Every incident $`P_{ij}`$ is therefore locally a positive multiple of $`h_z`$. The signed terminal input switches with a nonzero multiple of this normal, giving exact coverage. Equivalently, if its two physical arms already have width from a supplier this too suffices. No other terminal's signed comparison ties.

## Why the original graph resists both tests

First exclude accidental supplier ties. On any complete choice of earlier comparison inputs, even after arbitrary global bypasses, each possible dividing row in the trees or the $`P_{ij}`$ is of the form

```math
                        \sum_z a_z W^{j(z)} H_z .
```

The nonzero coefficients before the powers are integers of magnitude at most $`(D+3)8^k`$, by (2), the disjoint trees and their depths. The row uses at least one leaf from each side of the comparison. If the row is in the span of the normals of at most three specified words, every leaf in its support belongs to those words. Indeed for any outside leaf, its normal together with the specified normals has a nonzero minor by independence. In this minor substitute the proposed row for that leaf. The resulting sum of distinct powers of $W$ has integer coefficients smaller than $W$ in absolute value since each minor has absolute value at most $`4!`$. At least one coefficient is nonzero. Divide by the smallest power present and reduce modulo $W$ to exclude zero.

**Global pruning.** On a dense open part of each simple wall no supplier can be the first nonpoint maximum. Its dividing row cannot be proportional to the word normal by the preceding paragraph. Every other terminal is strict in signed values because (2) is nonnegative. Thus every terminal is necessary, and all its incident terms have to vanish there. For each $`P_{ij}`$ the two colors respectively force opposite choices, so all $D$ comparisons are necessary. The zero at every colored word has to pass through the whole path from its leaf, since every disjoint sibling is strictly positive under every bypass. Each internal node is needed in both orientations on its two sets of leaves. Formula (2) forces both actual maxima there to remain. This is simultaneous irredundancy.

**Full initial table rank.** Any three distinct full words admit an open joint contact. Pick two bits distinguishing the three, flipping and permuting their values so the three patterns are $`10,01,00`$. Such bits exist since a single separating bipartition on three words would leave two identical. Use as gaps the product of the two transformed bits plus the sum, over the other bits, of squared deviations from the affine function of those two bits fitting the three words. This is quadratic on bits, zero precisely on the three. Its small variations inside the joint annihilator preserve the strict inequalities. In particular the two gaps of the first two labels can vary independently on the third wall near this contact.

Consider the signed outputs of all supplier comparisons, using the two absolute values separately at each tree node. They and the actual physical maximum columns are related by a triangular change with diagonal entries of magnitude one modulo raw coordinates. Indeed the signed output is the positive-slot maximum minus a second slot formed just from preceding wires, up to a possible sign. Use this fact here for values.

For a group take one leaf of each color and an uncolored third word. At a generic joint contact only the $`P_{ij}`$ of this group can have a comparison tie among the suppliers. The dividing-row argument excludes any supplier whose row uses an outside leaf, and no internal tree node uses both chosen colors. The trees there read positive multiples of the two chosen gaps locally. On the uncolored wall their distinct positive ratios thus give $D$ separate changes of slope, each at a cut where all other suppliers are locally linear. In any relation of supplier values modulo raw coordinates, every coefficient on these $D$ comparisons must vanish. Repeat for each group.

Next take tree nodes from the roots toward the leaves. At a node choose a leaf from each child and an uncolored third word. At a generic joint contact every other remaining node has a comparison using an outside leaf on at least one side. Indeed strict descendants miss one chosen leaf and nodes above have been removed from the relation. The two children locally read positive multiples of the two chosen gaps. The two absolute values at the node have distinct cuts with ratios three and one third in those readings. This forces both coefficients to vanish. These slope tests apply to dense value samples by continuity. All signed terminal values are zero on the high boundary. At a generic simple sample for each word, the only possible reading difference occurs at that terminal, since its predecessors have strict comparisons and terminals are unused. Therefore all $K$ terminal columns add independent dimensions in **every** admissible original table.

## Why the direct rank survives arbitrary pullbacks

Fix a common $`c,T`$ and any admissible record table. For a signed function $f$ computed in the graph, denote by $`f^*`$ its one-sided first variation at $c$ in the directions $`Ty`$, as a function of the smaller price $y$. It is the difference of the exposed projected slot functions. For any fixed $y$, the variation is exact for sufficiently small positive steps, by finiteness and piecewise linearity. These functions lie in the span of residual physical maximum values and smaller raw linear forms, by induction through the exposed graph. This includes the signed outputs even when a strict maximum becomes a bypass. A relation on dense smaller wall prices holds on every simple wall by continuity.

Every color contains a leaf tight at $c$ by the simultaneous choice, so $`f_i(c)=g_i(c)=0`$. Consequently

```math
                        P_{ij}^*=\min(f_i^*,j g_i^*).                \qquad (3)
```

Take a good group $i$ and its designated triple $`u,v,w`$. Write $`y_0`$ for the corresponding smaller joint contact above. At $`c+\epsilon T y_0`$ the full tight labels are exactly $`Z\cup C_s`$. Indeed every tight image lies in the smaller cone, so its dot product with $`y_0`$ is zero precisely when it lies in the indicated triple span. For sufficiently small positive $`\epsilon`$, labels outside $S$ stay slack.

Thus in each of the two trees of group $i$ exactly the designated leaf is zero there. In every other good group both trees are strictly positive. By (2) and the two chosen positive image factors there are constants $`a,b\gt0`$ with

```math
             f_i^*(y)=a H_u\cdot y,\qquad
             g_i^*(y)=b H_v\cdot y
```

in a neighborhood of $`y_0`$. To see this directly, choose a single small step giving the exposed slot formulas on a bounded neighborhood. Such a step exists since vertices not attaining at $c$ are separated by a fixed positive gap there, for finitely many wires. At the stepped price the tree with a single zero leaf agrees locally with the corresponding multiple of its leaf, and the value at $c$ is zero. Dividing by the step gives the displayed identities. Similarly $`f_l^*(y_0),g_l^*(y_0)\gt0`$ for every other good group $l$.

On the simple $w$ wall arbitrarily close to $`y_0`$, one can vary both $`f_i^*,g_i^*`$ independently over small positive values, keeping all other word gaps positive. The $D$ functions (3) of group $i$ give $D$ independent variations modulo linear forms there. Explicitly, fix a small $`g_i^*=t\gt0`$, and for each $j$ take the centered second difference with $`f_i^*=jt`$ and its two neighbors $`jt\pm h`$, $`0\lt h\lt t/2`$, along the same affine line. Twice the central value minus the two neighbors, divided by $h$, gives one for index $j$ and zero for every other index. Use $t$ small enough for all $D$ tests. Denote this vector of linear observations by $`O_i`$.

For another good group $l$ at most one of its $D$ comparisons can tie at $`y_0`$, since both readings there are positive. On a sufficiently small common neighborhood the others therefore equal one of just two functions up to scale, $`f_l^*`$ and $`g_l^*`$. Even if those functions have their own changes of slope there, the contribution under $`O_i`$ lies in at most three dimensions per other group, including the possible tie. Choose the neighborhood before the observation scales. Bad groups can be left out entirely when lower bounding rank.

Let $q$ be the number of good groups. Map a coefficient array of shape $`q\times D`$ to its linear combination of these $`qD`$ functions on the simple walls modulo raw forms. On the kernel, applying $`O_i`$ places the whole row of coefficients for $i$ in the subspace contributed by the other groups, of dimension at most $`3m`$. This holds simultaneously for every $i$. The kernel thus has dimension at most $`3mq`$. This argument does not sum possibly overlapping image dimensions.

It follows that for every such table

```math
                  \rho\ge q(D-3m)\ge(m-b_k)(D-3m).
```

Since $`g\le mD+3K`$, $`D=K`$ and $`b_k=2^{o(k)}`$, this proves (1). The same proof works at one omitted position through the direct rank bound. The extra uncolored-fiber requirement for later optional pruning was only imposed for $`r=\lceil\sqrt k\rceil`$.

## Repeating the rank test

**Splitting the dimension drop into stages cannot help against (1) if the intervening redesigns preserve the span of boundary values.** This includes repeating the [wall rank compression](transfer.md#counting-physical-gates), even with new records and new choices of center and map depending on each intermediate graph. In fact for that compression the final **value span** equals the one obtained by a single composite pullback. This equality holds for every starting graph. It does not assert equality for the height readings.

In dimension indexed by $j$ write

```math
 B_j=\{v:H_x\cdot v\ge0\text{ for all }x,\quad
                       H_x\cdot v=0\text{ for some }x\}.
```

Let $`V(G)`$ be the rational span on $`B_j`$ of the values of all wires of $G$ and all raw forms. Its dimension modulo raw forms equals the rank from dense simple **value** samples, by continuity. In fact every boundary point is approached on a simple wall by adding a vanishing Hamming penalty for one tight label. This rank is at most the number of physical maxima since additions give linear combinations.

First, the specified rank compression preserves $`V(G)`$. Each old value is a linear combination of raw values and scaled differences of new slots on the dense samples, hence on $`B_j`$. Conversely each new second slot is a sum of earlier wires. The corresponding first slot is that sum plus the scaled old retained value there. Other wires are additions or inputs. This proves both inclusions. In particular one need not assume anything about agreement away from $`B_j`$.

Second, an admissible operation $`(c,T)`$ to size $l$ acts on these spaces by one linear map. For $`y\in B_l`$ both $c$ and $`c+tTy`$ are in $`B_j`$ for all sufficiently small positive $t$. Indeed the cone equality supplies a nonzero tight lift of a smaller tight ray, and old slack gaps stay positive. Thus on this domain the rule

```math
                 F\longmapsto
                 \left(y\mapsto\lim_{t\downarrow0}
                       \frac{F(c+tTy)-F(c)}{t}\right)
```

depends only on the boundary restriction. All limits are exact slopes on short intervals. It sends raw forms onto raw forms by full column rank, and each wire to its exposed projected value. A strictly bypassed wire gives its selected child's value. With all other wires recorded, the image is exactly the new space. In particular an inclusion between two such spaces is preserved by any common next operation.

Third, suppose the next operation is $`(d,U)`$. For sufficiently small fixed $`\epsilon\gt0`$ the single operation

```math
                        (c+\epsilon Td,\ TU)
```

is admissible and gives the same exposed projected faces of the original graph. To check the cone, intersect the first cone equality with $`d^\perp`$. On each side all generators pair nonnegatively with $d$, so the intersection is generated by precisely those pairing to zero, with zero generators immaterial. On the original side this retains exactly the images of the new tight labels since old slack gaps stay strict. Applying $`U^\top`$ gives the second cone equality. For each wire, exposing its projected first face at $d$ amounts to exposing its first face at $`Td`$ before projection. Finiteness lets the same $`\epsilon`$ realize this second exposure at all original wires.

Induction now gives the value span assertion for any finite sequence, with one composite operation from $k$ to $`k-r`$. Even if each intervening redesign only **contains** the old boundary span, the final span contains the composite one. The proof of (1) used only that latter span modulo raw forms. Thus the same lower bound holds for the last graph's comparison count and every full record rank. The total dimension drop matters here. No lower bound on the cost of preserving just coverage follows.

## What extra freedom still buys

For the requested $r$ the fixed coloring left an uncolored word in every fiber of one ordinary projection. Keep one uncolored terminal per fiber and discard everything outside their ancestries. At the origin with zero substitution, these are the separate comparison segments for the smaller words. They cover and cost only $`2^n`$ maxima. Thus the direct lower bound on rank cannot be extended to every optional pruning **after** projection. At full size the same redesign using all $K$ separate segments also upper bounds $`M(k)`$, far below this graph's $g$.

Here is a combined test that handles both examples in this ticket. Fix $c,T$ as in the [transfer](transfer.md#statement). Select a family of tight full words whose nonzero images include a positive multiple of each smaller normal. Trace their generic simple patches in the original graph, following both slots of a first nonpoint comparison, both inputs of visited additions, and the chosen slot of each earlier visited comparison. Use consistent choices on each trace. First drop entire traces that disagree with any mandatory strict choice at the center. On the remaining traces keep both-marked gates and bypass one-sided maxima to the marked input, as in the [physical slot argument](../ac-charge-pruning/traces.md#which-traces-suffice). One may also keep additional intact suppliers.

To justify combining the tests, for each smaller simple price $v$ choose a selected representative of its ray and approach $`c+\epsilon Tv`$ along that full wall. Along a subsequence the same trace and slope pair recur. For sufficiently small steps the trace is compatible with all mandatory strict bypasses at $c$. Thus the preliminary filter loses none of the recurring traces used in this limit. Unmarked ties may be bypassed arbitrarily. In the residual graph the traced slopes are still attainable after the global bypasses, since each step on those traces survives. Pruning can only shrink the corresponding raw slope sets. Projection preserves their height difference by the nonzero image condition. This gives full smaller coverage, without requiring agreement away from those contacts. Rank compression then applies to that **one** residual graph. Equivalently keep all gates except the prescribed bypasses and discard unused gates last.

Consequently even the [record-low inequality](transfer.md#required-saving) would have to hold for all such combined tests on genuine comparison minima under a polynomial bound. The [first family](folding.md) shows that a rank change can greatly improve on slot deletion and ordinary directions. This family shows the benefit of using slots before taking rank. Neither supplies the missing $`M(k)f(k)/\sqrt k`$ loss on an actual minimum. Both spend many more comparisons than necessary.

## Controls and verification

All contact arguments use exact slopes or value changes. The [subtraction and approximation controls](transfer.md#controls-prior-work-and-replay) apply to the full graph and each realized full cover. No bound on the cost of an intersection follows. The exposure scales can be arbitrarily small and can depend on the whole graph. The lower bound uses value columns alone, so the choice among several witnesses, or concentrating a reading difference at one last maximum, cannot defeat it on this graph. Overlap is accounted for by the product bound on the kernel. Any number of unrelated breaks in other components cannot lower the value rank of the exhibited columns. The irredundancy and fractional statements refer to this graph before adding unnecessary components.

The earlier [rank test](../../reports/wall-rank.md) at `7f71c903cfc97f875f0634547ac8c871c8c4bb04` and [trace bound](../ac-charge-pruning/traces.md) apply to separate parts of the comparison. For simultaneous avoidance compare the [moment levels](../ac-build/levels.md) and [face example](../../reports/caps.md) at `7337826ac1ffe116bb4f6ebc3d695ae6ddbaa982`. The [sparse support count](../../reports/strict.md) also uses vanishing linear forms. Here the sparse sets are required to provide a separate pair of nonzero ray images in disjoint three-label contacts for **every** admissible map, followed by a simultaneous lower bound on surviving rank. The dimension estimate uses [Sauer, 1972, Theorem 1](https://www.sciencedirect.com/science/article/pii/0097316572900192). The December 31 to January 1 comparison included the published sprint and program index, semantic paper search on shattering, and the offline academic graph under the journal DOI. The [snapshot limits](transfer.md#controls-prior-work-and-replay) apply. There were 297 citing CS records and no outgoing references under this identifier. I did not find a preprint identifier or check every citing paper. Independent verification and priority remain open.

[Lean](Survival.lean) verifies (2), forced signs at a zero, the local identity of the two-absolute-value operation, the two centered differences, the joint rank estimate from the local subspace conditions and the passage of a finite linear relation to first variations. Its seven reports list only `propext`, `Classical.choice` and `Quot.sound`. The coloring, physical realization, determinant argument, contact geometry, composition of exposures and application of that estimate are written proofs. [Exact finite fixtures](survival.py) cover 2,916 visits over all 729 masks of a four-leaf block, 8,960 incidence tests for all triples on four bits and 4,608 centered differences with three interacting groups, at scales $`2^{-12}`$ and $`2^{-104}`$. The fixtures do not test all maps or the probabilistic existence assertion.

```sh
d=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-charge-rank
python3 -B "$d/survival.py"
node graph/github_math.cjs "$d/survival.md"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Survival.lean")
```
