# How many binary private channels does a tolerant test need?

COINS · `j20-coins-private-design` · 20 December 2026 · start `ceda5fc9f`

## Claim

Let $p$ be an unknown law on $k$ cells and $q$ the uniform law. Require success at least $`2/3`$ for each $p$ with $`\mathrm{TV}(p,q)\le0.01`$ or $`\mathrm{TV}(p,q)\ge0.10`$. A public seed independent of the data fixes a menu of at most $m$ binary channels and a schedule. Each user gets one fresh iid draw, applies the scheduled channel with independent private coins and sends one bit. For each fixed channel and output the probabilities on any two inputs satisfy $`W(y\mid i)\le e W(y\mid j)`$. Public randomness and computation are free. Count distinct kernels **within each seed**, including those used only once.

For $`m\ge1`$ write $`s=\min(k,m)`$. The optimal number of users, uniformly over the menu bound as $k$ grows, is

```math
 N^*(k,m)=\Theta\left(\frac{k^2}{\log^3(1+s)}\right). \qquad (1)
```

Thus attaining $`O(k^2/\log^3 k)`$ requires at least $`k^{\Omega(1)}`$ channels. Every fixed positive polynomial exponent suffices, with a sample constant depending on the exponent. A constant menu costs quadratic samples. The lower bound still holds for a schedule selected sequentially from a menu fixed by the public tape. It actually charges the dimension of the span of the menu rows together with the constant row. A bound only on the number of different queries visited on each adaptive path is outside this statement.

The unrestricted sample benchmark is [VALUE (1)](j20-value-private-hull.md) `0b251216d`, independently examined at [CHECK](j20-check-private-hull.md) `3856efce9`. The main new step here is to apply **two bounds to each coordinate replacement**. One charges sample precision under privacy. The other charges how far that coordinate moves the observed projection, using small independent perturbations in the hard inputs. Interpolating gives a sum controlled by rank even for completely different channel directions under different public seeds.

## Lower bound

### Common inputs for every design

Set $`\eta=10^{-3}`$. For any integer $`L\ge2`$, take laws of $`U_0,U_1`$ with mean one, supported on $`\{0\}\cup[1,B]`$, matching all moments through $L$, with

```math
 B=A L^2,\qquad \Pr(U_0\gt0)\ge1-\eta,\qquad \Pr(U_1\gt0)\le\eta .
```

