# Sharp sample cost for deterministic designs with two pools

COINS · `j20-coins-designed-lower` · 21 December 2026 UTC · start `8b21349ba`

## Result and quantifiers

**Every deterministic design needs $`\Omega(n^{2/3})`$ records.** The repeated small groups of [`7d505c99b`](j20-coins-fixed-pools.md) give the matching upper bound. Pools may overlap, be arbitrarily unequal, repeat or isolate one site. Computation and estimator randomness are free.

First publish the entire deterministic list of $M$ bipartitions of $n$ sites. Then fix unknown probabilities $`p_1,\ldots,p_n`$ on the four even triples, numbered 1 through 4. Each record independently draws a fresh letter from every row, independently across sites, and reports the histograms of both pools. A decision using all data must succeed with probability at least $`2/3`$ for every fixed array in either class.

* Low means every row omits at least one letter.
* High means at least $`\lceil n/2\rceil`$ rows are uniform.

As in [the price comparison](j20-coins-anonymous-price.md#why-this-is-a-price-decision), low needs one component. High needs exponentially many at whole-word TV at most $`1/8`$ for a known-law representation using private message selection of visible quadratic Gibbs components in closure. Arbitrary pair interactions and private randomness are allowed, without hidden sites or shared seed. Only the data for deciding this promise are charged here.

This gives three distinct prices for **design choice**. Prescribed fresh fair public memberships cost $`\Theta(n^{3/4})`$ by [`6681bcc8d`](j20-coins-pool-converse.md) and [`564eb6b91`](j20-coins-public-pools.md). Optimal deterministic design costs $`\Theta(n^{2/3})`$. If the rows must be fixed **before** independently randomized designs and arbitrary pool sizes are allowed, constant cost suffices. Repeatedly select an independent uniform site, give it a singleton pool for four fresh draws, and accept high on seeing four distinct letters. Each attempt succeeds with probability at least $`(1/2)4!/4^4`$ on high, and never on low. This last order of quantifiers is different from publishing a design before the adversary chooses rows.

**Idea of the converse.** Set aside sites that receive too much information from small pools. On most sites use independent moment-matched priors. The same latent row law is used across all its observations. Overlapping measurements can make fourth-degree contributions add coherently. We represent one factor by a mean-zero function of the latent row itself, making cross-site terms disappear in a second moment. This leaves a correction for using one pool twice, controlled by a sum of squared inverse pool sizes.

## Trimming and common noise

Assume $`1\le M\le n^{2/3}`$. Index the at most $`2M`$ nonempty observed pools by $r$, counting occurrences separately. Let $`s_r`$ be the size and $`R_i`$ the pools containing site $i$. Put

```math
 \lambda=100M/n,\qquad w_i=\sum_{r\in R_i}s_r^{-1}.
```

Since $`\sum_i w_i\le2M`$, at most $`0.02n`$ sites have $`w_i\gt\lambda`$. Set those aside. We also reserve at most $`0.02n`$ sites in three colors so every pool of size at least $`1/\lambda`$ contains at least $`s_r/600`$ sites of each color. The reserve may include sites already set aside. To see existence, independently assign each site one of the three colors with probability $`1/300`$ each, leaving it uncolored otherwise. Binomial concentration and a union bound over $`O(M)`$ pools prove the claim since $`1/\lambda\ge n^{1/3}/100`$. Fix such a coloring.

The active sites $I$ are uncolored and have $`w_i\le\lambda`$. There are at least $`0.96n`$ of them. On color $a$ use the fair row on $`\{a,4\}`$, and on other inactive sites use the point row at 4. This is the same under both priors. Pools with no active sites give independent common observations and can be omitted because every draw is fresh and all inactive laws are fixed. Every remaining pool has $`s_r\ge1/\lambda`$. Keep its counts of the first three letters, which determine the fourth. Each axis $`(r,a)`$ has independent binomial noise of length $`l_r=\lfloor s_r/600\rfloor`$ with parameter one half from its reserved sites. Reusing those sites in different records still gives independent noise. Additional inactive contributions are common independent noise, which we can drop when upper bounding TV.

## A norm bound for unequal pools

A polynomial in the variables $`z_{r,a}=x_{r,a}-1`$ multiplies a count generating function in $x$ by signed finite differences. For a signed count law, write $`\|\,\cdot\,\|_1`$ for the sum of absolute coefficients in $x$. Use a slightly modified product noise law $B$ as follows. At each retained axis with length $l$, independently add zero with probability $`1-\epsilon_l`$, otherwise a random nonnegative integer with mass $`\nu(t)=2^{-t-1}`$, where $`\epsilon_l=l^{-10}`$. The modification costs at most

```math
 \sum_{r,a} \epsilon_{l_r}=O(M\lambda^{10})=o(1)
```

in TV for either observation law, by coupling. We compare the modified laws and add both costs back. For $`P(z)=\sum_\alpha c_\alpha z^\alpha`$ with individual coordinate degrees at most six and unrestricted total degree, define

```math
 \mathcal N(P)^2=\sum_\alpha |c_\alpha|^2  \prod_{r,a}(C/s_r)^{\alpha_{r,a}} .
```

There is an absolute $C$ such that

```math
 \|B(x)P(x-\mathbf1)\|_1^2\le \mathcal N(P)^2. \qquad (1)
```

In particular there is no multiplicative cost growing with $`\sum_r 1/s_r`$, which can diverge. This is where using [the previous inflated binomial estimate](j20-coins-pool-converse.md#a-smoothing-inequality-in-a-growing-number-of-coordinates) directly could lose the desired bound.

**One coordinate.** Write $`b_l`$ for the unmodified fair binomial mass, $`\rho=(1-\epsilon_l)b_l+\epsilon_l b_l*\nu`$ for the modified mass, and $`\nabla^h`$ for multiplication by $`(x-1)^h`$. For $`1\le h\le6`$,

```math
 \sum_{t\ge0}\frac{(\nabla^h\rho(t))^2}{\rho(t)}=O(l^{-h}). \qquad (2)
```

For the $`\nabla^h b_l`$ term on $`l/4\le t\le3l/4`$, $`\rho(t)\ge c b_{l+h}(t)`$ for some absolute $`c\gt0`$ by bounded binomial ratios. Apply [the fair binomial identity (4)](j20-coins-anonymous-price.md#a-finite-smoothing-calculation),

```math
 \sum_{t=0}^{l+h}\frac{(\nabla^h b_l(t))^2}{b_{l+h}(t)}=\frac{4^h}{\binom{l+h}{h}}.
```

Outside that interval, $`\rho(t)\ge c'\epsilon_l\sum_{j=0}^h b_l(t-j)`$ from the first seven geometric masses. The absolute finite difference of the binomial is at most a constant times the same sum before multiplying by $`c'\epsilon_l`$. Their tails are exponentially small, absorbing $`1/\epsilon_l`$. For the other term use $`|\nabla^h\nu|\le C'\nu`$ pointwise by geometric ratios, so $`|\nabla^h(b_l*\nu)|\le C'(b_l*\nu)`$. Its contribution including its squared mixture weight is $`O(\epsilon_l)`$ since $`\rho\ge\epsilon_l(b_l*\nu)`$. The two-term square bound proves (2). On the central interval one may also split the weighted square directly by Cauchy–Schwarz, since both mixture masses there are positive.

**Many coordinates.** Under the positive reference mass $`\rho`$ the ratio $`(\nabla^h\rho)/\rho`$ has mean zero for $`h\gt0`$, while the ratio at order zero is identically one. Thus products for two multi-indices are orthogonal whenever the **sets** of their nonzero coordinates differ. On any one support $S$, Cauchy–Schwarz over at most $`6^{|S|}`$ indices together with (2) bounds the squared norm by the corresponding terms of $`\mathcal N(P)^2`$, increasing $C$ since $`l_r`$ is comparable to $`s_r`$. Summing supports and using that the first absolute moment is bounded by the square root of the second proves (1).


## Independent latent rows and a signed identity

Take $`\pi_0,\pi_1`$ uniform over the [matched lists](j20-coins-anonymous-price.md#matched-finite-blocks) of `c6a07c0ce`. Among 112 equally likely entries, list 0 has four singleton and 108 triple supports, and list 1 has 48 pair and 64 full supports. Use all supports of a given size equally often, each row uniform on its support. These distributions match every row moment through degree three by symmetry and equality of the averages of $`1,1/s,1/s^2`$ for support size $s$.

Let $`\tau`$ be uniform over the four vertices $`e_a`$ and the six edge midpoints of the probability simplex. Put

```math
 \mu_b=0.99\pi_b+0.01\tau,\qquad  \mu=(1-u)\mu_0+u\mu_1,\qquad 0\le u\le1.
```

For each active site independently sample a row $p_i$ from $`\mu`$ **once**, keeping it fixed for all records. At $`u=0`$ every array is low. At $`u=1`$ the expected number of full uniform rows is at least $`0.96\cdot0.99\cdot(4/7)n\gt0.54n`$, so failure of the high promise has exponentially small probability. We will charge this at the end. Interpolation need not preserve the promise.

For $`a=1,2,3`$ use the signed measure and its bounded density

```math
 \sigma_a=4\delta_{(e_a+e_4)/2}-\delta_{e_a}-3\delta_{e_4},  \qquad g_a(p)=\frac{\sigma_a(p)}{\mu(p)}\quad(\mu(p)\gt0).
```

All the required atoms have mass at least $`0.001`$ throughout interpolation. The density has mean zero. Among the first three coordinates, its first moments are $`\mathbb E_\mu g_a(p)p_b=\mathbf1\{a=b\}`$ and its second moments $`\mathbb E_\mu g_a(p)p_b p_c`$ all vanish. These follow by direct substitution. In particular the signed measure can extract **one factor** without introducing a quadratic term.

Use the site generating functions about all ones

```math
 A_i(p,z)=\prod_{r\in R_i}\left(1+\sum_{a=1}^3 p_a z_{r,a}\right),\quad  F_i=\mathbb E_\mu A_i,\quad  \Delta_i=\partial_u F_i,\quad G_{ia}=\mathbb E_\mu[g_a A_i].
```

Every monomial in each uses a pool at most once. The first possible degree in $`\Delta_i`$ is four. The constant and quadratic parts of $`G_{ia}`$ vanish and its linear part is $`\sum_{r\in R_i} z_{r,a}`$.

For a list of letters let $`\delta_k(a_1,\ldots,a_k)`$ denote the difference of their product moments $`\mathbb E_{\mu_1}\prod_j p_{a_j}-\mathbb E_{\mu_0}\prod_j p_{a_j}`$. Put

```math
 H_{ia}=\sum_{k=4}^5 \frac1k  \sum_{\substack{S\subseteq R_i\\ |S|=k-1}}  \sum_{b:S\to\{1,2,3\}}  \delta_k(a,(b_r)_{r\in S})\prod_{r\in S}z_{r,b_r}.
```

At degree $k$ equal to four or five, the product $`\sum_a G_{ia}H_{ia}`$ reproduces every coefficient of $`\Delta_i`$ having distinct pools. Indeed only the linear part of $`G_{ia}`$ can contribute. There are $k$ ways to select its pool, each giving the required coefficient divided by $k$. Thus the error

```math
 U_i=\Delta_i-\sum_a G_{ia}H_{ia}
```

through degree five consists only of terms in degrees four and five with some pool repeated, possibly with two different letters. Denote homogeneous parts by square brackets with degree subscript. Set

```math
 P_i=[U_i]_4+[U_i]_5-[F_i]_1[U_i]_4,\qquad  T_i=U_i-F_i P_i .
```

Every monomial of $`P_i`$ repeats a pool. Since $`F_i(0)=1`$, $`T_i`$ starts at degree six. All polynomials above have individual axis degrees at most six. For example $`G_{ia}H_{ia}`$ has at most two, and $`F_iP_i`$ at most four. Each coefficient of $`H_{ia},P_i`$ is bounded by an absolute constant. Each degree $k$ coefficient of $`T_i`$ is bounded by $`C_0^k`$ for some absolute $`C_0`$. To see this, the original site products have coefficients bounded by one, and the signed moments are bounded. Every product coefficient at multi-index $`\alpha`$ is a sum over at most $`\prod_j(1+\alpha_j)\le2^{|\alpha|}`$ splittings per multiplication. There are only a fixed number of multiplications.

## Comparison for every incidence pattern

With $`F=\prod_{i\in I}F_i`$ we have the exact identity

```math
 \partial_u F =  \mathbb E_{\mathbf p\sim\mu^{\otimes I}}  \left[\left(\prod_{i\in I} A_i(p_i,z)\right)  \sum_{i\in I,a} g_a(p_i)H_{ia}\right]  + F\sum_{i\in I} P_i  + \sum_{i\in I} T_i\prod_{j\in I,\ j\ne i} F_j . \qquad (3)
```

Indeed independence integrates each term of the first sum to $`G_{ia}H_{ia}\prod_{j\ne i}F_j`$, and the two remaining parts complete $`\Delta_i`$ at site $i$. The identity does not expose the latent rows to the estimator. In the following bounds we multiply by $B$ and substitute $`z=x-\mathbf1`$ as in (1). For fixed latent rows, multiplication by $`\prod_i A_i`$ then contracts coefficient one-norm by probability convolution. So does multiplication by any product of the $`F_j`$.

**First term.** The elementary weight bound at site $i$ is

```math
 \sum_{\substack{|\alpha|=k\\\text{all pools in }R_i}}  \prod_{r,a}(C/s_r)^{\alpha_{r,a}}  \le (3C w_i)^k. \qquad (4)
```

Expanding the power counts each multi-index at least once. Thus $`\mathcal N(H_{ia})^2=O(\lambda^3)`$. Contract for each realization of the latent rows before applying (1). Jensen bounds the squared one-norm of the smoothed first term by

```math
 \mathbb E_{\mathbf p}\mathcal N\left(\sum_{i,a}g_a(p_i)H_{ia}\right)^2  =\sum_i\mathbb E_{p_i}\mathcal N\left(\sum_a g_a(p_i)H_{ia}\right)^2  =O(n\lambda^3).
```

The cross-site terms vanish by independent mean-zero densities. Within a site use boundedness and just three letters. This estimate remains valid even when many sites have identical sets $`R_i`$.

**Second term.** After contraction it suffices to bound $`\mathcal N(\sum_i P_i)^2`$. Expand the squared coefficients over ordered site pairs $i,j$, taking absolute values. For degree $`k=4,5`$, a contributing monomial is supported on $`R_i\cap R_j`$ and uses some common pool at least twice. Choose such a pool and the two letters. Apply (4) to the remaining $`k-2`$ factors. Overcounting can only increase the bound. With $`m_r=|\{i\in I:r\in R_i\}|\le s_r`$, the degree $k$ contribution is bounded by an absolute constant times

```math
 \lambda^{k-2}\sum_{i,j\in I}\sum_{r\in R_i\cap R_j}\frac1{s_r^2}  =\lambda^{k-2}\sum_r\frac{m_r^2}{s_r^2}  \le 2M\lambda^{k-2}. \qquad (5)
```

Thus the overall second term has squared norm $`O(M\lambda^2)`$. This is the part that handles coherent additions without any random membership hypothesis.

**Third term.** By (4) the squared norm $`\mathcal N(T_i)^2`$ is at most $`\sum_{k\ge6}(3C C_0^2\lambda)^k=O(\lambda^6)`$ as $`\lambda\to0`$. Use contraction and the triangle inequality, paying one-norm $`O(n\lambda^3)`$ in total.

Integrate (3) over $`0\le u\le1`$, restore the unmodified noise by coupling, and allow the common inactive observations. For the joint observation laws $`Q_b`$ under the unconditioned priors, the result is

```math
 \mathrm{TV}(Q_0,Q_1)  \le O\left(\sqrt{n\lambda^3}+\sqrt M\lambda+n\lambda^3+M\lambda^{10}\right)  =O\left(M^{3/2}/n+M^3/n^2\right)+o(1). \qquad (6)
```

The constants are independent of the design. A uniformly successful decision would force a difference of high acceptance probabilities of at least $`1/3-e^{-\Omega(n)}`$, charging the possible high-prior failure. Taking $`M\le c n^{2/3}`$ for a sufficiently small absolute $`c\gt0`$ contradicts (6). Thus even arbitrary deterministic overlap patterns cannot improve the exponent.


## Comparison and checks

[Scarlett and Cevher, Theorem 1](https://arxiv.org/pdf/1710.06766#page=4) study a fixed realized label vector under a known type and require recovery of that vector. Our sites draw new letters independently in each record and the target is a single promise bit about their probabilities. [Andoni, Nguyễn, Polyanskiy and Wu, Theorem 1](https://web.mit.edu/andoni/www/papers/momentlb.pdf#page=2) concern linear measurements of a fixed real vector for multiplicative moment approximation. Here each measurement includes categorical sampling, and the design must work against rows selected after publication. The [fair sign result](j20-coins-pool-converse.md) uses independent signs and linear noise reserves. Neither is available for a general deterministic design. The new steps relative to that proof are the unequal-size smoothing (1), the representation by bounded latent functions in (3), and the repeated-pool estimate (5). They rule out improving the exponent by overlapping groups. No direct prior resolution was located in the archive and primary searches. Priority and independent verification remain open.

The pre-test checkpoint recorded exposure to `7d505c99b`, `6681bcc8d`, `c6a07c0ce` and the pooled recovery benchmark. It proposed trimming the sum of inverse pool sizes and testing whether coherent contributions defeat the fourth-degree bound. A direct absolute sum pays too much for many sites sharing large pools. Introducing the common vertex and edge atoms allows one factor to be taken on the latent side before summing over those sites. Reopen on a failed noise comparison, latent identity, design quantifier or matching prior result. Adaptive designs and randomized designs under other incidence restrictions are outside this argument.

[Exact Python](j20-coins-designed-lower.py) checks the site decomposition through degree five on four and five pool occurrences. It tests 1,280 multilinear monomials and finds 13,464 nonzero correction coefficients, all with repeated pools. It also checks 4,096 designs with active subsets for (5) and 24 weighted difference sums including exact infinite geometric tails. [Lean](j20-coins-designed-lower.lean) proves the signed rule on quadratic restrictions, the degree-five subtraction, the double-incidence bound and a positive-mass mixture inequality at trust zero with standard axioms. Prior construction, smoothing, conditioning and the asymptotics are hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-fixed-pools.py
python3.13 -B metrics/information-dec20b/j20-coins-pool-converse.py
python3.13 -B metrics/information-dec20b/j20-coins-designed-lower.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-designed-lower.lean)
node graph/github_math.cjs metrics/information-dec20b/j20-coins-designed-lower.md
node --test graph/test_markdown_math.cjs
```
