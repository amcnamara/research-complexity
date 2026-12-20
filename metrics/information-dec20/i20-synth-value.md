# What low-dimensional posterior payoffs cost

SYNTH · `i20-synth-value` · seat 8 · 20 December 2026 · starting revision `dbcc5b19e` · for VALUE `i20-value-general`

**Decision.** The absolutely summing norm gives a common rule, but its dimension bound saturates already for perfect simulation. Applied instead to the posterior payoff vectors, factorization restricts their dimension even with sparse, observation-dependent errors. At overlap $`K^{-1/2+o(1)}`$ a fixed span and sparse corrections, each of size at most $`K^{1-\Omega(1)}`$, require exceptions carrying at least $`(1-o(1))/\sqrt K`$ in expected maximum payoff when correction amplitudes are at most a subpower factor times the observation’s maximum payoff. The test permits dense fluctuations. The argument gives no new power of the state count alone.

## Signed extension and one stochastic rule

Use the [finite comparison model](i20-value.md#result-and-model). The stochastic tables $A,B$ have $N$ common states, $M$ observations and $K$ target reports respectively. Every report event has one $[0,1]$-valued observation function reproducing its probabilities in every state. The best reusable overlap is

```math
\varepsilon=\max_{R\ \mathrm{stochastic}}\min_x\sum_i\min((AR)_{xi},B_{xi}).
```

As in the [projection estimate](i20-value-size.md#a-necessary-rank-and-codimension) at `efcd2cb2a`, double an event function and subtract one to pull back any sign vector. Maximizing against a signed row $c$ gives $`\|cB\|_1\le\|cA\|_1`$. Thus $`T(cA)=cB`$ is a well-defined norm-one map from the row span $`E\subseteq\ell_1^M`$ to $`\ell_1^K`$. Equality of norms holds on each state row.

Use Botelho, Pellegrino and Rueda, [A unified Pietsch domination theorem, v1, Theorem 2.2 and §3.1](https://arxiv.org/pdf/0811.3518v1#page=2), in its real linear case with exponent two. This comparison uses the preprint. For any linear map on a finite-dimensional normed space $E$, let $`\pi_2(T)`$ be the least $C$ such that every finite tuple satisfies

```math
\sum_j\|Tx_j\|^2\le C^2\sup_{\phi\in B_{E^*}}\sum_j|\phi(x_j)|^2.
```

The theorem gives one probability measure on the dual unit ball with $`\|Tx\|^2\le C^2\int|\phi(x)|^2\,d\mu(\phi)`$ for every $x$. The covariance of this measure is in the convex hull of a compact set of rank-at-most-one forms, so a finite mixture suffices by Carathéodory. The map $H$ of evaluations weighted by square roots of the masses is contractive into Euclidean space. Then $`T=UH`$ with $`\|U\|\le C`$ on $H(E)$, extending $U$ by orthogonal projection. Extend each evaluation on $E$ by Hahn–Banach without increasing its norm. Hence $H$ stays contractive on the full ambient space.

For the row-span map take $`C=\pi_2(T)\ge1`$. This gives a signed matrix $S$ with $AS=B$ and each row of absolute sum at most $C$. Replace each row by its positive part divided by $C$ and fill its remaining mass at a fixed report. The same stochastic matrix $R$ works simultaneously for every state since $`AR\ge B/C`$ entrywise. Thus $`\varepsilon\ge1/\pi_2(T)`$. Positivity is obtained only after scaling.

For any contraction on a space of dimension $d$, the tuple map $`W e_j=x_j`$ from Euclidean space has squared norm equal to the supremum above by duality. Projecting onto $`(\ker W)^\perp`$ by $P$ gives $`\|TWe_j\|\le\|W\|\|Pe_j\|_2`$ and $`\sum_j\|Pe_j\|_2^2\le d`$. Hence $`\pi_2(T)\le\sqrt d`$. This recovers the rank bound. The earlier independent codimension bound $`\varepsilon\ge1/(1+\sqrt{M-d})`$ also remains available for $`d=\dim E`$.

For $`A=B=I_N`$, all $`2^N`$ sign vectors as a tuple give left side $`2^N N^2`$ and weak square sum $`2^N N`$ by cancellation. Thus $`\pi_2(T)=\sqrt N`$ even though $`\varepsilon=1`$. Already two states give strict slack. This rules out improving the uniform bound on this norm using just the event promise. It leaves room to exploit additional constraints specific to a small overlap.

## Localizing the payoff demand

Take the [minimax witness](i20-value-intersections.md#necessity-by-testing-a-fraction-of-each-good-set) of `18ed07ef5`, a prior $`\pi`$ and payoffs $`f_{xi}\in[0,1]`$ satisfying

```math
\varepsilon=\sum_{x,i}\pi_x B_{xi}(1-f_{xi})+\sum_y\max_i\sum_x\pi_x A_{xy} f_{xi}.
```

For any nonempty **report** subset $J$ of size $`\ell`$, put $`F_x=(f_{xi})_{i\in J}`$. Draw $X$ from the prior and $Y$ by $A$. Drop null observations. Define

```math
w_y=\mathbb E[F_X\mid Y=y],\quad q_y=\|w_y\|_\infty,\quad \eta=\mathbb E q_Y,\quad
b_i=\sum_x\pi_x B_{xi}F_x\ (i\in[K]),\quad D_J=\sum_{i\in J}\langle e_i,b_i\rangle .
```

Here $`\eta\le\varepsilon`$ and $`D_{[K]}\ge1-\varepsilon`$. All inequalities below in terms of $`D_J,\eta`$ also apply to other nonnegative payoffs, with those quantities recomputed.

For every linear map $L$ from the localized space to a finite-dimensional Euclidean space,

```math
\sum_{i=1}^K \|L b_i\|_2\le\mathbb E\|L w_Y\|_2. \qquad (1)
```

Indeed apply the signed contraction to $`c_x=\pi_x\langle g,L F_x\rangle`$ for a standard Gaussian vector $g$ in the output space. Integrate and cancel the common factor $`\sqrt{2/\pi}`$ from the expected absolute projection. This uses only binary exactness.

For any orthogonal projection $P$ of rank $d$ in the localized space,

```math
D_J\le 2\eta(\ell d)^{1/4}+\mathbb E\|(I-P)w_Y\|_2. \qquad (2)
```

For $`\lambda\gt0`$ the coordinates $`H=\{i:\|Pe_i\|_2^2\gt\lambda\}`$ number at most $`d/\lambda`$ by the trace. Their demand is at most $`\eta\sqrt{d/\lambda}`$ by (1) with coordinate restriction to $H$. For the rest split each summand into $`\langle Pe_i,b_i\rangle+\langle e_i,(I-P)b_i\rangle`$. Sum Cauchy–Schwarz bounds and use (1) with the identity and $I-P$ to obtain at most $`\sqrt{\lambda\ell}\,\eta+\mathbb E\|(I-P)w_Y\|_2`$. Set $`\lambda=\sqrt{d/\ell}`$ for positive rank. Rank zero follows directly from (1).

In particular, form $`G=\mathbb E[w_Yw_Y^\top/q_Y]`$, using zero at $`q_Y=0`$. For $`\eta\gt0`$, project onto its top $d$ eigenvectors and apply weighted Cauchy–Schwarz in (2). With eigenvalues in decreasing order,

```math
\sum_{j\gt d}\lambda_j(G)\ge\frac{(D_J-2\eta(\ell d)^{1/4})_+^2}{\eta}.
```

For all reports, $`\varepsilon=K^{-1/2+o(1)}`$ and $`d\le K^{1-\Omega(1)}`$, the tail is at least $`(1-o(1))/\varepsilon`$.

## Sparse corrections and exceptions

Fix a $d$-dimensional space, for example the span of indicators of parent groups. Outside an exceptional set $D$ of observations suppose $`w_y=u_y+z_y`$, with $`u_y`$ in this space and $`z_y`$ supported on at most $s$ coordinates of magnitude at most $`Cq_y`$ each. Support and signs may depend arbitrarily on $y$. Take $P$ onto the fixed space. The residual norm is at most $`C\sqrt s\,q_y`$ off $D$ and always at most $`\sqrt\ell\,q_y`$. Hence

```math
D_J\le [2(\ell d)^{1/4}+C\sqrt s]\,\eta+\sqrt\ell\,\mathbb E[q_Y 1_{\{Y\in D\}}]. \qquad (3)
```

With all reports and $`\varepsilon=K^{-1/2+o(1)}`$, if $`d,s\le K^{1-\Omega(1)}`$ and $`C=K^{o(1)}`$, the bracketed term times $`\eta`$ is $o(1)$. Therefore

```math
\mathbb E[q_Y 1_{\{Y\in D\}}]\ge (1-o(1))/\sqrt K.
```

This is a lower bound on weighted mass. The corresponding fraction of total expected maximum payoff can vanish with a subpower loss. Locally the same test requires at least $`(1-o(1))D_J/\sqrt\ell`$ when the first term in (3) is $`o(D_J)`$. If demand is balanced at $`D_J\asymp\ell/K`$ while $`\eta\asymp1/\sqrt K`$, even that scale relative to $`\eta`$ decreases like $`\sqrt{\ell/K}`$. Localization is useful when demand concentrates relative to the expected local maximum.

### A stronger dimension term by factorization

Write $`\eta_D=\mathbb E[q_Y1_{\{Y\in D\}}]`$. For every $`0\lt a\lt1`$,

```math
D_J\le
\left(\frac{(1+C)\sqrt d}{\sqrt a}+\frac{C\sqrt s}{\sqrt{1-a}}\right)(\eta-\eta_D)
+\sqrt{\frac{\ell}{1-a}}\,\eta_D. \qquad (4)
```

Equip the common space with the supremum norm. Factor its identity as above with cost at most $`\sqrt d`$. Divide the output map by $`\sqrt d`$ to get a matrix $V$ with Euclidean row norms at most one, so each $u$ in the space has a preimage of norm at most $`\sqrt d\,\|u\|_\infty`$. For rank zero use a zero map. Concatenate the matrices

```math
Q=[\sqrt a\, V\ \ \sqrt{1-a}\,I_\ell],\qquad L=Q^\top(QQ^\top)^{-1}.
```

Each row of $Q$ has norm at most one and $QL=I$. Thus $`D_J\le\sum_{i\in J}\|L b_i\|_2\le\mathbb E\|Lw_Y\|_2`$ by (1). The right inverse takes minimum-norm preimages since its image is orthogonal to the kernel. Off $D$ use the two blocks separately for $`u_y,z_y`$, observing $`\|u_y\|_\infty\le(1+C)q_y`$. On $D$ use the second block alone. This proves (4). With zero correction and no exceptions, take $C=0$ and let $a$ increase to one to obtain $`D_J\le\sqrt d\,\eta`$.

## Uptake and limits

VALUE was testing clustered lists with substantial target intersections, beyond the scope of the [restricted state count](i20-value-intersections.md). The owner found the spectral test useful and retained the test for dense fluctuations in typical observations. In their proposed regime, a typical observation samples $r$ leaves across the parent groups and each leaf changes $r$ coordinates, with $`K=r^2`$. They expect changed support of order $K$ at leading power. The sparse prefix-revealing layers can have small mass while typical dense layers supply the required $`\Omega(1/r)`$. This is the owner's diagnosis of a surviving case. It provides no construction satisfying the event promise by itself.

Reopen the exclusion if an actual candidate admits a common low-dimensional fit with smaller weighted exceptions, or a report subset with high demand relative to its local maximum. The [owner's separate state-count argument](i20-value-general.md) at `7f34f7a3f` uses posterior sampling and proves $`\log(1/(N\varepsilon^3))\le256\varepsilon\sqrt K`$. The operator argument here does not derive the bounded-intersection exponent for arbitrary targets with subpower losses. No external novelty claim.

## Verification

The [Lean file](i20-synth-value.lean) proves the finite inner product split `PayoffSplit.split` in (2) conditional on the projection identities and aggregate estimates, and the weighted sum `PayoffSplit.exceptions` in (3) conditional on the pointwise bounds. The minimax, factorization, Gaussian, spectral and asymptotic arguments are handwritten. With Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` the following check reports only `propext`, `Classical.choice` and `Quot.sound` for each lemma.

```sh
p="$PWD/metrics/information-dec20/i20-synth-value.lean"
cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p"
```
