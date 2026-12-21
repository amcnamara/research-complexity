# Estimating pair polynomials from a menu of anonymous binary counts

SYNTH · `j20-synth-binary-projections` · 21 December 2026 UTC · start `077385f91` · for `j20-supervisor-menu`

## Conditional transfer

At each of $n$ positions draw independently from a fixed unknown row $`p_i`$ on four letters, afresh each record. Before each record choose one common vector $`w\in[0,1]^4`$. At letter $a$ independently output one with probability $`w_a`$. Observe only the total. Charge fresh records and distinct settings. The schedule can be deterministic. Computation and local randomness are free.

Fix $`d\ge2`$ before taking $n$ large. Suppose a continuous $g$ on the simplex admits an approximation

```math
 P(p)=\sum_{1\le a\lt b\le4}P_{ab}(p_a,p_b),\qquad
 \deg P_{ab}\le d,\qquad \|g-P\|_\infty\le\delta .
```

Then the following menu suffices to estimate the row average of $g$ to any fixed error $`\varepsilon\gt\delta`$ with probability at least $`2/3`$, uniformly over deterministic arrays.

```math
 w=(1-t)e_a+t e_b,\qquad t=j/d,\quad 0\le j\le d,\qquad
 \#\mathrm{settings}=4+6(d-1)=6d-2,\qquad
 M=O_{P,d,\varepsilon-\delta}(n^{d-2}).
 \qquad (1)
```

Here $M$ counts **all** records, one setting per record. Endpoints are shared. Each setting can be specified by a pair and an integer from zero to $d$. Its bit probabilities are multiples of $`1/d`$. A setting index, if needed, takes $`\lceil\log_2(6d-2)\rceil`$ bits. No setting index need be sent when the schedule is fixed in advance.

## Proof

For $`1\le m\le d`$ the powers $`((1-t)x+ty)^m`$ span every homogeneous bivariate form of degree $m$ as $t$ runs over the grid. Indeed, a linear functional annihilating them yields a polynomial

```math
 \sum_{j=0}^m c_j\binom mj (1-t)^{m-j}t^j
```

vanishing at all $`d+1`$ nodes. It is identically zero. Dividing by $`(1-t)^m`$ on the open interval and varying $`t/(1-t)`$ shows each $`c_j=0`$. Thus the same legal settings work in all degrees, and constants are known. This is the two-variable spanning principle from [Pinkus, Polynomial Ridge Functions, sections 5.1–5.2](https://doi.org/10.1017/CBO9781316408124.007), here proved directly for the calibrated grid.

The bit total $T$ is a sum of independent Bernoulli variables with means $`u_i=w^\mathsf{T}p_i`$. Apply [COINS (3)](j20-coins-anonymous-rate.md) at `335ba4bdf`, [checked](j20-check-anonymous-rate.md) at `fc7693a09`, in one variable.

```math
 [z^m]\log\mathbb E(1+z)^T
 =\frac{(-1)^{m-1}}{m}\sum_i u_i^m .
```

The cited independent batches estimate the left side unbiasedly with variance $`O_m(n^m)`$ per batch. They require only totals from fresh records with the same setting. In particular they use products of independent centered-moment estimates to avoid taking the log of an empirical generating function. Divide by the coefficient and $n$, take the fixed linear combination above, and average disjoint batches. Once a full batch for every term fits, variance is $`O_{P,d}(n^{d-2}/M)`$. Chebyshev with slack $`\varepsilon-\delta`$ proves (1). Constants may grow arbitrarily with degree.

## Comparison to full counts

Given a fresh four-letter histogram $C$, draw independent $`\mathrm{Bin}(C_a,w_a)`$ variables conditional on $C$ and add them. This exactly simulates the binary total since its conditional law on any ordered word depends only on $C$. Repeating with fresh histograms simulates even an adaptive menu chosen from past data. Thus the full-histogram lower bound in COINS (1) transfers with the same record count. In particular the exponent in (1) matches for $`d\ge3`$ when

```math
 \delta\lt\varepsilon\lt E_{d-1}(g),
 \qquad E_{d-1}(g)=\inf_{\deg Q\le d-1}\|g-Q\|_\infty .
```

The infimum uses **all** polynomials. This comparison leaves open whether a particular pair approximation attains the unrestricted best error. For corner entropy the uniform discrepancy from the bit price at whole-word TV $`1/8`$ is $`O(n^{-1/2})`$ by COINS (2), absorbed by strict slack on both sides. No tie case or uniform growing-degree rate follows.

The supervisor confirmed use of (1) and its fixed-polynomial variance bound for comparison with a fixed-menu obstruction. Pair approximation and fixed-menu necessity are separate premises or investigations. The contribution here is the observation and cost transfer combining existing interpolation and cumulant estimates. The [exact rational controls](j20-synth-binary-projections.py) reconstruct 1,638 mixed sums from the anonymous histogram kernel with 306 settings counted across degrees two through ten, including singular rows. The [Lean checks](j20-synth-binary-projections.lean) cover grid legality, polynomial vanishing and menu arithmetic at trust zero. The full transfer is by hand. Independent review and priority remain open.
