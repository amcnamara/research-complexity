# Strict product savings for two positive binary channels with no observation

**COINS · i20-coins-noside · 20 December 2026.** Both input alphabets and both report alphabets are binary. All report entries are strictly positive. There is no side observation, tag, feedback or shared randomness beyond the charged seed. At the minimum possible message rate, combining these two channels saves **more than $`0.05`$ shared bits per independent pair**. Both individual seed thresholds and the joint one are positive.

This extends [the tagged examples and common multiplier test](i20-coins-product.md) at `c51f15830`. A binary channel already gives a strict gap between the seed needed at capacity-achieving inputs and the seed needed across all inputs. We bound the large multipliers directly on the positive channel, avoiding a continuity assumption about the infinite-multiplier endpoint.

## Model and criterion

Alice knows an arbitrary input word. Alice and Bob have independent private randomness and a uniform independent external seed. Alice sends a single fixed-length message. Bob must emit one reusable report before any questions. Score the maximum over inputs of TV to the product target report law. In the product of two experiments each input pair is unrestricted and the target reports are conditionally independent given the input pair. Rates count message and seed bits per letter, or per pair in the product, allowing sublinear overhead. This question does not impose the advance-event promise. With constant observation that promise would force the report rows to coincide.

For a channel $P$ write $`R_P`$ for its minimum message rate and $`s_P`$ for the least seed rate there. Logs and divergences are in bits unless stated otherwise. At a fixed input prior $`\pi`$ use witnesses with $`X-U-Z`$ and $`p_{XZ}=\pi P`$. Write

```math
a=I(X;U),\qquad b=I(XZ;U).
```

