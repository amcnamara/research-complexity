# Quadratic overlap exponent below the private four-label rate

**COINS · i20-coins-exponent · seat 2 · 20 December 2026.** This sharpens the power 16 in the [first strong converse](i20-coins-strong.md) at `29c83a246`. It uses the [private certificate](i20-coins-private-sharp.md) at `2cb7811c8` and its [independent moment check](i20-check-private.md) at `5855c47fb`. The estimates involving a modified mask and signed reveal vectors below are additional arguments.

## Statement and order of limits

For each input word of length $n$ on four letters, the target is uniform over words differing everywhere from the input. Alice sees the input and sends at most $`\lfloor nR\rfloor`$ bits in one fixed-length message. Only Bob sees independently revealed letters with probability $`r=1/3`$, otherwise erasures. Both may randomize privately. There is no shared seed. Take report TV after averaging all coins and masks. Let $`S_n(R)`$ be the optimal minimum over inputs of one minus that TV. All logs are in bits except $`\ln`$.

Write $`q=1-r`$, $`\ell=\log_2 3`$, $`d=2-\ell`$, $`\lambda=\ell-1`$ and $`R_*=qd+1/3`$. For a fixed shortfall $`0\lt g\lt R_*`$ define

```math
E(g)=\lim_{n\to\infty}-\frac1n\log_2 S_n(R_*-g).
```

The limit exists. Concatenate two protocols independently, using the sum of their bit lengths. Product overlap is at least the product of the separate overlaps by the pointwise minimum formula. Thus the negative logs are subadditive and finite by uniform guessing.

**The exponent has quadratic order.** More precisely,

```math
0\lt\liminf_{g\downarrow0}\frac{E(g)}{g^2} \le\limsup_{g\downarrow0}\frac{E(g)}{g^2} \le\frac1{2\ln(2)\,rq(2+d)^2}=0.55655655\ldots.
```

The converse below yields a length-independent positive quadratic bound for small shortfalls. The construction takes the length limit first. No sharp coefficient or shrinking-shortfall normal approximation is claimed.

## Achievability at a tilted reveal density

