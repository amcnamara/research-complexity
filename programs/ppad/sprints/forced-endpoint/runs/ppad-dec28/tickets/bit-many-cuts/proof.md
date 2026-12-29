# Exponential rank survives approximation on any fixed number of balanced cuts

**WIDTH · structure · candidate.** Yes, including three cuts. On the locality-two selector matchings of centre treewidth $k$, let $R$ be the sum of ordinary ranks on up to $q$ marked balanced partitions. At total variation error at most $`1/10`$,

```math
 \log_2 R\ \ge\ \frac{\log_2(4/3)}{2q-1}
             \left\lceil\frac{k+1}{4}\right\rceil
             +\log_2(629/800)-\frac12 .
 \qquad (4)
```

The estimate holds even when $q$ grows. For every fixed $`q\ge1`$, the minimum over all allowed choices is $`2^{\Theta_q(k)}`$. There is no restriction on cancellation among summands. For three cuts a sharper estimate below gives $`\log_2 R\ge(k+1)/24-O(\sqrt{k})`$.

The proof allows a different pair to witness each split of a group of copies. Two independent positions per group let us repair a choice that is good for the next cut while respecting all previous cuts. One projection for each phase and selector pattern then works for the **whole sum** and preserves all mass in that pattern.

## Observations and prices