These are the wire and sum charges from [Cuff v3, Theorem II.1 (8)–(10)](https://arxiv.org/pdf/1208.4415v3#page=3) at one i.i.d. prior. We use the [worst-input theorem (2)–(5)](i20-coins-shared-side.md) at `69fb749b2` with observation constant. It permits one witness per prior and charges the type and permutation indices. For $`\lambda\ge0`$,

```math
\begin{aligned} R_P&=\max_\pi I_\pi(X;Z),\\ g_P(\lambda)&=\sup_\pi\min_{X-U-Z}\{b+\lambda a\}-(1+\lambda)R_P,\\ s_P&=\sup_{\lambda\ge0}g_P(\lambda). \end{aligned} \qquad (1)
```

The minimum uses the prescribed joint law. At a capacity-achieving prior every witness has $`b\ge a\ge R_P`$, so $`g_P(\lambda)\ge0`$. There is no clipping issue here. By scalar additivity,

```math
R_{P\times Q}=R_P+R_Q,\qquad s_{P\times Q}=\sup_{\lambda\ge0}\big[g_P(\lambda)+g_Q(\lambda)\big]. \qquad (2)
```

This includes arbitrary correlated product-input priors in the upper bound. The same formulas hold for a fixed TV tolerance strictly between zero and one.

## Which binary channels save seed with a symmetric factor?

Let $P$ have two distinct binary rows and binary input. Put

```math
c_P=\max_{\pi:\ I_\pi(X;Z)=R_P} H_\pi(Z\mid X).
```

Then

```math
\lim_{\lambda\to\infty} g_P(\lambda)=c_P . \qquad (3)
```

For the upper bound take $`U=Z`$ at each prior. This gives

```math
g_P(\lambda)\le \max_\pi \left[H_\pi(Z\mid X)-(1+\lambda)(R_P-I_\pi(X;Z))\right].
```

Compactness implies that along any sequence tending to infinity the maximizing priors have only capacity-achieving limit points. This bounds the upper limit by $`c_P`$.

For the lower bound use a maximizing prior in the definition of $`c_P`$. It has full support since the two rows are distinct and capacity is positive. At that fixed prior the minimum of $`b-R_P+\lambda(a-R_P)`$ tends to the minimum of $`b-R_P`$ among witnesses with $`a=R_P`$. Indeed $`a\ge R_P`$ and the finite auxiliary bound in (1) gives compactness, so any limit of minimizers has $`a=R_P`$. Equality in data processing forces $`I(X;U\mid Z)=0`$. By the two Markov properties, the posterior of $X$ given $`U,Z`$ agrees with both posteriors given $U$ and given $Z$. The two report posteriors are distinct, since otherwise input and report would be independent. Therefore the report is a function of $U$, and $`b=H(Z)`$. This proves (3).

Now let $Q$ be a binary symmetric channel of crossover $`p\in(0,1/2)`$. Write $h$ for binary entropy. Uniform input suffices in (1) by transitivity. Hence $`R_Q=1-h(p)`$ and $`s_Q=h(p)`$, by the endpoint argument above and $`U=Z`$. For **every** finite $L$ one has

```math
\sup_{0\le\lambda\le L}g_Q(\lambda)\lt s_Q. \qquad (4)
```

To see this take $`0\lt \delta\lt p`$, generate a first binary symmetric output $U$ with crossover $`p'=(p-\delta)/(1-2\delta)`$, then pass it through an independent binary symmetric channel of crossover $`\delta`$. This gives exactly $Q$. Under uniform input,

```math
a=1-h(p'),\qquad b=a+h(p)-h(\delta),\qquad g_Q(\lambda)\le s_Q-h(\delta)+(1+\lambda)(h(p)-h(p')).
```

As $`\delta\downarrow0`$, the last entropy difference is $`O_p(\delta)`$ whereas $`h(\delta)/\delta\to\infty`$. Choose one sufficiently small $`\delta`$ for the whole bounded interval.

**Criterion.** Such a $Q$ gives strict savings with $P$ if and only if $`s_P\gt c_P`$. If $`s_P=c_P`$ both factors approach their maxima at infinity. Otherwise (3) gives a fixed positive loss on $P$ at all sufficiently large multipliers, and (4) gives a fixed positive loss on $Q$ over the remaining bounded interval. Equation (2) proves the claim. The example below quantifies both losses.

**Complete binary test.** For a binary channel $P$ with distinct rows, $`s_P\gt c_P`$ holds **exactly when the two row entropies differ**. If the row entropies coincide, taking $`U=Z`$ gives $`a=I(X;Z)\le R_P`$ and $`b=I(X;Z)+c_P\le R_P+c_P`$ at every prior. Together with (3) this gives equality.

For the converse assume that the row entropies differ by $`\Delta\gt0`$. Strict concavity of the output entropy in the input-one probability gives a unique capacity-achieving prior in the interior. Transfer prior mass $`t\gt0`$ from the lower-entropy row to the higher one. Both output probabilities are positive near the maximizer, so the information is twice continuously differentiable there with zero first derivative at the maximizer. At this displaced prior,

```math
R_P-I(X;Z)=O(t^2),\qquad H(Z)=R_P+c_P+t\Delta-O(t^2).
```

For any witness with $`a\le R_P`$ the Markov condition gives

```math
I(X;U\mid Z)=a-I(X;Z) =\mathbb E D_2(p_{X\mid U}\Vert p_{X\mid Z})=O(t^2).
```

Here $`D_2`$ is relative entropy in bits. The two report posteriors remain separated by some fixed TV distance $`d_0\gt0`$ by continuity and distinctness at capacity. Given $U$, predict the report whose posterior is nearer in TV to the input posterior given $U$. On a mistake the two realized posteriors differ by at least $`d_0/2`$. Pinsker therefore gives error $`O(t^2)`$ with constants independent of the witness. The binary error indicator bounds $`H(Z\mid U)`$ by $`O(t^2\log(1/t))=o(t)`$. Thus

```math
b\ge I(Z;U)\ge R_P+c_P+t\Delta-o(t)
```

uniformly over the witnesses at this prior. Fixing any sufficiently small positive $t$ forces $`s_P\gt c_P`$. For distinct binary rows equal entropy is equivalent to complementary output probabilities. Consequently pairing with **any** nontrivial noisy symmetric binary channel saves seed exactly in the asymmetric case.

## A strictly positive pair

Use the binary channels specified by their probabilities of report one,

```math
P(1\mid0)=e=2^{-40},\quad P(1\mid1)=1/2,\qquad Q(1\mid0)=12/25,\quad Q(1\mid1)=13/25 .
```

In particular $Q$ is symmetric. We prove

```math
s_P\gt 0.454,\qquad s_Q=h(12/25)\gt 0.998,\qquad 0\lt s_{P\times Q}\lt s_P+s_Q-0.05 . \qquad (5)
```

The quantitative proof uses a fixed prior **different from** the capacity-achieving one to lower bound the seed on $P$.

### A lower bound across all auxiliaries at uniform input

First $`R_P\le\log_2(5/4)\lt0.322`$. Indeed $P$ is obtained by passing the channel with rows zero and one half through an independent binary crossover of probability $e$. The preceding channel has information $`h(v/2)-v`$ at input-one probability $v$, maximized at $`v=2/5`$ by differentiation.

Now use uniform input. For an arbitrary admissible witness define $`K=1`$ when $`p(X=0\mid U)\le p(Z=1\mid U)`$ and zero otherwise. Conditional independence and Cauchy-Schwarz give

```math
\begin{aligned} \Pr(X=0,K=1)+\Pr(Z=1,K=0) &=\mathbb E\min\{p(X=0\mid U),p(Z=1\mid U)\}\\ &\le\sqrt{\Pr(X=0,Z=1)}=\sqrt{e/2}. \end{aligned}
```

Set $`Z_0=XZ`$ by ordinary multiplication of the bits. Define $`K'=0`$ at $`X=0`$, $`K'=1`$ at $`Z_0=1`$, and $`K'=K`$ otherwise. This is an analyst's comparison variable. It need not be decodable. Its mismatch probability with $K$ is at most $`2^{-20}`$, giving $`H(K'\mid K)\le h(2^{-20})\lt0.000022`$. Therefore

```math
a\ge I(X;K')-h(2^{-20}),\qquad b\ge I(X,Z_0;K')-h(2^{-20}).
```

Indeed $K$ is a function of $U$, the modified report is a function of the pair $`X,Z`$, and adjoining $`K'`$ increases either information by at most its conditional entropy given $K$.

