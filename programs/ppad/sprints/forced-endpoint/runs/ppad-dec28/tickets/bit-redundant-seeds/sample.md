# Coupling sampled replies through one-bit changes

[Prediction experiment](prediction.md) · [Affine identity](local.md) · [Checks](check_sample.py)

For any **fixed** target locality $K'$, including arbitrary adaptive proposal probes, the [specified redundant printing](exchange.md#printed-model-and-witness) at source locality two satisfies

```math
p+q\log\log N+e=\Omega_{K'}(N).\qquad (1)
```

We use the original input-independent seed, source validity on every promised run, and at least two-thirds success separately on each exact-three print. Failed targets may have arbitrarily many endpoints. This removes one logarithm from [the estimate for arbitrary finite targets](labels.md). It does not give linear cost when adaptive proposal probes dominate.

The comparison uses one sample to fix a common transcript. It then changes the unobserved bits one at a time. At intermediate words the bits can still be correlated. A second sample is short enough that the comparison of the **two sets of observations** with a product law is exact. The second sample is only for the proof.

## Parameters and what is given

Use the experiment of [the prediction inequality](prediction.md#the-experiment), with $T=0$ and the first accepting name in a fixed order. We retain the six monitored rows $S=S_X\cup S_Y$, where $X,Y$ are single-sink controls. Their order and the comparison with the red and blue promises are specified in [the exchange](exchange.md#two-controls-two-promised-tables). The predictor is given the ordered choice, the control side, the seed, the filling outside $S$ and the setup history. It can read $a$ further actual address positions in $S$. No target calls are given to it. Write

```math
\begin{aligned}
a&=\lfloor w/4\rfloor,&b&=4q+e,&r&=2^{K'+1}-1,\\[0pt]
\delta&=1/(2r),&
t&=\left\lceil 128\delta^{-2}\ln(2k)\right\rceil,&
l&=\lfloor a/t\rfloor .
\end{aligned}
```

Take sufficiently large widths, so $t\ge 2r$ and $l\ge1$. As before assume $`p+2q(r+1)\lt nk/4`$, since the opposite implies (1). Under this assumption both control proposals together, written $F(z)$ at target label $z$, obey the [affine identity](local.md#what-locality-supplies) on each actual control filling. A control need not have a unique name. We never postulate correct predictions on arbitrary unpromised inputs.

## Two charges on the controls

Call setup bad if it reaches $a$ distinct reads on $S$. After good setup, evaluate the two proposals together at a uniform $z$, clipping this evaluation when it would acquire its $l$-th distinct new bit in $S$. Call this a heavy label. It is harmless to record that last bit when clipping. Count fresh positions relative to setup, without carrying a cache from other evaluations. Internal repeats count once. The tree and all tests can be capped on histories with no promised continuation as in [the model](exchange.md#printed-model-and-witness).

On either side, over ordered choices, seeds, and uniform fillings of that side,

```math
\begin{aligned}
\Pr[\text{bad setup}] &\le \frac{8p}{a(n-2)},\\[0pt]
\Pr[\text{good setup and heavy label}] &\le \frac{16q}{l(n-2)}.
\end{aligned}\qquad (2)
```

Indeed on each ordered choice, couple the two control fillings identically outside $S$. Use [exact replay](coupling.md#exact-replay-for-one-preselected-test) up to the first threshold, then if needed up to the second, including the label choice on the common setup. The total touched inside $S$ is at most $`a+l\lt w`$. If the first threshold is reached, at least $a/2$ of those reads are in $S_X$ or at least $a/2$ in $S_Y$. Charge the former to $X$ and the latter to $Y$. If the second threshold is reached after good setup, use $l/2$ and post-setup reads in the same way. The full setup cost is at most $p$ and that of the pair of proposals at most $2q$. For charging across choices, use the expected counts of the original untruncated evaluations for each fixed filled control, independent of the ordered choice. The [incidence bound](exchange.md#counting-the-three-applications) is four for the two sides together. This proves (2), with no factor $t$ on setup.

## The prediction rule

Give up on bad setup. Fix an exterior and a good setup leaf on the actual side. Regard the remaining $m\le48k$ bits of $S$ as a word. The conditional law is uniform in each prescribed field subject to its fixed observations. All subsequent simulated evaluations use the original exterior, setup and fixed bits. On this cube, allow arbitrary assignments to the remaining positions, even if their ports are inconsistent.

1. Sample $t$ independent uniform target labels. Simulate their clipped evaluations on the real word $x$ using at most $tl\le a$ new direct observations. Record all paths, including the heavy flags. If more than $\delta/4$ of the sample is heavy, give up.
2. Draw a word $y$ by keeping all the observed bits and independently tossing fair coins for the rest. Use no more real observations.
3. At this simulated word, for each label take the componentwise majority of the reconstructed replies in the [affine identity](local.md#what-locality-supplies) over all direction choices. Use raw capped, **unclipped** replies for these reconstructions and break ties by a fixed rule. Write $`F^*(y)`$ for the resulting pair of functions. Output the first accepting name for setup and $`F^*(y)`$, with the same auxiliary convention as on the control and a default if necessary.

This is an information comparison with arbitrary computation on simulated words. In particular evaluating the majority is not assumed efficient. The probability of giving up in step 1, including the good setup requirement and averaging over choices again, is at most $`64q/(\delta l(n-2))`$ by (2) and Markov's inequality.

## A local rule for agreement

For position $i$ of the remaining word and a word $u$, put

```math
g_i(u)=\Pr_z[\text{the clipped evaluation at }u\text{ is heavy or probes }i].
```

If $`g_i(u)\lt\delta`$, flipping bit $i$ preserves $`F^*(u)`$. To see this, fix a target label. Each affine recipe has $r$ other labels, individually uniform over the choice of directions. Thus **more than half** the recipes are all light and avoid $i$. They give unchanged replies after the flip.

At the original word any two such recipes have the same reconstructed value. In fact, their joint paths and setup fix fewer than $`a+2rl\le2a\lt w`$ bits per changed field, so extend to a common actual filling of the fixed control. The extension agrees with the exterior. The individual adaptive evaluations follow exactly the same paths on it. Apply the affine identity to both recipes there. The two answers agree. The common value therefore wins both majorities. This proof uses no locality guarantee at the intermediate word. At the initial word $x$, all affine reconstructions agree with the actual function $F$, hence $`F^*(x)=F`$.

## Why a second sample suffices

Keep the fixed exterior and good setup leaf. Generate the whole first sample and $y$ even on trials when step 1 would give up. Let $H$ denote the first labels and their complete clipped transcripts. Let $`u_i`$ take the first $i-1$ bits from $y$ and the rest from $x$. Consider the transition from $`u_i`$ to the next word in this order. Denote by $`A_i`$ the fraction of the first sample which was heavy or queried $i$. This is determined by $H$.

**Joint observation claim.** Evaluate a fresh independent sample of $t$ uniform labels with clipping at $`u_i`$. Then $H$ and this new sample of labels and transcripts together have exactly the law of two independent label samples evaluated on **one common uniform cube word** instead, with the same fixed exterior and setup.

Here are both conditioning steps.

* After setup, $H$ acquires at most $tl$ further bits. By stopped replay its law is the same on the control fibre and on the uniform cube. For each realized $H$ the possible inputs are specified by equality on just the observed sites, intersected with the original support. Indeed fixing the random labels and all observed replies determines all subsequent probes, clipping, and flags.
* Conditional on $H$, $x$ has uniform marginals through order $tl$ on the still free sites. At most $a-1+tl$ bits in any one field were fixed, and $`a-1+2tl\lt w`$. The replacement $y$ has independent fair remaining bits conditionally independent of $x$. Thus $`u_i`$ has the same order of uniform marginals on those sites, by splitting any set at the coordinate boundary. All observed sites are fixed to the common values. The fresh sample uses at most $tl$ further sites, so its conditional transcript law agrees with that on a uniform word given $H$. Combining with the first step proves the claim.

Only the new observations are compared here. The conditional law of an entire intermediate word need not be uniform.

Let $`B_i`$ be the fraction in the fresh sample heavy or querying $i$. Conditional on $H,x,y$ its mean is $`g_i(u_i)`$. A variable in $[0,1]$ with mean at least $\delta$ is at least $\delta/2$ with probability at least $\delta/2$. Consequently

```math
\begin{aligned}
\Pr[A_i\le\delta/4,\ g_i(u_i)\ge\delta]
&\le (2/\delta)\Pr[A_i\le\delta/4,\ B_i\ge\delta/2]\\[0pt]
&\le (2/\delta)\exp(-t\delta^2/32).
\end{aligned}\qquad (3)
```

For the second inequality use the joint observation claim. Conditional on the common uniform word, the two fractions average independent identically distributed indicators with the same mean. Each pairwise difference is symmetric in $`\{-1,0,1\}`$. Its exponential moment at $\theta$ is at most $`\cosh\theta\le\exp(\theta^2/2)`$, the latter by series comparison. Markov's inequality for the sum of the $t$ differences at $`\theta=\delta/4`$ gives (3).

On a trial continuing past step 1, each bit that actually changes was missed by the sample, so $`A_i\le\delta/4`$ for that bit. Except with probability at most $`(2m/\delta)(2k)^{-4}`$ by (3), every required one-bit change preserves the majority function. Thus $`F^*(y)=F^*(x)`$ and the predicted name is correct.

## Consequence

Combining the losses for either control side gives

```math
\epsilon_{\rm side}\le
\frac{8p}{a(n-2)}+\frac{64q}{\delta l(n-2)}
+\frac{96k}{\delta(2k)^4}.
```

The [prediction inequality](prediction.md#the-experiment) at $T=0$ yields

```math
\frac13\le
\frac{32p+4b}{a(n-2)}+
\frac{128q}{\delta l(n-2)}+
\frac{192k}{\delta(2k)^4}.
```

Now $`a=\Theta(k)`$, $`l=\Theta_{K'}(k/\log k)`$, $`N=\Theta(nk)`$ and $`k=\Theta(\log N)`$. This proves (1). The only logarithm remaining in the bound comes from checking all the transitions with small total loss. At a fixed sample size, summing the right side of (3) over the bits does not give a constant error bound.

## A limit on predicting from uniform replies alone

There is a simple control even at target locality one. Fix a row in $S$ and take $h\lt w$ fresh bits from a single field on a uniform control filling with empty setup. Denote those independent fair bits by $c_i$. For labels with one leading bit and $h$ suffix bits $z_i$, set the forward map to the leading one and the suffix

```math
(c_i(1-z_i))_{i=1}^h .
```

Use the constant zero predecessor. The only mutual edge runs from zero to the leading one with suffix $c$, so the source is valid and there is exactly one name. Read $c_i$ exactly when $z_i=0$. The two replies together use at most $h$ probes. One may take $h\lt l$ so none are clipped.

If restricted to $t$ independent uniform pairs of replies and all their probe transcripts, without further direct observations of this row, the best probability of predicting the unique name is
```math
(1-2^{-t-1})^h .
```
Indeed an input bit stays hidden exactly when all its label bits were one, independently across the $h$ positions. Conditional on the labels, each hidden bit costs a factor of two in guessing the suffix. Thus even $`t=o(\log h)`$ samples are insufficient as $h$ grows. For example $`h=\lfloor\sqrt{k}\rfloor`$ is possible for large $k$. One chosen call at zero suffices. A predictor allowed its full direct observations can also simply read the $h$ bits.

This control concerns that restricted sampling strategy. It can give a constant red report on the red examples and carries no two-colour success guarantee. It rules out dropping the logarithm merely by using a constant number of the same independent samples and trying a more powerful inference from them. Extra direct probes, different choices of labels and comparisons that preserve less information remain available.

## Verification

[Hybrid.lean](Hybrid.lean) proves the joint observation identity in a form using a fixed mask. For a specified first transcript take as mask the prefix before $i$, omitting the sites probed on that transcript. Replace just those masked bits of the input by independent fair bits. The event of realizing the specified transcript is unchanged in both directions. Indeed its observed sites are preserved. On that event the resulting word has the law of $`u_i`$ in the calculation above.

Use one tree testing for the specified first transcript and a specified fresh transcript on that word. Its accepting paths use at most $2tl$ positions. `Hybrid.joint` proves equality with the uniform-cube probability for every such short-tree event, from the remaining rank condition of [the address calculation](exchange.md#formal-boundary-for-the-filling-comparison). Both sides are multiplied by the square of the cube cardinality. The proof fixes replacement bits first, uses equal cylinder weights on the other positions, then averages the replacement bits by exchanging the masked coordinates of two uniform words. The five reports on Lean 4.19 at trust zero use only `propext`, `Classical.choice` and `Quot.sound`.

The choice of each mask, interpretation of the combined tree, affine completion, probability tail, charging, sample control and implication for the graph family are hand deductions. [check_sample.py](check_sample.py) compares all 2,754 joint transcript histograms for two pairs of adaptive queries on a nine-bit parity field, summing over 5,529,600 pairs of words. In 622 tests the full intermediate law differs from the product completion. All observation histograms agree. The script also checks the single-edge example for 62 targets and counts 1,157,292 combinations of label samples and suffixes.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-redundant-seeds
python3 -B "$d/check_sample.py"
python3 -B "$d/check_assembly.py"
```
