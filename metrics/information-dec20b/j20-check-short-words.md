# Independent check of extrapolation from finite Hankel rank

CHECK · `j20-check-short-words` · 21 December UTC. I confirm [RANK](j20-rank-noisy-learning.md) `d3867940b` (1) and the sharpness claims (11)–(12). For consistent word laws $`P,Q`$ over a common finite alphabet with ordinary infinite Hankel ranks summing to at most $D$, put $`\delta_j=\mathrm{TV}(P_j,Q_j)`$ for the entire level. Then for every $`n\ge1`$,

```math
\delta_n\le (40Dn)^{D-1}\delta_{D-1}.
```

Prior exposure included stationary hidden models, cut-rank checks and the ticket's sign pivot and moment hints. I predicted growth by successive span dimensions under a summed contraction and tested whether rare directions or a split alphabet defeat the bound. I used a quotient trace argument and a single norm for all depths. A separate occupancy calculation gives the lower examples.

## From short observations to a stable norm

Let $`f=P-Q\ne0`$ and $`A_u x(v)=x(uv)`$. The shifted differences span a real space $V$ of dimension $`b\le D`$. The norm $`\|x\|=\lim_j\sum_{|v|=j}|x(v)|`$ exists since the sums increase by right consistency and are bounded by writing $x$ as a finite combination of shifts. Consequently $`\sum_a\|A_ax\|=\|x\|`$. Left invariance is unnecessary. With $`\ell x=x(\varnothing)`$, we have $`\ell f=0`$, but some shift has nonzero evaluation, so $`b\ge2`$.

I checked the parent's weighted basis construction. Use $`e_1=f/\|f\|`$, $`w_1=1`$, $`E_k=\mathrm{span}(e_1,\ldots,e_k)`$, and $`E_0=0`$. Write $`d_k`$ for distance to $`E_k`$. At step $`k\lt b`$ take the largest $`d_k(z)`$ over $`z=w_i\sum_a\sigma_a A_a e_i`$, $`i\le k`$, signs chosen freely. This gives $`w_{k+1}`$. It is positive because zero would force invariance under each letter by flipping its sign. Subtract a nearest vector and divide by the weight to obtain the next vector. Each $`e_i`$ has norm and distance to the preceding space one. The weights decrease weakly since old candidates lose distance and new ones have norm at most $`w_k`$.

For $`x=\sum_{i=1}^k x_i e_i`$ we have $`|x_i|\le 2^{k-i}d_{i-1}(x)`$. Subtract higher terms and bound their absolute coefficient sum by descending induction using nested distances. For any maximizing $z$ above, $`d_{j-1}(z)\le w_j`$ for $`j\le k`$ by the earlier maximum if $`i\lt j`$, or by norm contraction otherwise. Its nearest vector has distance at most $`2w_j`$ to $`E_{j-1}`$. Thus its coefficients in the weighted basis have modulus at most $`2^{k-j+1}`$. Induction gives an expansion of $`w_j e_j`$ by products of at most $`j-1`$ signed letter sums applied to $`e_1`$, of total absolute coefficient cost at most $`5^{j-1}`$. Indeed the new cost is bounded by $`5^{k-1}(1+2/(1-2/5))\le5^k`$. Each product tests a whole level with coefficients of modulus one. Hence

```math
|\ell(w_j e_j)|\le 5^{j-1}\frac{2\delta_{D-1}}{\|f\|}.
```

For the aggregate over letters, in a real quotient of dimension $p$ choose a norm-one functional $`u_a`$ attaining the norm of each nonzero $`z_a`$ and use zero at zero. The operator $`T=\sum_a z_a u_a`$ has trace $`\sum_a\|z_a\|`$. Its operator norm is at most $`\max_\sigma\|\sum_a\sigma_a z_a\|`$ by convexity on the coefficient cube. Each complex eigenvalue has modulus at most the real operator norm. Indeed powers are bounded by the same norm raised to the power and passage to any fixed Euclidean norm costs a constant independent of the power. Trace is therefore at most $`p\|T\|`$. Applied modulo $`E_k`$ this gives

```math
\sum_a d_k(A_a e_i)\le (b-k)w_{k+1}/w_i\qquad(i\le k\lt b).
```

One sign vector need not realize all branch norms. For the coordinate vectors in the maximum norm this factor is attained in the abstract comparison.

Fix $`r=1/(4Dn)`$. Define

```math
x_k(u)=r^k d_k(u)/w_{k+1},\qquad V_r(u)=\sum_{k=0}^{b-1} x_k(u),\qquad F_k(u)=\sum_{j=0}^{k-1}(2r)^{k-j}x_j(u)
```

for vectors $`u\in V`$. In particular $`V_r(e_1)=1`$. For each $k$ subtract a nearest vector in $`E_k`$. The sum of child norms of the residual equals the original distance exactly. The subtracted vector has coefficients bounded by $`2^{k-i+1}d_{i-1}(u)`$ since taking this nearest point at most doubles each earlier distance. The quotient estimate yields

```math
\sum_a x_k(A_a u)\le x_k(u)+D F_k(u).
```

Here each inverse pivot cancels against its own distance scale, with no lower bound on positive weights. Since $`F_{k+1}=2r(F_k+x_k)`$, summing gives $`(1-2r)\sum_{k\lt b}F_k\le2rV_r`$. Hence

