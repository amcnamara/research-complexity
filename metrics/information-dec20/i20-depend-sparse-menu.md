# Fixed mixtures retain the logarithmic factor at bounded total interaction

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [One proposal at bounded mean](i20-depend-sparse.md) at `0d358e498` · [Fixed mixtures at linear mean](i20-depend-menu.md) at `cbbfd9b74` · [Upper example](i20-depend-moment.md) at `f337fc455`. Author proof with partial formal checks. Independent verification and priority remain open. Class obligations are unchanged.

## Result

On $r$ visible binary triples let $P$ be positive. Use natural logs. Every full conditional $`p_i`$ has

```math
\min_u p_i(u)\ge s\gt 0,\qquad |\Delta_i|\ge d\gt 0,\qquad \Delta_i=\sum_u \pi(u)\log p_i(u),\quad \pi(u)=(-1)^{|u|}.
```

Here $`|u|`$ counts ones. The contrast sign may depend on every other triple. Write $`w_{ij}(x)`$ for the maximum absolute mixed difference of $`\log P`$ over two choices each of triples $`i,j`$, with their joint exterior fixed at its actual value in $x$. Assume $`\mathbb E_P W\le1`$ for $`W=\sum_{i\lt j} w_{ij}`$.

For any **fixed** $K$, every mixture $Q$ of $K$ visible pairwise Gibbs laws satisfies

```math
\log\max_x P(x)/Q(x)\ \ge\ L=\log\sum_x P(x)^2/Q(x) \ \ge\ \Omega_{s,d,K}(\sqrt{r\log r}).
```

Each component has arbitrary unary and pair factors of the visible bits, with no restrictions on graph or strength. Only the component label is latent. There are no computation or representation bounds. At $`s=1/28`$, $`d=\log(25/16)`$ the [folded example](i20-depend-moment.md) attains this order for both log costs with one uniform component. The stronger result here concerns a **bounded total** budget. Under a linear budget the [smaller order](i20-depend-smooth.md) is possible. No sharp dependence on growing count is claimed.

There are two ingredients. First, on a product of triples, small parity perturbations change **every quadratic threshold probability** by little, uniformly in the dimension and coefficients. Second, a random sweep constructs two such product experiments while retaining control of their full target densities and likelihood tails. The threshold comparison is made separately for each proposal component. No stability of the winning label is assumed.

## Product threshold lemma

Given $`s\gt 0`$ and $`\epsilon\gt 0`$, there is $`\delta_0(s,\epsilon)\gt 0`$ with the following property. Let $`\mu=\prod_i p_i`$ on any number of triples have atom floor $s$ in each factor. Take $`\nu=\prod_i q_i`$ with

```math
q_i(u)=p_i(u)+\delta e_i\pi(u),\qquad e_i\in\{-1,1\},\qquad 0\lt \delta\le\delta_0\le s/2 .
```

For every quadratic polynomial $g$ in the individual visible bits, including its constant,

```math
|\nu(g\ge0)-\mu(g\ge0)|\le\epsilon. \qquad (1)
```

We give details since a statement for independent fair bits does not directly handle the within-triple dependence. All implicit constants in this lemma may depend on $s$.

### Block coordinates and moments

Use an orthonormal basis of the centered degree-at-most-two functions on each triple under $`p_i`$, beginning with a basis for the centered linear functions. Denote the resulting six coordinates by $`Z_i`$. Each has mean zero also under $`q_i`$, since parity annihilates every function omitting a bit. Under $`p_i`$ the covariance is the identity, and under $`q_i`$ it lies between $`(1-\delta/s)I`$ and $`(1+\delta/s)I`$ by the density ratio. Thus

```math
g=m+\sum_i a_i^\top Z_i+\sum_{i\lt j}Z_i^\top B_{ij}Z_j .
```

