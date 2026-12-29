# A signed count with large deviations on every placement

We construct one table, fixed before the free addresses or product biases are chosen. Each active term has only positive membership requirements. All averages in the conclusions are over the input. The randomness used to prove existence is fixed in polynomial-length advice.

## Uniform estimates

Put $`M=4^n`$, $`\ell=\lceil\log_2 n\rceil`$, $`k=\ell^2`$, $`h=\lceil\sqrt{\log_2\ell}\rceil`$. From all $k$-subsets of the addresses select a family and give each selected set a sign. For $`|X|\le n`$ let $`I_X`$ be the selected sets contained in $X$, and define

```math
 N_X=|I_X|,\qquad S_X=\sum_{u\in I_X}\sigma_u,\qquad
 Z_X=S_X/\sqrt{N_X},\qquad
 P_r(X)=N_X^{-r/2}\sum_{\substack{J\subseteq I_X\\ |J|=r}}\prod_{u\in J}\sigma_u.
```

Take $`P_0=1`$ and set $Z$ and the positive-index terms to zero if $`N_X=0`$. The integer $S$ is what will be printed. Normalization by $`\sqrt{N_X}`$ is only for analysis.

On every coordinate restriction $`X=B\cup Y`$, $`Y\subseteq R`$, $`B\cap R=\varnothing`$, $`|B|+|R|\le n`$, consider independent membership of the free coordinates. For each fixed $`0\lt\delta\lt1/2`$ allow $`|R|\ge\delta n`$ and all biases in $`[\delta,1-\delta]`$. Call the resulting product law $\pi$. A mask $J$ below means $`|X|`$ belongs to any fixed integer interval contained in $`[\delta^2 n/2,n]`$. Let

```math
 d=\lfloor n/\ell^5\rfloor,\qquad
 v_1=\lfloor n/\ell^{13}\rfloor,\qquad
 v_2=\lfloor n/\ell^3\rfloor .
```

One choice of tables per $n$ has the following properties for each fixed $\delta$ and all sufficiently large $n$.

1. The maximum count $`N_X`$ is at most $`3\cdot 2^{kh}`$. At all sizes at least $`\delta^2 n/2`$,

```math
 N_X=(1+O(n^{-8}))\,\rho\binom{|X|}{k},\qquad
 2^{kh}\le\rho\binom nk\lt 2^{kh+1},                            \qquad (1)
```

where $\rho$ is a fixed dyadic probability. In this size range $`N_X\ge 2^{kh-O_\delta(k)}`$.

2. For every monomial $`m_U=[U\subseteq X]`$ on free coordinates and every $`1\le r\le d`$, with a constant $`c_\delta\gt0`$,

```math
 \left|\mathbb E_\pi [J]m_U P_r\right|\le
 e^{-c_\delta kr}/\sqrt{r!}.                                 \qquad (2)
```

3. Uniformly on the sparse domain $`|Z_X|\le n^2`$. For both $`v=v_1,v_2`$,

```math
 \mathbb E_\pi [J] Z_X^{2v}\le (8v)^v.                        \qquad (3)
```

In particular, with $`z_0=\sqrt n/\ell^5`$, the probabilities on $J$ of $`|Z|\gt z_0/\ell`$ and $`|Z|\gt \sqrt n/\ell`$ are at most $`(8/\ell)^{v_1}`$ and $`(8/\ell)^{v_2}`$ respectively. These are bounds on intersections with $J$.

## Selecting the terms

Use the power of two $\rho$ satisfying (1), which is below one for large $n$. Initially choose each set independently with probability $\rho$. Let $`p=2n^2`$. If $`\mu_X=\rho\binom{|X|}k`$, then

```math
 \mathbb E|N_X-\mu_X|^p\le p^p\max(1,\mu_X)^{p/2}.
```

In the expansion any index occurring once gives zero. For a repeated index the absolute centered moment is at most its mean before centering, since the absolute centered variable is at most one and the variance is at most that mean. Sum over the at most $`p^p`$ partitions of the positions into at most $p/2$ blocks and drop distinctness when summing products of means. Thus $p$-wise independence suffices. At threshold $`n^{-8}(\mu_X+2^{kh/2})`$ the failure probability is at most $`(p n^8 2^{-kh/4})^p`$. Union bound over at most $`(n+1)M^n`$ inputs and fix a successful sample. This proves (1), since at linear sizes the binomial ratio to size $n$ is at least $`(\delta^2/4)^k`$ for large $n$.

For two inputs with the mask set, write

```math
 \gamma(X,X')=\frac{N_{X\cap X'}}{\sqrt{N_XN_{X'}}}.
```

