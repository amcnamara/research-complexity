# Conditioning on a signed count with exponential accuracy

Here is the sampling lemma used to test **all** bounded-cost representatives of a fixed sign function. The sample is chosen before the restriction, input law, or representatives. We need a smooth density estimate with exponentially small absolute error, since the test will include high powers of the competing scores.

## Statement

Set $`L=\sqrt n`$, $`\ell=\lceil\log_2 n\rceil`$ and $`k=\lfloor L/\ell\rfloor`$. Inputs are sets $X$ of at most $n$ marks among $`4^n`$ addresses. There is one family of tagged subsets of size at most $8k$, with a fixed sign $`\sigma_u`$ on each selected tagged subset $u$. Let $`I_X`$ consist of those contained in $X$ and put

```math
 N_X=|I_X|,\qquad S_X=\sum_{u\in I_X}\sigma_u,\qquad Z_X=S_X/\sqrt{N_X}.
```

The table has polynomial-length nonuniform advice and polynomial-size word tests with at most $8k$ membership probes. We have $`\ln N_X=\Theta(k)`$ everywhere. Both $S$ and $N$ count actual words with positive membership requirements. Only $S$ uses signs.

A restriction has $`X=B\cup Y`$ for $`Y\subseteq R`$, $`B\cap R=\varnothing`$ and $`|B|+|R|\le n`$. Fix any $`0\lt\delta\lt1/2`$. Use either of the following laws $\pi$.

* The free bits are independent with biases in $`[\delta,1-\delta]`$, with $`|R|\ge\delta n`$.
* The free set is uniform of size $a$, with $`\min(a,|R|-a)\ge\delta n`$.

Write $`\phi_b`$ for the centered normal density of **standard deviation** $b$. Put $`\tau=n^{-5}`$ and $`v=\sqrt{1+\tau^2}`$. For either law, let $m(X)$ be an arbitrary membership monomial on the free bits, optionally multiplied by the indicator of odd total size. For some $`c_\delta\gt0`$ and all sufficiently large $n$ there is a real polynomial $p_m$ of degree $`O(n/k)`$ with

```math
 \sup_{y\in\mathbb R}\left|
 \mathbb E_\pi m(X)\phi_\tau(y-Z_X)-\phi_v(y)p_m(y)
 \right|\le e^{-c_\delta n}.                                 \qquad (1)
```

For the unmasked constant one can take $`p_1(y)=1+O(e^{-\Omega_\delta(k)})`$ uniformly on $`|y|\le n`$. Also $`|Z_X|\le n^2`$ throughout the sparse domain. For each integer $`1\le b\le n^{2/3}`$,

```math
 \mathbb E_\pi Z^{2b}\le(8b)^b .                              \qquad (2)
```

All these assertions hold simultaneously. The coefficient norm throughout this investigation uses ordinary multilinear membership monomials $`[U\subseteq X]`$. By linearity (1) holds for any real score in this basis, with the right side multiplied by its coefficient norm, still allowing the odd-size mask.

## Preparing the sample

