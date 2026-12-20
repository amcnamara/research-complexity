# Linear mixture cost on graphs without four-cycles

MIX · i20-mix-graph · Hand derivation with partial Lean and numerical checks, pending independent review. Parent [the positive product obstruction](i20-mix-order.md). The graph here permits all two-site interactions **between** adjacent blocks and forbids the matched interaction **inside** each block. Independence number alone does not characterize the cost.

## Claim

Fix a strictly positive nonproduct table $p$ on two signs. There is $`c(p)\gt0`$ such that for all large $n$, all graphs $G$ on $n$ blocks containing no cycle of length four, and every normalized product $Q$ of arbitrary unary and allowed pair factors on the $2n$ visible signs,

```math
 \mathcal A(p^{\otimes n},Q)\le e^{-cn}. \qquad (1)
```

The factors may be arbitrarily strong. Zero factors and limits follow by continuity from positive factors. Thus with one hidden label and no other hidden variables, free sampling randomness and global TV error $`\epsilon\lt1`$, every mixture requires at least $`(1-\epsilon)^2 e^{2cn}`$ labels. At reverse second moment at most $C$ it needs at least $`e^{2cn}/C`$. These follow from [the affinity inequalities](i20-mix-order.md#product-lemma). An exponential upper bound is immediate by conditioning on the first sign of every pair.

There are graphs with no triangles or four-cycles and independence number $`o(n)`$. For instance, start on $n$ vertices with independent edge probability $`n^{-4/5}`$. The expected total count of both cycles is $`O(n^{4/5})`$. A union bound over subsets of size $`\lceil n^{9/10}\rceil`$ rules out such independent sets with probability tending to one, since the negative exponent from absent edges has order $n$ while the log subset count is $`o(n)`$. With positive probability the cycle count is at most $`n^{9/10}`$ as well. Delete an edge from each surviving short cycle. Each deletion increases independence number by at most one. This gives the counterexample.

The basic independent-set bound only gives a log-count lower bound proportional to the independence number. Condition on all other blocks and apply the product obstruction to the remaining isolated pairs. In contrast, large cliques permit conditioning on the sum of first signs. The sum constraint uses unary and pair factors on first signs by penalizing the squared error and taking a limit. On such a section $`\sum_i x_i y_i=(\sum_i x_i)(\sum_i y_i)-\sum_{i\ne j}x_i y_j`$, so all required interactions are allowed. The [SYNTH Gaussian construction](i20-synth-gram.md) goes beyond clique partitions, including graphs of bounded clique number. The proof below uses the scarcity of common neighbors to address arbitrary Gibbs components.

## Two estimates used in the proof

All constants below can depend on the fixed table. The letter $n$ denotes a size parameter. Matrix dimensions and numbers of random coordinates are $`O(n)`$. Norms on vectors are Euclidean unless specified. Write $`\|\cdot\|_F`$ for the Frobenius norm.

### Conditioning and a matrix with bounded fourth moment

For a product of fixed finite bounded variables or blocks, conditioning on an event of probability $`e^{-o(n)}`$ costs $`o(n)`$ in relative entropy. Revealing a further discrete record of entropy $`o(n)`$ raises the average conditional relative entropy by at most that much. If some blocks are revealed entirely, the remaining divergence against their original product is at most the previous total on average by the chain rule. These statements also hold when the record is random, using mutual information.

Given a remaining divergence budget $D$ averaged over records, couple the conditional variables $X$ to a fresh original product $`X'`$ independent of the record. Reveal in order and maximally couple each conditional next block to its original law. Pinsker, the chain rule and Cauchy–Schwarz give

```math
 \mathbb E\|X-X'\|^2=O(\sqrt{nD}). \qquad (2)
```

Here and below the independent copy in this coupling has the original conditional-on-record marginal, meaning that its law given any record is the **unchanged product**.

Suppose $B$ is a fixed real matrix with singular values satisfying $`\sum_i \sigma_i^4=O(n)`$. With initial budget $`D=o(n)`$, one can reveal an additional $`o(n)`$-entropy record encoding a vector $b$, then couple as in (2) so that

```math
 \mathbb E\|BX-b-BX'\|^2=o(n), \qquad
 \mathbb E\|X-X'\|^2=o(n). \qquad (3)
```

To prove this, center at the original mean. Let $`r_T`$ count singular values above $T$. Choose $`T=2^j\to\infty`$ so slowly that

```math
 T^4 D/n=o(1),\qquad j T^4 r_T/n=o(1).
```

Indeed $`\sum_{j\ge1}2^{4j}r_{2^j}/n=O(1)`$ by a geometric series. Choose an upper cutoff $`J\to\infty`$ slowly enough for the first condition uniformly up to $J$. Among $`\lceil\sqrt J\rceil\le j\le J`$ the second quantity has vanishing minimum by divergence of the sum of $`1/j`$ on these intervals.

The image of the centered inputs under the part of $B$ above $T$ lies in an ellipsoid of semiaxes $`O(\sqrt n)\sigma_i`$. Use a covering net with Euclidean error $`\sqrt n/T`$. The log size is

```math
 O\left(\sum_{\sigma_i>T}\log(2+C T\sigma_i)\right)
 =O\left(r_T\log(2+C T\sqrt{n/r_T})\right)
 =o(n/T^4).
```

Use a singleton net of zero log cost when $`r_T=0`$. For the volume bound, disjoint half-radius balls about a maximal separated set fit inside an ellipsoid with axes twice the original axes plus the radius, by the triangle inequality after scaling. The second estimate uses concavity and $`\sum\sigma_i^2=O(n)`$. For the third, put $`u=T^4r_T/n`$, so $`u j\to0`$ and $`u\log(1/u)\to0`$. This choice of cutoff avoids losing a logarithm in (2).

Record the nearest center $b$ for the high part on the centered input. On the low part multiply (2) by $`T^2`$, with total divergence $`o(n/T^4)`$. The expected squared high part of the centered fresh product is $`O(\sum_{\sigma_i>T}\sigma_i^2)=O(n/T^2)`$ by bounded covariance. This proves (3). We will also use the volume bound alone for a matrix with $`\sum\sigma_i^2=O(n)`$. Its part above any $`T\to\infty`$ has a $`\sqrt n/T`$ net of log size $`o(n)`$ on an $`O(\sqrt n)`$ ball, since $`r_T=O(n/T^2)`$.

### Sparse fourth moments and row scaling

For a real matrix $B$ write $`K=BB^\mathsf T`$ and $`\ell_i(B)=[K(I+K)^{-1}]_{ii}`$. This quantity increases under positive semidefinite increases of $K$, by reversal of the order under inversion. If $`R_i`$ is the norm of row $i$, spectral Cauchy–Schwarz gives

```math
 R_i^4\le\ell_i(B)\big(R_i^2+(K^2)_{ii}\big). \qquad (4)
```

Indeed factor each eigenvalue $a$ as $`\sqrt{a/(1+a)}\sqrt{a+a^2}`$.

Group rows and columns by blocks of at most two indices. Suppose rows in different blocks share at most $`b_0`$ possible column indices, and column norms are at most one. With $`R=\max_i R_i`$,

```math
 (K^2)_{ii}\le 2 R_i^2 R^2+b_0 R_i^2. \qquad (5)
```

The same-block rows use ordinary Cauchy–Schwarz. For any other row bound its squared dot product by $`b_0`$ times the sum of squared entrywise products, then sum using column norms. With bounded row and column norms this gives $`\mathrm{tr}(K^2)=O(n)`$ by rescaling. With all $`\ell_i(B)\le\delta`$ and column norms at most one, applying (4) at a maximizing row gives $`R^2\le(1+b_0)\delta/(1-2\delta)`$ for $`\delta\lt1/2`$.

For any matrix $J$ and scale $`L\gt0`$, there exists a diagonal $D$ with $`0\lt d_i\le1`$ such that $`A=DJ/L`$ satisfies

```math
 \ell_i(A)\le\delta,\qquad d_i\lt1\ \Longrightarrow\ \ell_i(A)=\delta . \qquad (6)
```

Minimize $`\log\det(I+AA^\mathsf T)-2\delta\sum_i\log d_i`$ over this box. It diverges at a zero boundary. Its derivative in $`\log d_i`$ is $`2(\ell_i(A)-\delta)`$ by log determinant differentiation, proving (6).

## Bounded row norms suffice for an exponential obstruction

First assume the coefficients of all pair interactions have bounded row norms, with arbitrary unary terms. It suffices to rule out a sequence with affinity $`e^{-o(n)}`$. As in [the product proof](i20-mix-order.md#boundary-cancellation) use

```math
 A_0(z)=\mathbb E_P \exp(z(\log Q-\log P)),\qquad P=p^{\otimes n}.
```

Choose a compact real interval $I$ of positive length where $`2t a`$ stays a positive distance from $`\pi\mathbb Z`$, with $`a\ne0`$ the coefficient of $xy$ in $`\log p(x,y)`$. We show that $`\sup_{t\in I}|A_0(it)|`$ is exponentially small uniformly for the bounded row-norm class.

Otherwise choose $`t\in I`$ along a sequence where the modulus is $`e^{-o(n)}`$. Activate each block independently with probability $`4\min p`$, using the uniform pair on activation and a frozen residual otherwise. Keep the original phase. The binomial lower tail and triangle inequality give a conditional instance with $`\Omega(n)`$ active blocks and modulus $`e^{-o(n)}`$. On those blocks the phase has the form

```math
 f(x)g(y)\exp(it x^\mathsf T M y),
```

where $`x,y`$ are independent uniform sign vectors, $`|f|=|g|=1`$, and $M$ has diagonal $`-a`$ and bounded row and column norms. Distinct rows have at most three common possible columns, counting the two diagonal positions and one common neighbor. Thus (5) gives $`\sum \sigma_i(M)^4=O(n)`$.

Cauchy–Schwarz in $x$, doubling $y$ and averaging the independent signs $x$, bounds the squared modulus by

```math
 \mathbb E\prod_i|\cos(t(MZ)_i)|,\qquad Z=y-y'
```

for independent $`y,y'`$. Since $`|\cos v|\le\exp(-c_0\,\mathrm{dist}(v,\pi\mathbb Z)^2)`$ for some absolute $`c_0\gt0`$, the product expectation being at least $`e^{-o(n)}`$ gives an event of probability $`e^{-o(n)}`$ where the sum of the squared distances is $`o(n)`$. For example retain products at least half their expectation. Apply (3) on this event with input $Z$. By Lipschitz continuity and bounded $t$, the same sum has expectation $`o(n)`$ with $MZ$ replaced by $`MZ'+b`$, where $`Z'`$ has the fresh product law independently of $b$. But fixing all other entries, changing $`Z'_i`$ from zero to two changes the argument by $`-2ta`$, bounded away from $`\pi\mathbb Z`$. Both values have fixed positive probability, a contradiction.

For completeness a uniform boundary loss $`e^{-cn}`$ on $`I=[u,v]`$ implies an exponential midpoint loss. The modulus is at most one elsewhere in the closed strip by Hölder. Take a nonnegative continuous tent function $h$ supported in $I$ with maximum one, positive in the interior. Under $`w=\exp(\pi i z)`$ the strip maps to the upper half-plane. The Poisson integral of the boundary function $`h(-\log w/\pi)`$ on $`w\gt0`$, extended by zero on $`w\le0`$, gives a bounded harmonic function $H$ on the strip continuous up to its edges, with $`H(1/2)\gt0`$. Equivalently integrate the boundary function against $`\Im w/(\pi|w-s|^2)`$ in the real variable $s$. Positivity, harmonicity and boundary convergence follow from the positive unit-mass kernel, harmonic off the real axis and concentrating at the boundary point. Apply the subharmonic maximum principle to $`\log|A_0(z)|+cn H(z)+\eta\Re(z^2-1)`$ on long rectangles, then send $`\eta`$ to zero. This proves the bounded case including the uniformity needed below.

## Arbitrary strengths

Suppose (1) fails, giving a sequence with affinity $`e^{-o(n)}`$. Write the full sign vector as $x$ with $`N=2n`$ entries and

```math
 \log Q(x)=c_1+h^\mathsf T x+\tfrac12 x^\mathsf T Jx,
```

where $J$ is symmetric with zero entries within any one block. Rows in distinct blocks share at most two possible columns since two common neighbor blocks would give a four-cycle. Fix $`\delta=10^{-3}`$ and use (6) with scale $L$.

Clip each column of $A$ of norm above one to unit norm, giving $B$. Then $`BB^\mathsf T\preceq AA^\mathsf T`$, so (4)–(5) with $`b_0=2`$ give row norms squared below $`4\delta`$. Thus at most $`4\delta N`$ columns were clipped. Call the blocks containing such columns heavy, and put all their coordinates in $H$, so $`|H|\le8\delta N`$. Also $`W=AD=DJD/L`$ is symmetric and has leverage at most $`\delta`$. Its maximum row norm $R$ bounds the column norms too. Applying (5) after division by $R$ gives $`( (WW^\mathsf T)^2)_{ii}\le4R_i^2 R^2`$. Thus (4) gives $`R^2\le\delta/(1-4\delta)`$, with the zero case immediate. In particular $`\|W\|_F^2=O(n)`$.

For each fixed $L$, eventually more than $`N/4`$ entries have $`d_i\lt1`$. Otherwise freeze every block meeting such an entry or $H$, leaving a linear number of whole blocks. The remaining interaction matrix is a restriction of $`L B`$ and has bounded row norms. Conditional affinities are exponentially small uniformly over exterior values by the bounded case. The joint affinity is bounded by their supremum, by summing against the exterior geometric mean. This contradicts the assumed sequence. Thus we can let $`L\to\infty`$ sufficiently slowly with

```math
 T=\{i:d_i\lt1\}\setminus H,\qquad |T|\ge N/5 .
 \qquad (7)
```

### A necessary condition for high scores

There is a set $E$ of $P$ probability $`e^{-o(n)}`$ on which $`\log Q(x)\ge-Cn`$ for a fixed $C$. Indeed outside this set the affinity contribution is at most $`2^n e^{-Cn/2}`$, and inside it is at most $`\sqrt{P(E)}`$. Use $P$ conditioned on $E$ from here on. For $`v\in[-1,1]^N`$ the vector $`x+D(v-x)`$ belongs to the cube. The multi-affine extension of $`\log Q`$ is nonpositive there by averaging independent signs. Subtracting its value at $x$ and dividing by $L$ gives

```math
 g^\mathsf T(v-x)+\tfrac12 (v-x)^\mathsf T W(v-x)
 \le Cn/L,\qquad g=Dh/L+Ax .
```

Let $U$ be the positive semidefinite negative part of $W$, obtained by replacing each eigenvalue $w$ by $`\max(0,-w)`$. Replace $W$ by $`-U`$ in the inequality. Maximize the resulting concave left side over the cube at $`v_*`$ and put $`z=-U(v_*-x)`$. The first-order condition says $`v_*`$ maximizes $`(g+z)^\mathsf T v`$ on the cube. The optimal value of the concave expression is therefore

```math
 \sum_i\big(|g_i+z_i|-x_i(g_i+z_i)\big)
 +\tfrac12(v_*-x)^\mathsf T U(v_*-x)\le Cn/L . \qquad (8)
```

Both terms are nonnegative. The part of $z$ on eigenvalues at most $`\sqrt L`$ has squared norm at most $`2Cn/\sqrt L`$. For the other part use the final volume estimate after (3) with matrix $U$ and input norm at most $`2\sqrt N`$. Thus a record of $`o(n)`$ bits specifies $`z_0`$ with $`\|z-z_0\|^2=o(n)`$ uniformly. The sum of the first terms in (8) is still $`o(n)`$ after this substitution by Cauchy–Schwarz.

### Coupling away the other sites

Condition additionally on the heavy blocks. Their entropy need not be small, but the average relative entropy of the remaining blocks against their original product is still $`o(n)`$ by the chain rule, including the record for $`z_0`$. On the remaining columns $A$ agrees with $B$. Apply (3) with the matrix of these columns, whose fourth moment is $`O(n)`$ by (5). With $X$ denoting the conditioned sample and $`X'`$ a fresh product on the remaining blocks, put

```math
 F=Dh/L+A X+z_0,\qquad
 F'=Dh/L+A_{:,H}X_H+z_0+b+B_{:,H^c}X'.
```

The fresh product is independent of the heavy blocks and the records. We have $`\mathbb E\|F-F'\|^2=o(n)`$ and the expected number of discrepancies between $`X_{H^c}`$ and $`X'`$ is $`o(n)`$. Apply (8) with the loss clipped at one, which is bounded and $2$-Lipschitz in the field. It gives

```math
 \sum_{i\notin H}\mathbb E\min\{1,|F'_i|-X'_iF'_i\}=o(n).
```

For every such $i$, the field $`F'_i`$ is independent of the entire fresh block containing $i$, since the matrix has no within-block entry. Both signs of $`X'_i`$ have probabilities bounded below. Consequently $`\sum_{i\notin H}\mathbb E\min\{1,|F'_i|\}=o(n)`$, and the same holds for $F$ by the squared error estimate.

### The rank contradiction

Choose $`\xi\downarrow0`$ slowly so that deleting from $T$ the indices where $`|F_i|\gt\xi`$ costs $`o(n)`$ indices in expectation. Denote the retained set by $I$. Its entropy is $`o(n)`$ by subadditivity and concavity of binary entropy. Return to the original law $P$ conditioned on $E$ and reveal only $I$ and the record for $`z_0`$. In particular **do not reveal the heavy blocks**. By (2) there is a fresh full product $Y$ independent of these records with $`\mathbb E\|X-Y\|^2=o(n)`$.

Write $`A_I`$ for the indicated rows and $`R_I=(I_{\mathrm{id}}+A_I A_I^\mathsf T)^{-1/2}`$ with $`I_{\mathrm{id}}`$ denoting an identity matrix of the required dimension. Both $`R_I`$ and $`R_I A_I`$ have operator norm at most one. Since $`\|F_I\|^2\le N\xi^2`$, substitution gives

```math
 \mathbb E\|R_I((Dh/L+z_0)_I+A_I Y)\|^2=o(n).
```

But the covariance of a fresh block has smallest eigenvalue bounded below by a positive constant, by full support. Given the records, variance alone lower bounds this expectation by that constant times $`\|R_I A_I\|_F^2`$. Each retained row has leverage at least $`\delta`$ after deleting the other rows, since

```math
 \ell_i(A_I)=a_i(I_{\mathrm{id}}+A_I^\mathsf T A_I)^{-1}a_i^\mathsf T
 \ge a_i(I_{\mathrm{id}}+A^\mathsf T A)^{-1}a_i^\mathsf T=\delta
```

for row $`a_i`$ of $A$ indexed by $`i\in I`$, by (6) and (7). The sum of these leverages is $`\|R_I A_I\|_F^2`$, with expectation at least $`\delta(N/5-o(n))`$. This contradiction proves (1).

## Scope

All limits are along a hypothetical failing sequence with fixed $p$ and growing $n$. The result needs no bound on interaction strength or graph degree. It also holds if each pair of distinct vertices has at most a fixed $b$ common neighbors, with an exponent depending on $`b,p`$. Use $`b+2`$ for the overlap in the bounded case, $2b$ for $`b_0`$ in the other case and choose $`\delta=10^{-3}/(1+2b)`$. In (5) the symmetric bound becomes $`(2+2b)R_i^2 R^2`$ and the clipped row norm squared is at most $`(1+2b)\delta/(1-2\delta)`$, so the same deletion and rank argument works.

This gives no full graph characterization. Triangle-free graphs with unbounded numbers of common neighbors remain outside the theorem. The [universal representation bound of Montúfar, Theorem 16](https://arxiv.org/pdf/1008.0204) does not address a specified graph or give this fixed-error lower bound. No priority or class claim changes.

## Verification boundary

[GraphRows.fourth](i20-mix-graph.lean) proves (5) with general bounds on the squared row and column norms. It takes a supplied set of at most two exceptional rows, and a supplied support for the entrywise product with each other row. It calls `sparseDot` to charge the overlap of the two supports. Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with prebuilt imports and `lean --trust=0 -DwarningAsError=true` reported only `propext`, `Classical.choice` and `Quot.sound`. Replay with the absolute source path from the pinned Mathlib environment. The graph-to-support implication, spectral calculus, probability, interpolation and asymptotic arguments are handwritten.

The [numerical check](i20-mix-graph.py) uses `python3.13 -B` and NumPy 2.3.4. It checks (4)–(6), monotonicity after deleting rows and the scaled row bounds on 40 signed interaction matrices, then tests (8) against the exact maximum over 4,096 sign configurations in 320 trials. A separate 2,500-leaf star calculation tests clipping a heavy column with unsaturated leaf rows. The finite floating-point checks do not verify the asymptotic conclusion.
