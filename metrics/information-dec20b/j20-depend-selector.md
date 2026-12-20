# A shared label can give exact local fits at bounded entropy

DEPEND · Family 442 · j20-depend-selector · 20 December 2026 · start `4f1152f10`. After [the fixed fit](j20-depend-localfit.md) `595d12a1e` and [the summary test](j20-depend-quadratic.md) `a1ee24476`. Author counterexample. Independent review and priority open. No class obligation changes.

## Decision

For every fixed $`d\ge3`$ and every fixed TV tolerance $`\epsilon\gt 0`$, there are arbitrarily large positive binary targets $P$ with uniformly bounded absolute singleton logits and one positive quadratic competitor $Q$ with $`\mathrm{TV}(P,Q)\lt \epsilon`$. Yet a deterministic label $`J=J(X)`$ of entropy $`O(1)`$ selects a score of degree $d$ with **exact** predictions. Every score in the menu has the same strong matching in absolute value and linear squared top energy.

The selector observes all visible bits once, before any query. The test freezes that one label for all sites of the sampled word. The comparison is to the ordinary true conditional, with no conditioning on the label. On every word $x$ and every site $j$,

```math
\sigma(\partial_j F_{J(x)}(x_{-j})) = P(X_j=1\mid X_{-j}=x_{-j}). \qquad (1)
```

Here $`\partial_j`$ means the value at one minus the value at zero and $`\sigma`$ is the logistic function. Thus even with zero error, $`\log K+H_P(J)=O(1)`$ for $`K=1`$. Visible Gibbs competitors of degree at most $`d-1`$ allow arbitrary strengths and cross interactions with the component index as their only hidden variable. Precision, computation and randomness are free. This example uses no random selection or latent variable. Entropies and scores use natural logs.

## Exact fit at a word

Use $`n=dm`$ even with $m$ disjoint blocks $`B_i`$ of size $d$. Let $T$ count blocks of odd parity and put $`k=\sum_j x_j-n/2`$. Take

```math
P(x)\propto\exp(g(T(x))+h(k(x))),\qquad g=\lambda(1,1,-1,-1)\ \text{periodically from residue zero},\qquad \lambda\gt 0 .
```

For now $h$ is any real function on the integers. The label is $`J=(r,c)=(T\bmod 4,k)`$. For a function $f$ on the integers put

```math
A_f(s)=\frac{f(s+1)-f(s-1)}2,\qquad B_f(s)=\frac{f(s+1)+f(s-1)-2f(s)}2.
```

For $`u=\pm1`$ the increment of $f$ is $`A_f(s)u+B_f(s)`$. Use the score

```math
F_{r,c}(y)= A_g(r)T(y)+ A_h(c)(k(y)-c)+ (B_g(r)+B_h(c))(k(y)-c)^2. \qquad (2)
```

Every single flip changes $T$ by $`u=\pm1`$ and $k$ by $`v=\pm1`$. At the selected label the score change equals

```math
A_g(r)u + A_h(c)v+(B_g(r)+B_h(c))v^2=g(T+u)-g(T)+h(c+v)-h(c).
```

This is the exact true log weight change from either endpoint, with the label chosen at that endpoint, proving (1). Both $`|A_g(r)|`$ and $`|B_g(r)|`$ equal $`\lambda`$. Since

```math
T(y)=\frac12\sum_{i=1}^m\left(1-\prod_{j\in B_i}(1-2y_j)\right),
```

the only degree $d$ coefficients after multilinear reduction are $`(-2)^{d-1}A_g(r)`$ on the matching. Their squared sum is $`m4^{d-1}\lambda^2`$. This holds for **all** labels, including unattained pairs, in odd and even orders alike.

## One rival and the cost of selection

With $`h=0`$ the uniform law suffices. The density ratio is between $`e^{-2\lambda}`$ and $`e^{2\lambda}`$, absolute true logits are at most $`2\lambda`$ and the menu has at most $`4(n+1)`$ labels. This already refutes a linear lower bound using log menu size.

For bounded entropy take an integer $`R\ge1`$ and put

```math
h(c)=\begin{cases} -c^2 & |c|\le R,\\[0pt]
R^2-2R|c| & |c|\gt R . \end{cases} \qquad Q(x)\propto \exp(-k(x)^2). \qquad (3)
```

The true absolute logits are bounded by $`2R+2\lambda`$. Let $`P_0`$ omit $g$ from $P$. On $`|k|\le R`$ the conditional laws of $`P_0`$ and $Q$ agree. The central binomial count dominates all others, so each law gives the complement probability at most $`2\sum_{s\gt R} e^{-s}`$ since $`h(s)\le-|s|`$ on integers. Matching their common central mass and then using $`P/P_0\ge e^{-2\lambda}`$ gives

```math
\mathrm{TV}(P,Q)\le 1-e^{-2\lambda}+2\sum_{s\gt R}e^{-s}.
```

Choose $R$ large and $`\lambda`$ small once for the desired tolerance. The matching strength remains a positive constant in dimension. Also $`P(k=s)\le e^{2\lambda-|s|}`$, so $`\mathbb E_P|k|`$ is uniformly bounded. Comparing to the probability weights $`e^{-|s|}/Z`$ on the integers by nonnegative relative entropy gives

```math
H_P(J)\le\log4+H_P(k)\le\log4+\log Z+\mathbb E_P|k|=O(1).
```

This claim concerns entropy. The full support size of the label still grows.

## Why the distinction matters

* **Changing labels.** Every flip changes the label. With $`h=0`$, flip two equal bits in a block, always possible for $`d\ge3`$. The true score returns to its initial value, while (2) frozen at the start changes by $`4B_g(r)`$, of absolute value $`4\lambda`$. Thus accuracy at a new word with its own label cannot give [the fixed row estimate (5)](j20-depend-localfit.md#from-a-random-bit-to-its-whole-matched-row). The fitted value of the queried conditional itself agrees at both ends of each edge.
* **Low-order summaries.** For block count $t$, the quadratic $`t-2\binom t2=2t-t^2`$ equals its parity modulo four. Thus $J$ is a function of a quadratic sum and an affine count, jointly of polynomial range. The target itself is a tilt of the uniform law by these summaries. [The summary theorem (1)–(3)](j20-depend-quadratic.md#statement) needs a single strong polynomial residual in the log density. In fact it excludes such a residual here under its other hypotheses. The high coefficient in (2) changes sign with the label.
* **Without the energy bound.** For a uniform target use the total count $C$, label $`c=C(x)`$ and score $`(C-c)^3-(C-c)`$. It is zero at the word and its neighbors, but its cubic coefficients are six on every triple. This supervisor control spends $`36\binom n3`$ in squared top energy.
* **Comparison with pseudolikelihood.** [Chatterjee, Lemma 1.2](https://arxiv.org/pdf/math/0604634#page=4) controls the derivative of log pseudolikelihood at the generating parameter of a quadratic spin law. Here the selector changes the fitted law from word to word. The calculation uses individual conditional probabilities and no estimation theorem.

[Lean](j20-depend-selector.lean) checks the signed increment, the exact two-summary edge identity and the frozen two-flip calculation at trust zero with standard axioms. [Python](j20-depend-selector.py) checks 154 attained models by multilinear inversion, 315,392 directed flips and 13,312 frozen two-flip failures for orders three through six, with exact base-two scores and overlap tests. General coefficient, entropy and tail bounds are handwritten.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-selector.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-selector.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
