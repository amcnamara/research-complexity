# Inner-product parity separates forward KL from total variation for binary RBMs

MIX · `j20-mix-ip-tv` · start `e7d35dc2d` · 20 December 2026. Hand proof with finite tests and partial Lean. Independent review and historical priority open.

## The conversion

On $`n\ge2`$ pairs of bits put $`T=\sum_{i=1}^n x_i y_i`$, $`s=(-1)^T`$, $`\delta=2^{-n}`$, and let $U$ be uniform. The target law is

```math
 \frac{P(x,y)}{U(x,y)}=\frac{2+s(x,y)}{2+\delta}.
```

Indeed $`\mathbb E_U s=\delta`$ by independence. The observation is the entire formula, with known $n$. Compare a generator emitting $`x_1,y_1,\ldots,x_n,y_n`$ to one binary restricted Boltzmann machine with visible word $`(x,y)`$ and $m$ hidden bits independent conditional on the visible word. The latter has log score

```math
 L(x,y)=u\cdot x+v\cdot y+\sum_{j=1}^m \sigma(a_j(x)+b_j(y)), \qquad \sigma(t)=\log(1+e^t),
```

where $`a_j,b_j`$ are affine. Its law $Q$ is proportional to $`e^L`$. Write $W$ for the largest absolute visible-to-hidden coefficient, zero if there are none. Count units and maximum coefficient separately. All laws use one normalization over the whole visible cube. No external mixture, learning requirement or design-time bound. Logarithms are natural, and TV is half the sum of absolute differences.

**Decision.** The proposed exponential hidden-unit obstruction at TV $`1/32`$ fails even with polynomially bounded weights. The generator below uses at most four persistent states with a free clock. The RBM gets both $`\mathop{\mathrm{TV}}(P,Q)\le\epsilon`$ and $`D(Q\Vert P)\le\epsilon`$ for $`0\lt\epsilon\le1/32`$ with

```math
 \log(m+1)=O\big(d\log(en/d)\big), \qquad d=\min\{n,\ 2\lceil\sqrt{(n/2)\log(12/\epsilon)}\rceil+2\}. \qquad (1)
```

The interactions are $`O(d)`$, hidden biases $`O(d^2)`$, visible biases zero. In particular fixed TV allows $`\exp(O(\sqrt n\log n))`$ hidden units even in the restricted class, hence also with unrestricted weights. This leaves polynomial versus superpolynomial width at fixed TV open.

In contrast, with **arbitrary biases**, all such machines satisfy

```math
 D(P\Vert Q)\ge I_P(X;Y)-2mnW\,2^{-n/2}, \qquad I_P(X;Y)\longrightarrow \tfrac34\log(3/2)+\tfrac14\log(1/2)\approx0.130812 . \qquad (2)
```

Here $`X,Y`$ are the two $n$-bit vectors, and $`I_P`$ denotes mutual information under $P$. Even lowering forward KL below that of the product of the two vector marginals by a fixed positive amount costs exponentially many units at polynomial $W$. Uniform visible bits already attain the limiting benchmark. An additional precision consequence is

```math
 \begin{aligned} &\text{There exist RBMs with polynomial coefficient bounds, }\log(m+1)=o(n), \quad\mathop{\mathrm{TV}}(P,Q)\le\epsilon_n\\[0pt]
 &\hspace{4em}\Longleftrightarrow\quad\log(1/\epsilon_n)=o(n) \quad(0\lt\epsilon_n\le1/32). \end{aligned}\qquad (3)
```

The necessity uses only polynomial $W$. This is an existence criterion, with no claim of a tight width for each error, or of a precision lower bound independent of $W$.

## Constant-state generation

Given the parity sign $z$ so far and $r$ ungenerated pairs, the mean terminal weight over uniform completions is $`h_r(z)=2+2^{-r}z`$. Draw the next pair $`(i,j)`$ with probability

```math
 \frac{h_{r-1}(z(-1)^{ij})}{4h_r(z)} .
```

