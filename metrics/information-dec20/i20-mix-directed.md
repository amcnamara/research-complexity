# A direction on each block edge changes the label cost

MIX · i20-mix-directed · Hand argument with partial Lean and finite checks. Independent review pending.

Take $`P=p^{\otimes n}`$ with $p$ a fixed positive dependent law on a pair of signs $`(X,Y)`$. In each component allow arbitrary unary factors, every pair factor within the $X$ column, every pair factor within the $Y$ column, and a factor on $`X_i,Y_j`$ exactly when permitted by an arc $`i\to j`$ of a prescribed tournament. No $`X_i,Y_i`$ interaction is allowed. Parameters are arbitrary and unused factors may be one. A single label selects a normalized component before sampling all visible signs. Randomness is free and no other hidden variables are available. Use fixed global TV error $`\epsilon\lt1`$.

There are complete block graphs with one permitted cross direction per edge on which the minimum log count is $`\Theta(n)`$. Others have sublinear log count even at vanishing uniform relative error. Thus the graph of adjacent **blocks** loses a cost distinction when it forgets the physical edge directions. This does not contradict [the symmetric Gram criterion](i20-mix-gram-full.md), which permits all four physical cross edges on every block edge.

## Ordered arcs force a forward prediction

Take the transitive tournament $`i\to j`$ for $`i\lt j`$. In a positive component $Q$,

```math
 Q(X_i=1\mid X_{\lt i},Y^n)=q_i(X_{\lt i},Y_{\gt i}).
```

Indeed after fixing earlier $X$ and all $Y$, every factor involving any remaining $X$ ignores all $Y$ through $i$. Other factors cancel on normalization. This argument allows both same-column cliques. The lower bound uses only this conditional property.

Let $`r_y=p(X=1\mid Y=y)`$, $`\Delta=|r_+-r_-|\gt0`$, $`\rho=\min_{x,y}p(Y=y\mid X=x)\gt0`$, and

```math
 w=(1-\Delta^2/8)^{-1},\qquad b=1-\rho(1-w^{-2})\lt1.
```

At each step predict the sign $y$ with $`r_y`$ closest to $`q_i`$, breaking ties by a fixed rule. Let $E$ count incorrect predictions of $`Y_i`$. For a mistake, $`|q_i-r_{Y_i}|\ge\Delta/2`$. For two laws of TV distance $v$, their affinity is at most $`\sqrt{1-v^2}\le1-v^2/2`$ by Cauchy–Schwarz applied to sums and differences of square roots. Thus for fixed $`Y^n`$ and prior $X$, the conditional affinity of $`X_i`$ times $w$ on a mistake, or times one otherwise, is at most one.

Factor the two laws first over $`Y^n`$, then over successive $`X_i`$. For fixed $`Y^n`$ sum out $`X_n`$ first and repeat backward. Each last factor is bounded by the conditional calculation, leaving the prior prediction losses unchanged. Hence

```math
 \sum_{x,y}\sqrt{P(x,y)Q(x,y)}\,w^{E(x,y)}\le1 .
```

In the reverse direction fix all $X$. Under $P$, given later $Y$, each current $`Y_i`$ still has error probability at least $`\rho`$ against this predictor. Averaging $`w^{-2E}`$ over $`Y_1`$ first, then $`Y_2`$ and so on, gives $`\mathbb E_P w^{-2E}\le b^n`$. Two Cauchy–Schwarz inequalities yield

```math
 \mathcal A(P,Q)^4
 \le\left(\sum\sqrt{PQ}\,w^E\right)^2
      \left(\sum\sqrt{PQ}\,w^{-E}\right)^2
 \le b^n. \qquad (1)
```

Pass to zero factors or limits by continuity of the final affinity bound. For $M$ labels, overlap is at most affinity and mixture affinity is at most $`\sqrt M`$ times the largest component affinity. Thus $`M\ge(1-\epsilon)^2 b^{-n/2}`$. Conditioning on all $X$ gives the upper bound of $`2^n`$ labels. There is no loss of a factor in the exponent from estimating conditional errors on rare histories.

More generally any transitive subtournament of size $t$ gives the same lower bound with $t$ in place of $n$. Condition on the other pairs, use the conditional result and sum against the exterior geometric mean. No assumption about edges to the exterior is needed.

## Integer sections of a cyclic power

Set $`n=3^k`$. Order words of length $k$ on $`\{0,1,2\}`$ by the cyclic comparison at the first differing digit, with $`0\to1\to2\to0`$. This specifies one arc for every pair of distinct words. Put

```math
 A=\begin{pmatrix}1&-1&0\\0&1&-1\\-1&0&1\end{pmatrix},
 \quad U=\begin{pmatrix}1&-1\\0&1\\-1&0\end{pmatrix},
 \quad V=\begin{pmatrix}1&0\\0&1\\-1&-1\end{pmatrix}.
```

