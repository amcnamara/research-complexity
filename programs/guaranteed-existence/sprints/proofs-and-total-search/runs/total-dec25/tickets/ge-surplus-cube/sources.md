# Which within-row sources must a lift pay for?

[Model](price.md) · [Window theorem](cube.md) · [Uniform estimates](boxes.md) · [Finite splitting identity](Split.lean)

**Claim for review.** Fix $`A_0`$ and use the same window $`|m-2n|\le A_0\sqrt n`$. In any functional identity, let $X$ be the total absolute charge to same-hole collisions and $`Y_e`$ the absolute charge to each within-row source $`e=(i,\{s,t\})`$. Label every term by one source it refines, arbitrarily if necessary. There are $`J=m\binom n2`$ within-row sources. For every $`\epsilon\gt0`$ there is a constant $`K=K(A_0,\epsilon)`$ such that for all sufficiently large $n$, simultaneously for every identity and every subset $E$ of those sources,

```math
\sum_{e\in E}Y_e+\frac{K}{\sqrt n}X
\ \ge\ \left(\frac12-\epsilon\right)\frac{|E|}{J}\, C. \qquad (15)
```

The price of empty rows is immaterial. The bound already holds for equality on maps and boards with one two-mark row whose holes are avoided by all other, single-mark rows.

* Omitting a fixed positive fraction of the sources forces $`X=\Omega(\sqrt n\, C)`$ even if the remaining within-row terms have unlimited mass. At $`m=2n`$ this is $`\Omega(n^3)`$.
* If $`X=O(C)`$ then $`\sum_e(C/(2J)-Y_e)_+=o(C)`$. Indeed apply (15) to the deficient sources and then let $`\epsilon`$ decrease to zero.
* In a proof of cost $`(3/2+o(1))C`$ one therefore has $`\sum_e|Y_e-C/(2J)|=o(C)`$, $`X\sim C`$ and the empty-row charge is $`o(C)`$. The restriction to maps forces $`X\ge(1-o(1))C`$ by (8). Thus the positive excesses over the uniform allocation also sum to $`o(C)`$.

Here is a dual test that can select **any** subset after the proof is given. For each selection use a single measure on all boards and test it on all columns.

## Balance the singleton payments

Use (10), but fix the cutoff width $`W=H\ge1`$ independently of $n$, and set $`\theta=|E|/J`$. Replace $`w_a`$ by $`\theta(w_a-g)`$. On row $i$ put $`w_{st}=\mathbf1_{(i,\{s,t\})\in E}`$ for distinct holes, $`w_{ss}=0`$. With $`D_s=\sum_t w_{st}`$, use

```math
b_{st}=\frac{w_{st}}2+\frac{D_t-D_s}{2n},\qquad
\widetilde L_{i,st}=b_{st}\delta_{\{t\}}+b_{ts}\delta_{\{s\}}-
 w_{st}\delta_{\{s,t\}} . \qquad (16)
```

We suppress the row index on $`w,D,b`$. Each coefficient has modulus at most one. The row measure has mass zero because $`b_{st}+b_{ts}=w_{st}`$. A pair outside $E$ may still have two singleton payments of opposite signs. These cost nothing on within-row columns.

For a set $S$ of $k$ denied holes, the sum of the row measures on the test denying $S$ is

```math
\sum_{s\in S,\ t\notin S} b_{st}
=\frac{k}n\sum_{s\lt t}w_{st}
 -\sum_{\substack{s\lt t\\[0pt]s,t\in S}}w_{st} . \qquad (17)
```

Indeed a pair contributes only if it crosses the cut, with the coefficient of the allowed singleton. Each outgoing sum $`\sum_t b_{st}`$ equals $`\sum_{v\lt t} w_{vt}/n`$, and the sum internal to $S$ counts each internal pair with its full weight. This identity allows arbitrary concentration of selected pairs at specific holes.

The objective calculation from (10) at this fixed cutoff gives total mass

```math
\theta\left(\frac12\int g(u)\Phi(2a-u)\,du+o(1)\right). \qquad (18)
```

