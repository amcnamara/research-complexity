# A single overlap threshold with unused tight rows

TIMING · `j20-timing-inclusion` · 20 December 2026 · after [all lower budgets](j20-timing-inclusion-minimum.md) at `b0093912b` and [the capacity scales](j20-timing-inclusion-endpoint.md) at `478d15366`

**The receiver-to-wire inclusion holds at one overlap threshold for every forward budget of a fixed finite channel with linearly independent tight rows.** The maximizing law can leave tight rows unused. The result also holds in the quadratic regime of the capacity classification even with multiple maximizing laws, and in its intermediate regime with a unique maximizing law. The proof compares the variation of the forward objective to the remaining distance to capacity. It uses a bounded number of public choices even when the reverse rates vanish.

## Statement and prior prices

Use the [same model and charges](j20-timing-inclusion-minimum.md#model-and-result). Alice has any input word, Bob any binary request word of prescribed weight fraction tending to $`0\lt\rho\lt1`$. Bob sends once and Alice replies once, without a preliminary header or other data. Bob reports independent outputs of the fixed channel $K$ on requested inputs with dummies elsewhere. Shared independent coins are unlimited and private tapes independent. Require limiting inferior overlap at least $`0\lt\beta\le1`$ uniformly on word pairs, using one minus TV of the whole report after averaging coins.

At forward rate $f$ let $`w_\beta`$ denote the minimum reverse rate in worst-path bits including framing. Let $`b=b_\beta`$ be the least reverse rate when receiver information rates are bounded by $`(\beta b,\beta f)`$, reverse then forward. These condition on own tape and seed with recipient input fixed, taking the supremum over that input and all sender priors. Use closed limiting superior rates per site in bits.

Assume $K$ has positive capacity $C$ and remove unused outputs. Write $`\Pi`$ for its maximizing input laws, $Q$ for the common positive maximizing output, $`\mathcal A`$ for the union of maximizing supports and $`\mathcal T`$ for rows with $`D_{\rm KL}(K_x\Vert Q)=C`$. For $`B\supseteq\mathcal A`$ a useful vector $z$ means

```math
 K_x z=0\quad(x\in B),\qquad
 \min_{\pi\in\Pi}\sum_{x,y}\pi_x K_x(y)z_y\log_2\frac{K_x(y)}{Q_y}\gt0
```

with null summands omitted. Set $m$ by the [capacity classification](j20-timing-inclusion-endpoint.md#statement), checked at [`20b7e8592`](j20-check-endpoint.md).

| Case | Power $m$ | Assumption here |
|---|---:|---|
| A useful vector exists on $`\mathcal T`$ | $2$ | None beyond the fixed model |
| One exists on $`\mathcal A`$ only | $`3/2`$ | Unique maximizing input |
| None exists on $`\mathcal A`$ | $1$ | Linearly independent tight rows |

In these cases there is $`\beta_0(K,\rho)\gt0`$ such that

```math
 w_\beta(f)\le b_\beta(f)
 \qquad\text{for every }f\ge\rho C,\quad 0\lt\beta\le\beta_0 .
 \qquad (1)
```

Linearly independent tight rows imply a unique maximizing input since the common output fixes the weights. One can first remove duplicate or nonextreme rows by the [extreme-row reduction](j20-timing-inclusion-uniform.md#task-and-claim) at `eca65428b`. The hypotheses need only hold after that reduction. These are sufficient conditions.

By `b0093912b` only $`f=C-\delta`$ as $`\delta\downarrow0`$ needs proof. For a pair $`p=(p_0,p_1)`$ of input laws given membership, use the signal tests of [that result](j20-timing-inclusion-minimum.md#prices-used-in-the-proof). Namely for a signal from membership $`S\sim\mathrm{Bernoulli}(\rho)`$ with posterior $q$ and potential response channel $D$, require $`\mathbb E q=\rho,\ \mathbb E qD=\rho K`$. Set

```math
 \begin{aligned}
 A&=h(\rho)-\mathbb E h(q),\qquad A_p=I(S;\text{signal}\mid X),\\[0pt]
 F_p&=\mathbb E[(1-q)I_{p_0}(D)+q I_{p_1}(D)],\\[0pt]
 t(p)&=\tfrac12\sum_i (p_0(i)-p_1(i))^2/(p_0(i)+p_1(i)),\\[0pt]
 L_p&=\min_{F_p\le f} A,\qquad B(v)=\sup_{t(p)\le v} L_p,\qquad
 r_0=B(0),\quad R=B(1),\quad x=(R-r_0)/R .
 \end{aligned}
```

Here $X$ has conditional laws $p$ independent of the signal given membership and $h$ denotes binary entropy. Null summands vanish. Use $`c=\rho(1-\rho)`$. We have

```math
 \begin{aligned}
 r_0\le b\le R,\qquad
 B(v)&\le b+2vxR,\qquad
 b\ge\min_{F_p\le f} A_p+ct(p)r_0,\\[0pt]
 (1-2t(p))A &\le A_p\le (1-ct(p))A.
 \qquad (2)
 \end{aligned}
```

These are [`eca65428b` (3)–(5)](j20-timing-inclusion-uniform.md#measuring-the-dependence-that-can-lower-the-price). We seek a bounded number of experiments covering all priors by $`A_p\le b,F_p\le f`$. As [there](j20-timing-inclusion-uniform.md#one-letter-tests-and-common-coding), each serves its designated empirical priors using two shared-clock labels with vanishing error under the corresponding worst-path budgets. The proposal is a finite mixture of product proposals after any fixed rate slack, so no prior announcement is needed. A public uniform choice once for the whole report gives limiting overlap at least the reciprocal of the number of experiments. For experiments constrained to a common compact convex class the forward cap on a convex set of priors follows by minimax if it holds separately throughout the set. In particular $`B(v)`$ is attained simultaneously on its ball.

## A scale-sensitive lower bound

The classification gives $`R\asymp\delta^m`$. We need a price lower bound using an independent input law, which need not be the correlated test from that classification. There exist an input law $`a_\delta`$ and constants $`k,M\gt0`$ independent of the budget such that

```math
 r_0\ge kR,\qquad A\le R\quad\Longrightarrow\quad F_{(a_\delta,a_\delta)}\ge f-M\delta .
 \qquad (3)
```

For $`m=2`$, use any maximizing input. [The linear expansion (6)](j20-timing-inclusion-endpoint.md#what-a-saving-requires) there gives $`C-F_{(\pi,\pi)}\le O(\sqrt A)`$, proving both bounds.

For the other cases let $`\pi`$ be the unique maximizing input. Its support is $`\mathcal A`$. In the notation of that expansion let $`L_\pi(D)`$ be the first variation of $`I_\pi`$ at $K$ and $`B_a(D)`$ the nonnegative convexity remainder at input $a$, for channels supported on the rows of $K$. Since the estimates here also use $`L_p`$ for a price, we only write $`L_\pi(D)`$ with an explicit channel for this variation. The failure of usefulness on $J$, equal to $`\mathcal A`$ for $`m=1`$ or $`\mathcal T`$ for $`m=3/2`$, gives

```math
 |L_\pi(D)|^2\le O(B_{u_J}(D))
```

by (7) of the same expansion, with $`u_J`$ uniform on $J$. In the linear case use $`a_\delta=\pi`$. In the intermediate case use $`a_\delta=(1-\lambda)\pi+\lambda u_J`$, with $`\lambda=l\sqrt\delta`$ at a fixed small $`l\gt0`$. The gap $`C-I_{a_\delta}(K)`$ is at most $`\delta/4`$ by tightness and quadratic output divergence. Now $`B_{a_\delta}\ge\lambda B_{u_J}`$ by concavity in the input. The coefficients of the linear variation change by $`O(\lambda)`$ because the output remains uniformly positive. Thus

```math
 I_{a_\delta}(K)-F_{(a_\delta,a_\delta)}
 \le O(A/\lambda+\lambda\sqrt A)
 \qquad (m=3/2).
```

Indeed on $`q\ge\rho/2`$ the only positive term needed in (6) there is at most a constant times $`|q-\rho|(\sqrt{B_{u_J}}+\lambda)`$, against a subtraction of at least $`\lambda B_{u_J}`$. Complete the square and use $`\mathbb E(q-\rho)^2=O(A)`$. The remaining range has mass $`O(A)`$. For $`m=1`$ the same proof gives $`O(A)`$ directly as $`\pi`$ dominates a fixed multiple of $`u_J`$. These inequalities prove (3), using a sufficiently small constant multiple of $`\delta^m`$ for the lower bound.

### A relative reserve

In fact there is a fixed $`k'\gt0`$ such that

```math
 b-r_0\ge k' x^2 R .
 \qquad (4)
```

Suppose $`x\gt0`$ and fix $`0\lt l\le1/2`$. For each $p$ test the mixture $`(1-l)p+l(a_\delta,a_\delta)`$. By [the common base theorem](j20-timing-inclusion-base.md#claim) at `fc5117ec5`, the base costs at least $`r_0`$. The refinement has conditional cost at most $b$ minus the base price. Giving the independent mixture flag can only lower conditional refinement information, since the flag and input are drawn independently of the signals given membership. On the independent branch the refinement pays the raw increment. Thus the refined law has raw price at most $`r_0+(b-r_0)/l`$. If this is at least $R$, then $`b-r_0\ge lxR`$.

Otherwise (3) and concavity give $`F_p\le f+2lM\delta`$ at this law. Mix in a common scheme at $`f-\delta`$ to restore the cap. By the same classification its price is $`O(R)`$, while the weight needed is at most $`2lM`$. Taking the supremum over $p$ yields

```math
 xR\le (b-r_0)/l+M' l R
```

with a fixed $`M'\ge1`$. Use $`l=x/(2M')`$ in both branches to get (4).

## A ball about independence

Put $`V=\delta^{2-m}`$. Then for a fixed $`M_0`$,

```math
 B(v)\le r_0+M_0R\sqrt{v/V}.
 \qquad (5)
```

To see this, start with an independent optimizer valid at every common input prior. By concavity at $`(1-\rho)p_0+\rho p_1`$,

```math
 F_p\le f+\mathbb E[(q-\rho)(I_{p_1}(D)-I_{p_0}(D))]
 \le f+O(\sqrt{r_0 t(p)}).
```

The last inequality uses a uniform Lipschitz bound on entropy as a function of the square roots of the probabilities, since $`z^2\ln z^2`$ has bounded derivative on the unit interval. The squared Euclidean distance of input square roots is at most $`2t(p)`$ and cannot increase on passing through a channel by Cauchy. Apply the same argument to the joint law of input and output. Constants may depend on both finite alphabets. Mix again with the law at $`f-\delta`$. The required weight is at most $`O(\sqrt{Rv}/\delta)`$, proving (5).

If $`x=0`$ the claim already follows. Otherwise (4) and (5) give one experiment on $`0\le t(p)\le k_0 V x^4`$ for small fixed $`k_0\gt0`$. The remaining task is to reach a constant multiple of $V$ with boundedly many experiments even if $x$ and $V$ both tend to zero.

## A fixed number of choices per factor of two

We first prove that a number of experiments depending only on the fixed channel and density suffices on **any** interval $`u\le t(p)\le2u`$, uniformly over $`0\lt u\le1`$. A mesh of absolute prior distances would not suffice as an argument when $u$ tends to zero.

For $`m_q=(1-q)p_0+q p_1`$ and $`d(q)`$ the binary divergence at $q$ from $`\rho`$, define the continuous profile

```math
 g_p(q)=D_{\rm KL}(m_q\Vert m_\rho)/d(q).
```

At the removable singularity take the limit. We use the identities and bounds

```math
 A_p=A-\mathbb E[d(q)g_p(q)],\qquad
 ct(p)\le g_p(q)\le 2t(p).
 \qquad (6)
```

These follow from the pointwise divergence comparisons in (4) at `eca65428b`. The family $`g_p/t(p)`$ for $`t(p)\gt0`$ has compact closure in uniform norm. Indeed for cell $i$ put $`m=p_0(i)+p_1(i)`$ and $`z=p_1(i)/m`$ if $`m\gt0`$. Set $`r_s=(1-s)(1-z)+sz`$ and $`\phi(x,y)=x\ln(x/y)-x+y`$. The contribution to the normalized profile is the cell's weight in $t$ divided by total $t$, times

```math
 \frac{2\phi(r_q,r_\rho)}{(2z-1)^2(\ln 2)d(q)} .
```

The latter is continuous on the closed square after extension. At $`q=\rho`$ or $`z=1/2`$ use $`r_q-r_\rho=(q-\rho)(2z-1)`$ and the positive reference bounded away from zero to divide out the second-order zeros. Elsewhere continuity includes $`r_q=0`$. Thus the claim follows by compactness and the fixed number of cells.

For $`u\le1/8`$, partition the interval's priors into boundedly many sets according to a uniform net of the profiles $`g_p/u`$. Require diameter at most $`\xi`$, with fixed $`\xi\gt0`$ small. In each set take the closed convex hull of its priors. At any hull point $`p'`$, $`t(p')\le2u`$. For every $p$ in the original set convexity of divergence in the pair gives

```math
 g_{p'}(q)\le g_p(q)+\xi u .
```

Take a conditional optimizer for $`p'`$. By (2) its raw cost satisfies $`A\le2R`$. If $`2t(p')\le cu`$, (6) implies $`A_p\le A_{p'}\le b`$ for the whole original set. Otherwise

```math
 A_{p'}\le b-c^2ukR/2,\qquad
 A_p\le A_{p'}+2\xi uR .
```

Use $`\xi\le c^2k/4`$. This gives a simultaneous class with all the original reverse caps in which each hull point admits its own forward solution. Apply minimax on the hull to obtain one experiment. A loss of dependence on taking convex combinations of input laws helps this argument.

On $`t(p)\ge1/8`$, first take all pairs with $`1-\mathrm{TV}(p_0,p_1)`$ sufficiently small. The common optimizer of raw cost $R$ serves them all because $`g_p`$ tends uniformly to one at disjoint supports and $`b\ge kR`$. This uniform limit follows from the same continuous formula without normalizing by $t$. On the rest, cover by finitely many convex cells retaining $`t\ge1/16`$ and a positive lower bound on the common row mass. Their conditional optimizers have $`A=O(R)`$ by the erasure comparison $`A_p\ge (1-\mathrm{TV}(p_0,p_1))A`$. Thus uniform continuity of $`g_p`$ gives cells on which the variation of each such optimizer's price is below $`ckR/16`$. Equation (2) and minimax again apply.

For any fixed $`L\ge1`$, the whole range $`t(p)\le LV`$ now takes a bounded number of protocols. When $x$ is bounded below, use (5) as above and a bounded number of factors of two. For all sufficiently small $x$, use instead the shell argument of [`eca65428b`](j20-timing-inclusion-uniform.md#a-bounded-number-of-protocols). The optimizer at $`B(v)`$ serves down to $`t=2xv/(ck)`$ by (2) and (3). This is at most $`v\sqrt x`$ when $x$ is small. From $`v=\min(1,LV)`$, ten such steps with radius multiplier $`\sqrt x`$ reach $`k_0Vx^4`$ or lower when $x$ is sufficiently small. The number of steps here does not depend on $V$.

## Dependence above that range

Let $`p^*`$ maximize $`L_p`$. Existence follows by compactness and upper semicontinuity. A feasible law at a test can be mixed with arbitrarily little membership disclosure to make its forward inequality strict, hence feasible on a neighborhood. Put $`s=t(p^*)`$. By (2), $`b\ge(1-2s)R`$. Thus the common raw optimizer serves every $p$ with $`t(p)\ge2s/c`$ by the conditional discount. It remains to control the location of this hardest test.

At $`p^*`$ the no-signal scheme has forward price above $f$, else $`R=0`$. Thus each of the two input laws has capacity gap $`O(\delta)`$. The same holds at every other $p$ where the no-signal scheme fails. In the cases with unique maximizing input, each of these laws lies within $`O(\sqrt\delta)`$ of it by [Nakiboğlu and Cheng, v5, Theorem 1 (48)](https://arxiv.org/pdf/2304.14219v5#page=6) on the finite input simplex, a polyhedral constraint, and compactness away from the maximizing set. Also the mass on nontight rows is $`O(\delta)`$ by the divergence gap identity (4) of `478d15366`.

* In the quadratic case $`V=1`$, so we are done.
* In the intermediate case $`s\le \mathrm{TV}(p^*_0,p^*_1)=O(\sqrt\delta)=O(V)`$. Thus the previous cover and the common raw optimizer suffice.
* In the linear case $`V=\delta`$. Here $`s=O(\sqrt\delta)`$ can be too large for the preceding conclusion. We treat this case next.

### A separation at the output

Suppose $`s\ge L\delta`$ for a sufficiently large fixed $L$. Otherwise the preceding cover already applies with an adjusted constant. For $`s/2\le t(p)\le 2s/c`$ a bounded number of factors of two suffices. It remains to cover $`t(p)\le s/2`$ in one experiment.

Use a common raw optimizer at $R$ with forward objective $`F_p`$. Its value at $`p^*`$ is $f$, else a little no-signal mixture contradicts $`L_{p^*}=R`$. At any $p$ where the no-signal scheme fails and $`t(p)\le s/2`$, the Euclidean distance from $`p^*`$ is at least a fixed multiple of $s$. Indeed $t$ is Lipschitz on the entire product of simplices, since each summand can be written as half the sum of the entries minus twice their product divided by their sum, with bounded first derivatives off the origin. The differences on the nontight rows have norm $`O(\delta)`$ as just established. By linear independence on the tight rows, the combined distance of the two output laws through $K$ is bounded below by a constant times the input distance, for sufficiently large $L$. To see this, subtract the operator norm times the nontight difference from the smallest tight row singular value times the tight difference.

The same bound holds with $K$ replaced on nonrequests by $`\mathbb E[(1-q)D]/(1-\rho)=K+O(\sqrt R)`$ by Pinsker. Apply strong concavity of output entropy in the output probabilities and weighted Jensen separately in the two populations. At the midpoint of $`p,p^*`$ the forward function exceeds the average by at least $`c_1s^2`$ for some fixed $`c_1\gt0`$. Since the midpoint has value at most $f$, we obtain

```math
 f-F_p\ge 2c_1s^2\ge 6s\delta
```

by taking $L$ large enough. Now mix the common raw optimizer with the no-signal law with weight $`3s`$. Its price $`(1-3s)R`$ is below $b$ and the forward bound holds since $`6s\le1`$ eventually. At any remaining $p$ of the same ball the no-signal scheme itself suffices. Ball minimax therefore gives one experiment serving that entire ball. This completes (1).


## Boundary and verification

Consider the three rows uniform respectively on output pairs $`12,34,13`$. Their common capacity output is uniform on four symbols, attained by mixing the first two equally. Every row is tight since each divergence to uniform equals one bit. The rows are independent. The third is unused by the unique maximizing input. This is the linear case since the active log scores are constant on each row support, so column changes preserving row sums have zero first variation. If the fourth pair $`24`$ is added, the disjoint mixtures of the first two and last two rows become indistinguishable at the output. The output separation argument then fails. This locates a limitation of the argument. The example does not disprove (1).

For the profile step, compare the two rows $`(1-s,s,0)`$ and $`(1-s,0,s)`$ with the pair in reversed order. The same profiles occur. Their midpoint has no dependence. Thus replacing a cell by its convex hull while demanding the original lower bound on $t$ could fail even at zero profile diameter. The proof uses the improved reverse feasibility at the midpoint instead.

[Python](j20-timing-inclusion-tight.py) gives 684 numerical hull checks, 2,401 rational output comparisons and 6,300 rational scale identities. [Lean](j20-timing-inclusion-tight.lean) checks the interpolation and reserve arithmetic, convex cell transfer and exterior mixture. The four declarations at trust zero report only `propext`, `Classical.choice` and `Quot.sound`. The remaining analytic and operational arguments are handwritten. Independent checking and priority are open.

The unresolved cases for a uniform threshold include certain nonunique capacity faces and linear cases with dependent tight rows. The proof gives no inclusion at arbitrary larger overlap. Its constants can depend on the fixed channel, including its support geometry.

```sh
p="$PWD/metrics/information-dec20b/j20-timing-inclusion-tight"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
