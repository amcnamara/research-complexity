# A one-site upper bound against every partner

**COINS · i20-coins-jointcode · 20 December 2026.** This tests the [equivalent entropy question (1)](i20-coins-jointcode-entropy.md) at `390f368b8`. There is a concave upper bound on the extra score an experiment can supply in any product. We characterize **exactly** when its own powers can attain that bound. The bound is strict whenever the maximizing one-site laws require more than a single postprocessing of the observation. The proof uses independent replacement of half a history as in [the endpoint argument](i20-coins-endpoint-overlap.md) at `09c1a6897`, now with arbitrary input laws and no transcript.

## The bound

Fix finite real arrays $`f(x,y),g(x,z)`$ and $`t,\lambda\gt0,\ t+\lambda\lt1`$. Write $`L=\mathbb E[f(X,Y)+g(X,Z)]`$ at one site. In a word use the expected sum. For any law on three words, with entropies of entire words, let

```math
\begin{aligned} J&=(1-t)H(X\mid Y,Z)+tH(Y\mid X)+\lambda H(Z\mid X)+L,\\ P&=J-tI(X;Z\mid Y)\\  &=H(X\mid Y,Z)+\lambda H(Z\mid X)+t(H(Y)-H(X))+L . \end{aligned}
```

Let $B$ be the maximum of the **concave** functional $J$ on one-site laws. Let $`\Psi`$ be the supremum of $`P/n`$ over arbitrary laws at all lengths $n$. In products add the score arrays.

**Theorem.**

```math
\Psi_1+\Psi_2\le\Psi_{12}\le\min\{B_1+\Psi_2,\ \Psi_1+B_2\}.\qquad (1)
```

For a single experiment the following are equivalent.

- $`\Psi=B`$.
- Some one-site maximizer of $J$ has a report that is a postprocessing of the observation, $`X-Y-Z`$.
- Every one-site maximizer has this property.

Thus whenever either experiment passes the postprocessing test there is equality in the first inequality of (1) against every partner. In general the advantage is bounded above by the smaller of the two individual slacks. An example with two strict slacks still requires a lower bound on the joint score beating the separate regularized scores.

**Proof of (1).** The lower bound uses independent repetition. For the upper bound take any joint trial, using subscripts for factors and whole words within each. Its $J$ is at most $`J_1+\mathbb E J_{2\mid Y_1}`$, evaluating the second functional on the conditional law. Indeed expand each of the three conditional entropies in the order of factors. Keep $`Y_1`$ in the second term of each and drop remaining information from the other factor. Also

```math
I(X_1,X_2;Z_1,Z_2\mid Y_1,Y_2)\ge I(X_2;Z_2\mid Y_1,Y_2).
```

Hence $`P_{12}\le J_1+\mathbb E P_{2\mid Y_1}\le n(B_1+\Psi_2)`$, using subadditivity of conditional entropy to bound $`J_1`$. Exchange factors. The same proof works with the two single-length maxima in place of $`\Psi`$ on the upper side. If one maximizer is Markov it attains $B$ already at length one, proving that implication.

## What equality forces

Assume $`\Psi=B`$. Take a sequence of laws on $`\mathbf X,\mathbf Y,\mathbf Z`$ of lengths $`n\to\infty`$ with $`P/n\to B`$. Pass to a subsequence on which the pooled one-site law converges to $p$. By subadditivity and concavity $p$ maximizes $J$, the decoder defect $`I(\mathbf X;\mathbf Z\mid\mathbf Y)`$ is $`o(n)`$, and all three normalized conditional entropies in $J$ converge to their respective one-site values under $p$. This uses strict positivity of the three coefficients in $J$.

Any maximizer has positive $`XY`$ and $`XZ`$ cells and positive $`X\mid y,z`$ for every used $`y,z`$. Indeed mix with a full-support law with weight $v$. Each conditional entropy has loss at most $`O(v)`$ by concavity, and gains order $`v\log(1/v)`$ in a conditioning cell of positive mass with a missing letter. Starting with any positive $`y,z`$ shows every input occurs, then apply the other two entropies to that input. Scores are finite.

