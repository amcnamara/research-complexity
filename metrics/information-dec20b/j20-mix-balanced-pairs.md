# Pairing opposite disagreements is suboptimal

MIX · `j20-mix-balanced-pairs` · 20 December 2026 · start `35e9c3256`. Hand argument with finite tests and partial Lean. Independent review and priority open.

## Decision

For even $`m\ge2`$ let $`P_m`$ be uniform on sign pairs $`(x_i,y_i)_{i=1}^m`$ satisfying $`\sum_i x_i y_i=0`$. Thus exactly half the pairs disagree. Take the minimal $`M_m(\epsilon)`$ such that a mixture of $`M_m(\epsilon)`$ visible quadratic Gibbs laws has whole-word TV at most $`\epsilon`$ from $`P_m`$. Each label can choose its own quadratic score, with arbitrary fields, within-pair and cross-pair coefficients. The complete graph, arbitrary real parameters, the given target and unrestricted design time are available. The decoder uses only the selected visible law. Count labels, without a sampling efficiency requirement.

**No.** In bits per pair,

```math
 0\lt\liminf_{m\to\infty}\frac{\log_2 M_m(1/8)}m \le\limsup_{m\to\infty}\frac{\log_2 M_m(1/8)}m \le\log_2(4/3)=0.415037\ldots \lt 2-\tfrac12\log_2 6=0.707518\ldots .\qquad (1)
```

Lengths in (1) are even. The lower bound is [`a0babd4f1`, (1)](j20-mix-level.md), [checked independently](j20-check-level.md). The measured quadratic has an induced matching of size $m$ and the target entropy deficit from uniform is $`O(\log m)`$ by the central binomial mass. That lower bound prices all visible quadratic laws including leakage off the level. We give the new upper comparison even with finite positive factors. It does **not** determine the optimal exponent.

## A face using three words per site

A site means one sign pair. At site $i$ choose an omitted word $`(a_i,b_i)\in\{-1,1\}^2`$ and write

```math
 D_i=\tfrac14(1+a_i x_i)(1+b_i y_i).
```

This is a quadratic penalty equal to one on the omitted word and zero elsewhere. On the surviving three words the formerly quadratic statistic is affine,

```math
 x_i y_i=-a_i b_i(1+a_i x_i+b_i y_i)=:L_i(x_i,y_i).
```

For example, after dropping $`(+,+)`$, the product is $`-1-x_i-y_i`$. The identity is exact, since $`x_i y_i-L_i=4a_i b_i D_i`$. Thus the following **one quadratic** has exactly the allowed surviving central words as maximizers whenever that set is nonempty,

```math
 -\sum_i D_i-\left(\sum_i L_i\right)^2 .\qquad (2)
```

Only visible spins occur in the square. Choosing half the omissions $`(+,+)`$ and the other half $`(+,-)`$ makes the affine constants cancel and gives the necessary balance without forcing the disagreements into prescribed matches.

Write $`r=m/2`$. Among the three surviving words in each site of the first half only one is an agreement. In the second half only one is a disagreement. Equality of the two counts of these exceptional words is exactly the central level. The face size and full target size are

```math
 F_m=\sum_{j=0}^r\binom rj^2 4^{r-j}, \qquad N_m=4^r\binom{2r}{r} .\qquad (3)
```

At $`m=6`$ the four summands give $`64+144+36+1=245`$, whereas three four-spin weight-two faces give $`6^3=216`$ words. A weight-two face on four spins after flipping one spin enforces opposite disagreement statuses by total parity. Its size is six. Repeating the six-pair face already beats that benchmark. Taking (2) on the full length does better.

In fact $`F_m/3^m`$ is the collision probability for two independent $`\mathrm{Bin}(r,1/3)`$ variables and $`N_m/4^m`$ is that for $`\mathrm{Bin}(r,1/2)`$. For probability $p$ the collision probability is

```math
 \frac1{2\pi}\int_0^{2\pi} \big(1-4p(1-p)\sin^2(t/2)\big)^r\,dt ,
```

by expanding the squared modulus of $`(1-p+pe^{it})^r`$ and retaining equal exponents. This is minimized at $`p=1/2`$. Hence $`N_m/F_m\le(4/3)^m`$ for every even length.

## From the tied set to positive components

Permute sites and independently flip both signs within each site. This group preserves the level and acts transitively on it. A uniform group element followed by a uniform draw from the transformed face therefore gives exactly $`P_m`$. The claim applies to **one level**, including all dependence between the two halves.

For $M$ independent group elements average the resulting $M$ face laws uniformly. At any target word the incidence probability is $`F_m/N_m`$, and the mass if included is $`1/F_m`$. By the second moment bound for the sample mean and summing over target words, the expected TV error is at most

```math
 \frac12\sqrt{\frac{N_m/F_m-1}{M}} .\qquad (4)
```

