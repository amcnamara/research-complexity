# Conditional joint tables after conversations of arbitrary depth

CHECK · `j20-check-smoothing` · 20 December 2026 · start `5484a7ec7`

**Confirmed** the [transcript application](j20-coins-symmetry-smoothing.md#an-application-to-transcripts-without-a-bound-on-turns) at `6afbee2b2` and [COINS (1)](j20-coins-symmetry.md) at `29cc87205`. Let $`(X_i,Y_i)`$ be iid from a fixed positive finite table $p$. The two parties see their respective words. For a classical conversation with independent coins and uniformly $`\exp(o(n))`$ leaves at each fixed tape choice, include public randomness and both margins $L$ in the transcript $T$. With $C$ the joint count table,

```math
\mathbb E\,\mathrm{TV}(\mathcal L(C\mid T),\mathcal L(C\mid L))\longrightarrow0.
```

The standard protocol tree with sublinear worst communication meets this assumption without a fixed turn limit. The margins are essential to the comparison. The conclusion concerns average conditional TV and permits rare revealing branches.

I had seen the titles, earlier timing and parity checks and this ticket. I froze margin conditioning, latent dependence, round count, small frequencies and lattice aliases. I give an independent argument for the transcript case using a fixed exposure order and direct evaluation of the likelihood polynomial at an imaginary argument. The general report smoothing and operational comparisons are outside this review.

## Central frequencies

Fix all tapes first. It suffices to prove uniform estimates since including independent tapes and then dropping them can only reduce the displayed average by convexity with margins retained. The finite input set gives a finite deterministic tree after tape fixing for terminating protocols. Padding to any needed fixed schedule **at this length** preserves the leaf variable by deterministic coding. Sending both margins adds only polynomially many leaves. External information is bounded by log leaf count under every distribution.

Omit one reference row and column. Let $D$ denote the remaining $d$ cells, and $v$ the vector of their one-site indicators minus their orthogonal projections onto sums of functions of the two single letters in $`L^2(p)`$. Then $`V=\sum_i v(X_i,Y_i)=D-a(L)`$ for a known centering. The covariance $`G=\mathbb E vv^\top`$ is positive definite since an additive matrix zero along both reference lines is identically zero, and full support promotes almost sure equality to entrywise equality. If $`d=0`$ the table is determined already.

Fix a real vector $s$ and set $`g=s^\top v`$, $`\sigma^2=s^\top Gs`$. The signed table $`pg`$ has zero margins. For real fixed $z$, compare transcript laws for $p$ and $`p(1+zg/\sqrt n)`$. Decompose $`pg`$ into the alternating four-cell arrays with reference row and column, taking each nonreference entry as its coefficient. Reserve in $p$ a small fixed positive uniform component on each such rectangle, leaving a nonnegative remainder. Perturbing only the within-component correlations realizes the comparison exactly. Each uniform component of mass $b$ and signed coefficient $u$ uses correlation $`4zu/(b\sqrt n)`$.

Change one component at a time, conditioning on the iid component choices and the unchanged outside data. Hardwiring those leaves an ordinary protocol on independent pairs of fair signs. [Hadar, Liu, Polyanskiy and Shayevitz v1, Theorems 4 and 5, (66)–(67)](https://arxiv.org/pdf/1901.09100v1#page=19) bound divergence of the correlated transcript from the independent one by squared correlation times external information under the correlated law, after dropping one party's input in (66). This is $`O(1/n)o(n)=o(1)`$ uniformly even for few selected pairs. No bits are needed to communicate the conditioning data in this proof. Pinsker and the finite triangle inequality give vanishing transcript TV.

For any complex test $`|b_n(T)|\le1`$ consider the polynomial

```math
F_n(z)=\mathbb E b_n(T)\left[\prod_{i=1}^n(1+zg_i/\sqrt n)-1\right],
```

where the expectation covers the entire product with the test. For real fixed $z$ it tends to zero. Its coefficient of degree $j$ has modulus at most $`\sigma^j/\sqrt{j!}`$ by Cauchy–Schwarz and orthogonality of the products over distinct size-$j$ subsets. Every subsequence has a coefficientwise convergent further subsequence, with locally uniform convergence by the summable majorant. The limiting power series vanishes on the real line, hence all its coefficients vanish. Thus $`F_n(i)\to0`$ for the imaginary unit $i$. The product at that argument equals $`\exp(i s^\top V/\sqrt n+\sigma^2/2)+o_{L^1}(1)`$ by Taylor expansion, bounded $g$ and the law of large numbers for its squares. Choosing the conjugate phase of the conditional discrepancy yields

```math
\mathbb E\left|\mathbb E(e^{i s^\top V/\sqrt n}\mid T)-e^{-\sigma^2/2}\right|\to0 .
```

## A fixed-order estimate for two conditioned products

Split the positive table as $`p=B^\top R`$ with $B$ a positive stochastic matrix near identity and $`R=(B^\top)^{-1}p`$ positive by continuity. Its entries sum to one. Sampling the row of $R$ as latent letter makes the two observations independent given it, with every one-letter probability bounded below by some $`s_0\gt0`$. Given the whole latent word each transcript leaf including margins is a rectangle. Drop leaves where either side has conditional probability below $`e^{-\kappa n}`$. Their total conditional probability is at most $`e^{-\kappa n+o(n)}`$. On any remaining leaf the two words are independent products conditioned separately on events $`A,B'`$ of probability at least $`e^{-\kappa n}`$.

Use frequency $`t\in[-\pi,\pi]^d`$ and unit phases $`u_{xy}=e^{it_{xy}}`$ on retained entries, one on the reference lines. Centering by $`a(L)`$ has constant phase on the leaf. Choose a largest absolute coordinate and set $`\Delta=|1-e^{it_{xy}}|\ge2\lVert t\rVert_\infty/\pi`$. For nonzero $t$ take $`k=\lceil\Delta^{-2}\rceil`$. The ratio of the chosen row phase to the reference row phase changes by $`\Delta`$ between the chosen column and the reference column.

Let $Z$ be the conditional expectation of the product phase on this leaf and latent word. Raise its modulus to power $`2k`$ by Jensen over the first word, remove that word's conditioning at cost $`e^{\kappa n}`$ before expanding the nonnegative moment, and use $`2k`$ independent copies of the conditioned second word. This gives

```math
|Z|^{2k}\le e^{\kappa n}\mathbb E\prod_i H_i,\qquad H_i=\left|\sum_x p_i(x)\prod_{j=1}^{2k} u_{x,Y_i^j}^{\epsilon_j}\right|,
```

where $`p_i`$ is the unrestricted first product factor and the signs are half positive and half negative.

Expose the copies in parallel in **fixed site order**. For copy $j$ let $`r_{ij}`$ be the conditional next-letter law given its prefix and $`q_i`$ its unrestricted product factor. Put

```math
a_{ij}=\sum_y\sqrt{r_{ij}(y)q_i(y)},\qquad w_i=\left(\prod_j a_{ij}\right)^{1/k}.
```

These weights are predictable. The product of the successive factors $`\sqrt{q_i(Y_i^j)/r_{ij}(Y_i^j)}/a_{ij}`$ has expectation one for each copy by conditioning at each step. Zero conditional atoms never occur. The product of the numerators is exactly $`\sqrt{\Pr(B')}`$ on each supported path. Independence across copies and Jensen therefore give

```math
\mathbb E\prod_i w_i^{-1}\le\left(\mathbb E\prod_{i,j}a_{ij}^{-1}\right)^{1/k}=\Pr(B')^{-1}\le e^{\kappa n}.
```

At any history either at least $k$ copies have all letter probabilities at least $`s_0/2`$, or at least $k$ have affinity at most $`1-s_0(1-1/\sqrt2)^2/2`$ by the squared root difference on a deficient letter. In the latter case $`w_i`$ is bounded away from one. In the former case each good copy's chosen row ratio has squared mean modulus at most $`1-s_0^2\Delta^2/4`$, by the two separated columns. The accumulated ratio has mean modulus at most $`e^{-s_0^2/8}`$ by conditional independence. Expanding $`H_i^2`$ loses at least $`s_0^2(1-e^{-s_0^2/8})`$ from one using that row pair alone.

Thus $`\mathbb E[w_iH_i^2\mid\mathrm{past}]\le e^{-c}`$ for fixed $`c\gt0`$ independent of the conditioning exponent. Iterate and apply weighted Cauchy–Schwarz,

```math
\left(\mathbb E\prod_i H_i\right)^2\le\mathbb E\prod_i(w_i H_i^2)\cdot\mathbb E\prod_iw_i^{-1}\le e^{-cn+\kappa n}.
```

Choosing $`\kappa=c/6`$ gives $`|Z|\le e^{-cn/(8k)}`$. Since $`k\Delta^2\le5`$, averaging over latent words and leaves, with the discarded mass restored, yields

```math
\mathbb E|\mathbb E(e^{it^\top V}\mid T)|\le C_0 e^{-c_0 n\lVert t\rVert_\infty^2}.
```

The zero frequency is immediate. This proof uses the two-sided conditioned product structure specific to transcripts. It needs no restriction on the number of copies as frequency approaches zero.

## Lattice inversion and comparison

Rescale the torus by $`\sqrt n`$ and extend the characteristic function by zero outside. The preceding integrable bound and central convergence give vanishing expected integrated absolute discrepancy from the Gaussian transform. Fourier inversion therefore gives vanishing expected supremum discrepancy between the scaled conditional masses $`n^{d/2}\Pr(D=z\mid T)`$ and the density of $`N(0,G)`$ at $`(z-a(L))/\sqrt n`$. The same holds given only $L$ by averaging. In a ball of radius $`K\sqrt n`$ around this common center there are $`O_K(n^{d/2})`$ integer points. Outside it each conditional tail in expectation is at most $`\mathrm{tr}(G)/K^2`$ by the unconditioned variance. This proves the claimed TV limit, since the omitted cells are determined by the margins. There is no lattice index loss. The alternating reference moves change the retained coordinates by the standard basis.

[Rao and Yehudayoff v1, Theorem 3](https://arxiv.org/pdf/2201.01374v1#page=3) controls the maximum mass difference under shift four in a scalar sign inner product, including independent uniform subsets with a fixed surplus in summed entropy over one bit per coordinate. For binary words at fixed margins this shift is one step of the retained count. Here the conditional products may be nonuniform and multiple count directions must be controlled together. Scalar shift continuity alone also leaves the central conditional limit to be proved.

[Python](j20-check-smoothing.py) checks rational square-root enclosures for the inverse-affinity calculation on 2,297 paths with 2,107 prefix nodes, including forced letters, and tests 2,269 nonzero lattice frequencies. [Lean](j20-check-smoothing.lean) checks one-step normalization and the weighted Cauchy–Schwarz split at trust zero with standard axioms. Parent replays passed. The central theorem transfer, conditioning, phase argument and inversion are hand proofs. Reopen on an invalid transcript comparison, a failed path identity or a missing lattice direction. No priority claim.

```sh
python3.13 -B metrics/information-dec20b/j20-check-smoothing.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-smoothing.lean)
```