Only the linear coordinates enter cross terms, a property preserved when fixing any blocks. Distinct block supports are orthogonal under either product or a hybrid of them. Write $`\sigma^2`$ for the sum of squared nonconstant coefficients, the variance under $`\mu`$. The mean remains $m$ and variance is at most $`4\sigma^2`$ under every hybrid, including replacing some vectors by independent standard Gaussian vectors. For each $i$ let $`I_i`$ be the sum of squares of the coefficients involving that block. Then

```math
J=\sum_i I_i\le2\sigma^2 .
```

For use below, the fourth moment of any such polynomial is bounded by a constant times the square of its second moment under $`\mu`$ or a hybrid with standard Gaussian vectors. Indeed for a centered linear form $U$ in one vector, $`\mathbb E U^4\le C_s(\mathbb E U^2)^2`$ by the atom floor or the Gaussian formula. Expansion and Cauchy–Schwarz give $`\mathbb E(a+U)^4\le(a^2+C'_s\mathbb E U^2)^2`$ for a scalar $a$, with $`C'_s\ge1`$. Apply this inequality conditionally to the last vector in an orthonormal basis. If $`g=g_0+\sum_j Z_j^{\mathrm{last}}g_j`$ then

```math
\|g\|_4^2\le\left\|g_0^2+C'_s\sum_j g_j^2\right\|_2 \le\|g_0\|_4^2+C'_s\sum_j\|g_j\|_4^2 .
```

Induction weights each squared coefficient by at most $`(C'_s)^2`$ since at most two blocks occur. For a hybrid involving $`q_i`$ one may first orthonormalize those vectors with respect to that law.

### Regular and nearly constant cases

A constant is immediate. Otherwise normalize $`\sigma=1`$ here. For a smooth bounded function $`\phi`$ with bounded first three derivatives, changing from $`\mu`$ to $`\nu`$ one vector at a time costs at most

```math
|\mathbb E_\nu\phi(g)-\mathbb E_\mu\phi(g)|\le O_s(\delta)\|\phi''\|_\infty .
```

Indeed write $`g=g_0+U_i`$ where $`U_i`$ comprises the terms involving $i$. The constant and linear Taylor terms cancel for fixed other vectors. The absolute measure difference in that block is at most $`(\delta/s)p_i`$. The remaining second-order bound costs at most $`O_s(\delta I_i)\|\phi''\|_\infty`$ after averaging, by the hybrid covariance estimate.

If $`\max_i I_i\le\eta`$, replacing the $`\mu`$ vectors by standard Gaussian vectors gives

```math
|\mathbb E_\mu\phi(g)-\mathbb E\phi(g_{\mathrm G})| \le O_s(1)\|\phi'''\|_\infty\sum_i I_i^{3/2} \le O_s(\sqrt\eta)\|\phi'''\|_\infty .
```

Now the second Taylor terms match too. The third absolute moments of the omitted terms are bounded by the fourth moment estimate and their variances $`I_i`$.

For completeness the Gaussian polynomial of variance one has interval probabilities at radius $`h\le1`$ bounded by $`O(\sqrt h)`$. Diagonalize its quadratic part to obtain, up to a constant, $`\sum_j(\alpha_j G_j^2+\beta_j G_j)`$ for independent standard normals, with $`\sum_j(2\alpha_j^2+\beta_j^2)=1`$. By the Gaussian integral the inverse fourth power of the absolute characteristic function at $v$ is

```math
\prod_j\left[(1+4\alpha_j^2 v^2) \exp\left(\frac{2\beta_j^2v^2}{1+4\alpha_j^2v^2}\right)\right]\ge1+2v^2,
```

using $`\exp(x)\ge1+x`$. Majorizing the interval about $z$ by $`e^{1/2}\exp(-(g_{\mathrm G}-z)^2/(2h^2))`$ and using its Gaussian Fourier integral bounds the probability by

