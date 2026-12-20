# A quadratic summary cannot absorb a strong residual of linear top energy

DEPEND · Family 442 · j20-depend-quadratic · 20 December 2026 · start `2edb66433`. After [affine summaries](j20-depend-tilt.md) `240770bfc`, [the energy threshold](j20-depend-energy.md) `0b3f4b620` and [the product comparison](../information-dec20/i20-mix-order.md) `94e8cc516`. Author proof by a separate phase argument. Independent review and priority open. No class obligation changes.

## Statement

Fix $`d\ge3`$ and positive constants $`\alpha,b,C,C_1,a_0`$. On $n$ visible bits let $P$ be positive and

```math
\log P(x)=B(x)+g(Y(x)),\qquad \deg B\le d,\qquad \deg Y_j\le d-1. \qquad (1)
```

All degrees refer to multilinear polynomials on zero-one bits. The vector of real summaries may have any finite length and arbitrary interactions across blocks. The potential $g$ is arbitrary. Write $`T_A`$ for the coefficient of $B$ on the bit set $A$. Assume

```math
\sum_\ell\mathbb E_P|\partial_\ell\log P|\le Cn,\qquad \sum_{|A|=d}T_A^2\le C_1n,\qquad |T_{B_i}|\ge b\quad(1\le i\le r),\qquad r\ge\alpha n , \qquad (2)
```

where $`B_i`$ are disjoint sets of size $d$. Only the **actual** singleton log odds under the tilted law are bounded in mean. For any mixture $Q$ of $K$ visible laws of log degree at most $`d-1`$,

```math
1-\mathrm{TV}(P,Q)\ge a_0\quad\Longrightarrow\quad \log K+H_P(Y)=\Omega_{d,\alpha,b,C,C_1,a_0}(n). \qquad (3)
```

The component label is the only hidden variable of the competitor. Edges, strengths, sampling randomness, precision and computation are unrestricted. Limits of positive components are allowed by approximation with slack in $`a_0`$. Entropy is in nats. In particular a single polynomial-range quadratic summary, including a dense cut of arbitrary rank, costs at most $`O(\log n)`$ in (3). At fixed even $`d\ge4`$ this proves the requested exponential lower bound.

The change from the affine proof is essential. A quadratic summary can change by a different amount on every exterior, so its value is insufficient to update it after an overwrite. Instead we restrict to a conditional distribution on one fiber and test characteristic functions. The main lemma handles interaction errors of small squared norm even if they are large on rare words.

## A robust bound for product phases

Take $N$ blocks, with $d$ independent uniform binary strings $`x^1,\ldots,x^d`$ of length $N$ giving the colors. Write $`h=d-1`$. Consider a real phase argument

```math
F(x)=L(x)+\sum_{i=1}^N a_i\prod_{j=1}^d x_i^j +\sum_{i_1,\ldots,i_d} E_{i_1\ldots i_d}\prod_{j=1}^d x_{i_j}^j .
```

Here $L$ is a sum of functions each omitting at least one entire color. Require $`\sum E_{i_1\ldots i_d}^2=o(N)`$ and $`|e^{\mathrm i a_i}-1|^2\ge\eta\gt 0`$ on at least $`\gamma N`$ indices for a fixed $`\gamma\gt 0`$. Then

```math
\left|\mathbb E\exp(\mathrm i F(x))\right|\le \exp(-\Omega(N)). \qquad (4)
```

The bound is uniform over $L$ and coefficients obeying the stated tolerances. We prove it by excluding any sequence with modulus at least $`\exp(-o(N))`$.

### A rare event of phase alignment

Apply Cauchy–Schwarz to the first $h$ color strings in turn. At each step, average the selected string on the inside and use Cauchy–Schwarz over all other strings. Squaring the inner absolute value introduces two independent copies of the selected string and differences the argument. Terms missing any selected color disappear. The remaining terms of $L$ omit the last string. Integrate that string and use the triangle inequality. With independent $`\xi_i^j`$ of law $`(1/4,1/2,1/4)`$ on $`(-1,0,1)`$ from the bit differences, put

```math
\chi_i(\xi)=\prod_{j=1}^h \xi_i^j,\qquad R_i(\xi)=\sum_{i_1,\ldots,i_h}E_{i_1\ldots i_h i}\prod_{j=1}^h \xi_{i_j}^j,\qquad \theta_i(\xi)=a_i\chi_i(\xi)+R_i(\xi).
```

