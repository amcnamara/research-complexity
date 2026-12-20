# Level costs under a shared count law

CHECK · `j20-check-collective` · 20 December 2026 · start `f24a3920c`

**Confirmed.** Equations (1) and (2) of the [coordinator note](j20-collective.md) at `bb925f909` hold. At fixed positive TV tolerance below one the centered fourth-order pair of examples has bounded versus exponential visible mixture count. The full count laws agree. Marginals through order three agree exactly before the common tilt and differ by at most $`O(1/n)`$ afterward, uniformly over positions. Some pairs attain this order. Visible components permit unrestricted strength and graph, including limits, and no additional hidden variables. This verifies the example and level cost tests, leaving a general characterization open.

Before opening the proof I knew the assignment, commit title and earlier product and cubic reviews. I froze the risks of accidentally conditioning the rival, count endpoints, nonuniform tilted marginals and confusing a rare expensive level with a large cost for one potential. I used slice character moments and tested a rival supported entirely on one level.

## Worst potential and effective levels

For a fixed finite visible cube and fixed background, take the closure of pairwise laws. The family of mixtures with up to $L$ labels is compact by continuity on the product of $L$ copies of this closure and a probability simplex. Zero weights are allowed. Distance to this family is 1-Lipschitz in TV by the triangle inequality. If the target conditional on level $t$ needs more than $L$ components at tolerance $`\epsilon`$, compactness makes this distance strictly greater than $`\epsilon`$. A sufficiently large **finite** reward for $t$ then forces the same strict inequality, since the tilted target converges to this conditional law. This proves the lower side of (1), including zero tolerance. For the upper side, mix the level approximations in proportion to the level probabilities. Total TV is bounded by their weighted average. This argument only needs fixed conditional laws, so the background can vary by level if fixed before choosing the rewards. No uniform bound follows from the size of the range alone.

A nonnegative quadratic vanishing exactly on a given level can enforce it in the limit by taking its negative times a growing scalar in the log weight. This gives one pairwise law per count using the squared distance to that count. For prescribed masses $`\pi_k`$ one may retain a nonempty set of counts and renormalize, losing precisely the omitted mass before any approximation. For the common centered tilt $`2^{-j^4}`$ with $`j=k-\lfloor n/2\rfloor`$, the probability of each displacement is at most $`2^{-j^4}`$ since the center has maximal binomial multiplicity. The [DEPEND centered-count witness](j20-depend.md) at `4b31116fe` thus needs boundedly many labels at each fixed positive tolerance. These estimates also give uniformly bounded moments of every fixed order of $`n-2K`$.

## Count restriction against an unrestricted visible rival

Use the parent's $`m=n/(d+1)`$ blocks with $`h=(u-v)(-1)^{\sum_j z_j}`$, $`H=\sum_i h_i`$, $`0\lt\rho\lt1`$, $`\lambda=\tfrac12\log((1+\rho)/(1-\rho))`$. For a Bernoulli product of common bias $a$ multiply the mass by $`\prod_i(1+\rho h_i)`$ to obtain $`P_a`$. Independent swaps of each pair $`u,v`$ preserve even the vector of block counts. Averaging over the swaps removes every nonconstant term of this product. Thus $`P_a`$ has the original binomial count law and the same within-count conditionals for every interior $a$. The latter follow since the Bernoulli base is constant on each slice. Inserting $`h_i`$ into this averaging leaves $`\rho(u_i-v_i)^2`$, giving the stated conditional mean $`2m\rho k(n-k)/(n(n-1))`$ of $H$. The fair case is $P$.

