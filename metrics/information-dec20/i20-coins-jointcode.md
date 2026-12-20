# Overlap with separate protocols and a shared budget

**COINS · i20-coins-jointcode · 20 December 2026.** Separate encoders and decoders have an exact regularized exponent for the **actual joint overlap**. The comparison with unrestricted coding reduces to a difference of conditional mutual informations. In particular there is no joint gain if **any one** of the two observation channels or two report channels is deterministic. This handles a constant observation paired with arbitrary noisy side data. With two noisy channels on each side, the test below gives necessary conditions for a gain. The unrestricted equality question remains open.

## Protocols and prices

In each of two independent experiments $i$, Alice knows the input word drawn from a fixed iid prior $`\pi_i`$. Bob sees the product observation through $`A_i`$. For the pair of experiments the external shared seed and one fixed-length message have budgets $`\lfloor nS\rfloor`$ and $`\lfloor nR\rfloor`$ bits. No feedback. Both parties have private coins. Bob produces both reusable reports before questions. Test one minus TV between the resulting input-report law and the product of the two iid input-report targets with rows $`B_i`$. Observations are averaged out. Alphabets are finite and zeros are allowed.

Joint protocols use both resources freely across factors. Separate protocols divide both budgets arbitrarily at each length and run independent protocols, including independent seeds. Each may group its own sites however it likes. Write $`E_{\rm j},E_{\rm s}`$ for the limiting negative base-two log of maximum overlap divided by $n$. Both limits exist by concatenation, since the overlap of a product is at least the product of overlaps. Constant uniform reports ensure finiteness. Sublinear extra bits change neither exponent. Guess any extra message bits at the decoder and extra seed bits independently at both ends. The simulated law dominates the original times two to the negative number of extra bits, also separately for each protocol.

At block size $k$, set $`r=kR,s=kS`$. For each factor take **any** law of the block variables $`X_i,Y_i,Z_i`$ and a finite auxiliary $`U_i`$. Use the four prices of [the tilt theorem (1)](i20-coins-tiltexponent.md) at `046d6e073`, dropping the subscript in the definition,

```math
\begin{aligned} G&=D(q_{XY}\Vert(\pi A)^{\otimes k})+I(Y;U\mid X)+I(X;Z\mid U,Y),\\ T&=D(q_{XZ}\Vert(\pi B)^{\otimes k}),\qquad d=I(X;U)-I(Y;U),\qquad c=I(Z;U\mid X). \end{aligned}
```

Use finite-cost laws, so both pair supports respect their references. Write a bar for the sum across the two factors. Define

```math
F=\max\{\bar G,\ \bar G+\bar d-r,\ \bar T,\ \bar T+\bar c+\bar d-r-s\}. \qquad (1)
```

**Theorem.** $`E_{\rm s}=\inf_{k,q_1,q_2} F/k`$. For $`E_{\rm j}`$ use **the same formula** with a single unrestricted law for the product experiment in place of the two laws and their sums. Thus it suffices to compare the latter price with its restriction to independent laws and independent auxiliaries. In both cases the infimum over lengths agrees with the limit of the minima at each length. The finite auxiliary bounds of the tilt theorem apply factor by factor.

### Converse

Normalize the common input-report mass of target and actual product and lift by the protocol conditional on the input and reports. Both divergences, from the full protocol and from the target on the scored pairs, are bounded by negative log overlap $L$. Since both references are products across the experiments, each divergence bounds the **sum** of the marginal divergences. Take each $`U_i=(K_i,M_i)`$ to be its seed and message in the lift. The chain expansion from the tilt theorem gives

```math
\sum_i[G_i+I(X_i;K_i)]\le L,\qquad \bar T\le L,\qquad \bar d\le r+\sum_i I(X_i;K_i),\qquad \bar c+\bar d\le\sum_i H(U_i)\le r+s
```

at $`k=n`$. This proves $`F\le L`$ even when the lift correlates the two factors. The same argument applies without splitting for a joint protocol.