Use the [variable-size family](https://github.com/amcnamara/research-complexity/blob/72ef5cb9bd261b016e6ae8464e3bf9759378b64a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-positive-corrections/price.md#keeping-exponentially-many-samples-at-every-size) with the present $k$. Give each subset of each size $`j\le8k`$ exactly $`2^k`$ possible tags. Select each with probability $`\theta^j`$ where $\theta$ is a power of two in $`(k/(2n),k/n]`$. Let $`p=2n^2`$. For the count at $X$ the mean $\mu$ is at least $`2^k`$. The centered moment of order $p$ is at most $`p^p\mu^{p/2}`$. In the expansion, an index occurring once gives zero. For each of at most $`p^p`$ equality partitions the sum of products of the repeated centered moments is bounded by $`\mu^{p/2}`$, since each absolute moment of order at least two is at most its Bernoulli mean. Thus $`p`$-wise independence and a union bound over at most $`(n+1)4^{n^2}`$ inputs suffice for relative error $`n^{-8}`$ simultaneously. Truncation of the binomial sum above $8k$ costs at most $`\sum_{j\gt8k}(e/8)^j`$ before the tag factor. Fix such a selection. Then

```math
 N_X=(1+O(n^{-8}))2^k(1+\theta)^{|X|},\qquad
 \frac{|I_X\cap I_{X'}|}{\sqrt{N_XN_{X'}}}
 =(1+O(n^{-8}))(1+\theta)^{-|X\triangle X'|/2}.
```

Call two points close if $`|X\triangle X'|\lt \delta^3 n/8`$. For **every** fixed $X$ in the support, an independent draw $X'$ is close with probability at most $`e^{-\Omega_\delta(n)}`$. For product draws the expected exponential of minus the mismatch count is at most $`\exp(-(1-e^{-1})\delta |R|)`$. For slices draw the smaller class of $X'$ without replacement. At most half the population matches its class in $X$. Each specified set of $h$ draws all matches with probability at most $`2^{-h}`$. Expanding as in the [weighted slice estimate](https://github.com/amcnamara/research-complexity/blob/72ef5cb9bd261b016e6ae8464e3bf9759378b64a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-positive-corrections/boards.md#simultaneous-means-after-multiplication) bounds the corresponding expectation on these draws by $`((1+e^{-1})/2)^{\delta n}`$. Apply Markov in both cases.

For points that are far but one nearly contains the other, the fraction of shared signs on the smaller side could still be large. We therefore also partition possible input weights into intervals of width less than $`\delta^3 n/32`$, using only pairs from the same interval in each estimate. For far points in one such interval,

```math
 |I_X\cap I_{X'}|/N_X\le e^{-\Omega_\delta(k)}
```

in either order. The intervals are used as indicators inside expectations under the original law. There is no division by their probabilities.

## High sign degrees

Initially take independent uniform signs. At a frequency $`|t|\le n^7`$ expand $`e^{itZ_X}`$ into homogeneous multilinear parts in these signs. For $`T=\lceil n/k\rceil`$ let $`H_X`$ be the sum of the parts of degrees $`r\ge T`$. With $`p=2n^2`$, its sign-space $`p`$-norm is at most

```math
 1+\sum_{r\lt T}(p-1)^{r/2}\le e^{o(n)}.                     \qquad (3)
```

Indeed the full exponential has modulus one and each part has second norm at most one by orthogonality. Each part is a scalar times a real polynomial, so use the [Boolean moment bound](https://arxiv.org/pdf/2105.10386#page=262) for that real polynomial. The exponent in (3) is $`O(T\ln n)=o(n)`$.

Consider $p$ independent inputs from $\pi$, keeping one weight interval as a mask on all of them. Call an input isolated if it is far from every other one. For an isolated input, at most a fraction $`p e^{-\Omega_\delta(k)}`$ of its signs is shared with any other input in the tuple. Integrate out the private signs of every isolated input. These private sets are disjoint and appear nowhere else, so this replaces each such $`H_X`$ by its conditional expectation on the shared signs.

At degree $r$ the original coefficients are equal over all $r$-subsets of $`I_X`$. Projection onto a fraction $\eta$ of its signs reduces the squared second norm by a factor at most $`\eta^r`$, by counting the surviving supports. The new $`p`$-norm is bounded by

```math
 \sum_{r\ge T}((p-1)\eta)^{r/2}\le e^{-\Omega_\delta(kT)}
 \le e^{-\Omega_\delta(n)} .                                 \qquad (4)
```

Now expand the order-$`p`$ absolute moment of the masked input average of $`mH_X`$, conjugating half the factors. For tuples with at least $p/2$ isolated inputs, integrate private signs and apply Hölder with (3) and (4). Their contribution is bounded by $`e^{-\Omega_\delta(np)}`$. Otherwise the graph of close pairs contains a forest of at least $p/4$ edges, by taking a spanning tree per nontrivial component. For any fixed forest of this size, expose roots first and children after parents. Its probability is $`e^{-\Omega_\delta(np)}`$ by the uniform closeness estimate. There are at most $`p^{2p}`$ such forests and the Hölder cost of (3) is $`e^{o(np)}`$. This proves, summing the bounded number of intervals by the triangle inequality,

```math
 \left\|\mathbb E_\pi m(X)H_X\right\|_{L_p(\sigma)}
       \le e^{-\Omega_\delta(n)}.                            \qquad (5)
```

## Polynomial advice and simultaneous control

We only need polynomially many-wise independent signs. For example take $`J=n^{24}`$ and independence through $`2pJ`$ distinct indices. Replace the exponential by its Taylor polynomial through order $`J-1`$, subtracting the **same exact** low parts as before. The absolute pointwise remainder is at most $`|t Z_X|^J/J!`$ by the real-parameter integral remainder. Under either sign law, $`\|Z_X\|_{Jp}\le\sqrt{Jp}`$ by pairing. Hence the remainder has $`p`$-norm at most

```math
 (e n^7\sqrt{p/J})^J=e^{-\Omega(J\ln n)}.
```

This also bounds the error in the masked average. Its polynomial replacement has the same order-$`p`$ absolute moment under both laws by expansion. Thus (5) survives. This polynomial is used only to transfer moments. No circuit must evaluate it.

The low-degree moment calculation in [the sample proof](https://github.com/amcnamara/research-complexity/blob/72ef5cb9bd261b016e6ae8464e3bf9759378b64a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-positive-corrections/sample.md#choosing-all-signs-at-once) also proves (2) with these parameters. Here are the changes. For each homogeneous part of $`Z^{2b}`$ of degree $`1\le r\le 2b`$, the second norm is at most $`(4b)^b`$ by pairing. Two inputs have absolute covariance at most $`(4b)^{2b}`$ times the normalized overlap to power $r$. The expected overlap power is at most $`e^{-\Omega_\delta(\min(kr,n))}`$ by the distance bound. The sign-space $`p`$-norm of the averaged part is thus at most $`(4b)^b(p-1)^{r/2} e^{-\Omega_\delta(\min(kr,n))}`$. Uniformly here $`r\ln p=o(\min(kr,n))`$. Markov at $`(4b)^b e^{-\Omega_\delta(\min(kr,n))}`$ with a smaller exponent constant and summation over degrees suffice. The constant part is at most $`(2b)^b`$. The bound $`|Z|\le n^2`$ uses the pairing estimate at $p$ and a union bound over inputs.

For (5) apply Markov at $`e^{-\Omega_\delta(n)}`$ with a smaller exponent constant. Use a mesh of spacing at most $`e^{-2n}`$ in $`[-n^7,n^7]`$. Only $`\exp(O(n^2))`$ tests are needed for all supports, masks, frequencies, restrictions, slice sizes and vectors of endpoint biases $`\delta,1-\delta`$. The failure probabilities just obtained sum to $o(1)$. Absolute estimates extend from the vertices to the whole bias box by multiaffinity. On the event $`|Z_X|\le n^2`$ the low parts have derivatives bounded by $`e^{o(n)}`$ throughout this range. Indeed each has the form

```math
 E_r(X)\,(i\sqrt{N_X}\sin(t/\sqrt{N_X}))^r
             \cos(t/\sqrt{N_X})^{N_X-r},
```

where

```math
 E_r(X)=N_X^{-r/2}\sum_{\substack{A\subseteq I_X\\|A|=r}}\prod_{u\in A}\sigma_u .
```

Pairing opposite factors in $`\prod_{u\in I_X}(1+z\sigma_u/\sqrt{N_X})`$ gives $`\sum_r |E_r|a^r\le\exp(a^2/2+a|Z_X|)`$ for $a\ge0$. Use $`a=n^{-2}`$ to get $`|E_r|\le e^2 n^{2r}`$. Differentiating the displayed sine and cosine powers now costs at most $`\exp(O(T\ln n+k))`$. The mesh estimate therefore extends to all frequencies, decreasing the exponential constant if necessary.

For a single sequence of choices valid for all fixed margins use $`\delta=1/j`$ for $`3\le j\le j_0`$ simultaneously and let $`j_0`$ increase sufficiently slowly. Each fixed finite list succeeds eventually with its own constants. Use [finite-field polynomial evaluation](https://www.cs.columbia.edu/~rocco/Teaching/S24/Scribe/2024-02-27-scribe-notes.pdf#page=4) with separate coefficient lists for the tag selection and signs. Unique names of width $`O(nk)`$ suffice. The degrees are below the respective independence orders and the modulus and both lists have polynomial bit length. Evaluation is polynomial by ordinary field arithmetic. Efficient selection of successful advice is not asserted.

## A polynomial times a normal density

The low parts at each input can be approximated together on $`|t|\le n^7`$ by $`e^{-t^2/2}Q_X(t)`$ with degree $`O(T)`$ and error $`e^{-\Omega(n)}`$. To see this, multiply their sum by $`e^{t^2/2}`$. On the complex disk $`|t|\le R_0=2^{k/16}`$, writing $`N=N_X`$, this gives

```math
 \exp(t^2/2+N\log\cos(t/\sqrt N))
 \sum_{r\lt T} E_r(X)(i\sqrt N\tan(t/\sqrt N))^r .
```

The exponential is bounded by two since its exponent is $`O(R_0^4/N)`$. The logarithm is analytic near one. The scaled tangent is bounded by $`2R_0`$. The last display has maximum modulus at most $`2T e^2(2n^2R_0)^T`$. Cauchy's estimate for the Taylor tail beyond degree $`4T`$ on $`|t|\le n^7`$ gives the claimed error since $`kT\ge n`$ and $`\ln n=o(k)`$.

Average these polynomials against $m$. Multiply the characteristic functions by $`e^{-\tau^2t^2/2}`$ and use Fourier inversion. Outside $`|t|\le n^7`$ the true smoothed characteristic function has negligible integral by the normal tail. The polynomial coefficients are bounded by $`e^{O(n)}`$ by the same Cauchy estimate, so the corresponding tail of the polynomial times $`e^{-v^2t^2/2}`$ is also negligible. Inside, the uniform frequency error is exponentially small even after integration. The inverse transform of a polynomial times this Gaussian is $`\phi_v`$ times a polynomial of at most the same degree, by differentiation. Taking real parts gives (1).

## Relative estimate for the unmasked density

Include the following further tests at sign selection. The coefficient of $`t^l`$ in the preceding exponential times the scaled tangent power (including $`i^r`$ but omitting $`E_r`$) depends only on $N$. Call it $`a_{rl}(N)`$. It vanishes for $`l\lt r`$ and has modulus at most $`2^{r+1}R_0^{r-l}`$ by Cauchy. For $`r=0`$ the constant term is one and this bound on the other coefficients already suffices.

For $`1\le r\lt T`$ and $`r\le l\le4T`$, estimate $`\mathbb E_\pi E_r(X)a_{rl}(N_X)`$ after dividing by that coefficient bound. The sign-space second norm of each $`E_r(X)`$ is at most one. Counting common supports bounds the absolute cross moment by the normalized overlap to power $r$, just as for (2). Apply the same moment and union bounds to the real and imaginary parts. Thus the undivided averages have modulus at most

```math
 2^{r+1}R_0^{r-l}\exp(-\Omega_\delta(\min(kr,n))).
```

After Fourier inversion and division by $`\phi_v`$, each monomial contributes a polynomial bounded by $`(3n)^l`$ on $`|y|\le n`$. Indeed the ratios of the successive Gaussian derivatives to the density start at $`1,-y/v^2`$ and satisfy $`D_{l+1}=-(yD_l+lD_{l-1})/v^2`$. Here $`4T=o(n)`$. Since $`\ln n=o(k)`$ and $`T\ln n=o(n)`$, summing first in $`l-r`$ and then in $r$ proves the stated estimate for $`p_1`$. It concerns the polynomial in (1). The additive error in (1) still has to be compared with the density at the points used.
