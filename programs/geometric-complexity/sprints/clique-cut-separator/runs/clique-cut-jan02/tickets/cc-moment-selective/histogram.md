# Fixing the empirical counts at a negative loss

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** The [earlier product](../cc-moment/stability.md) at `cf4a3655a3227a1c79067dd0273096eb80b8b154` kept a negative average on low-degree squares. An exact endpoint might still exploit a change in that average after reweighting. Here one can make **every polynomial statistic of a single group, summed over the groups**, an exact scalar in the moment calculation. This includes the negative loss. Meanwhile any prescribed small pattern of bits can be fixed without changing those scalars. The mechanism is sampling layers without replacement with a negative prescribed count for the zero layer.

## Statement

Take an integer $`t\ge4`$, put $`m=2048t^2`$ and $`G=2^{18}m^4`$. Use $G$ groups of $m$ bits. Write $`J_i`$ for the number selected in group $i$ and $`g(j)=(j-1)(j-2)/2`$. All polynomials are real and Boolean-reduced.

There is a family of normalized linear readings $P$ with the following properties.

1. $`P(f^2)\ge0`$ for every polynomial of degree at most $t$.
2. For every function $v$ of a count, and every polynomial $R$ of degree at most $`2t`$, one has
   $`P((\sum_i v(J_i)) R)=b_v P(R)`$, with **the same** scalars for the entire family and $`b_g\lt -G/1024`$. The readings are defined on all functions. Only low-degree squares are asserted positive.
3. Every assignment to at most $t$ individual bits is realized by a member in which those bits are literally fixed, including in products with other functions.

Property 2 is also valid for any $R$ depending on fewer than $`G-t`$ groups, by the same proof. In particular one can substitute scalars successively in low-degree products of sums. The bound on $R$ matters. There is no genuine probability law on whole words with these properties.

## A signed population

Use the [single-group interpolation](../cc-moment/directions.md) at `84b750d2db22e1ac3d86f3b58d221fa26fab8e05`. With $`\eta=1/512`$, set

```math
 j_i=2048i^2\quad(1\le i\le t),\qquad
 w_0=-\eta,\quad w_1=w_2=1/2,\quad w_{j_i}=\eta/j_i^3,\qquad
 Z=\sum_j w_j,\quad n_j=G w_j/Z .
```

All other counts have weight zero. The $`n_j`$ are real population sizes in the algebraic rule below. Since $`1-\eta\le Z\le1`$, $`\sum_i 1/j_i\le1/1024`$ and $`g(j_i)\le j_i^2/2`$, the scalars $`b_v=\sum_j n_j v(j)`$ satisfy the claimed bound on $`b_g`$.

Choose any $`a\le t`$ named groups and prescribe an arbitrary entire word of count $`j_* = 2048\lfloor t/2\rfloor^2`$ in each. This can extend every pattern from part 3 since both $`j_*`$ and $`m-j_*`$ exceed $t$. Reduce $`n_{j_*}`$ by $a$, calling the resulting counts $`n'_j`$ and total $`B=G-a`$. Include the case $`a=0`$. On the stated support,

```math
 n_{\min}=\min_j|n'_j|\ \ge\ 256m
```

since even the smallest high layer had at least $`512m`$ before the reduction. In particular at least half the original weight at $`j_*`$ remains.

On the other $B$ groups, assign layer values by successive signed draws. At each draw, a layer has conditional weight equal to its remaining count divided by the remaining number of groups. Deduct one from the layer just used. Given the layers, independently choose a uniform word in each layer. This defines a finite signed sum of mass one, since the conditional weights sum to one. It is exchangeable across the unfixed groups by the falling-factorial formula. After exposing any $`s\lt B`$ of those groups, the sum of the remaining $v$-values has conditional reading equal to the sum for the remaining population. Each slot has conditional reading that sum divided by $`B-s`$. Restoring the exposed and fixed groups proves part 2 for every monomial of $R$ separately. In particular we never condition on an impossible global count vector as a probability event.

## One group and the effect of repeated draws

Let $L$ draw one residual layer with weights $`n'_j/B`$ and then a uniform word. Use $`|L|`$ for the same functional with absolute weights. For $`\deg f\le t`$,

```math
                    0\le |L|(f^2)\le 7 L(f^2).                         \qquad (1)
```

Here are details including the loss from the prescribed groups. The layer mean of $f$ is a polynomial in the count of degree at most $t$, by averaging a monomial of size $q$ to $`\binom jq/\binom mq`$. Interpolate its value at zero from the $`t+2`$ positive nodes. The Lagrange coefficients have absolute values at most four at 1 and 2, and $`16/j_i^2`$ at $`j_i`$. For the first two use $`\prod_i(1-2/j_i)\ge1-2\sum_i 1/j_i`$. For the high nodes use the two small factors and $`\prod_{b\ne i} b^2/|b^2-i^2|=2(t!)^2/((t-i)!(t+i)!)\le2`$. Thus, writing $`\ell_j`$ for the coefficients,

```math
 \eta\sum_{j\gt0}\ell_j^2/w_j\le64\eta+256\sum_i 1/j_i\le3/8,\qquad
 |n'_0|\sum_{j\gt0}\ell_j^2/n'_j\le3/4 .
```

The sums are over the indicated support. Cauchy–Schwarz and the layer mean-square inequality bound the magnitude of the negative term in $`L(f^2)`$ by three quarters of the positive part. This gives (1).

