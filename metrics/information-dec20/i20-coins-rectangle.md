# A rectangle converse at subexponential report overlap

**COINS · i20-coins-rectangle · 20 December 2026.** For every strictly positive finite observation channel, the [rectangle bounds](i20-coins-regular-support.md) at `0d4159ffd` survive subexponential overlap at **all** message and seed rates. For an invariant experiment with uniform reports and transitive allowed pairs this gives an exponential strong converse for the full region. We also retain the input-report law in the rectangle mixture, which sharpens the necessary condition for nonsymmetric targets.

## Claim

Fix finite channels $`A_x(y)\gt0`$ and $`B_x(z)`$, prior $`\pi`$, and $`E=\{(x,z):B_x(z)\gt0\}`$. The inputs are iid. Alice sees only the input word. Bob alone sees independent observations from the respective input rows of $A$. They have independent private coins and a uniform independent shared seed. Alice sends one fixed-length message without feedback. Bob emits a reusable report before any questions. Overlap is one minus TV on the input-report pair relative to the iid law $`\pi(x)B_x(z)`$, after averaging observations and coins.

Write $`h_A(v)=H_{vA}(X\mid Y)`$. Suppose overlap is $`2^{-o(n)}`$ along a subsequence with limiting upper bounds $R$ for message and $S$ for seed in bits per site. There is a finite mixture of pair laws $D$ with

```math
\mathbb E D=\pi B,\qquad \mathrm{supp}(D_X)\times\mathrm{supp}(D_Z)\subseteq E \quad\text{for every used component}.
```

It satisfies

```math
\begin{aligned} R&\ge h_A(\pi)-\mathbb E h_A(D_X),\\ R+S&\ge h_A(\pi)-\mathbb E h_A(D_X) +H_{\pi B}(Z\mid X)-\mathbb E H_D(Z\mid X). \end{aligned}\qquad (1)
```

The components need not be product laws. Upper bounding their conditional entropies by log report support sizes gives the earlier rectangle bounds. For subexponential **minimum** row overlap, impose this test for every fixed prior. Failure for even one fixed prior forces exponential decay, since any failure of such decay would give a subsequence as above.

## Restoration and refinement

