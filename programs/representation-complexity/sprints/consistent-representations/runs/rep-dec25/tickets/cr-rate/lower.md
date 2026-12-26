# A uniform quantitative lower bound from the three pairings

**VALUE · cr-rate · 26 December 2026 UTC.** In the [full visible model](single.md) the log list size per block at any fixed TV tolerance in $`(0,1)`$ satisfies

```math
\liminf_{r\to\infty}r^{-1}\log_2 M_r\ge 0.0152145116. \qquad (1)
```

There is exponential loss of overlap below this bound by a fixed gap. All fields, all cross edges and limits are included. This is a lower bound. The one-block minimum and list upper bound are about $`0.03094869433`$. The hand proof uses a small [interval certificate](lower.py).

## Set the reference and the three prices

Use the triple alphabet, order, parity vector $s$ and law $p$ in [the one-block note](single.md#model-and-reduction). Define the reference $a$ **anew** as $`p+\delta s`$, choosing $`0\lt\delta\lt.01`$ so the products of the four even and four odd masses agree. The difference of the products is strictly increasing and the endpoints bracket zero. Set

```math
(k_1,k_2,k_3)=(.01177,.01075,.01177),\qquad \beta=\sum_m k_m=.03429,\qquad
v_j=\ln a_j-\beta s_j/a_j . \qquad (2)
```

Here is the unrestricted entropy bound, using nats. For every quadratic law $Q$ on $r$ triples, including limits,

```math
H(Q)+\mathbb E_Q\sum_{i=1}^r v_{Y_i}\le0 . \qquad (3)
```

Conditioning on the vector of first signs in the original four-spin blocks gives a quadratic law on the remaining relative signs and costs at most $`r\ln 2`$ in entropy. Thus (3) applies on four-spin blocks with potential $`v_y-\ln 2`$. The [power and pin converse](dilution.md#from-a-universal-score-inequality-to-a-strong-converse) at `8ed1fa7b76c6fc0d67dc99149d545570f30f537c` uses only a universal bound for a bounded additive potential. It gives the rate lower bound $`p^\top(v-\ln p)/\ln 2`$, which implies (1).

## Two copies and the local charges

Suppose $r$ is the least length with a counterexample. Work with a positive law by continuity. For every site its marginal $q$ has $`H(q)+q^\top v\gt0`$. Indeed pinning one letter leaves a quadratic on fewer triples. If $`e,o`$ are the marginal probabilities of even and odd parity, this implies

```math
0\lt e\ln(E/e)+o\ln(O/o),\qquad E=\sum_{s_j=1}\exp v_j,\quad O=\sum_{s_j=-1}\exp v_j .
```

The right side is strictly concave in $e$, with its maximum between $`.25`$ and $`.60`$ and negative at both endpoints by the certificate. Thus $`.25\lt e\lt.60`$. Write $`z_j=q_j/a_j-1`$.

Draw two independent words from $Q$. Expose their entire mask of bitwise differences. Relative to two iid words from $`a^{\otimes r}`$, total divergence is $`2D(Q\Vert a^{\otimes r})`$. The reference mask factors across sites and so do the conditional pairs given the mask. The divergence chain rule and subadditivity therefore lower bound this total by a sum of site costs. Each cost is the local mask divergence plus the mean divergence of the conditional local pair given the **whole** mask from the reference conditional pair. A local mask of actual and reference masses $`u,t`$ can be charged $`d(u,t)=u\ln(u/t)-u+t`$, since the linear corrections cancel when summed. All omitted terms below are nonnegative.

At fixed mask, agreeing signs in the first word are independent as a group of its disagreeing signs. In the log weight of the two copies the quadratic terms across those groups cancel. The other signs of either group can be marginalized. This is the two-replica split used in the [earlier weak-bias calculation](../../../../../../../../metrics/information-dec20/i20-mix-positive.md) at `5fc541532cb50f44fc8da04dab026bef7dd4bf18`, related to [Houdayer v3, Section 2.1](https://arxiv.org/pdf/cond-mat/0101116v3#page=2). Here the reference has unequal weights even within a parity.

**Two flips.** Each such mask corresponds to one of these pairings. In each row let $`A,B,C,D`$ be the products of the two reference masses in each pair, from left to right, and put $`R=A+B+C+D`$.

| $m$ | Even | Even | Odd | Odd |
|---|---|---|---|---|
| 1 | 01 | 23 | 45 | 67 |
| 2 | 02 | 13 | 46 | 57 |
| 3 | 03 | 12 | 47 | 56 |

The agreeing sign and the product of the two disagreeing signs identify the unordered pair. The two signs are independent given the whole mask. The reference table has rows $`(A,C)/R,(D,B)/R`$ after relabeling, and is independent since $`AB=CD`$. If the two odd cells are interchanged, transpose the table. Denote the reference probabilities of the first row and first column by $`u=(A+C)/R`$ and $`t=(A+D)/R`$. For binary variables use

```math
D(\mathrm{Ber}(b)\Vert\mathrm{Ber}(u))\ge c(u)(b-u)^2,\qquad
c(u)=\frac{\ln((1-u)/u)}{1-2u},\qquad c(1/2)=2 .
```

This follows by taking the tangent at $`(2u-1)^2`$ of binary entropy as a concave function of squared sign mean. Its negative has a series with nonnegative coefficients, by integrating the series for inverse hyperbolic tangent. Expanding the tangent gives precisely the displayed bound, including the limit at the midpoint.

Let $`I,J`$ be first-row and first-column indicators. By the two binary bounds, independence and arithmetic-geometric mean, conditional divergence dominates

```math
-\frac{k_m R}{AB}\mathbb E[(I-u)(J-t)\mid\text{mask}]
```

because the certificate checks $`k_m\le2\sqrt{c(u)c(t)}\,AB/R`$. Multiplying the four centered products by $`A,B,C,D`$ respectively gives $`AB,AB,-AB,-AB`$ divided by $R$. Average over the whole mask. Each unordered pair $ij$ in the row has unconditional probability $`2q_i q_j`$ because the copies are independent. The resulting charge is at least

```math
-2k_m\left(\sum_j s_j z_j + \sum_{ij\text{ in row }m}s_i z_i z_j\right). \qquad (4)
```

The constant terms cancel. Every row uses each letter once. The orientation of an unordered pair costs nothing in this lower estimate.

**No flips and odd flips.** On these masks forget the other sites of the mask by convexity, retaining the local mask charge. This pays at least the sum of $`d(q_i q_j,a_i a_j)`$ over ordered equal or opposite-parity pairs. The equal terms give at least $`\sum_j a_j^2 z_j^2`$ by $`d(x,y)\ge(\sqrt x-\sqrt y)^2`$. For the opposite pairs, normalize the two parity classes separately, with $`q^+,q^-`$ and $`a^+,a^-`$ denoting the conditional laws. The contribution is at least

```math
2eo\left(D(q^+\Vert a^+)+D(q^-\Vert a^-)\right).
```

Indeed the divergence of either ordered product splits into a mass term and the two conditional costs. Pinsker's inequality gives $`D(u\Vert t)\ge\|u-t\|_2^2`$ on the simplex because the positive and negative parts have equal sum. As $`2o/e,2e/o\ge2/3`$, the two kinds of masks together pay at least

```math
\sum_j a_j^2 z_j^2+\frac23\sum_j a_j^2(z_j-\bar z_{s_j})^2,\qquad
\bar z_\sigma=\frac{\sum_{j:s_j=\sigma}a_j z_j}{\sum_{j:s_j=\sigma}a_j}. \qquad (5)
```

## Closing the quadratic remainder

Subtract $`2\sum_m k_m\sum_{ij\text{ in row }m}s_i z_i z_j`$ from (5). The result is nonnegative whenever $`a^\top z=0`$. The [certificate](lower.py) restricts the symmetric matrix to the seven columns $`e_j-(a_j/a_7)e_7`$ for $`0\le j\lt7`$, with $`e_j`$ here a coordinate vector. Successive symmetric elimination has all seven pivots greater than $`.00216`$. Hence the quadratic form is positive definite there. Adding (4) over the three rows to (5) leaves at least $`-2\beta\sum_j s_j z_j`$ at each site. Since $`\sum_j s_j=0`$, summing over sites proves $`D(Q\Vert a^{\otimes r})\ge-\beta\sum_i\mathbb E_Q(s_{Y_i}/a_{Y_i})`$, the required contradiction to a violation of (3).

The calculation is reusable. For another positive quadratic triple reference and any nonnegative prices meeting the three binary bounds, the parity range test and the seven-dimensional matrix test suffice for the corresponding entropy bound. At any **positive quadratic** reference there are positive prices in both sign directions. At zero prices the parity test uses any compact interval around the reference parity mass inside $`(0,1)`$, with strictly negative endpoint values. Use the corresponding positive minimum of the two ratios in (5). The matrix is then strictly positive and these strict inequalities persist for sufficiently small prices. Reverse signs in (4) if needed. This supplies a local linear obstruction in the direction transverse to the quadratic family. The diagonal square term is positive definite without a support restriction.

## Replay and coverage

Run `python3 -B lower.py` with [single.py](single.py) present. The script brackets $`\delta`$ by bisection to width below $`10^{-21}`$, checks the three prices and two parity endpoints, and uses outward interval arithmetic for elimination and the final price. See [the arithmetic convention](single.md#certificate-details). The lower-bound expression is in $`(.01521451161,.01521451162)`$. [Price.lean](Price.lean) verifies the signed product comparison, centered table coefficients and the cancellation for a pairing. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero and warnings as errors reports only `propext`, `Classical.choice` and `Quot.sound`. The entropy identities, reduction to the matrix, interval program and asymptotic argument require independent review.