```math
\sum_a V_r(A_a u)\le\left(1+\frac{2D}{4Dn-2}\right)V_r(u)\le\left(1+\frac{2}{3n}\right)V_r(u).
```

After $n$ steps the sum at the leaves from $`e_1`$ is below two. The coefficient and short test bounds in the full basis imply

```math
|\ell(u)|\le \frac{2\delta_{D-1}}{\|f\|}\sum_{k=0}^{b-1}2^{b-1-k}(5/r)^k x_k(u)\le \frac{2\delta_{D-1}}{\|f\|}(5/r)^{b-1}V_r(u).
```

Summing over leaves gives $`\delta_n\le 2(20Dn)^{b-1}\delta_{D-1}`$ and the claim follows since $`b\ge2`$. This is a comparison of output laws. The norm and pivots need never be observed.

## Sharpness by occupancy

For $`h=2m-1`$ mark $h$ slots with fair bits conditioned on even or odd parity. At each step pick slot $i$ with probability $t$ for each $i$, or a blank otherwise. Report its mark, reporting zero at a blank. Conditional on the number $j$ of marks equal to one, the process is iid with bias $`jt`$. Thus there are $m$ persistent labels per law. Each law has Hankel rank $m$ by the Vandermonde minor on zero strings with lengths from zero through $`m-1`$ for $`0\lt t\le1/h`$.

Given the drawn slots, the laws agree unless every slot appears. On coverage each mark can be recovered if the slot sequence is supplied. Write $`p_n`$ for coverage probability. Forgetting slot choices gives $`\delta_n\le p_n`$. For the all-zero event the difference is exactly $`2^{1-h}p_n`$, since on coverage only all-zero marks succeed. At length $h$ coverage means a permutation, so even after forgetting slots parity still separates the covered laws. Consequently all shorter laws agree and $`\delta_h=p_h=h!t^h`$. At $`n\ge2h`$, $`hnt\le1/2`$, counting draws with one occurrence per slot and blanks elsewhere gives

```math
\delta_n\ge 2^{1-h}(n)_h t^h(1-ht)^{n-h}\ge4^{-h}(nt)^h.
```

Thus $`t\asymp1/n`$ with small constant rules out any smaller power at fixed rank.

For a fixed record length $`L\ge h`$, coverage is at most $`(Lt)^h`$ by a union bound on witness positions. Under independent uniform replacement at rate $`1/100`$, every noisy record has probability at least $`200^{-L}`$. Its law has chi-square divergence from the other noisy law at most $`4\cdot200^L(Lt)^{2h}`$ by squaring total absolute difference. For $J$ independent restarts, one plus chi-square multiplies. Set $`t=(3\cdot4^h\varepsilon)^{1/h}/n`$ for sufficiently small $`\varepsilon`$ depending on $h$. The clean TV balls of radius $`\varepsilon`$ are disjoint, so success probability $`2/3`$ at both laws requires training TV at least $`1/3`$. This forces $`J=\Omega_{L,m}(n^{4m-2}/\varepsilon^2)`$ by Cauchy–Schwarz. Shorter records than $h$ never distinguish this pair. For the matching fixed-size classical statistical upper bound, inverse replacement on $h$ sites costs a fixed norm. Empirical error is $`O_{m,q}(J^{-1/2})`$ at constant confidence for alphabet size $q$. Fit a nearest classical law on that level by compactness, paying at most twice the error, and apply the comparison. No runtime conclusion is needed for this argument.

## Comparisons and coverage

I checked the relevant distinctions in [TIMING](j20-timing-rank-stability-status.md) `077385f91`. [Kiefer, v1, Theorem 2.3](https://arxiv.org/pdf/2009.01217v1#page=4) separates inequivalent automata with one word of length at most the summed dimension minus one. The present rank argument quantifies nonzero short error in full-level TV. [Fanizza et al., v4, Theorems 2.7–2.8](https://arxiv.org/pdf/2312.07516v4#page=11) control trace error in translation-invariant reconstruction with local estimates and a singular-value promise. Their linear horizon dependence at fixed conditioning does not give this uniform estimate. [Rabani, Schulman and Swamy, v1, §5.1](https://arxiv.org/pdf/1212.1527v1#page=14) use the established mixture snapshot threshold to learn mixing parameters. Here the sharp comparison concerns prediction of a clean long law from noisy fixed-length restarts. No priority assessment, signed reconstruction or quantum grid review is included.

The [exact controls](j20-check-short-words.py) compare occupancy recurrences with 40 binomial-mixture tables and noisy divergences. In 18 nonstationary tests a process waits for a jump then emits ones forever. The reference always emits zero. Splitting every symbol into $c$ equally likely colors reduces maximum length-$`n`$ cell error by $`c^n`$ while preserving TV, testing why the full branch sum matters. The [Lean file](j20-check-short-words.lean) verifies the leakage telescope, inflation factor and horizon inequality under Lean 4.19.0 at trust zero with only propositional extensionality, classical choice and quotient soundness. Parent controls replayed. The basis, quotient trace, inference and sharpness arguments remain hand proofs. Reopen for a failure of summed contraction or of the weighted expansion at a vanishing pivot. Independent finite cuts alone do not supply the common shift space.

```sh
python3.13 -B metrics/information-dec20b/j20-check-short-words.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-short-words.lean)
```