It suffices to start from [the zero-exponent condition (8)](i20-coins-tiltexponent.md#comparisons-and-the-zero-exponent-boundary) at `046d6e073`, denoting blocks by bold letters and its auxiliary by $J$. In particular the divergences of $`\mathbf X,\mathbf Y`$ and $`\mathbf X,\mathbf Z`$ from their respective iid references are $`o(n)`$, and

```math
I(\mathbf Y;J\mid\mathbf X)+I(\mathbf X;\mathbf Z\mid J,\mathbf Y)=o(n).
```

The charges $`I(\mathbf X;J\mid\mathbf Y)`$ and $`I(\mathbf X;J\mid\mathbf Y)+I(\mathbf Z;J\mid\mathbf X)`$ are bounded by $`nR+o(n)`$ and $`n(R+S)+o(n)`$. These hypotheses hold directly on the normalized lifted common mass, including when the seed is tilted. In particular the $`\mathbf X,\mathbf Z`$ law lives on allowed pairs at every site.

As in [observation restoration](i20-coins-endpoint-overlap.md#restore-the-observations) at `09c1a6897`, adjoin $`\mathbf W`$ with law $`A^{\otimes n}_{\mathbf X}`$ given $`\mathbf X,J`$. Use sequential maximal coupling to $`\mathbf Y`$ given $`\mathbf X,J`$, independently of the report conditional on these variables and $`\mathbf Y`$. The conditional observation divergence is $`o(n)`$ by the preceding hypotheses. Thus the expected number of edits is $`o(n)`$ by Pinsker and the chain rule. Both $`H(\mathbf W\mid\mathbf Y),H(\mathbf Y\mid\mathbf W)`$ are $`o(n)`$ by describing their positions and values. The message charge changes by $`o(n)`$ on replacing $`\mathbf Y`$ with $`\mathbf W`$ by the chain rule. Moreover

```math
I(\mathbf X;\mathbf Z\mid J,\mathbf W)\le H(\mathbf Y\mid\mathbf W)+I(\mathbf X;\mathbf Z\mid J,\mathbf Y)=o(n).
```

Factor $`A=CL`$ with both matrices positive. Specifically for small fixed $`\delta\gt0`$ take $`L(t,w)=(1-\delta)1_{t=w}+\delta/|\mathcal Y|`$ and $`C_x(t)=(A_x(t)-\delta/|\mathcal Y|)/(1-\delta)`$. Draw $`\mathbf T`$ by the posterior of this product factorization given $`\mathbf X,\mathbf W`$ using fresh randomness. The analyst alone uses this refinement. Then

```math
\begin{aligned} I(\mathbf X;J\mid\mathbf T)&\le I(\mathbf X;J\mid\mathbf W),\\ I(\mathbf X;\mathbf Z\mid J,\mathbf T)&\le I(\mathbf X;\mathbf W,\mathbf Z\mid J,\mathbf T) = I(\mathbf X;\mathbf Z\mid J,\mathbf T,\mathbf W) \le I(\mathbf X;\mathbf Z\mid J,\mathbf W). \end{aligned} \qquad (2)
```

Indeed $`J,\mathbf X,\mathbf T,\mathbf W`$ form a Markov chain in that order. The last inequality uses the conditional independence of $`\mathbf T,\mathbf Z`$ given $`\mathbf X,J,\mathbf W`$.

## The mixed history

At site $i$ use $`U_i=(J,X_{\lt i},T_{\gt i})`$. It supplies no side letter to the real encoder. Given $`X_i,U_i`$ the channel to $`T_i`$ is exactly $`C_{X_i}`$. The past refined observations provide no additional input information because their inputs are given. Thus

```math
H(\mathbf X\mid J,\mathbf T)=\sum_i H(X_i\mid U_i,T_i),\qquad \sum_i b_i:=\sum_i I(X_i;Z_i\mid U_i,T_i)\le I(\mathbf X;\mathbf Z\mid J,\mathbf T)=o(n). \qquad (3)
```

For the inequality expand in input order and drop the past observations and all other reports only from the entropy conditioned on the reports.

Set $`P_i=\mathcal L(X_i\mid U_i)`$. For fixed $z$ let $`F_i=P_i\{x:(x,z)\notin E\}`$. The posterior forbidden mass given $`U_i,T_i`$ is at least $`a F_i`$ for $`a=\min_{x,t}C_x(t)\gt0`$ by Bayes. If one replaces the conditional joint pair by its independent margins given $`U_i,T_i`$, its forbidden mass is at most $`b_i\ln 2`$ on average. Indeed divergence in bits to this replacement equals $`b_i`$ and the true forbidden probability is zero, so the replacement's forbidden mass is at most $`1-2^{-b_i}`$. Therefore

```math
a\mathbb E[F_i 1_{Z_i=z}]\le b_i\ln 2. \qquad (4)
```

We must separate the observation used by the history from that driving the report. For $`\mathbf X,J`$ fixed, let $g$ be the probability of $`Z_i=z`$ conditional also on $`\mathbf W`$. It can depend on the **whole input** in this analysis. The conditional joint law of $`\mathbf T,\mathbf W`$ is a product of positive pairs. By the product bound below, for fixed $`K\ge1`$ depending only on $`C,L`$,

```math
\mathbb E[F_i g\mid\mathbf X,J]\ge (\mathbb E[F_i\mid\mathbf X,J]\Pr(Z_i=z\mid\mathbf X,J))^K .
```

Here $`F_i`$ depends on the refined vector alone once the input and auxiliary are fixed. The left side equals the conditional expectation of $`F_i 1_{Z_i=z}`$ by construction of the refinement.

Sample $`\mathbf Z'`$ by the report law given $`\mathbf X,J`$ independently of the observation variables given those data. Write $`D_i=\mathcal L(X_i,Z'_i\mid U_i)`$. Its input marginal is $`P_i`$. Averaging the preceding bound and using Jensen and (4) gives

```math
\mathbb E[F_i(D_i)_Z(z)]\le (b_i\ln 2/a)^{1/K}. \qquad (5)
```

This bound tends to zero averaged over sites by (3) and concavity. The independent report copy is used to retain entropy. In fact

```math
\sum_i\mathbb E H_{D_i}(Z\mid X) =\sum_i H(Z'_i\mid X_i,U_i) \ge\sum_i H(Z_i\mid\mathbf X,J) \ge H(\mathbf Z\mid\mathbf X,J).
```

The divergence bounds against iid references give $`H(\mathbf Z\mid\mathbf X)=nH_{\pi B}(Z\mid X)+o(n)`$ and $`H(\mathbf X\mid\mathbf T)=nh_C(\pi)+o(n)`$. For the latter use data processing from the input divergence through the exact product channel. In each case normalized entropy equals the pooled cross entropy minus normalized divergence and the pooled margin converges by convexity and Pinsker. The same reasoning gives convergence of the average pair law of $`X_i,Z'_i`$ to $`\pi B`$.

At a uniform random site take a subsequential limit of the law of $`D_i`$ on the compact simplex. Equation (5) places its marginal products on $E$ almost surely. The entropy bounds and (2)–(3) give (1) with $C$ in place of $A$. Let $`\delta`$ tend to zero **after** the length limit. By compactness take another limit, preserving the closed rectangle condition and obtaining (1) by continuity. Preserve the pair law and the two averaged entropies by a finite mixture using Carathéodory.

## A finite product bound

For completeness the following elementary proof replaces [the earlier reverse hypercontractivity step](i20-coins-regular-support.md#an-observation-refinement-and-a-product-inequality). Use natural logs here. For a product of strictly positive pair laws $`p_i`$ with every atom at least $`b\gt0`$, and nonnegative bounded functions $f,g$ of the first and second vectors respectively taking values at most one,

```math
\mathbb E[f g]\ge (\mathbb E f\,\mathbb E g)^{4/b}. \qquad (6)
```

At one site prescribe arbitrary new marginal laws $u,v$ instead of the original $r,s$. Sample a pair from $`p_i`$ and change the two coordinates by their respective maximal coupling kernels to the new laws. The resulting joint law $q$ satisfies

```math
D(q\Vert p_i)\le\sum_j\frac{(q_j-p_{ij})^2}{p_{ij}} \le \frac4b(\mathrm{TV}(u,r)+\mathrm{TV}(v,s))^2 \le \frac4b(D(u\Vert r)+D(v\Vert s)).
```

The first bound uses $`\ln x\le x-1`$, the second uses the union bound in the coupling, and the last uses Pinsker in nats. To prescribe **vector** marginals use their sequential conditional distributions at every site given their respective pasts. The resulting joint coupling has the required vector margins. Its divergence to the product is bounded by $`K=4/b`$ times the sum of marginal divergences by the chain rule.

If either mean vanishes (6) is trivial. Otherwise use vector margins given by the original vector laws weighted by $`f/\mathbb E f`$ and $`g/\mathbb E g`$. Let $d$ be the sum of their divergences, $`L=\ln(\mathbb E f\,\mathbb E g)`$ and $Q$ the coupling just constructed. Then $`\mathbb E_Q\ln(fg)=L+d\le0`$. Jensen applied to the likelihood ratio on the support of $Q$ gives

```math
\ln\mathbb E[fg]\ge L+d-D(Q\Vert\textstyle\bigotimes_i p_i) \ge L+d-Kd\ge KL.
```

This proves (6). In (5) use $`b=\min_{x,t,w} C_x(t)L(t,w)`$ independent of the input word. There is no uniform assertion as the observation probabilities approach zero.

## Consequences and failure controls

When a finite group preserves the channels and acts transitively on $E$, and $B$ is uniform on allowed reports in each row, the weaker log-size condition for uniform input already suffices by [orbit averaging](i20-coins-regular-support.md#attainment-in-the-transitive-case). Given a rectangle, independently draw input from its prior and report uniformly from its report set, then apply a uniform group element to both. The pair law becomes uniform on $E$. Use the rectangle and group element as the auxiliary. Its message information is concave and invariant in the prior, hence maximal at the uniform prior. Its conditional report information is linear and invariant, hence constant. The [coding theorem](i20-coins-conversion.md#independent-products-and-a-simple-sufficient-region) applies to all rows at the same limiting budgets. Thus the vanishing-error, fixed-error below one and zero-exponent regions agree. Outside the region worst-row overlap decays exponentially. No converse-to-achievability implication for (1) in general is asserted.

**A rare globally selected tape.** Take iid fair bits $`X_i`$, uninformative fair binary observations and target $`(X_i,V_i)`$ with independent fair bits $`V_i`$. Include an unused forbidden report. Alice sends the differences $`X_j\oplus X_1`$ for $`j\gt1`$ with no seed. Bob requires a private ticket of $`\lceil\sqrt n\rceil`$ fair bits to be all zero, returning forbidden reports otherwise. Guess $`X_1`$ by the parity of the observations and reconstruct the word. Use $`V_i=Y_{i+1}`$ for $`i\lt n`$ and one independent final bit. Conditional on the correct parity guess the second fields are iid fair. Thus overlap is exactly $`2^{-1-\lceil\sqrt n\rceil}`$ and the lift conditions on a good ticket and correct guess.

Restore observations by resampling just the first bit. The block decoder defect given the differences and restored observations is one bit. Each single-site defect given differences and **all** refined observations is one bit, overcharging by a factor $n$. The mixed sum in (3) is exactly one because the first input resolves the uncertainty for all subsequent sites. With a binary symmetric degradation of crossover $`1/4`$, using actual reports in the entropy bound gives only $`1+(n-1)h_2(1/4)`$ bits after conditioning each on its input and history. The independent report copy recovers all $n$ bits. This illustrates both missing steps without separating rates.

[Python](i20-coins-rectangle.py) checks 2,744 marginal couplings exactly and the rare tape through length five with rational masses and numerical entropies. [Lean](i20-coins-rectangle.lean) checks `RectangleOverlap.marginalRepair`, `tilt`, `refineCost` and `charges` with `propext`, `Classical.choice` and `Quot.sound`. Entropy identities, coupling construction and limit arguments are handwritten. Independent review and priority remain open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-rectangle.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-rectangle.lean)
```
