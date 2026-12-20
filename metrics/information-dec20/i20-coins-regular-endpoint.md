# The seed cost at minimum communication

**COINS · i20-coins-regular · 20 December 2026.** At a fixed i.i.d. prior and its minimum message rate, the one-letter sum condition is necessary as well as sufficient for **every finite experiment**. For worst-input TV the same converse applies to every prior attaining the minimum-message bound. For input-transitive experiments it gives the exact worst-input seed threshold at minimum communication. Observation probabilities may vanish, and there need be no symmetry among the output letters at a fixed input.

[The strict two-site gain](i20-coins-seed-region.md) at `8f3c7999a`, checked at [`99de9eabf`](i20-check-pair.md), concerns a different part of the region. Block gains can occur at larger communication rates. The question of exact-block regularization beyond the results here and in [the positive observation case](i20-coins-regular-support.md) at `0d4159ffd` stays open.

## Model and statement

Use the [conversion model and formulas (1) and (4)](i20-coins-conversion.md) at `e42652db9`. Alice knows a finite input word, sends a fixed-length message using private randomness and an independent uniform shared seed, and gets no feedback. Bob alone has independent observations from $`A_x(y)`$ given the input and produces a reusable report before any question. The test compares the output conditional on the input to the product of $`B_x(z)`$ in TV, averaging out all observations and coins. The rate pair $`(R,S)`$ counts message and seed bits per site. No assumption on advance questions is needed.

Fix a prior $`\pi`$ and consider finite auxiliaries with joint law

```math
\pi_x P_x(u) A_x(y) V_{uy}(z),\qquad Z\mid X=x\sim B_x\quad(\pi_x\gt0).
```

Define two successive minima, with logarithms to base two,

```math
r(\pi)=\min I(X;U\mid Y),\qquad s(\pi)=\min_{I(X;U\mid Y)=r(\pi)} I(Z;U\mid X).
```

The compactness justification below permits a common cardinality bound. Kernels on unused inputs may be completed with new constant-output auxiliaries.

**Fixed prior.** For i.i.d. inputs with law $`\pi`$ and vanishing mean row TV, the minimum message rate is $`r(\pi)`$. At this message rate the least seed rate is $`s(\pi)`$.

**Worst input.** Write $`R_\infty=\max_\pi r(\pi)`$. At this minimum message rate, vanishing maximum row TV requires

```math
S\ge \sup_{\pi:\,r(\pi)=R_\infty}s(\pi). \qquad (1)
```

If a finite group acts on the three alphabets preserving $A$ and $B$ and acts transitively on inputs, the minimum seed rate equals $`s(\pi_0)`$ for uniform input $`\pi_0`$. In particular the operational and closed normalized exact-block regions have identical sections at minimum communication in this class. For arbitrary experiments (1) does not test priors with $`r(\pi)\lt R_\infty`$.

## The conditional entropy gap

Consider an operational code for the fixed prior. Let $J$ be its message and seed together. For each site $i$ put $`U_i=(J,Y_{-i})`$, where the subscript omits $i$. We have

```math
nR_n\ge I(X^n;J\mid Y^n) =\sum_i I(X_i;U_i\mid Y_i)+D_n,\qquad D_n=\sum_i H(X_i\mid J,Y^n)-H(X^n\mid J,Y^n)\ge0.
```

