# Cost on almost every fixed weight slice

This strengthens [the patch estimate](patches.md) for the **continuous** box. It uses grids of arbitrary precision and then uniform volume. The argument applies to the same physical rows even if the dictionary and the chosen group at every sample are decided after seeing all prices. The lower bound concerns one representation. No access to a cheap lift of the addition is assumed.

## Finite statement

Use the parent, fractional tests and groups of (26)–(28). Replace the signs by a uniform product of $L$ levels per ordinary weight, with $L\ge2$. In each coordinate the normalized weights $`X_{aj}/v`$ lie in $[1-\delta,1+\delta]$ and are separated by at least $\delta/L$. The levels can be different lists at different coordinates. Choose amounts at $\star$ as in (28) independently of the level vector. Write $X$ for the sampled matrix, $h=p_0q_0$, and $J$ for the number of group labels available. For $0\lt\rho\lt1$ and $a\ge0$ assume
```math
 P_0=\lceil\rho p_0/2\rceil\ge2,\qquad
 a/(1-\rho)\le\ln L-1 .                                             \qquad (32)
```
Put
```math
 \eta=\frac{\delta}{4\mathrm e}\exp(-a/(1-\rho)),\qquad
 \gamma=\frac{P_0}{p_0}\eta,\qquad K_1=\ln(4096rP_0/\gamma).
```

**Author bound.** Except on a fraction at most $4J\exp(-ah)$ of weight matrices $X$, one has
```math
 \boxed{\displaystyle
 \sum_{\ell=1}^r\big(1+\mathcal I_{X}(A;B_\ell)\big)
 \ge c\,\rho^4\eta^2\,t_0p_0q_0/K_1^3 .}                            \qquad (33)
```
Here $\mathcal I_X$ means mutual information in the experiment at **that one matrix**, over the independent selector choices alone. In particular the left side is at most $r(1+\mathcal H_X(\Gamma))$. The exceptional set may depend on the group assignment. For fixed dictionaries one can minimize the left side separately at each matrix before applying (33). Thus outside a set with the same bound, **every** available assignment at the given matrix meets it. The same holds for minimizing the entropy upper bound.

## Correlations surviving restriction to a cell

For fixed $A$ partition the $L^h$ matrices by their label. A cell of size at least $L^h\exp(-ah)$ is called large. Use the uniform law on such a cell. Order positions by columns then rows. Let $Z_u$ be the level index at position $u$, in increasing weight order. The deficits
```math
 d_u=\ln L-\mathcal H(Z_u\mid\text{past})
```
are nonnegative and sum to at most $ah$ by the chain rule. At least $\rho h$ positions have $d_u\le a/(1-\rho)$, also when $a=0$.

At a fixed past take an integer median $m_u$ of $Z_u$. Define $\xi_u$ to be $-1$ below the median and $1$ above, and a value in $[-1,1]$ at equality making the conditional mean zero. This is possible by the median inequalities. Writing $x_u$ for the normalized weight, one has
```math
 \mathbb E[\xi_u x_u\mid\text{past}]
       \ge (\delta/L)\mathbb E[|Z_u-m_u|\mid\text{past}].
```
Indeed subtract the value of the median level. To estimate the absolute deviation, at this past put $`s=\mathbb E|Z_u-m_u|`$. Add independent uniform noise on $[-1/2,1/2]$ to the integer variable at the fixed past. The density is constant on disjoint unit intervals, so its differential entropy equals the original discrete entropy. Its mean absolute deviation from $m_u$ is at most $s+1/4$. Relative entropy to the Laplace density with center $m_u$ and scale $s+1/4$ yields
```math
 \mathcal H(Z_u)\le \ln(2\mathrm e(s+1/4)).
```
For clarity, the relative entropy inequality follows by integrating $\ln y\le y-1$ against the first density with $y$ the ratio of the second to the first on its support. Average the last bound over the past, using concavity. At each indicated position the averaged conditional entropy is at least $\ln L-a/(1-\rho)\ge1$. Thus the average deviation at each indicated position is at least $L\exp(-d_u)/(2\mathrm e)-1/4\ge L\exp(-d_u)/(4\mathrm e)$. Consequently
```math
             \mathbb E[\xi_u x_u]\ge\eta .                           \qquad (34)
```

The vector $\xi$ has the same unit subgaussian bound needed for (23) in [the contrast proof](../dense-mixtures/contrast.md). Condition backwards, since every entry has conditional mean zero and lies in an interval of length two. Also $\mathbb E[\xi_u x_w]=0$ for earlier $w$. These facts retain the triangular structure without a binary assumption on the input weights.

## From good diagonals to many physical rows

