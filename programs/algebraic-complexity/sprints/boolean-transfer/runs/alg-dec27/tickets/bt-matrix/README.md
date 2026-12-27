# Matrix weights for detecting grid witnesses

**Every fixed width costs exponentially many replies**, even with at most two enabled tuples per vertex. The lower bound allows the observer to choose a new order adaptively on each call. It counts cancellations that hold in every placement of the other factors.

Let $`d=n^2`$ be the number of vertices, $`h=\lfloor d/2\rfloor`$ and $`q=2^w`$. For binary matrices of width $w$, write $T$ for the minimum worst-case number of replies at error at most $`1/3`$ per input. On both the full grid and the two-row restriction, for absolute constants $`c,C\gt0`$,

```math
 c\left(1+\frac{d}{2^{3w^2}}\right)
 \le \log(1+T)
 \le C\left(1+\frac{d}{2^w}\right).
 \qquad (1)
```

Here and below unmarked logarithms are natural. Thus $`T=\exp(\Theta_w(d))`$ for each fixed width. Polynomial cost requires $`3w^2\ge\log_2 d-\log_2\log n-O(1)`$. The upper bound uses commuting matrices. For commuting weights the right side gives the correct order, with polynomial cost exactly when $`q=\Omega(d/\log n)`$.

There is a genuine gap between commuting and arbitrary products on [a known matching](matching.md). At width two even the exponential rates differ there. If the labels on a fixed public matching of $h$ edges determine every witness, the width needed for polynomially many replies is of order $`\sqrt{\log n}`$. Whether this width also suffices on the full grid remains open.

## Access and cost

Use the [witness convention](../bt-decision/language.md) at `ae687a857fea4f6822a2edc20779c72d952a36b5` and the [hidden-mask model](../bt-local/README.md) at `0d744f84306bd6574e89381675edb68608b13454`. The ordinary square grid of side $`n\ge 2`$ has labels $`0,\ldots,n-1`$ on each edge. The input prints one bit for each incident label tuple at each vertex, hence

```math
 N=4n^2+4(n-2)n^3+(n-2)^2n^4=\Theta(n^6)
```

bits. A witness assigns one label to each edge so that the induced tuple $`a_v`$ at every vertex $v$ is enabled. A verifier checks the $`2n(n-1)\lceil\log_2 n\rceil`$ bits, excluding unused codes, against those tables. Let $`W(X)`$ denote all witnesses. The decision bit is $`[W(X)\ne\emptyset]`$, including on inputs with many witnesses.

For integer $`w\ge 1`$ a call specifies a permutation $`\pi`$, one arbitrary $`w\times w`$ binary matrix $`A_v(x)`$ per site and possible tuple there, a row $l$ and a column $r$ of length $w$. The only reply is the bit

```math
 Z(X)=\sum_{a\in W(X)} l
       \left(\prod_{j=1}^d A_{\pi(j)}(a_{\pi(j)})\right)r
       \quad\text{in }\mathbb F_2 .
 \qquad (2)
```

The observer knows the public parameters and promises, has free computation and private coins independent of the mask, and can correlate all choices within and across calls using past replies. It has no other mask access. A dense address costs at most $`Nw^2+2w+d\lceil\log_2 d\rceil`$ bits. Along one word of selected tuples the running row has $w$ bits, hence $q$ possible states. A full partial product takes $`w^2`$ bits. These sizes say nothing about the cost of summing over witnesses.

**Adaptive lower bound.** Fix any legal NO mask. Every query there returns zero. Run the observer with the same coins on any YES mask. Its acceptance probabilities must differ by at least $`1/3`$, so with at least that probability a query on the zero transcript hits, meaning its value on the YES mask is one. If a common YES distribution makes every fixed query hit with probability at most $p$, average over an independent draw from that distribution. For fixed coins, the entire query list on the NO input is fixed. A union bound on this list gives $`p\,\mathbb E[T_{\rm NO}]\ge 1/3`$, even for variable stopping times. There is no conditioning of the YES law on earlier misses. Conversely a distribution of queries hitting **each** YES input with probability at least $p$ gives one-sided error at most $`1/3`$ in $`\lceil(\log 3)/p\rceil`$ independent calls.