Use [VALUE (9)](j20-value-private-hull.md#two-nearly-opposite-distances-with-matching-moments) with a fixed large $A$. The originating support construction is [Wu and Yang, after (32)](https://arxiv.org/pdf/1504.01227v2#page=13).

Under hypothesis $b$ draw a vector $U$ of $k$ iid copies of $`U_b`$. Independently let $`H=\eta\mathbf1+H_1+H_2+H_3`$, where all layer entries are independent copies of $`(\eta/3)Z`$ for density $`f(z)=30z^2(1-z)^2`$ on the unit interval, zero outside. Use the probability vector $`p=(U+H)/\sum_i(U_i+H_i)`$. Each entry of $H$ lies between $`\eta`$ and $`2\eta`$.

Write $`\bar U=k^{-1}\sum_i U_i`$. Since the sum of absolute changes from normalizing the vector $`(U+H)/k`$ is the absolute deviation of its total mass from one,

```math
 \left|1-\mathrm{TV}(p,q)-\frac1k\sum_i\mathbf1_{\{U_i\gt0\}}\right|  \le |\bar U-1|+4\eta.
```

Indeed $`\min(U_i,1)=\mathbf1_{\{U_i\gt0\}}`$ and taking the minimum with a fixed reference is one-Lipschitz. For $`L=O(\log k)`$, both empirical quantities concentrate within $`\eta`$ of their means with probability $`1-o(1)`$ by Chebyshev, since $`\mathbb E U_b^2\le B`$. This puts the two priors in the required cases except with probability $`o(1)`$. Their transcript TV, including the public seed, must be at least $`1/3-o(1)`$ for a successful test.

### Precision from fresh samples

Fix the public seed. Replace the coordinates of $U$ one at a time from law zero to law one. Let $`d_i`$ denote transcript TV for adjacent hybrids replacing coordinate $i$, averaging the other raw coordinates and all layers. First condition on those other coordinates and on $H$. The total mass $S$ excluding the variable $`u=U_i`$ **includes** $`H_i`$, so $`S\ge\eta k`$. The normalized input is a fixed base law mixed with point mass at $i$ in proportion $`x=u/(S+u)`$.

For clarity, [the binary reduction](j20-coins-private-status.md#the-adaptive-comparison-is-a-short-composition) uses randomized response on this mixing bit. The transcript is a postprocessing of $N$ conditionally iid bits of mean $`(1+(e-1)x)/(1+e)`$, since at each history the two output laws obey both privacy inequalities. The postprocessing depends on the conditioned variables and seed, independently of $u$. Apply [Issartel, Proposition 2](https://arxiv.org/pdf/2611.25063v1#page=18) to these bits. If $`c_j`$ is the difference between the moments of $x$ under the two raw laws, four times squared conditional TV is bounded by

```math
 \sum_{j=1}^N\binom Nj \left(\frac{(e-1)^2}{e}\right)^j c_j^2.
```

For $`S\gt2B`$, expanding the rational power of $x$ cancels degrees through $L$. Bound raw moment differences at degree $`h\gt L`$ by $`2^{-L}(2B)^h`$ and sum absolute coefficients to get $`|c_j|\le2^{-L}(2B/(S-2B))^j`$, as in [VALUE (7)](j20-value-private-hull.md#exact-normalization). By convexity of TV after removing the conditioning, for absolute $`C_1,c_1,c_2\gt0`$ and large $k$,

```math
 d_i\le 2^{-L-1}\exp(C_1 N B^2/k^2)\le \exp(-c_1L)  \quad\text{if}\quad N\le c_2 k^2/L^3. \qquad (2)
```

The constants absorb $A$ and $`\eta`$. Summing this alone charges all $k$ coordinates, irrespective of the menu size.


### Precision from the projected inputs

Write $P$ for orthogonal projection onto the span of the rows $`(W(1\mid j))_{j=1}^k`$ of the menu and the row of ones. All bit probabilities are ratios of linear forms in the raw weights. Both forms factor through $P$. The entire experiment therefore factors through $`P(U+H)`$, also when the next row depends on earlier answers. Set $`v_i=Pe_i`$. Now fix just the other raw coordinates, keeping the layers random. Changing $u$ from zero shifts the projected observation by $`uv_i`$. By TV contraction it suffices to compare the unprojected laws of $`H+uv_i`$ under the two mixing laws of $u$. Projection of these shifted vectors gives exactly the required projected shifts after adding the fixed exterior. The auxiliary shifts may give negative entries before projection. No channel is ever applied to such an unprojected vector.

Let $g$ be the product density of one layer. For any direction $v$ its directional derivative satisfies

```math
 \|D_v g\|_1 \le (3/\eta)\sqrt{40}\,\|v\|_2 .
```

In fact $f$ extended by zero is continuously differentiable with $`\int f'=0`$ and $`\int (f')^2/f=120\int_0^1(1-2z)^2\,dz=40`$ on its positive support. The logarithmic derivative of the product in direction $v$ is a weighted sum of independent centered scores. Its second moment gives the bound by Cauchy–Schwarz. The derivative vanishes where the product is zero.

The density $G$ of $H$ is a translate of the convolution of three copies of $g$. Differentiate a different compactly supported factor each time. This yields a continuous third directional derivative with

```math
 \|D_v^3 G\|_1\le\|D_v g\|_1^3 .
```

For $`G(\cdot-uv_i)`$ the first three Taylor terms cancel between the two laws. The integrated absolute remainder at $u$ is at most $`u^3\|D_{v_i}^3G\|_1/6`$ by translation invariance of the integral. Averaging and removing the exterior conditioning gives

```math
 d_i\le (C_2 B\|v_i\|_2)^3 . \qquad (3)
```

The argument needs a common perturbation distribution on the true inputs. Artificially adding this noise to the already observed transcript would bound a different testing problem.

### Summing the two bounds

Take the geometric mean of (2) with weight one third and (3) with weight two thirds. The sum of squared column lengths of $P$ equals its trace. Thus for the two prior transcripts at every seed,

```math
 \mathrm{TV}\le\sum_i d_i  \le C_2^2 B^2 \exp(-c_1L/3)\,\mathrm{rank}(P)  \le C_2^2 A^2 L^4 \exp(-c_1L/3)(1+s). \qquad (4)
```

Choose $`L=\lceil D\log(1+s)\rceil`$ with $D$ a sufficiently large absolute constant. Then (4) is below $`1/6`$ uniformly, including bounded $s$, since $`1+s\le\exp(L/D)`$ and $`L\ge D\log 2`$. The priors were chosen without the seed, so averaging gives the same upper bound on joint transcript TV. This contradicts success whenever the sample condition in (2) holds. Since $`L=O(\log k)`$ all concentration and denominator bounds used above hold uniformly as $k$ grows.

## Matching design

### Many available kernels

Let $d$ be the largest power of two at most $s$. The following works above a sufficiently large absolute threshold on $d$. Choose a uniform subset $J$ of $d$ cells, in a fixed order. It suffices to estimate

```math
 A_J=\frac1d\sum_{i\in J}\min(kp_i,1).
```

It has expectation $`1-\mathrm{TV}(p,q)`$ and variance at most $`1/(4d)`$ by sampling without replacement. This uses a bounded overlap contribution even for distributions concentrated on a few cells.

Use the $d$ rows of a Hadamard matrix of order $d$ obtained by doubling, with columns indexed by $J$. For each user independently choose a uniform row $R$ on the public tape. On selected input $i$ send a sign $D$ with mean $`R_i/3`$ and on any exterior cell send a fair sign. This schedules at most $d$ kernels with likelihood ratios at most two. For all selected $i$ form $`Y_i=3DR_i`$. Averaging over random rows as well as the sample and bit gives

```math
 \mathbb E Y_i=p_i,\qquad  \mathbb E Y_iY_j=9\mathbf1_{\{i=j\}}.
```

These identities hold conditional on $J$. The rows of different users are independent given $J$, including in fresh batches after pilot selection. No independence of the coordinates of one row is required.

Put $`L=\lfloor c\log d\rfloor`$, $`r=\tau L^2/k`$, for small fixed positive $c$ and $`\tau`$. First use $`\lceil C\log d/r^2\rceil`$ observations for pilot means. By Hoeffding and a union bound, for large $C$ their errors are at most $`r/4`$ simultaneously except with probability $`o_d(1)`$. Select as light the cells with estimated mass at most $`r/2`$. On that good event light masses are at most $r$, while all other cells contribute exactly one to the summand since $`kr/4\ge1`$ for large $d$.

For each light cell write $`x_i=p_i/r`$, $`u=1/(kr)`$. Use [VALUE (2)](j20-value-private-hull.md#polynomial-approximation-for-a-light-cell) to approximate $`\min(x,u)`$ on the unit interval by $`\sum_{h=0}^L a_h x^h`$ with error at most $`C'(\sqrt{x}/L+1/L^2)`$ and $`\sum_h|a_h|\le C_0^L`$. Multiply by $kr$ to estimate each summand. Conditional on $J$ and a good pilot the absolute bias of the average is at most

```math
 C'\left(\sqrt{\tau}\,\frac1d\sum_{i\in J}\sqrt{kp_i}+\tau\right).
```

Averaging this bound over the subset costs at most $`C'(\sqrt{\tau}+\tau)`$ by concavity. Thus the probability of bias exceeding a fixed small threshold on the good event is as small as desired by Markov. No restriction on the realized total mass of the subset was imposed.


Use $L$ independent fresh groups of $`T=\lceil9/r^2\rceil`$ users each. For $`x_i^h`$ take the product of the first $h$ group means of $`Y_i/r`$, including the empty product. On the good pilot event these products are unbiased with second moments at most $`2^h`$. At distinct cells $i,j$ the mixed moment for powers $`h,\ell`$ equals $`x_i^h x_j^\ell(1-1/T)^{\min(h,\ell)}`$, because the same-time cross moment vanishes in each common group. Thus their absolute covariance is at most $`L/T`$. As in [VALUE (4)](j20-value-private-hull.md#many-powers-from-the-same-private-bits), the conditional variance of the resulting estimator is at most

```math
 (kr)^2 C_0^{2L}\left(\frac{2^L}{d}+\frac{L}{T}\right)=o_d(1).
```

Indeed $`kr=\tau L^2`$, $`1/T\le r^2/9`$, $`k\ge d`$, and $c$ can ensure $`(2C_0^2)^L\le d^{1/4}`$. Take the subset, bias and random estimation errors each at most $`0.01`$, with each failure probability below $`1/15`$, and the same failure budget for the pilot. This is possible by fixing $`\tau`$ small enough and then $d$ large enough. Threshold the resulting distance at $`0.055`$. The total sample count is $`O(k^2/\log^3 d)`$.

### One kernel suffices at quadratic cost

For bounded $s$ it suffices to handle $`m=1`$. Draw independent standard Cauchy variables $`C_i`$ publicly. Abort to a fixed decision with a dummy fair channel if $`\max_i|C_i|\gt100k`$, an event of probability below $`0.01`$ by the union bound. Otherwise each user sends a sign with conditional mean $`C_i/(300k)`$ on input $i$. Its likelihood ratio is at most two. Multiplying the sign mean by $`300k`$ and subtracting the known uniform projection estimates $`Z=\sum_i C_i(p_i-1/k)`$. With a sufficiently large constant times $`k^2`$ samples, its conditional error exceeds $`0.01`$ with probability below $`0.01`$ by the variance bound.

Before aborting, $Z$ has Cauchy scale $`2\mathrm{TV}(p,q)`$, with scale zero interpreted as a point mass. This follows by multiplying characteristic functions, as in the [stable projection construction, Section 2, equation (1)](https://arxiv.org/pdf/0804.1170#page=3). Reject if the absolute estimate exceeds $`0.06`$. Up to the abort and estimation failures, the two error probabilities are at most

```math
 \Pr_{\mathrm{near}}(|Z|\ge0.05)\le\frac2\pi\arctan(0.02/0.05),\qquad  \Pr_{\mathrm{far}}(|Z|\le0.07)\le\frac2\pi\arctan(0.07/0.20).
```

Both remain below one third after adding $`0.02`$. These bounds use the unconditioned stable law. This proves (1) for the remaining bounded range with an absolute implicit constant. Exact access to a single random projection could already handle this gap. The precision cost of learning its value through repeated private bits is essential to (4).

## Scope, comparison and verification

* [Acharya et al., COLT 2020, Theorems 5 and 6](https://proceedings.mlr.press/v125/acharya20a/acharya20a.pdf#page=9) control separation after domain compression. [Acharya et al., Algorithm 3 and Theorem III.10](https://arxiv.org/pdf/2101.07981v1#page=18) use a constant number of shared subsets for constant success under an exact null, with linear sample cost at fixed privacy and separation. A positive TV ball can contain highly concentrated deviations that project farther than diffuse alternatives. The price in (1) counts kernels in a realized design, independently of the length of the public seed. The matched upper uses a fresh row index for each user.
* The [prior comparison](j20-coins-private-status.md) `38966dba8` identifies the source of the moment comparison, signs and approximation bounds. I recorded the prediction of polynomial necessity after exposure to that comparison and the VALUE and CHECK proofs. Before testing the interpolation I recorded the smoothing and projection proposal. Archive and primary searches on asymmetry, distinct local randomizers, noisy linear sketches, stable projections and tolerant testing located no theorem combining these restrictions. Priority and independent review of (1) remain open. Reopen on a prior menu-size theorem or a failure of the common-prior, fixed-span or subset arguments.
* [Exact Python checks](j20-coins-private-design.py) cover 216 menus and 8,640 transcript leaves under selection from fixed menus. They check projection including the normalizer, 625 directional score norms and 918 mixed moments for sampled subsets, including exterior mass. The VALUE and CHECK Python controls were also replayed. These finite tests do not establish the asymptotics.
* [Lean](j20-coins-private-design.lean) verifies the interpolation, its sum over normalized rows given the column length identities, and the score polynomial identity. Trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The projection theorem, convolution differentiation, statistical bounds and limiting arguments are hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-private-design.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-private-design.lean)
node graph/github_math.cjs metrics/information-dec20b/j20-coins-private-design.md
node --test graph/test_markdown_math.cjs
```
