# The TV price of reducing the number of variable trees

**COINS · j20-coins-tree-menu · 20 December 2026.** A polynomial-size probabilistic circuit can select among $M$ inexpensive variable orders, yet every mixture using only $K$ optimized variable trees loses essentially the fraction of signal left out by keeping the $K$ most likely orders. This persists when the competing circuits can change the visible selector law, use overlapping supports, and randomize their assignment of structures to selectors. Beating that TV error by a constant requires exponentially many gates. The example uses only nonnegative probabilities.

## Statement

Fix any sequence $`M=M_n`$ polynomially bounded in $n$, any probability vector $`\pi`$ on its labels, and $`0\lt\alpha\le1`$. There is a law on $n$ binary data variables, one further binary variable and a visible selector encoded in $`d=\lceil\log_2 M\rceil`$ bits. It has an exact smooth decomposable probabilistic circuit of size $`O(M(n+d))`$ using $M$ variable orders. It can be deterministic in the circuit sense that the children of each sum have disjoint supports. Let

```math
t_K=1-\max_{J\subseteq[M],\ |J|\le K}\sum_{j\in J}\pi_j,\qquad \eta_n=2^{-n/120}.
```

The following holds simultaneously for all $`1\le K\le M`$ at sufficiently large lengths.

* A circuit of the same size order using at most $K$ distinct variable trees achieves whole-law TV $`\alpha t_K/2`$.
* Every convex mixture $W$ using at most $K$ distinct binary variable trees, with cut ranks charged as $R$ below, satisfies

```math
\mathrm{TV}(W,Q)\ge\frac{\alpha t_K}{2}-2\sqrt{(1+\alpha)R\eta_n} .\qquad (1)
```

In particular beating the first error by $`\gamma\gt0`$ requires $`R\ge\gamma^2 2^{n/120}/(4(1+\alpha))`$. This applies even to inverse-polynomial improvements in the accuracy gap. For a competing circuit of total size $S$ we may always use $`R=KS`$, or just $`R=S`$ if components are charged separately. For nonnegative tree networks of maximum edge dimension $D$ per distinct structure after grouping, use $`R=KD`$. These charges separate the number of structures, the number of terms in the mixtures and the actual size of their descriptions. The exponential cost concerns states or gates. A state index then needs linear bits.

For example, take $`M=n`$ along powers of two, uniform selector and $`\alpha=1/2`$. The density lies between one half and three halves of uniform. A quadratic-size circuit generates it exactly. With at most $`n/2`$ trees every mixture achieving TV at most $`1/16`$ needs exponential size since the reference error in (1) is at least $`1/8`$. The exponential order is attainable by the elementary probability table on one order. Conversely, removing one tree out of growing $M$ in this example costs at most $`1/(4M)`$ even with polynomial size. More generally a mixture with $`M\ge2`$ distinct trees of positive mass can drop a tree of mass at most $`1/M`$ and renormalize for TV at most that mass. A fixed-error loss cannot follow merely from dropping one tree.

For powers of two $M$ there is also a version on four-valued letters preserving **every proper projection of uniform exactly**. The binary example is the main comparison. The four-letter version is given at the end.

## Competitors and the cut operation

A variable tree, or vtree, is a full binary tree of the individual visible variables. A smooth structured-decomposable probabilistic circuit has nonnegative functions at the leaves, nonnegative weighted sums on common scopes, and products on disjoint scopes following the children at a vtree node. All gates have such scopes. Sharing subcircuits is allowed. Size counts gates and wires. Require the final distribution to be normalized. For the lower bound even intermediate normalization is unnecessary. This definition includes a stochastic chain in any fixed order through a binary tree that splits off successive variables.

We allow an unrestricted root mixture of such circuits on up to $K$ optimized trees. A mixture may use any number of terms on each tree. Their weights and conditional behavior on all visible symbols are arbitrary. In particular a component need not copy any single specialist of the generating circuit. Group all terms respecting the same tree, incorporating their mixture weights. This writes $`W=\sum_{i=1}^k W_i`$, $`k\le K`$, with nonnegative subprobabilities.

