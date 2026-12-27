# Adaptive reads near the random access rate

[Prospective test](prediction.md) · [Previous cost bounds](../sb-noise/proof.md)

**Result.** For each $`0\lt\eta\le 1/20`$ let $`T_m(\eta)`$ be the least worst-path number of reads for the singleton experiment with report cap $`q=\lfloor m(R+\eta)\rfloor`$, where $`R=1-H_2(1/3)`$ and $`H_2`$ is binary entropy in bits. Assign infinite cost if infeasible. Then

```math
\begin{aligned}
t(\eta)&=\lim_{m\to\infty}T_m(\eta)/m,\\[0pt]
2\log_3\!\left(\frac{1}{64\exp(2)(\ln 2)\eta}\right)
&\le t(\eta)\le 2\left\lceil\log_3(8/\eta)\right\rceil .
\end{aligned}
\qquad (1)
```

In particular $`t(\eta)=2\log_3(1/\eta)+O(1)`$ as $`\eta\downarrow 0`$. The logarithmic prediction survives adaptive allocation. The constant number of reads per coordinate at order $m$ storage in the earlier ticket does **not** hold uniformly down to the minimum asymptotic rate.

Each chosen coordinate read succeeds independently with probability $`3/4`$. The observer has free local computation and public and private coins. The reader gets the public coins, one fixed-length report including all control, and then the requested coordinate. The error is at most $`1/3`$ for **each** word and coordinate fixed before the coins. Only one answer is required. No transcript reaches the reader. The lower bound below also charges the expected number of reads under a uniform word for protocols with a finite cap.

## A finite converse from Hamming distance

Use an independent uniform input $X$ and couple the reader's hypothetical outputs on the $m$ possible questions into one vector $Y$. Preselect any needed independent random tapes, including all decoder tapes. There is no assertion of joint success. The marginal guarantee gives $`\mathbb E d(X,Y)\le m/3`$ for Hamming distance $d$. For fixed tapes the decoder has at most $`2^q`$ possible output vectors, collected in $C$. Thus

```math
\mathbb E[2^{-d(X,Y)}\mid\text{tapes}]
 \le \sum_{y\in C}\mathbb E[2^{-d(X,y)}\mid\text{tapes}]
 \le 2^q(3/4)^m .
\qquad (2)
```

The **same** moment can be evaluated from the other end. Let $Z$ contain the tapes and entire acquisition path, used for analysis only. Conditional on $Z$ the chosen coordinates and stopping decision are already determined by the preceding replies. The likelihood of the path factors by coordinate, so the posterior of $X$ is a product. This remains true with arbitrary adaptive scheduling and is generally false given only the report. All random choices can be treated as a distribution over finitely many trees and output maps at fixed finite depth.

Set $`p_i=\Pr[X_i\ne Y_i\mid Z]`$. The vector $Y$ is fixed given $Z$. Consequently

```math
\mathbb E[2^{-d(X,Y)}\mid Z]=\prod_i(1-p_i/2).
```

Taking natural logs of (2) after averaging over tapes and using Jensen gives

```math
q\ln 2+m\ln(3/4)\ \ge\ \sum_i\mathbb E\ln(1-p_i/2).
```

For $`0\le p\le 1`$ the following strict improvement over the chord measures residual uncertainty.

```math
\ln(1-p/2)\ \ge\ -p\ln 2 + p(1-p)/16 .
\qquad (3)
```

Indeed, subtract the right side. The difference vanishes at both endpoints and has second derivative $`-(2-p)^{-2}+1/8\lt 0`$. Since $`\sum_i\mathbb E p_i\le m/3`$ and $`R\ln 2=\ln(4/3)-(\ln 2)/3`$, this proves

```math
(q-mR)\ln 2\ \ge\ \frac1{16}\sum_i\mathbb E[p_i(1-p_i)] .
\qquad (4)
```

The variance in (4) is unchanged if the decoder flips its answer. It is the posterior variance of the input bit given the **full** record. Concentrating the permitted reconstruction errors on weak coordinates cannot make this term disappear.

## How much posterior uncertainty survives

Let $`\ell_i`$ be the absolute posterior log odds, $`b_i=|1-2p_i|`$ the absolute bias, and $`N_i`$ the number of reads at $i$. Regardless of the decoder,

```math
p_i(1-p_i)=\frac{\exp(-\ell_i)}{(1+\exp(-\ell_i))^2}
 \ge \frac14\exp(-\ell_i),\qquad
(1-b_i)\ell_i = \frac{2\ell_i}{1+\exp(\ell_i)}\le 2 .
```

