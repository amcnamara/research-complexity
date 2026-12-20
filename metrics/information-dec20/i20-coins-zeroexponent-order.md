# Ordered extraction and the information lost in splitting a witness

**COINS · i20-coins-zeroexponent · 20 December 2026.** This gives a sufficient condition for upgrading subexponential overlap to vanishing TV. It applies to arbitrary finite observations including zeros and does not assume minimum wire. A separation would require a positive loss for **every** ordered extraction along infinitely many block sizes. The loss can be certified on singleton extractions of the six-state pair, but grouping its two sites removes it. This does not rule out a loss persisting at unbounded sizes.

## Exact transfer on one partition

Use the [exact marginal domain (1)–(2)](i20-coins-zeroexponent-defect.md) at `2c59b4fe8`. In particular the encoder auxiliary $U$ precedes the true observations, the input-report margin is exactly iid $`\pi B`$, and the decoder is allowed a defect $`\Delta=I(X;Z\mid U,Y)`$. Here $`X,Y,Z`$ denote whole words of length $n$. The first charge is $`a=I(X;U\mid Y)`$ and the report charge is $`c=I(Z;U\mid X)`$.

Take any **fixed** ordered partition into $m$ equal blocks of length $k$, so $`n=mk`$. Subscripts refer to these blocks. Define

```math
V_j=(U,X_{\lt j},Y_{\gt j}),\qquad p_j=\mathcal L(X_j\mid V_j).
```

Draw a uniform block index $j$ independently. The mixed history $`V=(j,V_j)`$ gives an auxiliary on the selected block. This uses only the distribution of the outside data. In the extracted law the hypothetical encoder samples the history conditional on $`X_j`$, independently of the actual $`Y_j`$. The original encoder never learns the observations.

Let $`A_k=A^{\otimes k}`$. Given a prior $p$, join states of positive mass if they have a common possible observation under $`A_k`$. Put $`C(x,p)`$ equal to the prior restricted and normalized to the connected component of $x$. Use

```math
W=C(X_j,p_j).
```

The component can depend on the selected input. This is legal because the encoder sees it. The component is also a function of $`V,Y_j`$ since every possible input given those values is in one component. Define the signed difference

```math
L=H(Z\mid X,U)-m H(Z_j\mid X_j,W). \qquad (1)
```

The selected-block entropy includes the mixture over $j$, with no extra index in $W$. A positive $L$ is an increase in report charge. The extracted law keeps the exact block input-report and input-observation margins. It satisfies

```math
\begin{aligned} I(X_j;W\mid Y_j)&=a/m,\\ I(Z_j;W\mid X_j)&=(c+L)/m,\\ I(X_j;Z_j\mid W,Y_j)&\le\Delta/m . \end{aligned}\qquad (2)
```

**Proof.** Given $V$ and the component, the prior on $`X_j`$ is exactly $W$. The own observation still has its true row. Hence $`X_j`$ is independent of $V$ given $`W,Y_j`$ and the conditional posterior agrees with the one given $`V,Y_j`$. The chain expansion of $`H(X\mid U,Y)`$ sums $`H(X_j\mid V_j,Y_j)`$ since past observations add no information given past inputs. The first equality uses the independent input-observation pairs. The second follows from (1) by the exact iid input-report law. To bound the defect, add $V$ to the report in the final information in (2). Independence just proved and measurability of $W$ from $`V,Y_j`$ bound the result by $`I(X_j;Z_j\mid V,Y_j)`$. Expand the full decoder defect in the same input order and drop past observations and other reports from the entropy conditioned on all reports. This bounds the latter information by $`\Delta/m`$.

**Why coarsen this far.** Among all randomized postprocessings $D$ of $`(V,W)`$ preserving the first charge, $W$ minimizes the report charge. The randomization must use no additional data. Equality in the first charge requires $`I(X_j;V,W\mid D,Y_j)=0`$. For each $D$ of positive probability its prior $p$ is a mixture of possible component priors $w$. For every $w$ used, Bayes updates of $w$ and $p$ agree at each observation possible under $w$. Every neighbor in the positive support of $p$ of a state supported by $w$ must remain in the support of $w$ with the same ratio to $p$, by cancellation of the common positive likelihood. Propagating gives $`w=C(x,p)`$ on that component, because $w$ has connected support. Thus $W$ is determined by $`D,X_j`$, proving $`I(Z_j;D\mid X_j)\ge I(Z_j;W\mid X_j)`$. This comparison does not cover redesigned report kernels or arbitrary auxiliary changes.

## Upgrade and obstruction

Suppose for **every sufficiently large** $k$ one can take a length $`n=mk`$ exact-margin witness and an order such that as $k$ increases,

```math
\Delta/m\to0,\qquad a\le nR+o(n),\qquad a+c+L\le n(R+S)+o(n). \qquad (3)
```