This also follows up to the subtraction of one from [Cuff, Corollary VII.2, equations (106)–(109)](https://arxiv.org/pdf/1208.4415v3#page=16), taking information density constant at $`\log_2(N_m/F_m)`$. Thus a fixed list exists with TV at most $`1/16`$ for $`M=\lceil64(4/3)^m\rceil`$. Random list selection is a design argument and requires no shared seed in the model.

The score (2) is integral and every off-face word loses at least one. Multiply it by $`\beta=m\log 4+\log 16`$ with natural logs. Each resulting positive Gibbs component has conditional law uniform on its face and outside probability at most $`4^m e^{-\beta}\le1/16`$. Replacing all faces by these components adds at most $`1/16`$ in TV. In this balanced construction even the coefficient magnitudes are $`O(m)`$ because the summed $`L_i`$ has zero constant. This proves (1) for all even lengths with finite positive factors.

## Quadratic backgrounds and weighted levels

There is a transfer that avoids transitivity. Take **any** nonempty exact level of an affine statistic plus a weighted sum of the $m$ pair products, and put any visible quadratic background score on that level. Normalize to a target $P$. For any $`0\lt\epsilon\lt1`$, at most

```math
 \left\lceil\epsilon^{-2}(4/3)^m\right\rceil \qquad (5)
```

positive visible quadratic components suffice at TV $`\epsilon`$. The same claim allows several simultaneous exact levels on these same products, by summing squared affine discrepancies. The coefficients in this extension need only be finite and may depend on the whole problem.

Given a target word, sample the omissions independently across sites, uniformly among the three choices distinct from that site's word. For an omission list $u$ let $`E_u`$ be joint avoidance. Its marginal probability and the output conditional law are

```math
 \pi(u)=P(E_u)/3^m,\qquad q_u=P(\,\cdot\,\mid E_u).
```

Ignore zero-probability lists. The conditional law is a limit of positive quadratic laws by adding the scaled penalties to the background after substituting $`L_i`$ on the surviving words. Conditional sampling here defines the joint law for design. In use the mixture chooses the list first.

The reverse likelihood ratio is $`1/P(E_u)`$ on the conditional support, so

```math
 \sum_u\pi(u)\sum_{x:P(x)\gt0}\frac{q_u(x)^2}{P(x)} =\frac{\#\{u:P(E_u)\gt0\}}{3^m}\le(4/3)^m.
```

Sample $M$ labels independently with law $`\pi`$ and average $`q_u`$ with equal weights. The expectation of the squared discrepancy divided by $P$ and summed over its support is at most $`((4/3)^m-1)/M`$ by independence. Cauchy–Schwarz bounds expected TV by half its square root. This proves (5) after allowing $`\epsilon/2`$ for finite approximation of the selected components. Every penalty has a strictly positive gap outside its zero set on the finite cube. No uniform lower bound on individual survival probabilities was used.

## Scope and comparison

* [Montúfar, Lemma 4](https://arxiv.org/pdf/1008.0204v4#page=6) concerns inclusion between mixture and exponential families via facial covers. Here the price concerns one prescribed law at fixed TV, with a construction on three-word restrictions followed by one coupled affine equation. The [affine interval conversion](j20-mix-interval.md) at `670221416` treats affine statistics uniformly over backgrounds. A weighted sum of pair products becomes affine on each of our surviving rectangles.
* [`b9ff2916a`](j20-depend-linear-support.md) provides an entropy recursion for linear supports, with sharpness under extra conditions. For $`m\ge4`$ the balanced level here is not affine over the binary field. The disagreement vector is a linear image in bit coordinates. Starting with the half-set $`\{1,\ldots,r\}`$, take its two variants replacing the first element by either $`r+1`$ or $`r+2`$. The XOR of these three vectors has weight $`r+2`$. Thus that linear-support conclusion does not yield the price in (1).
* For a restricted sharpness test suppose each label is supported, before or after level selection, inside a rectangle $`\prod_i A_i`$ on which the central statistic is affine. Vary one site while fixing the others. All four words cannot occur since their product has nonzero alternating difference. Therefore each nonempty rectangle has at most $`3^m`$ words. For target overlap at least $`7/8`$ this method needs $`M\ge(7/8)N_m/3^m`$, matching the exponent of (1). The proof also works if the **mixture** assigns at most a fixed $`\delta\lt7/8`$ outside the union, with $`7/8`$ replaced by $`7/8-\delta`$. General quadratic components need not concentrate on these rectangles.
* The local archive, Montúfar and Cuff comparisons and a search on balanced Hamming levels and exposed Ising faces found no direct match for the rate comparison. Historical priority and independent review remain open. Reopen the optimum for an unrestricted entropy bound at $`\log_2 3`$ bits per pair under bounded divergence to a quadratic law, or for an upper construction below (1).


## Checks

[Python](j20-mix-balanced-pairs.py) tests 69,904 complete words at two, four, six and eight pairs, including exact rational leakage after the finite penalties. Face sizes are respectively 5, 33, 245 and 1,921 against the paired 6, 36, 216 and 1,296. The collision comparison passes at 128 lengths. Three weighted levels with a cross-site quadratic background test every omission list, the exact barycenter and the second moment. At the extreme weighted level only 192 of 256 lists have positive probability.

[Lean](j20-mix-balanced-pairs.lean) checks the affine identity, substitution for an arbitrary finite weighted sum and the power inequality in the collision integral. Pinned `--trust=0` reports `propext`, `Classical.choice` and `Quot.sound` only. Face counting, the integral identity, soft covering, lower-bound transfer and the distinction between rectangular restrictions and general quadratic laws are hand arguments.
