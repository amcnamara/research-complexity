# Mixed averages from one inequality per basis vector

**Author candidate for [slack](../../../../../../OBLIGATIONS.md), 30 December 2026.** [Experiment](../../../../SPRINT.md) · [Proof inputs and attribution](#6-proof-inputs-and-attribution). Hand argument. Independent review and priority open.

## 1. Decision

For every real outer lift of width $b$ in the sprint, **every** simultaneous choice of atom preimages, every test and every label, the minimum normalized cost $\Gamma$ of the joint decomposition satisfies

```math
  \frac14\le \Gamma\le C\sqrt{\frac{b\ln(2b)}{m}} .                       \qquad (1)
```

One may replace $b$ on the right by the number of available inequalities with nonempty support on the label. Even requiring the replacement functions to vanish wherever the original slack vanishes on that label preserves the upper bound. Exactly $`d=m^2`$ slots suffice. This is an existence result with no computation or sampling charged to the lift. It also holds if availability requires vanishing on **all** lifted winners.

The proof uses pointwise information to bound a weaker moment cost. It does not bound the norm of pointwise recovery or of positive multipliers. At $p=m$ and $`b=O(m^{5/2}/\sqrt{\ln m})`$, (1) gives $`O(m^{3/4}(\ln m)^{1/4})`$. This leaves room for the necessary $`\Omega(\sqrt{m/\ln m})`$ from [Mixed readings, §4](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-184502-mixed-readings.md) at that width. There is no improvement here to the unconditional outer inequality count. The argument requires no norm premise and does not presume that a lift at that width exists.

### The minimizations

Keep the selector singles and pairs, the two banks of $m$ singles, all selector-bank products and all mixed products. In the [sprint](../../../../SPRINT.md) the projected binary hull is $P$. A polytope $`K\supseteq P`$ has the prescribed complete minimizing faces. Allow free equations, affine output and unbounded fibers. Choose one lift point per binary atom, fixed before any choice of the prescribed sides and words. A slot is available if its slack is zero at all chosen winners over all labels. Work at one label on the entire uniform space of two independent words $x,y$, including losers. Put $`Z=(2x-1)\otimes(2y-1)`$ in a fixed ordering. A slot's allowed set $R_i$ is the product of the two projections of its nonzero slack support, or in the stronger version just that support. Minimize

```math
  \Gamma=\frac1d\min\sum_i\|v_i\|_2\|f_i\|_{L^2},
  \qquad
  \sum_i v_i\,\mathbb E[f_i Z^\top]=I_d/4,\quad
  \mathrm{supp}(f_i)\subseteq R_i .                                    \qquad (2)
```

Allow one arbitrary signed scalar function and one vector per available slot, chosen jointly and anew per label and test. A minimum exists once feasible. Normalize nonzero functions to norm one and absorb their scales into the vectors, then restrict to a bounded cost sublevel in finite dimensions. The lower bound in (1) follows by trace since $`\mathbb E ZZ^\top=I_d`$ implies $`\|\mathbb E[fZ]\|_2\le\|f\|_{L^2}`$.

One can next minimize the worst cost over **one** common section. The possible patterns of zeros on finitely many atoms are finite even with unbounded fibers. The same bounds apply to that minimum or to a quantile over tests and labels. The convention in the brief takes $`\gamma=\max(1,\Gamma)`$. This is a fixed-description guarantee. Replacing inequalities or adding dummy variables is a separate operation.

## 2. From full ties to a matching problem

For any test the displayed linear readings

```math
 A_{ab}=X_aY_b-\sum_{j:B_j=X}q_{ja}s_jY_b
                 -\sum_{j:B_j=Y}q_{jb}s_jX_a
```

vanish at every winner and hence on the whole specified face. Here each product denotes a displayed coordinate. As in [Two banks, §2](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-181502-two-banks.md), perturb the loss in either sign of each reading. At sufficiently small magnitude the minimum stays zero on exactly the same face by finiteness of the vertices of $K$. LP duality represents each perturbed loss on the lifted feasible set by a nonnegative combination of inequality slacks. The optimum is attained and zero. All positive terms vanish at every lifted winner. Subtracting the two certificates and dividing by twice the step gives common reading vectors $g_i$ with $`A=\sum_i g_i F_i`$ pointwise on atoms, where $F_i$ is the actual slack. This also proves feasibility in (2), since the corrections are affine on each label.

At a fixed label take the alternating difference on $`(x,y),(1-x,y),(x,1-y),(1-x,1-y)`$. The affine corrections cancel, leaving $Z$ exactly. Write $`i\sim z`$ when one of these four pairs lies in $R_i$, for $z=Z(x,y)$. We have

```math
 z\in\mathop{\mathrm{span}}\nolimits\{g_i:i\sim z\}                       \qquad (3)
```

for every sign tensor. All that follows needs just (3), with the same $g_i$ over words, and the definition of adjacency. Write $B$ for the number of slots under consideration. Ignore empty sets. Necessarily $`d\le B\le b`$.

For $`S_i=\mathbb E[1_{R_i}ZZ^\top]`$ give an edge to $z$ the cost

```math
 c_i(z)=\sqrt{z^\top S_i^\dagger z}.
```

Use the inverse on the range and zero on its orthogonal complement. Adjacency puts either $z$ or $-z$ in the defining support, so $z$ is in the range. The function $`1_{R_i}Z^\top S_i^\dagger z`$ has moment $z$ and norm $`c_i(z)`$. It has minimum norm for that moment by orthogonality to every supported function of zero moment. Under uniform sampling,

```math
 \mathbb E \sum_{i\sim Z} c_i(Z)^2
 \le 4\sum_i\mathrm{tr}(S_i^\dagger S_i)\le 4Bd .                         \qquad (4)
```

Indeed, replace the orbit indicator by the four membership indicators and use invariance of the quadratic form under sign reversal.

Take a basis with columns $z_l$ of this type, indexed by $`1\le l\le d`$. Every subset has at least as many neighbors as elements by (3) and linear independence. Thus there is a matching to distinct slots. For a matching $\pi$, use the above function on $`\pi(l)`$ and as vector one fourth of the dual basis element. This gives (2) exactly. If the least singular value of the column matrix is at least $`a\sqrt d`$, then

```math
 \Gamma\le\frac{\sum_l c_{\pi(l)}(z_l)}{4a d\sqrt d}.                     \qquad (5)
```

A fixed good basis with independent uniform common coordinate sign flips in the two banks has uniform individual columns. Just (4), summation and Cauchy–Schwarz then give $`\Gamma\le\sqrt B/(2a)`$ for some realization. To save a factor of order $`\sqrt{m/\ln(2B)}`$ we make the basis less correlated and optimize its matching.

## 3. Sampling a basis with independent perturbations

We give the details because a single random transform of an orthogonal basis does not give independent columns. Let $`H=[h_1,\ldots,h_m]`$ be a sign matrix with singular values between $`\sqrt m/2`$ and $`2\sqrt m`$. Such matrices exist for all sufficiently large $m$ by input AH in §6 and the sum of squared singular values. For powers of two one can use the Sylvester matrix.

Independently multiply the rows of each of two copies of $H$ by uniform signs, obtaining columns $u_i$ and $w_j$. Conditionally on the two copies, form $d$ columns

```math
 z_{ij}=(r u_i+\xi_{ij})\otimes(r w_j+\eta_{ij}),
 \qquad r=1-2\rho ,
```

by independently flipping each of the $2m$ signs of each column with a fixed small probability $`0\lt\rho\lt 1/4`$. The displayed noises are centered, independent across all coordinates, banks and columns. Each full column comes from two independent uniform sign vectors **unconditionally**. Conditionally the columns are independent and each sign has point probabilities at most $`1-\rho`$.

**Basis estimate.** For a sufficiently small absolute fixed $\rho$, uniformly in the two copies, with probability tending to one the least singular value is at least $`\sqrt d/8`$.

Here is the random matrix input in the form used. For $N$ independent columns in $`\mathbb R^N`$ whose unit linear forms have $`\psi_1`$ norm at most $\delta$ and whose lengths are at most $`\delta\sqrt N`$ almost surely, their matrix has operator norm at most $`C_1\delta\sqrt N`$ except with probability $`2\exp(-c_1\sqrt N)`$. Divide by $\delta$ and apply input EC, Theorem 1 at equal sample size and dimension with both bounds one. Its deviation bound plus the bounded second moments of the scaled linear forms gives the claim. We use $`\|Y\|_{\psi_1}=\inf\{s\gt0:\mathbb E\exp(|Y|/s)\le2\}`$.

For clarity, for any one of the noise vectors $\xi$ or $\eta$, unit linear forms have $L^q$ norm at most $`C\epsilon\sqrt q`$ for $`q\ge2`$, with $`\epsilon=\ln(1/\rho)^{-1/2}`$. Indeed a centered entry $X$ has magnitude $`2\rho`$ or at most two, the latter with probability $\rho$. For $`|t|\le\ln(1/\rho)/4`$ Taylor's remainder gives $`\mathbb E e^{tX}\le 1+2t^2\rho e^{2|t|}\le\exp(C\epsilon^2t^2)`$ using $`\mathbb E X^2\le4\rho`$. For larger $`|t|`$ use $`e^{2|t|}\le \exp(8\epsilon^2t^2)`$. Multiply for a unit linear form, optimize the exponential tail on both sides, and integrate. For any matrix $W$ of Frobenius norm one,

```math
 \|\xi^\top W\eta\|_{L^q}
 \le C\epsilon\sqrt q\,\big\|\,\|W\eta\|_2\,\big\|_{L^q}
 \le C^2\epsilon^2 q .
```

Condition on $\eta$, then sum the squared row bounds by the triangle inequality in $`L^{q/2}`$. Expanding the exponential and using $`q!\ge(q/e)^q`$ gives $`\psi_1`$ bounds $`O(\epsilon)`$ and $`O(\epsilon^2)`$, respectively. Each noise length is at most $`4\sqrt{\rho m}`$ unless more than $`2\rho m`$ signs flip. The chance of any such failure over all vectors is at most $`2d e^{-\rho m/3}`$ by the binomial upper tail. For the matrix input truncate a column to zero on its own failure. This keeps independence and can only decrease the absolute linear forms. Use $`\sqrt\rho=O(\epsilon)`$.

For the columns $`u_i\otimes\eta_{ij}`$, the matrix factors through a block diagonal matrix with $m$ noise blocks $`[\eta_{ij}]_{j=1}^m`$, followed by the first copy of $H$ tensored with the identity. By the input at $N=m$ and a union bound its norm is $`O(\epsilon m)`$ with probability tending to one. The other single-noise term has the same bound by transposition of tensor factors and reordering. For $`\xi_{ij}\otimes\eta_{ij}`$ apply the input directly at $N=d$ for $`O(\epsilon^2 m)`$. The conditional mean matrix has least singular value at least $`r^2m/4`$. Fix $\rho$ small enough that subtracting all three error bounds leaves at least $`m/8`$. This proves the estimate.

## 4. How many edges leave a small set of slots?

Put $`L=\ln(2B)`$. For a set $T$ of column positions and a set $J$ of slots with $`k=d-|J|\gt0`$, count incidences of columns in $T$ to slots outside $J$, with multiplicity across columns. With probability tending to one, **simultaneously** for all such sets,

```math
 |T|k\ge C_2 dm L
 \quad\Longrightarrow\quad
 \#\{(l,i):l\in T,\ i\notin J,\ i\sim z_l\}
       \ge \frac{\rho |T|k}{32mL}.                                      \qquad (6)
```

Condition throughout on the two copies before perturbation. For any fixed subspace $V$ of codimension at least $s$ the chance one tensor belongs to it is at most $`2\exp(-\rho s/(2m))`$. To see this, write $`V_x=\{y:x\otimes y\in V\}`$. The span of $x$ with $`\dim V_x\gt m-s/(2m)`$ has dimension at most $`m-s/(2m)`$. Otherwise a basis chosen from those $x$ would give direct summands $`x\otimes V_x`$ of combined dimension greater than $`(m-s/(2m))^2\ge d-s`$ inside $V$. A sign vector lies in a subspace of codimension $u$ with probability at most $`(1-\rho)^u`$ by exposing the free coordinates first. Apply this to the exceptional span, then to $V_x$ for nonexceptional first vectors. This extends the fiber estimate in [Two banks, §3](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-181502-two-banks.md) to variable codimension and biased inputs.

A column touching at most $`q=\lfloor\rho k/(16mL)\rfloor`$ slots outside $J$ lies by (3) in one of at most $`(B+1)^q`$ fixed spaces of codimension at least $`k-q\ge k/2`$. Name the extra slots with padding. Its probability is at most $`2\exp(-3\rho k/(16m))`$. Failure of (6) needs at least half the positions in $T$ to do this. Independence gives a bound

```math
 2^{|T|}\left(2\exp(-3\rho k/(16m))\right)^{|T|/2}
 \le \exp(-\rho |T|k/(32m))
```

for $`k\ge C_2mL`$ with $C_2$ sufficiently large. Sum over at most $`2^d(B+1)^d`$ choices and increase $C_2$ if necessary. Since $`|T|\le d`$, the premise ensures this range of $k$.

By (4) and Markov, with probability at least $`3/4`$ the total squared edge cost is

```math
 M=\sum_l\sum_{i\sim z_l}c_i(z_l)^2\le 16Bd^2.                            \qquad (7)
```

Fix one realization satisfying (6), (7) and the basis estimate. These events need not be independent.

## 5. Optimizing the matching

Use a minimum total cost assignment to distinct slots and write $`c_l=c_{\pi(l)}(z_l)`$. There are real prices $`p_i\ge0`$, zero on unused slots, and numbers $a_l$ satisfying

```math
 a_l-p_i\le c_i(z_l) \quad(i\sim z_l),\qquad a_l-p_{\pi(l)}=c_l .
```

This is ordinary rectangular assignment duality. The row sums equal one and the slot sums are at most one. To see integrality, fill the deficits by dummy rows of cost zero and use the permutation decomposition of a doubly stochastic matrix, which preserves forbidden zeros. LP duality and complementary slackness on the original rectangular problem give the prices.

Let $s$ be a median among the $d$ **matched** prices. For $`t\gt0`$ let $h$ count positions with $`c_l\gt 2t`$. Each such position has $`a_l\gt s+t`$ or $`p_{\pi(l)}\lt s-t`$. If $`h\gt0`$, one of the following gives a set $T$ of rows and a set $J$ of slots such that **every** incident edge from $T$ to the complement of $J$ costs more than $t$ and $`|T|(d-|J|)\ge hd/4`$.

* If at least half qualify by the first test, take them as $T$ and let $`J=\{i:p_i\gt s\}`$. This uses $`|J|\le d/2`$ and zero prices off the matching.
* Otherwise $`s-t\gt0`$ by nonnegativity. Take all rows with matched price at least $s$ as $T$ and $`J=\{i:p_i\ge s-t\}`$. Now $`|T|\ge d/2`$, $`d-|J|\ge h/2`$ and $`a_l\ge s`$ on $T$.

Consequently if $`h\ge 4C_2mL`$, (6) forces

```math
                 M\ge \frac{\rho h d t^2}{128m L} .                    \qquad (8)
```

Sort the matched costs in decreasing order. On the first $`\min(d,\lceil4C_2mL\rceil)`$ positions their sum is at most $`O(\sqrt{M mL})`$ by Cauchy–Schwarz. At each later position $u$ the cost is at most $`2\sqrt{128M mL/(\rho u d)}`$ by letting $t$ increase to half that cost in (8). Since $`\sum_{u=1}^d u^{-1/2}\le 2\sqrt d`$, the same sum bound holds on the rest. Insert (7) in (5) with $`a=1/8`$ to get

```math
 \Gamma\le O\left(\frac{\sqrt{Bd^2 m L}}{d\sqrt d}\right)
         = O\left(\sqrt{B L/m}\right).
```

For the finitely many smaller $m$ the elementary version after (5) suffices. Each sign cube spans, so take any sign basis in each bank and allow the absolute constant in (1) to increase. This finishes the proof for arbitrary $p$. All sampling is internal to the existence argument. Neither the lift nor the section depends on it.

## 6. Proof inputs and attribution

* **AH · EXTERNAL-PUBLISHED.** Alexeev, Jasper and Mixon, [v2, 18 August 2026, Theorem 1, p. 2](https://arxiv.org/pdf/2511.14653v2#page=2), [BLMS 58 (2026), e70525](https://doi.org/10.1112/blms.70525). The minimum condition number of a square sign matrix of order $m$ is at most $`1+m^{-\alpha}`$ for some fixed positive $\alpha$ and all sufficiently large $m$. Only a constant bound is needed.
* **EC · EXTERNAL-PUBLISHED.** Adamczak, Litvak, Pajor and Tomczak-Jaegermann, [v3, 30 October 2012, Theorem 1, p. 2](https://arxiv.org/pdf/1012.0294v3#page=2), [C. R. Math. 349 (2011), 195–200](https://doi.org/10.1016/j.crma.2010.12.014). At equal dimension and sample size $N$, independent vectors with unit linear forms of $`\psi_1`$ norm at most one and length at most $`\sqrt N`$ have empirical second moment within absolute operator distance of its expectation except with probability at most $`2e^{-c\sqrt N}`$. We use the independent, possibly nonidentical version, with no isotropy assumption. Both AH and EC enter (1) through §3. The cited arXiv statements were inspected, without auditing the proofs or establishing identity of editions.
* **Prior operations.** The leverage sum is standard. Compare [Drineas et al., v2, Definition 1 and footnote 1](https://arxiv.org/pdf/1109.3843v2#page=2) on row norms and deficient rank. [Ramamoorthy and Rashtchian, v1, Theorem 2](https://arxiv.org/pdf/1910.11921v1#page=7) concern Hamming distance of binary rank-one queries to a fixed space over the two-element field. Here the spans are real and the exceptional columns draw from a prescribed list of arbitrary real vectors. The mixed moment constraint permits one new function per incident slot. Neither the leverage identity nor that rigidity result supplies the simultaneous assignment in `3–5. The [parent survey](../../../../../cost-of-cancellation/PRIOR-ART.md) compares numerical slack and zeros. We discard the multiplier values altogether after (3).
* **Project inputs.** [Two banks](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-181502-two-banks.md) at `8e7b3be30e7f21f022d82383f89a891b633d44c5` supplies the readings and the fiber argument, rederived in the forms needed above. [Mixed readings](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-184502-mixed-readings.md) at `29c0c5cb148a9b95a744984604b98397a033c986` supplies the comparison lower bound under stability. [Available slots](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-190002-available-slots.md) at `906ca09701e3abdc9e94008b06079043e27dddc1` optimizes over changed lifts. Its auxiliary coordinates have no role in (1).
* **Search limits.** On 30 December the local programs and semantic indices were queried for mixed readings, sparse representations of outer products, rank-one rigidity, leverage scores, empirical covariance and assignment. The offline academic graph included arXiv 316 through 29 December, S2AG CS 10 November and Crossref links July 2026. Reference and citation probes of the arXiv and published identifiers for AH, EC, the leverage and rigidity papers had substantial gaps. Neither AH nor EC resolved to a local S2AG ID in those probes. The primary statements above were checked online. No priority determination.