The numerator sums over the four possibilities to $`4h_r(z)`$. Start at $`z=1`$ and use $`z(-1)^{ij}`$ for the next sign. The factors telescope to $P$. Emit the first bit by its marginal and keep only that bit and the old sign until the conditional second bit is emitted. Time-dependent transitions and fresh private randomness are free. This is an exact one-pass law with no rejection or stored suffix. The resource counts states, with no price assigned to specifying the known rational probabilities.

## Upper bound by local factors

Let $`R=\lceil\sqrt{(n/2)\log(12/\epsilon)}\rceil`$ and intersect the integer domain $`[0,n]`$ with $`[n/4-R,n/4+R]`$, obtaining integers $`a,\ldots,a+k`$ with $`k\le d`$. Since $T$ under $U$ is binomial with success probability $`1/4`$, Hoeffding gives exterior probability $`\tau\le\epsilon/6`$. To interpolate the odd indicator use

```math
 H(t)=\frac{1-(-1)^a\sum_{i=0}^k(-2)^i\binom{t-a}{i}}{2}.
```

Binomial expansion at each retained integer gives $`H(t)=t\bmod 2`$. Use log score $`G=-(\log3)H(T)^2`$. The square makes the argument one-sided. Outside the window an uncontrolled signed interpolation may put huge positive log mass on extremely rare words.

Let $`p_0=3^{-(T\bmod 2)}`$ and $`q_0=e^G`$. Their means under $U$ are $`A=(2+\delta)/3`$ and $B$. They agree in the window and both lie in $`(0,1]`$ everywhere, so $`\mathbb E_U|p_0-q_0|\le\tau`$, $`|A-B|\le\tau`$ and $`B\ge1/2`$. Upon normalizing, TV is at most $`\tau/A`$ by adding and subtracting $`q_0/A`$. For reverse KL we obtain

```math
 D(Q\Vert P)=\log(A/B)+\mathbb E_Q\log(q_0/p_0) \le 2\tau+2\tau\log3\le\epsilon,
```

using $Q$ exterior probability at most $`\tau/B`$. Both estimates concern the normalized law. The argument deliberately allows tiny positive masses on the exterior.

**Coefficient cost.** Put $`z_i=x_i y_i`$. By taking coefficients of $`u^i`$ in $`(1+u)^t(1+u)^{-a}`$ we obtain

```math
 \binom{t-a}{i}=\sum_{j=0}^i\binom{-a}{i-j}\binom tj , \qquad \binom Tj=\sum_{|S|=j}\prod_{\ell\in S} z_\ell .
```

For $`a=0`$ only $`j=i`$ contributes. Otherwise $`|\binom{-a}{r}|=\binom{a+r-1}{r}\le\binom{2n}{r}`$ for $`r\le k`$. Vandermonde bounds the sum of absolute coefficients of each shifted binomial by $`\binom{3n}i`$. The term from index $`i=0`$ together with the initial constant is $`a\bmod 2`$, and the remaining prefactors are integers. Thus $`H(T)`$ has an integer multilinear expansion of coefficient norm at most $`M=(k+1)2^k\binom{3n}k`$. Squaring and using $`z_i^2=z_i`$ costs at most $`M^2`$ in that norm. Every resulting monomial uses at most $4k$ visible bits.

**Actual hidden units.** Drop a constant and split each integer coefficient into copies of its sign. There are at most $`M^2`$ nonconstant copies. A copy requires the local log score $`g=\pm(\log3)\prod_{\ell\in S}z_\ell`$ up to an additive constant. Pad a two-bit scope to three by ignoring one additional bit of the visible word. For each scope of size $`h\ge3`$ its normalized local log table has sup norm at most $`h\log2+2\log3`$. The [finite three-cover construction](j20-mix-rbm.md) at `cfa6f8543`, [independently checked](j20-check-rbm.md) at `4239468a3`, realizes this table exactly with zero visible biases and at most $`2^h`$ hidden bits. It uses interactions $`O(h)`$ and hidden biases $`O(h^2)`$ by its explicit choice of scale. Set all unused interactions to zero. Putting the local hidden units into one layer sums their log scores, so arbitrary overlaps of scopes give exactly $G$ up to a constant. We have $`m\le M^2 2^{\max(3,4k)}`$, which gives (1) by the elementary binomial bound and monotonicity of $`t\log(en/t)`$ on $`0\lt t\le n`$.