```math
O\left(h\int_{\mathbb R}e^{-h^2v^2/2}(1+2v^2)^{-1/4}\,dv\right)=O(\sqrt h).
```

Sandwich the indicator of $`[0,\infty)`$ between two smooth cutoffs differing only on $`[-h,h]`$, with derivatives of order $j$ bounded by $`O_j(h^{-j})`$ by rescaling. Both laws therefore differ from the Gaussian threshold probability by at most

```math
O_s(\sqrt h+\sqrt\eta/h^3+\delta/h^2).
```

Choose $h$ small, then $`\eta`$ small and finally $`\delta`$ small to make the discrepancy between the two laws at most $`\epsilon/3`$. This includes atoms at the threshold. Separately, without normalizing, if $`\sigma^2\le\kappa\mathbb E_\mu g^2`$ and $g$ is nonconstant, Chebyshev around the common mean bounds the discrepancy by $`5\kappa/(1-\kappa)`$. Choose $`\kappa`$ small enough for the same conclusion.

### Bounded number of restrictions

It remains to reach these cases on most paths. Stop if constant, if $`\max_i I_i\le\eta\sigma^2`$, or if $`\sigma^2\le\kappa\mathbb E_\mu g^2`$. Otherwise reveal a block of largest influence under $`\mu`$. Recompute quantities at each node. The conditional expectation of the next $J$ equals $`J-I_i`$. Indeed an incident two-block term becomes a one-block term with the same expected squared coefficient, a one-block term at $i$ becomes constant, and cross terms with earlier coefficients have mean zero. Hence, counting stopped nodes as zero for this estimate, expected active $J$ after $D$ queries is at most $`(1-\eta/2)^D J_{\mathrm{root}}`$.

For the terminal polynomial write $Y$ for its second moment under the remaining $`\mu`$ factors. On still active paths $`Y\le J/\kappa`$. Thus by choosing $D$ fixed and sufficiently large, $`\mathbb E[Y\mathbf1_{\mathrm{active}}]\le\mathbb E_\mu g^2/2`$. The full $`\mathbb E Y`$ equals $`\mathbb E_\mu g^2`$, and $`\mathbb E Y^2\le\mathbb E_\mu g^4\le O_s(1)(\mathbb E_\mu g^2)^2`$. By Cauchy–Schwarz at least a fixed positive fraction stop, uniformly from any starting node. Repeat a bounded number of rounds to make the unstopped mass at most $`\epsilon/3`$. The resulting tree depth $`D_*`$ depends only on $`s,\epsilon`$. Couple the two products along this tree. A query while paths agree has disagreement probability at most $`4\delta`$. Further reduce $`\delta_0`$ to ensure $`4D_*\delta_0\le\epsilon/3`$. On common stopped leaves the two conditional threshold probabilities differ by at most $`\epsilon/3`$. This proves (1).

## A sweep with controlled exceptional mass

Return to $P$ and take a fixed $`\delta`$ from (1) with $`\epsilon=1/(4K)`$. Let $`b=1/s`$, and define the conditional scores

```math
S_i(x)=e_i\pi(x_i)/p_i(x_i),\qquad e_i=\mathrm{sign}(\Delta_i).
```

