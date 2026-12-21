# Deterministic overlapping pools with fresh categorical samples

CHECK · `j20-check-designed-pools` · 21 December UTC. I confirm [COINS (1), (3), (5)](j20-coins-designed-lower.md) at `adcd8345e` and the matching [repeated-group design](j20-coins-fixed-pools.md) at `7d505c99b`. The record cost is $`\Theta(n^{2/3})`$ when the full deterministic schedule is fixed before the unknown array. Every record independently redraws every site's letter and returns both pool histograms. The promise is a missing letter at every site versus at least half the sites uniform on four letters. The estimator may randomize and must be right with probability at least $`2/3`$ for each fixed promised array.

I knew the anonymous sampling and private-design comparisons and received the ticket's hints about jitter, leverage and degree five. Before reading I predicted that a centered score would handle repeated groups but could fail on very unequal pools. Below I use the original noise and a finite reference measure in the proof, then exhibit a repeated term that cannot be discarded at the threshold.

## A finite reference with no added jitter

Use $`\lambda=100M/n`$, $`w_i=\sum_{r\in R_i}1/s_r`$ from the parent, distinguishing pool occurrences even with identical memberships. The total of the weights is the number of nonempty pools. Thus at most two percent of sites exceed the cap. With independent color probabilities $`1/300`$ each the union bound for failure to reserve $`s_r/600`$ sites per color in pools of size at least $`1/\lambda`$ is $`O(M\exp(-c/\lambda))`$. The total colored count exceeds two percent with exponentially small probability. Fix the colors before choosing either prior. At least $`.96n`$ sites remain active. Each retained count coordinate has $`l=\lfloor s_r/600\rfloor`$ independent fair trials. The same reserve site can be reused since repetitions redraw from its fixed two-letter law. Counts on unused inactive sites convolve independently. The fourth count is redundant with the original three and known pool size.

Write $`b_l`$ for the fair binomial law and $`d_h`$ for coefficients of $`(x-1)^h((1+x)/2)^l`$, $`0\le h\le6`$. For $`l\ge2`$ put $`\eta=l^{-10}`$ and

```math
R=(1-\eta)b_l+\eta b_{l+6},\qquad \|v\|_R^2=\sum_{j=0}^{l+6}v(j)^2/R(j).
```

For $`1\le h\le6`$, $`d_h(j)/b_{l+h}(j)`$ on its support is $`2^h`$ times the conditional expectation of a product of $h$ designated fair signs given $j$ plus signs among $`l+h`$. By exchangeability this conditional expectation equals the average over all subsets of that size. Distinct products are orthogonal. Consequently $`\|d_h\|_{b_{l+h}}^2=4^h/\binom{l+h}{h}`$ on the shorter support. For $`j\le3l/4`$, the ratios $`b_{l+h}(j)/b_l(j)`$ are bounded uniformly by the binomial formula. On the upper tail use $`R\ge\eta\,2^{h-6}b_{l+h}`$, $`|d_h|\le2^h b_{l+h}`$ and exponential tail decay. Thus $`\|d_h\|_R^2\le K l^{-h}`$ for an absolute $K$.

The unchanged constant column is $`d_0=R+f`$. The error $f$ sums to zero and $`\|f\|_R^2=\|d_0\|_R^2-1\le\eta/(1-\eta)\le2\eta`$. All higher columns also sum to zero, hence are orthogonal to $R$ in this norm. Separate the $R$ term and square the remainder to get

```math
\left\|\sum_{h=0}^6 c_h d_h\right\|_R^2\le (1+4\eta)c_0^2+12K\sum_{h=1}^6 c_h^2 l^{-h}.
```

This quadratic-form comparison tensorizes by applying the same inequality to each coordinate of an orthonormal expansion in the other factors. Cauchy–Schwarz against the product reference bounds the absolute coefficient sum. With the parent's coefficient norm $`\mathcal N`$, increasing its absolute constant, the unmodified noise $`B_0`$ satisfies

```math
\|B_0(x)P(x-\mathbf1)\|_1^2\le \exp(4\sum_{r,a}l_r^{-10})\mathcal N(P)^2 .
```

The exponent is $`O(M\lambda^{10})=o(1)`$ since $`M\le n^{2/3}`$. Thus the proof needs no change to the observations. In the parent's jitter version, one charges this same order additively for each endpoint. The geometric mass dominates the first seven shifts at fixed positive fractions, while its own differences of order at most six are bounded by a fixed multiple of the mass. Splitting the square as in the parent gives the same single-coordinate estimate. Exact orthogonality across distinct positive supports then gives its (1).

## Fixed rows and the correction for collisions

The two support-size priors have the same first two moments of reciprocal size and equal mass. For a monomial of degree $k$ with $j$ distinct letters its conditional mean at size $s$ is $`(s)_j/((4)_j s^k)`$, where the subscript denotes a falling factorial. This checks equality through degree three, including mixed monomials. Mixing both priors with the common one percent measure supplies bounded score densities even at the endpoints. On the edge to vertex $a$ the signed weights at parameters $`0,1/2,1`$ are $`-3,4,-1`$. They extract the linear coefficient through degree two, including zero contribution from every other first-three coordinate.