For independent $`X,X'\sim\pi`$, both differences have size at least $`\delta^3 n/2`$ except with probability $`2e^{-\Omega_\delta(n)}`$. Each size is a sum of independent indicators with expectation at least $`\delta^3 n`$. For example apply Markov to the exponential of minus the sum and use $`1-e^{-1}\gt 1/2`$. On this separation event, $`\gamma\le e^{-\Omega_\delta(k)}`$. Indeed each ratio of intersection to individual binomial counts is at most $`(1-\delta^3/2)^k`$ by sampling without replacement. The additive allowance $`n^{-8}2^{kh/2}`$ for the intersection is negligible relative to either individual count. Without separation $`\gamma\le1`$. Since $`2kv_2=o(n)`$, for a constant $`b_\delta\gt0`$ and $`1\le r\le 2v_2`$ we get

```math
 \mathbb E_{X,X'}[J(X)][J(X')]\gamma(X,X')^r
 \le e^{-b_\delta kr}.                                      \qquad (4)
```

Set the integrand to zero off the masks.

## Choosing all signs at once

First use independent uniform signs. For each $X$ on the mask let $`Q_r(X)`$ be a homogeneous degree $r$ multilinear polynomial in its signs, with equal coefficients for all $r$-element subsets of $`I_X`$, and second norm at most $A$ in sign space. For $r\ge1$ its expectation over signs is zero. Its covariance for inputs $X,X'$ has absolute value at most

```math
 A^2\binom{N_{X\cap X'}}{r}\Big/
 \sqrt{\binom{N_X}{r}\binom{N_{X'}}{r}}
 \le A^2\gamma(X,X')^r .
```

Only matching sign supports survive. If one count is below $r$ the polynomial is zero. Otherwise apply the same sampling bound to each ratio. Thus the variance over signs of $`\mathbb E_\pi [J]m_U Q_r`$ is at most $`A^2 e^{-b_\delta kr}`$ by (4). The [Boolean moment inequality](https://arxiv.org/pdf/2105.10386#page=262) bounds its $p$-norm by

```math
 (p-1)^{r/2} A e^{-b_\delta kr/2}.
```

For a derivation at even $p$ see the [parent estimate](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/mixing.md#a-single-sign-table-works-for-all-placements). As $`k=\ell^2`$ exceeds every fixed multiple of $`\ln p`$ eventually, the probability of exceeding $`A e^{-b_\delta kr/4}`$ is at most $`e^{-b_\delta krp/8}`$ for large $n$.

For $`Q_r=P_r`$, take $`A=1/\sqrt{r!}`$ by counting supports. For (3) expand $`Z_X^{2v}`$ using $`\sigma_u^2=1`$ and take its homogeneous parts of degrees one through $2v$. By symmetry their coefficients at each degree are equal. Orthogonality bounds each second norm by $`(\mathbb E_\sigma Z_X^{4v})^{1/2}\le(4v)^v`$. The latter follows by pairing, since every surviving term has an even multiplicity at each index and there are at most $`(4v-1)!!`$ pairings. The constant part is at most $`(2v)^v`$ by the same argument. Use $`m_U=1`$ and sum the geometric error bounds, obtaining (3).

There are $`\exp(O(n^2))`$ choices of restriction, monomial, mask, degree, moment and bias vector with each bias at an endpoint of $`[\delta,1-\delta]`$. A union bound gives simultaneous success. The estimates extend to the full box since each expectation is multiaffine in the probabilities with the mask held fixed. For the pointwise bound, pairing at $p$ gives $`\Pr(|Z_X|\gt n^2)\le(\sqrt p/n^2)^p`$, sufficient for all placements. Each event's moment argument uses at most $`2v_2 p`$ signs per expanded term. The same conclusions therefore follow with that much independence.

For a single sequence working for every fixed $\delta$, impose the finite list $`\delta=1/j`$ for $`3\le j\le J_0`$. For each fixed $`J_0`$ the probability of success tends to one. Take $`J_0=J_0(n)`$ tending to infinity sufficiently slowly, retaining for each $j$ its own positive constant in (2). This proves the claimed quantifiers without promising efficient table selection.

## Advice and observations

Use a field with $`2^w`$ elements in a polynomial basis, taking $w$ large enough for unique sorted $k$-set names and the bits for the dyadic cut, say $`O(nk)`$ bits. Use independent uniform coefficients through degree one below the required independence order. Evaluate at the names and take the requested output bits. Interpolation at distinct names gives the required uniformity, as in [Claim 4 of the finite-field construction](https://www.cs.columbia.edu/~rocco/Teaching/S24/Scribe/2024-02-27-scribe-notes.pdf#page=4). Use separate coefficient lists for selection and signs. The modulus, lengths and successful lists have polynomial total bit length. Schoolbook arithmetic gives polynomial-size Boolean circuits. No advice depends on the unknown input, biases, restriction or correction.

Each word checks canonical encoding, the sample bit predicate and the membership of $k$ listed addresses, and returns its fixed sign. There are exactly $`N_X`$ active words at $X$. All of them are paid for, including those canceled by opposite signs. No online random bits are used.