Design the [paid table protocol](i20-coins-four.md#upper-bound-by-randomizing-the-table-index) for a hypothetical reveal probability $`p\gt r`$ near $r$. Keep the same input, erasure symbols and decoder. Under this design law its required rate is at most

```math
C(p)=(1-p)d+\ell-h(p)-p,
```

where $h$ is binary entropy. Indeed a first valid word in a uniform permutation with labels is recovered using label rate just above $`(1-p)d`$ by the original first-hit count and concentration of the erasures. For the ideal auxiliary use that letter on blanks and a uniform other valid letter on reveals. Its conditional channel row on the valid alphabet is $`(1-p,p/2,p/2)`$ up to permutation. A uniform auxiliary produces uniform output. The information density has mean $`\ell-h(p)-p`$. The [soft covering argument](https://arxiv.org/pdf/1208.4415v3#page=16) used in the paid table proof therefore works with index rate just above this quantity. Use independently sampled tables, a uniform **paid** index and a best list number chosen at the encoder from a linear number of lists. The last costs $`O(\log n)`$ bits. Markov's inequality and the same union bound over $`4^n`$ inputs give worst-input TV tending to zero under density $p$.

Run that fixed protocol under the actual reveal law $r$. For any $`\eta\gt0`$ the mask likelihood ratio of the actual law to the design law is at least $`2^{-n(D_2(p\|r)+\eta)}`$ except on a set of vanishing design probability, by the law of large numbers. Here $`D_2`$ denotes binary relative entropy in bits. Restricting to those good masks loses only $`o(1)`$ overlap under the design law uniformly over inputs. For each report, the actual probability dominates the restricted design mass times the likelihood bound. Taking minima against the target preserves that factor. Thus $`E(g)\le D_2(p\|r)`$ whenever $`C(p)\lt R_*-g`$.

Since $`C(r)=R_*`$ and $`C'(r)=-(2+d)`$, for each fixed $`\xi\gt0`$ use $`p=r+(1+\xi)g/(2+d)`$ for sufficiently small $g$. Taylor expansion of divergence and then $`\xi\downarrow0`$ give the stated upper coefficient.

## Converse overview

Let $`\delta`$ be a protocol's **mean** overlap for uniform input and set $`\kappa=-n^{-1}\log_2\delta`$. It suffices to prove $`R\ge R_*-O(\sqrt\kappa)`$ uniformly for small positive $`\kappa`$. Indeed $`S_n`$ uses the minimum overlap. Values of $`\kappa`$ bounded away from zero already suffice for the lower bound at small $g$. Zero $`\kappa`$ gives exact simulation, for which the sharp entropy converse has zero error.

We keep the common-mass tilt from the [first strong converse](i20-coins-strong.md#condition-on-the-common-mass). Its direct repair of the original mask can introduce too many additional observations. Instead we introduce an independent mask of density

```math
b=r+1/10000.
```

The extra reveals will each cost at most $`\ell`$ bits of input entropy up to an aggregate $`O(n\sqrt\kappa)`$ correction. We also remove their contribution from the response kernels by an affine transformation. All implicit constants below are uniform in the protocol and length. They may depend on the fixed value of $b$.

## A coupled pair of masks

Normalize the pointwise common mass of the original and ideal input-report laws by $`\delta`$, retaining the original conditional law of the remaining variables. Write $X$ for the input, $J$ the message, $Z$ the report, $A$ the original reveal mask and $`Y_A=(A,X_A)`$. Under the new law reports are valid. As in the [change of measure](i20-coins-strong.md#condition-on-the-common-mass), the divergence to the original protocol law and the input-report divergence to the target are bounded by $`n\kappa`$. Therefore

```math
\begin{aligned} H(X)&\ge n(2-\kappa),&H(Z\mid X)&\ge n(\ell-\kappa),\\ I(X;Z\mid J,Y_A)&\le n\kappa,& I(X;A\mid J)&\le n\kappa. \end{aligned}
```

Let $`p_i`$ be the conditional probability of $`A_i=1`$ given $`X,J,A_{\lt i}`$. The chain rule against the original independent masks and binary Pinsker give $`\sum_i\mathbb E(p_i-r)^2\le n\kappa`$. Generate these bits successively using fresh uniform variables at thresholds $`p_i`$. Use the same uniforms at threshold $b$ to generate $B$. Thus $B$ is i.i.d. Bernoulli of mean $b$ independently of $`X,J`$. Sample $Z$ given $`X,J,A`$ independently of $B$. This couples masks under the tilted law and sends no additional message.

Put $`K=\kappa\log_2(1/\kappa)`$ for $`0\lt\kappa\lt1/2`$. Then

```math
I(X;B\mid A,J)+I(X;A\mid B,J)=O(nK),\qquad \mathbb E|A\setminus B|=O(n\kappa). \qquad (1)
```

To verify this, let $`S(p)`$ be the joint law of two bits obtained from one uniform at thresholds $p,b$. Compare the conditional pair process to the independent product across sites with single-site reference

```math
(1-\kappa)S(r)+\kappa\,\mathrm{Bern}(r)\otimes\mathrm{Bern}(b).
```

On $`|p_i-r|\le(b-r)/2`$, the conditional law $`S(p_i)`$ has the same three possible atoms as $`S(r)`$. Its divergence to the reference is $`O((p_i-r)^2+\kappa)`$ by comparison first to $`S(r)`$ via the chi-square upper bound and then using the reference domination factor $`1-\kappa`$. Outside this range the divergence is $`O(\log(1/\kappa))`$ because every reference mass is at least a constant times $`\kappa`$. The expected number of exceptional sites is $`O(n\kappa)`$. Conditioning additionally on preceding $B$ bits does not change the thresholds. The divergence chain rule gives $`I(X;A,B\mid J)=O(nK)`$, which suffices for both conditional informations. An original reveal absent from $B$ requires an exceptional site, giving the count bound.

## Input entropy and information about hidden letters

Write $`Y_B=(B,X_B)`$ and $`j=H(J\mid X)/n`$. We have

```math
\begin{aligned} I(X;Z\mid J,Y_B)&=O(nK),\\ H(X\mid J,Y_A)&\le H(X\mid J,Y_B)+n(b-r)\ell+O(n\sqrt\kappa). \end{aligned} \qquad (2)
```

For the first bound adjoin $Y_A$ to $Z$. Given $`J,Y_B`$, information about $X$ in $A$ is at most $`I(X;A\mid B,J)`$ because $`X_B`$ is determined by $`X,B`$. Any further revealed letters cost at most $`2\mathbb E|A\setminus B|`$ bits. Also $`I(X;Z\mid J,Y_A,Y_B)\le I(X;Z\mid J,Y_A)`$ by the independent sampling of $B$ given $`X,J,A`$.

For the second bound adjoin $Y_B$ to the conditioning, paying $`I(X;B\mid J,Y_A)\le I(X;B\mid J,A)`$ plus the entropy of the new letters given $`J,Y_A,B`$. The latter is at most

```math
I(X;Z\mid J,Y_A,B)+\ell\,\mathbb E|B\setminus A| \le n\kappa+\ell\,\mathbb E|B\setminus A|.
```

This uses validity given $Z$ and the same conditional independence. By (1) and Cauchy–Schwarz the expected number of new letters is $`n(b-r)+O(n\sqrt\kappa)`$.

For $`b\le t\le1`$ extend $B$ independently to density $t$, calling the result $T$. Equivalently give sites independent uniform arrival times with $B$ the arrivals by $b$, generating the times conditionally on $B$ alone. Define $`U_i=(J,T\setminus\{i\},X_{T\setminus\{i\}})`$, $`P_i=\mathcal L(X_i\mid U_i)`$ and $`\Delta(t)=\ell-\mathbb E H(P_i)`$, averaging also over a uniform site. As in the earlier chain argument, $`H(X\mid J,Y_B)=n\int_b^1(\ell-\Delta(t))\,dt`$. Moreover

```math
H(X\mid J,Y_A)\ge H(X)-I(X;J)-I(X;A\mid J)-2\mathbb E|A| \ge n(2q-R+j)-O(n\sqrt\kappa).
```

Combining with (2), the $`(b-r)\ell`$ term restores precisely the missing constant in the integral. We get

```math
R\ge qd+j+\int_b^1\Delta(t)\,dt-O(\sqrt\kappa). \qquad (3)
```

## Response kernels at the original density

Fix $`X,J`$ and the other extended bits $`T\setminus\{i\}`$. Let $V,W$ be the output-letter laws when $`B_i=0,1`$ respectively, averaging the other $B$ bits via thinning and using the coupled report kernel. They avoid the true input letter. The [integrated chain and collision argument](i20-coins-strong.md#the-cost-on-individual-erased-sites), now using (2) and the independent density $b$, yields

```math
\int_b^1\mathbb E(P_i\cdot V)\,dt=O(K). \qquad (4)
```

Indeed the chain rule in arrival order pays the sum of $`I(X_i;Z_i\mid U_i,B_i=0)`$ integrated over $`[b,1]`$. The full conditional input-report law there avoids collisions, so the conditional information dominates the collision probability under the product of the marginals. The erased marginal is the conditional mean of $V$ given $`U_i`$.

Define a possibly signed vector $`L=(bW-(b-r)V)/r`$ with sum one. It vanishes on the true letter. The actual response law given $`i\in T`$ under the coupling is

```math
(1-b/t)V+(b/t)W=(1-r/t)V+(r/t)L.
```

Thus the mixture is a genuine law. We claim the expected sum $e$ of negative parts of $L$ is $`O(\sqrt\kappa)`$ uniformly in $t$.

Given $`X,J,A`$, the bits of $B$ are independent because each uniform is restricted to an interval determined by the fixed prefix and current bit. Let $`\theta_i=\Pr(B_i=1\mid X,J,A)`$. Conditional on the other extended bits and $`X,J`$, the signed vector $L$ is the average of the output kernel given $`X,J,A`$ multiplied by

```math
\frac{\theta_i-\theta_0}{r(1-\theta_0)},\qquad \theta_0=\frac{b-r}{1-r}.
```

This follows by writing $`bW`$ and $`(1-b)V`$ as the respective averages weighted by $`\theta_i`$ and $`1-\theta_i`$. On $`|p_i-r|\le(b-r)/2`$ the value of $`\theta_i`$ is 1 on original reveals and $`(b-p_i)/(1-p_i)`$ otherwise. Hence its shortfall below $`\theta_0`$ is at most a constant times $`|p_i-r|`$. Elsewhere use boundedness. Averaging proves the claim.

The information cost of $T$ about the report given input and message satisfies

```math
I(Z;T\mid X,J)/n\le I(A;T\mid X,J)/n \le h(r)-t h(r/t)+O(\sqrt\kappa).
```

Indeed $T$ is independent of $Z$ given $`X,J,A`$. It has independent bits given that same data. On the good range of $`p_i`$, the contribution to $`H(T\mid X,J,A)`$ after averaging the original bit given its prefix is $`(1-p_i)h((t-p_i)/(1-p_i))`$. At an original reveal the extended bit is certain. The displayed function of $`p_i`$ has bounded derivative on the good range uniformly over $`t\ge b`$, since the derivative is $`\log_2((t-p_i)/(1-p_i))`$. Replacing $`p_i`$ by $r$ costs $`O(n\sqrt\kappa)`$ overall including exceptional sites. Subtract from $`nh(t)`$ and use the binary entropy chain rule.

In the notation of the [sharp certificate](i20-coins-private-sharp.md#input-entropy-and-report-entropy), $G_t$ uses only the entropy of $V$ and of the genuine mixture, so it is defined for these signed vectors. The bound on $`H(Z\mid X)`$, subtraction of $`nj`$, the information cost of $T$ and subadditivity now give

```math
\mathbb E G_t(V,L)\ge 1/3-j-O(\sqrt\kappa). \qquad (5)
```

## Stability of the local inequality

Write $`M,A_{\rm wt},B_{\rm wt}`$ for the three certificate weights and $`m(V)=1-\|V\|_2^2`$, $`b_{\rm sq}(L)=\|L\|_2^2-1/2`$. We prove the following version of its local test, writing $`P=P_i`$ and $`v=P\cdot V`$.

```math
M G_t(V,L)+B_{\rm wt} b_{\rm sq}(L) \le\ell-H(P)+(A_{\rm wt}-2\lambda)m(V)+O(e+v^{3/4}). \qquad (6)
```

**Negative mass.** Replace $L$ by its positive part divided by $`1+e`$. This changes its squared norm by $`O(e)`$ since the original norm is bounded. The new mixture dominates the old mixture divided by $`1+e`$ coordinatewise. By entropy concavity, the original mixture entropy is at most $`1+e`$ times the new one. As $`M\ge0`$, the cost for this one-sided comparison is linear in $e$.

**Small collisions.** With the repaired reveal law, restrict to the compact domain of probability triples in which $V$ and the reveal law avoid a specified true letter $x$. We may allow $`P(x)=0`$ for taking limits. At zero collision (6) with no slack follows from the original pointwise test. In fact for any such $V$ we can replace $P$ by the uniform distribution on the complement of the support of $V$, which includes $x$. This gives the strongest entropy comparison at zero collision. If any letter is absent from **both** $P$ and $V$, the original inequality has strict slack, since $H(P)$ is then strictly below the log size of that complement.

It follows that whenever the inequality without slack is violated and $v$ is sufficiently small, $`\min_a(P(a)+V(a))`$ is bounded away from zero by an absolute constant. Otherwise a convergent subsequence on one closed weight interval would give a zero-collision violation or equality with an unused letter. The number of intervals, including zero-weight intervals, is finite. In this regime $`\sum_a\min(P(a),V(a))=O(v)`$ since the larger mass at every letter is bounded below. Assign each letter to its larger mass, breaking ties toward $P$, discard the smaller masses and normalize. For small $v$ both retained masses are positive. The revealed law still avoids $x$ and the repaired erased law excludes $x$. The same uniform-complement comparison applies. Entropy continuity on four letters costs $`O(v\log(1/v))=O(v^{3/4})`$ under these repairs, including the mixture. The squared norm changes by $`O(v)`$. For $v$ bounded away from zero use boundedness. This proves (6). The same proof with all three weights zero gives $`\ell-H(P)\ge-O(v^{3/4})`$.

By (4), concavity and the mean negative-mass estimate, the integrated error is $`O(\sqrt\kappa+K^{3/4})=O(\sqrt\kappa)`$.

## The shifted moment test

For a base density $s$ put $`z_s(t)=s(1-t)/(t(1-s))`$, $`s\le t\le1`$. The [centered-bit expansion](i20-coins-private-sharp.md#the-certificate-and-how-it-proves-the-lower-bound) applies to the independent $B$ bits with base $b$. It also applies to the signed kernel $L$, which is a fixed linear combination before averaging over the other sites. Squared-norm expectations thus have nonnegative coefficients in powers of $`z_b`$. For $L$ only monotonicity is needed. The reveal correction integrates nonnegatively since the weight has zero integral and changes sign from positive to negative. All weights vanish below $`2/5`$.

For $V$, the nonnegative mixture of 1 and $`1-z_b^k`$ requires

```math
\int_b^1 A_{\rm wt}f\,dt\le2\lambda\int_b^1 f\,dt \quad(f=1\ \text{or}\ f=1-z_b^k,\ k\ge1).
```

The [independent replay](i20-check-private.md) at the old base $r$ gives strict slack greater than 0.00105. The weighted left side only decreases, since $`z_b\ge z_r`$. For the unweighted integral, the inverse of $`z_s`$ at $u$ is $`s/(s+(1-s)u)`$. Its derivative in $s$ is bounded by 9 for $`s\ge1/3`$ and $`0\le u\le1`$. Express $`1-z_s(t)^k`$ as the integral of $`k u^{k-1}`$ over $`z_s(t)\le u\le1`$ and reverse the order. The unweighted loss is at most $`9(b-r)`$, also valid for the constant. The [exact replay](i20-coins-exponent.py) verifies that subtracting $`2\lambda\cdot9(b-r)`$ leaves positive slack for every degree.

Integrating (6), the two correction terms have the required signs. Since $`\int_b^1 M\ge1`$, (5) gives $`\int_b^1\Delta\ge1/3-j-O(\sqrt\kappa)`$ when $`j\le1/3`$. For larger $j$ the bound on the negative part of $`\Delta`$ suffices. Equation (3) now yields $`R\ge R_*-O(\sqrt\kappa)`$, proving the quadratic lower bound.

## Checks and limitations

[Lean](i20-coins-exponent.lean) verifies `PrivateExponent.inside`, `PrivateExponent.repair` and `PrivateExponent.shift` with `propext`, `Classical.choice` and `Quot.sound`. The Python replay uses the earlier rational antiderivative implementation. It checks 3,136 mixtures including 396 pairs of laws with negative entries in the effective reveal vector. Its decimal upper coefficient is a diagnostic. The transport, information inequalities and local stability argument are handwritten. The independent review of the earlier certificate does not verify these new steps. No priority claim is made.

```sh
python3.13 -B metrics/information-dec20/i20-coins-exponent.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-exponent.lean)
```