As in the [signed-score calculation](i20-depend-mean.md#charging-changes-of-sign), $`|S_i|\le b`$, $`\mathbb E_i S_i=0`$ and changing $j$ changes $`S_i`$ by at most $`Cw_{ij}`$, with constants hereafter depending only on $`s,d,K`$. For the last claim the log atoms change by at most $`w_{ij}`$ and a sign flip requires $`4w_{ij}\ge2d`$. Set

```math
A=r^{1/4},\qquad t=\frac1{1024b}\sqrt{\frac{\log r}{r}},\qquad \rho=t/\delta .
```

For large $r$, $`\rho\lt 1`$. Draw a uniform permutation of the blocks independently of $`X_0\sim P`$. At each position refresh its block independently with probability $`\rho`$, otherwise leaving it unchanged. Given a refresh, use the **current** conditional plus $`\delta e_i\pi`$, recomputing the sign at that exterior. Let $`X_k`$ be the state after step $k$. For a fixed order let $`J_k`$ denote its first $k$ indices and put

```math
T_k(x)=\prod_{i\in J_k}(1+tS_i(x)).
```

We show that one can delete a total path mass $`o(1)`$ so that, for each order, the prefix laws on paths still surviving have densities at most $A$ against $P$. All surviving laws below are subprobability laws, without renormalization. The estimate on total loss averages over the order.

### A fixed prefix

For any deterministic set of indices $J$, write $`T_J(u)=\prod_{i\in J}(1+uS_i)`$ and $`h_a(v)=av/(a+v)`$. The [capped product estimates (3) and (4)](i20-depend-sparse.md#doubling-time-controls-the-cap-loss) give uniformly

```math
\mathbb E_P h_A(T_J(t))^2\le 2r^{1/32}. \qquad (2)
```

Indeed their proof uses only centered row scores, the bound $b$, variation at most $`Cw_{ij}`$ and at most $r$ factors. To recall the argument, the derivative of the capped product is bounded above by the sum of $`S_i h_a'(U_i)U_i`$ over $J$, where $`U_i`$ omits factor $i$. This follows by monotonicity of $`h_a'`$ for either sign of $`S_i`$. Freezing $`x_i`$ in the multiplier gives zero mean and costs $`O(au\mathbb E W)`$ summed, by its log-input Lipschitz bound $a$. Thus $`\mathbb E h_{A^2}(T_J(2t))\le1+O(A^2t^2)`$. The pointwise comparison $`T_J(t)^2\le r^{1/32}T_J(2t)`$ and $`h_A(v)^2\le h_{A^2}(v^2)`$ prove (2).

### One step and the two deletions

Start with density one. Suppose after step $`k-1`$ the surviving density is $`f\le\min(U,A)`$, where $`U=T_{k-1}`$. For the next index $i$ the new density before deletion is

```math
f^+=(1-\rho)f+\rho(1+\delta S_i)\mathbb E_i f .
```

This follows by summing the unchanged exterior mass and using the ratio of the refreshed conditional to the old one. Since $`0\le1+\delta S_i\le2`$ we have $`f^+\le2A`$. Moreover

```math
f^+\le T_k+2\rho\,\mathrm{osc}_i\min(U,A) \le T_k+C\rho A t\sum_{j\in J_{k-1}}w_{ij}. \qquad (3)
```

Here $`T_k=(1+tS_i)U`$. The final inequality uses the Lipschitz bound $A$ of the capped input as a function of $`\log U`$, and $`|\log(1+tu)-\log(1+tv)|\le2t|u-v|`$ for scores.

Delete the entire mass at $`T_k\ge A`$ as a first crossing. Elsewhere delete only the surplus above $`T_k`$, by thinning at each state. The second deletion summed over steps is at most $`O(\rho A t\mathbb E W)=o(1)`$ by (3). The induction holds for every order.

### Crossings and earlier prefixes

A fixed-prefix bound alone cannot be summed over all possible first hits. We compare a hit to many preceding prefixes. First, along a path up to and including its deletion step, the cumulative change in earlier log factors caused by subsequent refreshes is at most

```math
Ct\sum_{k\ \mathrm{reached}}\mathbf1_{\mathrm{refresh\ at}\ k} \sum_{j\in J_{k-1}} w_{ij}(X_{k-1}), \qquad i\text{ the index at step }k .
```

Its expectation is $`O(t\rho A\mathbb E W)=o(1)`$, since the current refresh coin is independent of the previous surviving state. Except on mass $`o(1)`$ this sum is at most one. It then bounds $`|\log T_l(X_k)-\log T_l(X_l)|`$ simultaneously for all $`l\le k`$ reached.

Second, for **fixed** $x$ and fixed $`J_k`$, the first $l$ entries of the uniform order sample without replacement from the $k$ log factors. Each lies in $`[-2bt,2bt]`$. For $`1\le l\lt k`$, the [Hoeffding bound for sampling without replacement, Proposition 1.2](https://arxiv.org/pdf/1309.4029#page=2) gives

```math
\Pr\left(\log T_l(x)\lt \frac{l}{k}\log T_k(x)-\frac{\log A}{10}\ \middle|\ J_k\right) \le\exp\left(-\frac{2(\log A/10)^2}{l(4bt)^2}\right)\le r^{-8}.
```

The exponent bound follows by inserting $`l\le r`$ and our choice of $t$. For the actual reached $`X_k`$ the pre-deletion density for each order is at most $`2A`$. Thus the joint probability of any such failure at a reached step is at most $`2Ar^2r^{-8}`$. This domination is essential because the current state can depend on the order.

At a crossing at step $k$ outside both exceptional events, every $l$ with $`0.9k\le l\lt k`$ satisfies

```math
\log T_l(X_l)\ge0.8\log A-1\ge0.75\log A
```

for sufficiently large $r$. A crossing requires $`k\ge20`$ for large $r$, since $`2btk\ge\log A`$. Therefore the sum of $`1/l`$ over the indicated earlier steps is at least $`1/20`$. At every fixed $l$, the surviving probability of $`T_l(X_l)\ge A^{3/4}`$, even conditional on the order, is bounded by

```math
A\,P(T_l\ge A^{3/4})\le 8A\,r^{1/32}/A^{3/2}=8r^{-3/32}
```

by (2) and $`h_A(A^{3/4})\ge A^{3/4}/2`$. Summing these probabilities with weights $`1/l`$ costs $`O(r^{-3/32}\log r)=o(1)`$. This bounds all first crossings up to a factor 20 and the exceptional mass. The claimed deletion bound follows.

## Return to independent rows

Write $`x=X_0`$, and $S$ for the set of refreshed indices. Ignore deletions when defining the original experiment, so $S$ is independent of $x$. Define $`Y_\delta`$ by independently drawing each refreshed letter from the conditional plus $`\delta e_i\pi`$ **at the initial exterior**. Outside $S$ keep $x$. Define $`Y_0`$ with the unshifted conditionals at the same initial exteriors. In both cases these are product experiments conditional on $`x,S`$. The unshifted sequential sweep without deletions preserves $P$ exactly. It needs no cap or deletions.

For either sweep, couple each draw to its initial-exterior counterpart with minimal disagreement, using fresh randomness. This gives the required independent initial-exterior draws even conditional on the order and all the refresh coins. For the shifted sweep the coupling is made on the original process, continuing after a deletion if necessary. On paths surviving until the current refresh at $i$, the disagreement probability is at most

```math
C\sum_{j\ \mathrm{previously\ refreshed}}w_{ij}(X_{\mathrm{before}\ j}).
```

Indeed telescope the changes in the conditional probabilities, including any sign flips. Each term uses the two-block exterior at that earlier update. The same expression bounds the error in the log target increment for a refresh with matching draws. The exact increment uses the current conditional log ratio between the new letter and the initial letter at $i$. Replacing it by the initial conditional log ratio costs at most twice the sum of the mixed differences.

The expected sum of these bounds over reached refreshes is $`O(A\rho^2\mathbb E W)=o(1)`$. For each ordered-in-time pair drop the survival requirement after the earlier pre-update state. Both refresh coins then contribute a factor $`\rho`$, and that state has subdensity at most $A$. Each unordered pair is used once. Thus the coupling fails with probability $`o(1)`$ including deletions, and for either parameter $`\gamma\in\{0,\delta\}`$,

```math
\log P(Y_\gamma)=\log P(x)+\sum_{i\in S} \big(\log p_i((Y_\gamma)_i)-\log p_i(x_i)\big)+o_P(1), \qquad (4)
```

with conditionals on the right at $x$. Here the error converges to zero in probability. Also for every event $E$ on output words alone,

```math
\Pr(Y_0\in E)\le P(E)+o(1),\qquad \Pr(Y_\delta\in E)\le A P(E)+o(1). \qquad (5)
```

The exceptional mass in (5) is uniform over events.

## One threshold per component

Put $`m=r\rho=\Theta_{s,d,K}(\sqrt{r\log r})`$ and let $`H=H(x,S)`$ be the conditional mean of the main expression on the right of (4) in the unshifted experiment. The shifted mean increases by $`\delta\sum_{i\in S}|\Delta_i|\ge\delta d|S|`$. All summands are bounded in terms of $s$. By binomial concentration $`m/2\le|S|\le2m`$ with probability tending to one. Conditional Chebyshev and (4), with $`a=\delta dm/16`$, now give

```math
\Pr(\log P(Y_0)\le H+a)=1-o(1),\qquad \Pr(\log P(Y_\delta)\ge H+7a)=1-o(1).
```

Write $`R_j`$ for the component laws. Assume first all are positive. The event $`\log R_j(Y_0)\ge H+3a`$ has probability $`o(1)`$ for each $j$. Indeed outside the preceding exceptional mass it requires $`R_j(Y_0)/P(Y_0)\ge e^{2a}`$, whose probability is at most $`e^{-2a}+o(1)`$ by (5) and normalization. Conditional on $`x,S`$, the event tests a quadratic polynomial of the refreshed bits against a fixed threshold. Apply (1) before averaging over the initial data, obtaining

```math
\Pr(\log R_j(Y_\delta)\ge H+3a)\le 1/(4K)+o(1).
```

Consequently with probability at least $`3/4-o(1)`$ **all** components, hence their mixture, have log density below $`H+3a`$ while $`\log P(Y_\delta)\ge H+7a`$. By (5),

```math
P(\log(P/Q)\ge4a)\ge 1/(2A),\qquad L\ge4a-\log(2A).
```

Since $`\log A=o(m)`$ this proves the result. The bound is uniform in positive component parameters, so limits with zeros follow by approximation on the finite space. A zero of $Q$ gives infinite cost. The winning component can vary arbitrarily across the two experiments.

## Comparison and checks

[Diakonikolas et al., Theorem 1](https://arxiv.org/pdf/0909.4727#page=2) use decision trees to regularize polynomial thresholds on independent fair bits. The proof of (1) uses a related influence decrease, with different block laws, a second-moment stopping criterion and a direct comparison to the perturbed product. The [previous interval bound](i20-depend-menu.md) yields only square-root length under this mean assumption. The [previous tilt argument](i20-depend-sparse.md) relies on vanishing alternating log contrast of a single proposal. Here the shift is used to construct the two comparable experiments. The dependence on $K$ in the tree and the permitted shift leaves growing counts open.

[Lean](i20-depend-sparse-menu.lean) checks the one-step domination in (3) given an oscillation bound, and the harmonic occupancy inequality given the number and locations of earlier steps. Pinned Lean 4.19.0 at trust zero reports only standard axioms. The product lemma, stopping and coupling steps, and asymptotics are handwritten.

[Exact checks](i20-depend-sparse-menu.py) cover 72 ordered sweeps of a three-triple sign-changing example with mean interaction below one, including positive surplus deletions and first crossings at small test caps. The binary parity representation splits each parity atom uniformly across its four preimages. A separate visible-bit example checks all 12 cuts of a quadratic field with a million-unit term. Its means match, but its largest threshold probability difference is $`1/128`$. Exact threshold invariance would be false. The tests exercise finite identities without certifying the limiting estimates.

Run from the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20/i20-depend-sparse-menu.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-sparse-menu.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