Then $`R,S`$ are achievable with vanishing mean report TV. Indeed at every length $k$ the extracted law has the required budgets and by (2) and Pinsker the TV defect tends to zero. Apply the [slow repetition construction](i20-coins-zeroexponent-defect.md#vanishing-tv-sufficiency) at `2c59b4fe8`. It pays for the auxiliary, so the use of outside data in its definition incurs no uncounted resource.

Now assume the exponent vanishes but the rates are unachievable. There must be some $`\eta\gt0`$ and infinitely many $k$ such that **every** exact-margin witness at a multiple $`n=mk`$ with

```math
\Delta/m\le\eta,\qquad a/n\le R+\eta,\qquad (a+c)/n\le R+S+\eta/2
```

satisfies $`L/n\gt\eta/2`$ for every fixed order and partition. Otherwise use successively smaller tolerances on increasing ranges of $k$ to obtain (3). For each such $k$ these tests are nonvacuous at all sufficiently large multiples by the zero-exponent criterion. Thus one bad split cannot suffice to separate rates.

One sufficient condition to bound (1) is

```math
L\le\sum_{j=1}^m I(Z_j;Y_{\gt j}\mid X,U,Z_{\lt j}). \qquad (4)
```

Indeed conditioning on $`V_j`$ and the fixed index reveals $W$ given $`X_j`$. Further condition on the whole input and earlier reports, and then subtract the resulting bounds from the entropy chain for $Z$. Thus reuse of past observations is unconstrained. The right side can itself overestimate the obstruction.

## Two controls

**Uninformative observation.** Let each $`Y_i`$ be an independent fair bit, let the inputs be iid and let the target be fresh fair bits. With constant $U$, use a reversed permutation of the observation bits as reports. The law is exact. In the natural singleton order the right side of (4) is $`\lfloor n/2\rfloor`$ bits, and keeping the entire history as the auxiliary also loses this much report entropy. Every posterior component is the original input prior, so (1) gives zero loss. This is why the component reduction matters.

**The six-state pair.** Use independent repetitions at the uniform prior of [the exact two-site law](i20-coins-seed-region.md#a-pair-of-sites) at `8f3c7999a`. Each hidden state consists of a sign and one of three indices, revealed with probability one half and otherwise blanked. The pair auxiliary is a noisy product of its two signs. The all-blank observation gives connected support, hence $W$ is simply the selected posterior. Let $`w=1/4,\theta=1/5,\delta=3/50,e=6/125,p=w-\theta\delta`$. Define $`H_e(v)`$ in **bits** as the entropy of $`(v,1-v-e,e/2,e/2)`$. A singleton posterior is either uniform or identifies a favored sign with posterior probability $`(1+\theta)/2`$, leaving the index uniform. In the latter case write $t$ for the product of the favored and actual signs. It has mean $`\theta`$ at each input.

For **every fixed singleton order**, a random selected site has the following three possibilities.

| Site in its own pair | Weight | Posterior | Wrong-sign probability given input and posterior within case |
|---|---|---|---|
| Earlier, partner blank | $`1/4`$ | Uniform | $w$ |
| Earlier, partner revealed | $`1/4`$ | Biased | $`w-2t\delta`$ |
| Later | $`1/2`$ | Biased | $`w-t\delta`$ |

The other pairs add no information. In the first case the two-blank rule has fair individual signs. In the second case the blank-site bias is $`4\delta`$ conditional on a blank here and reveal there, averaged over the partner's report. The own blank probability is one half. In the third case the partner's input is given but its observation is averaged, giving the original single-site row at fixed sign product. In all cases the own index output probability is $e$ with equal splitting over the permitted alternatives. The second and third cases yield the **same** posterior for each favored sign and have the same conditional weight ratio even given the selected input. Hence

```math
H(Z_j\mid X_j,W)=\tfrac14 H_e(w)+\tfrac34\,\mathbb E_t H_e(w-4t\delta/3).
```

The wire remains $`\tfrac38(1-h_2(3/5))`$ bits per site. The sum cost after splitting is this wire plus $`H_e(p)`$ minus the displayed entropy. If the blocks are instead intact pairs, the posterior identifies the pair auxiliary and no more, so (1) gives zero. The [rational replay](i20-coins-zeroexponent-order.py) bounds both costs using the original pair table and yields

```math
0.0248060\lt(a+c)/n\lt0.0248061,\qquad 0.0296309\lt(a+c+L)/n\lt0.0296311,\qquad L/n\gt0.0048249
```

for singleton extraction. The [independent one-site optimization](i20-check-pair.md) at `99de9eabf` allows redesign and still needs more than $`0.028068`$ in a single site. This example has actual vanishing-error codes at zero seed and wire $`0.025`$. It isolates the cost of splitting the witness without showing a rate separation.

SYNTH is testing a separate obstruction for a fixed family of witnesses in `i20-synth-boundary`. That test uses the singleton loss here with one copy of the pair law per edge of a graph and the same component map. No conclusion about redesigned auxiliaries is imported from that test.

**Verification.** The Python replay also checks 720 orders of three pairs. [Lean](i20-coins-zeroexponent-order.lean) checks the entropy accounting and tolerance implications algebraically. The [component argument](i20-coins-regular-endpoint.md#what-the-posterior-determines) uses the propagation lemma at `d8c40627c`. Only `propext`, `Classical.choice` and `Quot.sound` occur in the Lean checks. The probability and limiting arguments are handwritten. Independent review and priority remain open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-zeroexponent-order.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-zeroexponent-order.lean)
```
