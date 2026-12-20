# A common highest-order term in every local fit can come from collective counts

DEPEND · Family 442 · j20-depend-shared · 20 December 2026 · start `daa6b4923`, continued under the first window reset. After [the changing-sign selector](j20-depend-selector.md) `daa6b4923`, [fixed local fit](j20-depend-localfit.md) `595d12a1e` and [global summary theorem](j20-depend-quadratic.md) `a1ee24476`. Author counterexample. Independent review and priority open. No class obligation changes.

## Decision

The proposed implication fails already at $`d=7`$. The construction also works at every fixed $`d\ge9`$. For every $`\epsilon\gt 0`$ there are positive binary laws $P$ in arbitrarily large dimensions $n$ satisfying all of the following.

* A deterministic label $`J(X)`$ of entropy $`O(1)`$ is chosen from the whole word before any query. For **every word and every site**, one shared score $`F_{J(X)}`$ gives the exact target conditional probability at that exterior. The target conditional does not condition on $J$.
* Every fitted score has the **same signed coefficients of degree $d$**. These are unit in magnitude on a partition into $d$-sets and zero elsewhere, with squared sum $`n/d`$. Only terms of degree at most $`d-1`$ depend on the label.
* The mean of the maximum absolute true singleton logit is bounded independently of $n$.
* A single visible law $Q$ of log degree at most $`d-1`$ satisfies $`\max_x P(x)/Q(x)\le1+\epsilon`$. Hence $`\mathrm{TV}(P,Q)\le\epsilon/(1+\epsilon)`$.

The component label is the only allowed hidden variable of the rival. Interactions across visible blocks, strengths, sampling, precision and computation are unrestricted. Here $`K=1`$ and $`\log K+H_P(J)=O(1)`$. Even charging log menu size costs only $`O(\log n)`$. Scores and entropy use natural logs.

The mechanism is a cubic function of several counts. On a single flip its third-order remainder is exactly the change of a common high-order monomial. A local fit can use that monomial and put all remaining adjustments into lower orders. The generating score itself depends only on the counts.

## Signed counts with a common center

Use $`2m`$ blocks of size $d$, with signs $`e_i=1`$ on the first half and $`e_i=-1`$ on the second. Thus $`n=2md`$. For each position $`a\in[d]`$, partition the other $`d-1`$ positions into three groups $`U_{a1},U_{a2},U_{a3}`$ whose sizes differ by at most one. Set

```math
S_{aj}(x)=\sum_{i=1}^{2m}e_i x_{ia}\prod_{b\in U_{aj}} x_{ib}, \qquad D(x)=\sum_{i=1}^{2m}e_i\prod_{b=1}^d x_{ib}.
```

Write $`p=3d`$, $`q=1+\lceil(d-1)/3\rceil`$. Each $`S_{aj}`$ has degree at most $q$, and $`2q\le d-1`$ in the stated orders. This inequality is the exact degree budget used below. For $`s\in\mathbb Z^p`$ define

```math
C(s)=\sum_{a=1}^d s_{a1}s_{a2}s_{a3},\quad H(s)=C(s)-L\sum_{a,j}s_{aj}^4,\quad G(s)=-(L-1)\sum_{a,j}s_{aj}^2 . \qquad (1)
```

Take $`L\gt 1`$ sufficiently large depending only on $`d,\epsilon`$. Define $`P\propto \exp H(S)`$ and $`Q\propto \exp G(S)`$. In particular $Q$ has the required degree. No degree restriction is imposed on the actual log density of $P$ in the local-fit test.

Here is the key identity. If $y$ differs from $x$ at just bit $`(i,b)`$ and $`u=S(y)-S(x)`$, then

```math
u_{aj}\in\{-1,0,1\},\qquad C(u)=D(y)-D(x). \qquad (2)
```

Indeed at each center $`a\ne b`$ at most one count in its triple can change. At center $b$ the three changes are the three disjoint neighbor products times the same sign $`e_i(y_{ib}-x_{ib})`$. That sign cubed is itself, giving exactly (2).

## The selected score

Use $`J(x)=S(x)`$. At fixed label $s$ put $`u=S(y)-s`$ and define the following score as a function of the candidate word $y$,

```math
\begin{aligned} F_s(y)={}&D(y)+ C(s+u)-C(s)-C(u)\\[0pt]
&-L\sum_{a,j}\left[(4s_{aj}^3+4s_{aj})u_{aj}+(6s_{aj}^2+1)u_{aj}^2\right]. \qquad (3) \end{aligned}
```