## A collision that survives every order

Start with a matching of $h$ edges, for example consecutive pairs along a snake through the grid. Pin every other edge to zero. Independently for each matching edge choose a uniform ordered pair of distinct labels, enabling the two corresponding tuples at both ends. Each site sees at most two rows. Every choice of one label per pair is a valid witness.

Fix a width-two query. Color a possible edge label by the two matrices it selects at its endpoints. Merge all pairs containing a zero matrix into a single color, since every word containing such a pair contributes zero. This leaves at most $`1+15^2=226`$ colors. Even if the two occurrences enclose other factors, a same-color pair cancels the entire sum. Flipping the choice on that edge gives a distinct witness with the same summand. No factorization over edges is needed.

More generally take $m$ independent components of $k$ sites, each with $D$ possible states. All incident tuples on a component are determined by its state. Suppose the witnesses are precisely the Cartesian product of the two distinct states drawn in each component, with all other tuples fixed. Color by the list of matrices at its $k$ sites, merging lists containing zero as above. Put

```math
 K_k=1+(2^{w^2}-1)^k,\qquad
 a(D,K)=\min\left\{1,\frac{D}{D-1}\left(1-\frac1K\right)\right\}.
```

The summand is a function of the component colors. It may interleave all the components. For any coloring into $K$ colors with counts $`c_j`$, the chance of a split between the two selected states is

```math
 \frac{D^2-\sum_j c_j^2}{D(D-1)}\le a(D,K)
```

by Cauchy–Schwarz. A hit requires a split in every component. The split events are independent for the fixed query, so

```math
 \Pr[Z=1]\le a(D,K_k)^m,\qquad
 T\ge \tfrac13 a(D,K_k)^{-m}.
 \qquad (3)
```

For the matching, $`(m,k,D)=(h,2,n)`$. At width two this gives $`\log T\ge h\log(226/225)-O(n+1)`$. At width one there are just two colors. Counting both endpoints separately is important at higher width. Equality of their product with no intervening factors would be insufficient.

**Larger alphabet from three sites.** Use $`m=n\lfloor n/3\rfloor`$ disjoint horizontal paths of three vertices and pin all other edges to zero. A state is the ordered pair of labels on the two internal edges, so $`D=d`$. Enable the two chosen states at the center. Enable their projections at the ends, removing duplicates. This realizes exactly the required Cartesian product with at most two rows per site. For $`n\ge 3`$ we have $`m\ge d/5`$ and $`K_3\le 2^{3w^2}`$. If $`2^{3w^2}\le d/2`$, then $`1-a(d,K_3)\ge 1/(2K_3)`$ and

```math
 \log T\ge \frac{d}{10\cdot 2^{3w^2}}-\log 3.
```

In the other regime $`d/2^{3w^2}`$ is bounded. Together with $`T\ge1`$ this proves the lower bound in (1).

Both tests also work with **exactly** two rows per site for $`n\ge3`$. Each site has an incident edge outside the chosen components, since a path center cannot be a corner. Pad a singleton table by a row using label one on all such edges on the black side of the checkerboard and two on the white side. All original rows use zero there. No padded row can participate. For a NO mask with exactly two rows everywhere, fix opposite incompatible labels on one edge and vary another incident label to give each endpoint two rows. Other sites can have any two rows.

## How much commutativity buys the lower bound

Suppose matrices at any two different vertices commute. Group each component into a block and multiply the blocks in sequence. The following argument also works when each component already occupies an interval in the actual order, with fixed factors between components.

Write $`C_i(x)`$ for the product on component $i$ in state $x$. By distributivity the sum over all choices updates the current row $u$ to $`u(C_i(x)+C_i(y))`$. Conditional on all earlier pairs, this row dies if the two images under $`x\mapsto uC_i(x)`$ agree. The fresh pair is independent, and this coloring has only $`2^w=q`$ values. Zero is absorbing. Thus (3) holds with $q$ in place of $`K_k`$. Applying it to paths of three vertices and splitting at $`q=d/2`$ proves

