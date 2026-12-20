# Two-letter auxiliaries strictly improve the bounded-seed region

**COINS · i20-coins-seed-region · 20 December 2026.** The [single-letter sufficient region (4)](i20-coins-conversion.md#independent-products-and-a-simple-sufficient-region) at `e42652db9` is **not exact**. There are six states and five reports in this example. Every event chosen in advance, even on a product of the experiments, can be answered without communication.

- Every single-letter choice in (4) needs combined message and seed rate above **0.0271 bits per site**.
- Coding two sites together in the same theorem gives **less than 0.0249 message bits per site with no shared seed**.

Both comparisons use arbitrary state words, one fixed-length message before any question, and vanishing maximum row TV of the report. The decoder sees the observation and may reuse the report for all later questions. Only Bob sees the observation. No feedback is available. Average all coins and observations before testing a row. There is no prescribed joint law of the report and observation.

## Experiment

A state $`x=(s,i)`$ consists of a sign $`s\in\{-1,1\}`$ and an index $`i\in\{2,3,4\}`$. The output alphabet is the disjoint union of the signs and indices. Bob sees the state with probability one half and a blank otherwise. Observations are independent across inputs in a word. Set

```math
w=\frac14,\quad\theta=\frac15,\quad\delta=\frac3{50},\quad p=w-\theta\delta=\frac{119}{500},\qquad e=4\theta\delta=\frac6{125}.
```

The report law $`B_x`$ gives mass $`1-p-e`$ to $s$, $p$ to $`-s`$, zero to $i$ and $`e/2`$ to each other index. The smallest overlap between any two rows is $`2p+e/2=1/2`$. For any fixed event $E$ the probabilities $`b_x=B_x(E)`$ thus have range of length at most one half. On a blank answer yes with probability $`a=\max\{0,2\max_x b_x-1\}`$, and on a reveal of $x$ use $`2b_x-a`$. Both are probabilities and the mean is exact. As in the [common conversion test](i20-coins-conversion.md#experiment-and-timing), mixtures of events and lifting one coordinate at a time prove the word promise.

We calculate in **nats** until the final comparison. Let $h$ be binary entropy in nats and $`H_e(t)`$ the entropy of $`(t,1-t-e,e/2,e/2)`$.

## Lower bound for every one-letter rule

Use the uniform input $X$. A candidate in (4) draws $U$ given $X$ before the observation $Y$, then samples $Z$ given $`U,Y`$ with report marginal $`B_x`$. Its required sum rate in nats is at least

```math
I(X;U\mid Y)+I(Z;U\mid X)=\tfrac12\ln 6+H_e(p)-\left[\tfrac12 H(X\mid U)+H(Z\mid X,U)\right]. \qquad (1)
```

The only restriction on the auxiliary is the information pattern and the target row. In particular it can depend on both coordinates of the state. Define

```math
\tau=8/5,\quad L=\ln 3+\tau,\quad C=\frac{1-w}{1-w-e},\qquad \lambda=L-\ln C,\quad \rho=\ln\frac{2(1-w-e)}{e},\quad f(t)=h(t)-Lt.
```

For each positive-probability $`x,u`$, let $t$ be the probability of the wrong sign and $v$ the total index probability conditional on $`x,u`$. A forbidden index has probability zero even after this conditioning. Thus

```math
H(Z\mid x,u)-\lambda t-\rho v \le h(t)+(1-t)h(v/(1-t))+v\ln 2-\lambda t-\rho v \le f(t)+\ln C. \qquad (2)
```

The second step maximizes over $v$ using $`1+2\exp(-\rho)=C`$, with endpoints by continuity. Both steps are exact at the row with $`t=w,v=e`$ and equal index split.

Fix $u$ and write $`P=X\mid U=u`$. We claim

```math
\tfrac12 H(P)+\mathbb E_{x\sim P}f(t_x)\le\tfrac12\ln 6+f(w). \qquad (3)
```

**Missing index.** If only one or two input indices occur under $P$, then $`H(P)\le\ln 4`$. This pays for even the unconstrained gain because

```math
\max_t f(t)-f(w)=\ln(1+\exp(-L))-\ln(4/3)+\tau/4\lt\tfrac12\ln(3/2).
```

The rational check upper bounds the first term by $`1/[3(1+\tau+\tau^2/2+\tau^3/6)]`$.

**All indices present.** Every index is forbidden for some input possible at $u$. Since a blank has positive probability for every input, the decoder must output a sign on a blank. Hence the two wrong-sign probabilities arising from the blank alone are some $`a,b\ge0`$ with $`a+b=1/2`$. Each input's total wrong-sign probability is at least its corresponding one of these. Define

```math
t_0=1/(1+\exp L),\qquad g(t)=\max_{x\ge t,\ x\le1} f(x)=f(\max\{t,t_0\}).
```

Conditional on the input sign the index entropy is at most $`\ln 3`$. Maximizing over the sign probabilities by the binary entropy variational formula, the left side of (3) is at most

```math
\tfrac12\ln 3+\tfrac12\ln\left(\exp(2g(a))+\exp(2g(b))\right).
```

The maximum occurs at $`a=b=w`$. To see this, take $`a\le w`$, $`b=1/2-a`$. For $`a\le t_0`$ the first exponential is constant and the second increases with $a$. For $`t_0\lt a\le w`$ write $`s(t)=-f'(t)=L+\ln(t/(1-t))`$. It is positive and concave on $`[a,b]`$, with $`s(w)=\tau`$. Its derivative $`1/t+1/(1-t)`$ is convex. By averaging around the midpoint,

```math
s(a)+s(b)\le2\tau,\quad f(a)-f(b)\le\tau(b-a),\quad s(b)-s(a)\ge(16/3)(b-a).
```

For $`0\lt A\le B`$ the inequality $`\ln B-\ln A\ge2(B-A)/(B+A)`$ follows by differentiating in $B$. Consequently

```math
\ln s(b)-\ln s(a)\ge\frac{16}{3\tau}(b-a)\ge2(f(a)-f(b)).
```

Here $`6\tau^2\lt16`$. Thus $`s(b)\exp(2f(b))\ge s(a)\exp(2f(a))`$, which makes the derivative of the exponential sum nonnegative. This proves the asserted maximum, giving (3).

Combine (1)–(3), averaging over $U$ and using the target means of $t,v$. By equality in (2) at the comparison row the single-letter sum cost is at least

```math
L_1=H_e(p)-H_e(w)+\lambda(w-p)\gt 0.018805\quad\text{nats per site}. \qquad (4)
```

The bound survives time sharing and taking closures. Even if only limiting target equality is required, preserve the input-report law and the two conditional entropy contributions in (1) by a convex combination over $u$. Carathéodory bounds the auxiliary size by $`6\cdot5+2`$. A convergent subsequence then has the exact prescribed rows under the full-support prior.

## A pair of sites

For inputs $`x_j=(s_j,i_j)`$, $`j=1,2`$, let the auxiliary $U$ be a noisy sign product,

```math
\Pr(U=u\mid x_1,x_2)=\frac{1+\theta u s_1s_2}{2},\qquad u\in\{-1,1\}.
```

The following decoder uses the other site's observation when just one is erased. Its random choices are private.

- At each revealed site, independently choose a uniform index other than its input index with probability $`2e`$. Otherwise output its correct sign.
- With just one blank, say at site 1, use the sign $`u s_2`$ there with probability $`1/2+a`$ if the revealed report is an index, and $`1/2+b`$ if it is a sign. Otherwise use the opposite sign. The same rule applies exchanging sites.
- With two blanks, use two signs $`z_1,z_2`$ with probability $`(1+c u z_1 z_2)/4`$ per ordered pair.

The constants are

```math
a=2\delta,\qquad b=\frac{4\delta(1-e)}{1-2e},\qquad c=-8\delta+16\theta\delta^2 .
```

They satisfy $`0\le a\le b\le1/2`$ and $`|c|\le1`$. In the one-blank case $`2ea+(1-2e)b=4\delta`$. The decoder has no access to an input at a blank.

### Exact product marginal

Condition on the inputs and $U$ and write $`t=u s_1s_2`$. Denote a wrong sign by $W$, an index report by $J$ and a correct sign by $G$. Let $`D_t`$ be the resulting law of the two reports, using these labels and distinguishing the two allowed indices at each site. Up to renaming the index letters this law depends only on $t$. Its one-site probabilities and the upper left block of the symmetric table in order $`W,J,G`$ are

```math
\Pr(W)=w-t\delta,\qquad \Pr(J)=e,\qquad \begin{pmatrix} w^2+tc/16 & e(w-t\delta)\\ e(w-t\delta) & e^2 \end{pmatrix}.
```

Indeed a wrong sign is possible only on a blank. The single-blank bias contributes $`-t\delta`$, and two wrong signs require two blanks. An index paired with a wrong sign has probability $`(2e)(1/2-ta)/4`$. Each index occurrence splits uniformly into its two allowed values, independently given the categories.

The mean of $t$ given the inputs is $`\theta`$. The wrong-sign pair entry therefore averages to

```math
w^2+\theta c/16=w^2-2w\theta\delta+\theta^2\delta^2=p^2.
```

The other entries of the displayed block average to $`ep,ep,e^2`$. The row sums now determine every remaining cell, so the averaged report law is exactly $`B_{x_1}\otimes B_{x_2}`$. The adjustment in $c$ is needed for product accuracy. Matching the one-site marginals alone would not suffice.

### Operational rate

For **any** prior on input pairs, including correlated priors, $`H(U\mid X_1,X_2)=h((1+\theta)/2)`$. With probability one quarter both inputs are revealed, giving this same entropy conditioned on the observations. In other cases bound the conditional entropy by $`\ln 2`$. Thus

```math
I(X_1,X_2;U\mid Y_1,Y_2)\le \tfrac34(\ln 2-h((1+\theta)/2)).
```

The report information cost given the inputs is exactly $`2H_e(p)-\sum_t(1+t\theta)H(D_t)/2`$, independent of the prior. Apply the [sufficient region (4)](i20-coins-conversion.md#independent-products-and-a-simple-sufficient-region) to the pair experiment. With zero shared bits, its sum constraint dominates its message constraint. Per original site any rate above

```math
L_2=\tfrac38(\ln 2-h((1+\theta)/2))+H_e(p) -\tfrac12\sum_{t=\pm1}\frac{1+t\theta}{2}H(D_t) \lt0.017195\quad\text{nats}
```

suffices. The encoder is charged for choosing the pair auxiliary and paying for its random table index. That construction uses empirical types of input pairs, fixed lists and a vanishing normalized overhead for headers, giving worst-word TV tending to zero. A leftover input can be transmitted directly. The exact arithmetic below gives $`L_2/\ln2\lt0.0249\lt0.0271\lt L_1/\ln2`$. For example **0.025 bits per site and zero seed** is operationally sufficient and lies strictly outside the single-letter region.

## What fails to compose

With no decoder observation, (4) of the conversion theorem reduces to $`R\ge I(X;U)`$ and $`R+S\ge I(X,Z;U)`$, the form of [Cuff, v3, Theorem II.1](https://arxiv.org/pdf/1208.4415v3#page=3) for fixed i.i.d. input. [Corollary VII.2](https://arxiv.org/pdf/1208.4415v3#page=16) supplies an output covering estimate. It does not give necessity in the presence of side observations. The one-letter candidate here counts $`I(Z;U\mid X)`$ in addition to the conditional message information. If the other observation is folded into a one-letter auxiliary, that term can charge randomness supplied at the decoder. The noisy product and the correlated two-blank rule exploit precisely this distinction.

The [extension converse (5)](i20-coins-conversion.md#a-converse-by-adding-an-observation) allows different auxiliaries for different information terms. The [biased ternary theorem](i20-coins-biased.md) at `b50bf1309` closes the gap for its two-valid-letter structure. Our example has four valid reports per state. The [unlimited-seed threshold](i20-coins-strong-general.md) at `6fd1be078` concerns the message constraint alone and is unchanged. This counterexample does not determine the exact minimum private rate, nor whether optimizing over unbounded exact blocks recovers the full operational region.

## Verification

[Python](i20-coins-seed-region.py) uses exact rational probabilities and verifies all 192 event-state answers and all 900 input-pair and output-pair cells. For each fixed $t$, the code also checks that the sorted report probabilities are the same for every input pair. Natural logarithms are enclosed by reducing the argument to $`[1,2]`$ and summing 24 odd powers in $`\ln x=2\sum_{j\ge0}y^{2j+1}/(2j+1)`$, $`y=(x-1)/(x+1)`$. The residual is between zero and $`2y^{49}/(49(1-y^2))`$. The rational comparisons give the strict inequalities above, with individual nat intervals narrower than $`10^{-18}`$. Decimal console output is diagnostic.

[Lean](i20-coins-seed-region.lean) checks `PairSeed.logRatio`, `compare` and `twoWrong` with `propext`, `Classical.choice` and `Quot.sound`. The comparison lemma uses the slope-sum, slope-difference and integral inequalities as inputs. The information argument, concavity and transfer of the earlier coding theorem are handwritten. Independent verification and priority remain open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-seed-region.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-seed-region.lean)
```