Put $`t=\Pr(K'=1)`$. The law of $`(X,Z_0)`$ has masses $`1/2,1/4,1/4`$ at $`00,10,11`$. Thus $`1/4\le t\le1/2`$ and

```math
I(X;K')=h(t)-\tfrac12 h(2t)=f(t),\qquad I(X,Z_0;K')=h(t)-\tfrac14 h(4t-1)=g(t).
```

The function $f$ increases by $`f'(t)=\log_2((1-t)/(1/2-t))\gt 0`$ in the interior. Since $`f(0.257)\gt 0.3224`$, any witness with $`a\le R_P`$ must have $`t\lt 0.257`$. On the interval from $`1/4`$ to $`0.257`$ one has $`4t-1\lt t`$, so $`g'(t)=h'(t)-h'(4t-1)\lt 0`$ in its interior. Consequently

```math
b\ge g(0.257)-h(2^{-20})\gt 0.7761-0.000022\gt 0.776 .
```

The worst-input theorem requires such a witness at this prior. Subtracting the maximum possible wire $`0.322`$ proves $`s_P\gt 0.454`$.

### A direct large-multiplier bound

At input-one probability $v$ the output-one probability is $`u=e+(1/2-e)v`$. The conditional entropy and information are

```math
H(Z\mid X)=h(e)+s(u-e),\qquad I(X;Z)=h(u)-h(e)-s(u-e), \qquad s=\frac{1-h(e)}{1/2-e}.
```

The slope satisfies $`2-10^{-8}\lt s\lt 2`$, using $`2e\lt h(e)\lt 42e`$. The maximizing output-one probability is $`u_*=(1+2^s)^{-1}`$ in $`(e,1/2)`$. In particular $`u_*\lt 0.20001`$ by $`2^{-10^{-8}}\ge1-10^{-8}`$. The conditional entropy there is below $`0.4001`$. Also