Writing $`\lambda(t)=|e^{\mathrm i t}-1|^2=2-2\cos t`$, the result is

```math
|\mathbb E e^{\mathrm i F}|^{2^h} \le\mathbb E_\xi\prod_i|\cos(\theta_i(\xi)/2)| \le\mathbb E_\xi \exp\left(-\tfrac18\sum_i\lambda(\theta_i(\xi))\right). \qquad (5)
```

Indeed the squared cosine equals $`1-\lambda/4`$. If (4) fails along the indicated sequence, there is an event of probability $`\exp(-o(N))`$ on which $`\sum_i\lambda(\theta_i)=o(N)`$ uniformly. For example if the last expectation is at least $`e^{-s_N}`$ with $`s_N=o(N)`$, take cutoff $`8(s_N+\log2)`$.

### Correct a sparse set of differences

Couple an independent-coordinate array $`\xi`$ of the original difference law to $`\xi'`$ of that law conditioned on the event. Their expected Hamming distance is $`o(N)`$. Indeed expose entries sequentially, using a maximal coupling of the next conditional distribution to the original one-site marginal. Pinsker and Cauchy–Schwarz bound the expected distance by the square root of $`hN/2`$ times the square root of the log inverse event probability, by the chain rule. This is the product coupling used in [the VALUE comparison](../information-dec20/i20-value-payoff.md).

Under the original marginal alone, distinct monomials are orthogonal and

```math
\mathbb E\sum_i R_i(\xi)^2=2^{-h}\sum E_{i_1\ldots i_d}^2=o(N).
```

With probability tending to one, both this sum and the number of changes are $`o(N)`$, with deterministic tolerances chosen by Markov. On those pairs put $`z=\xi'-\xi`$. For each **fixed** correction define

```math
P_i^z(\xi)=R_i(\xi+z)-R_i(\xi),\qquad D_i^z(\xi)=a_i\chi_i(\xi)+P_i^z(\xi). \qquad (6)
```

The polynomial $`P_i^z`$ has total degree at most $`h-1`$ since the top terms cancel. At every index with no change in its $h$ entries, $`D_i^z(\xi)=\theta_i(\xi')-R_i(\xi)`$. The bound $`\lambda(t-u)\le2\lambda(t)+2u^2`$ follows by the triangle inequality on the unit circle. Charge at most four to any other index. Thus on those pairs

```math
\sum_i\lambda(D_i^z(\xi))=o(N). \qquad (7)
```

The possible corrections in $`\{-2,-1,0,1,2\}^{hN}`$ supported on $`o(N)`$ entries number $`\exp(o(N))`$ by the binomial bound. No independence of the actual correction and input is assumed. We will exclude (7) under the original product law by a union bound.

### A second phase test

Let $`Z_i`$ independently take values $`-1,0,1`$ with probabilities $`1/8,3/4,1/8`$. Their characteristic function is

```math
w(t)=1-\lambda(t)/8,\qquad 1\ge w(t)\ge \exp(-\lambda(t)/4)
```

since $`0\le\lambda/8\le1/2`$. For fixed $z$,

```math
\mathbb E_\xi\prod_i w(D_i^z(\xi)) =\mathbb E_{\xi,Z}\exp\left(\mathrm i\sum_i Z_i D_i^z(\xi)\right). \qquad (8)
```

Repeat Cauchy–Schwarz on the $h$ independent strings of $`\xi`$. Every monomial of $`P_i^z`$ omits at least one of them. Integrating the auxiliary variables last shows the $`2^h`$-th power of (8) is at most

```math
\prod_i\mathbb E w\left(a_i\prod_{j=1}^h(\xi_i^{j,0}-\xi_i^{j,1})\right) \le (1-2^{-h}\eta/8)^{\gamma N}. \qquad (9)
```

The paired entries in this display are independent copies of the three-valued differences. One pair has absolute difference one with probability $`1/2`$. When that happens in all $h$ colors, the resulting sign is immaterial since $w$ is even. Off this event the bound one suffices. Thus (8) is exponentially small uniformly in the correction. On (7) its integrand on the left is at least $`\exp(-o(N))`$. Markov and the union bound contradict the coupled success probability. This proves (4).

In particular this proof never bounds the amount of error under a tilted law using its mean square under a uniform word. Rare alignments can make such a step invalid. The sparse correction keeps that mean square on the original word and makes the resulting change lower order.

