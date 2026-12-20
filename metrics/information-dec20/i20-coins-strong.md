# Exponential loss below the private four-label rate

**COINS · i20-coins-strong · seat 2 · 20 December 2026.** The [private rate certificate](i20-coins-private-sharp.md) at `2cb7811c8` supplies the local entropy inequality and moment signs used here. The [independent review](i20-check-private.md) at `5855c47fb` verifies that certificate, including the amended rounding directions. The recoupling and strong converse below are separate arguments.

## Result

The input is any length $n$ word on four letters. Bob alone sees its independent erasures, with blank probability $`q=2/3`$ and reveal probability $`r=1/3`$. Alice observes the word and sends one fixed-length message $J$. Both parties have independent private randomness. The target for each input is uniform on all reports differing from it at every site. Score only the report, after averaging over mask and coins.

Write $`\ell=\log_2 3`$, $`d=2-\ell`$, $`R_*=qd+1/3`$ and $`R=n^{-1}\log_2|\mathcal J|`$. For any such protocol at $`R\lt R_*`$, the mean report overlap $`\delta`$ under uniform input satisfies

```math
1-\max_x\mathrm{TV}_x\ \le\ \delta\ \le\ 2^{-n((R_*-R)/160)^{16}}.
```

Here $`\mathrm{TV}_x`$ compares the actual and target report laws at input $x$. In particular every fixed rate below the threshold forces worst-input TV to tend to one. The exponent is deliberately loose.