```math
 \log(1+T_{\rm comm})=\Theta(1+d/q)
 \qquad (4)
```

once the upper bound below is included. This covers every row cap of at least two. In particular the two-label matching test gives $`\log T_{\rm comm}\ge h\log(q/(q-1))-O(n+1)`$. The loss comes from $`h\log(n/(n-1))`$ in (3).

On the full domain the leading estimate can be made uniform to additive constant. Keep the matching fixed and allow an independent uniform **nonempty subset** of labels on each matched edge. This uses unrestricted tables. For fixed incoming row, summing over a subset is a linear map from its $n$ indicator bits to $w$ bits. At least a $`2^{-w}`$ fraction of all subsets give zero, including the empty subset. Conditional on nonemptiness, survival is at most $`(1-2^{-w})/(1-2^{-n})`$. Multiplying through the $h$ edges and using $`h\,2^{-n}=O(1)`$ gives, together with the upper bound,

```math
 \log T_{\rm comm}=h\log\!\frac{q}{q-1}+O(1).
 \qquad (5)
```

This also holds on the promise that only labels on that known matching can vary.

### One-bit observations of an extension field

The smaller checkerboard class has $h$ sites. Their incident tuples determine all labels, since each edge meets the class once. Hence the tensor of witness indicators indexed by these tuples is nonzero on every YES input, with no multiplicities. Contract one site at a time against independent uniform entries in $`\mathbb F_q`$, using weight one off the class. Given a nonzero residual tensor, some fiber is nonzero. Its inner product with the fresh vector is uniform, so the next residual tensor survives with probability at least $`1-1/q`$. This yields a nonzero final field value with probability at least $`(1-1/q)^h`$.

In a binary basis use the $`w\times w`$ matrices of multiplication by these field elements, acting on rows. They commute. Start at the coordinates of the unit and choose a uniform independent terminal column. Any nonzero output row yields bit one with probability $`1/2`$. Consequently

```math
 T\le T_{\rm comm}\le
 \left\lceil 2(\log 3)(1-1/q)^{-h}\right\rceil .
 \qquad (6)
```

Since $`1/q\le -\log(1-1/q)\le 2/q`$, this proves the upper bounds in (1), (4) and (5). Reading all coordinates of a field value this way would cost $w$ replies. A single random coordinate functional suffices for the detection estimate. At $`q=\Omega(d)`$ the cost is constant. For $`w=1`$ one may take both boundary bits equal to one.

## Which cut has rank at most the width?

Take the matrix of weights of tuple words, with rows indexed by a prefix in the **actual** product order and columns by the suffix. Before imposing any consistency constraints this factors as a matrix of running rows times a matrix of finishing columns, of rank at most $w$. Site masks and agreement of edges wholly within a side only delete rows or columns. If $s$ edges cross the cut, enforcing agreement across it splits the matrix into blocks indexed by the common crossing labels. The resulting rank is at most $`wn^s`$, or $w$ times the product of the numbers of available labels on those edges. Equivalently a factorization through this cut can carry the width index together with the crossing labels.

The price can be attained. Give $k$ crossing matching edges $b$ choices each, pin all other crossing labels, and place one additional whole matching edge on each side, each with $`w\le n`$ choices. Use disjoint matching edges, pin the rest of the grid and choose the order accordingly. On one endpoint of the extra prefix edge put $`e_1e_i^\top`$ for its label index $i$, and on one endpoint of the extra suffix edge put $`e_j e_1^\top`$ for index $j$. Use identity elsewhere with boundary vectors at index one. The consistent weighted matrix on these partial words is the identity of size $`wb^k`$. The case $`w=b=2`$ uses at most two rows per site.

If a different bipartition alternates $a$ times along the actual order, expanding the internal indices where the side changes gives up to $`w^a`$ products of functions of the two sides, before consistency. Width alone cannot bound this rank. For example, use $`2k`$ independently labeled matching edges with binary choices, paired as $`x_i,y_i`$. Keep each edge within its own side. Interleave their blocks as $`x_1,y_1,\ldots,x_k,y_k`$ and use the two matrix units above per pair with index one or two. The weight is $`\prod_i[x_i=y_i]`$. Its matrix with all $x$ on one side and all $y$ on the other has rank $`2^k`$ at width two.

