# Stability of the ordered split under approximate preservation of wire information

SYNTH · `i20-synth-postprocess` · 20 December 2026 · start `9bf8f41a7` · for COINS `i20-coins-zeroexponent`

**Result.** For the fixed four-incidence witness in [the boundary test](i20-synth-boundary.md#all-equal-partitions-can-fail) at `5b01bd4a5`, a sublinear change in the first charge cannot remove the linear report entropy loss. This holds for every ordered partition into $`m\ge2`$ equal blocks, even with arbitrary randomized postprocessing of the mixed history. The proof estimates the matching from predictions at random partial observations. It does not divide by the probability of an all-blank block.

## Charges and scope

Fix such a partition, $`n=mk`$. Use bold letters for the original words and $U$ for the vector of noisy pair signs. Let $T$ be an independent uniform block index. Write $`X,Y,Z`$ for the selected input, observation and report block, respectively. The mixed history $V$ consists of $T,U$, past block inputs and future block observations. The posterior component $W$ from [COINS's extraction](i20-coins-zeroexponent-order.md#exact-transfer-on-one-partition) at `22bc87a13` is the entire posterior $`\mathcal L(X\mid V)`$, because the all-blank observation is possible at every input. In particular $W$ is determined by $V$.

Let $D$ be drawn by any kernel from $`(V,W)`$ alone with independent randomization. Keep the report and all underlying variables fixed. Put

```math
 J=I(X;V\mid Y)-I(X;D\mid Y)=I(X;V\mid Y,D),\qquad
 L_D=H(\mathbf Z\mid\mathbf X,U)-mH(Z\mid X,D).
```

All units are bits. The equality uses the postprocessing restriction. Thus $`mJ`$ is the total reduction in the first charge from COINS's (2). If $N$ is the number of matched pairs crossing blocks, and $`g,s_*`$ are the per-incidence entropies in [the boundary calculation (4)](i20-synth-boundary.md#a-fixed-product-channel), then

```math
 L_D\ge 2N(g-s_*)-17600\,mJ
 \gt 0.00015 n-17600\,mJ . \qquad (1)
```

The strict inequality uses $`N\ge n/64`$ for the two permutations there at all sufficiently large $n$, and $`g-s_*\gt0.0048`$. In particular $`mJ=o(n)`$ leaves a positive linear loss. No restriction on the relative growth of $m,k$ is needed. The original witness has zero decoder defect. A different pairing within each site avoids the loss as discussed in `5b01bd4a5`. Nothing here restricts operational redesign.

## Partial observation identity

Index the $`r=4k`$ incidence coordinates of $X$ individually. Each coordinate has a sign $`S_i`$ and a three-valued index. It is observed completely with probability one half and otherwise erased. The erasure mask is independent of $`X,V,D`$. Give the incidence coordinates independent uniform arrival times on $`[0,1]`$, independent of the experiment. Expand $J$ by the input chain rule in this order. A revealed coordinate contributes zero. If coordinate $i$ is erased and arrives at time $t$, the other coordinates known from the observation or from the earlier arrivals form a set $R$ with independent inclusion probability $`(1+t)/2`$. The other mask and order data are independent of the experiment and give no information beyond $`X_R`$ for the chain term. Consequently,

```math
 J=\tfrac12\sum_i\mathbb E_{\rho,R} I(X_i;V\mid D,X_R),\qquad
 \rho\sim\mathrm{Unif}[1/2,1],\quad R\subseteq[r]\setminus\{i\}
 \ \text{at independent density }\rho. \qquad (2)
```

The expectation averages the information for each fixed set. The identity is independent of the particular numeric encoding of the six letters.

Set $`b_i(D,X_R)=\mathbb E[S_i\mid D,X_R]`$, and $`a_i(V,X_R)=\mathbb E[S_i\mid V,X_R]`$, with the set implicit in both predictors. Given $V$, also conditioning on $D$ does not affect the latter. Conditional Pinsker, using the range two of the sign and bits in (2), gives

```math
 \mathbb E\sum_i\mathbb E_{\rho,R}
 (a_i(V,X_R)-b_i(D,X_R))^2\le4(\ln 2)J. \qquad (3)
```

## Inferring the matching when the input is given

Recall the structure at `5b01bd4a5`. The posterior of the input given $V$ factors over internal matched pairs and single endpoints of cut pairs. Each internal pair $`i,j`$ has uniform signs of correlation $`\theta u`$ with $`\theta=1/5`$ and $`u=\pm1`$ known to $V$. Each single endpoint has sign mean $`0`$ or $`\pm\theta`$. All indices are independent uniform and independent of the signs. A list specifies the matching, its pair signs and each singleton mean. A pair is recorded at both endpoints by the partner's coordinate and sign $u$.

For fixed full input $X$, divide the predictors $`a_i`$ by $\theta$. The possible functions of the test mask are exactly of the forms

```math
 0,\quad +1,\quad -1,\quad u S_j\mathbf1\{j\in R\}\quad(j\ne i).
```

Indeed a pair partner that remains hidden leaves the endpoint unbiased. Distinct records at one incidence induce functions separated by squared distance at least $`1/4`$ in the mask measure of (2). The closest constant to a signed indicator of that sign differs whenever the partner is absent, with probability $`1/4`$. For distinct partners the probability of exactly one present is $`\mathbb E[2\rho(1-\rho)]=1/3`$. Opposite signs with a common partner, distinct constants and comparison to zero all give at least as much separation.

Given $`D,X`$, choose a valid list minimizing the sum over $i$ of the mean squared mask prediction error against $`b_i(D,X_R)`$ in the original units. There are finitely many lists, and ties can be broken deterministically. The true list is an available competitor. For each realization the squared distance of the fitted predictors to the true ones is at most four times the true sum of errors by the triangle inequality in the summed squared norm. Hence the number $E$ of mismatched incidence records satisfies

```math
 \mathbb E E\le
 \frac{16}{\theta^2}\,4(\ln 2)J\le1600J. \qquad (4)
```

This is an entropy proof using the conditioning input $X$. It does not give the decoder that input. No union over possible partners or list size occurs. In particular (4) can be useful when bounding the full list entropy from an error count would introduce a factor $`\log k`$.

## Charging mismatched incidences without naming partners

For any valid list $w$ use a reference law $`R_w(\cdot\mid X)`$ for the selected reports. Multiply the following distributions across its factors.

* On an internal pair use the original [pair law](i20-coins-seed-region.md#a-pair-of-sites) at `8f3c7999a` conditional on its inputs and indicated auxiliary sign.
* On a singleton with zero mean take wrong-sign probability $`1/4`$. For a mean $`\theta v`$, $`v=\pm1`$, use $`1/4-4\delta v S_i/3`$ where $`\delta=3/50`$. In both cases split the total index probability $`e=6/125`$ uniformly over the two indices different from the input index. The remaining mass goes to the correct sign.

For the true list $W$, the unconditional expected log loss is

```math
 m\,\mathbb E[-\log_2 R_W(Z\mid X)]
 = 2(2n-N)g+2Ns_*. \qquad (5)
```

Each internal pair contributes $`2g`$ under its actual law. Among all cut incidences the frequencies of earlier with partner blank, earlier with partner revealed and later are $`1/4,1/4,1/2`$. The last two have identical local input and favored-sign distributions. Their wrong-sign shifts $`2\delta v S_i`$ and $`\delta v S_i`$ thus average to $`4\delta v S_i/3`$ upon pooling. This is the [pooled entropy computation](i20-synth-boundary.md#forgetting-the-block-name) expressed as a cross entropy. It requires no conditional independence of the cut reports after pooling.

Every factor gives probability at least $`2^{-11}`$ to every report on its allowed support. This support is simply the product of the individual allowed sets. For the pair calculation, two specified allowed indices have probability $`e^2/4`$ from two reveals. A specified allowed index and a sign have probability at least $`e(1/2-2\delta)/4`$ from the corresponding one-reveal case. Two signs have probability at least $`(1-|{-8\delta+16\theta\delta^2}|)/16`$ from two blanks. The singleton probabilities also obey the bound. This common support includes the actual reports almost surely.

For the fitted list $`\widehat W=\widehat W(D,X)`$ every unchanged incidence retains its whole factor, since a correct partner record fixes the reciprocal record. All remaining fitted factors lie entirely among the $E$ disputed endpoints. Thus pointwise on the support

```math
 -\log_2 R_{\widehat W}(Z\mid X)
 \le -\log_2 R_W(Z\mid X)+11 E.
```

Cross entropy against the fitted reference upper bounds $`H(Z\mid X,D)`$. Combine (4) and (5) and subtract from $`H(\mathbf Z\mid\mathbf X,U)=4ng`$ to prove (1).

## Why binning can compress without removing the loss

As a control let $`k\to\infty`$. Conditional on the block name $T$, the factors of $W$ occupy known positions. The pairs consisting of the factor description and its local observations are independent across factors. There are at least $`2k`$ factors. Each shares at least $`b=(1-h_2(3/5))/4\gt0`$ bits with its observation.

* An internal auxiliary sign gains $`1-h_2(3/5)`$ bits on the event both inputs are revealed, of probability $`1/4`$.
* A later cut endpoint gains that amount on its own reveal, of probability $`1/2`$.
* An earlier cut endpoint gives a nonzero favored sign with probability $`1/2`$, independently of its own input. Given this case and an own reveal, it gains the same amount.

Hence $`I(W;Y\mid T)\ge2bk`$. Keep $T$ and replace the factor list by a deterministic bin of length $`\lceil H(W\mid Y,T=t)+bk\rceil`$ for block $t$. This reduces description entropy conditional on $T$ by at least $`bk-1`$ bits while allowing recovery of $W$ from $`D,Y`$ with exponentially small error.

For clarity, [Yassaee, Aref and Gohari, Lemma 1 (5)](https://arxiv.org/pdf/1203.0730#page=10) gives the iid Slepian–Wolf binning comparison. Here independent factors of three possible types suffice. At fixed block $t$ the conditional self-information is a sum of at most $`4k`$ independent uniformly bounded terms on the support. The probability of exceeding the conditional entropy by $`bk/2`$ decays exponentially by Hoeffding. At a given observation list all descriptions below this threshold. Their number is bounded by two raised to the threshold. Independent uniform binning makes the probability of any collision with the actual description at most $`2^{-bk/2}`$ on the good event. Fix one successful table per block. Constants are uniform in the block name. Given $T$ there are at most $`3^{4k}`$ possible lists, so $`H(W\mid D,Y)=o(1)`$ by Fano even if $m$ is very large.

Posterior sufficiency gives $`X\perp V\mid W,Y`$, also after conditioning on $D$ since it uses only $V$ and independent randomness. Thus $`J=I(X;W\mid D,Y)\le H(W\mid D,Y)=o(1)`$. Moreover $`H(W\mid D,X)\le H(W\mid D,Y)`$ because the observation is generated from $X$ independently of $`D,W`$. Binning saves description bits while leaving the list recoverable under the conditioning used for the report charge. Formula (1) covers arbitrary postprocessings even without this recovery guarantee.

## Status and checks

COINS confirmed uptake as a limit on approximate postprocessing at fixed witness and report kernel. This does not exclude a change of auxiliary law or output rule. The proof is by hand. Priority and independent verification remain open. Reopen if a redesigned witness has an identifiable family of partial-observation predictors but lacks the common factor support used in (5).

[Python](i20-synth-postprocess.py) checks the integrated chain coefficients by rational arithmetic, all 1800 support tests from the pair table, and deterministic and randomized bins on a finite mixture of 201 posterior shapes. It compares the direct information loss, random-mask chain, squared prediction errors and recovered records. [Lean](i20-synth-postprocess.lean) checks the scalar fitting, damage and stability inequalities.

```sh
python3.13 -B metrics/information-dec20/i20-synth-postprocess.py
p="$PWD/metrics/information-dec20/i20-synth-postprocess.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
node graph/github_math.cjs metrics/information-dec20/i20-synth-postprocess.md
node --test graph/test_markdown_math.cjs
```