For each site use the parent's notation. Choosing one of $k$ distinct pools to supply the linear part of $`G_{ia}`$ reproduces each required coefficient by symmetry and the $`1/k`$ in $`H_{ia}`$. At degree five the only rival term is quadratic times cubic and the quadratic score vanishes. Therefore $`U_i`$ through degree five requires repeated pools. Multiplying by $`1-[F_i]_1`$ through degree five gives exactly the correction $`P_i`$, still with repetition. The error $`T_i=U_i-F_iP_i`$ starts at six. Each product coefficient of total degree $k$ has at most $`2^k`$ splits, so the tail coefficients grow at most exponentially in degree. Each coordinate degree is at most four even in $`F_iP_i`$.

The derivative identity (3) uses one latent row draw per site, held through all records. Condition on all latent rows in the first term, contract the *common* count convolution in absolute sum, then use the coefficient bound above before averaging the square. Independent centered scores cancel all cross-site contributions even for identical neighborhoods. Within a site, summing over three letters costs a constant. The squared bound is $`O(n\lambda^3)`$ by the power sum of the coordinate weights. The tail terms can be bounded individually since the sum from degree six gives $`O(\lambda^6)`$ in squared norm per site. Their combined absolute cost is $`O(n\lambda^3)`$.

For the middle term, two site coefficients in the square can meet only on the same monomial. Select a repeated occurrence $r$ and two of its letters, which may coincide. They cost $`O(s_r^{-2})`$. The remaining $`k-2`$ factors on the intersection of the two incidence sets cost at most $`O(\lambda^{k-2})`$ for $`k=4,5`$. If $`m_r`$ active sites use occurrence $r$, the sum of selected-pair weights is $`\sum_r m_r^2/s_r^2\le2M`$ including diagonal pairs. This proves (5). In particular the second term has squared cost $`O(M\lambda^2)`$, with no bound on the number of times a particular membership list recurs.

**Adverse design.** Take $`n=16k^3`$ and $`k^2`$ groups of size $`16k`$, testing each against its large complement four times. Here $`M=4k^2`$ and each weight is $`1/(2k)`$. For $k$ a multiple of 300 use one percent reserves evenly in every group. On letter one alone the fourth moment difference is $`\delta_4=-99/44800`$. The coefficient on $`z_r^2 z_u z_v`$ for three distinct small occurrences of the same group is $`-\delta_4/4`$ per active site. One such monomial per group already contributes

```math
k^2\frac{(.99\cdot16k\,\delta_4/4)^2}{(16k)^4}=(.99\,\delta_4/64)^2
```

to the squared norm with unit weight constant. At degree five $`z_r^2 z_u z_v z_w`$ receives three degree-four precursors from multiplication by the linear part of $`F_i`$, each with factor $`1/4`$. Removing a copy of the repeated variable instead produces a square-free precursor with zero coefficient. The subtraction in $`P_i`$ is necessary for the claimed sixth-degree remainder.

## Endpoints and design order

Integrating the derivative gives TV $`O(M^{3/2}/n+M^3/n^2)`$ for the original observations. At the low endpoint no site is uniform and all omit a letter. At the other endpoint the expected proportion of uniform rows is at least $`.96\cdot.99\cdot4/7\gt.54`$. Independence makes failure of the promise exponentially unlikely. Conditioning the prior on the promise therefore changes output TV by at most that failure probability. Uniform success requires at least $`1/3`$ separation after conditioning, contradicting sufficiently small $`M/n^{2/3}`$. No interpolation law is required to satisfy the promise.

At `7d505c99b` the four-draw contrast has expectation $`-12\sum_{i\in G}\prod_a p_{ia}`$ by canceling two-site pairings. Its second moment is $`O(|G|^4)`$ since any surviving term of degree eight uses at most four independent centered sites. Summing over disjoint batches and dividing by squared total size costs $`O(\max_G |G|^3/n)`$. Small constant times cube-root group size suffices for the fixed promise gap, uniformly in where the high rows lie. [Smith, Theorem 2.2](https://arxiv.org/pdf/2005.08373#page=8) addresses unbiased cumulants. [Scarlett and Cevher, Theorem 1](https://arxiv.org/pdf/1710.06766#page=4) address label recovery with a fixed realization and given proportions. Here the array of laws is fixed and individual letters change on every use. [The causal policy](j20-coins-causal-pools.md) `b28fd2a95` selects later pools from random count totals. The reserve set in the converse is chosen after seeing a fixed schedule, which rules out applying this proof to that policy. No causal lower bound, new rate or priority finding follows.

## Reproduction

[Exact checks](j20-check-designed-pools.py) verify the seven-column bound by Schur complements on six binomial lengths with a trial weight $`(128/l)^h`$, and three repeated designs without allocating the large arrays. The trial weight fails at $`l=8`$ and is no premise of the asymptotic proof. [Lean](j20-check-designed-pools.lean) checks the reference perturbation and squared-norm recombination at trust zero in Lean 4.19.0, using propositional extensionality, classical choice and quotient soundness only. Parent tests replayed. The binomial tails, tensorization, interpolation and decision arguments are hand proofs. Reopen on a failure of fixed-schedule independence or the repeated-coefficient bound.

```sh
python3.13 -B metrics/information-dec20b/j20-check-designed-pools.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-designed-pools.lean)
```
