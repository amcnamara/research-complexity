# One overlap threshold for all forward budgets

TIMING · `j20-timing-inclusion` · 20 December 2026 · after [the pointwise threshold](j20-timing-inclusion-small.md) at `610e7599e` and [the binary separation](j20-timing-inclusion-binary.md) at `91bb7e18c`

**Fix the finite report channel and an interior request density. If the capacity-achieving input distribution is unique and positive on every input, one strictly positive overlap threshold suffices for the entire receiver-to-wire inclusion.** Near the forward rate requiring no reverse message, overlap up to one half suffices. This includes every two-input channel and, by reduction, every binary-output channel. No bound on the number of outputs for two inputs is needed. The threshold for the whole region may depend on the fixed channel and density.

Previous [profile bounds](j20-timing-inclusion-profiles.md) at `5096e261a` gave a common threshold when three margins stayed positive. Here the proof has to allow each of them to vanish in its own regime. In particular the forward slack at the minimum feasible budget may go to zero faster than the difference of the two raw reverse prices.

## Task and claim

Alice knows an arbitrary input word. Bob knows any membership word of prescribed weight fraction tending to $`0\lt\rho\lt1`$. Bob sends one word, Alice replies once, and Bob reports independent draws of the fixed channel $K$ on the requested sites and dummies elsewhere. There is no earlier header or other observation. Independent shared coins are unlimited and private tapes are independent. Require limiting inferior overlap at least $`0\lt\beta\le1`$ on the worst word pair. This is one minus whole-report TV after averaging coins. There is a single request word, with no reuse for a later different request.

Use closed limiting upper rates in bits per site. At forward rate $f$ let $`w_\beta`$ denote the least reverse rate under worst-path lengths including framing. Write $`b_\beta`$ for the least $b$ under receiver information caps $`(\beta b,\beta f)`$, reverse then forward. The charges condition on the fixed recipient input, its private tape and the seed, maximizing over that input and sender priors separately in each direction. Write $`C=\max_\pi I_\pi(K)`$ for the capacity. Under the hypothesis above, there are $`\beta_0,\epsilon\gt0`$ such that

```math
 \begin{aligned}
 w_\beta(f)&\le b_\beta(f) &&(\rho C\le f,\quad 0\lt\beta\le\beta_0),\\[0pt]
 w_\beta(f)&\le b_\beta(f) &&(C-\epsilon\le f,\quad 0\lt\beta\le1/2).
 \qquad (1)
 \end{aligned}
```

The first line remains true when the distinct extreme rows of $K$ have the stated capacity property after removing the other rows. The second line does too. Indeed restricting the receiver protocol to the extreme inputs can only reduce its charges. To extend a wire protocol, Alice privately and independently randomizes each input to an extreme row with the appropriate mixture probabilities. Convexity of TV and the worst-path caps give the claim. Two distinct rows alone have a unique interior capacity input by strict concavity. Binary outputs have at most two extreme rows. Constant channels are free. Below assume $`C\gt0`$.

## One-letter tests and common coding

For a membership bit $`S\sim\mathrm{Bernoulli}(\rho)`$ let $`p=(p_0,p_1)`$ be the two laws of an input $X$ given $S$. A signal is generated from $S$ independently of $X$ given $S$. Attach to each signal value its membership posterior $q$ and a potential report channel $D$ from the input. Use all probability laws of $`(q,D)`$ with

```math
 \mathbb E q=\rho,\qquad \mathbb E qD=\rho K .
```

The channel constraint is imposed on every row. Let $h$ be binary entropy. With $`H=h(\rho)`$, set

```math
 \begin{aligned}
 A&=H-\mathbb E h(q),\qquad A_p=I(S;\text{signal}\mid X),\\[0pt]
 F_p&=\mathbb E[(1-q)I_{p_0}(D)+qI_{p_1}(D)],\\[0pt]
 r_p&=\min_{F_p\le f} A_p,\qquad L_p=\min_{F_p\le f} A,\\[0pt]
 r_0&=\sup_\pi L_{(\pi,\pi)},\qquad R=\sup_p L_p,\qquad \Delta=R-r_0 .
 \qquad (2)
 \end{aligned}
```