Use the [printed family](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/selectors.md#the-printed-maps) on a connected simple graph $G$ with $`n\ge2`$ centres, $l$ edges, and treewidth $k$. Each local output uses at most two input bits. The genuine graph consists of a matching plus isolated strings. Use either forced colour $b$ and either convention for including the distinguished source in the law. The enabled endpoints are exactly as follows.

* All enables are one and the colour is $b$. Choose a phase $t$, independent data bits $`a_i`$ on the centres, and selectors $`d_e`$ on the oriented edges.
* For $`e=(i,j)`$, the bit $`z_e`$ copies $`a_i`$ when $`d_e=0`$ and $`a_j`$ otherwise. In phase zero both auxiliary bits are zero. In phase one the selected auxiliary repeats the same copy, the other is zero.
* Each setting has one word. The only other endpoints are the disabled source and its head. Each has all enables zero.

Let $U$ be uniform on these labels, omitting the source if specified. The enabled mass is $`\alpha=1-\eta`$ with $`\eta\le 1/(2^{n+l}+1)\le1/9`$. The length of a label is $`m=2+2n+4l`$. The explicit description with wire indices costs $`N=\Theta(m\log(m+1))`$ bits.

Mark the data bits using $G$ alone as in the [balance proof](https://github.com/amcnamara/research-complexity/blob/d36b88dc56c9ab85332ce5bc8b879b16b914b8dc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/cuts.md#precise-balance-and-bounds). Every allowed cut places between one third and two thirds of these marks on each side. The crossing graph edges between centres whose data are on opposite sides admit a matching of size at least $`s=\lceil(k+1)/4\rceil`$. To recall why, maximize the minimum crossing vertex cover size over marking sets. A bound $v$ on that maximum gives a tree decomposition with bags of size at most $`4v`$ by recursing with a boundary of at most $`3v`$ vertices. Mark $`3v+1`$ vertices including the boundary, take a balanced cut and add its cover to the boundary for the root bag. Each side has at most $`2v`$ marks, so recurse on that side plus the cover with its inherited boundary and the cover. Each child omits a mark, retains the required intersections and contains all edges assigned to it. Small subproblems use one bag. This proves $`k+1\le4v`$. The crossing graph is bipartite, so cover and matching sizes coincide. The proof works with **any** marks giving the matching guarantee. Other physical bits can be placed anywhere.

After reading the entire description choose up to $q$ unordered balanced bipartitions of all physical bits, fixed across words. Supply real functions $`M_j`$ with arbitrary signs. Combine terms on the same split before charging the real matrix rank $`r_j`$ of each function across its own split. Write

```math
 Q=\sum_{j=1}^q M_j,\qquad R=\sum_{j=1}^q r_j,\qquad
 Q\ge0,\qquad \sum_x Q(x)=1,\qquad
 \delta=\tfrac12\|Q-U\|_1 .
```

We may pad a shorter list with zeros on any allowed cuts. There is no bound on individual terms, precision, off-support values or cost of choosing the representation. There is no uncharged random selection of a new partition at evaluation time. The selector bits below belong to the labels.

## Three cuts without a common crossing pair

Fix a phase and selector pattern $`y=(t,d)`$, the enabled flags and the colour. Under the conditional target, all remaining bits are constant or copies of one of the independent fair data bits. Form a group for each data bit, including that bit and all its repetitions. Let $`h_j(y)`$ count groups meeting both sides of cut $j$. A position has a mask giving its sides on all cuts.

Already at three cuts a group with masks $`000,110,101`$ splits on all cuts but has no opposite pair. Take the clique on $`3v`$ centres in three equal classes $A,B,C$ with these data masks respectively. Mark all data. The three cuts each isolate one class up to reversal. They have three different crossing matchings, for example the ones pairing $A$ with $B$, $B$ with $C$, and $C$ with $A$ in order. Each has size $v$. Give the copy and both auxiliaries of a cross-class edge the mask of the **third** class. For internal edges use the class of their ends.

In every pattern, a matching between $B$ and $C$ gives $v$ distinct selected data groups with a copy in $A$, hence $`h_1\ge v`$. The other two matchings similarly give $`h_2,h_3\ge v`$. This remains true whatever the selectors do. No pair in any group crosses all three cuts.

Here there is an elementary choice with all absolute imbalances at least $`u=\lfloor v/2\rfloor`$. Give a pair of classes capacity equal to the number of groups containing both masks. At most one of the three capacities is less than $u$, since two such capacities would sum to less than $v$ at their shared class, bounding its split count from above. Take two pairs with capacities at least $u$, sharing a class. Their eligible groups have union size at least $`v\ge2u`$ by the same split count. Select $u$ distinct groups for each pair without overlap, using groups eligible for only one first. Use the shared class as row in all these groups. Up to cut reversals the three imbalances are $`2u,-u,-u`$. This argument preserves every pattern and yields $`R\ge(629/800)2^u`$ by (6) below. For example, with $`v=4`$ any three rank-one summands give a right hand side in (6) of at most $`3/4`$, already too small at the requested error.

For **arbitrary** three cuts, let $`h=\min_j h_j`$ in the current pattern. The [integer selection lemma](pairs.md) gives $`\lfloor(h+2)/5\rfloor`$ on every cut without any assumption on the masks. We improve this to $`\lfloor h/3\rfloor`$ below using a fractional choice and a tie argument. Either gives exponential rank for fixed error.

## Comparison in one pattern

For an arbitrary number of cuts we use the following matrix comparison. In every enabled pattern choose at most one ordered pair of distinct positions from each group. Interpret their first positions as row bits and second positions as column bits. Let $p$ be the number retained and $`D_j`$ the absolute difference of row and column counts on one side of cut $j$. Both $p$ and these counts can depend on $y$.

Form a matrix by **summing out all other free bits**, including unselected copies and auxiliaries. Never check consistency before summing. The target becomes $`u_y I`$ of order $`2^p`$, where $`p_y=\alpha/2^{l+1}`$ is the target mass of the pattern and $`u_y=p_y/2^p`$. Every label contributes to exactly one cell. Let $`B_y`$ be the projected output. It is nonnegative with mass $`m_y=Q(y)`$ on this enabled pattern, possibly zero.

Pins and single-bit sums preserve products across each physical cut. Factor each $`M_j`$ into $`r_j`$ products. Orient its cut so the first side has a surplus of row bits or a tie. If that side sees $f$ column bits and the other side sees $g$ row bits, then $`f+g=p-D_j`$. Fix those $`f+g`$ bits and include their separate row and column indicators. The resulting matrix of one product is an outer product. Sum over the assignments and then the products on all cuts. This [factorization](https://github.com/amcnamara/research-complexity/blob/d36b88dc56c9ab85332ce5bc8b879b16b914b8dc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/routing.md#the-competing-terms) gives

```math
 \mathrm{rank}(B_y)\le 2^p
  \min\left\{1,\sum_j r_j2^{-D_j(y)}\right\}.
 \qquad (5)
```

Only the final matrix incurs a mass charge. Let $`T_y=\sum_i\min(u_y,(B_y)_{ii})`$. By the [diagonal bound](https://github.com/amcnamara/research-complexity/blob/2392e9e1f409c0037d816b05db27f1476da3b1aa/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-approximate-cuts/overlap.md#estimate), $`T_y^2\le m_y u_y\,\mathrm{rank}(B_y)`$. In brief, if $`s_i`$ is column mass, normalizing nonzero columns gives $`\sum_{i:s_i\gt0}(B_y)_{ii}/s_i\le\mathrm{rank}(B_y)`$. Cauchy–Schwarz on the credits divided by $`\sqrt{s_i}`$ gives the estimate. Columns of mass zero receive no credit.

Group all other words into one exceptional bin, charging overlap at most the square root of $`\eta`$ times the square root of its output mass. Total output mass over the bins is one. Merging cells increases or preserves overlap, so $`1-\delta`$ is at most the total merged overlap. By Cauchy–Schwarz across bins and (5),

```math
 \gamma:=\frac{(1-\delta)^2-\eta}{\alpha}
 \le \mathbb E_y\min\left\{1,\sum_j r_j2^{-D_j(y)}\right\},
 \qquad
 \gamma\ge629/800\quad\text{if }\delta\le1/10 .
 \qquad (6)
```

The average is over the enabled **target**. No output stratum needs to be renormalized. These are the [two-cut projection and overlap steps](https://github.com/amcnamara/research-complexity/blob/2392e9e1f409c0037d816b05db27f1476da3b1aa/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-approximate-cuts/proof.md#why-arbitrarily-large-cancellation-is-harmless-here) with a sum over all the given cuts.

## Different discounts on the same projection

Choose one fixed crossing matching of size $`s_j\ge s`$ for each cut. On an edge of that matching, $`z_e`$ lies on one side of the cut and copies from the opposite side with probability one half. Those events are independent within the matching and give distinct split groups. Let $`H_j`$ count the successes. Then

```math
 h_j\ge H_j,\qquad H_j\sim\mathrm{Binomial}(s_j,1/2).
```

Dependence between the counts for different cuts is unrestricted. In each pattern take

```math
 a=2q-1,\qquad d_j=T_q(H_j),\qquad
 T_q(H)=\left\lfloor\frac{H+q-1}{a}\right\rfloor.
```

We can achieve $`D_j\ge d_j`$ **simultaneously**. Skip zero targets and process the others in increasing target order. On reaching $j$ the earlier exclusions cost at most $`(q-1)(2d_j-1)`$. Adding $`d_j`$ still costs at most $`H_j`$, as required in [(1)](pairs.md). Thus no shared high-probability event is needed.

Put $`z=2^{-1/a}`$ and $`\beta=(1+z)/2`$. Since $`H\le aT_q(H)+q-1`$,

```math
 \gamma\le\sum_j r_j\,\mathbb E_y 2^{-T_q(H_j)}
 \le z^{-(q-1)}\sum_j r_j\beta^{s_j}
 \le\sqrt2\,R(3/4)^{s/a}.
 \qquad (7)
```

Indeed $`\mathbb E z^{H_j}=\beta^{s_j}`$, $`z^{-(q-1)}\le\sqrt2`$ and $`\beta^a\le(1+z^a)/2=3/4`$ by convexity. This proves (4). In particular if $`k/q\to\infty`$ and $`\log_2 R=o(k/q)`$, the error tends to one since $`\eta\to0`$.

For all sufficiently large $k$ we even have $`\log_2 R=\Omega(k/q)`$ **uniformly in** $q$ at the stated error. For large $`k/q`$ absorb the additive constant in (4). For bounded $`k/q`$, total rank one would give a one-cut representation, excluded by (7) with $`q=1`$ for large $k$. When $q$ counts the actual nonzero ranks we also have $`R\ge q`$.

## A stronger fixed-cut exponent

Here we use [Ball's Theorem 2′, page 4](https://arxiv.org/pdf/math/9201218#page=4) ([1991 publication](https://doi.org/10.1007/BF01245089)), the established fractional input to the [exact estimate](https://github.com/amcnamara/research-complexity/blob/d36b88dc56c9ab85332ce5bc8b879b16b914b8dc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/cuts.md#fractional-paths-with-simultaneous-bias). With zero offsets it says that for any real square matrix of diagonal one and nonnegative weights with sum at most one, some vector of absolute sum at most one has image of absolute value at least the specified weight in every coordinate.

In the current pattern allow each row or column slot its own probability vector on positions of its group. The bias vector of signed counts is linear in these probabilities. For each cut $j$ choose its maximizing pair assignment of bias $`h_j`$. Form a matrix with these bias vectors as columns, dividing row $i$ by $`h_i`$. Omit indices with $`h_i=0`$ before division. If none remain the assertion is automatic. The diagonal is one. Apply Ball with weights $`\lambda_i\ge0`$ summing to at most one. A negative coefficient reverses all pairs of that column, and spare weight repeats positions. Mixing the resulting choices gives absolute biases at least $`\lambda_i h_i`$ simultaneously.

**Rounding.** Fix signs attaining these inequalities, including arbitrary signs for zero biases. Maximize a common additive slack $w$ subject to each signed bias being at least $`\lambda_i h_i+w`$. Include all cuts. Use unrestricted real $w$ and take a vertex attaining the maximum. Such a vertex exists since the slot simplices are compact and the maximizing face is nonempty and bounded. The optimum is nonnegative.

Let $`m_l`$ be the number of positive probabilities in slot $l$. At this vertex $`\sum_l(m_l-1)\le q-1`$. Otherwise the directions within those supports, together with variation in $w$, have dimension greater than $q$. Preserving all $q$ differences between signed bias and slack leaves a nonzero perturbation valid in both directions, contradicting extremality.

Round each slot to a position of highest probability. On every cut the loss in that slot is at most $`1-1/m_l\le(m_l-1)/2`$. The total loss is at most $`(q-1)/2`$. For $`q\ge3`$ it can be made **strictly** smaller. Equality requires exactly $`q-1`$ undecided slots, each tied between two positions of probability one half. For a particular signed cut to lose exactly the bound, every one of these slots must round in its unique losing direction. This excludes at most one of the $`2^{q-1}\gt q`$ possible roundings per cut. Choose a remaining rounding. Repeated positions still mean omission.

For three cuts take equal weights $`1/3`$. Integer imbalances strictly greater than $`h_i/3-1`$ give at least $`\lfloor h_i/3\rfloor`$ on each cut. In general this argument permits asymmetric thresholds and gives, by (6),

```math
 \gamma\le 2^{(q-1)/2}\sum_j r_j
 \left(\frac{1+2^{-\lambda_j}}2\right)^{s_j}.
 \qquad (8)
```

This tradeoff charges each rank on its own partition. It is useful for few cuts. For many cuts (7) avoids the growing rounding factor.

**Typical patterns.** For the next bound use matchings of the same size $s$ by taking subsets. Put $`g=\max(0,\lceil s/2-\sqrt{qs}\rceil)`$. Each $`H_j`$ has variance $`s/4`$, so the probability that any count falls below $g$ is at most $`1/4`$ by the second moment and a union bound. Charge these bad patterns the full cap one in (6). On the rest take weights $`1/q`$ and obtain $`D_j\ge g/q-(q-1)/2`$. If $`\pi\le 1/4`$ denotes the bad probability, (6) gives $`3/4\le\gamma\le\pi+(1-\pi)R2^{-g/q+(q-1)/2}`$. Hence the good-pattern bound multiplying $`1-\pi`$ is at least $`2/3`$. Consequently

```math
 R\ge(2/3)2^{g/q-(q-1)/2},\qquad
 \log_2 R\ge\frac{k+1}{8q}-O_q(\sqrt{k})
 \quad\text{for fixed }q .
 \qquad (9)
```

For three cuts one may use $`R\ge(2/3)2^{\lfloor g/3\rfloor}`$. The first inequality of (9) is valid for every $q$. This reasoning allows an approximant to discard entire rare patterns and to concentrate all signed cancellation there.

## What the bounds do and do not settle

The [exact many-cut test](https://github.com/amcnamara/research-complexity/blob/d36b88dc56c9ab85332ce5bc8b879b16b914b8dc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/cuts.md#precise-balance-and-bounds) obtains $`\log_2 R\ge(\sum_j 1/s_j)^{-1}-(q-1)/2`$ from paths in the centre graph. It relies on exact support under pins that can have tiny probability. The [two-cut deletion example](https://github.com/amcnamara/research-complexity/blob/2392e9e1f409c0037d816b05db27f1476da3b1aa/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-approximate-cuts/proof.md#attempts-to-evade-the-test) already erases such a witness at low error. Here we first expose the actual selectors. In the resulting disjoint copy stars the maximum crossing matching size is $`h_j`$, since each split star supplies one crossing edge. A path in a star is useful just for its two ends. This explains why a fractional argument like the exact one can work **after** changing the projection. The product of slot choices also permits (7) for growing $q$ without the [extra linkage property](https://github.com/amcnamara/research-complexity/blob/d36b88dc56c9ab85332ce5bc8b879b16b914b8dc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/cuts.md#a-choice-of-marks-that-works-for-many-cuts) of a special marking set.

**Sharpness of the leading three-cut bias.** More generally fix $q$ and take $`qv`$ groups, divided into $q$ batches of $v$ groups indexed from zero. In each group permit just two complementary masks. In batch $i$ one mask is on the first side for cuts $`j\le i`$ and on the second for $`j\gt i`$, with cuts indexed from zero. Every group splits on all cuts. For any paired projection the signed bias changes by at most $`2v`$ between consecutive cuts and after $q$ steps it is the negative of the first bias. So some absolute bias is at most $v$, counting the final complement as the initial cut. Choosing only one batch and orienting it consistently attains $v$. In particular the three-cut guarantee $`h/3`$ at multiples of three cannot be improved for arbitrary groups.

These masks occur in a genuine stratum. Take $v$ even on a clique of $`qv`$ vertices, mark all data, and assign the two data masks equally within each batch. Orient a Hamiltonian cycle cyclically and all remaining edges arbitrarily. In an all-zero selector tail pattern each vertex supplies its outgoing copies. Put its cycle copy at the complementary mask and all other outgoing copies at the data mask. Every data cut is balanced. The example tests the choice lemma in one stratum only.

**A limit even when all patterns are available.** Take the [bounded-degree graphs of linear treewidth](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/width.md#how-large-can-the-gap-be) with even $n$, degree at most 42 and $`k+1\ge n/4`$. Use the original marks. Order the vertices on a circle so that antipodal pairs have matching marked status, except for one mixed pair if the number of marks is odd. Every half-circle of $`n/2`$ consecutive vertices is balanced since it takes one of each pair. Put each centre's bits and all four bits of each outgoing edge in a packet there, assigning the two global bits to any packet. Every packet has size at most $`L_0=4+4\cdot42`$.

For $`1\le q\le n/2`$ take half-circles starting at $`\lfloor jn/(2q)\rfloor`$ for $`0\le j\lt q`$. The next half-circle at $`j=q`$ is the complement of the first. These $q$ unordered cuts are distinct. For **any** projection in **any** pattern, a position carries value one if a row, minus one if a column, zero otherwise. Consecutive signed sums differ by at most $`2L_0\lceil n/(2q)\rceil`$. As above, some cut has

```math
 D_j\le L_0\lceil n/(2q)\rceil=:B .
```

Thus hypothetical ranks $`r_j=2^B`$ satisfy every inequality (6), even at zero error and with any pattern-dependent choices of pairs. The cap is one in every pattern. The log of their sum is $`O(k/q+\log q)`$, matching the order forced by these inequalities on nonzero ranks. This adapts the [exact rotating intervals](https://github.com/amcnamara/research-complexity/blob/d36b88dc56c9ab85332ce5bc8b879b16b914b8dc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/cuts.md#a-choice-of-marks-that-works-for-many-cuts) to physical coordinates. It bounds what can follow solely from (6). Existence of actual summands with those ranks remains unproved.

**Upper bound and circuits.** The [exact one-cut representation](https://github.com/amcnamara/research-complexity/blob/d36b88dc56c9ab85332ce5bc8b879b16b914b8dc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/cuts.md#one-balanced-cut-suffices-for-the-upper-bound) has rank at most $`2^{k+2}+2`$. Briefly, remove a bag of size at most $`k+1`$ balancing the marks and group components and individual bag vertices into two balanced sides. Put each crossing edge's bits opposite one of its incident bag vertices. Fix the bag data and the phase. The enabled constraints separate across that cut. Add at most two disabled atoms. This proves the claimed order for fixed $q$.

In a smooth decomposable circuit with real weighted sums, binary products, one-bit or constant leaves and full root scope, follow all sum inputs and a consistently chosen child with most marks at products. Stop at the first scope with at most two thirds of the marks. It has more than one third. The [physical gate accounting](https://github.com/amcnamara/research-complexity/blob/d36b88dc56c9ab85332ce5bc8b879b16b914b8dc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-limited-cuts/cuts.md#physical-gates-and-reused-contexts) combines all incoming multipliers of a reused stop on complementary variables before multiplying by that stop. Thus there is at most one product per physical stop, even with unbounded reuse. If those stops give at most $q$ unordered cuts, the number $L$ of physical gates satisfies $`L\ge R`$. It is also at least $m$ by full scope. The [common layout compilation](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/selectors.md#matching-order-of-growth) gives $`O(m^2)2^{O(k+1)}`$ gates on one such cut, with construction cost $`2^{O(k+1)}\mathrm{poly}(N)`$ including the decomposition. Thus for fixed $q$ the optimal $`\log_2 L`$ is $`\Theta_q(k+\log m)`$.

On the linear-width families, fixed $q$ costs $`2^{\Omega_q(N/\log N)}`$ rank and gates. For general growing widths, polynomial rank or gate cost forces $`q=\Omega(k/\log N)`$ by (4). Logarithmic width still allows polynomial cost. The bounds concern representation of a probability law. On these very inputs one printed table entry $`S_c(0)=b`$ gives the forced colour, within one scan. Nothing forces a separator to represent that law or to expose the stipulated cuts.

### Reuse, redesign and mixed inputs

The descent argument counts each physical stop once regardless of how many paths reach it. More explicitly, start with outside multiplier one at the root. Process gates in parent-before-child order, distributing through each sum with its weights and multiplying by the unused sibling at each followed product. At any visited gate the incoming functions use only its complementary bits, by smoothness and disjointness. Add those functions before propagation. Distributivity gives the same root sum as unfolding, with one product for each distinct stop. A heavier child of a scope still above two thirds has more than one third of the marks, as required. Its incoming contexts can themselves be complicated. We permit arbitrary functions on each side for the rank bound, so there is no charge for computing those contexts, weight precision, fan-out or incoming wires. A redesign can change every gate, scope, layout and coefficient after seeing the instance. Applying the same proof to the new physical circuit uses its **new** partitions and cost. It gives no upper bound on their number for arbitrary sharing. Under the claimed partition budget it rules out all such redesigns of the law at the stated cost. A redesign that merely computes the required bit can discard the labels altogether.

For a concrete reuse test, start with the one-layout construction for $U$. Add two full-scope constant-one products whose root splits are any two other balanced cuts. In each branch reuse the full-scope gate twice in a sum at each of $v$ successive stages, inserting a one-input identity for the second use if needed. Add one branch at the root and subtract the other. This adds $`O(m+v)`$ physical gates and wires, uses weights of magnitude one on the added wires and creates $`2^v`$ paths to each initial product. The added functions $`\pm 2^v`$ cancel on every word. Each costs at most one extra rank on its own cut, and there are at most three distinct stop partitions overall. The base circuit still pays for $U$.

Even an entrywise **limit** of redesigned real sums with uniform bounds $`q,R`$ on a fixed instance satisfies the same rank obstructions if its limit is a probability law. To see this, pass to a subsequence with the same unordered partitions and rank tuple, of which there are only finitely many under the bounds. Fix any permitted projection in each pattern. Bound (5) on that sequence passes to its limit since the corresponding larger minors vanish and determinants are continuous. This step uses no mass estimate on the approximants or their individual terms. Apply (6) to the limit. No claim that the individual summands converge is required.

For a [separate control](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/selectors.md#decision-for-the-sprint), add one preserved tag, zero at the source. Keep the construction on tag zero. On tag one, flipping colour and preserving other bits in both maps adds only mutual two-cycles. They contribute no endpoint mass, so (6) is unchanged after also pinning tag zero in the enabled patterns. Alternatively use two distinct constant proposal words on tag one, both of colour $`1-b`$, one for each map. Exactly one opposite-colour edge survives, from the predecessor proposal to the successor proposal. This is mixed. If testing its label law one must include these two extra atoms in the exceptional mass in (6). The representation estimate uses the resulting $`\eta`$. Either colour is allowed on that mixed input. The same cheap rule may still return $b$. Both controls have locality at most three and add one bit to the label. The rule handles the two promised images here. This leaves its behaviour on other promised descriptions unspecified.

An unrestricted implication would need a separate theorem forcing every cheap separator, despite arbitrary Boolean gates, reuse and every choice of mixed answers, to supply such a law with polynomial rank and sufficiently few distinct cuts. The easy-colour example defeats that inference from correctness restricted to this family. No unrestricted implication is used or obtained.

See [comparisons and replay](checks.md) for the scope of the formal proofs, adverse tests and unresolved priority.