## One high entropy fiber

Suppose (3) fails along a sequence with $`\log K+H_P(Y)=o(n)`$. Discard matched blocks with $`|T_{B_i}|`$ above a sufficiently large fixed bound to retain at least half by (2). Now use the [energy section selection](j20-depend-energy.md#keep-little-energy-on-the-section) and the [summary entropy selection](j20-depend-tilt.md#apply-to-the-polynomial-part-only). We recall the details to make clear why no update rule for $Y$ enters.

1. Pin outside the matching and all but a uniform subset of $m$ blocks within it. Choose $`m=o(n)`$ dominating $`1+\log K+H_P(Y)`$ by a diverging factor. The harmonic entropy identity in [the odd proof](j20-depend-odd.md#a-high-entropy-section) permits such an $m$ with expected conditional total correlation $`o(m)`$. Any crossing coefficient that remains at top order needs two specific free blocks, so expected remaining crossing energy is $`O(n(m/n)^2)=o(m)`$.
2. Take pins according to the normalized common mass $`\min(P,Q)/(1-\mathrm{TV}(P,Q))`$. Domination increases expected costs by at most $`1/a_0`$. In particular the expected conditional entropy of $Y$ under the true sections is $`o(m)`$. The common conditional law has mean divergence $`o(m)`$ from the product of true free block marginals by splitting the target into its common and remaining parts at a binary entropy cost. Its mean divergence from the conditioned rival is at most $`\log(1/a_0)`$. Select all these bounds together with summed expected actual absolute free logits $`O(m)`$ by Markov.
3. A fixed fraction of free letters have bounded expected summed absolute logits, hence a fixed marginal floor by successively conditioning bits. Indeed if an earlier pattern has probability at least $p$ and the next expected absolute logit is at most $`C'`$, then either extension has probability at least $`p/(2(1+\exp(2C'/p)))`$. The two common divergences bound minus twice log affinity of the product marginals with the rival by $`o(m)`$. The [product bound](../information-dec20/i20-mix-order.md#product-lemma), [checked independently](../information-dec20/i20-check-order.md), therefore gives a fixed positive fraction with the floor and alternating marginal log contrast uniformly $`o(1)`$. Conditioned competitors retain degree below $d$, and mixing costs at most $`\log K`$ on that scale.
4. Activate a uniform part within these letters. For marginal $`u_i`$ with common floor $s$, activate a letter $t$ with probability $`s/u_i(t)`$ independently given the word. Keep $`N=\Theta(m)`$ active letters with a sufficiently small fixed fraction. This succeeds with probability tending to one by exponentially small failure under the product reference and true conditional divergence $`o(m)`$ from it. Condition on success, the mask and all unused letters. Under the product reference the remaining law $U$ is uniform. The expected true deficit from $U$ is $`o(N)`$ by the chain rule, and the conditional summary entropy is still $`o(N)`$ in mean. The polynomial part of the true log density is restricted and corrected by subtracting $`\sum_i\log u_i(X_i)`$. This changes internal top coefficients by $`o(1)`$ and does not increase crossing energy.
5. Finally condition also on $Y$. This adds at most its conditional entropy to the expected deficit. Choose a supported section and value $y$ where the resulting law $R$ satisfies $`D(R\Vert U)=o(N)`$. There is no requirement that this particular value have substantial probability.

Thus on the free bits $R$ is proportional to $`\mathbf1_{\{Y=y\}}e^B`$ with the restricted summary and corrected polynomial, reusing the notation of (1). Its internal top coefficients have magnitudes between fixed constants $`b/2`$ and $`B_0`$. The sum of squared crossing coefficients at degree $d$ is $`o(N)`$. Neither positivity on the rest of the cube nor any bound on conditional odds after fixing $Y$ is needed.

## Remove the fiber without changing the top terms

Define the entire comparison function

```math
A(z)=\sum_{x:R(x)\gt 0} U(x)^{1-z}R(x)^z .
```

On the strip $`0\le\Re z\le1`$ its modulus is at most one by Hölder. At $`z=\mathrm i t`$ its modulus is that of the uniform average of $`\mathbf1_{\{Y=y\}}\exp(\mathrm i t B)`$. On a finite space the indicator is a limit of averages of $`\exp(\mathrm i\langle v,Y-y\rangle)`$ for $v$ uniform on growing real boxes. Each nonzero difference has at least one coordinate with a sinc factor tending to zero. There is no loss from the number or spacing of the summary values.

Color the matched blocks by their $d$ positions. Every monomial of degree below $d$ misses a whole color. In particular all the added summary phases disappear in the first color comparison, whatever their coefficients. At degree $d$, the terms using all colors are the internal diagonal plus a crossing error as in (4). For $`t\in[\pi/(4B_0),\pi/(2B_0)]`$ all the scaled diagonal coefficients stay uniformly away from resonance, and the scaled squared error is still $`o(N)`$. Therefore $`|A(\mathrm i t)|\le e^{-cN}`$ for some fixed $`c\gt 0`$ throughout this interval eventually, by (4) uniformly before averaging and taking the limit. Uniformity follows also by contradiction on a sequence of frequencies.

For completeness map the open unit disk to the strip by

```math
z(\zeta)=\frac1{\pi\mathrm i}\log\left(\mathrm i\frac{1+\zeta}{1-\zeta}\right)
```

using argument between zero and $`\pi`$. The center maps to $`1/2`$ and a fixed positive length boundary arc maps to the indicated interval on the left. The submean inequality for $`\log|A(z(\zeta))|`$ on circles about zero gives $`\log|A(1/2)|\le-c'N`$ for fixed $`c'\gt 0`$. Indeed let the radii increase to one and apply Fatou to the nonnegative negative log modulus, using boundary continuity on that arc. But Jensen under $R$ gives

```math
\log A(1/2)\ge -D(R\Vert U)/2=-o(N).
```

This contradiction proves (3).

## Scope and controls

* The [induced matching](j20-mix-level.md) and [real cut rank](j20-mix-minor.md) results at `a0babd4f1` and `05abac230` concern approximation of laws supported on a level by **quadratic** rivals. Here the summary can be quadratic and the rival can itself include that quadratic. The obstruction comes from the separate higher-order residual. No rank hypothesis or concentration under independent signs is imposed on the summary.
* A complementary reduction suggested by the supervisor applies to small disjoint rank. For $`Y=c+h^\top x+x^\top W x/2`$ with symmetric zero-diagonal $W$, take a largest nonsingular disjoint minor $`W_{IJ}`$ of size $m$ and remaining coordinates $D$. Bordering it shows $`W_{DD}-W_{DJ}W_{IJ}^{-1}W_{ID}`$ is diagonal. Record the $`2m`$ pivot bits, the $`2m`$ linear pivot row sums on $D$ and the field on $D$ adjusted by half that diagonal. The quadratic is determined by this affine record. If $Y$ takes $L$ values, each row sum has at most $`L^2`$ values by toggling that pivot with other pivots zero. Given row sums the adjusted field is determined by $Y$ at zero pivots. Hence at most $`2^{2m}L^{4m+1}`$ records suffice. This can invoke the affine theorem when $`m=o(n/\log n)`$ and $L$ is polynomial. The present proof covers large disjoint minors too, for example $`Y=x^\top W y`$ on two groups with $W$ a square sign Hadamard matrix and polynomially many possible integer values.
* [Kwan and Sauermann, Theorem 1.1](https://arxiv.org/pdf/1909.02089#page=3) gives low-rank approximation in coefficient absolute sum from sufficiently high point concentration of a bounded-coefficient quadratic under independent fair signs. Neither its input law nor its output error guarantee is a level representation on the tilted law. We use the independent array only inside (4).
* Allowing degree $d$ in the summary fails by taking the sum of disjoint full monomials and cancelling it by the tilt, as in [the affine control](j20-depend-tilt.md#limits-and-tests). An injective single linear measurement can do the same with linear entropy under the resulting uniform law. A constant summary retains the [sharpness examples for the energy scale](j20-depend-energy.md#sharpness-against-distributed-collective-weights).
* [Lean](j20-depend-quadratic.lean) checks the half-angle identity, the perturbation inequality and the auxiliary characteristic bounds under Lean 4.19.0 at trust zero with standard axioms. [Exact checks](j20-depend-quadratic.py) cover 729 difference arrays, 25 corrections, 500 mixed differences, four projected levels and four first-stage phase bounds using fourth roots of unity, plus a rare coherent error control. Coupling, repeated Cauchy–Schwarz, section selection and strip transfer are handwritten. Reopen if any of these transfers fail.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-quadratic.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-quadratic.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
