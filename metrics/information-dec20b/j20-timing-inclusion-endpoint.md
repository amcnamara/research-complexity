# Three reverse prices near forward capacity

TIMING · `j20-timing-inclusion` · 20 December 2026 · following [comparison across channels](j20-timing-inclusion-scales.md)

**For each fixed finite channel the price of saving a small amount of forward communication has one of three orders.** They coincide across the receiver and path models after overlap normalization, even when the overlap requirement varies between problems. A tight input that no maximizing law uses can force the intermediate order. Thus for fixed channel and density no unbounded multiplicative separation is possible at any feasible forward budget.

## Statement

Use [the models and price bounds](j20-timing-inclusion-scales.md#prices-and-quantifiers) at `ad90c5c00`. Bob has any binary mask with prescribed weight fraction tending to $`0\lt\rho\lt1`$. Alice has any word of inputs to a fixed finite channel $K$. Bob sends one word, Alice replies once and Bob must produce independent reports on the requested coordinates and dummies elsewhere. There is no other data or header. Shared independent coins are free and private tapes are independent. Require limiting inferior overlap at least $`0\lt\beta\le1`$ on every word pair, taking one minus whole-report TV after averaging coins. At forward rate $f$, let $`w_\beta`$ be the least worst-path reverse bit rate, charging framing in both directions. Write $`b_\beta`$ for the least $r$ at receiver prices $`(\beta r,\beta f)`$. These bound the information in the incoming word conditional on the recipient's fixed input, own tape and seed, maximized over recipient inputs and sender priors. Use closed limiting rates per site and bits throughout.

For a single membership $`S\sim\mathrm{Bernoulli}(\rho)`$ consider a signal from $S$ with posterior $q$ and associated potential report channel $D$ from the input. Their joint law satisfies $`\mathbb E q=\rho`$ and $`\mathbb E qD=\rho K`$ on every row. Denote signal information by $`A=\mathbb E d(q)`$ with $`d(q)=D_{\rm KL}(\mathrm{Bern}(q)\Vert\mathrm{Bern}(\rho))`$. Write $`A_p`$ for this information conditional on an input sampled independently given $S$ with respective laws $`p=(p_0,p_1)`$. Write $`I_v(D)`$ for channel information under input law $v$. Put

```math
 \begin{aligned}
 F_p&=\mathbb E[(1-q)I_{p_0}(D)+qI_{p_1}(D)],\qquad
 F^0_p=(1-\rho)I_{p_0}(K)+\rho I_{p_1}(K),\\[0pt]
 t&=\sup_p\min_{F_p\le f} A_p,\qquad
 r_c=\min_{\max_p F_p\le f} A,\\[0pt]
 t&\le\min(w_\beta,b_\beta)\le\max(w_\beta,b_\beta)\le w_1\le r_c .
 \qquad (1)
 \end{aligned}
```

The first optimization permits a different experiment for each prior. The last uses one common experiment and follows by [finite common coding](j20-timing-inclusion-posterior.md#common-coding-and-minimax) at `7175416fc`. The same minimax argument there gives $`r_c=\sup_p\min_{F_p\le f} A`$.

Suppose $`C=\max_v I_v(K)\gt0`$ and take $`f=C-\Delta`$ with $`\Delta\downarrow0`$ after the block limit. Write $`\Pi`$ for the maximizing input laws and $Q$ for their common output. Remove unused columns. Define

```math
 \mathcal A=\bigcup_{\pi\in\Pi}\mathrm{supp}(\pi),\quad
 d_x=D_{\rm KL}(K_x\Vert Q),\quad
 \mathcal T=\{x:d_x=C\}.
```

For a row set $`B\supseteq\mathcal A`$, call a real output vector $z$ useful on $B$ if

```math
 K_x z=0\quad(x\in B),\qquad
 \min_{\pi\in\Pi} H_\pi(z)\gt0,\quad
 H_\pi(z)=\sum_{x,y}\pi_x K_x(y) z_y\log_2\frac{K_x(y)}{Q_y}.
 \qquad (2)
```

Omit zero summands throughout. The first test permits a small common multiplicative change in the columns preserving the indicated row sums. The second requires this change to raise information to first order for every maximizing input. Each of the five prices in (1) satisfies

```math
 \begin{cases}
 \Theta(\Delta^2)&\text{if a useful vector exists on }\mathcal T,\\[0pt]
 \Theta(\Delta^{3/2})&\text{if only }\mathcal A\text{ admits a useful vector},\\[0pt]
 \Theta(\Delta)&\text{if none exists on }\mathcal A .
 \end{cases}
 \qquad (3)
```

Constants may depend on $`K,\rho`$, uniformly in $`\beta`$. When $`\Pi`$ is a singleton all five prices are pairwise asymptotic. This also holds when $`\mathcal A`$ contains every row and (2) holds there, with a common coefficient given below. For the rest of the feasible interval $`\rho C\le f\le C`$, monotonicity and $`r_c\le h(\rho)`$ by revealing membership show $`r_c\le O_{K,\rho}(1)t`$ throughout, using (3) near capacity. At $`f\ge C`$ all five vanish, including the case $`C=0`$. This resolves the scale comparison for fixed channels. Exact inclusion of the normalized receiver pair in the wire region at arbitrary budgets is still open.

## Geometry of the maximizing laws

Strict concavity of output entropy forces the common $Q$. It is positive on every remaining output since mixing in a row hitting a missing column produces a positive entropy increment of order mixing weight times its log reciprocal, with only linear other costs. Differentiating along each row gives $`d_x\le C`$ and expanding the logs gives

```math
 g(v)=C-I_v(K)=\sum_x v_x(C-d_x)+D_{\rm KL}(vK\Vert Q).
 \qquad (4)
```

Thus $`\mathcal A\subseteq\mathcal T`$ and some $`\bar\pi\in\Pi`$ has support exactly $`\mathcal A`$ by finite averaging. We use

```math
 v(\mathcal T^c)=O(g(v)),\qquad v(\mathcal A^c)=O(\sqrt{g(v)}).
 \qquad (5)
```

The first follows by finite slack. The second also follows from the capacity gap theorem of [Nakiboğlu and Cheng, v5, Theorem 1](https://arxiv.org/pdf/2304.14219v5#page=6) near the maximizing set and compactness elsewhere. Here is a direct proof. In the convex hull of the tight rows take the minimal face containing $Q$. It contains exactly the rows of $`\mathcal A`$ among the tight ones. Indeed any representation of $Q$ by tight rows uses only this face, and relative interior permits positive weight on any row in it by extending a segment through $Q$. If there are tight rows outside, take an affine functional zero on the face and strictly positive on these other tight rows, for example the sum of the slacks at the defining facets. Its value at $`vK`$ bounds $`v(\mathcal T\setminus\mathcal A)`$ up to a fixed factor and an additive $`O(v(\mathcal T^c))`$. Use Pinsker and (4).

If $`\Pi`$ is a singleton, all $p$ with $`F^0_p\gt f`$ satisfy $`e(p)=1-\mathrm{TV}(p_0,p_1)=1-o(1)`$ uniformly by compactness. The remaining priors already meet the forward requirement at zero price. Since [the erasure comparison](j20-timing-inclusion-scales.md#what-the-two-input-rows-predict-about-price) gives $`A_p\ge e(p)A`$, the minimax formula for $`r_c`$ implies $`r_c\le(1+o(1))t`$.

## What a saving requires

At $`q\gt0`$ the rows of $D$ are supported on the corresponding rows of $K$, almost surely. For such channels put

```math
 \begin{aligned}
 L_v(D)&=\sum_{x,y}v_x(D_x(y)-K_x(y))\log_2\frac{K_x(y)}{(vK)_y},\\[0pt]
 B_v(D)&=\sum_x v_x D_{\rm KL}(D_x\Vert K_x)-D_{\rm KL}(vD\Vert vK),\\[0pt]
 I_v(D)&=I_v(K)+L_v(D)+B_v(D).
 \end{aligned}
```

The last identity follows by expansion. The remainder is nonnegative by data processing and concave in $v$ by joint convexity of divergence. With $`p_0=\pi\in\Pi`$ and any $`p_1`$, cancellation using $`\mathbb E qD=\rho K`$ gives

```math
 \begin{aligned}
 F^0_p-F_p
 &=\mathbb E_{q\gt0}\left[(q/\rho-1)L_\pi(D)
       -(1-q)B_\pi(D)-qB_{p_1}(D)\right]\\[0pt]
 &\quad+\mathbb E_{q=0}[C-I_\pi(D)] .
 \qquad (6)
 \end{aligned}
```

Subscripts indicate restriction without normalization. Pinsker gives $`\mathbb E(q-\rho)^2=O(A)`$, so $`q\lt\rho/2`$ contributes at most $`O(A)`$. Boundedness of $`L_\pi`$ and Cauchy give an overall upper bound $`O(\sqrt A)`$. Taking $`p_1=\pi`$ gives $`t=\Omega(\Delta^2)`$.

If (2) fails on $B$, some $`\pi\in\Pi`$ annihilates the entire nullspace of $`K_B`$ under $`H_\pi`$. Indeed the restricted linear forms comprise a compact convex set and strict separation from zero would give (2). For this $`\pi`$, with $`u_B`$ uniform on $B$,

```math
 L_\pi(D)^2\le c_B B_{u_B}(D).
 \qquad (7)
```

To see this, write $`R=u_B D`$ and $`P=u_B K`$, the latter positive. The divergence of $`u_B(x)D_x(y)`$ from $`u_B(x)K_x(y)R_y/P_y`$ is exactly $`B_{u_B}(D)`$. Pinsker controls the squared Euclidean norm of their difference. This difference is linear in the perturbation $`D-K`$ restricted to $B$. On the vector space of perturbations with zero row sums and support in $K$, its kernel consists of perturbations $`K_x(y)z_y`$ with $`K_B z=0`$. The linear form $`L_\pi`$ vanishes there. In finite dimension it therefore factors continuously through the difference, proving (7).

If $`p_1\ge\epsilon u_B`$ entrywise, then $`B_{p_1}\ge\epsilon B_{u_B}`$. On $`q\ge\rho/2`$ the integrand in (6) is at most $`O((q-\rho)^2/\epsilon)`$ by (7) and completing the square. Thus $`F^0_p-F_p\le O(A/\epsilon)`$. For failure on $`\mathcal A`$ take $`p_1=\bar\pi`$ and a fixed positive $`\epsilon`$. Here $`e(p)`$ is bounded below, giving $`t=\Omega(\Delta)`$. For failure on $`\mathcal T`$ take

```math
 p_1=(1-\epsilon)\bar\pi+\epsilon u_{\mathcal T}.
```

Again $`e(p)`$ stays bounded below. By (4) and positivity of $Q$, $`g(p_1)=O(\epsilon^2)`$. Choosing $`\epsilon=c\sqrt\Delta`$ with a sufficiently small fixed $`c\gt0`$ leaves a required saving of at least $`\Delta/2`$. This gives $`t=\Omega(\Delta^{3/2})`$.

## A common signal suffices at each scale

Mixing a full membership disclosure with no signal gives $`r_c=O(\Delta)`$. When (2) holds, rescale $z$ to have maximum absolute entry one. Use two labels $`\sigma=\pm1`$ of probabilities $`1/2`$ given a request and $`(1-\sigma u)/2`$ otherwise, with small $`u\gt0`$. This costs $`A=O(u^2)`$. Take $`0\lt a\le1/2`$ and

```math
 D_\sigma(x,y)=K_x(y)(1+\sigma a\,1_{\{x\in B\}}z_y).
```

These are channels with the required request mean. Write $`M_v,N_v`$ for the half sum and half difference of $`I_v(D_+),I_v(D_-)`$. Uniformly over input laws $v$,

```math
 0\le M_v-I_v(K)\le O(a^2)v(B^c),\qquad
 N_v=a\,h_B(v)+O(a^2),\qquad h_B(\pi)=H_\pi(z)\quad(\pi\in\Pi).
 \qquad (8)
```

For the first bound take a fair independent label and generate the report with the corresponding channel. The excess equals information between input and label given output. Upper bound this by the expected divergence of the label posterior given input and output from the proposal $`(1+\sigma a z_y)/2`$ given output. The proposal is exact on $B$, with divergence $`O(a^2)`$ elsewhere. For the second bound expand $`x\log_2 x`$ at each row cell and each marginal cell. A cell of mass $x$ changes by a relative amount of magnitude at most $a$, so the remainder is $`O(xa^2)`$ uniformly, zero for absent cells. The first derivative is continuous even at zero by $`x\log x\to0`$. This gives continuous $`h_B`$, with the indicated value on maximizing inputs by the expression for $`L_\pi`$.

The forward charge equals

```math
 F_p=(1-\rho)M_{p_0}+\rho M_{p_1}-(1-\rho)uN_{p_0}.
 \qquad (9)
```

For small $a$, $`N_v\ge c a`$ in a fixed neighborhood of $`\Pi`$ by (2), for some $`c\gt0`$, and $`|N_v|\le O(a)`$ everywhere. Outside this neighborhood the gap $`g(v)`$ is bounded below.

* On $`B=\mathcal T`$, take $a$ sufficiently small and fixed. By (5) and (8) we have $`M_v\le C-g(v)/2`$. Thus (9) saves at least a fixed positive multiple of $u$ uniformly for small $u$. Taking $`u=O(\Delta)`$ large enough gives $`r_c=O(\Delta^2)`$.
* On $`B=\mathcal A`$, (5) and (8) give $`M_v\le C-g(v)/2+O(a^4)`$ by completing the square in $`\sqrt{g(v)}`$. Take $`a=c' u^{1/3}`$ with $`c'\gt0`$ sufficiently small. The fourth power is then absorbed by half the saving $`(1-\rho)c u a`$ near the maximizing set. Away from it the fixed gap again suffices. Take $`u=O(\Delta^{3/4})`$ large enough to give $`r_c=O(\Delta^{3/2})`$.

This proves (3).

## When every input can carry capacity mass

Assume $`\mathcal A`$ is all rows and (2) holds there. Consider the polytope of output laws $R$ for which

```math
 D_R(x,y)=K_x(y)R_y/Q_y
```

is stochastic. Put $`s_\pi(R)=I_\pi(D_R)-C`$ for $`\pi\in\Pi`$. Since $`\pi D_R=R`$, this score is affine separately in $R$ and $`\pi`$, and vanishes at $`R=Q`$. Let

```math
 V_\pi=\max_{w:\mathbb E_w R=Q}\mathbb E_w s_\pi(R)^2,\qquad
 V=\min_{\pi\in\Pi} V_\pi .
```

Here $w$ ranges over distributions on this polytope. The symmetric two-label construction gives $`V\gt0`$. Splitting into vertices increases every second moment weakly, so finite support at the vertices suffices, and $`V_\pi`$ is continuous. Then all five prices in (1) are asymptotic to

```math
 \frac{\rho\,\Delta^2}{2(1-\rho)(\ln 2)V}.
 \qquad (10)
```

Indeed, fix a full support $`\pi\in\Pi`$ and take independent prior $`p_0=p_1=\pi`$. For candidate experiments of positive saving with $`A\to0`$, (6) implies $`\mathbb E_{q\gt0} B_\pi(D)\to0`$. Every limit law of the channels therefore has $`B_\pi=0`$ almost surely. The supported channels form a closed set with continuous remainder there, and $`q=0`$ has negligible mass. By the conditional divergence identity in (7) with $`\pi`$ in place of $`u_B`$, such channels are exactly $`D_R`$ with $`R=\pi D`$. The limit has mean channel $K$ by the moment constraints and $`q\to\rho`$ in mean, hence $`\mathbb E R=Q`$. Thus $`\limsup\mathbb E_{q\gt0} L_\pi(D)^2\le V_\pi`$ by compactness and the expansion defining $`L_\pi`$. On $`|q-\rho|\le\eta`$,

```math
 (q-\rho)^2\le (2\rho(1-\rho)\ln2+o_\eta(1))d(q).
```

The complement contributes $`O_\eta(A)`$ to (6) for fixed $`\eta\gt0`$. Apply Cauchy on the central interval, let $A$ decrease to zero, then let $`\eta`$ decrease to zero. This yields

```math
 \limsup \frac{F^0_p-F_p}{\sqrt A}
 \le\sqrt{\frac{2(1-\rho)\ln2}{\rho}\,V_\pi}.
```

Mix a minimizing prior with arbitrarily little $`\bar\pi`$ to approximate it by full support maximizing priors. Since $`A_p=A`$ at these independent tests, this proves the lower bound in (10).

For the upper bound there is a single vertex distribution $w$ of mean $Q$ with $`\min_\pi\mathbb E_w s_\pi^2=V`$, minimizing over $`\Pi`$. To see it, list the extreme feasible weights and take the vector of second moments under each, as a function of $`\pi`$. The closed upper hull of these vectors is convex by coordinatewise convexity and compactness of $`\Pi`$. Separate it from the open box of vectors strictly below $V$ in every coordinate. The separating weights are nonnegative and normalize to a mixture giving the required $w$.

In the weighted Euclidean space for $w$ take the shortest vector in the compact convex set $`\{s_\pi:\pi\in\Pi\}`$. Its norm is $`\sqrt V`$. Normalizing it gives a function $b$ of mean zero and norm one with $`\mathbb E_w b s_\pi\ge\sqrt V`$ for every maximizing input by the projection inequality. Use signal $R$ with probabilities $w$ on requests and $`w(1-ub)`$ on nonrequests, and potential channel $`D_R`$. Then

```math
 A=\frac{\rho(1-\rho)}{2\ln2}u^2+o(u^2),\qquad
 F_p=F^0_p-(1-\rho)u\,\mathbb E_w[b(R) I_{p_0}(D_R)] .
```

The first follows by Taylor expansion. For the second, under label law $w$ the posterior label given input and output depends only on output, so the excess in (8) is exactly zero for every prior. A maximizing sequence of $p$ in this display must approach $`\Pi\times\Pi`$ as $`u\downarrow0`$ by uniform convergence. Thus $`\max_p F_p\le C-(1-\rho)u(\sqrt V-o(1))`$, giving (10) by taking $u$ arbitrarily little above $`\Delta/((1-\rho)\sqrt V)`$ in relative terms.

## Examples and verification

The binary identity has no nonzero null direction and costs linear order. A binary erasure channel revealing with probability $`0\lt\theta\lt1`$ has $`C=\theta`$ and $`V=\theta(1-\theta)`$. Indeed reweighting changes just the reveal probability and the maximum variance uses probabilities zero and one.

Now take the erasure channel at the unique $`\theta\in(0,1)`$ solving $`-\log_2\theta=\theta`$. Add a third input with output law $`(1/2,1/2,0)`$, erasure last. Its divergence to $`Q=(\theta/2,\theta/2,1-\theta)`$ equals $`\theta`$, so capacity stays $`\theta`$ by (4) or direct expansion. The erasure probability forces zero weight on the third row in every maximizing input, and uniformity on the first two follows. On these two rows use $`z=(1-\theta,1-\theta,-\theta)`$. The three rows together have full rank. This realizes the intermediate order with only three inputs and three outputs.

A multiple-maximizer control uses inputs consisting of a group and a bit. Independently select one of three modes with probabilities $`(1-c)/2,(1-c)/2,c`$, for $`c=0`$ or $`1/2`$. Output the mode and a bit. In each of the first two modes reveal the bit for its corresponding group and give a fresh fair bit for the other group. The last mode reveals in both groups. Capacity is $`(1+c)/2`$ since the within-mode entropy of the output bit is at most one and the conditional entropy given the input and mode is $`(1-c)/2`$. Exactly the laws with a fair bit in each occupied group maximize it.

For first-group probability $`\alpha`$ under a maximizing law, the log likelihood ratio on the used cells is one on reveals and zero otherwise. Averaged conditional on each output, it is $`\alpha,1-\alpha,1`$ respectively by mode. At $`c=0`$ every extreme maximizing prior alone permits a strict change by shifting mode probabilities. Yet at $`\alpha=1/2`$ the conditional average is constant, so (2) fails on all rows and the price is linear. At $`c=1/2`$ favoring the last mode works throughout. The optimal second moment for each prior comes from splitting by mode alone. Indeed $`I_\pi(D_R)`$ averages the three indicated values under the mode probabilities of $R$, so Jensen gives an upper bound attained by the mode split. The variance is $`c(1-c)/4+(1-c)(\alpha-1/2)^2`$, giving $`V=1/16`$.

[Python](j20-timing-inclusion-endpoint.py) checks 130 maximizing priors in the mode examples, 2,048 cancellation and penalty controls in the intermediate example and five numerical optimizations. There the gain divided by $`u^{4/3}`$ stays between $`0.02`$ and $`0.023`$ for $`\rho=1/2`$ and $`a=u^{1/3}/5`$. These are diagnostics. [Lean](j20-timing-inclusion-endpoint.lean) checks the cancellation algebra in (6), the scalar square bound after (7), the fourth power penalty and its absorption. The four declarations use only `propext`, `Classical.choice` and `Quot.sound` at trust zero. The information inequalities, limiting arguments and geometric reductions are handwritten. Priority and independent checking remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-timing-inclusion-endpoint"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
