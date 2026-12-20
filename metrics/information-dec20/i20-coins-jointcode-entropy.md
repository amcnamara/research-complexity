# An entropy inequality equivalent to a joint coding gain

**COINS · i20-coins-jointcode · 20 December 2026.** This is an existence reduction for the [joint exponent comparison](i20-coins-jointcode.md) at `5eac42daf`. It removes the protocol, the auxiliary, the prior and the two budgets from the test. In the reverse direction the experiments and budgets can change. The reduction also proves that input and channel zeros are **inessential** for any strict positive-exponent gain.

## A test with two arrays

Use nonempty finite alphabets for $`X,Y,Z`$ and arbitrary finite real arrays $`f(x,y),g(x,z)`$. All logs are in bits. For parameters $`t,\lambda\gt0,\ t+\lambda\lt1`$ put

```math
\begin{aligned} W(q)&=H(X\mid Y,Z)+\lambda H(Z\mid X)+t[H(Y)-H(X)],\\ \Psi(f,g)&=\sup_{k\ge1,\,q}\frac{W(q)+\mathbb E_q\sum_{j=1}^k[f(X_j,Y_j)+g(X_j,Z_j)]}{k}. \end{aligned}\qquad (1)
```

In $W$ use the whole words of length $k. There is no auxiliary. The law $q$ on the three words is unrestricted. Concatenation makes the supremum over lengths a limit. On a pair of problems, add the two scores at each site and use the same parameters. Denote this by $`\Psi_{12}`$ and write $`\Psi_i`$ for each individual value. Always $`\Psi_{12}\ge\Psi_1+\Psi_2`$ by independent repetition.

**Equivalence.** The following existence statements are equivalent.

1. Some pair of independent finite iid experiments has $`0\lt E_{\rm j}\lt E_{\rm s}`$ at some common wire and seed budgets. Here $`E_{\rm j}`$ allows one joint code and $`E_{\rm s}`$ allows independent codes with any split, scoring their actual joint overlap. Alice sees inputs only, Bob alone sees the observations and produces the reusable reports after one message. Only the input-report pair TV is scored.
2. The same happens with strictly positive input priors, observation channels and target channels.
3. There are arrays and parameters as in (1) with $`\Psi_{12}\gt\Psi_1+\Psi_2`$.

In (3) the violation must beat the two **regularized** individual suprema. A strict improvement over one-site values is insufficient. This result leaves the existence of a violation open.

## A scalar price

