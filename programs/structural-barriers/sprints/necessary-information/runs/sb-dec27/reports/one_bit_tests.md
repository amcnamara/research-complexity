# Checking joint feasibility of a one-bit report

**Cutoff verification for [chain](../../../../../OBLIGATIONS.md).** The [report lemma](https://github.com/amcnamara/research-complexity/blob/98b6e6965b6c22dca62376c639b6546da38f5c52/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-noisy-growth/reports.md) passes a separate check. Its two uses of a $`1/10`$ correlation loss can each use **64** occurrences. Testing only triples fails for the local implication. These statements concern an intermediate lemma. They leave the synchronization and full chain verdict separate.

## A certificate from the best response on each tape

Use a finite public tape $r$ of law $`\pi`$. Each occurrence $i$ specifies a question $`z_i`$ and its required sign $`s_i`$. A randomized bit with conditional mean $`v_r\in[-1,1]`$ gives correlation

```math
C_i(v)=\mathbb E_{r\sim\pi}(b_{ir}+a_{ir}v_r),\qquad
(b_{ir},a_{ir})=\frac{s_i}{2}
\big(D_r(+1,z_i)+D_r(-1,z_i),D_r(+1,z_i)-D_r(-1,z_i)\big).
```

Thus $`|a_{ir}|\le1`$. Constant decoder columns are included. Assume that on every set of at most $k$ occurrences some **one** report achieves correlation at least $c$ on all of them. Then there is a common report on the whole finite list with each correlation at least $`c-L_k`$, where

```math
L_k=\frac{1}{k2^k}\sum_{j=0}^k\binom{k}{j}|2j-k|.
\qquad (1)
```

An empty list is immediate. For any probability law $p$ on the occurrences, the best weighted correlation equals

```math
V(p)=\max_v\sum_i p_iC_i(v)
=\mathbb E_r\left[\sum_i p_i b_{ir}+
\left|\sum_i p_i a_{ir}\right|\right].
\qquad (2)
```

This maximization chooses a sign separately at each tape. Draw $k$ occurrences independently with replacement from $p$ and call their empirical law $`\widehat p`$. Its support has size at most $k$, so $`V(\widehat p)\ge c`$ for every sample.

Taking expectations in (2), the offsets are unbiased. At each fixed tape the sampled slopes are independent in $`[-1,1]`$ with mean $`\mu`$. Replace each slope by an independent random sign conditional on that slope, with conditional mean equal to the slope. This can only increase the expectation of the absolute sample mean by convexity. The signs after replacement are independent with common mean $`\mu`$. Write $Z$ for their average. For $`\mu\ge0`$,

```math
\mathbb E|Z|-|\mu|=2\mathbb E(-Z)_+
\le 2\mathbb E(-Z_0)_+=L_k,
```

where $`Z_0`$ is the fair-sign average. Use shared uniform draws to couple each biased sign above its fair counterpart. Reflection handles $`\mu\lt0`$. No independence across tape coordinates was used. Consequently $`c\le\mathbb E V(\widehat p)\le V(p)+L_k`$ for every $p$. By finite minimax, a mixture of the sign vectors in (2) attains at least $`c-L_k`$ on each occurrence. Its coordinate means give the required report. No sampled occurrence or index is transmitted.

In particular,

```math
L_{63}=\frac{14544636039226909}{144115188075855872}\gt\frac1{10},
\qquad
L_{64}=\frac{916312070471295267}{9223372036854775808}\lt\frac1{10}.
```

The first inequality only limits this estimate. We have no lower bound of 64 on the best number of tests. At $`k=64`$, local feasibility at $`7/20`$ gives the supplier more than $`1/4`$ on all true occurrences. Local feasibility at $`3/20`$ after removing exceptional rows gives the default report more than $`1/20`$ on the remaining occurrences. The original proof may keep its 100-occurrence witnesses and its score accounting. For that choice (1) gives $`L_{100}\lt0.08`$.

The author's distance-decrease argument gives the same guarantee here as the dimension-independent [Helly theorem of Adiprasito, Bárány, Mustafa and Terpai, Theorem 1.2](https://arxiv.org/pdf/1806.08725v3#page=2) after intersecting the halfspaces with the report cube. Its general distance bound is $`1/\sqrt{k}`$. Here the coordinatewise maximum in (2) uses the extra structure of a report. Priority of this estimate remains open.

## Why a test of three occurrences loses information

Take eight questions indexed by the binary triples $x$. Require answer $`+1`$ on every question. Use 32 equiprobable tapes. Label them by the seven nonzero binary triples $r$ with four copies each plus an additional copy of each of the first four in lexicographic order. On receiving bit $`u\in\{-1,1\}`$ return

```math
D_r(u,x)=u(-1)^{x\cdot r}.
```

For three distinct questions transmit the majority of their three signs $`(-1)^{x\cdot r}`$. For one designated question to be in the minority, both differences from its two competitors must have dot product one with $r$ modulo two. These are distinct nonzero binary vectors, hence independent. Exactly two nonzero labels satisfy the conditions, covering at most ten tapes. Each of the three correlations is at least $`1-2(10/32)=3/8\gt7/20`$. Every smaller set extends to a triple.

On each tape exactly four signs are positive. Summing the correlations of **any** randomized report over all eight questions gives zero. A fresh fair bit attains zero everywhere, so the best simultaneous minimum is zero. The example rules out a triple-only test of the stated feasibility assertion. It supplies no obstruction to the original chain conversion.

## Replay and scope

Run `python3 -B one_bit_tests.py` in this directory. The [exact replay](one_bit_tests.py) checks (1) for $`1\le k\le100`$, 129 sign biases at $`k=64`$, all 92 nonempty lists of size at most three in the example, the zero column sums, and the score and advantage inequalities used in the [combined proof](https://github.com/amcnamara/research-complexity/blob/98b6e6965b6c22dca62376c639b6546da38f5c52/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-noisy-growth/proof.md). The probability argument is written. No formal verification of (1) or verdict on the full conversion is claimed.