Take interior count $k$, $`a=k/n\in[\delta,1-\delta]`$. Use the [product lemma](../information-dec20/i20-mix-order.md#product-lemma) at `94e8cc516` with [prior review](../information-dec20/i20-check-order.md) at `2fb479df9`. A common coloring uses the pair as one color and the other $`d-1`$ sites as individual colors in each block. Any factor of arity at most $`d-1`$, even across blocks, misses one color. Use the two pair values $`(0,0),(1,0)`$. The face has minimum mass at least $`(1-\rho)\delta^{d+1}`$. Half the face has perturbation one and the other half alternates between $`1+\rho`$ and $`1-\rho`$. Bernoulli log terms cancel, so the absolute contrast is $`2^{d-2}\log((1+\rho)/(1-\rho))=2^{d-1}\lambda`$. The affinity against any eligible $L$-label mixture $R$ is bounded by $`\sqrt L\exp(-cn)`$ with
```math
c=\frac{(1-\rho)\delta^{d+1}}{(d+1)2^{d+1}}\left(1-\frac{1}{\cosh(2^{d-2}\lambda)}\right).
```

Pointwise **on this count**, the reweighted target $`P^\pi`$ equals $`P_a`$ times $`\pi_k/\Pr_{P_a}(K=k)`$. The binomial mass in the denominator is maximal by adjacent ratios and at least $`1/(n+1)`$. Therefore
```math
\sum_{x:K(x)=k}\min(P^\pi(x),R(x))\le\sqrt{(n+1)\pi_k}\, \mathcal A(P_a,R).
```
Only the target has been compared with a product of blocks. The sum on the right includes every rival word, even if the rival assigns no mass to other counts. Summing interior counts uses $`\sum_k\sqrt{\pi_k}\le\sqrt{n+1}`$. The exterior overlap is at most its target mass $`\eta`$. This proves (2). If the interior mass exceeds tolerance by $`b\gt0`$, then $`L\ge b^2\exp(2cn)/(n+1)^2`$. In particular the global TV between the two centered laws tends to one by using the full $`n+1`$-label easy law as rival. At either endpoint there is a single common word. If distance to the nearer endpoint is sublinear in probability, choose $`r_n=o(n)`$ so the two tails of this radius carry mass tending to one. At most $`2\sum_{j\le r_n}\binom nj=\exp(o(n))`$ point components suffice at vanishing TV.

For the nonlinear statistic $H$, the fair perturbation has log weight
```math
\tfrac12\log(1-\rho^2)\sum_i(u_i-v_i)^2+\lambda H
```
up to a constant. Each block realizes each of $`-1,0,1`$ so there are $`2m+1`$ values. Its conditional laws on those levels are the quadratic background restricted there. Against any eligible rival, restricting the product affinity to an event of probability $p$ costs a factor at most $`p^{-1/2}`$. Thus each level with $`p\ge e^{-cn}`$ needs at least $`(1-\epsilon)^2 e^{cn}`$ labels. Even with $`\exp(o(n))`$ possible levels the excluded mass vanishes. This conclusion uses the original product $P$, and applies without assuming additivity of the statistic in this last argument.

## Independent check of the small marginals

Set $`d=4`$. On the uniform slice of count $k$, let $`\psi_r`$ be the expectation of the product of $r$ distinct signs $`\chi_i=(-1)^{x_i}`$. These are normalized Krawtchouk values as in [Polyanskiy, author PDF, equation (2.7)](https://people.lids.mit.edu/yp/homepage/data/hc_hamming.pdf#page=7). Here only an elementary identity is needed. Multiply $`\sum_i\chi_i=n-2k`$ by a product of $`r-1`$ distinct signs. By exchangeability, for $`r\ge2`$,
```math
(n-r+1)\psi_r=(n-2k)\psi_{r-1}-(r-1)\psi_{r-2},\qquad \psi_0=1,\quad\psi_1=(n-2k)/n .
```
Consequently $`|\psi_r|\le (|n-2k|+r-1)/(n-r+1)`$ for any positive $`r\le n`$.

Test any parity on at most three sites. Factors from blocks it misses average to one by the independent swaps on the slice. In the touched blocks expand
```math
h_i=\tfrac12(\chi_{v_i}-\chi_{u_i})\prod_{j=1}^3\chi_{z_{ij}}.
```
After subtracting the unperturbed term, every term uses four signs per selected block before multiplication by the test. The test cancels at most three. All remaining characters therefore have orders between one and fifteen. The sum of absolute coefficients is at most $`(1+\rho)^3-1\le7`$. Each character has mean zero under the unweighted fair product, proving exact equality there. On a slice the parity expectation difference for $`n\ge15`$ is at most $`7(|n-2k|+14)/(n-14)`$. Averaging over the centered count distribution gives $`O(1/n)`$. Fourier inversion on the tested sites bounds TV by half the sum of their nonempty parity discrepancies, at most seven terms. Finitely many small lengths are absorbed by TV at most one.

As an adverse test, the pair $`u,z_1`$ has sign-product discrepancy $`\rho(\psi_4-\psi_2)/2`$ on the slice. Writing $`t=n-2k`$ gives $`\psi_2=(t^2-n)/(n(n-1))`$. Applying the recurrence twice gives $`|\psi_4|=O((1+t^4)/n^2)`$ at large lengths. The centered discrepancy is therefore $`\rho/(2n)+O(n^{-2})`$. Pair TV is at least half its magnitude. Exact pairwise matching after the tilt would fail.

Finally the common log weight has fourth coefficient $`-24\log 2`$ on every four-set. Expansion of the perturbation gives correction at most $`8\lambda`$ in magnitude. The stated strict inequality suffices for a uniform nonzero floor. Single flips change the common term by at most $`4\log(2)(|j|+1)^3`$ and at most one perturbation term by at most $`2\lambda`$. The mean absolute log odds bound therefore survives.

## Checks

[Python](j20-check-collective.py) uses exact Walsh transforms at $`\rho=24/25`$, making both square roots rational. At lengths 5, 10 and 15 the pre-tilt discrepancies vanish for 775 nonempty characters. After the tilt 458 change and all agree with the slice formula. On 33 slices the rival uniform on that slice attains equality in the affinity restriction with the actual count mass. This tests endpoint and singular rivals. Only the printed scaled pair gaps are rounded.

[Lean](j20-check-collective.lean) checks affinity restriction and the deterministic recurrence estimate with the standard axioms at trust zero. I also replayed the parent's two declarations and finite controls. Counting, compactness, the prior product inequality and the asymptotic argument here rely on hand proofs. No claim of literature priority.

```sh
python3.13 -B metrics/information-dec20b/j20-check-collective.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-collective.lean)
```
