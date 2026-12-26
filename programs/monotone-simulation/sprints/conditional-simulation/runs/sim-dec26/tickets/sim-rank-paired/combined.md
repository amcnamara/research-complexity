# One graph for dense degree scores and sparse arbitrary pairs together

**Claim.** Fix $`b,d\ge1`$. Each test may take **both** of the following inputs.

* One sum of arbitrary increasing real functions of the two ordinary degrees and their shared edge, over **all** pairs as in [equation (1)](degree.md).
* At most $`dv`$ increasing real values, each from any two full labelled stars. Allow repetitions and single-star values.

The test may aggregate these inputs by any increasing Boolean function. The pairs, functions and weights may vary independently across the polynomial pool. With the [common rank, directional names and certificates](degree.md#which-implication-fails), including the selected raw guard in $b$, we have $`K=\Omega_{b,d}(n)`$ on native HALF-CLIQUE. This permits the arbitrary pair terms to enter the dense score additively as well. A fixed number of dense sums per test works by enlarging $b$ in the construction to bound the total number of sums and tests separately.

We prove the stronger scheduled implication there with the strictly increasing weight pairs below in place of (2). Whole pairs can be dropped arbitrarily with at least one remaining. The number of levels at the leaf is the number retained. A new pool and rank may be supplied for each leaf. No ordinary circuit assumption is used.

## An outside matching with a common degree

**Correction to the first version at `58a69e9d4`.** The exact weight check caught an extra group of $H$ vertices in the count of available bank slots. Both outside sets must be subtracted from $u$. The core fraction below keeps the intended bank to core ratio. The matching and prefix estimates use this corrected fraction.

Put $`h=\lceil v/2\rceil`$, $`u=v-h`$, $`H=\lfloor v/10\rfloor`$, $`s=h-H`$ and $`B=u-2H`$. Thus $`s+3H+B=v`$. Use a uniform random labelling of the following roles.

* There are $s$ universal padding vertices. In the remaining graph there is a clique $C$ of size $H$, two independent sets $P,Q$ each of size $H$ and a bank of $B$ vertices. There are no edges from $C$ to $P,Q$.
* Put independent edges of probability $`1/8`$ within the bank. At each vertex of $`C,P,Q`$ take an independent uniform permutation of the bank. Only prefixes will be joined to that vertex.
* Number the slots within $P,Q$ before labelling. Between them use successive disjoint perfect matchings, shifting the slot number cyclically by $`0,1,\ldots,J-1`$.

For a sufficiently large even constant $m$ to be chosen below let

```math
\begin{aligned}
a &= \lfloor B/16\rfloor,\qquad
J=\lfloor(\lfloor B/8\rfloor-a)/m\rfloor,\qquad
t=\lfloor H/(2^{20} b^2)\rfloor,\\[0pt]
a_r &= a+rm,\qquad
p_r=H-1+a+r(m-1),\qquad
D_r=s+H-1+a_r .
\end{aligned}
```

In particular $`B/H\to3`$ and $`J\le H`$. At synchronization $r$ every core vertex has bank prefix length $`a_r`$, every vertex of $`P,Q`$ has length $`p_r`$ and the first $r$ matchings are present. Every vertex in the three sets thus has **exactly** degree $`D_r`$ in the full graph.

For each block $`0\le r\lt J`$ run $t$ steps. In one step advance two fresh core vertices by $m$ neighbors each. Take $b$ fresh edges of the next matching, add them and advance both ends of each by $`m-1`$ bank neighbors. Every advanced vertex now has degree $`D_{r+1}`$. Between blocks finish all remaining advances of this block. A completion uses only additions and can leave a gap between two weight pairs. Thus it requires no rank increase.

Write $`M=\binom B2`$ and $`w_B=\lfloor(M+1)/8\rfloor`$. At the end condition on exactly $`w_B`$ bank edges. This is a binomial mode, by the ratio of successive masses, and costs at most $`M+1`$ in failure probability. At step $j$ of block $r$, starting at zero, use

```math
\begin{aligned}
W_r&=\binom s2+s(v-s)+\binom H2+w_B+H a_r+2H p_r+rH,\\[0pt]
L&=2m+b(2m-1),\qquad
(W_r+jL,\ W_r+(j+1)L-1),\qquad 0\le j\lt t .
\end{aligned}
\qquad (15)
```

Indeed $`W_{r+1}-W_r=H(3m-1)\ge tL`$. The weights are independent of every test. Take any initial $`K\le Jt`$ pairs. We have $`Jt=\Theta_{b,d}(n)`$ since $m$ will depend only on $b,d$.

## The only possible clique

We record a stronger property that also gives an adverse test. With exponentially small failure, in the maximum residual graph at synchronization $J$ **every pair involving a vertex outside the core has fewer than $`H-2`$ common residual neighbors**. Residual means after removing the padding. Here and below estimates precede the conditioning on bank size in edges.

Indeed the maximum core prefix has length at most $`B/8`$, the maximum $P$ or $Q$ prefix has length at most $`H+B/8`$, and $`J\le B/16`$. The following are upper bounds on the mean contributions, allowing deterministic upper bounds on some counts. Each entry is the displayed multiple of $H$ plus $`o(H)`$.

| Pair type | Upper bound divided by $H$ |
| --- | --- |
| Core and $P$ or $Q$ | $`3/8`$ |
| Core and bank | $`1/8+3/64`$ |
| Two vertices in $`P\cup Q`$ | $`(11/8)^2/3+3/16`$ |
| $P$ or $Q$ and bank | $`(11/8)/8+3/16`$ |
| Two bank vertices | $`1/64+2(11/24)^2+3/64`$ |

For the first type count all bank neighbors of the core vertex. For the second, count core neighbors of the bank vertex and bank neighbors in the given prefix. For the third, intersect the two bank prefixes and allow every matched neighbor of one endpoint. For the fourth, count bank neighbors in the prefix and again allow all matched neighbors. For two bank vertices the contributions from the three sets use independent permutations at each row, with probability at most the square of its prefix fraction. Remaining bank vertices contribute independently with probability $`1/64`$. In each case random counts are sums of independent indicators or intersections of independent uniform subsets. The latter have the sampling-without-replacement tail of [Bardenet and Maillard, Lemma 1.1 and Proposition 1.2](https://arxiv.org/pdf/1309.4029#page=2). Every row of the table leaves a fixed positive margin, so a union bound proves the property.

It follows that only $C$ can be a residual $H$-clique. Every full $h$-clique would require at least $H$ residual vertices. A single internal deletion from $C$ therefore gives a no throughout the schedule.

## A fixed matching still supplies high-scoring edges

At each degree $`D_r`$ sort the labelled pairs by decreasing direct gap for each dense score, as in [the ordinary proof](degree.md#which-missing-edges-pay). In the first $`k_0=\lfloor H^2/(64b)\rfloor`$ positions, the expected number of edges of the particular matching for this block is $`H k_0/n\ge H/(8192 b)`$ eventually since $`n\le64H^2`$ and $`k_0\ge H^2/(128b)`$. A label transposition affects at most two matching edges. The bounded difference argument there, now with increment bound two, gives exponentially small failure of the lower bound $`H/(16384b)`$. Union over all scores and blocks. This leaves more than $bt$ positions per matching order. Because **the whole block uses one matching**, just the edges previously inserted in the block are unavailable. No other edge can conflict at either endpoint.

## A partner row cannot reveal too much of a core row

Write

```math
\epsilon=\frac{1}{2^{16} b},\quad
R=\lceil 2d/\epsilon\rceil,\quad k=\lceil\epsilon v/R\rceil,\quad
\theta=1/4096,\quad
\rho=\min\{\epsilon/6,\theta\epsilon/(8R),2^{-14}\}.
```

Use the [two exposures for sparse pairs](partners.md#an-order-that-sees-a-second-row). Here are the details that change. Count occurrences with multiplicity, so a light center is incident to at most $R$ sparse values of a test. At a fresh core center $i$ let $S$ be its final row after the current advance, and $Z_i$ the last batch of $m$ bank vertices there. Against a partner $z$ freeze the current row $T$ of $z$, using OR on the shared bit. Order $`S\setminus\{z\}`$ by increasing value after deleting the indicated neighbor from $S$. Use label order on ties. As in (4), if there are $k$ core neighbors other than the partner whose deletion would strictly decrease the value from its pre-advance level, the first $k$ places miss $`Z_i`$.

**First exposure.** For any partner $z$ use its row $`T_0`$ at synchronization $r$ as reference. A partner in $`C,P,Q`$ changes in at most $m$ bits and padding never changes. At each bank vertex at most $`\lceil(\ln v)^2\rceil`$ rows have it in their next batch, simultaneously over all vertices and blocks except with superpolynomially small failure. Indeed, given the roles, the count is bounded in law by a binomial with $`3H`$ trials and probability $`m/B`$, of bounded mean. Use the binomial tail as in the sparse proof.

Condition only on the types of $i,z$, their exposed rows $`S,T_0`$ and the bank counts in the two cells of $`S\setminus\{z\}`$ split by adjacency to $z$ in $`T_0`$. In each cell the bank labels are uniform given their count, independently between cells by permutation symmetry. Each nonempty cell has at least a $`\theta`$ fraction of bank labels except with exponentially small probability.

* For padding the single cell contains the whole bank prefix of $i$.
* For a core partner the neighbor cell includes the intersection with the partner's bank prefix, of mean at least $`a^2/B`$. This exceeds $`2\theta v`$ eventually. The other cell consists entirely of bank vertices.
* For $z$ in $P$ or $Q$ both pieces of the bank prefix are large by sampling without replacement, since $`1/3\le p_r/B\le 1/2`$ eventually.
* For a bank partner the bank prefix except possibly $z$ is split by independent bits of probability $`1/8`$. Both means exceed $`2\theta v`$ eventually.

Thus for any fixed modification of at most $`m+\lceil(\ln v)^2\rceil`$ bits of $`T_0`$, the first $k$ places of the order have at least $`\theta k/2`$ bank labels except with exponentially small failure. Indeed apply the [prefix moment bound](partners.md#an-order-that-sees-a-second-row) to the nonbank count. Sum over $`\exp(O((\ln v)^3))`$ modifications and all the polynomially many choices of rows, blocks and sparse occurrences. This conclusion holds before imposing any condition on matching scores. Conditioning on a particular high-scoring matching at this step could destroy the symmetry.

**Second exposure.** Fix a test, a block and flags of the core advances and matching insertions within this block. A light center is offending if any one occurrence has at least $k$ bad neighbors. If at least $`\epsilon v`$ fresh light centers offend, nominate one such occurrence per center and [extract a set](partners.md#exposing-just-the-necessary-intersections) $I$ of $`\lfloor\rho v\rfloor`$ of them whose partners lie outside $I$. The same three-coloring argument applies to the graph joining a center to its nominee. The flags can be fixed by slot, independently of the labels, discarding incompatible choices. We take a union over all choices even if the actual flags are adaptive. Treat a single-row value as a pair value ignoring a fixed second row.

For fixed $I$ and nominations, reveal all roles with their slots, the bank graph, permutations outside $I$ and final row sets at $I$. Consider only assignments placing $I$ in the fresh core. The batches there are independently uniform $m$-subsets of $`a_{r+1}`$ bank neighbors. Next reveal just their intersections with the set $W$ of nominated **bank** partners. Every nominated partner row is now determined. In particular no $P$ or $Q$ vertex sees any core vertex, and a bank partner's edge from a center in $I$ is determined by the final row and the intersection. The remaining batches off $W$ are independently uniform at their remaining sizes.

At the first reveal $`a_{r+1}\ge v/64`$, so the probability for a given row of at least $`m/2`$ sampled positions in $W$ is at most $`2^m(64\rho)^{m/2}`$. After the second reveal the prefix counts are known for the nominated orders. If all are good, each prefix has at least $`\theta k/4`$ bank vertices outside $W$. For each row with a smaller intersection, the probability of missing that prefix is at most $`\exp(-\theta\epsilon m/(8R))`$. Multiply the conditional bounds and average over intersections as in (5). For **all nominated prefixes good and all nominees failing**, the joint bound is

```math
\left(2^m(64\rho)^{m/2}+
  \exp(-\theta\epsilon m/(8R))\right)^{\lfloor\rho v\rfloor}.
\qquad (16)
```

For each test and block there are at most $`[8(R+1)]^v`$ choices of the flags, subset and light nominations. Take $m$ so large that the parenthesis in (16) to power $`\rho/2`$ is below $`1/(16(R+1))`$. This is possible since $`2\sqrt{64\rho}\lt1`$. Thus the probability of so many offending centers with good prefixes is exponentially small. Add the earlier failure probabilities and pay $`M+1`$ for the prescribed bank weight. A single labelled graph and all the advances now work simultaneously.

## Paying both parts with exactly the same step

At a retained equality take the at most $b$ tests including the selected raw guard, represented by its direct bits. There are more than $`H^2/4`$ candidate edges on the fresh core vertices. Exclude the top $`k_0`$ for each selected sum, at most $`H^2/64`$ edges in total. For each selected sparse list exclude edges incident to heavy or offending centers, edges bad in any remaining direction, and the listed pairs themselves. As in [the sparse count](partners.md#one-edge-works-for-all-the-chosen-comparisons) this costs at most $`3\epsilon v^2+dv`$ per list. For all large $v$ the sum of these exclusions is less than $`H^2/4`$. Choose one remaining core edge $e$.

Advance its endpoints. For each dense sum choose a fresh edge of the matching among the first $`k_0`$ in its full order, then fill to $b$ with other fresh matching edges. Perform all associated advances. The deletion of $e$ now gives a no at the second weight of (15). The two endpoints of $e$ have degrees at least their former degrees, and both endpoints of each chosen matching edge crossed from exactly the same starting degree. The matching gain thus covers the direct loss separately in each sum. The deletion order preserves each chosen sparse value, since its other row can only have grown and no selected pair has both deleted endpoints as centers. This proves simultaneous preservation under the joint aggregation.

Restore the deleted edge. On omissions and overshoots use arbitrary eligible advances. Complete each block by additions as planned. The [retained-pair induction](degree.md#advancing-two-alternating-groups) gives the contradiction, including for fresh wiring on the surviving branch of [the moving-window tree](price.md#the-tie-and-the-selector). The test price is the joint cost of the two input lists in [the price ledger](price.md#the-two-star-inputs) and the chosen aggregation. For an aggregation using the numerical sum, one may supply all its threshold bits at its distinct attained values. Charge for every such bit and all upper cuts of the sparse values. This enumeration alone does not give a polynomial price.

The [finite control](combined.py) also checks why the two exclusions matter. At reduced parameters a rule using only the sparse lists can leave a loss of 249 when even the largest direct gain for the first chosen comparison is 246. This fails the individual payment criterion. It does not check whether the whole score drops. Avoiding high direct gaps as well permits the tested steps.

## A comparison outside the joint restriction

The [common-neighbor comparison (12)](escape.md) still escapes this construction. Impose also that every bank vertex has residual degree at least $H$ initially. Its mean degree divided by $H$ tends to

```math
\frac{1}{16}+2\frac{19}{48}+\frac{3}{8}\gt1 .
```

These are independent contributions from core prefixes, the two outside sets and bank edges. The condition holds except with exponentially small failure. All other residual vertices also maintain degree at least $H$, even after the deletion. Thus every edge meeting the padding qualifies. By the common-neighbor bound above the only remaining edges that can qualify lie inside $C$. All those qualify before the deletion. Use the cutoff

```math
\binom{s}{2}+s(v-s)+\binom H2=\binom h2+su .
```

This gives a one-test rank on this promise with the same polynomial implementation and the same false negative on an isolated clique as in [the earlier shifted example](escape.md#first-failures-on-the-full-cube).
