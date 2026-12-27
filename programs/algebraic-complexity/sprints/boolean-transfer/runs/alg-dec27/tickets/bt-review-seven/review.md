# Exact Boolean multilinearization under an output degree bound

**Confirmed for equation (9).** In the [specified model](https://github.com/amcnamara/research-complexity/blob/73c8dc5e0a2591bed8745db29bd0b1fef1e2085a/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-degree/transfer.md), put $`M=N+s+2`$ and take all logarithms to base two. There are absolute constants $`c,\beta\gt0`$ for which

```math
C(L(P))\le M^{c(1+D/(\log(2+D))^\beta)},\qquad 1\le D\le N .
```

Here $P$ is the formal output of a division-free binary sum and product DAG of $s$ gates over $`\mathbb F_2`$, of total degree at most $D$ **after cancellation**. The target is an exact formal polynomial, with sharing and unrestricted intermediate degrees in both circuits. Constants and inputs are free. The size statement is nonuniform.

I checked [crossing.md](https://github.com/amcnamara/research-complexity/blob/73c8dc5e0a2591bed8745db29bd0b1fef1e2085a/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-degree/crossing.md) at `73c8dc5e0a2591bed8745db29bd0b1fef1e2085a`. The [record](../../results/bt-review-seven.json) preserves the prior exposure, independent test and eleven verified hashes. My earlier checks included a context bound and the grid degree comparison. Here I tested high-degree cancellation, repeated variables, parity of assignments across splits and the cost when the variable count greatly exceeds the degree.

## From the source to two trees

Replacing powers by single occurrences is linear on formal monomials. It preserves Boolean values and gives the unique multilinear representative by restriction to zero and one in each coordinate. Only the forward construction in [transfer.md, (1)–(5)](https://github.com/amcnamara/research-complexity/blob/73c8dc5e0a2591bed8745db29bd0b1fef1e2085a/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-degree/transfer.md#one-pair-of-read-once-formulas) is needed.

1. Use the positive-degree part at each gate. For a product with children $u,v$ and constants $`c_u,c_v`$ at zero this part is $`c_v u^{+}+c_u v^{+}+u^{+}v^{+}`$. Expanding at the first variable or binary split sums the intervening unary path weights. A port is a distinct choice even if two ports lead to the same gate. For example at a square the two unary contributions cancel and the split remains. Child expansions after a split are independent distributive choices. This argument works by induction in gate order without bounding any intermediate degree.
2. Apply that expansion to degree $D$ of $`P\cdot(1+x_0+\cdots+x_0^D)`$ for fresh $`x_0`$. Each surviving homogeneous layer of $P$ has exactly one padding length. Lower layers cannot receive contributions from higher degrees in a division-free computation. Replacing positive powers by single occurrences and then setting $`x_0=1`$ gives the target. Without the formal degree hypothesis, a surviving $`x_1^{2^h}`$ above the cutoff would be lost despite having linear Boolean representative.
3. Use the first read-once tree $A$ to choose a marked option at each of the $D$ leaves and $`D-1`$ forks. Each choice has its own markers, giving distinct sets of size $`a=2(2D-2)+D=5D-4`$. Each nonroot option specifies a receiver, each call a sender and each leaf a hit. The second tree $B$ multiplies the per-destination matching tests with the per-variable hit factors. Each incidence marker occurs in one demand class at one destination. For the set $`F_i`$ of hit markers of $`x_i`$, use $`1+(x_i-1)(1-\prod_{j\in F_i}(1-y_j))`$. At Boolean marker values this returns $`x_i`$ if touched and one otherwise. Thus each tree reads each of its variables at most once.
4. After applying $L$ to $AB$, replace every marker by $z$ and take degree $a$ in $z$. A marker set $T$ of $A$ survives with a term of $B$ precisely when that term's markers lie in $T$, because the size of their union must be $a$. This evaluates $B$ on the characteristic vector of $T$ and preserves its other variables, which occur multilinearly. The order matters. For $`A=y`$ and $`B=1+(x-1)y`$ extracting first gives one instead of $x$.

**Why no parity multiplicity is hidden.** Each receiving test counts compatible senders modulo two. If all counts are odd, each is positive as an integer, and there are just as many calls as receivers. Every receiver therefore gets exactly one compatible call and every call is used. To verify that this forces a single ordered tree, index from zero. A subtree beginning at leaf $p$ and fork $j$ with $n$ forks occupies precisely leaves $`[p,p+n]`$ and forks $`[j,j+n)`$. A fork with $k$ forks on its left gives the left child starts $`(p,j+1)`$ and the right child starts $`(p+k+1,j+k+1)`$. The children have $k$ and $`n-1-k`$ forks. Their blocks partition the parent block after removing its first fork. At size zero there is only a leaf. This proves both coverage and unique placement by induction. Once the ordered endpoints are fixed, interval demands, starts and child ports follow from the source. Aggregated unary paths have already contributed their parity.

[Slots.lean](Slots.lean) verifies this block argument. `reconstruct` and `deterministic` give existence and uniqueness from an accepted demand and matching calls. `allSlots` gives equality of the underlying options throughout the block for equal expansions. `place` and `calls` check the converse with both child blocks placed simultaneously. Outside the allocation one may put size-zero records in unused fork slots. The proof abstracts gate validity and path weights. The parent's [Markers.lean](https://github.com/amcnamara/research-complexity/blob/73c8dc5e0a2591bed8745db29bd0b1fef1e2085a/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-degree/Markers.lean) covers extraction, hits and the preceding cardinality test.

There are $`O(M)`$ starts and endpoints after identifying equal input sources. Counting slot, interval, endpoint pair and cut gives $`O(M^2(D+1)^4)`$ options of constant marker cost each. The two trees thus have polynomial size in $M$. Keep coefficients through degree $a$ in $z$ at each gate of the newly obtained circuit by truncated convolution, costing $`O((a+1)^2)`$ per gate. This again requires no bound on intermediate degree.

## Counting the tree pairs

Let $Q$ bound the pruned input size and variable count of the two trees, with $`Q\ge a+2`$ and $`Q=M^{O(1)}`$. It suffices to use the **upper bound** $`k=a`$ for the smaller degree, even if cancellations make it smaller. Write $`D_T`$ for differentiation once in each variable in a set $T$. For multilinear factors the pinned identity is

```math
L(AB)=\sum_{t=0}^{k}\sum_{|T|=t}(D_T A)(D_T B)\prod_{i\in T}(x_i+x_i^2).
```

For a monomial pair, each common variable independently supplies $`x_i^2+x_i+x_i^2=x_i`$. Equivalently a specified set of $b$ remaining squared positions has multiplicity $`2^b`$, even unless empty. This is a formal identity.

A set of marked leaves in one tree forces all its branching ancestors. A branching sum contributes zero. At a branching product the two children are forced into opposite ports. Between branchings each visited product supplies the unmarked sibling and each sum supplies one. This includes the initial path and the one-leaf case. Preparing all such paths costs $`O(Q^3)`$. At most $`16^t`$ pairs of ordered binary shapes suffice.

For a group count $r$, put the first leaf list and the two internal lists separately into cyclic groups. Enumerate up to $`r^t`$ destinations for the second leaf list with the same counts per group. Require equality of the two local name sets in each group. Distinct leaf names force exactly one destination per matched leaf. This verifies the use of [the read-once matching construction](https://github.com/amcnamara/research-complexity/blob/73c8dc5e0a2591bed8745db29bd0b1fef1e2085a/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-product/upper.md#counting-each-pairing-once) without a permutation factor.

A group contains at most $`4\lceil k/r\rceil`$ nodes of degree at most three. An edge across groups carries both endpoint identifiers. Its parent charges the path weight. Each endpoint checks its own state, so the edge labels extend a legal embedding uniquely. Group tables are sums over local states, with at most $`H=O((k/r)\log Q)`$ incident bits per group for $`r\le k`$. Split each pair's bundle as evenly as possible into $r$ pieces via the $r$ possible intermediates, going direct for the two endpoints. A host edge receives one piece from each demand at either endpoint, counting the two direct pieces separately. Its load is at most $`2H/r+2r`$. Intermediate tables enforce equality. Requiring all unused bits zero gives one extension even on empty edges.

## Independent check of the graph bound

For $`K_r`$ the complete graph, use one $`\lambda`$-bit label per edge and a separate indeterminate for each vertex and tuple of incident labels. The state sum adds the corresponding product of vertex entries over all labelings. A formal circuit identity for these inputs allows arbitrary polynomial substitutions by sharing. Let $`F(r,\lambda)`$ be the log of one plus minimum gate count.

**Simultaneous factorizations.** On four labels the diagonal condition $`[x=v][y=u]`$ splits into $`[x=y][u=v]`$ and the residual. Across rows the first factors with length one and the second takes at most sixteen rows. Across columns the first takes sixteen and the second is supported on six disjoint unordered unequal pairs. Each pair gives a two-by-two all-ones block in characteristic two. These are exact factorizations using only binary constants.

For $`\lambda=2t+e`$, $`e\in\{0,1\}`$, fix the number $h$ of residual copies and sum all tensors with that count. It is essential to group **the same tensor** in both orientations. The lengths can be capped by $`2^{2\lambda}`$ using rows. Before capping, multiplying lengths under tensor product and concatenating lists under addition gives

```math
\begin{aligned}
R_h&\le4^e\binom th16^h,\qquad S_h\le4^e\binom th16^{t-h}6^h,\\[0pt]
\sqrt{R_h S_h}&\le4^e\binom th4^{t-h}(4\sqrt6)^h\le4^e(4+4\sqrt6)^t .
\end{aligned}
```

With $`\rho=\log(4+4\sqrt6)/4\lt1`$, this gives $`\log(R_h S_h)\le4\rho\lambda+4`$ for nonzero pieces. The real numbers are cost estimates only.

**One recursion step.** Write $`g=r^8`$, $`W=g^4\lambda`$ and consider order $`g^2`$ at $`\lambda\ge g^4`$. On a square of side $g$, a pair of sites in different rows and columns is a diagonal of exactly one rectangle. The number of choices of grouped pieces over all rectangles has log at most $`\binom g2^2\log(\lambda+1)=O(W/r)`$, uniformly up to arbitrarily large widths.

For a fixed choice, factor every rectangle by rows, or every rectangle by columns. Between two groups bundle the $g$ straight edges and the $`\binom g2`$ factor indices. Round once per bundle, enforcing zero on invalid codes. Its width is at most $`g^2\lambda=W/g^2`$ by the separate caps. For the **smaller sum of weighted degrees** $U$, averaging the row and column sums charges each straight edge twice and each rectangle the log of the product of its two lengths. Thus

```math
U\le2g\binom g2\lambda+\binom g2^2(4\rho\lambda+4)+2\binom g2\le(\rho+O(1/g))W .
```

Preparing all group entries costs $`2^{O(W/g)}`$ gates. Each group has at most $`W/g`$ bits of old incidences and at most that many boundary bits. For each setting multiply the original entries and the local factors, enforcing straight-edge equalities once. The factor values at fixed indices are constants.

**Different balancing proof.** Color the $g$ groups independently uniformly with $r$ colors. Let $`Z_{ab}`$ sum the widths between distinct colors $a,b$, each edge counted once. Its mean is $`U/r^2`$. Changing one color affects the sum by at most $`W/g`$, the maximum weighted degree. Reveal colors in order and take successive differences of conditional expectations. For each next color, coupling identical future colors bounds the range of its possible conditional means by $`W/g`$. Each difference therefore has absolute value at most that amount. Products of distinct differences average to zero by conditioning on the earlier history. This proves $`\mathrm{Var}(Z_{ab})\le W^2/g`$. The same proof gives variance at most $g$ for each class size $`n_a`$.

Put $`\rho'=(1+\rho)/2`$, $`\delta=(\rho'-\rho)/3`$. The expected value of

```math
\sum_{a\ne b}\left(\frac{r^2Z_{ab}-U}{\delta W}\right)^2 + \sum_a\left(\frac{r n_a-g}{g}\right)^2
```

is at most $`r^6/(\delta^2g)+r^3/g\lt1`$ for all sufficiently large $r$. Hence a fixed coloring works for every input table on this branch. Each class has at most $`2g/r`$ vertices. Padding all class pairs to $`b=\max(r^2,\max_{a\ne b}Z_{ab})`$ gives $`r^2 b\le\max(r^4,U+\delta W)\le\rho'W`$. Internal labels and unpadded boundary data take at most $`2W/r`$ bits per class. Even the padded boundary uses at most $`rb\le W/r`$ bits. Thus class preparation, including summation over internal labels, costs $`2^{O(W/r)}`$. Empty classes enforce padding too.

Choose a large absolute $`r_0`$ and $`r_{j+1}=r_j^{16}`$. Direct enumeration gives the base of $`F(r_j,\lambda)\le e_jr_j^2\lambda`$ for all $`\lambda\ge r_j^2`$. In the step just checked, $`r=r_j`$, $`g^2=r_{j+1}`$ and the recursive width $b$ satisfies the premise. Per branch add the preparation gates to the smaller circuit, then sum across branches. Taking logs permits $`e_{j+1}=\rho'e_j+C_0/r_j`$ with absolute $`C_0`$. Since $`\sum_j 1/(r_j(\rho')^{j+1})`$ converges, the result is $`e_j=O((\log r_j)^{-\alpha})`$ with $`\alpha=-\log(\rho')/4`$. This establishes the required simultaneous order and width estimate without invoking an asymptotic tensor bound.

## Closing the exponent

For large $k$ choose the largest order in this sequence satisfying $`r\le2^{\sqrt{\log k}}`$. Then $`\sqrt{\log k}/16\lt\log r\le\sqrt{\log k}`$ and $`r^4\le k`$. The routed width can be padded to $`\lambda=\max(r^2,\lceil 2H/r\rceil+2r)=O(k\log Q/r^2)`$. Consequently the graph circuit has log size $`O(k\log Q/(\log k)^{\alpha/2})`$. Summing over sizes, shapes and destinations and preparing the tables adds at most

```math
O\!\left(\log Q+k+k\log r+(k/r)\log Q+r^3\right).
```

In particular, $`k\log r\le k\log Q/\sqrt{\log k}`$, and $r$ eventually exceeds any fixed power of $`\log k`$. All these terms fit because $`0\lt\alpha\lt1`$. This also covers the sparse case $`\log Q\gg\log k`$ without listing all supports. Taking $`k=5D-4`$, $`\log Q=O(\log M)`$ and $`\beta=\alpha/2`$ gives the asserted exponent including coefficient extraction. Below the fixed degree threshold one can directly use the true coefficients of squarefree supports of size at most $D$ as constants. A single absolute $c$ covers that polynomial overhead, including zero outputs, constants and $`s=0`$.

## Scope of evidence

* The pinned [result](https://github.com/amcnamara/research-complexity/blob/73c8dc5e0a2591bed8745db29bd0b1fef1e2085a/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/results/bt-degree.json) links the companion construction. I used [upper.md](https://github.com/amcnamara/research-complexity/blob/73c8dc5e0a2591bed8745db29bd0b1fef1e2085a/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-product/upper.md) for the read-once derivative and matching argument and checked [lower.md, (5)](https://github.com/amcnamara/research-complexity/blob/73c8dc5e0a2591bed8745db29bd0b1fef1e2085a/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-product/lower.md#one-input-per-incidence-and-local-tuple) for the incidence idea. The forward reduction above supplies its own count. Equation (9) uses a finite graph argument and needs no external rank estimate. The reverse direction, [the separate stronger rate](https://github.com/amcnamara/research-complexity/blob/73c8dc5e0a2591bed8745db29bd0b1fef1e2085a/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-product/rate.md), and applications to Boolean lower bounds receive no verdict. A size bound alone supplies no time guarantee for finding circuits or formal degree bound for arbitrary Boolean implementations.
* [Hrubeš, Lemma 4](https://users.math.cas.cz/~hrubes/PDFs/Mult.pdf#page=4) is a comparison for homogeneous extraction. [Zhou v3, Lemma 6.6](https://arxiv.org/pdf/2611.38525v3#page=104) highlights the need for two factorizations per piece. The elementary four-label check suffices here. The [pinned comparison](https://github.com/amcnamara/research-complexity/blob/73c8dc5e0a2591bed8745db29bd0b1fef1e2085a/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-degree/comparison.md) credits Bulgaru v4 for the split. I could not retrieve that PDF independently. The historical index was stale and public semantic and citation coverage partial, including S2AG CS November 10, Crossref July and arXiv metadata December 25, 2026. Priority remains unassessed.
* [checks.py](checks.py) compares both orientations and both pieces on all 65,536 coefficients of a square with four diagonal labels and binary straight edges. In 192 entries both pieces contribute one and cancel. It also checks 4,096 monomial pairs, 35,569 destination assignments and a shared 206-gate example with two degree-$`2^{96}`$ terms canceling. Integer parse multiplicities through degree six agree modulo two with independent cube inversion, including a repeated product input. The isolated surviving power fails the cutoff control.
* I replayed the pinned `crossing.py`, `markers.py`, `Crossing.lean`, `Costs.lean` and `Markers.lean`. The parent's formal checks cover the four-label identity, length arithmetic from its premises and marker identities. The new slot proofs use Lean 4.19.0 with `Std`. The only printed dependencies across all checks are `propext`, `Classical.choice` and `Quot.sound`, with some proofs using fewer or none. The DAG expansion, full graph contraction, probability and complexity estimates are mathematical arguments outside Lean.

Replay from the checkout root with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and its dependencies on `LEAN_PATH` for the parent.

```sh
rev=73c8dc5e0a2591bed8745db29bd0b1fef1e2085a
base=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets
for file in crossing.py markers.py; do
  git show "$rev:$base/bt-degree/$file" | python3 -B -
done
for file in Crossing.lean Costs.lean Markers.lean; do
  git show "$rev:$base/bt-degree/$file" | (cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true --stdin)
done
python3 -B "$base/bt-review-seven/checks.py"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true --stdin) < "$base/bt-review-seven/Slots.lean"
```