Then $`A=UV^\mathsf T`$ and

```math
 D=A^{\otimes k}=LR^\mathsf T,\qquad
 L=U^{\otimes k},\quad R=V^{\otimes k}.
```

The matrix $D$ has diagonal one. Every nonzero off-diagonal entry respects the tournament since in each differing digit its row points to its column. The $`2^k`$ columns of $L$ have entries in $`\{0,\pm1\}`$. Use the label $`t=L^\mathsf T X`$. There are at most $`(2n+1)^{2^k}`$ labels. On a section,

```math
 \sum_i x_i y_i=t^\mathsf T R^\mathsf T y
 -\sum_{i\ne j}D_{ij}x_i y_j. \qquad (2)
```

Expand $`\log p(x,y)=c+hx+gy+a xy`$ with $`a\ne0`$. Substitute (2), leaving only allowed terms. Impose the section by adding $`-T\|L^\mathsf T x-t\|^2`$ to the log score and taking $`T\to\infty`$. This uses only the $X$ clique and unary factors. For each attained $t$ the resulting limit is the target conditional on the label. Mixing with the target label probabilities gives exact equality in the closure. For positive components at each fixed $n$, take finite $T$ sufficiently large for any prescribed positive uniform relative error since the table is finite and the target positive.

The induced words on digits zero and one are transitive of size $`2^k`$. Thus at fixed positive TV allowance the minimum log count lies between $`\Omega(2^k)`$ and $`O(k2^k)`$. On arbitrary sizes take an induced subtournament of the next power of three, restrict the rows of the two rectangular factors, and keep the same upper estimate. No exact log factor is claimed.

### Positive Gaussian alternative

The [Gaussian envelope](i20-synth-gram.md#a-pointwise-finite-mixture) also applies with a rectangular shift. Use the $`2^k`$-dimensional observation of mean

```math
 \sqrt{|a|}\,(L^\mathsf T x+\mathrm{sgn}(a)R^\mathsf T y)
```

and identity noise covariance. The negative half squared norm cancels each forbidden own interaction and adds only allowed edges. Write $`m=2^k`$. The squared shift norm is at most $`4|a|n^2m`$. Against a centered proposal with covariance $`(1+n^3m)I`$, completing the square bounds the density ratio by

```math
 (1+n^3m)^{m/2}\exp(2|a|/n).
```

Thus its log is $`O(m\log n)`$. As in the [checked envelope](i20-check-gram.md), sample from the proposal and average the ratios. Their means are one for every visible word. Multiplicative Chernoff after scaling to the unit interval and a union bound over $`4^n`$ words need only the displayed upper bound times $`O(n^3)`$ draws for simultaneous relative error $`1/n`$. Normalize the resulting weights using the field marginal divided by the proposal density at each node. This gives a finite mixture with the same log count order and vanishing relative error. The continuous field is used to prove existence of the finite list.

## Rank and height

[Hamed and Lee, arXiv 1310.7321v1, Claims 6 and 8](https://arxiv.org/pdf/1310.7321v1) construct integer matrices of rank $r$ and size $`N=\binom{r+1}2`$ with diagonal one and no two opposite nonzero off-diagonal entries. Their signed binomial entries need not have small height. Rank alone does not control the alphabet of an integer report. The height issue can be avoided by fixing one such seed and tensoring. Complete its nonzero directions arbitrarily to a tournament, then compare lexicographically as above. Take $r$ independent columns of the seed for $`L_0`$ and express the whole seed as $`L_0 R_0^\mathsf T`$. If $B$ bounds the absolute entries of $`L_0`$, the $k$-fold report on $`N^k`$ vertices has at most $`(2N^k B^k+1)^{r^k}`$ possible values. Formula (2) applies without integrality of $`R_0`$. Since $`\log_N r\to1/2`$, for each fixed $`\gamma\gt0`$ this yields some tournaments with log count $`O_\gamma(n^{1/2+\gamma})`$, absorbing the logarithm by choosing a sufficiently large fixed seed. The three-cycle proof does not require this external input.

## Verification boundary

[DirectedMix.miss and DirectedMix.fourth](i20-mix-directed.lean) check the scalar mistake bound and the two Cauchy inequalities behind (1). Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and `lean --trust=0 -DwarningAsError=true` on prebuilt imports gives only `propext`, `Classical.choice` and `Quot.sound`. The conditional argument, asymptotic counts, tensor transfer and Gaussian discretization are handwritten.

Run `python3.13 -B metrics/information-dec20/i20-mix-directed.py` with NumPy 2.3.4. The [checks](i20-mix-directed.py) test 192 transitive cases in floating point with both same-column cliques and signed cross interactions. The integer tests verify the tensor factorization and arc directions through 729 vertices. They recover all matched sums for 64 and 262,144 word pairs at sizes three and nine, with seven and 205 distinct reports respectively. These checks do not prove the asymptotic results. No priority or class claim.
