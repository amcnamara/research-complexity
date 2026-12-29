# The earlier positive-multiplier examples

There are two separate tests of the [older omitted-layer pair](https://github.com/amcnamara/research-complexity/blob/72ef5cb9bd261b016e6ae8464e3bf9759378b64a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-positive-corrections/boards.md#an-unconditional-pair-with-both-answers-varying). The first works for **every** choice of its signs. The second gives an allowed simultaneous choice of the advice for which even the unweighted occurrence requirement fails. Both cover the [variable-size version](https://github.com/amcnamara/research-complexity/blob/72ef5cb9bd261b016e6ae8464e3bf9759378b64a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-positive-corrections/price.md#keeping-exponentially-many-samples-at-every-size) and placing the multiplier on just one score. The older transformation of a hypothetical exact pair is outside this comparison.

## A deterministic test for any sign table

Recall the [ordered-pair sign list](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/mixing.md#the-two-polynomials) with $`d=\lceil\log_2 n\rceil^2`$, $`v=1+\binom rd`$ symbols at input size $r$, and signed sum $S$ of the two tags for each ordered pair. Put $`A=\prod_{i\in E}(r-i)^2`$ for the selected even sizes $E$. Write $`W_+,W_-\ge1`$ for the positive multipliers, including one if omitted. The normalized scores are

```math
 F_\pm=3W_\pm(1+2A(1+2P_\pm)),\qquad
 P_\pm=8S^2v^2-S^4-2v^4\pm16Sv^3.
```

Each multiplier has log coefficient norm $`O(\lambda)`$ on the common cube by its active expansion, with $`\sqrt n\le\lambda\le n^{3/5}`$. Reuse the two printed boards and all their original costs. Test them **analytically** with

```math
 K_\pm=W_\mp(1+4(2v\mp S)^2).
```

These weights are at least one everywhere. The log coefficient norm is $`O(\lambda+\ln^3 n)`$ since the original lists for $v,S$ have at most $`2(1+\binom nd)^2`$ active terms on the top set. The weights simply equalize any different multipliers. When these coincide we can discard the common factor in the weights and pay $`O(\ln^3 n)`$.

Where $`A\ge1`$, order the two terms $`K_\pm F_\pm`$ so the larger **unweighted core** $`P_\pm`$ comes first. Divide both by the positive $`48 W_+W_- A v^6`$. With $`x=|S|/v`$, $`e=1/(4v^2)`$, $`\delta=(1+2A)/(4Av^4)\le3/4`$, the results are

```math
 a=((2-x)^2+e)(8x^2-x^4-2+\delta+16x),\quad
 b=((2+x)^2+e)(8x^2-x^4-2+\delta-16x).
```

Here $`b\lt0`$ by the old pointwise rejection bound. In fact $`5a+3b\lt0`$. To check it expand

```math
 \begin{aligned}
 -(5a+3b)/8
 &= (x^2-x+4+e)(x^4-8x^2+2-\delta)-4x(x^2-16x+4+e)\\[0pt]
 &\ge x^2[x(x-1)(x^2-4)]+(133x^2-69x+20)/4-(8x^2+4x)/4\\[0pt]
 &\ge(101x^2-73x+20)/4\gt0 .
 \end{aligned}
```

The first inequality uses $`0\le e\le1/4`$. For the second, adding six to the square bracket gives $`(x^2-x/2-9/4)^2+x^2/4+7x/4+15/16`$. Thus $`8\max(a,0)\lt3(|a|+|b|)`$. This calculation includes both integer offsets.

* On **every** odd layer the two weighted signed means sum to a strictly negative number. The [common-size test](counts.md#a-single-weight-for-many-sizes) can be applied separately for these two fixed weights. Under exactness the union of their exceptional sizes has size $`O(1+\lambda/\ln n)=o(m)`$. No exceptional-size estimate this small holds for the older pair.
* The contribution to the individual positive rejecting cells summed over the two weights is strictly below $`3/8`$ of the summed absolute mass, pointwise. At $`A=0`$ the contribution is zero since both answers are positive. Hence at least one [grouped mass bound](groups.md#simultaneous-consequences) fails on every family. Apply that bound separately with weight $`W_\mp`$ and each of the squares of $1$ and $`2(2v\mp S)`$, and add. A zero square contributes zero. Their degrees are at most $`2d`$ and the multiplier has mean at least one even under a normalized square. Thus the required budget holds.

The calculation uses the actual scores. An adversary who changes both magnitudes without retaining the cheap equalization need not preserve these two witnesses. The simultaneous means on [large interior layers](https://github.com/amcnamara/research-complexity/blob/72ef5cb9bd261b016e6ae8464e3bf9759378b64a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-positive-corrections/boards.md#simultaneous-means-after-multiplication) use different weights.

## One base defeats even unweighted occurrence for a simultaneous choice

Fix a top set. Take any fixed marks $B$, a disjoint pool $U$ of which exactly $a$ will be marked, and a further disjoint reserved set $V$ of $`q=\Theta(n)`$ addresses, all inside the top set. Require $`s=\min(a,|U|-a)\ge n/\sqrt{\ln n}`$. Take $X$ to be $B$ with a uniform $a$-subset of $U$ added. In addition to the old advice guarantees, one can choose the ordered-pair signs so that in **each** such experiment there is **one** $X$ satisfying

```math
 |S(X\cup Y)|/v(X\cup Y)\ge 8\qquad
 (Y\subseteq V,\ |Y|\le m).
```

Both old cores give negative signs there on every size outside $E$, by direct substitution since $`8x^2-x^4-2+16x\lt-1`$ for $`x\ge8`$. Thus on all odd extensions two cells are empty. Even their unweighted density, constant interpolation and rare-event tests fail. Every omitted even input still fails parity, including those on the same family. The fixed-odd repair argument gives [the price per score](https://github.com/amcnamara/research-complexity/blob/a54ece1d11c9afdd03194bd7ff43800f9265cd92/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minimum-scores/layers.md#price-from-averaging-on-the-reserved-coordinates) of $`\Omega(m\ln n)`$ in log norm for exact AND on that family.

To see existence, let $`h=\lceil m\ln n\rceil`$, $`p=2n^2`$. For each nonempty fixed $Y$ as above use the two normalized sums

```math
 L_X=\frac{S(X)}{\sqrt{2}v(X)},\qquad
 D_X=\frac{S(X\cup Y)-S(X)}{\sqrt{2(v(X\cup Y)^2-v(X)^2)}}.
```

Write $`r=|X|`$, $`t=|Y|`$ and $`\eta=1-v(X)^2/v(X\cup Y)^2`$. The fraction of new symbols among the enlarged symbols is between $`1/(2(r+t))`$ and $`dt/(r+t)`$. Indeed a uniform $d$-set hits one designated new mark with probability $`d/(r+t)`$ and any new mark with probability at most $`dt/(r+t)`$. The extra symbol reduces the former lower estimate by at most a factor of two. Thus $`1/(2n)\le\eta\le 2dm/s=o(1)`$. For the two sums the numbers of distinct indices are both superpolynomial.

We may impose simultaneously for each such layer of bases and each $Y$, with $`Z=L,D`$ and $`i=h,2h`$,

```math
 \mathbb E_X Z_X^{2i}=(1+o(1))(2i-1)!! .
```

Here are the estimates to apply the [relative coefficient proof](tails.md#high-moments-on-every-layer). Two independent bases differ by at least $`s/4`$ lost marks except with probability $`e^{-\Omega(s)}`$ by the [earlier mismatch estimate](https://github.com/amcnamara/research-complexity/blob/72ef5cb9bd261b016e6ae8464e3bf9759378b64a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-positive-corrections/boards.md#simultaneous-means-after-multiplication). When at least that many marks are lost the fraction of enlarged symbols in common is at most

```math
 1/v(X\cup Y)+(1-s/(4n))^d
 \le \exp(-\Omega((\ln n)^{3/2})).
```

The same estimate works on the base alone. For ordered pairs the fraction is squared. Restricting to just the new pairs can enlarge the latter bound by at most $`1/\eta\le2n`$. Hence in either normalized sum the active overlap is still at most $`\exp(-\Omega((\ln n)^{3/2}))`$ off that exceptional event.

By the coefficient count and Boolean moment estimate of the linked proof, for sign degree $`1\le j\le 2i`$ the norm of order $p$ of the corresponding part of the normalized layer moment is bounded by

```math
 (2i)^j(p-1)^{j/2}
 \left(e^{-\Omega(j(\ln n)^{3/2})}+e^{-\Omega(s)}\right)
 \le n^{-40}
```

eventually, since $`h\ln n=o(s)`$. The constant term has relative error at most $`i^2`$ divided by the number of active indices. Use $`4hp`$-wise independent signs and Markov at $`n^{-10}`$ per part. The new failure probabilities sum to $o(1)$ over $`\exp(O(n^2))`$ tests. The old tests through order eight still use only their original moments. Choose the positive-multiplier advice first, as before. The larger independence order for the rejecting signs uses $`O(hpnd)`$ bits by [the same evaluation construction](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/mixing.md#advice-active-terms-and-geometry), still polynomial. This changes the advice budget, preserving active counts and membership probes. No search for that advice is assumed.

Take $`u=\sqrt{h/8}`$. The mass in the moment of order $`2h`$ from $`|L|\lt u`$ is at most $`(h/8)^h`$. The full moment is at least $`(h/\exp(1))^h/2`$ and the moment of order $`4h`$ is at most $`2(4h)^{2h}`$. Hence by Cauchy–Schwarz $`\Pr_X(|L_X|\ge u)\ge e^{-6h}`$ eventually. For each nonempty $Y$, Markov gives

```math
 \Pr_X(\sqrt\eta\,|D_X|\ge u/4)
 \le 2(256\eta)^h\le e^{-10h}.
```

There are at most $`(m+1)n^m\le e^{2h}`$ choices of $Y$. Thus one base has $`|L_X|\ge u`$ with all these increments small. Since $`L_{X\cup Y}=\sqrt{1-\eta}\,L_X+\sqrt\eta\,D_X`$, its absolute value exceeds $`u/2`$ on the whole family, proving the claim. The sign conclusion uses this additional simultaneous choice. The preceding deterministic obstruction has no such requirement.

[Earlier.lean](Earlier.lean) proves the quartic estimate, weighted inequality, mass conversion and final increment step. [earlier_check.py](earlier_check.py) checks 36,096 ordered-score and weight cases and 6,975 fractions of new pairs. The large-moment argument is a hand proof.
