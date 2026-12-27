# Pricing collisions when the decoder checks counts and triples

**Density · candidate hand proof.** At one seed let $`m=2^w`$, $`Q=m^2`$, $U$ be uniform on the ordered lists and $D$ the distinct lists. Assume there are no false acceptances and that the set $`A\subseteq D`$ of successes has conditional error $`\alpha=U(D\setminus A\mid D)\le m^{-3}`$. Include all affine outputs in a common prefix of depth at most $`m^{1-\zeta}`$ in affine observations for some fixed $`\zeta\gt0`$. Supply one representative per different nonaffine output up to complement, with depth $`r=2w-1`$. Call their number $W$.

On each prefix cell choose a center for these representatives. Write $`z_i`$ for the bit indicating disagreement at coordinate $i$ and $`S=\sum_i z_i`$. Suppose

```math
\mathbb E_{U\mid A}(1+S)^3=m^{o(1)} .
```

Assume that on each cell there is a multilinear polynomial $H$ of degree at most three in the $`z_i`$, with all coefficients bounded in magnitude by $`m^{o(1)}`$ uniformly over cells. Require its **cubic** coefficients to be nonnegative. The other coefficients can have either sign. The only required values are

```math
H=0\text{ on }A,\qquad H\ge1\text{ on colliding lists}.
```

Then $`W\ge m^{2-o(1)}`$. The decoder receives no extra observations in this theorem. The prefix and the polynomials describe a property of its acceptance and rejection sets. In particular the decoder need not actually evaluate $H$.

For example, let the accepted patterns in a cell have weight three, with **any** subset of the triples allowed. Use

```math
H=(S-3)^2+\sum_{\{i,j,k\}\ \mathrm{forbidden}}z_i z_j z_k
```

and multilinearize. A collision either has a different weight or realizes a forbidden triple, since the image on the cell is determined by these bits. This gives the exponent for potentially $`\binom W3`$ patterns per cell. It extends the weight-one and weight-two result (10) and the [smaller cardinality bound](controlled.md) in different directions. More generally one may require any fixed count $`j=m^{o(1)}`$ in a cell, with any set of forbidden pairs and triples distinguishing the remaining collisions. Use $`(S-j)^2`$ and the corresponding monomials. Counting each forbidden triple as its own rejection test in (7) would lose this conclusion.

## Control the third moment on errors

Suppose to the contrary $`1\le W\le m^{2-\varepsilon}`$ along a subsequence with $`0\lt\varepsilon\lt1`$ fixed. The zero-width case is already excluded by [the affine certification bound](dense.md) in the ticket. More generally an all-affine prefix cell meeting $A$ with no additional outputs cannot certify distinctness at the stated prefix depth, by that same codimension argument.

Sample $`q=\lceil m^{1-\varepsilon/2}\rceil`$ coordinates uniformly with replacement and evaluate their trees as extra prefix observations. Retain cells with no sampled disagreements. An input with $S$ disagreements remains with probability $`(1-S/W)^q`$. If $W$ were smaller than $`m^{1-o(1)}`$, the prefix and all representative paths would already be too short to certify distinctness. In detail, by [affine certification](dense.md),

```math
m^{1-\zeta}+Wr\ge(w-1)m+1.
```

Hence $`q/W\le m^{-\varepsilon/2+o(1)}`$, and the expected loss of accepted mass is at most $`(q/W)\mathbb E_{U\mid A} S=o(1)`$. On errors the expected retained third moment, in **absolute mass**, is at most

```math
\alpha\sup_{0\le t\le W}(1+t)^3 e^{-qt/W}
=O\left(\alpha(1+W/q)^3\right)\le m^{-3\varepsilon/2+o(1)}.
```

This uses the maximum of $`t^3e^{-qt/W}`$. Total prefix depth is $`h\le m^{1-\zeta}+qr`$, with $`h\,w^c=o(m)`$ for every fixed $c$.

## An affine cell with many independent positions

We will compare distinctness and a single planted collision on affine subcells. Here are the precision and rank budgets. Set $`J=10w`$, $`b=2J+2`$, $`L_0=0`$ and

```math
L_t=trb+\sum_{j=1}^{t-1}\binom tj L_j\quad(1\le t\le4),
\qquad B=L_4+b .
```