Use $`A=p_{Y\mid X},D=p_{Z\mid X}`$. By the entropy limits and pooled cross entropies,

```math
\mathbb E D_{\rm KL}(q_{\mathbf Y\mid\mathbf X}\Vert A_{\mathbf X}^{\otimes n})=o(n),\qquad \mathbb E D_{\rm KL}(q_{\mathbf Z\mid\mathbf X}\Vert D_{\mathbf X}^{\otimes n})=o(n). \qquad (2)
```

Here the products use the successive input letters. There is **no** required product structure of the input law. Restore a word $`\mathbf V`$ with independent rows $A$ given the full input by the [sequential coupling](i20-coins-endpoint-overlap.md#restore-the-observations). Couple each conditional observation given past observations maximally to its row, with the coupling independent of reports conditional on the input and original observation. The expected fraction of mismatches tends to zero by (2), the chain rule and Pinsker. Specifying the edits and new symbols gives $`H(\mathbf Y\mid\mathbf V)+H(\mathbf V\mid\mathbf Y)=o(n)`$. Thus replacing the observation by $`\mathbf V`$ preserves the pooled limit, all stated entropy limits and the sublinear decoder defect. In particular

```math
H(\mathbf X\mid\mathbf V)=H(\mathbf X\mid\mathbf V,\mathbf Z)+o(n)=nH_p(X\mid Y,Z)+o(n).\qquad (3)
```
## A posterior predictable without the observation noise

Pick a site $i$ uniformly and an independent uniform $`u\in[0,1]`$. Put other sites independently into $S$ with probability $u$ and denote the complement among other sites by $F$. Define

```math
T=(i,S,\mathbf X_S,\mathbf V_F),\qquad Q=q_{X_i\mid T},\qquad Q_y(x)=\frac{Q(x)A_x(y)}{\sum_a Q(a) A_a(y)} .
```

This is the mixed history of a uniform permutation. By the chain rule the mean $`H(X_i\mid T,V_i)`$ equals $`H(\mathbf X\mid\mathbf V)/n`$, since observations at past inputs already given are redundant. Throughout, conditional entropies include averaging over the random site and sets. Similarly $`H(X_i\mid T,V_i,Z_i)\ge H(\mathbf X\mid\mathbf V,\mathbf Z)/n`$ by restoring the dropped conditioning. From (3), with $`H(X_i\mid V_i,Z_i)\to H_p(X\mid Y,Z)`$, we get

```math
I(X_i;Z_i\mid T,V_i)=o(1),\qquad I(X_i;T\mid V_i,Z_i)=o(1). \qquad (4)
```

Consequently $`Q_{V_i}`$, the law of the input after the own observation, is within $o(1)$ in expected squared distance of $`p_{X\mid V_i,Z_i}`$, taking $p$ on the limiting support and completing null entries arbitrarily. This follows by Pinsker through the posterior given $`T,V_i,Z_i`$ and convergence of the finite pooled laws.

Now replace a uniformly random half in expectation of $F$ by the corresponding true inputs, making each choice independently with probability one half. Denote the updated history and prior by $`T',Q'`$. The selection density for past inputs becomes $`(1+u)/2`$. The law of the history choice is therefore dominated by twice the original law. Both bounds (4) remain true since their conditional divergence representations, using the same original pooled reference for the second, have nonnegative integrands. In particular $`Q'_{V_i}`$ is close in mean square to the **same** pooled posterior. Bayes inversion of an update at $y$ is normalization after division by $`A_x(y)`$. The finite positive matrix $A$ makes these inverses uniformly continuous. Thus $`\mathbb E\|Q-Q'\|^2=o(1)`$.

Conditional on $`i,S,\mathbf X`$ the history prior $Q$ is a function of independent observation noises on $F$. For any fixed replacement set $`C\subseteq F`$, the prior $`Q'`$ uses only the noises outside $C$ and the given inputs. Therefore

```math
\mathbb E\|Q-\mathbb E[Q\mid i,S,\mathbf X]\|^2\le 2\mathbb E\|Q-Q'\|^2=o(1).\qquad (5)
```

Indeed for each coordinate of $Q$ expand in products of orthonormal bases of the noise spaces, with the first basis function constant. For fixed $C$ even the best predictor using the remaining noises loses the squares of all coefficients involving a site of $C$. A nonconstant term involving $d$ noises is removed with probability $`1-2^{-d}\ge1/2`$. Sum over terms and coordinates. This proof of (5) does not need an independent second observation word.

## Recovering a one-site rule

Take a further weak limit of $`Q,X_i,V_i,Z_i`$, with the simplex coordinate compact. Write the limit as $`Q,X,Y,Z`$. Its $`XYZ`$ margin is $p$. Since $`Q`$ is the conditional law given the history, the limit satisfies $`\mathcal L(X\mid Q)=Q`$ and $`\mathcal L(Y\mid X,Q)=A_X`$. These identities pass by testing continuous functions of the prior. The posterior comparison after (4) gives

```math
\mathcal L(X\mid Q,Y,Z)=Q_Y=p_{X\mid Y,Z}\quad\text{almost surely}.
```

For the first equality, (4) makes the law conditional on $`T,V_i,Z_i`$ close to the Bayes update in mean, and that update is continuous. By positivity of $`p_{X\mid Y,Z}`$ on used pairs, $Q$ itself has full support almost surely.

On the other hand $`\mathcal L(Z\mid Q,X)=D_X`$. Indeed the second estimate in (2) and subadditivity give

```math
n^{-1}\sum_i \mathbb E D_{\rm KL}(q_{Z_i\mid\mathbf X}\Vert D_{X_i})=o(1).
```

The predictor in (5) depends only on the inputs and independent history choices, so the assertion follows for it by Pinsker. It follows for $Q$ in the limit by (5) and uniform continuity of test functions. This step retains all possible correlations of the report with the actual observation.

Condition now on a typical value of $Q$. The conditional report kernel given $`Y,Q`$ is independent of $X$, and it converts $A$ to $D$ on **every** input since the prior has full support. Thus at the input law of $p$ we may realize both margins by a Markov coupling. Replacing $p$ by that coupling increases $J$ by $`(1-t)I_p(X;Z\mid Y)`$. Optimality forces this increase to be zero. Every other maximizing law has the same rows $`A,D`$ by equality in concavity of $`H(Y\mid X),H(Z\mid X)`$ at their mixture with $p$ and positivity of input marginals. The same argument applies to them, proving the theorem.
## Equivalent matrix test and a noisy control

There is a direct finite formula for testing candidate lower bounds. Set $`r=1/(1-t),\ a=1/(1+\lambda)`$ and let $`F_{xy}=2^{f(x,y)},G_{xz}=2^{g(x,z)}`$. For nonnegative rows let $`\|v\|_b=(\sum_j v_j^b)^{1/b}`$ even for $`b\lt1`$. The maximum of $P$ over all one-site laws is the base-two log of

```math
\max_{D\ge0,\ D\ne0} \frac{\big\|(\|(G_{xz}\sum_y F_{xy}D_{yz})_z\|_a)_x\big\|_r} {\big\|(\|(D_{yz})_z\|_1)_y\big\|_r} .\qquad (6)
```

Here $D$ is a variable matrix. Indeed fix the denominator to be one. By the log-sum variational identity first on $x$, then $z$ given $x$, then $y$ given both, the log numerator is the maximum of

```math
L+(1-t)H(X)+(1+\lambda)H(Z\mid X)+H(Y\mid X,Z)+\mathbb E\log D_{YZ}.
```

Maximize the last expectation by taking row sums $`q_Y(y)^{1/r}`$ with normalized rows $`q_{Z\mid y}`$. This subtracts $`(1-t)H(Y)+H(Z\mid Y)`$ and gives precisely $P$. Terms on zero cells use the usual extended log convention. The same identity on words replaces $`F,G`$ by tensor powers. Hence a gain in the exponent test requires strict superadditivity of the regularized log of (6). One cannot exchange the mixed powers in (6) gratuitously since $`a\lt1\lt r`$.

For explicit controls, take uniform binary input and positive binary symmetric rows $`A,D`$. Choose scores so that $L$ equals

```math
(1-t)\mathbb E\log p_{X\mid Y}(X\mid Y)+t\mathbb E\log A_X(Y)+\lambda\mathbb E\log D_X(Z)
```

where the reference posterior uses $A$ and the uniform prior. Then $`J+ (1-t)I(X;Z\mid Y)`$ is minus the corresponding weighted sum of conditional divergences. If $D$ has larger crossover than $A$, both below one half, add independent noise to the observation. This realizes value zero and proves equality with $B$ against all partners.

For a control with **strict slack**, take binary alphabets, $`f=0`$ and $`g(x,z)=-m\,1_{\{x\ne z\}}`$ with $`m\gt0`$. For $`e=\Pr(X\ne Z)`$,

```math
J\le t+(1-t+\lambda)h_2(e)-me.
```

Indeed the disagreement bit bounds both conditional entropies involving $Z$, and $`H(Y\mid X)\le1`$. Equality holds at every $e$ with fair $X$, an independent fair $Y$ and a binary symmetric report. The maximum occurs at $`e=1/(1+2^{m/(1-t+\lambda)})\lt1/2`$, so this maximizer cannot be Markov. The theorem gives $`\Psi\lt B`$ even allowing all lengths. A finite test for a strict product gain still needs a comparison below both upper bounds in (1).

## Why strict slack alone is insufficient

If either of the two positive matrices $`F,G`$ in (6) has rank one in either experiment, there is no product gain against any partner, even before taking limits. This includes the strict-slack example above.

Suppose first $`f_1(x,y)=u(x)+v(y)`$. In the joint $P$ drop $`Y_1`$ from the conditioning in $`H(X\mid Y,Z)`$ and use $`H(Y)\le H(Y_1)+H(Y_2)`$. After separating $`tH(Y_1)+\mathbb E v(Y_1)`$ this leaves a problem with constant first observation. Equality in this removal is possible by taking $`Y_1`$ independent of everything else. Likewise if $`g_1(x,z)=u(x)+v(z)`$, drop $`Z_1`$ from the conditioning and use $`H(Z\mid X)\le H(Z_1)+H(Z_2\mid X)`$. The separated term is $`\lambda H(Z_1)+\mathbb E v(Z_1)`$, leaving constant first report.

To split with constant observation or report, order the factors so the observation of the second or report of the first is constant. Evaluate the first functional conditional on $`Y_2`$ and the second conditional on $`X_1`$. As in [the mixed history calculation](i20-coins-jointcode-entropy.md#boundary-of-the-test), $`H(Y)-H(X)`$ telescopes and $`H(X\mid Y,Z)`$ is bounded above by the sum of the conditional versions. Here also

```math
H(Z\mid X)\le H(Z_1\mid X_1,Y_2)+H(Z_2\mid X_2,X_1)
```

since $`H(Z_1\mid X_1,Y_2)=H(Z_1\mid X_1)`$ in either constant case. This proves additivity. In the strict-slack example the actual value is therefore the single-letter maximum of $`H(X\mid Z)-tH(X)+\lambda H(Z\mid X)-m\Pr(X\ne Z)`$ plus $t$ from the independent observation.

To reopen the strict-gain question, seek a joint score exceeding two all-length upper bounds **strictly sharper** than $`B_i`$, with all four matrices of rank at least two and neither one-site maximizer Markov. Alternatively show that the loss in the two conditioning orders can always be removed upon regularization. No general equality or strict gain is proved here.

## Checks

[Python](i20-coins-jointcode-bound.py) evaluates 40 exact posterior refresh tests using all masks and 36 floating-point Gibbs identities through the third tensor power. [Lean](i20-coins-jointcode-bound.lean) verifies the scalar identities and bounds `JointBound.raw`, `remove` and `partner` with `propext`, `Classical.choice` and `Quot.sound`. The entropy limits, posterior proof and matrix formula are handwritten. Independent review and priority remain open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-jointcode-bound.py
python3.13 -B metrics/information-dec20/i20-coins-jointcode-entropy.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-jointcode-bound.lean)
```