The seed is independent of the input and all observations. The identity uses independent input-observation pairs. Each $`U_i`$ fits the one-letter model up to an error in the input-report marginal bounded by the mean row TV. The entire decoder at $i$ is a stochastic rule on $`U_i,Y_i`$. The sum divided by $n$ is at least $`r(\pi)-o(1)`$ by compactness, for instance by sampling a map on the finite observation alphabet as in the [message converse](i20-coins-conversion.md#exact-rate-with-sufficient-shared-seed). This proves the message lower bound. Suppose henceforth $`R_n\to r(\pi)`$. Then $`D_n=o(n)`$.

Let $L$ contain each site independently with probability one half, independently of the protocol. In the conditional entropy chain given $`J,Y^n`$ put $`X_L`$ first. Bound the terms on $L$ separately, and on every other site retain only the conditioning by $`X_L`$ in addition to $`J,Y^n`$. For each fixed $L$ this gives

```math
D_n\ge\sum_{i\notin L} I(X_i;X_L\mid J,Y^n).
```

For each $i$ upgrade each **other** observation independently with probability one half to the input itself, flagging the upgrade. Denote the resulting vector by $`T_{-i}`$. The original other observations can be simulated by sampling anew from $A$ at upgrades. Conversely, given all the original observations, the upgrades supply just the selected input letters and the independent mask. Averaging the last display over $L$ therefore gives

```math
\frac1n\sum_i I(X_i;T_{-i}\mid J,Y^n)\le 2D_n/n=o(1). \qquad (2)
```

## What the posterior determines

Choose a uniform site $i$ independently, and write $`X=X_i`$ and $`Y=Y_i`$. Write

```math
p=\mathcal L(X\mid i,J,Y_{-i}),\qquad q=\mathcal L(X\mid i,J,T_{-i}).
```

The degraded other observations add no input information after the upgrades. Thus $`\mathcal L(X\mid p,q)=q`$ and $`\mathcal L(X\mid p)=p`$. For a prior $v$ define $`v_y(x)=v(x)A_x(y)/\sum_{x'}v(x')A_{x'}(y)`$ when the denominator is positive. The average in (2) equals $`\mathbb E D(q_Y\Vert p_Y)`$. These posteriors use only the own observation in addition to their respective conditioning variables.

Pass to any joint weak subsequential limit, which exists because the simplices are compact. The two posterior identities persist by testing against continuous functions. Also $`Y\mid X,p,q`$ retains law $`A_X`$. The identities imply that almost surely $`q(X),p(X)\gt0`$. Both update maps are continuous at these samples with their sampled $Y$. By (2) and Pinsker's inequality,

```math
q_y=p_y\qquad\text{for every }y\text{ with }(qA)(y)\gt0,\quad\text{almost surely in }(p,q). \qquad (3)
```

Join two inputs by an edge when their observation supports intersect. For $`v(x)\gt0`$ let $`C(x,v)`$ be $v$ restricted and renormalized to the connected component of $x$ in the graph **induced on the positive support of $v$**. This is measurable, though it need not be continuous.

In the limit $`\mathrm{supp}(q)\subseteq\mathrm{supp}(p)`$ almost surely by the two posterior identities. At $`x\in\mathrm{supp}(q)`$, take any neighbor $`x'\in\mathrm{supp}(p)`$. At their common observation (3) implies that $`q(x')\gt0`$ and the ratios $`q(x')/p(x')`$ and $`q(x)/p(x)`$ coincide. Propagate along edges. Thus

```math
C(X,p)=C(X,q)\quad\text{almost surely in the limit}. \qquad (4)
```

Requiring equality of the complete posterior vectors in (4) would fail when observations distinguish the components.

## Two independent observations and a third made from them

Given $`X^n,J`$, draw two independent observation vectors $`Y^0,Y^1`$ and run the actual decoder on the second. Write $Z$ for its site $i$ report. Form $`Y^*`$ by choosing independently and fairly at every site between the two observations. For each vector define the prior $`p^0,p^1,p^*`$ before the own observation, as above.

For $`a=0,1`$ the pair $`(Y^a_{-i},Y^*_{-i})`$ arises by two independent degradations of one upgraded vector. Use the input with a flag where the splice takes the **other** observation, and the common observed letter elsewhere. Each of the two vectors individually has the required coupling to this upgrade. Take a simultaneous subsequential limit of the three priors, the two upgraded priors, the site input and report, and the finite-dimensional decoder rule $`V^1`$ giving the site report probabilities for every own observation when $`i,J,Y^1_{-i}`$ are fixed. The notation below refers to the limiting variables. Applying (4) twice to each pair gives

```math
C(X,p^0)=C(X,p^*)=C(X,p^1)\quad\text{almost surely}. \qquad (5)
```

All components are taken **after** passing to the limit. There is no continuity assumption on the graph extraction.

Use $`U=C(X,p^1)`$. We claim it can serve as a one-letter auxiliary. Under the original prior and response rule $`(p^1,V^1)`$, the conditional input law is $`p^1`$ and the joint law of $`X,Y^1_i,Z`$ is obtained by applying $A$ and then $`V^1`$. This description persists at the limit by continuity of the finite products. After conditioning also on $U$, the input law becomes $U$ itself by the component restriction. Consequently the input is independent of the old prior and rule given $U$. Use their averaged decoder rule given $U$ for each own observation. This reproduces the limiting joint law, in particular the exact $`\pi B`$ marginal. Since different components of $`p^1`$ cannot share an observation, conditioning on the own observation and $U$ yields exactly the old posterior. With $`h_A(v)=H_v(X\mid Y)`$ this gives

```math
I(X;U\mid Y^1_i)=h_A(\pi)-\mathbb E h_A(p^1)=r(\pi).
```

The final equality uses continuity of $`h_A`$ and convergence of the mean one-letter information at the endpoint.

## The report entropy charge

Before taking limits, the first observation run gives a prior $`p^0`$ independent of the second report given $`i,X^n,J`$. Thus

```math
H(Z\mid X,p^0)\ge\frac1n\sum_i H(Z_i\mid X^n,J)\ge \frac1n H(Z^n\mid X^n,J).
```

Conditional entropy with a finite output is upper semicontinuous for weak convergence here. Indeed it is the infimum of expected log losses over continuous strictly positive predictors on the compact conditioning space. To see the infimum, mix the true conditional law with a small amount of uniform mass, approximate its bounded log probabilities in mean absolute error by continuous functions, then renormalize after exponentiating. The log normalizer changes by at most the largest log error. Hence at the limit, by (5),

```math
H(Z\mid X,U)\ge H(Z\mid X,p^0)\ge \limsup_n n^{-1}H(Z^n\mid X^n,J)
```

along the chosen subsequence. We only used independence of the **two runs**. The actual report can depend arbitrarily on its observations.

The finite-block budgets satisfy

```math
n(R_n+S_n)\ge I(X^n;J\mid Y^n)+I(Z^n;J\mid X^n)
```

because the first term equals $`H(J\mid Y^n)-H(J\mid X^n)`$ and the second is at most $`H(J\mid X^n)`$. Report TV gives $`H(Z^n\mid X^n)/n\to H_{\pi B}(Z\mid X)`$ by entropy continuity on the word alphabet. Taking a subsequence attaining the lower limit of the seed rate, then extracting as above, proves $`\liminf_n S_n\ge I(Z;U\mid X)`$.

To use a finite auxiliary, preserve the input-report law and both conditional entropies $`H(X\mid U,Y)`$ and $`H(Z\mid X,U)`$ by a convex combination over input priors and decoder kernels. The contributions are continuous on compact simplices, and Carathéodory gives at most $`|\mathcal X||\mathcal Z|+2`$ letters. This also proves existence of both minima in the statement.

## Attainment

For a fixed i.i.d. prior choose the minimizing one-letter kernels. Use the [finite test (2)–(4)](i20-coins-conversion.md#independent-products-and-a-simple-sufficient-region) with these kernels on all empirical input types converging to $`\pi`$ within $`n^{-1/4}`$ in TV. Both information terms differ from their prior values by uniformly vanishing amounts by continuity. Send the type with the usual logarithmic overhead and use a dummy response on the exceptional types, whose total probability vanishes. This gives the asserted mean row TV and endpoint rates.

Worst-input accuracy implies the fixed-prior test for every maximizing prior, proving (1). Under input transitivity, the uniform prior maximizes $`r(\pi)`$ by concavity and invariance. Concavity follows from taking the infimum of concave functions for fixed feasible kernels exact on all rows. Start with one minimizing pair of kernels at the uniform prior. Include a uniform group element, independent of the input, in the auxiliary, and use the accordingly relabeled kernels. This choice is part of the auxiliary in (4) of the conversion theorem, with its information terms fully charged. For any input prior its first information is the group average of the original first information at translated priors, bounded by the uniform value by concavity. Its second information is the group average of a linear function of the prior, equal to its uniform value. The same kernels therefore satisfy both budgets for all priors. Apply (4) for maximum row TV.

## Comparisons and checks

For the four-letter exclusion experiment with a blank probability of $`2/3`$, the first information at the optimum forces a posterior uniform on three letters. The blank must give the unique remaining letter, of conditional output mass at least $`2/3`$. The highest possible conditional report entropy is attained at $`(2/3,1/6,1/6)`$ on the three valid letters. This recovers the [one-third seed threshold](i20-coins-seed.md) at `c0203273c`. Its direct two-mask argument additionally gives a finite inequality.

Without side observations the fixed-prior condition specializes to the boundary of [Cuff, v3, Theorem II.1](https://arxiv.org/pdf/1208.4415v3#page=3). Corollary VII.2 there enters the earlier coding estimate, while the conditional entropy and splice argument here give the converse. The [strong converse](i20-coins-strong-general.md) at `6fd1be078` concerns message rate alone. We do not establish a fixed-error seed converse.

[Python](i20-coins-regular-endpoint.py) checks all nonempty three-observation supports for four input letters with three trial scale factors per letter. It accepts 7,898 posterior comparisons, including 3,096 with nonconstant scales across components, and checks 4,096 spliced records and 720 subset orders. [Lean](i20-coins-regular-endpoint.lean) checks `CriticalPosterior.propagate`, `edgeScale` and `half` using `propext`, `Classical.choice` and `Quot.sound`. The entropy identities, limit passage and operational argument are handwritten and await independent review. No priority claim is made.

```sh
python3.13 -B metrics/information-dec20/i20-coins-regular-endpoint.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-regular-endpoint.lean)
```