Thus $`B=O(w^2)`$. On each retained cell, project the span of prefix equations onto remaining words. Whenever a nonzero projected form has support at most $B$ words, remove those positions, lowering rank. As in [the common-prefix bound](shared.md), at most $Bh$ words are removed. Partition further by their exact labels. Drop repetitions among the fixed labels, which contribute no distinct mass. Call each remaining nonempty piece a cell for the rest of the proof. The residual span $M$ on the remaining positions $I$ contains no nonzero vector of weight at most $B$, and $`|I|\ge m-Bh\ge m/2`$ eventually.

We can choose a sample and a cell with uniform law $u$ such that, writing $`E=D\setminus A`$,

```math
\mathbb E_u[\mathbf1_D(1+S)^3]\le m^{o(1)},\qquad
\mathbb E_u[\mathbf1_E(1+S)^3]\le m^{-\varepsilon+o(1)}.\qquad (18)
```

Indeed the retained cells, weighted by their original probabilities and the sampling law, have total mass at least $`U(A)-o(1)`$, bounded below by a constant. The weighted total of the first expression plus $`m^\varepsilon`$ times the second is $`m^{o(1)}`$ by the preceding estimates. Fix this cell and its center and polynomial. We have $`u(D)\ge1/2`$ by the union bound and uniformity on pairs.

## A proportional comparison away from exceptional positions

Given $t$ representatives, $`0\le t\le4`$, let $T$ be their index set. At any specified joint leaf obtain a set $`F_T\subseteq I`$ of at most $`L_t`$ positions. We require the sets to be nested under taking subsets of the same paths. Start with $`F_\varnothing=\varnothing`$. For each larger $T$ start with the union of all $`F_{T'}`$ for proper subsets $`T'\subset T`$, using a fixed rule for all choices. Project out those positions from the span of $M$ and the path rows. Continue deleting supports of size at most $b$ of nonzero projected forms until there are none.

At most $tr$ further deletions are possible. Otherwise lift the first $`tr+1`$ chosen rows. Each has a new nonzero position, so they are independent. Their combined support, including the initial union, has size at most $`L_t+b\le B`$. No nonempty sum can lie in $M$, contradicting the dimension bound $tr$ modulo $M$. After fixing $`F_T`$ to feasible labels, the remaining positions are therefore $b$-wise independent uniform words under $u$ conditional on these paths and labels.

For a pair $e$ chosen uniformly from $I$, let $`v_e`$ be $u$ conditioned on equality on that pair, and let $`D_e`$ require exactly this collision. Write $`R=\binom{|I|}2`$, $`\Delta=\binom B2/R=m^{-2+o(1)}`$ and $`\rho=(1-(m-1)/Q)^{-1}`$. Call $e$ internal to $T$ if both its positions lie in $`F_T`$, and external otherwise. All the following comparisons include the actual leaf paths, which can vary with the input.

For a joint leaf $C$ and external $e$,

```math
v_e(C)=u(C),\qquad
\left|v_e(C\cap D_e)-\rho u(C\cap D)\right|
\le\eta\,u(C\cap D),\qquad \eta=8\cdot2^{-J}.\qquad (19)
```

Here is the precision argument. After fixing $`F_T`$, equality on an external pair has probability exactly $`1/Q`$, even for a pair with just one endpoint remaining. With repeated fixed labels neither distinctness nor exactly that collision is possible. With the $a$ fixed labels distinct, conditional distinctness differs from $`\prod_{i=a}^{m-1}(1-i/Q)`$ by at most $`2^{-J}`$. Under equality on $e$, identify the endpoints and keep the fixed one if present. At least $`b-2`$-wise uniformity holds for the remaining free positions, by applying the previous independence to the equality and the requested positions. The resulting product ends at $`m-2`$ with the same $a$ and the same error bound. The ratio of the two products is $`\rho`$. The distinctness probability before identification is at least $`1/2`$ by the union bound. Averaging over the fixed labels proves (19).

To see the product estimate, order fixed labels first. Let $`a_i`$ count earlier labels equal to the word at position $i$, starting at position zero. Use the alternating sums of elementary symmetric polynomials in the $`a_i`$ up to degrees $`J-1`$ and $J$. They bracket the distinctness indicator. For no repeats they both equal one. Otherwise some $`a_i=1`$ at the first repeat, and factoring out $`1-x`$ in $`\prod_i(1-a_i x)`$ makes the partial sum through degree $j$ equal to $`(-1)^j`$ times the degree-$j$ elementary symmetric polynomial on the other entries. In expectation each term of degree at most $J$ is unchanged under $`2J`$-wise uniformity, since it expands into at most $J$ comparisons per monomial. Under complete independence each later word has conditional expected earlier count $`i/Q`$, so the gap between the bounds is at most $`(\binom m2/Q)^J/J!\le2^{-J}`$. This proves the approximation for either list length.