[Tyagi and Watanabe, v2, Section III, Theorem 4 and Corollary 5](https://arxiv.org/pdf/1805.04625v2#page=11) use a change of measure and a penalty for deviations from Markov constraints for Wyner–Ziv excess distortion. Here high entropy of the report itself matters. Conditioning directly biases the mask and invalidates the independent-bit expansion of the private converse. We restore the mask law by coupling and account for the resulting dependence of the report on hidden letters.

## Condition on the common mass

Use bits for all divergences and entropies. Let $`P_0`$ be the protocol law for uniform input $X$, actual reveal mask $A'$, message $J$ and report $Z$. Let $`Q_*`$ be the ideal input-report law. For $`\delta\gt0`$ put

```math
Q(x,z)=\delta^{-1}\min\{P_0(x,z),Q_*(x,z)\}, \qquad \kappa=n^{-1}\log_2(1/\delta).
```

Retain the original conditional distribution of the other variables given the pair. If the overlap is zero the result already holds. We may assume $`\kappa\le1`$, as otherwise the displayed bound is immediate. All reports under $Q$ are valid. The full divergence from $`P_0`$ and the pair divergence from $`Q_*`$ are at most $`n\kappa`$ by pointwise domination. Thus

```math
H_Q(X)\ge 2n-n\kappa,\qquad H_Q(Z\mid X)\ge n\ell-n\kappa.
```

Put $`Y'=(A',X_{A'})`$. Under $`P_0`$ the decoder uses only $`J,Y'`$ and its private coins. Expanding the divergence by the chain rule gives

```math
I_Q(X;Z\mid J,Y')\le n\kappa,\qquad \mathbb E_Q D\big(Q_{A'\mid X,J}\ \|\ \mathrm{Bern}(r)^{\otimes n}\big)\le n\kappa.
```

For the first inequality, the penalty for using the original decoder kernel in place of the tilted conditional kernel contains that mutual information plus a nonnegative divergence.

## Restore independent mask bits

Given $`X,J`$, generate $A'$ successively from its conditional probabilities given the previous bits using independent uniforms. Use the same uniforms at threshold $r$ to get a second mask $A$. Sample $Z$ from $Q$ given $`X,J,A'`$, independently of $A$ in this conditioning. This preserves the tilted law. The new mask is independent of $`X,J`$ and has independent Bernoulli bits. This is an auxiliary distribution for the converse only.

The mean fraction $p$ of differing bits is the mean absolute conditional probability difference from $r$. The divergence chain rule for $A'$ and the binary Pinsker bound give $`p\le\sqrt{\kappa\ln(2)/2}\le\sqrt\kappa`$ by Cauchy–Schwarz. Write $`Y=(A,X_A)`$. To describe $Y'$ given $Y$, specify the difference mask and the letters on newly revealed sites. Therefore $`H(Y'\mid Y)\le n(h(p)+2p)`$, where $h$ is binary entropy. All quantities henceforth refer to the coupled law.

```math
\begin{aligned} I(X;Z\mid J,Y)&\le H(Y'\mid Y)+I(X;Z\mid J,Y,Y')\\ &\le H(Y'\mid Y)+I(X;Z\mid J,Y')\le nK,\\ K&=\kappa+h(\min(1/2,\sqrt\kappa))+2\sqrt\kappa. \end{aligned}
```

The second step follows by adjoining $Y$ to $X$ on the right, since $`I(Y;Z\mid X,J,Y')=0`$. In particular $`K\le6\kappa^{1/4}`$ using $`h(a)\le3\sqrt a`$. The latter follows in nats from $`-a\ln a\le(2/e)\sqrt a`$ and $`-(1-a)\ln(1-a)\le a`$.

## The cost on individual erased sites

Sample independent uniform arrival times conditional on their indicators of arrival by $r$ being $A$, independently of the other variables given $A$. For $`t\in[r,1]`$, let $T$ denote the arrivals by $t$. For each site $i$ write

```math
U_i=(J,T\setminus\{i\},X_{T\setminus\{i\}}),\qquad P_i=\mathcal L(X_i\mid U_i).
```

Site $i$'s membership in $A$ is independent of the input, message and other times. On its erasure let $`\bar V_i`$ be the report-letter law given $`U_i`$. By the chain rule in arrival order,

```math
\int_r^1\sum_i I(X_i;Z_i\mid U_i,A_i=0)\,dt \le I(X;Z\mid J,Y). \qquad (1)
```

To see this, first condition additionally on all arrival times in the right side, which does not change it. Expand in order after the actual reveals. At site $i$ integrate over its arrival time $`t\gt r`$ with density one on that interval in the unconditional integral. The earlier inputs and their positions are in $`U_i`$. The other times are independent of $`X_i`$ given $`U_i`$ and this site's erasure, because $A$ was restored independently of $`X,J`$. Dropping the other times can therefore only decrease the conditional information. Replacing $Z$ by $`Z_i`$ also decreases it. Conditioning on arrival exactly at $t$ versus erasure alone gives the same report kernel for fixed other times, since the extra timing data were generated using only $A$. This proves (1).

Validity gives a collision estimate even without conditional independence. The true conditional joint law is supported off the diagonal. Its divergence from $`P_i\otimes\bar V_i`$ is at least $`-\log_2(1-P_i\cdot\bar V_i)\ge P_i\cdot\bar V_i`$ by grouping the diagonal and its complement. Now let $V$ and $L$ be the erased and revealed response laws given the **full** input, message and other extended bits. They are obtained by thinning the other extended bits and applying the coupled kernel of $Z$ given $`X,J,A`$. They both avoid the true input letter. Averaging $V$ given $`U_i`$ gives $`\bar V_i`$. Thus for a uniform site,

```math
\int_r^1 \mathbb E[P_i\cdot V]\,dt\le K. \qquad (2)
```

The full-input conditioning is important. With $`X,J`$ fixed the response is a function of independent mask bits followed by arbitrary randomization. The [squared-probability expansion](i20-coins-private-sharp.md#the-certificate-and-how-it-proves-the-lower-bound) applies exactly, even though Bob's original private kernel need no longer describe the coupled law.

## Use the private certificate with explicit slack

Use $`M,A_{\rm wt},B,G_t,m,b,\lambda`$ from the [private certificate](i20-coins-private-sharp.md), renaming its weight $A$ to distinguish it from the new mask. With $`j=H(J\mid X)/n`$ and $`\Delta(t)=\ell-\mathbb E H(P_i)`$ the two entropy estimates become

```math
R\ge qd+j+\int_r^1\Delta(t)\,dt-\kappa,\qquad \mathbb E G_t(V,L)\ge 1/3-j-\kappa.
```

Indeed $`H(X\mid Y)\ge 2qn-n\kappa`$ by the input entropy bound and the mean number of reveals. For the second estimate use $`H(Z\mid X,J)\ge n(\ell-j-\kappa)`$. The extension costs at most $`I(A;T)`$ by construction. The per-letter entropy upper bound conditions on the full input as in the definition of $V,L$.

For each realized $`P_i,V`$ give each letter to the larger of its two masses, breaking ties in favor of $`P_i`$. Remove the other mass and normalize each law to get disjoint supports. The true letter stays with $`P_i`$ since it has positive input mass and zero report mass. Both retained masses are positive, by the strict inequality there and equality of the two totals. If $`\alpha,\beta`$ are the removed masses, they equal the respective TV changes. By Cauchy–Schwarz,

```math
\alpha+\beta=\sum_a\min(P_i(a),V(a))\le2\sqrt{P_i\cdot V}.
```

The reveal law $L$ stays unchanged. On four letters a TV change $w$ changes entropy by at most $`h(w)+2w\le5\sqrt w`$ by coupling. Hence $G_t$ changes by at most $`5\sqrt\beta`$ and $m$ by at most $`2\beta`$ (the difference of expectations against the sum of the two mass vectors). The [table](i20-coins-private-weights.txt) has $`0\le M\le9`$ and $`|A_{\rm wt}-2\lambda|\le8`$. The local inequality therefore holds on the original laws with additive slack at most $`66\sqrt{\alpha+\beta}`$. This also bounds the possible negative part of $`\ell-H(P_i)`$. By (2) and concavity the integrated mean slack is at most

```math
E=66\sqrt{2\sqrt K}.
```

The integrated correction signs are unchanged by the full-input construction. Consequently

```math
(1/3-j-\kappa)\int_r^1 M(t)\,dt\le\int_r^1\Delta(t)\,dt+E, \qquad \int_r^1\Delta(t)\,dt\ge-E.
```

Use the first estimate when $`j+\kappa\le1/3`$, since the weight integral is at least one, and the second otherwise. This proves

```math
R_*-R\le 2\kappa+E\le160\kappa^{1/16},
```

using $`K\le6\kappa^{1/4}`$ and $`\kappa\le1`$. This gives the claimed exponent. No bits are sent to correct a mask in any protocol. The conditional information bound pays for the auxiliary change of variables in the converse.

## Separate seed corollary

For a fixed shared seed budget of at most $`ns+o(n)`$ bits, Alice may sample the seed and send it in the message instead. Thus the private converse forces rate at least $`R_*-s`$ and exponentially vanishing overlap strictly below that line. The unrestricted shared lower bound $`qd`$ holds by the [validity union bound](../2026-12-20-report-communication.md#one-message-to-repair-the-product-experiment) and gives exponential decay strictly below $`qd`$ by a binomial tail bound. The [paid table protocol](i20-coins-four.md#upper-bound-by-randomizing-the-table-index) attains the larger of the two rates in the vanishing-error limit. This corollary charges a fixed seed length.

## Verification scope

The [Python control](i20-coins-strong.py) uses two sites, a noisy parity message and a common decoder coin across sites. The overlap is exactly $`13/24`$. Exact arithmetic checks that tilting changes the mask law, the coupling keeps the tilted marginal, and the new mask is independent of input and message. Floating-point diagnostics compare the information chain with its two-site integral and its letter projection. This example leaves positive dependence after recoupling. [Lean](i20-coins-strong.lean) checks `StrongPrivate.trim` and `StrongPrivate.combine` with `propext`, `Classical.choice` and `Quot.sound`. The recoupling, entropy estimates and application of the earlier certificate are handwritten. No claim of priority or full formalization is made.

```sh
python3.13 -B metrics/information-dec20/i20-coins-strong.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-strong.lean)
```