## Why the forward direction costs exponentially more

Let $`R_0=P_XP_Y`$ be the product of the actual vector marginals. We first show for $`|f|,|g|\le1`$ on the separate halves that

```math
 |(\mathbb E_P-\mathbb E_{R_0}) f(X)g(Y)|\le 2\sqrt{\delta}.\qquad (4)
```

The matrix $`S=(s(x,y))`$ satisfies $`SS^\top=2^n I`$ by pairing opposite signs in distinct-row inner products. Thus $`|\mathbb E_U s f g|\le\sqrt{\delta}`$ by Cauchy–Schwarz. The row and column means of the sign are $`r(x)=\mathbf1_{\{x=0\}}`$ and $`c(y)=\mathbf1_{\{y=0\}}`$. The density difference relative to $U$ is

```math
 \frac{s-r-c+\delta}{2+\delta} -\frac{(r-\delta)(c-\delta)}{(2+\delta)^2}.
```

Testing gives at most $`(\sqrt\delta+3\delta)/2+\delta^2\le2\sqrt\delta`$ for $`n\ge2`$. This proves (4).

Write $`a_-,a_+`$ for the extreme values of a single $`a_j`$. The corresponding log factor equals

```math
 \sigma(a_-+b_j(y))+ \int_{a_-}^{a_+}\mathbf1_{\{a_j(x)\ge t\}}\,\sigma'(t+b_j(y))\,dt .
```

The first term depends only on $y$. In the integral both factors are bounded by one and the length is at most $nW$. Therefore $`|(\mathbb E_P-\mathbb E_{R_0})\log Q|\le2mnW\sqrt\delta`$. All normalization constants and visible fields cancel because the marginals match. Now

```math
 D(P\Vert Q)=I_P(X;Y)+D(R_0\Vert Q) -(\mathbb E_P-\mathbb E_{R_0})\log Q .
```

This proves the inequality in (2). Also $`I_P=D(P\Vert U)-D(R_0\Vert U)`$, and the second term tends to zero because each marginal density is bounded and tends in uniform probability to one. The first term has the stated limit by the two sign frequencies $`(1\pm\delta)/2`$ under $U$.

**Pointwise calibration.** Write $`\mathop{\mathrm{osc}}(L)=\max L-\min L`$. If $`s(x,y)(L(x,y)-\theta)\ge\gamma\gt0`$ everywhere, then

```math
 \gamma\le\delta\,\mathop{\mathrm{osc}}(L)+mnW\sqrt\delta .
```

Indeed $`|\mathbb E_U s(L(0,Y)-\theta)|\le\delta\,\mathop{\mathrm{osc}}(L)`$ since $`\theta`$ lies between the extreme scores. Subtract that anchor. The $x$-linear term integrates against $`r(x)`$ to zero. The integral above now has the difference of two threshold indicators on the left, still bounded by one in magnitude. Use the bound for $S$ directly. This argument also covers the reversed margin. The target has margin $`(\log3)/2`$ about the midpoint of its two log probabilities. It permits a constant output shift, so there is no assumption about the partition function.

**Charging rare probabilities.** If $`\mathop{\mathrm{TV}}(P,Q)\le1/32`$, each bit value has $Q$ probability above $`1/10`$ because the target density is at least $`1/(2+\delta)`$. Consequently every visible bias has magnitude at most $`mW+\log9`$. Otherwise the full conditional log odds of that bit have a fixed sign and magnitude above $`\log9`$ for all other bits, since softplus is 1-Lipschitz. That would force one marginal below $`1/10`$. It follows that

```math
 \mathop{\mathrm{osc}}(L)\le 2n(2mW+\log9), \qquad \max\log(P/Q)\le \log3+\mathop{\mathrm{osc}}(L).
```

The latter uses $`\min Q\ge 2^{-2n}e^{-\mathop{\mathrm{osc}}(L)}`$. For $`p\ge q\gt0`$ and $`\log(p/q)\le B_0`$, the inequality $`q\log(p/q)\le p-q`$ gives $`p\log(p/q)\le (p-q)(1+B_0)`$. Sum only over positive differences to obtain

