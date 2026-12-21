# Independent check of signed quartic product addresses

CHECK · `j20-check-quartic-address` · 21 December 2026 UTC · start `5b16bbe49`. I confirm (1) of [DEPEND](j20-depend-quartic-address.md) at `cd862268d`. I knew the board synopsis and earlier cubic and Gaussian profile tests. Before reading I flagged leakage from complex continuation at growing degree, loss of relative accuracy in the real cutoff, and rare high fields chosen from the disorder. I use a moment recursion, stopped diffusion and an affinity bound to test those points independently.

Let $U$ be uniform on $n$ signs, $`F(x)=n^{-3/2}\sum_{|e|=4}G_e\prod_{i\in e}x_i`$ with independent standard real normal coefficients on unordered sets of distinct sites, and $`P/U=e^{\beta F}/Z`$ with $`\beta=n^{-1/8}`$. With probability tending to one, the least fixed address for whole-word TV at most $`1/8`$ using product components has $`\Theta(n^{15/16})`$ bits. Both sides know the disorder before building the list. Private randomness, computation and storage are free, and only the index is communicated. The upper bound also holds when arbitrary visible quadratic components are permitted.

## Imaginary displacement without a tail approximation

Use the moving radii $`R_s^2=(25-s)n`$ of parent (4)–(5). For $`0\le u\le s\le1`$, put $`a=s-u`$, and write $`z=x+\mathrm i b`$ with $`\|z\|\le R_s`$. Let $`V=b+\sqrt a\,g`$ for a standard real Gaussian vector. Set $`X=\|x\|^2+\|V\|^2`$, so $`m=\mathbb E X=\|z\|^2+an\le R_u^2`$. For integer $`j\ge2`$, Gaussian integration by parts applied to $`V_iX^{j-1}`$ and $`b_i X^{j-1}`$ gives

```math
\mathbb E X^j=m\,\mathbb E X^{j-1}+2a(j-1)\mathbb E[(\|V\|^2+b^\top V)X^{j-2}]\le (m+4a(j-1))\mathbb E X^{j-1}.
```

Indeed twice the expression in parentheses is at most $`3X+\|b\|^2`$, and $`\|b\|^2\mathbb E X^{j-2}\le m\mathbb E X^{j-2}\le\mathbb E X^{j-1}`$ by monotone covariance. This includes zero displacement. Iterating and using Cauchy gives

```math
\mathbb E(X/R_u^2)^{d/2}\le \left(\prod_{j=1}^d(1+4a(j-1)/R_u^2)\right)^{1/2}\le e^{a d(d-1)/R_u^2}.
```

For a polynomial of degree at most $d$, the supremum outside a complex ball grows at most by the power $d$ of the radius ratio, by reversing the one-variable restriction on each complex ray. The expected multiplier is therefore at most one plus the displayed bound, at most three for $`d=O(\log n)`$. The identity of the imaginary average with $`L_a=\exp(-a\Delta/2)`$ follows from finite Taylor expansion and Gaussian even moments. In particular the estimate applies at boundary points with fully imaginary $z$ without a loss exponential in degree.

## Backward logarithm and a stopped cutoff

Take any fixed degree $`p\ge2`$ satisfying the uniform bound (2) of the parent. Directional Cauchy on circles of radius $`R_s/d`$ and the same radial estimate bound the complex gradient norm by $`e d\|B\|_s/R_s`$, where $`\|B\|_s`$ is the ball supremum. The supremum over unit complex directions attains the norm using the conjugate gradient. The polynomial dot product in the equation remains bilinear.

For the finite recursion (6), degree at order $k$ is at most $`(p-2)k+2\le pk`$, since two derivatives are paid on combining two terms and the heat polynomial does not increase degree. For $`k\le N=\lceil\log n\rceil`$ write $`\|B_{k,s}\|_s\le n a_k s^{k-1}`$. At order one take $`a_1=3A`$. At higher orders, applying the gradient estimate to each factor at time $u$, the imaginary estimate before integration, and then integrating $`u^{k-2}`$, allows

```math
a_k=\frac{3 e^2p^2}{48(k-1)}\sum_{i+j=k} i a_i j a_j .
```

