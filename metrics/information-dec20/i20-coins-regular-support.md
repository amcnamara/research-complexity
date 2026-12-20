# Full-support observations preserve a rectangle obstruction at vanishing error

**COINS · i20-coins-regular · 20 December 2026.** This is a partial answer to the exact-block question after [the strict two-site gain](i20-coins-seed-region.md) at `8f3c7999a`. For invariant positive observation channels and uniform targets on edge-transitive supports the single-letter, regularized exact-block and operational regions all coincide. A second consequence is a discontinuity in private communication. The unrestricted regularization question remains open here.

## Setting and result

Use finite channels $`A_x(y)`$ and $`B_x(z)`$. Alice knows the input word only. Bob receives independent observations from $A$, and gets one fixed-length message before any query. They can use independent private randomness and a uniform shared seed. Score maximum row TV from the product target $B$ after averaging all coins and observations. The same report is available for all later questions. Write $`R,S`$ for message and seed bits per site at vanishing error. As in the [finite test](i20-coins-conversion.md) at `e42652db9`, we do not require every separately chosen question to be free.

Assume $`A_x(y)\gt0`$ for every cell. For a prior $P$ on inputs put $`h_A(P)=H_P(X\mid Y)`$, with $`Y\mid X=A`$. Write $`E=\{(x,z):B_x(z)\gt0\}`$. An allowed rectangle consists of a prior $P$ and a nonempty set $D$ of reports with $`\mathrm{supp}(P)\times D\subseteq E`$.

**Necessary condition.** For every prior $`\pi`$ there is a finite mixture of allowed rectangles $`(P,D)`$ with $`\mathbb E P=\pi`$ such that

```math
\begin{aligned} R&\ge h_A(\pi)-\mathbb E h_A(P),\\ R+S&\ge h_A(\pi)-\mathbb E h_A(P)+H_{\pi B}(Z\mid X)-\mathbb E\log_2|D|. \end{aligned}\qquad (1)
```

For exact blocks the support restriction is immediate. Given an auxiliary value, every observation can occur under every supported input word. Thus all reports that can be emitted must work for all those inputs, even on exponentially unlikely observations. The point of (1) is that the entropy obstruction survives vanishing error, where that argument fails.

