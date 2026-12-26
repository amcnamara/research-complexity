# A common count screen and a blind vector

MIX · cr-poisson · candidate hand proof

In [the timing problem](converse.md#experiment-and-units), the upper bounds below only need fresh, nonnegative integer observations with

```math
 \mathbb E Z_A=\sum_{i\in A}q_{i,t},\qquad
 \mathrm{Var}(Z_A)\le C_{\rm v}\mathbb E Z_A . \qquad (5)
```

We use independence between shots given their designs and the input, and may ignore the complementary count. This covers both Poisson counts and sums of independent Bernoulli bits. Constants may depend on the variance bound and on the fixed tolerance. No upper tail or probability of no hits is specified. All accuracy calculations are for one arbitrary input and one fixed partition. Write $`\mathcal P`$ for summing site vectors into its cells.

## Multiplicity instead of a detection probability

At each label take $M$ singleton shots of duration one and let $`Z_i`$ be the total there. For $`q_i=q_{i,1}`$ we have $`c p_i\le q_i\le C p_i`$, $`q_{i,t}\le C t q_i`$ by [the physical estimates](../cr-timing/upper.md#common-checks) at `c876a5e045a36312e5b3babd6e7d37ccbe11e6e7`. Consider the ideal vector, zero on zero masses, with coordinates

```math
 R_i p_i,\qquad R_i=\frac{Z_i}{M q_i}\quad(q_i\gt0).
```

At positive sites $`\mathbb E R_i=1`$. The sum of cell variances is bounded by
$`(C_{\rm v}/M)\sum_{i:p_i\gt0}p_i^2/q_i\le C/M`$.
Thus the expected total absolute cell error is at most $`C\sqrt{d/M}`$. Take $`M\ge A d`$ with $A$ sufficiently large. Only sites with $`Z_i\gt0`$ require any calibration. Their expected number is at most $`\sum_i\mathbb E Z_i\le C M`$ by integrality. Abort before calibration with a fixed fallback if the number exceeds $`K M`$, losing at most $`C/K`$ success probability. Analyze the algorithm coupled to the one without this abort. It is legitimate to assign independent hypothetical pilots to every site before looking at its count.

For later pooling, given any pilot value $`y\ge0`$ at a positive site, set

```math
 Z'=\min(Z,D_0(1+My)),\qquad R'=Z'/(M q).
```

These are postprocessing quantities. When $`y\ge q/2`$, independence and $`\mathbb E Z^2\le C M q+(M q)^2`$ imply
$`\mathbb E(R-R'\mid y)\le C/D_0`$.
This follows by bounding the lost count by $`Z^2/(D_0(1+My))`$. Always $`0\le R'\le R`$. The bound controls rare large multiplicities even on sites sampled many times. Neither $R$ nor $`R'`$ is required as data. The estimates use $Z$ or $`Z'`$ with a measured replacement for $q$.

## Blind calibration with three times

Set $`M=\lceil A d\rceil`$. For each retained label we estimate the bounded scalar $`p/q`$. Take $`H_0=\lceil P n^3/T^2\rceil`$ singleton trials at one and two separately and call the respective means $`y,z`$. If $`y=0`$ output zero at this site. Otherwise choose

```math
 h=\min(T,\max(3,\lfloor c/(4y)\rfloor)).
```

Obtain $u$ by averaging $`\lceil H_0/h\rceil`$ fresh shots at $h$ and dividing by $h$. All three estimates have mean-square error at most $`C q/H_0`$ for the corresponding target $`q,q_2,q_h/h`$, for the last conditional on the preceding measurements. Project $`(z/y,u/y)`$ to a nearest point of the physical ratio image

```math
 f_h(\gamma,x)=\left(Q_2/Q_1,\ Q_h/(hQ_1)\right),\qquad
 Q_t=q_t/\eta,\qquad x=hp,\quad
 1\le\gamma\le2,\quad 0\le x\le\min(1,h/\sqrt n).
```

Use the continuous extension at zero. By [the inverse proof](../cr-late/construction.md#uniform-inversion-with-unknown-damping-and-efficiency) at `e5bcd2f8108c159c16ca6eefec19f525bdfbf503` this map has a uniformly Lipschitz inverse there. The argument concerns the oscillator functions alone. For fixed integer $`h\ge3`$, the zero-mass evaluation matrix for amplitude, damping and mass derivative is nonsingular by Rolle's theorem. For diverging $h$ the ratio map converges in first derivatives to a triangular map with diagonal bounded away from zero on the unit strip. Denote the recovered second parameter by $`\hat x`$ and clip $`\hat x/(hy)`$ to $`[0,1/c]`$. Call this estimate $U$.

Here is the cost of choosing the final duration from noisy data. On $`|y-q|\le q/2`$ we have $`h\asymp\min(T,1/p)`$ and $`hp\le1`$ for large $n$, including the floor at three. The distance to the true image after projection is at most twice the original distance. Consequently on this event

```math
 |U-p/q|\le \frac{C}{hp}\,
       \frac{|y-q|+|z-q_2|+|u-q_h/h|}{q}.
```

For $`p\ge a/n`$ with fixed $`0\lt a\le1`$, its expectation with the event indicator is at most
$`C/(\min(1,Tp)\sqrt{H_0 p})\le C/(\sqrt P\,a^{3/2})`$.
The complement costs at most $`C/(H_0 p)\le C/(Pa)`$ by Chebyshev and clipping. For $`p\lt a/n`$ boundedness suffices because these sites have total mass at most $a$.

Output $`Z_i U_i/M`$ at each retained site and zero otherwise. The expected total absolute difference from the ideal vector is at most $`\sum_i q_i\mathbb E|U_i-p_i/q_i|`$ over positive sites by independence. This can be made arbitrarily small by choosing $a$ small and then $P$ large. Duration on every path, with abort, is

```math
 O_\varepsilon(nM+M H_0)=O_\varepsilon(d n^3/T^2).
```

All measurements are blind. Additional duration after disclosure is zero. Store the vector through disclosure and then aggregate it. This proves the blind upper bound with the joint success conversion below.

## Two common measurement rules

**Robust pilot.** A median of five independent averages of $`H_p`$ fixed-duration singleton counts at either one or two has error $e$ with $`\mathbb E|e|^2\le C q/H_p`$ and $`\mathbb E|e|^4\le C(q/H_p)^2`$. For threshold $`z\gt0`$ at least three averages must err past $z$. Chebyshev and independence bound the probability by $`\min(1,C(q/(H_p z^2))^3)`$. Integrate to obtain both estimates. Clipping to a known interval containing the truth can only improve them. This is why (5) suffices even when original fourth moments are infinite.

**Signed sums.** For fixed coefficients $`|w_i|\le W`$ inside one disclosed cell, include each positive coefficient independently with probability $`w_i/W`$, multiply the resulting count by $W$, and subtract a fresh such estimate on negative coefficients using absolute weights. Empty masks return zero, and other subsets of one cell are proper. Mean is $`\sum_i w_i q_{i,t}`$. Conditional variance given the coefficients including fresh mask randomness is at most

```math
 (C_{\rm v}+C) W\sum_i |w_i| q_{i,t}. \qquad (6)
```

Indeed the expected count variance contributes the first constant. Variance of the conditional mean contributes the second by independence of the mask coins and $`q_{i,t}\le C`$. For a weighted sum of $`q_{i,t}/t`$ divide by $t$ and use $`q_{i,t}\le C t p_i`$. Each requested mask costs at most one shot at its specified duration.

## Joint success and storage

In each construction tune the expected total absolute cell error before abort below $`\varepsilon/48`$, then choose $K$ so abort probability is at most $`1/24`$. Markov gives error at most $`\varepsilon/2`$ except with probability $`1/24`$ before abort. Clip negative coordinates and normalize to sum one, using a fixed fallback if necessary. On this event the absolute error at most doubles. TV is half the resulting absolute error. Rounding by largest remainders to denominator $`\lceil 2d/\varepsilon\rceil`$ adds at most $`\varepsilon/4`$ in TV. Thus with probability at least $`11/12`$ every union is correct at once, with no union-dependent choice of record or estimate. The histogram can be encoded in $`O(d\log_2(1/\varepsilon))`$ bits by counting compositions. This is a post-disclosure report size. Full data storage is free during acquisition.