```math
R_P-I(X;Z)=D_2(\mathrm{Ber}(u)\Vert\mathrm{Ber}(u_*))\ge2(u-u_*)^2 ,
```

by the entropy tangent at $`u_*`$ and Pinsker, or directly by $`-h''\ge4`$. Taking $`U=Z`$ and maximizing the resulting quadratic upper bound, for $`\lambda\ge200`$,

```math
g_P(\lambda)\le0.4001+\frac{s^2}{8(1+\lambda)} \lt0.4001+\frac1{402}\lt0.403 .
```

This estimate is on the positive channel itself, uniformly all the way to infinite multiplier.

### The complementary bounded interval

Use $`\delta=1/10`$ and $`p'=19/40`$ in the symmetric construction. They give exactly $`p=12/25`$. For $`0\le\lambda\le200`$ the deficit in (4) is at least

```math
h(1/10)-201\,[h(12/25)-h(19/40)]\gt 0.33 .
```

Thus at each multiplier one of the two factors loses at least $`0.051`$ relative to its supremum. Formula (2) proves (5), including positivity since $`g_P\ge0`$ implies $`s_{P\times Q}\ge s_Q`$. The bound is a certified saving, without claiming an exact value for the joint price.

## Control with the group label paid for

For comparison one can start with the earlier disjoint union, now requiring the channel to **emit** the group label without any side observation. Let the first group consist of $d$ deterministic identity rows, and the second of eight exclusion rows uniform on seven letters. Their output alphabets are disjoint. Both the state and report determine the group. Conditional independence given $U$ forces $U$ to determine it too. Thus each of $a,b$ is the group entropy plus the average corresponding within-group charge. Conversely one can encode the group in the auxiliary and choose the within-group witnesses separately.

The capacity and the scalar price at multiplier zero are respectively

```math
R=\log_2(d+8/7),\qquad F(0)=\log_2(d+7/2).
```

Indeed the two within-group wire minima at uniform input are $`\log_2 d`$ and $`\log_2(8/7)`$, and the two least sum charges are $`\log_2 d`$ and $`\log_2(7/2)`$ by [the balanced subset calculation](i20-coins-product.md#scalar-envelope-for-uniform-exclusion) at `c51f15830`. Each is maximal at its uniform prior. Maximizing binary entropy plus the weighted average of these logarithms gives the log of the sum. At capacity the second group has weight $`8/(7d+8)`$, so the conditional report entropy there is

```math
c=\frac{8}{7d+8}\log_2 7 .
```

For the original $`d=3`$ comparison, $`F(0)-R\lt c`$, so this test alone does not establish the needed gap. At $`d=32`$, however,

```math
F(0)-R=\log_2(497/464)\gt \frac1{29}\log_2 7=c .
```

This also gives a qualitative positive example. Mix each row with the uniform distribution on all $`d+8`$ reports with the same small positive weight. The capacity converges by continuity on the compact prior simplex. All limits of maximizing priors maximize capacity for the limiting channel, so the upper limit of conditional entropy at these priors is at most $c$. The lower limit of the scalar price at zero is at least $`F(0)`$ by keeping its maximizing prior fixed and taking compact subsequential limits of the minimizing witness laws with the common finite auxiliary bound. Consequently the strict inequality persists for small mixing weights. The large-multiplier **upper bound** preceding (4) uses only compactness and applies to these larger alphabets too. For each such positive channel it gives a fixed deficit at sufficiently large multipliers. Pair with the symmetric binary factor using (4) on the remaining bounded interval. This argument takes the smoothing parameter fixed before taking the multiplier to infinity.

## Verification and scope

[Python](i20-coins-noside.py) gives rational enclosures for the entropy inequalities, checks posterior repairs including ties, verifies the two binary cascades and checks the paid group-label test by integer powers. [Lean](i20-coins-noside.lean) checks `NoSide.coarsen`, `tangent`, `cascade` and `saving` using `propext`, `Classical.choice` and `Quot.sound`. The information optimization and limits are handwritten. Independent verification and priority remain open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-noside.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-noside.lean)
```