**Symmetric case.** Suppose a finite group permutes the three alphabets, preserves $A$ under the simultaneous action, and acts transitively on $E$. Suppose $B$ is uniform on the allowed reports in each row. Then (1) for the uniform prior alone suffices. It is achieved by the [single-letter information region (4)](i20-coins-conversion.md#independent-products-and-a-simple-sufficient-region). In this class no block gain is possible.

## An observation refinement and a product inequality

Let $`m=|\mathcal Y|`$ and fix a small $`\delta\in(0,1)`$ such that

```math
C_x(t)=\frac{A_x(t)-\delta/m}{1-\delta}\gt0 .
```

Generate $T$ from $C$, then keep its value with probability $`1-\delta`$ and otherwise output a uniform observation $Y$. Call this last channel $L$. The resulting channel is exactly $A$. Only the analyst sees $T$. Use the product refinement independently at each coordinate. Write $`c=\min_{x,t}C_x(t)\gt0`$.

For fixed $`x^n`$, functions $`f,g`$ into the unit interval and $`p=1-\sqrt{1-\delta/m}`$, we have

```math
\mathbb E[f(T^n)g(Y^n)\mid x^n]\ge \left(\mathbb E[f(T^n)\mid x^n]\mathbb E[g(Y^n)\mid x^n]\right)^{1/p}. \qquad (2)
```

Here is the transfer from [Mossel, Oleszkiewicz and Sen, v5, Corollaries 1.9 and 6.4, pp. 4 and 15](https://arxiv.org/pdf/1108.1210v5#page=15). Set $`a=\delta/m`$. At a fixed input $x$, $`L(t,y)\ge aA_x(y)`$. The residual stochastic matrix

```math
K_x(t,y)=\frac{L(t,y)-a A_x(y)}{1-a}
```

maps $`C_x`$ to $`A_x`$. Thus one can refresh $T$ from its own law with probability $a$, then apply $`K_x`$, to obtain exactly $L$ conditionally on $T$. This representation is only used for an inequality conditional on the input. In particular it does not give the decoder an input-dependent rule.

The independent refresh operators are the simple product semigroup at time $`-\ln(1-a)=-2\ln(1-p)`$. Corollary 1.9 gives the required log-Sobolev constant four, so Corollary 6.4 lower bounds the product expectation by the two $L^p$ quantities for $f$ and $`(\bigotimes_i K_{x_i})g`$. Both functions take values in the unit interval. Their $p$-th powers dominate them, giving (2). The exponent is independent of length.

## From small violation to a common support

Feed any protocol the product prior $`\pi`$. Write $J$ for the message and seed together. At site $i$ set

```math
U_i=(J,T_{-i}),\quad P_i=\mathcal L(X_i\mid U_i),\quad D_{iz}(X^n,J)=\Pr(Z_i=z\mid X^n,J),\quad W_i(z)=\mathbb E[D_{iz}(X^n,J)\mid U_i].
```

The probabilities $`D_{iz}`$ have already averaged out the entire observation. In general $`W_i`$ is different from the law of $`Z_i`$ given $`U_i`$. We need $`W_i`$ to keep an upper bound on the original report entropy given input and message, without conditioning the actual decoder on the refinement.

For a fixed $z$ put $`G(U_i)=\sum_{x:(x,z)\notin E}P_i(x)`$. We show for error $`\epsilon`$ that

```math
\mathbb E[G(U_i)W_i(z)]\le (\epsilon/c)^p . \qquad (3)
```

Given $`J,T^n`$, the report is independent of the input because only the degradation $L$ and decoder coins are needed. Adding $`T_i`$ to $`U_i`$ multiplies the posterior probability of each state by $`C_x(T_i)`$ divided by a probability at most one. Thus the forbidden posterior mass is at least $`cG`$. Write $`g_J(Y^n)`$ for the decoder probability of letter $z$ at $i$. The violation probability bounds

```math
\epsilon\ge\Pr((X_i,z)\notin E,\ Z_i=z) \ge c\,\mathbb E[G(U_i)g_J(Y^n)] .
```

Now condition on the full input and $J$. Apply (2) with $`f=G`$ as a function of the other refined observations and $`g=g_J`$. The conditional mean of the latter is $`D_{iz}`$. Average and apply Jensen for the convex power $`1/p`$. This gives

```math
\epsilon/c\ge \left(\mathbb E[G(U_i)D_{iz}(X^n,J)]\right)^{1/p} =\left(\mathbb E[G(U_i)W_i(z)]\right)^{1/p}.
```

In particular the mean probability assigned outside $E$ by the product $`P_i W_i`$ tends to zero at every fixed refinement strength, uniformly over sites. Using the actual conditional output instead would omit the reverse inequality that pays for the unconditioned entropy.

## Entropy charges

Let $`j=H(\mathrm{message}\mid X^n,\mathrm{seed})/n`$. For budgets $`R,S`$ at block length $n$, independence of the seed and $`X^n\to T^n\to Y^n`$ give

```math
n(R-j)\ge I(X^n;J\mid Y^n)\ge I(X^n;J\mid T^n)\ge n h_C(\pi)-\sum_i\mathbb E h_C(P_i).
```

The second inequality uses the fact that $J$ depends on the input and independent coins only. The final step is conditional subadditivity and the posterior channel $`T_i\mid X_i,U_i=C_{X_i}`$. For the report, continuity from vanishing row TV, the seed and message charge, subadditivity and concavity give

```math
nH_{\pi B}(Z\mid X)-o(n) \le H(Z^n\mid X^n)\le n(S+j)+\sum_i\mathbb E H(D_i(X^n,J)) \le n(S+j)+\sum_i\mathbb E H(W_i).
```

Take a uniform site. For each fixed $`\delta`$, pass to a subsequential limit of the law of $`(P_i,W_i)`$ on the compact product of simplices. Its first barycenter is $`\pi`$ and by (3) it lives on pairs with product supported in $E$. Let $`\delta\downarrow0`$ **after** this length limit and take a further weak limit. The support condition is closed, and $`h_C`$ tends uniformly to $`h_A`$ by continuity on compact finite alphabets. Combining the bounds and using $`j\ge0`$ proves (1) with $`H(W_i)`$ in place of $`\log_2|D|`$ at the limit. Preserve both entropy averages and the prior by a finite convex combination on this compact set. Use the support of each limiting output vector for $D$ and upper bound entropy by its log size. This proves the necessary condition.

## Attainment in the transitive case

Use any mixture in (1) for uniform $`\pi`$. Choose a component and a uniform group element $g$ independently. Draw an input according to the translated prior $`gP`$ and, independently given those choices, a report uniformly on $`gD`$. Call the two choices together $U$. The law of the pair is supported on $E$ and invariant, hence uniform on $E$. The group is transitive on states, since every row is nonempty. In particular the input is uniform and $`Z\mid X=B`$.

Use this conditional encoder $`U\mid X`$ and the uniform report kernel given $U$, ignoring the observation in the final output step. The observation is still available for recovering the auxiliary. Under the uniform prior,

```math
I(X;U\mid Y)=h_A(\pi)-\mathbb E h_A(P),\qquad I(Z;U\mid X)=H_{\pi B}(Z\mid X)-\mathbb E\log_2|D|.
```

The first information is concave in the input prior and invariant under the group, so averaging yields its maximum at the uniform prior. The second information is linear in that prior and invariant, hence constant. Therefore these same kernels work for **every** prior in [the sufficient region](i20-coins-conversion.md#independent-products-and-a-simple-sufficient-region). This proves exactness. Every normalized exact-block region is operationally sufficient by applying the coding theorem to blocks and sending a bounded leftover directly. Thus the closure over all exact block sizes coincides with the operational region in this case.

## A discontinuity of the private cost

Even without symmetry of $A$, consider a ternary input and the report uniform on the other two letters. For every strictly positive $A$,

```math
R_{\rm private}=\max_\pi H_\pi(X\mid Y).
```

Indeed on any allowed rectangle the support sizes have product at most two. Thus $`h_A(P)+\log_2|D|\le1`$, and the sum bound in (1) gives the lower rate with zero seed. The exact single-letter choice $`U=X`$ achieves it by recovering the input and privately sampling the report.

Now start from a fair erasure channel on three inputs. With probability $`\eta\gt0`$ replace the observation by a uniform symbol among all four observation symbols. The private rate for each fixed positive $`\eta`$ tends to $`(\log_2 3)/2`$ as $`\eta\downarrow0`$ by entropy continuity and symmetry. At zero noise the [fair mask code](i20-coins.md) at `607209c83` costs $`\log_2(3/2)/2`$, a jump of one half bit. The order of limits matters. This perturbation loses the advance-event promise, since no positive observation channel can realize a singleton event having both a zero and a positive target probability. This example belongs to the arbitrary finite-channel question.

## Remaining gap and checks

For general channels the support bound alone need not give the actual target probabilities. It also uses the fixed positive lower bound on the observation transition, which fails for the [two-letter separation](i20-coins-seed-region.md). No equality for arbitrary experiments is concluded.

[Lean](i20-coins-regular-support.lean) checks `SupportTransfer.posterior`, `product` and `ternary` using `propext`, `Classical.choice` and `Quot.sound`. [Python](i20-coins-regular-support.py) checks the refresh factorization, 65,536 pairs of events for one three-site refinement and 12 ternary rectangles by exact arithmetic. The general product inequality relies on the cited reverse hypercontractivity theorem. The entropy, limiting and orbit proofs are handwritten and await independent review. No priority claim is made.

```sh
python3.13 -B metrics/information-dec20/i20-coins-regular-support.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-regular-support.lean)
```