Multiplying by $k$ costs a factor $`k/(k-1)\le2`$ after removing the denominator. The Catalan recursion thus gives $`k a_k\le B_0^k`$ for fixed $`B_0`$. Choose $`q=\lambda B_0\le e^{-6}`$ positive. For $`H_s=\sum_{k=1}^N\lambda^k B_{k,s}`$ this yields $`|H_s|\le n/100`$. Since $`\partial_s L_s=-\Delta L_s/2`$, the upper endpoint of each integral cancels the quadratic gradient terms in its degree. On the real ball of radius $`4\sqrt n`$,

```math
E_s=\partial_s H_s+\tfrac12\Delta H_s+\tfrac12\|\nabla H_s\|^2,\qquad |E_s|\le C_p n\sum_{k\gt N}k q^k=:\epsilon_n=o(1).
```

For $`\|y\|\le\sqrt n`$ let $`Y_s=y+W_s`$ with standard Brownian motion, stopped at time $\tau$ equal to first hit of radius $`3\sqrt n`$ or time one, whichever is earlier. Itô's formula shows

```math
\mathbb E\exp\left(H_\tau(Y_\tau)-\int_0^\tau E_s(Y_s)\,ds\right)=e^{\lambda F(y)}.
```

All coefficients are bounded on the stopped domain for each fixed $n$, so the stochastic integral has zero expectation. Removing the compensator costs a relative factor between $`e^{-\epsilon_n}`$ and $`e^{\epsilon_n}`$. The terminal value $`\chi(Y_1)e^{H_1(Y_1)}`$ of the original smooth cutoff differs from the uncompensated stopped value only on paths hitting the boundary. Both values are bounded by $`e^{n/100}`$, even with reentry. Applying the maximal inequality to the nonnegative submartingale $`e^{\|W_s\|^2/4}`$ gives hit probability at most $`2^{n/2}e^{-n}`$. Dividing this absolute error by the initial value, at least $`e^{-n/100}`$, still leaves exponentially small error. This verifies (3) uniformly, also for the hard cutoff at radius $`3\sqrt n`$. It never integrates an uncut exponential polynomial over the full space.

## From auxiliary density to a list

Set $`t=(\beta/\lambda)^{1/p}`$, eventually at most one. Homogeneity gives $`\lambda F(tx)=\beta F(x)`$. The law proportional to $`U(x)\chi(z)e^{H_1(z)}e^{-\|z-tx\|^2/2}`$ has word density before normalization within relative $o(1)$ of the desired weight after removing the Gaussian constant. Dividing by its mean changes TV by $o(1)$ since the mean ratio is bounded by the same relative extremes. The conditional word has means $`\tanh(tz_i)`$ independently by expansion of the square. Its density against $U$ has squared norm at most $`\prod_i(1+t^2 z_i^2)\le e^{16nt^2}`$. For iid auxiliary draws from the **tilted marginal**, the expected squared norm of the empirical density error is at most $`e^{16nt^2}/M`$ by independence. Thus $`M=\lceil256e^{16nt^2}\rceil`$ gives a fixed list within $`1/32`$ TV of the lifted word law by Cauchy and averaging. The encoder uses a uniform index, and the decoder needs no auxiliary sample from the encoder. For quartics $`nt^2=\lambda^{-1/2} n^{15/16}`$.

## Testing arbitrary product lists chosen after seeing the disorder

The following high-probability events concern the disorder alone. The symmetric multilinear tensor of $F$ satisfies $`\|T\|_{\rm inj}\le K/n`$ for a fixed $K$. For each fixed tuple of real unit vectors, group the 24 permutations of each edge, then use Cauchy to bound the variance by $`1/(24n^3)`$. On four $`1/8`$ nets of size at most $`17^n`$ each, Gaussian tails absorb their product at threshold $`K/(2n)`$ for large $K$. Replacing arguments telescopically costs at most half the norm. Expanding complex inputs into real and imaginary parts gives the required complex bound (2) with $`A=16\cdot5^4 K`$.