```math
 I_P(X;Y)\le 2mnW\,2^{-n/2} +\mathop{\mathrm{TV}}(P,Q)\big(1+\log3+2n(2mW+\log9)\big).\qquad (5)
```

If $`\log(1/\epsilon_n)`$ is at least a positive multiple of $n$ along a subsequence, polynomial $W$ forces $m$ at least exponential there. Conversely if $`\log(1/\epsilon_n)=o(n)`$ then $`d=o(n)`$, and (1) gives the other implication of (3). At fixed TV the last term in (5) need not be small. The square in the construction exploits precisely this freedom. Even with $`D(Q\Vert P)`$ tending to zero, the subexponential constructions at polynomial weights have $`\liminf D(P\Vert Q)\ge0.1308`$.

## External comparison and verification limits

[Martens, Chattopadhyay, Pitassi and Zemel, NeurIPS 2013, Theorems 9–10](https://proceedings.neurips.cc/paper/2013/file/7bb060764a818184ebb1cc0d43d382aa-Paper.pdf#page=8) concern representations of the Boolean inner product with a common margin on **all** words. The PDF title is *On the Representational Efficiency of Restricted Boltzmann Machines*. The proceedings label uses *Expressive Power*. Their [network and margin definitions](https://proceedings.neurips.cc/paper/2013/file/7bb060764a818184ebb1cc0d43d382aa-Paper.pdf#page=3) have an adjustable output constant, positive softplus sum and no direct visible term. For total input length $`N=2n`$, Theorem 9 assumes absolute weight bounds. Theorem 10 uses one-sided upper bounds and gives an exponent approaching $`N/4`$ at polynomial bounds and inverse-polynomial margin. Their Boolean one is odd, whereas our high density is even. Pinning a single pair to $`(1,1)`$ reverses the orientation on the remaining pairs for a pointwise claim. The direct calibration above works in either orientation, with a two-sided bound on interactions, and includes visible fields. No pointwise conclusion is inferred from small TV.

[Reinhart and De les Coves, Eq. (D.1)](https://arxiv.org/pdf/2610.39731v1#page=56) use this very target for numerical learning at the corresponding choice $`\beta=(\log3)/2`$, and give rejection sampling. Their [Corollary 33](https://arxiv.org/pdf/2610.39731v1#page=29) concerns efficient simulation at small weights. The upper bound here allows superpolynomial width and charges whole-law error after normalization. It yields no efficient training guarantee. [Alman and Williams, Lemmas 3.1–3.2](https://arxiv.org/pdf/1611.05558v2#page=7) already interpolate integer tables of consecutive Hamming weights and substitute the paired products. We use that elementary operation with explicit coefficient costs. Additional steps are the one-sided square, normalization of two error criteria, the finite RBM realization, and the converse distinguishing forward KL.

**Status.** The checkpoint predicted subexponential TV width after exposure to the interpolation suggestion and `cfa6f8543`. The failure test was excess normalized tail mass or exponentially costly coefficients. The resource is closed under products of positive local factors up to global normalization. Normalization and directed likelihood costs determine which compositions preserve small errors. I searched the project archive, screened both OpenAlex citation lists for the 2013 title variants and checked web results on inner-product approximation, the later simulation theorem and the interpolation operation. No matching TV and KL decision surfaced. Historical priority remains open. Independent verification of this ticket should test both KL orientations and the centered-product cancellation. Reopen on a source match or failure of a bound. The result neither asserts a polynomial construction at fixed TV nor a lower bound uniform over arbitrary interaction sizes.

* [Python](j20-mix-ip-tv.py) checks 1,139 integer windows, 7,422 expanded square evaluations, 21,844 exact generator probabilities and 180 finite softplus comparisons. Five normalized numerical profiles include three where the unsquared interpolant alone would give a word unnormalized weight exceeding $`3^{2n}`$. These calculations test the algebra on small instances. They do not estimate minimal width.
* [Lean](j20-mix-ip-tv.lean) checks the finite normalization inequality, the scalar positive log-ratio bound and the marginal centering identity. Pinned `--trust=0` reports only `propext`, `Classical.choice` and `Quot.sound`. Other steps, including interpolation, composition, the integral and asymptotics, remain hand proofs.