### Signed information differences

Discarding an auxiliary keeps $T$ fixed, replaces $`c,d`$ by zero and raises $G$ by at most $d$. In fact the change equals $`d-I(X;U\mid Y,Z)`$ by the chain rule. Retaining it with probability $p$ using an independent flag in the new auxiliary scales $`c,d`$ by $p$ and interpolates $G$ linearly. No operating protocol must send this flag. These are changes to the trial law.

If $`\bar d\le0`$, discard all auxiliaries, which cannot increase (1). Otherwise discard those with negative $d$, then thin the positive ones to sum to the original $`\bar d`$. The total change in $G$ is nonpositive, and $`\bar c`$ does not increase. Thus assume all $`d_i\ge0`$ in proving attainment. For a single product law this removes the inner positive part on $d$ in the tilt theorem, giving the asserted joint formula.

### Separate libraries, one clipping test

Allocate nonnegative rates $`r_i,s_i`$ summing to $`r,s`$. Write $`[x]_+=\max(x,0)`$. The split can achieve simultaneously

```math
\sum_i[d_i-r_i]_+=[\bar d-r]_+,\qquad \sum_i[c_i+d_i-r_i-s_i]_+=[\bar c+\bar d-r-s]_+.
```

Assign wire first to consecutive demands of sizes $`d_1,d_2,c_1,c_2`$, then seed in the remaining space.