Apply the same two integrations by parts to the limiting normal tail, with $g$ compactly supported, and subtract its unweighted integral. The error inside parentheses tends to zero uniformly for bounded $a$ by subsequences. The within-row peak is at most $`(1/2+o(1))\beta`$ on $E$ by (4) and (9), and is zero elsewhere. Empty rows vanish. We prove that the collision peak is $`O_H(\beta/\sqrt n)`$, allowing constants to depend also on $`A_0`$.

## Keeping the decay in the minor estimates

Fix the $`N=m-2`$ outside rows of any collision at $j$. Use the original majority signs, $`e_c,k,y`$ from (5) regardless of permanent size. Define

```math
T=1+n\mathbb E_i(1-x_i)^2+\sum_c e_c .
```

Every normalized permanent used in (3), (5), (6) or their expansions, including the mixed minors in the last step of (6), satisfies

```math
|P|\le C_H \exp(-c T) \qquad (19)
```

for some $`c\gt0`$. We detail uniformity because it gives the power in (15).

These arrays omit boundedly many original rows and holes and have $`d+O(1)`$ repeated slots. In each row the entries have the form $`1+b_i`$ and $`z_{ic}-b_i`$ with the center chosen for either board size. Slot signs from replacing a whole column can be removed. The smaller center differs from the larger one by $`O(1/n)`$ per row even for two exceptional holes. Write $`T_0=n\mathbb E_i(1-x_i)^2`$ on the original array. Equation (7) at fixed width gives

```math
\sum_b(c_b-1)\le O_H(1)-c_0 T_0,\qquad
n\mathbb E_i b_i^2=O_H(1+T_0)
```

where $`c_b`$ are column mean squares in the minor. Indeed $`(x_i-d/n)^2\ge(1-x_i)^2/2-O(1/n)`$, omitting boundedly many rows changes $`T_0`$ by $`O(1)`$, and changing every entry in a row by $`O(1/n)`$ changes its squared norm by $`O(1)`$. Slot changes of bounded count have the same cost.

For nonzero permanent take the pair inequality from [the norm bounds](boxes.md) and choose disjoint pairs of holes and repeated slots, maximizing the sum $D$ of $`1-\tau^2`$. Pairing a random half of the holes as before and using the squared-distance argument of (5) yields $`\sum_c e_c\le C_H(1+T_0+D)`$. Restoring the omitted rows and holes adds only a bounded cost. Thus $`2\log|P|\le O_H(1)-c_0 T_0-D/2`$ proves (19), also valid for a zero permanent.

In what follows $`R_T`$ in an error bound denotes a possibly changing $`C_H e^{-c' T}`$ with $`c'\gt0`$. Multiplication by any fixed power of $T$ can be absorbed by reducing $`c'`$. We have $`k=O(\sqrt{nT})`$ because each denied majority hole is denied on at least half the rows. Also $`\mathbb E_i|b_i|=O_H(\sqrt{T/n})`$ for either size, and $`\mathbb E_i|x_i-x_\sigma|\le 2T/n`$.

Consequently the proofs of (5)–(6) with (19) give, now for all masks,

```math
\begin{aligned}
|Z_j-B_j|+|Z_j^*-B_j^*|&\le R_T/\sqrt n,\\[0pt]
|B_j'-(2y-u)B_j|&\le R_T/\sqrt n,\\[0pt]
|\mathbb E_i B_j^*(i,s,t)+B_j|&\le R_T(e_s+e_t+1/\sqrt n)
\quad(\sigma_s\ne\sigma_t).
\end{aligned}\qquad (20)
```