## Interpretation and checks

The [matching calculation](matching.md) gives a concrete obstruction to replacing every interleaved query by the running-row argument. All bounds here concern the number of scalar observations alone. If one exact evaluation costs $E$, then $t$ separate evaluations cost $`tE`$ in addition to address preparation and reading $t$ bits. Reuse across evaluations would need a separate analysis. Identity weights with suitable boundaries already give witness parity. No efficient evaluator is assumed or constructed. With directly visible tables, [the two-row existence problem](../bt-decision/language.md) reduces to pins and signed equalities. Thus even this elementary domain rules out a general polynomial-cost transfer from direct access to fixed-width observations. There is no lower bound here for unrestricted Boolean circuits.

**Prior comparisons.** [Meyer, Swartworth and Woodruff, ICML 2025](https://proceedings.mlr.press/v267/meyer25a.html), [Theorems 18 and 19 in version 2](https://arxiv.org/pdf/2502.08029v2#page=10), supply the two-coordinate collision and nonzero-fiber comparisons in Theorem 18, parts 2 and 3. Theorem 19(i) tests real tensors by Kronecker measurements. Its lower bound multiplies the hit probabilities because the inner product of two Kronecker products factors as a product of scalar inner products. Part (ii) iterates the single-mode test, as in the contraction argument for (6). Having a scalar output in (2) does not ensure that decomposition. Here (3) allows an arbitrary function of the colors after the local identifications. The [archived binary width comparison](https://github.com/amcnamara/research-complexity/blob/f5353d93951fae1d9d315486e8a8756229db4ab5/branches/binary-probe-width.md), BW-UPPER and BW-LOWER, uses the extension representation and a prescribed order with consecutive truth blocks for the running-vector lower bound. The prefix rank calculation is the direct tuple analogue of the coefficient rank bound in [Gurjar, Korwar, Saxena and Thierauf, Lemma 2.2](https://arxiv.org/pdf/1411.7341v2#page=6) citing Nisan, also [CCC 2015](https://doi.org/10.4230/LIPIcs.CCC.2015.323).

Search covered program and archived records, with lexical fallback for stale historical vectors, and the public index for product queries, tensor tests and matrix product weights. The offline graph samples include the CS citation snapshot of 10 November 2026, Crossref–arXiv links from July 2026 and arXiv updates through 25 December 2026. Reference and citation checks around the preprints above and the [rank comparison](matching.md) were partial. The published identifiers did not all resolve to linked citation records. Priority for the arbitrary-order and matching estimates is open.

**Verification.** [Collision.lean](Collision.lean) proves same-color cancellation and the following count for any final function of the colors into the binary field, including arbitrary interleavings.

```math
 K^m\#\{\text{ordered pair lists giving a hit}\}
 \le ((K-1)D^2)^m .
```

The count includes all ordered pairs. Lists with an equal-coordinate pair cancel, so the probability for the distinct-pair experiment divides the hit count by $`(D(D-1))^m`$. This gives (3) with the trivial cap of one. The Lean checks of `cancel` and `hit_count` report only `propext`, `Classical.choice` and `Quot.sound`. Grid realization, the reduction of adaptive observations, the matrix and field arguments and the [rank estimates](matching.md) are hand proofs. The [finite check](orbits.py) covers only the width-two identities specified there. No independent review is claimed.

Replay from the checkout root with Lean 4.19.0 and built mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Set `packages` to the directory of the built Lake packages.

```sh
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-matrix
python3 -B -Werror "$d/orbits.py"
node graph/github_math.cjs "$d/README.md" "$d/matching.md"
file="$PWD/$d/Collision.lean"
packages="$HOME/Workspace/math/.lake/packages"
(cd lean && LEAN_PATH="$(printf '%s:' "$packages"/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$file")
```