In each tree choose a node whose subtree has between $`n/3`$ and $`2n/3`$ **data** leaves. Give all other leaves weight zero, descend through a child of weight above $`2n/3`$ while possible and finally take the heavier child. Across the induced cut of all variables suppose $`W_i`$ is a sum of $`r_i`$ nonnegative products of functions on its two sides. We use $`R=\sum_i r_i`$. Fixing any nondata variables preserves that upper bound on the data cut by restricting both factors. The cuts are allowed to differ.

For a circuit on one tree the required products are obtained by stopping expansion at the chosen node's scope. On the path to the root, sums combine the coefficients and products multiply them by functions outside that scope, so there is at most one product per gate at the stopped scope after combining coefficients. Equivalently, each expanded term reaches the stopped scope along a unique branch, stopping at its first gate of that scope. This also proves the bound when summing multiple outputs with the same tree, even with sharing. Each tree costs at most $S$ such gates, giving $`R\le KS`$ with unrestricted sharing between components. Without sharing across structures sum the distinct charges to obtain $`R\le S`$. For a nonnegative tree network sum over the index on the boundary edge instead.

## A family of paths

For all sufficiently large $n$ there are $M$ paths, each a permutation of all $n$ data sites, such that for **every** subset $L$ of size between $`n/3`$ and $`2n/3`$, at most one path has fewer than $`n/20`$ edges between $L$ and its complement. This property depends only on the paths.

Choose independent uniform permutations. Along one path the membership word for $L$ is uniform at fixed weight $`l=|L|`$. Few crossing edges mean few changes of bit. In terms of binary entropy $`h_2`$ the probability of fewer than $`n/20`$ changes is at most

```math
\frac{2\sum_{j\le n/20}\binom{n}{j}}{\binom{n}{l}} \le 2(n+1)2^{-n(h_2(1/3)-h_2(1/20))}.
```

The numerator chooses the initial bit and change positions. For the denominator use the modal probability in the binomial distribution of parameter $`l/n`$, at least $`1/(n+1)`$. Since $`h_2(1/3)\gt9/10`$ and $`h_2(1/20)\lt3/10`$, squaring this bound and taking the union over pairs and at most $`2^n`$ subsets gives vanishing probability of failure. The two entropy estimates reduce to $`3^{30}\gt2^{47}`$ and $`20^{20}\lt64\cdot19^{19}`$. This is an existence proof with polynomial description size. Uniformly sampling the list succeeds with high probability. We do not need an efficient certification procedure.