Repeat the blocks $m$ times and independently apply the [conditional type construction (3)–(6)](i20-coins-tiltexponent.md#achievability-by-repeated-blocks) to each experiment. Use a fixed type sequence converging to each trial law on its support. The wire pays $`a_i=[r_i-d_i]_+`$ for a table number and the rest for a label. Write $`g_i=[d_i-r_i]_+`$. Rounding each field down respects the total budgets. All exponent estimates below allow $`o(m)`$ in the log as $m$ tends to infinity for fixed $k$.

For a fixed input and report in the prescribed pair type in factor $i$, let $`W_i`$ be the random retained probability conditional on that input, averaged over its $`N_i`$ independent tables. It counts agreement and the specified full type only. Its mean is $`\mu_i`$, its target is $`t_i`$, and a single table contribution is at most $`b_i`$. With $`D_i=D(q_{X_i}\Vert\pi_i^{\otimes k}), h_i=H(Z_i\mid X_i)`$ the estimates give

```math
\begin{aligned} -\log\mu_i&\le m(G_i-D_i+g_i+h_i)+o(m),\qquad -\log t_i=m(T_i-D_i+h_i)+o(m),\\ \log (b_i/(N_i\mu_i))&\le m(c_i+g_i-s_i-a_i)+o(m)=m(c_i+d_i-r_i-s_i)+o(m). \end{aligned}
```

Indeed the cap is taken **before** agreement, with $`\log b_i\le-m(G_i-D_i+h_i-c_i)+o(m)`$, and $`\log N_i=m(s_i+a_i)+o(m)`$. The tilt proof applies to arbitrarily small agreement and rare observation events.

Set $`W=W_1W_2,\mu=\mu_1\mu_2,t=t_1t_2`$. Independence gives $`\mathbb E W^2/\mu^2\le C=\prod_i(1+b_i/(N_i\mu_i))`$. By the [same second moment inequality (7)](i20-coins-tiltexponent.md#a-single-table-and-the-average-of-the-tables),

```math
\mathbb E\min(W,t)\ge \frac{\mu t}{\mu C+t}\ge\tfrac12\min(\mu,t/C).
```

Sum over the $`2^{m\bar h+o(m)}`$ reports and use input type mass $`2^{-m\bar D+o(m)}`$. Some fixed pair of independent libraries attains at least $`2^{-m F-o(m)}`$ overlap. The joint clipping step takes the maximum of **two sums**, with the separate library variance penalties on the target side. Clipping each factor first can overprice the task. The limit along multiples proves the upper bound at every fixed $k$. Together with the converse at each length and existence of the operational limit this proves the theorem.

## What would have to survive splitting

For any trial joint law, use $`X=(X_1,X_2)`$ and likewise $Y,Z$. Define the two marginal trials with

```math
U_1=(U,Y_2),\qquad U_2=(U,X_1).
```

These are laws for use in (1), with no observation access given to a real encoder. Put $`J_X=I(X_1;X_2),J_Y=I(Y_1;Y_2),J_P=I(X_1,Z_1;X_2,Z_2)`$ and

```math
\begin{aligned} L&=I(X_1;Z_2\mid U,Y,Z_1)+I(X_2;Y_1,Z_1\mid U,X_1,Y_2,Z_2),\\ D_{12}&=I(Z_1;Y_2\mid U,X_1)-I(Z_1;X_2,Z_2\mid U,X_1)-J_Y . \end{aligned}
```

The exact changes in the four entries of (1) are

```math
\boxed{\begin{aligned} \bar G-G&=-J_X-L,\\ \bar G+\bar d-G-d&=-J_Y-L,\\ \bar T-T&=-J_P,\\ \bar T+\bar c+\bar d-T-c-d&=D_{12}. \end{aligned}}\qquad (2)
```

Indeed with $`\ell`$ the cross entropy of the input-observation pair against its reference, expand

```math
G=\ell-H(X)+H(X\mid U)-H(Y\mid U)-H(X\mid U,Y,Z).
```

The middle difference of conditional entropies telescopes in the two marginal trials by expanding $`H(X_1,Y_2\mid U)`$ in both orders. The final conditional entropy increases by $L$ upon splitting. The same telescoping gives $`\bar d-d=J_X-J_Y`$. The target divergence splits by the chain rule. Finally

```math
\bar c-c=J_P-J_X+I(Z_1;Y_2\mid U,X_1)-I(Z_1;X_2,Z_2\mid U,X_1)
```

by expanding the two report entropies in input and auxiliary conditioning. These equalities hold also for singular channels and arbitrary input tilts.

Reverse the order for $`D_{21}`$. For a joint price $f$ in (1) let $`b=f-(T+c+d-r-s)\ge0`$. Then

```math
E_{\rm s}\le\frac{f+[\min(D_{12},D_{21})-b]_+}{k},\qquad D_{12}\le I(Z_1;Y_2\mid U,X)-I(Z_1;Z_2\mid U,X)-J_Y .\qquad (3)
```

The first inequality uses the better order and (2). For the second, add $`X_2`$ alongside $`Y_2`$ in the first information in $`D_{12}`$ and cancel. It follows that if **one observation or one report is deterministic on the supported inputs**, one order has nonpositive loss and $`E_{\rm s}=E_{\rm j}`$. The same holds for an observation that can be simulated from a deterministic statistic of the input recoverable from that observation. In this case each protocol can replace that observation by the statistic and regenerate the observation with private coins, and conversely.

A strict gap $`\delta=E_{\rm s}-E_{\rm j}\gt0`$ would require **both** differences to be at least $`b+k(\delta-o(1))`$ along every asymptotically optimal joint trial sequence. In particular both report blocks would have to use randomness in the other observation after conditioning on both inputs and the auxiliary. Positive differences in a chosen trial do not establish any gap. For example with trivial inputs, independent fair observations and independent fair target reports, exchanging the observations with constant auxiliary gives both differences one bit per pair. Private coins give an independent optimal redesign.

At $`R=0`$, discarding every auxiliary can only lower (1) since the rise in $G$ is at most $d$. In (2) discard both extracted auxiliaries and use $`\bar G+\bar d\le G+d`$. This proves equality for arbitrary experiments there. With sufficiently large seed, for example $`S\ge\sum_i\log(|\mathcal X_i||\mathcal Z_i|)`$, the final entry in (1) never exceeds the third, so (2) again gives equality. At joint minimum wire for vanishing error the [independent endpoint theorem](i20-coins-privateproduct.md) at `ae957edb3` and [overlap extension](i20-coins-endpoint-overlap.md) at `09c1a6897` already identify the same threshold for a zero exponent. Their conclusion about zero does not give the value at a seed shortfall.

## Two random erasures and a strict error from multiplying overlaps

Use a uniform ternary input, blank probability $`3/5`$ and otherwise a perfect reveal. The first report is uniform on the two letters different from the input. The second input is a fair bit, blank probability $`15/16`$ and otherwise a perfect reveal. Its report is a binary symmetric channel with crossover $`7/16`$. All inputs and masks are independent across experiments and sites.

For any $`0\le R\le 1/4`$ and $`S\ge0`$ we have

```math
E_{\rm j}=E_{\rm s}=\log(5/4)-R. \qquad (4)
```

Indeed if $K$ first inputs are blank, conditional on all observations, seed and decoder coins each possible first report avoids all inputs with probability at most $`(2/3)^K`$. Union over all message values even for a joint encoder. Validity is necessary for overlap. Averaging gives an upper bound on overlap of $`2^{nR}(4/5)^n`$.

For attainment tilt the first blank probability to one half. Take the first auxiliary uniform over the two other letters given the input, independently of the observation. Bob uses this auxiliary on a blank and the third letter on a reveal. The conditional report is uniform over the two legal letters even given input and auxiliary. The prices are

```math
d_1=\tfrac12\log(3/2)\gt1/4,\qquad c_1=T_1=0,\qquad G_1=D(\mathrm{Bern}(1/2)\Vert\mathrm{Bern}(3/5))=\log(5/4)-d_1 .
```

In the second experiment keep the original input and observation, take a constant auxiliary and independent fair report. Thus $`G_2=d_2=c_2=0`$ and $`T_2=\tfrac12\log(64/63)\lt G_1`$, since $`64/63\lt25/24`$. Substitution into (1) proves (4) with a one-site trial even at zero seed.

In contrast, multiplying overlaps overprices the exponent **uniformly over splits**. If the second protocol has $`nr_2`$ message bits its first partner's exponent at this length is at least $`\log(5/4)-R+r_2`$. For the second count mismatches to the input, with threshold $`29n/64`$. Under target the upper tail is at most $`\exp(-2n/64^2)`$ by Hoeffding since the mean fraction is $`28/64`$. For a fixed message value the number of blank-site errors under the prior, running the decoder on this value regardless of the encoder, has binomial law with mean fraction $`30/64`$. Conditional on masks, observed letters, seed and decoder coins the blank inputs are independent fair bits. Averaging over the masks gives the binomial law. Union over messages bounds the probability of a low error count under the protocol by $`2^{nr_2}\exp(-2n/64^2)`$. The overlap is at most the sum of those tails. The exponent of a product of overlaps therefore exceeds (4) by at least $`2/(64^2\ln 2)-1/n`$, for every seed split and arbitrary coding across time.

The score in (4) tests only the pair of reports with the inputs. The tilted first observation supplies enough difference between generation and target costs to absorb the second target divergence. This effect requires no coupling of the protocols.

## Reproduction

[Python](i20-coins-jointcode.py) compares formal entropy coefficients on all 127 nonempty subsets of seven variables, checks 25,344 allocations, and tests 1,944 exact two-library clipping examples. In 838 of these, separate clipping is strictly worse. It also checks the rational inequalities and tilted blank probabilities in the example through length 80. [Lean](i20-coins-jointcode.lean) verifies the scalar allocation, pruning and extraction bounds `JointCode.fill`, `prune` and `extract` with `propext`, `Classical.choice` and `Quot.sound`. The operational and entropy proofs are handwritten. Independent review and priority are open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-jointcode.py
python3.13 -B metrics/information-dec20/i20-coins-tiltexponent.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-jointcode.lean)
```