For the first line each slot replacement costs $`R_T(e_c+1/\sqrt n)`$ and the mean sign differs from one by $`2k/n`$. For the derivative put $`b_0=r(1+x_\sigma)-1`$ as before. We have $`|b_0|=O_H(\sqrt{T/n})`$ and $`b_0=(y-u)/\sqrt{2n}+O_H((1+T)/n)`$. On positive agreeing rows the difference $`V_i-(1+2b_0)H_{ic}=2(b_i-b_0)+2b_0 b_i`$ has absolute mean over those rows with the original denominator at most $`O_H(T/n)`$. Thus summing column replacements costs $`O(R_T)`$ before multiplication by $`-r'/r=O(1/\sqrt n)`$, including the terms $`O(k|b_0|)`$ times a bracket. The deletion estimate follows from the same two slot replacements and the bound $`O_H(e_s+e_t+\sqrt{T/n})`$ on the total center change in (6).

We also need the last line with absolute value **inside** the average. Compare the two smaller brackets deleting rows $i$ and $q$ for fixed $`s,t`$. If $`i\ne q`$, they differ in a single row. Expansion in that row bounds the difference by $`R_T`$ times the mean absolute difference of its entries. Averaging over $`i,q`$ gives at most $`R_T/\sqrt n`$, since mean absolute center offsets are $`O_H(\sqrt{T/n})`$ and the average fraction of differing hole signs is at most $`2\sum_c e_c/(n-2)`$. The triangle inequality with the last line of (20) gives

```math
\mathbb E_i |B_j^*(i,s,t)+B_j|\le R_T(e_s+e_t+1/\sqrt n)
\qquad(\sigma_s\ne\sigma_t). \qquad (21)
```

## All collision tests

Use the exact collision formula (11) with the two replacements in (16) and the map density $`\theta(w_a-g)`$. Pinning either special row or either excluded hole still gives zero in that summand. On the outside rows replace each literal test on the special row by the negative test denying exactly $`S=\{c:\sigma_c=-1\}`$.

As in (12), a row with only negative literals changes the evaluation of (16) only on pairs incident with a disagreement. The total count is at most $`nN\sum_c e_c`$. A row with a positive literal has at most one allowed singleton, so contributes at least $`(1-2/n)^2`$ to the sum of squared bias deviations $`\sum_i(1-x_i)^2`$ for large $n$. The number of such rows is $`O(T)`$ and one may charge all their pairs. The coefficient change per pair is bounded. By (19) the error in the sum times $`\gamma`$ is $`O(\gamma n^2 T R_T)=O_H(1/\sqrt n)`$.

Only opposite pairs now contribute. Each weight in (17) has modulus at most one, so (20)–(21) replace $`Z_j^*(i,s,t)`$ by $`-B_j`$ at total cost at most

```math
\gamma N R_T\left(n\sum_c e_c+\frac{kn}{\sqrt n}\right)=O_H(1/\sqrt n).
```

The remaining sum of weights is $`\theta kJ/n+O(mk^2+mn)`$ by (17). Here omitting the two pins costs at most $`2kn`$ and omitting pairs incident with $j$ costs at most $mn$. Hence the contribution before integration against $`g'`$ is

```math
-\gamma\frac{\theta k J}{n}B_j+O_H(1/\sqrt n)
=-\theta(a-y)B_j+O_H(1/\sqrt n).
```

Indeed $`\gamma J/n=\sqrt{2/n}(1+O(1/\sqrt n))`$ and (19) absorbs the factors of $T$ in $`k^2/n`$. Applying (14) with the unweighted part removed leaves only $`\theta/2`$ times the integral of $`g'((2y-u)B_j-B_j')`$ and errors $`O_H(1/\sqrt n)`$. This proves the collision estimate by (20). All constants were independent of $E$.

Finally apply the measure to any identity. Its mass (18) is at most

```math
\beta\left((1/2+o(1))\sum_{e\in E}Y_e+O_H(1/\sqrt n)X\right).
```

The integral in (18) differs from $`\Phi(a)`$ by at most the Gaussian mass outside $`[-H,H]`$. Choose $H$ large depending on $`\epsilon,A_0`$, then take $n$ large. Since $`F_1=\Phi(a)+o(1)`$ is bounded below and $`\beta C=F_1/r_0`$ with $`r_0\to1/2`$, this gives (15). There is no limit interchange requiring a rate uniform in $H$.