The combination of three cubic terms leaves only linear and quadratic terms in $u$. The entire part after $D$ has degree at most $`2q`$ in the visible bits. This proves the common signed tensor assertion, including for labels of zero probability. The formula is a global score defining a positive law at each fixed label.

For $`v\in\{-1,0,1\}`$,

```math
(z+v)^4-z^4=(4z^3+4z)v+(6z^2+1)v^2.
```

Take $`s=S(x)`$ and any single flip to $y$. This quartic identity and (2) imply

```math
F_s(y)-F_s(x)=H(S(y))-H(S(x))=\log(P(y)/P(x)). \qquad (4)
```

A binary conditional probability is determined by this ratio and which endpoint contains the one. Thus the error in [the singleton test (2)](j20-depend-localfit.md#a-fixed-error-tolerance-suffices) vanishes identically with this choice of label.

## Concentration and one-component approximation

Let $`N(s)`$ count the words with $`S(x)=s`$. Let $`f(z)`$ count half words with unsigned vector of counts $z$. The equal halves give

```math
N(s)=\sum_z f(z) f(z-s)\le\sum_z f(z)^2=N(0)
```

by Cauchy–Schwarz. No independence among the summaries or lattice approximation is required. On integers $`|abc|`$ is at most $`\max(|a|,|b|,|c|)^4`$, so

```math
H(s)\le -(L-1)\sum_{a,j}s_{aj}^4\le G(s).
```

With partition functions $`Z_P,Z_Q`$, the central term gives $`Z_P\ge N(0)`$ and hence

```math
\max_x\frac{P(x)}{Q(x)} \le\frac{Z_Q}{Z_P} \le\sum_{s\in\mathbb Z^p}\exp(G(s)) \le\left(1+\frac{2}{\exp(L-1)-1}\right)^p . \qquad (5)
```

This tends to one as $L$ increases, uniformly in dimension. Also $`P(J=s)\le\exp(-(L-1)\sum s_{aj}^4)`$, so every fixed moment of $`\|J\|_\infty`$ is bounded. Comparing to the reference distribution on $`\mathbb Z^p`$ proportional to $`\exp(-\|s\|_1)`$ by nonnegative relative entropy yields $`H_P(J)=O(1)`$. Each coordinate lies in $`[-m,m]`$, giving polynomial range. By (1) and the unit changes in (2), every singleton absolute logit at the sampled word is at most $`O_{L,d}((1+\|J\|_\infty)^3)`$. This gives the asserted bound even for the expected maximum.

## Scope and adverse tests

* At the all-ones word $`S=0`$. Turn off two bits in one positive block. At the two corresponding centers all three counts drop by one, and at each other center at most two drop. Thus $`C(u)=-2`$ whereas $D$ drops by one. The quartic increments still fit exactly. The frozen score overestimates the true change by one. The example does not establish a result for fitting the whole row with one frozen label.
* In [the previous obstruction](j20-depend-selector.md#exact-fit-at-a-word) the leading sign changed with the label. Here $D$ is fixed. Nevertheless the true log density is a pure function of $S$ and admits no strong global residual satisfying [the summary theorem](j20-depend-quadratic.md#statement) under these bounds. Equation (4) uses a different equality at each word. It does not give a representation of the form $`\log P=D+\text{lower orders}+g(S)`$.
* [Chandrasekaran and Klivans, v1 Lemma 4.3](https://arxiv.org/pdf/2411.11174v1#page=13) detects a maximal coefficient of a fixed polynomial under a smooth signed-bit law. Even an exact identity for selected singleton changes need not be an identity for a single fixed polynomial on a neighborhood.
* The balanced three-group calculation reaches degree at least $d$ when $`3\le d\le6`$ or $`d=8`$. No conclusion for those orders is claimed. A criterion for a genuine residual must exclude this way of producing a shared highest term from adaptive fits. A natural further test is accuracy under simultaneous changes with the same label frozen.

[Lean](j20-depend-shared.lean) checks the cubic remainder, quartic increment, common-sign product and scalar correlation inequality at trust zero with standard axioms. [Exact Python](j20-depend-shared.py) enumerates all 229,376 directed flips and 4,525 occupied count vectors on two seven-bit blocks, checks (5) with base-two weights and tests 23,040 further edges on seeded words in orders nine through eleven. The global degree, entropy and moment bounds are handwritten.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-shared.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-shared.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