## The first internal transition is charged once

Write $`Z_T=\prod_{i\in T}z_i`$ and $`p_T=\mathbb E_u[\mathbf1_D Z_T]`$. Use $`\nu`$ for the finite measure that chooses $e$ uniformly in $I$, samples $`v_e`$, and keeps just $`D_e`$ without renormalizing. For $`|T|\le3`$ and $`j\notin T`$,

```math
\nu[Z_T;\ e\text{ external to }T,\ e\text{ internal to }T\cup\{j\}]
\le 2\Delta\, p_T .\qquad (20)
```

In brackets the semicolon means multiplication by the event indicator. Fix a joint leaf for $T$ with all indicated hits and require the labels already fixed, including those in $`F_T`$, to be distinct. This requirement is necessary for $`D_e`$ with $e$ external to $T$. Call the resulting event $C'$. By the independence after this fixing, $`u(C')\le2u(C'\cap D)`$.

For such $e$, $`v_e(C')=u(C')`$. Split by the tree of $j$. On every further leaf where $e$ is external to $`T\cup\{j\}`$, the probabilities under $`v_e`$ and $u$ still agree **including** the distinct-label condition defining $C'$, since $`F_T\subseteq F_{T\cup\{j\}}`$. Subtracting shows that the total probability on the internal further leaves also agrees under the two laws. Averaging this latter mass under $u$ over $e$ costs at most $`\Delta u(C')`$. Summing over the first leaves proves (20). The requirement of distinct fixed labels avoids charging a possibly large unrelated mass of lists with other collisions.

## Match the first two moments and bound the third from above

Let $G$ exclude internal pairs of positions for any **active** singleton or pair of representatives. More precisely $G$ requires $e$ external to every $T$ with $`1\le |T|\le2`$ and $`Z_T=1`$. On the planted space put $`q_T=\nu[Z_T;G]`$. By (19) on all external leaves,

```math
(\rho-\eta)(1-\Delta)p_T
\le \nu[Z_T;\ e\text{ external to }T]
\le(\rho+\eta)p_T .
```

For $`|T|\le2`$ the upper bound applies to $`q_T`$. For its lower bound we must deduct the cost of an active singleton or pair causing failure of $G$. Starting from $T$, append the first active index $i$ and then, if needed, the second index $j$. Nesting guarantees an internal transition by then. Appending an index already present changes nothing. By (20) the first transition costs at most $`2W\Delta p_T`$ summed over choices of $i$. The second costs at most $`2W\Delta\sum_i p_{T\cup\{i\}}`$, since the first index must be active. Thus

```math
\sum_{|T|\le2}|q_T-\rho p_T|
\le O(\eta+(W+1)\Delta)\,\mathbb E_u[\mathbf1_D(1+S)^3].\qquad (21)
```

Indeed the sum of active monomials up to degree two is $`1+S+\binom S2`$, and appending one active index multiplies this by $S$. For a triple with first two indices $i,j$ in a fixed ordering, $G$ already guarantees externality to that pair when the triple is active. Charge its last possible transition by (20), giving

```math
\sum_{|T|=3}(q_T-\rho p_T)_+
\le \eta\sum_{|T|=3}p_T+2W\Delta\sum_{i\lt j}p_{\{i,j\}} .\qquad (22)
```

Both right sides are $`m^{-\varepsilon+o(1)}`$ by (18). In particular $`\nu(G)=q_\varnothing\ge1/2-o(1)`$.

By the sign condition on cubic coefficients, (21) and (22) imply

```math
\nu[H;G]\le\rho\,\mathbb E_u[\mathbf1_D H]+o(1)=o(1).
```

The last equality uses $H=0$ on $A$ and the error estimate (18), since $`|H|\le m^{o(1)}(1+S)^3`$. Yet all the planted inputs in this measure have a collision, so the left side is at least $`\nu(G)`$. This contradiction proves the claimed lower bound.

The argument needs a sparse representation and the stated penalty. The accepted image cap alone does not provide either. Matching a fourth moment on errors by this sampling rule would cost $`\alpha(1+W/q)^4`$, which need not vanish. The unrestricted result remains [the degree comparison](spectral.md).