By [the preceding signed-odds identity, (1)](https://github.com/amcnamara/research-complexity/blob/66d8c5ba3576b0421f23155bc7e284fe23dda9b2/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-noise/proof.md#from-an-adaptive-transcript-to-the-same-tolerances-for-every-question),

```math
\mathbb E[b_i\ell_i]=\tfrac12(\ln 3)\mathbb E N_i .
\qquad (5)
```

For clarity, sign the log odds towards the true bit. Each correct read adds $`\ln 3`$ and each incorrect read subtracts it. The decision to read $i$ is made before the fresh flip. Conditional on the truth and the past, the mean increment on that read is $`(\ln 3)/2`$. Pad halted paths by null steps and sum. Given $Z$ the conditional expectation of the signed total is $`b_i\ell_i`$, proving (5).

For $`t=m^{-1}\mathbb E\sum_i N_i`$, average over histories and a uniform coordinate in Jensen's inequality for the exponential. By (4) and (5),

```math
\eta\ln 2\ \ge\ \frac{\exp(-2)}{64}\,3^{-t/2}.
\qquad (6)
```

The maximum read count is at least $`mt`$. This proves the lower side even before taking the limit. Substituting the largest possible log odds after each read for their signed average would lose the factor two in (1).

## Simultaneous protocol with a hard cap

**Acquire.** Let $`L=\lceil\log_3(8/\eta)\rceil`$. Work through the coordinates in a fixed order. On one coordinate stop as soon as the absolute difference between its counts of zeros and ones reaches $L$. Estimate by the majority at that time. Consider first the process without a global cap. The error for either bit is

```math
e_L=(1+3^L)^{-1}\le\eta/8 .
```

Under uniform prior each stopped path gives these posterior error odds by the likelihood ratio, and symmetry gives the same error on both inputs. The stopping time $`\tau`$ has finite second moment for fixed $L$. In every block of $`2L`$ additional reads the event of all correct replies forces stopping and has probability $`(3/4)^{2L}`$. The correct-minus-incorrect walk has drift $`1/2`$ and final displacement $`\pm L`$. Summing its expected increments until stopping, justified by this tail bound, gives $`\mathbb E\tau=2L(1-2e_L)\lt 2L`$. This is the standard sequential likelihood-ratio test. Compare [Gu and Xu v2, Lemma 13](https://arxiv.org/pdf/2302.12440v2#page=7).

Now stop the **whole** procedure at $`2Lm`$ reads. If it would need another read, output a fixed legal report with no extra flag. The uncapped coordinate times are independent with the same law for every fixed word. By Chebyshev the probability of exceeding the cap tends to zero as $`m\to\infty`$ for fixed $`\eta`$, uniformly in that word. Take $m$ large enough that this probability is at most $`\eta/16`$.

**Compress.** Use covering radius $`r=\lfloor mD_0\rfloor`$ with $`D_0=1/3-\eta/4`$. On $`[D_0,1/3]`$ the derivative of binary entropy is at most two, hence $`1-H_2(D_0)\le R+\eta/2`$. There is a public list of exactly $`2^q`$ words whose balls of radius $r$ cover the cube for all sufficiently large $m$. Indeed the volume $V$ is at least $`2^{mH_2(r/m)}/(m+1)`$ by taking the most likely count of a binomial with parameter $`r/m`$. For independent uniform centers the probability of any uncovered word is at most

```math
2^m\exp(-2^q V/2^m).
```

This tends to zero even with the floor in $q$, since $`q+\log_2 V-m\ge m\eta/2-O(\log m)`$. Fix a good list. It is input independent and can be chosen by exhaustive search under free local computation.

**Make the guarantee pointwise.** Independently permute the estimated word uniformly and add a uniform mask modulo two using public coins. Send the $q$-bit index of a covering center, with a deterministic tie rule. Undo the mask and permutation at the reader. For any fixed estimate, the masked word is uniform independently of the permutation. Thus for any specified original position the chance of a compression error is at most $`r/m`$, even conditioned on the completed acquisition. The reader uses no information about the individual stopping times. A uniform permutation is a finite public choice. If only a bounded number of fair coins is allowed, round that finite law to a dyadic distribution within total variation $`\eta/16`$.

Couple to the uncapped walk. For any fixed word and position, the error is at most $`e_L+\eta/16+D_0+\eta/16\le 1/3`$. This one protocol uses the exact report cap and at most $`2Lm`$ reads on **every** history, including aborted histories.

**Existence of the limit.** For fixed slack, all sufficiently large lengths are now feasible. Concatenating two protocols adds read caps and fits the joint floor since the sum of the two floors is at most the floor of the sum. The reader knows the fixed split, and only the requested block needs to be correct. For any feasible length $a$, tile large words by copies of length $a$ leaving a remainder between a fixed feasibility threshold and that threshold plus $`a-1`$. The remainder costs a bounded number of reads for fixed $a$ and slack. The limsup of the normalized optimum is at most $`T_a(\eta)/a`$. Taking the infimum over feasible $a$ gives the limit and (1). No uniform convergence in a jointly shrinking slack is asserted.

## What adaptation changes

For comparison, fix the entire schedule before observing replies, allowing random schedules and arbitrary use of **all** replies in compression. The limiting optimum in this model satisfies

```math
t_{\mathrm{fixed}}(\eta)\sim
\frac{\ln(1/\eta)}{\ln(2/\sqrt 3)} .
\qquad (7)
```

Here is a check that the leading constants differ. Put $`\rho=\sqrt 3/2`$. After $n$ independent reads the mean optimal bit error under a fair prior is half the sum of the smaller of the two likelihoods over reply strings. The geometric mean of the likelihoods summed over those strings is $`\rho^n`$, so error is at most $`\rho^n/2`$. At a central count there are at least $`2^n/(n+1)`$ strings. The ratio of the larger to smaller likelihood is at most three there. Thus mean error is at least $`\rho^n/(2\sqrt3(n+1))`$. Conditional variance is at least half the smaller posterior probability. Within the unconditional variance sum in (4), evaluate each expected variance by conditioning on the schedule and then averaging over replies. Since $`\rho^x/(1+x)`$ is convex decreasing on $`x\ge0`$, Jensen gives $`\eta\ln2\ge\rho^t/(64\sqrt3(1+t))`$ for mean reads per bit $t$. This argument would fail for counts selected using the replies. Conversely use $`\lceil\ln(8/\eta)/\ln(1/\rho)\rceil`$ reads per bit and symmetric majority with fair ties, then the same compression. The two bounds and the same concatenation argument prove (7).

The construction and converse are hand deductions. They concern singleton questions with independent coordinate flips and a fixed report. They do not charge computation or limit private workspace during acquisition.