**Local positivity.** On $`s\le t`$ different unfixed groups let $f$ have degree at most $t$ in each group. Write $`L^{\otimes s}`$ for independent draws and $`M=L^{\otimes s}(f^2)\ge0`$. For layer choices $`c_1,\ldots,c_s`$, converting independent draws to the required marginal multiplies each signed weight by

```math
 \frac{B^s}{B(B-1)\cdots(B-s+1)}
 \prod_{i=1}^s\left(1-\sum_{h\lt i}\frac{\mathbf1_{c_h=c_i}}{n'_{c_i}}\right). \qquad (2)
```

The leading factor is positive. In the expansion choose the correction at indices $I$ and one predecessor at each such index. This term depends on at most $`2|I|`$ groups and has absolute value at most $`n_{\min}^{-|I|}`$.

Crucially the absolute weights are needed **only on these touched groups**. After fixing their words, the independent reading of $`f^2`$ on all others is nonnegative by tensor positivity. Take absolute weights on the touched groups and use (1) on their factors. This costs at most $`7^{2|I|}M`$ before the factor $`n_{\min}^{-|I|}`$. Formally (1) orders two positive semidefinite Gram forms on each single-group polynomial space. Tensoring preserves that order by writing each difference as a sum of products of positive semidefinite forms.

After summing the predecessor choices, the contribution for $I$ is bounded in magnitude by $`M\prod_{i\in I} e_i`$, with $`e_i=49(i-1)/n_{\min}`$. The empty choice is exactly $M$. Since $`\sum_i e_i\le 49t^2/(512m)\lt1/3`$, one has $`\prod_i(1+e_i)\le3/2`$ by multiplying $`(1+e_i)(1-e_i)\le1`$ and using $`\prod_i(1-e_i)\ge1-\sum_i e_i`$. The reading before the leading factor is therefore at least $`M/2`$, even when $`M=0`$.

## Why local positivity suffices

Substitute the fixed words first. In the squarefree monomial basis through total degree $t$, take the ordinary Euclidean inner product of coefficient vectors. The symmetric form $`P(fh)`$ is invariant under permutations of the $B$ groups and independent permutations within each group. Its least eigenvalue has a nonzero eigenvector $f$. Choose a monomial with nonzero coefficient and let $U$ consist of the at most $t$ groups it touches. Average $f$ over all permutations of the other groups and all permutations within each of those other groups. This leaves that coefficient unchanged and still gives a least eigenvector, since the orthogonal permutation action commutes with the form. It suffices to check the square of this averaged polynomial.

Every averaged monomial is a monomial on $U$ multiplied by a scalar and a sum over distinct outside groups of products of $`\binom{J_i}{q}`$ with positive $q$. This follows by first averaging within groups, then across them. Such a sum is a polynomial in the outside power sums $`\sum_{i\in V} J_i^p`$ over the remaining unfixed groups $V$, of weighted degree at most the original outside degree when power $p$ costs $p$. To see it, start with unrestricted products of sums and remove coincidences by inclusion-exclusion. Merging indices multiplies their polynomials and adds their degree budgets.

Replace each outside power sum by $`b_{j\mapsto j^p}-a j_*^p-\sum_{i\in U} J_i^p`$. Here the outside groups in the averaged monomial are the **unfixed** ones outside $U$. By part 2 this replacement preserves the reading of the square, one factor at a time, since the remaining degree never exceeds $`2t`$. The result is a square on $U$ of base degree at most $t$. Local positivity now proves nonnegativity of the least eigenvalue, hence part 1.

## Verification and sources

[Histogram.lean](Histogram.lean) verifies the domination constant, restoration arithmetic, the product and summed collision estimates including $`M=0`$, and the Rayleigh comparison under orthogonal splitting. The last check uses the invariant projection and the residual as the two pieces. The tensor estimate, spectral reduction and interpolation remain hand arguments. From the repository root use

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-moment-selective
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Histogram.lean")
```

The five axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. Run `python3 -B histogram.py` here for [rational checks](histogram.py) at 21 parameter pairs. With zero and four fixed groups it compares 12 joint moments each with direct signed draws, restores the first two empirical powers against each and checks positive pivots of the 15-dimensional Gram form for quadratics of four counts. These finite samples do not check all polynomials.

For the symmetry reduction compare [Potechin, v3, Theorem 4.1](https://arxiv.org/pdf/1711.11469v3#page=14) and [Raymond, Saunderson, Singh and Thomas, v2, Corollary 2.6](https://arxiv.org/pdf/1606.05639v2#page=8). The former reduces positivity to polynomials symmetric away from a bounded set of indices. Here a least eigenvector and the fixed power sums suffice. The step to test independently is (2) with a **negative** layer count, where even one draw of the layer need not be positive on all functions. The construction is self-contained. I checked the primary preprint statements, searched the shared index for sampling without replacement and symmetric moments, and checked limited citation and reference listings for the preprints and [ITCS](https://doi.org/10.4230/LIPIcs.ITCS.2019.61) and [journal](https://doi.org/10.1007/s10107-017-1127-6) identifiers. The index reported S2AG CS v2 of 10 November 2026, Crossref to arXiv of July 2026 and arXiv 316 through 29 December 2026. The local historical shard was stale, a broad metadata query hit a temporary space limit, ITCS was unresolved locally and the S2AG reference lists were empty. Title and direct identifier lookups were used. I did not reconcile editions or check every citation. Priority is open.