At least $\rho q_0/2$ columns have at least $P_0$ positions satisfying (34), by counting all good positions. Fix such a column $j$ and select $P_0$ good rows $U_j$ in it. Work at one $\star$ selector within this cell. Condition a uniform query $S$ on its bits outside $U_j$. These query bits are independent of the matrix sampled on the cell. Correlate (28), now using the actual levels, with $\xi$ restricted to the selected positions of column $j$. The resulting left side is
```math
  y(S)=y_{\rm known}+\frac\gamma{P_0}C{\bf1}_{S\cap U_j},\space
 \qquad C_{ac}=\mathbb E[\xi_{aj}x_{cj}]/\eta\quad(a,c\in U_j).       \qquad (35)
```
The matrix is upper triangular with diagonal at least one. The first vector is fixed under the remaining query choices. The constant fractional offset vanishes. The right side has the positive representation (24) of the parent proof with coefficient sum at most two. Each active normalized row function $f_\ell$ has mean $m_\ell$ and full correlation vector $v_\ell=\mathbb E[f_\ell\xi]/m_\ell$ of squared norm at most $2\ln(1/m_\ell)$ by the same exponential tilt.

Here are details of the subset count to make the changed parameters explicit. Put $P=P_0$ in this paragraph only. Call a row heavy if $m_\ell\ge\gamma/(4096rP)$ and informative for $j$ if also the norm restricted to $U_j$ in column $j$ is at least $`\tau=\gamma/(65536\sqrt{K_1})`$. Let $k=\lfloor P/(256K_1)\rfloor$.

* Removing light rows costs at most $\gamma/(1024\sqrt P)$ in norm since every rescaled coefficient before multiplying by the mean is at most two. Heavy rows have full norm at most $`\sqrt{2K_1}`$.
* If at most $k$ informative rows contribute, record their indices and round their coefficients after multiplying by the means down to multiples of $`\gamma/(4096P^2\sqrt{2K_1})`$. The norm error is at most $\gamma/(4096\sqrt P)$. The other heavy contributions are twice a convex combination of vectors of norm below $\tau$ and zero. Record $k$ indices approximating by twice the sample mean. The expected squared error of independent sampling is at most $4\tau^2/k$, giving an error at most $\gamma/(1024\sqrt P)$ for some choice when $k\ge1$. Use zero when $k=0$, since then $P\lt256K_1$.
* There are at most $\exp(6K_1 k)$ records, allowing padding. The rounded alphabet including indices has size at most $`1+r(1+8192P^2\sqrt{2K_1}/\gamma)\le e^{5K_1}`$ and the other at most $`r+1\le e^{K_1}`$. Total error is below $\gamma/(64\sqrt P)$. After subtracting $`y_{\rm known}`$, specify the at most $P/256$ positions with error at least $\gamma/(4P)$ and their bits. This costs at most $`256^{P/256}(1+2/256)^P\le 2^{P/8}`$ possibilities, by the binomial expansion. All other bits are determined backwards from (35) since the two predictions differ by at least $\gamma/P$. Thus at most $`2^{P/2}`$ subsets of the $P$ positions have so short an informative list.

For the uniform query the expected number of positive informative contributions is therefore $\Omega(P_0/K_1)$, also after averaging the outside bits. Each heavy row is informative in at most $2K_1/\tau^2$ columns since their selected coordinates are disjoint. Taking the union across columns for each query gives
```math
 \sum_{\ell\ \mathrm{active}}\Pr_S[B_\ell(i,S)=1]
       \ge c_2\rho^4\eta^2p_0q_0/K_1^3 .                              \qquad (36)
```
Here two factors of $\rho$ come from the retained positions and columns, and two from $\gamma^2$.

For each tuple $A$, cells below the threshold cover at most a fraction $J\exp(-ah)$ of matrices. Except on a fraction at most $4J\exp(-ah)$ of matrices, therefore, the conditional probability over $A$ of a small cell is at most $1/4$. At any remaining fixed matrix the expected number of $\star$ selectors times the large-cell indicator is at least $t_0/4$. Apply the masked-array relative entropy argument after (30) entirely at this matrix. The mask still refers to activity anywhere within the cell. Summing (36) proves (33).

## Continuous volume and patch counts

Take independent uniform ordinary weights in the indicated intervals. Partition each interval into $L$ equal parts and condition on the relative offset within each part. This is a mixture of grids satisfying the spacing condition. Use fixed choices of the small amounts at $\star$ and, for example, half splits inside the other free blocks. For the actual patch test all admissibility conditions $w\in N_T(f)$ are closed polyhedral conditions on the weights at each tuple. A minimum over assignments from fixed dictionaries is measurable by finiteness, since it depends only on which of those conditions hold. Thus (33) for the **minimum** transfers with the same exceptional volume fraction. This argument requires no regularity of optimal multipliers. For arbitrary abstract groupings the finite form needs no measurability assumption either.