Use $`G,d,T,c`$ from [the signed exponent formula (1)](i20-coins-jointcode.md#protocols-and-prices). They are calculated on a trial law on whole words and a finite auxiliary, with no factorization imposed. For one experiment let

```math
C(\alpha,b,\gamma)=\inf_{k,q}\frac{\alpha G+(1-\alpha)T+b d+\gamma c}{k},\qquad 0\le\alpha\le1,\quad 0\le\gamma\le1-\alpha,\quad 0\le b-\gamma\le\alpha . \qquad (2)
```

For two experiments $`C_{12}`$ uses a single joint law. For either joint or separate coding, the exponent is the maximum over these parameters of

```math
C_{12}-bR-\gamma S\quad\text{or respectively}\quad C_1+C_2-bR-\gamma S. \qquad (3)
```

Indeed take the closure of the attainable vectors $`(G,d,T,c)/k`$ with finite costs. This is compact by finiteness of reference alphabets and their least positive entries, using entropy bounds independent of auxiliary size. It is convex by concatenating independent blocks with their own auxiliaries and approximating any length fraction. For separate trials take the sum of the two sets, since block lengths can be synchronized by repetition. Apply the affine map to the four entries in [the signed maximum](i20-coins-jointcode.md#protocols-and-prices) at normalized budgets. The minimum of their maximum is the maximum weighted minimum over probability vectors on those entries. For instance, separate the compact convex image from the open orthant where all entries are strictly below the minimum. Any separating functional is nonnegative by unboundedness below of that orthant. Normalize its weights to sum to one. The four weights are $`\alpha-b+\gamma,b-\gamma,1-\alpha-\gamma,\gamma`$, proving (3).

**For testing a strict gap** one may take

```math
0\lt\gamma\lt b\lt\alpha,\qquad \alpha+\gamma\lt1 .\qquad (4)
```

To see this, first run (3) with each trial restricted to $`d\ge0`$. The exponent is unchanged by [auxiliary thinning](i20-coins-jointcode.md#signed-information-differences). The restricted attainable sets remain convex after closure. If $`b\ge\alpha`$, discarding the auxiliary minimizes the weighted price at fixed $`XYZ`$ law because $G$ rises by at most $d$ while both $`d,c`$ go to zero. With constant auxiliary, $G$ equals the input-observation cross entropy minus $`H(Y)+H(X\mid Y,Z)`$. It and $T$ are superadditive under marginalization to the factors, giving scalar additivity. If $`\gamma=0`$ and $`b\le\alpha`$, the two mixed-history bounds on $`G,G+d`$ and the bound on $T$ in [the extraction identities (2)](i20-coins-jointcode.md#what-would-have-to-survive-splitting) give scalar additivity. Indeed for any $`b\le\alpha`$, discarding a negative-$d$ auxiliary weakly improves (2) since the change is at most $`(\alpha-b)d-\gamma c`$. Thus in this range restricted and unrestricted scalar minima agree, also after extracting the histories.

At a maximizing separate weight a strict exponent gap requires $`C_{12}\lt C_1+C_2`$ with those restricted prices. The preceding cases rule out $`b\ge\alpha`$ and $`\gamma=0`$. Continuity in the weights follows from compactness. Perturbing into (4) preserves a strict scalar gap, with both kinds of minima now agreeing.

### Removing zeros

Strict scalar gaps at weights (4) and strict exponent gaps in (3) survive replacing each reference prior and each channel row by its mixture with a uniform law of sufficiently small fixed weight $`\eta`$. For clarity, for (2) we use the unrestricted formulation and for (3) the original signed maximum without restrictions on $d$.

In one direction any old finite-cost trial still works, with both divergences increasing by at most $`O(k\eta)`$ by domination of the old references. Conversely take trials within $o(1)$ normalized cost of the smoothed minima at arbitrary block lengths. Their two divergences divided by $k$ are bounded uniformly in $`\eta`$. This follows from bounded normalized information terms and the strictly positive coefficients of both divergences in (4), or from the maximum bounding both in the exponent test. Thus both normalized cross entropies are bounded. The mean fraction of sites with an input-observation or input-report pair outside the old support is $`O(1/\log(1/\eta))`$, since any such cell has smoothed reference probability $`O(\eta)`$.

Replace each offending triple by a fixed supported triple and keep the auxiliary. The normalized cross entropies against the old references after repair are at most the smoothed ones plus $o(1)$ by convergence on the finite positive cells and the small replaced fraction. Every entropy of a word tuple, also conditional on the auxiliary, changes by $`o(k)`$ uniformly. Describe the edit mask in at most $`k h_2(e)`$ bits of entropy for mean fraction $e$, then the new letters at cost $`O(ke)`$, and reverse roles for the other inequality. This proves the required lower semicontinuity for both coding prices and the scalar. The argument applies to the joint references and separately to the two marginal trials. In particular statement 1 implies statement 2.

## Removing the auxiliary

Fix (4) and set $`t=1-b/\alpha,\ \lambda=\gamma/\alpha`$. For a pair of one-site margins $`m=(m_{XY},m_{XZ})`$ sharing an input marginal, write $`\ell(m)`$ for the sum of their cross entropies against $`\pi A,\pi B`$ weighted by $`\alpha,1-\alpha`$, respectively. Define

```math
F(m)=(\alpha-b+\gamma)H_m(X)+b H_m(Y)+(1-\alpha-\gamma)H_m(X,Z).
```

Let $`\mathcal K`$ be the closure of the pairs $`(m,w)`$ obtained from a single unrestricted law on three words by pooling the one-site margins uniformly over positions and putting $`w=W(q)/k`$ from (1). This is compact and convex by concatenation. For positive references,

```math
C=\min_{(m,w)\in\mathcal K}\{\ell(m)-F(m)-\alpha w\} . \qquad (5)
```

For the lower bound, at block length $k$ expand the numerator in (2). It is exactly

```math
k\ell(m)-F(m_{\rm block})-\alpha\mathbb E_U W(q_{X,Y,Z\mid U}),
```

where $`m_{\rm block}`$ uses the actual two word-pair margins. This follows by expanding $G$ as in the extraction proof, writing $`d=H(X)-H(Y)-H(X\mid U)+H(Y\mid U)`$ and $`c=H(X,Z)-H(X)-H(Z\mid X,U)`$. By subadditivity and concavity $`F(m_{\rm block})\le kF(m)`$. Averaging over the conditional laws gives a pair in $`\mathcal K`$.

For attainment, repeat any fixed raw block law independently many times. Permute all sites uniformly together in the three words, putting the permutation in the trial auxiliary. This keeps the conditional $W$ per site unchanged. Each unconditional word in the three entropies of $F$ is uniform given its empirical distribution, and that distribution converges in probability to the pooled law by the law of large numbers on blocks. The log size of each type class per letter differs from its empirical entropy by $o(1)$ uniformly. This proves convergence to $`F(m)`$ per site, giving (5) by closure. This operation constructs a trial law in the exponent formula. It sends no free permutation in an operating protocol.

### A scalar gap gives arrays

Suppose $`C_{12}\lt C_1+C_2`$ for positive references. For each factor choose an optimizer $`(m_i^*,w_i^*)`$ in (5). All three distributions entering $F$ are positive there. If any had a zero cell, mixing in a small fraction $v$ of a full-support law would increase $F$ by at least a positive constant times $`v\log(1/v)`$ minus $`O(v)`$. The positive entries change their entropy contributions by only $`O(v)`$, as do the linear terms. This contradicts optimality.

Thus $`F_i`$ has an affine tangent $`L_i`$ at $`m_i^*`$. Concavity gives $`F_i\le L_i`$ everywhere. By the directional derivative at the minimum along each segment in $`\mathcal K_i`$,

```math
C_i=\min_{\mathcal K_i}\{\ell_i(m)-L_i(m)-\alpha w\}.
```

Choose arrays with $`\mathbb E_m(f_i+g_i)=(L_i(m)-\ell_i(m))/\alpha`$. This is possible because the functional is affine in the two pair laws, including a constant. Then $`C_i=-\alpha\Psi_i`$. In the product, cross entropies add on taking margins and $`F_{12}\le F_1+F_2\le L_1+L_2`$. Equation (5) therefore gives $`C_{12}\ge-\alpha\Psi_{12}`$. This proves statement 3.

### Arrays give a scalar gap

Conversely take a strict violation in statement 3. Use $`\alpha=1/2,\ b=\alpha(1-t),\ \gamma=\alpha\lambda`$, which obey (4). Fix a single finite joint raw block law with score exceeding $`\Psi_1+\Psi_2`$. Mix in a sufficiently small amount of a full-support law to make its pooled marginal laws $`m_i^*`$ positive and retain strictness. Let $`L_i`$ be the corresponding tangents of $`F_i`$. Choose positive references making

```math
\ell_i(m)-L_i(m)=-\alpha\mathbb E_m(f_i+g_i)+a_i \qquad (6)
```

for constants $`a_i`$. Explicitly, write $`L_i(m)-\alpha\mathbb E_m(f_i+g_i)`$ as the expectation of $`u(x,y)+v(x,z)`$. Take $`A_x(y)\propto 2^{-u(x,y)/\alpha}`$ and $`B_x(z)\propto 2^{-v(x,z)/(1-\alpha)}`$, with respective row normalizers $`D_x,E_x`$. Take $`\pi(x)\propto D_x^\alpha E_x^{1-\alpha}`$. In the weighted cross entropy the conditional normalization terms cancel against the input term, as required. Hence $`C_i\ge a_i-\alpha\Psi_i`$ by (5).

For the product repeat the joint raw block independently. Permute all sites in factor one together and independently permute all sites in factor two together, storing both permutations in the auxiliary. The conditional $W$ per pair is unchanged because every whole-word tuple in it undergoes a bijection. Each pair of factor words appearing in $`F_{12}`$ is now uniform on the **product** of its two type classes given their types. The pooled entropy argument thus gives exactly $`F_1(m_1^*)+F_2(m_2^*)`$ per pair in the limit, whether or not the types are correlated. Cross entropies are unchanged. Substituting (6) at tangency gives $`C_{12}`$ at most $`a_1+a_2`$ minus $`\alpha`$ times the chosen joint score. This is strictly below $`C_1+C_2`$.

## From scalar gap to a positive exponent gap

A gap at a common weight does not by itself give a gap of the maxima in (3). We balance the two divergence costs by adjoining independent experiments to the first factor. Both additions below have scalar prices that add exactly to that of **any** other experiment. Indeed each has a deterministic observation or deterministic report. In [the mixed extraction (2)–(3)](i20-coins-jointcode.md#what-would-have-to-survive-splitting) choose the order with nonpositive last loss. All four entries decrease weakly under splitting, so any weighted price (2) adds by taking infima and using independent trials in reverse. In particular each addition's own scalar minimum is attained at one site, by splitting its repetitions.

**Positive difference.** Take a fair bit input, a fair erasure observation and the identity report. Necessarily $`Z=X`$. Write $`D_X=D(q_X\Vert\pi)`$, $`D_A=D(q_{Y\mid X}\Vert A\mid q_X)`$. Its one-site scalar objective is

```math
D_X+\alpha D_A+bH(X\mid Y)+(\alpha-b)\big[I(Y;U\mid X)+H(X\mid U,Y)\big].
```

Take $`U=X`$ to minimize the last term to zero. At a minimizing input-observation law, the input is nonconstant since a point costs at least one and the original law costs $`b/2`$. Also $`D_A\gt0`$. Otherwise reduce the common erasure probability slightly below one half, leaving the input fixed. The conditional input entropy decreases to first order at positive speed, while the divergence cost increases only quadratically. Thus at this minimizer $`G-T=D_A\gt0`$.

**Negative difference.** Use constant observation and binary input of bias $`\epsilon`$ towards one. The report is zero at input zero and fair at input one. In a minimizing law write $`v=\Pr(X=1), w=\Pr(Z=1)`$. The all-zero report with original input and constant auxiliary costs $`(1-\alpha)\epsilon`$. Hence $`v\gt0`$ because $`-\log(1-\epsilon)`$ exceeds this. Also $`v\to0`$ as $`\epsilon\downarrow0`$ by the bound on $`D_X`$. Now

```math
G=D_X+I(X;Z\mid U),\qquad T=D_X+v(1-h_2(w/v)).
```

Comparing to the all-zero report at the **same** input law gives

```math
b w\log(1/v)\le b I(X;Z)\le \alpha I(X;Z\mid U)+b I(X;U)+\gamma c\le(1-\alpha)v h_2(w/v).
```

The first inequality uses $`X=1`$ whenever $`Z=1`$. Thus $`w/v\to0`$ and $`G-T\le v(h_2(w/v)/\alpha-1)\lt0`$ for sufficiently small fixed $`\epsilon`$.

**Balancing.** Choose a finite joint trial whose normalized scalar price is strictly below the two individual infima added, with $`d\ge0`$ by discarding a negative auxiliary as above. Form $N$ independent copies of that whole block, grouping them into one new experiment per factor. If its original difference $`G-T`$ is nonzero, append to the first experiment copies of the opposite-sign addition with its scalar minimizing trial. Use the nearest nonnegative integer count to balance the two differences. Now $`|G-T|`$ on the combined joint trial is bounded independently of $N$, while its scalar advantage over the sum of the new individual minima grows at least linearly in $N$. Indeed grouping $h$ iid sites as a single letter scales each scalar infimum by exactly $h$, since every trial can be repeated to reach a multiple of $h$. The added experiments contribute their exact scalar prices on both sides.

Use the total $`R=d,\ S=c`$ of this combined trial per new letter, both nonnegative. The signed joint maximum on that trial is $`\max(G,T)`$, at most $`|G-T|`$ above its scalar price less $`bR+\gamma S`$. The separate exponent is at least the sum of the scalar minima less the same charges by (3). Taking $N$ large proves a strict operational gap.

If the joint exponent there is zero, scale both budgets continuously down towards zero. The exponents are continuous by (3), and are nondecreasing on this path. At zero budgets they agree by [the zero-wire control](i20-coins-jointcode.md#what-would-have-to-survive-splitting). Their common value is at least the original strictly positive separate exponent. An intermediate joint value strictly between zero and that original separate exponent gives statement 1. The positive-reference perturbation then gives statement 2 as well. This finishes the equivalence.

## Boundary of the test

The parameters strictly inside the triangle in (1) are essential to this reduction. On $`t=0`$ both conditional entropies are subadditive across the factors by the chain rule and dropping conditioning. On $`\lambda=0`$ and $`0\le t\le1`$ take the mixed histories $`Y_2,X_1`$. The difference $`H(Y)-H(X)`$ telescopes into $`H(Y_1\mid Y_2)-H(X_1\mid Y_2)+H(Y_2\mid X_1)-H(X_2\mid X_1)`$, and $`H(X\mid Y,Z)`$ splits with an upper bound using the same histories. Each conditional score is bounded by its own supremum. Thus neither edge gives strictness. A strict gain at $`t+\lambda=1`$ would persist inside by continuity, since the normalized entropies are uniformly bounded.

For a falsification of additivity it now suffices to give **one finite joint law** and two upper bounds valid for all lengths in (1), beating their sum. For an equality proof it suffices to show the reverse inequality for every two arrays, allowing full redesign over arbitrary lengths in each individual supremum. This issue is independent of whether zero exponent always yields vanishing TV.

## Checks

[Lean](i20-coins-jointcode-entropy.lean) checks the weighted identity behind (5), the negative sign test and the balancing inequality in `JointEntropy.weighted`, `rare` and `balance` using `propext`, `Classical.choice` and `Quot.sound`. [Python](i20-coins-jointcode-entropy.py) checks 18,750 entries for the normalization in (6), 340 independent permutation examples and 741 dual weights.

It also checks explicit controls at $`\alpha=1/2,b=1/4`$. For the positive addition, changing the uniform-input erasure probability to $`3/8`$ gives divergence below $`1/16`$ and strictly improves the scalar cost. For the negative addition use $`\epsilon=2^{-256}`$. If $`v\ge2^{-64}`$, the bound $`D_X\ge v(\log(v/\epsilon)-2)`$ from $`h_2(v)\le v\log(1/v)+2v`$ would contradict the trial upper bound. Thus $`w/v\le1/32`$ by the displayed comparison, and $`h_2(1/32)\lt1/2`$. The variational identities, entropy arguments and limits remain handwritten. Independent review and priority are open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-jointcode-entropy.py
python3.13 -B metrics/information-dec20/i20-coins-jointcode.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-jointcode-entropy.lean)
```