For $`w=n^{-3}\binom n4`$ set $`D=\{F\ge\beta w/2\}`$. Then $`P(D^c)=o(1)`$ in probability. Indeed $`Z e^{-\beta^2 w/2}`$ has mean one and second moment $`\mathbb E e^{\beta^2 K_4}`$, where $`K_4`$ is the fourth elementary symmetric sum of independent signs divided by $`n^3`$. For sign sum $r$, Newton's identities give $`24n^3K_4=r^4-(6n-8)r^2+3n(n-2)`$. Therefore $`|K_4|\le C(1+r^2/n)`$. Linearizing by a standard Gaussian gives $`\mathbb E e^{u r^2/n}\le(1-2u)^{-1/2}`$ for $`0\le u\lt1/2`$. This squeezes the partition second moment to one. The mean weight on $`D^c`$ with the same normalization is $`\Phi(-\beta\sqrt w/2)=o(1)`$ by scalar normal tilting, so Markov suffices.

Fix such a disorder. Under a product law $`Q_b`$ with means $b$, independence yields mean $`F(b)`$. Resampling a single sign and using Efron–Stein gives

```math
\mathrm{Var}_{Q_b} F \le \sum_i(1-b_i^2)\mathbb E_{Q_b}(\partial_i F)^2\le16K^2 n
```

by multilinearity and the gradient bound from $T$. Hence every weak component with $`F(b)\lt\beta w/4`$ gives $D$ mass $`O(n/(\beta w)^2)=o(1)`$. Each remaining component satisfies $`\|b\|^2\ge\sqrt{n\beta w/(4K)}\ge c_0n\sqrt\beta`$ since $`|F(b)|\le K\|b\|^4/n`$.

For a strong component use Hellinger affinity $\rho$. Since $`P/U\le e^{K\beta n}`$ by Jensen and the tensor bound,

```math
\rho(P,Q_b)\le e^{K\beta n/2}\rho(U,Q_b)= e^{K\beta n/2}\prod_i\sqrt{\frac{1+\sqrt{1-b_i^2}}{2}}\le e^{K\beta n/2-c_0 n\sqrt\beta/8}.
```

On $D$ discard the weak components at cost at most their weighted mass there. The overlap remaining is at most the sum over strong components of the affinities times square roots of weights, since $`\min(p,q)\le\sqrt{pq}`$ and square root is subadditive. The total overlap is thus at most

```math
P(D^c)+o(1)+\sqrt M\,e^{K\beta n/2-c_0 n\sqrt\beta/8}=o(1)
```

if $`\ln M\le c_0 n\sqrt\beta/8`$. The estimate holds simultaneously for all lists, even with deterministic coordinates or disorder-dependent weights. It excludes TV $`1/8`$ at this price. Both the mean identity and product affinity factorization can fail for interacting components.

## Comparison and scope

[Mikulincer and Piana v2, Theorem 3.1](https://arxiv.org/pdf/2412.12720v2#page=12) assumes a positive definite symmetric tensor and retains a squared quadratic plus a quadratic in each component. Here the tensor is signed and the product list is priced at fixed word TV. [Cuff v3, Corollary VII.2](https://arxiv.org/pdf/1208.4415v3#page=16) bounds output TV using an iid codebook and a uniform index for a given channel. The missing step for that comparison is the positive supported lift with controlled field energy. It is supplied by (2)–(6). For [collective representations](j20-representation.md), this yields a sublinear address for a known signed potential without a subexponential-time guarantee for building the list. List sizes multiply under independent composition with additive error bounds.

Archive searches on inverse and backward heat, quartic tensors and noncentral chi squares found the parent. [Python](j20-check-quartic-address.py) derives radial moments from cumulants for 3,132 exact inequalities, including imaginary starts at the moving boundary, and checks 3,125 product laws on a signed five-site example. [Lean](j20-check-quartic-address.lean) checks the scalar moment step, stopping error addition, one-site affinity inequality and weak mass removal at trust zero, with `propext`, `Classical.choice` and `Quot.sound` only. Parent Python and Lean controls replayed. The analytic, concentration and asymptotic arguments remain hand proofs. Reopen if the complex radius hypothesis or fixed-degree assumption changes. No priority, efficient list construction or matching interacting lower bound is asserted.