Pairwise incompatibility is important. Two **matchings** always have a union of paths and cycles. Ordering the vertices consecutively along those components keeps at most two open edges of the union at any prefix. Both matching specialists can then use one order with constant state when they multiply fixed-alphabet pair signs. This defeats a direct attempt to obtain a one-for-one hierarchy by just enlarging the matching list in the [earlier single-tree control](j20-coins-asymmetric-orders.md#simpler-control-and-external-scope).

## Small generating circuit

For data $x$ of $n$ bits write $U$ for the uniform distribution. For the $j$-th path with edge set $`E_j`$ and the extra bit $w$ define

```math
H_j(x,w)=(-1)^{w+\sum_{\{a,b\}\in E_j}x_a x_b},\qquad Q(j,w,x)=\frac{\pi_j}{2}U(x)\left(1+\alpha H_j(x,w)\right) .\qquad (2)
```

Unused selector codes have zero target probability. The sign is exactly balanced under the reference after averaging $w$. Sample $j$ with law $`\pi`$. Conditional on $j$ generate independent fair data in path order tracking the previous bit and the running parity of adjacent products. At the end sample $w$ to make the sign positive with probability $`(1+\alpha)/2`$. This takes at most a constant number of states on the chosen path. Retaining the selector costs $d$ bits in addition to this state. The circuit charges all branch tables.

To compile the branch into a probabilistic circuit use one suffix distribution per state and step. At a step sum two products of a current bit indicator and the next suffix distribution with its appropriate probability. The final bit has the stated conditional distribution. All states at a step respect the same suffix tree. Attach the selector point mass by products, and mix the branches with weights $`\pi_j`$. The branches have disjoint selector supports. Thus even the sum choosing the branch is deterministic, with $`O(M(n+d))`$ gates and wires. The orders, probabilities and wiring tables are the only description data. Real probabilities are allowed in both models. The polynomial description bound on paths concerns their listed permutations, separate from any precision cost for arbitrary selector probabilities. Uniform power-of-two selectors and $`\alpha=1/2`$ require only fair and quarter probabilities, using a binary selector choice tree or equivalent root weights.

For the upper bound choose the $K$ largest masses. On each other label simply generate $U$ and a fair final bit, using any retained tree with the same selector subtree. This costs TV $`\alpha/2`$ times the mass left out. No smaller visible alphabet or weaker error metric is used.

## The witness at a cut

For any cut $`L,L^c`$ giving at least $`n/20`$ crossing edges of path $j$, and fixed $w$, the sign matrix $`H_j`$ has operator norm at most $`\eta_n`$ after multiplying each entry by the square roots of the uniform side masses. In other words, for arbitrary functions on the two sides,

```math
\left|\mathbb E_U H_j(x,w) a(x_L)b(x_{L^c})\right| \le \eta_n\|a\|_{L^2(U_L)}\|b\|_{L^2(U_{L^c})} .\qquad (3)
```

Number the path edges in order. Some residue class modulo three contains at least $`n/60`$ crossing edges. No endpoints of different chosen edges are adjacent. Fix all data outside these endpoints. On the remaining signs the edge interactions separate into the selected crossing pairs up to a row sign and a column sign, since every other edge has a fixed endpoint. The normalized two-by-two matrix of $`(-1)^{uv}`$ for one uniform pair has norm $`1/\sqrt2`$. Independence multiplies these norms. Average the resulting bilinear estimate over the fixed data and apply Cauchy on the conditional second norms to obtain (3).

The useful invariant is the weighted operator norm of the signed test across a candidate cut. It is unchanged under row and column sign changes or relabellings with their probabilities, multiplicative on independent tensor factors across the cut, and bounds each nonnegative product separately. The hard step for mixtures is that the cuts in (3) can all be different.

## One TV test for many unrelated decompositions

Call a selector label covered if one of the chosen cuts has fewer than $`n/20`$ crossing edges in its path. At most $K$ labels are covered since each cut accounts for at most one. The uncovered mass is at least $`t_K`$. Let $P$ denote the reference in (2), so $`Q\le(1+\alpha)P`$. Initially use the bounded test $G$ equal to $`H_j`$ at uncovered labels of positive mass, zero elsewhere. Its target expectation is at least $`\alpha t_K`$.

At each uncovered $j$ of positive mass and each value of $w$, put $`\lambda=\pi_j/2`$. For each $i$ consider the unnormalized table $`W_i(j,w,\cdot)`$ at its own cut. Choose $`T\gt0`$. Mark every row where this table's row mass exceeds $`T\lambda`$ times that row's uniform probability, and mark columns analogously. Define $`B_i`$ on the whole outcome space by these marked rows and columns, with no marks elsewhere. Then

```math
P(B_i)\le 2\|W_i\|_1/T,\qquad Q\left(\bigcup_i B_i\right)\le 2(1+\alpha)/T .\qquad (4)
```

Indeed each mark is paid by the corresponding marginal of the subprobability. Sum over the fixed values of $`(j,w)`$ and then use $`\sum_i\|W_i\|_1=1`$. No factor $K$ is lost.

**Change the test once**, setting it to $`-1`$ on the union of all marks and leaving it unchanged elsewhere. Call the result $`G'`$. Its target expectation is at least $`\alpha t_K-4(1+\alpha)/T`$. For each component, nonnegativity gives the pointwise comparison

```math
G'\le G\mathbf1_{B_i^c}.
```

This permits a different rectangular deletion on each component. Simply deleting the union from each factorization might destroy its product form. A component can have arbitrarily high density on its deleted region, and different components can use the same visible selector values.

On one retained rectangle, each nonzero product $`ab^\top`$ in the nonnegative decomposition has both its marginals bounded by the two retained marginal caps. In particular

```math
\left(\sum_u a(u)^2/U_L(u)\right) \left(\sum_v b(v)^2/U_{L^c}(v)\right) \le \frac{T\lambda\sum_u a(u)}{\sum_v b(v)} \frac{T\lambda\sum_v b(v)}{\sum_u a(u)} =(T\lambda)^2 .
```

Apply (3) to the factors divided by their respective reference probabilities. The product contributes at most $`\eta_n T\lambda`$ in absolute value to the retained signed expectation. Sum over $`(j,w)`$ using $`\sum\lambda\le1`$, and over terms and components. Consequently

```math
2\,\mathrm{TV}(W,Q)\ge \mathbb E_Q G'-\mathbb E_W G' \ge\alpha t_K-4(1+\alpha)/T-R\eta_n T .\qquad (5)
```

Taking $`T=2\sqrt{(1+\alpha)/(R\eta_n)}`$ proves (1). The proof only charges the sum of the cut ranks. It permits arbitrary approximation errors in the selector marginal, unbounded component density ratios, and randomized routing to any of the competitors' trees. Signed decompositions are outside its scope.

## Version with exact proper projections

Take $`M=2^d`$ and uniform selector. Each of $d$ selector sites carries two bits, the first choosing part of the label and the second an extra fair bit. Each data site now carries a pair $`(x_i,b_i)`$. Relative to the uniform law of all pairs take density one plus $`\alpha`$ times the sign

```math
(-1)^{\sum_{a=1}^{d} c_a+\sum_i b_i+\sum_{\{u,v\}\in E_j}x_u x_v} ,
```

where $`c_a`$ are the second selector bits. Each site contains a fair second bit that reverses the sign without changing the path or any edge product. Therefore every proper projection is exactly uniform. Use the selector first and retain its second-bit parity, then sample the data pairs in path order. At the last site take the first bit uniformly and choose the second bit to obtain the desired sign probabilities. The same circuit size follows from the finite running parity and last first-bit state. Omitted branches can be uniform given the selector label.

For the lower bound fix the whole selector, use both bits of each data site on the same side of the cut and let $U$ be uniform on those pairs. The additional parity is a product of side signs, so (3) continues to hold by fixing the extra bits before averaging. Replace $`\lambda`$ by the full selector probability. The same TV argument applies. The four-letter leaves must remain intact in this variant. In the binary theorem above there is no restriction on regrouping the data bits other than the binary vtree model itself.

## External comparison and limits

The closest direct comparison I found is [Zhao, Liu, Zhang and Liu, *The Expressivity Boundary of Probabilistic Circuits*, v1, Theorem A.4, pp. 16–17](https://arxiv.org/pdf/2605.12940v1#page=16). Its binary selector argument assumes two functions admitting small structured-decomposable PCs separately and **no common polynomial-size tree representation**. It deduces an exact single-tree obstruction under that hypothesis. Their Lemma A.3 concerns separation rank at a subtree. Their Proposition 2 concerns a universal restructuring procedure, a different conclusion from a size bound for specific laws.

Here take $`M=2`$, equal weights, $`\alpha=1/2`$ and let the two functions be the two conditional laws on data and $w$. Each is linear size. If both admitted polynomial-size circuits on one tree, adjoining the selector leaf above that common tree would yield a polynomial-size circuit respecting one extended tree for (2). But (1) forces TV at least $`1/8-o(1)`$ for such size. This proves the missing hypothesis for these two explicit forms with a probabilistically chosen pair of paths. The deduction for exact selection is theirs. The quantitative result here allows approximation, a growing number of structures, and arbitrary new competitors. It quantifies when pooling tree layouts, the operation in their Section 7 experiments with specialist mixtures, helps on this family. It gives no prediction for those language data.

Other comparisons help locate which resource causes the gap.

* [Zhang, Wang, Arenas and Van den Broeck, *Restructuring Tractable Probabilistic Circuits*, Definition 3.7 and Theorem 3.8](https://starai.cs.ucla.edu/papers/ZhangAISTATS25.pdf#page=4) give an exact upper bound for changing to a specified tree via valid covers. Here the competitor chooses all its trees. We prove a necessary size even with an approximation budget.
* [Leland and Choi, v2, Theorem 4.1](https://arxiv.org/pdf/2506.01281v2#page=7) give an exponential fixed-TV obstruction with a **determinism** requirement on a decomposable approximant. Our source itself admits a small deterministic decomposable circuit. The restriction doing work here is the number of tree structures. The approximating sums may be nondeterministic.
* [Gonçalves and Zuidberg Dos Mártires, v1, Theorems 3.2 and 4.1](https://arxiv.org/pdf/2612.18359v1#page=3) compare exact representation classes with a nonmonotone source formalism. Here both source and competitor use ordinary nonnegative circuits. [Yin and Zhao, Theorems 3.1 and 4.1](https://arxiv.org/pdf/2410.05465#page=5) study a tree as circuit graph versus sharing in a DAG. Our trees specify scopes, and the lower bound permits DAG sharing.
* [Ďuriš, Hromkovič, Jukna, Sauerhoff and Schnitger, *On Multi-Partition Communication Complexity*, Theorem 1, Definition 4 and Lemmas 1–3](https://citeseerx.ist.psu.edu/document?doi=60e3b31ecbf16d41e80d854f8a38f50c5e9d045c&repid=rep1&type=pdf#page=10) establish a hierarchy for exact Boolean covers using partitions, with an arbitrary local function on one side of a chosen split in the upper bound. This is prior art for selector and partition incompatibility. Here all local work is represented by paid PC gates, and missing a rare label need not hurt fixed TV. We make no communication claim.

The [single-tree calculation](j20-coins-asymmetric-orders.md) at `329516e71` and its four-letter control were prior exposure. The selector prediction and failure tests were recorded before the receiving argument. The present change uses paths in place of pairings, and a single bounded test that permits different rectangular trims. The price follows the uncovered selector mass on this family. It is not proposed for arbitrary component families. Common matching orders are a control for why structure count alone cannot imply a TV cost. Neither a new general lower-bound method nor a resolution of a previously open problem is claimed. The references reviewed did not supply the matched fixed-TV curve. Priority and independent verification remain open.

## Verification

[Python](j20-coins-tree-menu.py) gives a reproducible finite example with 64 paths on 64 data sites. Enumerating the 2,570,624 balanced membership patterns assigned to a path with at most three changes, including both orientations, verifies that none is assigned twice. Other exact tests cover 1426 crossing matrices, all 16 choices of retained labels in a nonuniform four-label law, 131072 single-site averaging checks for the all-proper variant and 160 mixture trims at different cuts. In the latter 5138 pointwise comparisons fail if one uses zero in place of minus one on the union. This falsifies the pointwise step for that competing proof strategy.

[Lean](j20-coins-tree-menu.lean) verifies the common test comparison for an arbitrary finite list of components, its pointwise target charge, the product bound arithmetic and optimization of (5) using `propext`, `Classical.choice` and `Quot.sound`. The path existence estimate, cut extraction and spectral proof, sampling construction and TV interpretation remain handwritten. The finite tests support the estimates without serving as a proof of the asymptotic theorem.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-tree-menu.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-tree-menu.lean)
```
