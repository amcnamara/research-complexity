# How many comparisons must combine the two sides of a price cut?

**Author candidate for TENSOR.** Let $`C_n`$ be the convex hull of the singles and unordered pair products of $n$ bits, in $D=n(n+1)/2$ coordinates. Partition these **original price coordinates** arbitrarily as $A,B$, with $`k=|B|\le |A|`$. As $k$ grows, every signed affine and binary maximum graph computing the scalar support needs

```math
 G_{\rm joint}=\Omega(k\log k)                                                   \qquad (1)
```

physical binary maxima even when **all separate processing is free**. In particular every balanced split costs $`\Omega(D\log D)`$ joint maxima. This holds when the split and the graph are chosen together. The graph can even change with the split. The estimate holds for the difference itself after arbitrary cancellation, with no requirement to recover a witness or the two terms.

The proof uses a real matrix rank of one-sided derivatives. Its logarithm has sharp order $`k\log k`$ on this family. The gain over the [earlier total count](https://github.com/amcnamara/research-complexity/blob/fe9030ddeae05df18f959085b8d8bd16d0da82c2/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) is the localization to **joint** work under free separate features. The bound still allows the same gates to serve every cut.

## Model and the physical operation

Before the joint graph runs, each side can supply any finite list of real-valued features of **its own** prices. Include raw prices if desired. The lists and graph are fixed for all prices. Joint affine operations with arbitrary signed real coefficients and biases are free. A binary maximum costs one, once per physical gate, with arbitrary reuse, skip wires and depth. There is no randomness. There are no bit, wire, depth, dimension or uniformity bounds on the competing description.

* For exact values on all real prices, even discontinuous separate features are allowed.
* For any fixed finite absolute error on all real prices, allow arbitrary finite separate affine/max graphs. In fact, it suffices that every separate feature $f$ has a finite limit of $`f(\lambda x)/\lambda`$ on every ray as $`\lambda\to+\infty`$. Take these limits at the input to the joint graph and delete its biases. Induction gives exact support by positive homogeneity and the error bound. No conclusion about error on a finite box follows.

In an ordinary graph one can first collect every occurrence of the same earlier signal. Write a maximum of $u,v$ as $`v+[u-v]_+`$, where $`[t]_+=\max(t,0)`$. If the **realized increment** $`[u-v]_+`$ is $f(a)+g(b)$ on the separate prices $a,b$, supply those two terms for free and bypass that comparison. The other orientation works as well. For an ordinary finite graph such terms can be obtained by freezing the opposite argument at zero and correcting the double constant. They therefore qualify also in the error model. Perform all such bypasses in gate order. This charges only remaining physical operations, including when the same input is reused on both sides of a comparison. In particular a joint wire or a copied maximum alone earns no charge. The lower bound also applies after any further valid redesign in this model.

## A rank that charges these operations

For a polytope $P$, fix prices $a$ on $A$. For each price $b$ on $B$ make a column with entries indexed by directions $z$ on $A$,

```math
 H_b(z)=\lim_{\epsilon\downarrow0}
 \frac{h_P(a+\epsilon z,b)-h_P(a,b)}{\epsilon}
 =\max_{p\in F_P(a,b)} z\cdot p_A .                                           \qquad (2)
```

Here $`F_P`$ keeps the **whole** maximizing face. A finite vertex list proves (2), since every strict loser stays out for sufficiently small steps in a fixed direction. Rank is ordinary real rank, equivalently the supremum over finite submatrices. We may vary only a subset of $A$, keeping all its other coordinates fixed and taking $z$ supported on that subset.

**Record lemma.** For ordinary separate networks the rank at each fixed $a$ is at most $`3^G`$ for $G$ joint binary maxima. For arbitrary separate features and exact values, the same bound holds at some $a$ in every nonempty open box of the varying coordinates.

Indeed, at each $b$ record left, right or tie at every joint maximum. For two equal records, make the same small change to the vector of left features, keeping the respective right features fixed. The **output increments** agree for all sufficiently small such changes. Strict gates keep their winner by continuity in feature space. At a tie the increment is the maximum of the two increments. Affine gates combine increments linearly. This induction uses the original shared graph once. Continuous left features suffice at every base.

For arbitrary left features write $L(x)$ for their joint vector on the varying coordinates. For each open ball $V$ of a countable base in feature space exclude the boundary of the closed set $`\overline{L^{-1}(V)}`$. These boundaries are nowhere dense. By the Baire theorem pick $a$ in the prescribed box outside their union. For any two right prices with the same record, choose such a ball containing $L(a)$ small enough for the increment equality. Its preimage is dense in a neighborhood of $a$. Since the two **target** increments are continuous in left prices, they agree on that neighborhood. Thus equal records give identical columns in (2). The choice of $a$ works simultaneously for every pair, including prices chosen after $a$.

**Ceiling.** For any binary hull $P$, at fixed $a$ there are at most $`(k+2)^k`$ distinct columns. For each occurring binary $B$-word $y$ keep its best left score $`c_y`$ and all generators attaining it. The active words maximize $`c_y+b\cdot y`$. Their set determines the column. Choose an affine basis of those words and pad by repetitions to length $k+1$. Their average is in the relative interior of the projected active hull. Two sets giving the same average have the same lifted average in the hull of $`(y,c_y)`$, since both are at the uppermost height there. Each maximizing affine hyperplane then contains every basis point from the other list by equality at their average. On either active set height is affine in $y$, so the entire other set is tight. The integer sum encoding the average has $k+2$ possibilities per coordinate.

## Putting the same readings on both sides

We need $`R=\Omega(k)`$ distinct selector-payload cells $(i,j)$ in $`t=O(k^{3/4})`$ nonempty rows. Each cell must have one coordinate in each side reading the **same** product $`y_i x_j`$ when the prescribed identifications of bits hold. The products use independent selector bits $`y_i`$ and payload bits $`x_j`$, except for an allowed single selector pinned to one. Every chosen coordinate is used for only one cell. All identifications are fixed before choosing the prices that vary. Here is a proof uniform in the cut for sufficiently large $k$.

1. **Many singles in $B$.** If at least $k/2$ singles lie in $B$, choose an anchor label incident to at most $2k/n$ pairs in $B$, by averaging. Pin it to one. Keep the singleton labels in $B$ other than the anchor whose pairs with the anchor lie in $A$. There are at least $k/2-1-2k/n$ of them. These singles and pairs give one row.

2. **Many pairs in $B$.** Otherwise color the $B$ pairs red and the $A$ pairs blue. Call a vertex high if its red degree is at least $`k^{1/4}`$. At most $`2k^{3/4}`$ vertices are high. Either at least $k/4$ red edges meet a high vertex, or at least $k/4$ have two low ends. Orient a family of this size from a high end in the first case and arbitrarily in the second.

3. Randomly place the $n$ labels without replacement into a fixed array of $`\lfloor n/4\rfloor`$ ordered selector pairs, as many ordered payload pairs and the remaining slots. Keep each chosen directed edge whose tail and head land respectively in first selector and first payload slots, with the pair between their **second** slots blue. For each edge the first event has probability at least $1/25$ for large $n$. Conditional on those slots, the two mates are uniform distinct remaining labels. At least $`\binom n2-k-2n`$ blue edges remain, giving conditional probability at least $1/3$ for large $n$ by $`k\le D/2`$. Some placement keeps at least $k/300$ edges. Equate the bits within each pair of slots. The retained red and blue coordinates now agree.

4. High tails already give the required row bound. In the low case randomly assign the selector pairs independently to $`\lceil\sqrt k\rceil`$ groups and identify all selector bits in each group. For each retained edge, fewer than $`k^{1/4}`$ other retained edges have that payload head. The probability of a collision in its group is at most $`k^{-1/4}`$ by a union bound. Some assignment retains at least $k/600$ collision-free cells. Delete unused rows. This is an existence argument for tests of a given cut.

## A fixed left chart with factorially many responses

Let $`J_i`$ list the columns retained in row $i$, with size $`r_i`$. Discard unused payload labels, leaving $m$ payload bits. Order each $`J_i`$ independently, fixing one designated **last** element in each row. Write $`p_i(j)`$ for position starting at one. Set $`s=\sum_j x_j`$, $`u=\sum_i y_i`$ and $`P=m^2+1`$. On the identified configurations give score

```math
 s^2-P(u-1)^2
 -\sum_i\sum_{j\in J_i}(2p_i(j)-1)y_i x_j
 -P\sum_i\sum_{j\notin J_i} y_i x_j.                                      \qquad (3)
```

A constant can be dropped. This is the [ordered-prefix score](https://github.com/amcnamara/research-complexity/blob/fe9030ddeae05df18f959085b8d8bd16d0da82c2/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md#independently-ordered-prefixes) with row-specific allowed payloads. The score is negative if $`u\ne1`$ or an excluded label is used in the active row. Otherwise the sum of any $s$ chosen odd weights is at least $`s^2`$, with equality precisely on the prefix of length $s$. All and only those prefixes, including the empty prefix in every row, tie at zero.

Use representative bits in the fixed terms. Put each variable odd price on its $B$ coordinate. Add a free price parameter $`a_{ij}\in(-1,1)`$ on the matching $A$ coordinate and subtract it from that $B$ price. These changes cancel under identification. The $A$ prices are now fixed across every tuple of orders at the chosen parameter. The right prices can depend on the chosen test point, while **the circuit is fixed**.

To impose equality of copies, subtract $`M(x-x')^2`$ along a tree per group. Pin unused labels to zero and the anchor, if any, to one by the analogous squared penalties. Take $`M=m^2+2R+1`$. Before dropping constants, every incorrect configuration scores at most $`m^2+2R-M\lt0`$ because the odd prices and exclusions are nonpositive and the two perturbations per cell contribute at most $2R$. All penalties are linear in the displayed single and pair coordinates up to constants. Coefficients are added when a coordinate has several uses. The fixed part has polynomial magnitudes in $n$ and $`O(D\log(2n))`$ bits in a dense list. For ordinary continuous separate networks one can take $a=0$ in this chart for exact values, or after homogenization for bounded error. The generic point for discontinuous features need not have a finite encoding.

Vary just the chosen $A$ coordinates in direction $`z=(z_{ij})`$, with the $B$ side held fixed. For a tuple of orders $`\sigma`$, equation (2) now reads

```math
 H_\sigma(z)=\max_{1\le i\le t,\ 0\le l\le r_i}\ \sum_{p_i^\sigma(j)\le l} z_{ij} .
                                                                         \qquad (4)
```

The maximum includes zero. It reads the scalar directional response and makes no tie-breaking choice.

## An explicit left inverse

For each test tuple $`\pi`$ use all signs on the set $X$ of nonterminal cells. Write $`S\subseteq X`$ for the positive signs. In each row assign its nonterminal positions under $`\pi`$ the magnitudes $`1,2,4,\ldots,2^{r_i-2}`$ in that order, with those signs. Give the last position minus the sum of the others so that every row totals zero. Denote this direction by $`z_{\pi,S}`$. Add one to the terminal entry of just the first row to form $`z^+_{\pi,S}`$.

In a row read in order $`\sigma`$, each nonempty proper prefix has the sign of the largest magnitude so far. This uses the strict dominance of each power over all smaller powers combined. Call a cell a record when its magnitude is the largest so far, excluding the terminal. Let $`M_{\pi,\sigma}\subseteq X`$ be the cells which are **not** records. Then

```math
 H_\sigma(z^+_{\pi,S})-H_\sigma(z_{\pi,S})
 ={\bf1}\{S\subseteq M_{\pi,\sigma}\}.                                    \qquad (5)
```

Indeed only a full row total changes, from zero to one. A positive proper prefix already attains at least one by integrality. If no such prefix exists, the maximum rises by one. This condition holds exactly when every record is negative. The missed set is empty precisely when each row reads in increasing order of its assigned powers, that is, $`\sigma=\pi`$. Consequently

```math
 \sum_{S\subseteq X}(-1)^{|S|}
 \big[H_\sigma(z^+_{\pi,S})-H_\sigma(z_{\pi,S})\big]
 ={\bf1}\{\sigma=\pi\}.                                                   \qquad (6)
```

This proves linear independence over the reals. The directions require $O(m)$ bits per entry. The exponentially many tests certify rank, with no claim that they are performed by the competing graph.

For $`L=\sum_i(r_i-1)=R-t`$ the number of columns is $`\prod_i (r_i-1)!`$. Its natural logarithm is at least $`L\log(L/t)-L`$ by the integral bound for factorials and convexity, with $`0\log0=0`$. We have $`L=\Omega(k)`$ and $`t=O(k^{3/4})`$, so this is $`\Omega(k\log k)`$. Apply the record lemma at a single left point in the chart. This proves (1) for every cut. The binary ceiling bounds the same logarithm by $`k\log(k+2)`$.

**Scope.** Any binary tree of original price inputs has a balanced edge (descend from the root through a child with more than two thirds until none exists, then take the larger child). Even minimizing over trees and giving away both sides at that cut retains the order $`D\log D`$. The theorem holds for arbitrary DAGs at a coordinate split without extracting any tree from the DAG. Arbitrarily mixing original prices before declaring the sides changes the model. An unrestricted scalar graph may mix them by free affine gates **after** the split. Neither a bound on joint gates for every cut nor linear independence of the columns adds costs across cuts. No conversion from arbitrary linear lifts, or general solution for composing boundary responses, follows.

## Attribution and checks

The independent orders and the total comparison count originate in the linked supervisor argument at `fe9030ddeae05df18f959085b8d8bd16d0da82c2`. [Castillo and Ferroni, v1, Theorem 3.1](https://arxiv.org/pdf/2608.27247v1#page=6) already use a height exposing a permutation prefix chain. [Early, v3, Theorem 28 and Corollary 31](https://arxiv.org/pdf/1712.08520v3#page=15) gives a basis for permutohedral plates. On a zero-sum row, requiring nonpositive prefix sums is the plate condition with the order reversed. Fixing the last item thus fixes the first after reversal. Independence of such indicator functions has direct precedent. Equation (6) gives finite probes on the scalar maximum using a single changed terminal. The claims to compare are the all-cut placement, the common left chart, and the charge after arbitrary separate features. The proof above uses no external research hypothesis. Priority and independent review are open.

[Rank.lean](Rank.lean) verifies the alternating sum, extraction, linear independence and ternary cardinality bound given the missed-set criterion, the test identity (5) and, for the cardinality step, agreement at equal records. All four axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. The chart, circuit argument and realization of those hypotheses are hand proofs. [check.py](check.py) tests 294,912 configurations with a merged selector and two distinct allowed sets, including all 288 ties. It checks (5) and (6) on five shapes with up to 24 columns, including singleton rows. These finite checks do not certify the asymptotic placement.

Replay at the repository root with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
t=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/rank-cuts
python3 -B "$t/check.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "../$t/Rank.lean")
```