Write $J_F(X)$ for the least number of parent patch cones covering the sampled fractional prices over the given matrix. Use $J=J_F$ in the exceptional fraction. The left side of (33) can be bounded above by $r(1+\ln J_F(X))$ by choosing such a cover. In particular assume $p_0,q_0,t_0=\Theta(n)$, $b=O(D\log D)$ and $`\delta\ge c_0 n^{-\zeta}`$ for some fixed $0\le\zeta\lt1/2$ and $c_0\gt0$. For any fixed $\lambda$ with $0\le\lambda\lt1/2-\zeta$, suppose
```math
                          J_F\le n^{\lambda h}.
```
Then for **every** fixed $0\lt\epsilon\lt1-2\zeta-2\lambda$,
```math
 \ln J_F(X)\ge n^{1-2\zeta-2\lambda-\epsilon}
 \quad\text{except on volume fraction }\exp(-\Omega(h\ln n)).       \qquad (37)
```
Indeed choose constants $a_0\gt\lambda$ and $\rho\gt0$ small enough in excess and size respectively that $2a_0/(1-\rho)\lt 2\lambda+\epsilon/2$. Use $a=a_0\ln n$ and $L=n^2$. Then $K_1=O(\log n)$, and (33) gives the claim, absorbing $\log^4 n$ and constants. The same exponent bounds the minimum patch entropy from below. With $J_F=\exp(O(h))$, one may instead choose $a$ a sufficiently large constant and $\rho=1/2$ to get $\Omega(\delta^2 n/\log^4 n)$ when this diverges, except on fraction $\exp(-\Omega(h))$.

Consequently at fixed contrast, having only polynomially many parent patches needed per matrix on even an inverse-polynomial volume fraction requires $`J_F\ge n^{(1/2-o(1))p_0q_0}`$ at counting size. This conclusion concerns **one** parent, including a simultaneous intersection with the other selectors already fixed. Different parent contacts have disjoint sets of projected patches by (2). The conclusion remains conditional. A count of the necessary patches at fixed matrices alone can still be paid at counting size. At much smaller contrasts the numerical estimate loses force. The exact rank and incidence tests in [the pair argument](branches.md) and [the coordinate count](coordinates.md) have no contrast threshold.

## Combining different simultaneous intersections

Choose $p=q=\Theta(n)$ and $t=\Theta(n)$. Reserve $t_0=\lfloor n/\ln n\rfloor$ selectors with free payload and order all the rest by alternating orders. There are
```math
 N=(p!q!)^{t-t_0}=n^{tm-o(n^2)}
```
distinct parents by [the order count](counts.md), here with $h=(p-1)(q-2)$. Formula (37) still holds. The additional $\ln n$ in the denominator from reducing $t_0$ is absorbed by the fixed exponent slack. Every parent patch determines its parent by (2), and its lifted preimage is determined by the subset of tight inequalities. Therefore
```math
                     \sum_F J_F\le 2^b.                              \qquad (38)
```
The sum is over this family only. The auxiliary domain inequalities used in the certificates add nothing to (38).

For example take $t=n/2+O(1)$ and $p=q=n/4+O(1)$, at fixed contrast. If $b\le(1/4+o(1))n^2\log_2 n$, then for any fixed $0\lt\epsilon\lt1$, outside a fraction $\exp(-\Omega_\epsilon(n^2\ln n))$ of pairs of a uniform parent and a uniform ordinary weight matrix,
```math
                           \ln J_F(X)\ge n^{1-\epsilon}.              \qquad (39)
```
Indeed set $\lambda=\epsilon/4$ in the patch threshold. The fraction of parents above it is at most $`2^b/(Nn^{\lambda h})`$. Apply (37) with exponent slack $\epsilon/2$ to the rest. Any covers on a slice, even using different patches at every tie, must meet the bound. The minimum entropy version holds too.

Conversely, at fixed contrast suppose on at least an inverse-polynomial fraction of these parent and matrix pairs the fractional tests can be covered by polynomially many parent patches per pair, with uniform polynomial bounds. For general balanced $t,p=q$ one obtains
```math
           b\ \ge\ (tm+pq/2-o(n^2))\log_2 n .                        \qquad (40)
```
Indeed one can assume $b=O(D\log D)$ along a violating sequence. For every fixed $0\lt\lambda\lt1/2$ the small-patch parents with $`J_F\le n^{\lambda h}`$ contribute exponentially little to the specified event by (37). Count the others by (38) and take $\lambda$ arbitrarily close to $1/2$. At $t=3n/7+O(1)$ and $p=q=2n/7+O(1)$ this gives leading coefficient $2/7$ in units of $n^2\log_2 n$. This improvement over the elementary order count is conditional. The equations do **not** show that such inexpensive covers of slices exist.

The two finite steps of balancing a tie and bounding the median correlation are formalized in [Median.lean](Median.lean). The entropy, sparse representation and geometric arguments are outside that formal coverage.