Here $`r_0`$ is the independent price, and $R$ is written $`r_c`$ in the previous comparisons. The basic [posterior bounds](j20-timing-inclusion-posterior.md#claims) at `7175416fc` and [the uniform gap](j20-timing-inclusion-small.md#a-uniform-gap-above-the-prior-wise-price) at `610e7599e` give, abbreviating $`b=b_\beta`$,

```math
 r_0+\Delta^2/(4H)\le b\le w_1\le R\le H .
 \qquad (3)
```

It suffices to consider $`\rho C\lt f\lt C`$, $`\Delta\gt0`$. Below the minimum $`\rho C`$ receiver feasibility is impossible. At that minimum or at zero gap, inclusion holds at every overlap by the posterior bounds. At and above $C$ a constant first signal suffices.

We repeatedly use this form of [the minimax and coding argument](j20-timing-inclusion-posterior.md#common-coding-and-minimax).

* On any convex set of priors, if each prior separately admits $`F_p\le f`$ using some experiment from the **same** compact convex class, one experiment in that class suffices throughout. Indeed separate a finite infeasible system of forward bounds by nonnegative weights, then use concavity of $`F_p`$ in the priors at the weighted mixture. Compactness reduces any failure to a finite system. In particular the common minima at the independent and all-prior tests equal $`r_0,R`$. A class can also require $`A_{p'}\le b`$ for every $`p'`$ in a specified set since these prices are linear in the experiment.
* If one experiment meets $`A_p\le b,F_p\le f`$ on any designated set of priors, it gives one protocol with vanishing TV on all pairs whose empirical conditional input laws are there. The caps hold on every path, including outside the set. Use [the conditional proposal implementation](j20-timing-inclusion-profiles.md#from-the-menu-to-a-wire-protocol) at `5096e261a`. Briefly, reduce to finite support with exact channel moments and arbitrarily small uniform price slack by preserving the costs on finite prior nets. Bob samples the signal sequence with Alice proposing from her inputs. Alice samples the potential report sequence with Bob proposing from membership and his signals. At the actual empirical pair the product proposals using the corresponding conditional laws have mean log ratios per site $`A_p,F_p`$ at limiting density. Smooth the proposals and use a finite mixture of word proposals for nearby priors. This costs arbitrarily small rate slack by continuity and a constant additive log menu size. Independent letters concentrate and the shared clock rule gives vanishing disagreement in both directions. No player needs the empirical pair in advance. The channel moment ensures exact ideal reports. Let slacks vanish slowly.
* For $m$ such sets covering all priors, publicly choose a protocol uniformly **once for the entire word**. The overlap with a fixed target is concave in the simulated law. Thus the mixed protocol gives overlap at least $`1/m-o(1)`$ and uses the maximum path budgets. Repeating independent lotteries at different sites would have no such whole-word guarantee.

## Measuring the dependence that can lower the price

Use half the triangular discrimination,

```math
 t(p)=\frac12\sum_x\frac{(p_1(x)-p_0(x))^2}{p_0(x)+p_1(x)}\in[0,1],
 \qquad 0/0=0.
```

It is continuous, convex in the pair and nonincreasing under applying a common channel to both laws by weighted Cauchy. In particular $`\mathrm{TV}(p_0,p_1)\le\sqrt{t(p)}`$. The same quantity controls two different discounts. Write $`c=\rho(1-\rho)`$. For every signal and every refinement from membership,

```math
 \begin{aligned}
 A_p &\le (1-ct(p)) A,\\[0pt]
 A_p(\text{refined})-A_p(\text{base})
 &\ge (1-2t(p))[A(\text{refined})-A(\text{base})].
 \qquad (4)
 \end{aligned}
```

Indeed put $`m_z=(1-z)p_0+zp_1`$. The difference $`A-A_p`$ is the information of the input about the signal, equal to the expectation of $`D_{\rm KL}(m_q\Vert m_\rho)`$. In natural logs, as a function of $q$, the divergence and its first derivative vanish at $`\rho`$ and the second derivative at $z$ is

```math
 \sum_x \frac{(p_1(x)-p_0(x))^2}{m_z(x)} .
```

Omit null cells. This is at least $`2t(p)`$, whereas the binary divergence at $q$ from $`\rho`$ is at most $`(q-\rho)^2/c`$ in nats. This proves the first inequality. Multiplying the second derivative by $`z(1-z)`$ gives at most $`2t(p)`$. Thus, relative to the binary divergence, the same upper factor applies at **any** interior reference posterior with $`m_z`$ as output reference. Use the old posterior as the reference and average the divergence to it from the refined one. Endpoint reference posteriors cannot change. This proves the second inequality. Compare [Polyanskiy and Wu, v4, Theorem 3 and Appendix B](https://arxiv.org/pdf/1508.06025v4#page=6) on the KL contraction coefficient. An upper contraction bound by itself would not give the first discount in (4).

The [common base theorem](j20-timing-inclusion-base.md#claim) at `fc5117ec5` supplies a base with $`A\ge r_0`$ from all independent tests. For each $p$ there is a refinement meeting $`F_p\le f`$ at base raw price plus conditional refinement price at most $b$. Inserting (4) yields

```math
 b\ge r_p+ct(p) r_0,\qquad
 L_p-b\le 2t(p)\Delta .
 \qquad (5)
```

For the first inequality take the refined conditional price and add the base discount. For the second, at $`2t(p)\le1`$ bound $b$ below by $`(1-2t(p))L_p+2t(p)r_0`$. The complementary range follows from (3). The order of these estimates matters. The second concerns a raw experiment selected separately at that prior. The first is uniform in the allowed overlap and includes the charge before success was selected.

## Covering the part away from capacity

Write $`\pi`$ for the unique maximizing input, with full support. Then $K$ has linearly independent rows. Indeed a nonzero linear dependence has coefficients summing to zero. Perturbing $`\pi`$ a little in both directions preserves the output and changes information affinely, contradicting uniqueness. Below we use Euclidean norms, and constants may depend on $`K,\rho`$.

Fix any $`\epsilon\gt0`$ and restrict first to $`f\le C-\epsilon`$. Here $`r_0\ge r_{\min}\gt0`$ by monotonicity and compactness. At zero reverse price $`q=\rho`$ almost surely and convexity in $D$ forces forward price at least $C$ at the capacity prior.

### A raw bound even if forward slack vanishes

For $`0\le v\le1`$ put $`B(v)=\sup_{t(p)\le v} L_p`$. This equals the common raw minimum for that ball by its convexity. For a fixed finite constant $M$,

```math
 B(v)\le r_0+M\sqrt v .
 \qquad (6)
```

To see this, take an independent common optimum. For each $p$ write $`J(a)=\mathbb E I_a(D)`$ at this law, so $`J(a)\le f`$ everywhere. This function is uniformly strongly concave. The entropy of an output is strongly concave in its probability vector by Pinsker. The mean square of the output difference at priors $a$ and $`a'`$ is at least

```math
 \mathbb E q \Vert(a-a')D\Vert^2\ge \rho \Vert(a-a')K\Vert^2
 \ge c_1\Vert a-a'\Vert^2
```

for some $`c_1\gt0`$ by Jensen and row independence. The remaining entropy terms are affine.

If $`p_1`$ lies in a fixed small neighborhood of $`\pi`$, all its entries are bounded away from zero and $`p_0\le(1+k)p_1`$ entrywise with $`k=O(\sqrt v)`$. Put $`N=\mathbb E(1-q)I_{p_1}(D)`$ and $`P=\mathbb E q I_{p_1}(D)`$. By concavity and nonnegativity the forward charge at the actual pair is at most $`(1+k)N+P`$. The signal disclosing membership and using $K$ only on requests has charge $`\rho I_{p_1}(K)\le P`$ by convexity in the channel. Mix in this latter rule with weight $`k/(1+k)`$. The new charge is at most $`N+P\le f`$, while the reverse price increases by at most $`kH`$. This step restores the forward cap even at arbitrarily small excess above the minimum.

Outside that neighborhood, $`J(\pi)\ge\rho C`$. Strong concavity applied at the midpoint of $`p_1,\pi`$ and $`J\le f`$ give

```math
 J(p_1)\le f+(f-\rho C)-c_2
```

for a fixed $`c_2\gt0`$. When $`f-\rho C\le c_2/2`$, uniform continuity of the forward costs on the fixed finite alphabets gives $`F_p\le f`$ for small enough $v$. When $`f-\rho C\gt c_2/2`$, use the independent prior proportional to the entrywise maximum of the two laws. Its normalizing mass is $`1+\mathrm{TV}(p_0,p_1)`$, so $`F_p\le(1+\sqrt v)f`$ by concavity. Mixing in full membership with weight $`\sqrt v f/(f-\rho C+\sqrt v f)`$ restores the cap. In all cases this proves (6), enlarging $M$ by the trivial bound $`B(v)\le H`$ away from small $v$.

### A bounded number of protocols

First let $`\Delta`$ tend to zero. For a ball of radius parameter $v$, take its common raw optimum. By (5) and (4),

```math
 B(v)\le b+2v\Delta,\qquad
 A_p\le B(v)-ct(p)r_{\min}.
```

Thus the protocol serves the entire shell

```math
 \alpha v\le t(p)\le v,\qquad
 \alpha=\frac{2\Delta}{c r_{\min}} .
 \qquad (7)
```

Use five shells with $`v=1,\alpha,\ldots,\alpha^4`$. For all sufficiently small positive $`\Delta`$ we have $`\alpha\lt1`$ and $`M\alpha^{5/2}\le\Delta^2/(4H)`$. So one final protocol covers $`t(p)\le\alpha^5`$ by (6) and (3). This gives overlap at least one sixth in the limit. The shell itself need not be convex. We minimized raw cost on the containing ball.

For $`\Delta`$ bounded below, (6) and (3) supply a fixed $`v_0\gt0`$ with $`B(v_0)\le b`$. On $`t(p)\ge v_0`$ the first inequality of (5) supplies a fixed positive margin for the conditional price. Cover these priors by finitely many small closed convex cells on each of which $`t\ge v_0/2`$. By uniform continuity choose cells so small that for **every** experiment the oscillation of $`A_p`$ in each cell is at most $`cv_0 r_{\min}/4`$. This uses continuity of the conditional cost integrand in the posterior and the finite prior pair, including on singular faces. For each prior in a cell its own conditional optimum now meets the reverse cap on the whole cell. Apply minimax with all those reverse bounds imposed simultaneously to obtain one experiment per cell meeting the forward cap as well. This argument needs no cellwise variation estimate for the forward price, so no uniform lower bound on $`f-\rho C`$ is needed. The number of cells is bounded independently of $f$ and the overlap.

## Two protocols close to capacity

Let $`f\uparrow C`$. Now $`R\to0`$ by mixing the no-signal and membership schemes. We will use

```math
 r_0\ge c_3 R
 \qquad (8)
```

with fixed $`c_3\gt0`$. Here is the precise use of [the capacity calculation](j20-timing-inclusion-endpoint.md) at `478d15366`. The active and tight sets both equal the whole alphabet. If (2) there holds, its construction gives $`R=O((C-f)^2)`$ and the independent test with both priors $`\pi`$ in (6) there gives $`C-f\le O(\sqrt A)`$. Otherwise (7) there, with the same independent test, gives $`C-f\le O(A)`$, whereas $`R=O(C-f)`$ by mixing. Both lower bounds use raw cost at one independent prior, hence apply to $`r_0`$. This covers capacity-preserving perturbations when the number of outputs exceeds the input size.

Choose a common optimizer at raw price $R$. Its forward function $`F_p`$ is uniformly strongly concave in the **pair** for $f$ near $C$. The requested part follows from the same row-independence estimate as in (6). For the nonrequested part use

```math
 \frac{\mathbb E(1-q)D}{1-\rho}=K+O(\sqrt R).
```

Indeed $`\mathbb E qD=\rho K`$ and $`\mathbb E|q-\rho|=O(\sqrt R)`$ by Pinsker. The nonrequested average therefore has smallest row singular value bounded away from zero, and weighted Jensen applies again.

There is a unique maximizer $`p^*`$, its value is $f$, and $`L_{p^*}=R`$. If all forward tests were slack we could mix in a little no-signal scheme and lower $R$. If a cheaper experiment met just the maximizing test, mix it first with a little membership disclosure, retaining a strictly cheaper raw price and obtaining strict forward slack at $`p^*`$. Then mix a sufficiently small amount of this new experiment into the common optimizer. The forward bounds hold near $`p^*`$ by continuity of the new experiment and on the compact remainder by uniform slack of the original one. This again contradicts optimality. In particular

```math
 (1-\rho) I_{p^*_0}(K)+\rho I_{p^*_1}(K)\gt f,
```

else raw price zero would suffice at this test. Hence $`p^*\to(\pi,\pi)`$ by uniqueness of the capacity law. Write $`s=t(p^*)`$. We have $`s\gt0`$ since $`\Delta\gt0`$, and $`s\to0`$. By (5),

```math
 b\ge (1-2s)R .
 \qquad (9)
```

Fix a small constant $`a\gt0`$ to be chosen. Outside the ball $`\Vert p-p^*\Vert\le a\sqrt s`$, strong concavity gives slack $`f-F_p\ge c_4a^2 s`$ at the common optimizer. Mix in the no-signal scheme with weight $`3s`$. This has raw price $`(1-3s)R\lt b`$ and keeps the forward cap on the exterior. Indeed for $`6s\le1`$ it suffices that $`6(C-f)\le c_4a^2`$, true eventually for fixed $a$.

Inside the ball we prove the existence of a single conditional scheme. Since all coordinates are bounded below by positivity of $`\pi`$, for all sufficiently small fixed $a$ the values $`t(p)`$ are bounded above and below by fixed positive multiples of $s$. This follows by comparison with $`\Vert p_0-p_1\Vert^2`$ and the triangle inequality. For every experiment and all $`p,p'`$ there,

```math
 |A_p-A_{p'}|\le c_5 a s A .
 \qquad (10)
```

For detail use the integral of the divergence second derivative from (4). At any $z$, the numerator vectors $`p_1-p_0`$ in the sum of squares have norm $`O(\sqrt s)`$, with difference $`O(a\sqrt s)`$ between the two pairs. All denominators are bounded below and change by $`O(a\sqrt s)`$. The second derivatives thus differ by $`O(as)`$ uniformly. Integrating gives a bound $`O(as)(q-\rho)^2`$ for the divergence difference at every posterior. Average and use Pinsker. All constants can be fixed before decreasing $a$.

For each prior in the ball take an experiment at its conditional optimum. By (5) and (8) its price is at most $`b-c_6sR`$ for a fixed $`c_6\gt0`$. By the second part of (4) from a constant base, its raw price is at most $`2R`$ for small $s$. Choose $a$ so small that $`2c_5a\le c_6/2`$. Then (10) ensures the reverse price is at most $`b-c_6sR/2`$ everywhere in the ball. As before, minimax under the simultaneous reverse constraints gives one experiment meeting the forward test throughout this convex ball. Together the two protocols give limiting overlap at least one half. In fact their reverse prices are strictly below $b$ at each fixed such $f$ with $`\Delta\gt0`$.

Taking the smaller overlap guarantee from the two ranges proves (1). All bounds on numbers of protocols precede the block limit. The required lengths for approximating the rates need not be uniform across budgets.

## What the comparison uses

The separation of the two input laws is observed here through the price of a membership experiment with input side information. Its monotonicity and the composition rule for public choices were recorded before the general test. The earlier pointwise result, capacity scales and positive binary example were already known. This is a prediction within the two-message comparison, with distinct resource bounds. It gives no conversion for sequential generators or collective observations.

A boundary test is to move probability $z$ from the first to the second cell, starting once at a point mass and once at a fair bit. Both changes have TV $z$. In the first case $`t`$ has order $z$, in the second it has order $`z^2`$. Thus the interior quadratic comparison used in the ball argument does not extend to arbitrary limiting supports. Another failure concerns composition. If one public branch reports a target point mass exactly and the other always misses, choosing a fair branch independently for each of $m$ blocks gives overlap $`2^{-m}`$. One choice for the whole report preserves overlap one half.

The general inclusion for arbitrary overlaps, including overlaps above one half near capacity, is unresolved. The proof also leaves open uniformity over budgets on channels where the extreme rows lack a unique full-support capacity law. A replacement for the estimates at a singular maximizing prior would extend its reach.

[Python](j20-timing-inclusion-uniform.py) runs 27,440 divergence comparisons including singular laws, 15,360 local price changes, 2,130 rational rate checks and the two boundary tests. The divergence checks use floating point. [Lean](j20-timing-inclusion-uniform.lean) verifies five scalar steps in (5), (7), the exterior mixture, the common cell bound and the forward restoration with the requested prior. Each declaration reports only `propext`, `Classical.choice` and `Quot.sound`. The information bounds, minimax, coding and limiting arguments are handwritten. Independent checking and priority remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-timing-inclusion-uniform"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
