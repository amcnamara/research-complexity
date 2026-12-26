# Incompatible prices under one visible law

**VALUE · cr-histories · 26 December 2026 UTC.** Let $`J_B`$ denote the entire right side of [cr-rate/history.md (2)](../cr-rate/history.md#two-independent-words-and-two-pasts), pinned at `e9d53bb62467ffa3ac6dfe97e66d7781abe9e3e9`. Use the definitions of $`J,J_B,I,F,h`$ from [the joint charge](cutoff.md) at `f9525b6e610c60c8cce07af2e6a65a1bf9b66199`.

There exists a **positive quadratic law on four visible four-spin blocks** and a positive-probability pin of their first signs with this property. In one fixed order, at the two middle positions, the current letters have exactly the same marginal with score $`F\gt.1047`$. The inequality

```math
J_B/2\ge \lambda F+(1-\lambda)I \qquad (1)
```

requires $`\lambda\lt.568`$ at the earlier position and $`\lambda\gt.570`$ at the later one. Thus even prices chosen with knowledge of the entire order cannot be nonincreasing. In particular no coefficient depending only on the marginal works universally. This compares actual entropies, retaining the conditional table contribution and the joint information of both histories.

For **full** $J$ the same example allows a common price at those positions. A separate two-block example below refutes the original $`.505`$ choice even for $J$. Neither example has positive total score.

## The common law

Use signs and the [ordered triple alphabet](../cr-rate/single.md#model-and-reduction). In each four-spin block take the first physical sign independent and fair. Define all interactions on the other **physical** signs. At the pin with first signs all plus these are exactly the relative signs in the proof being tested. Hence every law below is realized by an ordinary quadratic on the visible spins. No additional hidden variables or interactions between unpinned relative signs are used.

Order the four triples as $`U,X,Y,V`$. Only one sign $u$ of $U$ and one sign $v$ of $V$ are used, with the other signs independent and fair. For $`x=(x_1,x_2,x_3)`$ define

```math
\begin{aligned}
g &=(-1.653,0,.249,0,-.431,-.271,-.431,-.271),\\[0pt]
L(x)&=.944(1+x_2)+1.096(x_1+x_3),\qquad G(x,v)=g_x+vL(x).
\end{aligned}
```

The log contrast of $`\exp g`$ vanishes, so $g$ has degree at most two. With $d$ denoting Hamming distance, use the log weight

```math
\frac{G(x,v)+G(y,v)}2+d(x,y)\ln t+t u(x_1+y_1),\qquad t=10^{-13}. \qquad (2)
```

This is quadratic. By symmetry $`X,Y`$ have identical marginals. The same symmetry allows either order of these two middle blocks.

### Limiting computation

At $`t\downarrow0`$ we have $`Y=X`$, $U$ independent, and

```math
q_x=\Pr(X=x)\ \propto\ \exp(g_x)\cosh L(x),\qquad
r_x=\mathbb E[v\mid X=x]=\tanh L(x).
```

The resulting marginal is approximately

```math
(.27887,.04923,.06610,.04923,.10811,.17018,.10811,.17018).
```

At the earlier position $`I=0`$. The duplicate adds no information beyond the local mask $m$. At a two-flip mask $m$ the unordered pair recorded by $B$ suffices to determine the probability $`b_{ij}=(1+r_i r_j)/2`$ of agreement of $`v,v'`$ given the two letters $`i,j`$. At other masks $B$ records nothing more than $m$. Put

```math
p_m=\sum_{i\oplus j=m}q_iq_j,\qquad
T_m=p_m H_2\left(\frac{\sum_{i\oplus j=m}q_i q_j b_{ij}}{p_m}\right)
-\sum_{i\oplus j=m}q_i q_j H_2(b_{ij}),
```

summing ordered pairs, with binary entropy in nats. The earlier $`J_B`$ is exactly the sum of $`T_m`$ over the three two-flip masks. The full $J$ is the sum over **all eight** masks. At the later position $`I=H(q)`$, $`J_B=J=2H(q)-H(q*q)`$ since the pasts already identify both letters. All the expressions are evaluated on the same joint law.

| Quantity | Earlier | Later |
|---|---|---|
| $F$ | $`(.10475,.10476)`$ | Same |
| $I$ | $0$ | $`(1.91591,1.91592)`$ |
| $`J_B/2`$ | $`(.059472,.059473)`$ | $`(.882782,.882783)`$ |
| $`J/2`$ | $`(.108181,.108182)`$ | Same as $`J_B/2`$ |
| Constraint on $`\lambda`$ from (1) | $`\lambda\le .56774770`$ | $`\lambda\ge .57042584`$ |

The signs of $`F-I`$ are opposite. At the earlier position divide the half-charge by $F$. At the later position use [the exact identification formula](cutoff.md#retain-the-conditional-table). For example the common price $`.571`$ passes the full $J$ comparison with room at both positions. The first slot of this pair gains over $`.048`$ nats in **half**-charge from the five masks omitted by the table bound.

### Positive finite parameters

With the last term of (2) omitted, the unnormalized mass of the off-diagonal relative to the diagonal is at most $`(1+t)^3-1\lt4t`$. Apply the arithmetic-geometric mean bound to the two exponential factors at each Hamming distance and fixed $v$. The last term changes the normalized density by ratios in $`[\exp(-4t),\exp(4t)]`$, costing at most another $5t$ in TV. Thus two independent replicas together change by at most $`e=18t`$. Every entropy used in (1) is an entropy of a function of at most 24 signs on the pinned fiber. By maximal coupling and conditioning on the disagreement indicator, the absolute change in any such entropy is at most $`H_2(e)+24e\ln2\lt10^{-9}`$. Each mean potential changes by at most $`2e\max_i|w_i|`$. Hence the tests in (1) at $`.568,.570`$ and the full-charge comparison at $`.571`$ each change by less than $`10^{-7}`$ nats, using (2) of [the joint charge](cutoff.md#retain-the-conditional-table). The adverse signs are strict beyond that margin.

The earlier past now has **positive** information below $`3\cdot10^{-9}`$ nats. Given $`x,y`$ the mean of $u$ is $`\tanh(t(x_1+y_1))`$. Averaging over $y$ at fixed $x$ has strict sign $`x_1`$. At the later position $`0\lt h\lt2\cdot10^{-9}`$ by positivity and the two-entropy continuity bound. In the limit the common marginal passes the individual opposite-parity tilt tests

```math
q_i(w_i-\ln q_i)+q_j(w_j-\ln q_j)\gt .002
\quad\text{for } s_i=-s_j .
```

They remain positive by the same perturbation bound, since each marginal mass stays above $`.048`$. These are the coordinate tests obtained by tilting with the sum of two opposite-parity indicators as in [the noisy parity argument](../../../../../../../../metrics/information-dec20b/j20-depend-parity-interior.md#necessary-marginals-at-a-first-violation) at `80bd3a254ccd327bf06161baedb8d7ba66ee329a`. They concern these two marginals alone. In fact this law fails the stronger subset-score condition for an actual shortest violation.

## A failure for the full charge at the old price

The [earlier calculation](../cr-rate/history.md#the-price-of-using-both-pasts) compared the leakage about $B$ alone for duplicate triples. Its conclusion by itself leaves open how much the conditional table pays back. With only two blocks, the later position is last. Equation (2) of [the joint charge](cutoff.md#retain-the-conditional-table) gives the exact deficit, with the table accounted for,

```math
\Delta_\lambda=\lambda F+(1-\lambda)I-J/2
=\tfrac12(H(q*q)-H(m\mid Z,Z'))-\lambda(I-F) . \qquad (3)
```

Use any of the [three contacts](../cr-rate/single.md#an-exact-mixture-and-its-dual) $p$ and the same fair first signs. For an exact duplicate $`F=0`$, $`I=H(p)`$, $`h=0`$. At $a$ the necessary coefficient is in $`(.52929,.52930)`$ and the deficit at $`.505`$ exceeds $`.04749`$. At $`c,c'`$ the necessary coefficient is in $`(.58101,.58102)`$, so $`.598`$ has slack greater than $`.02970`$. These signs persist sufficiently near revelation and the respective marginals. For a last letter the conditional mask entropy lies between zero and $2h$. At any position the extra gain in (2) of the joint charge is between zero and $2h$ as well.

To test positive laws with positive **marginal** scores, let

```math
L_i=\sum_{j:d(i,j)=1}\sqrt{p_j/p_i},\qquad
k=-\frac{\sum_i s_i L_i}{\sum_i 1/p_i},\qquad
P_i=L_i+k s_i/p_i .
```

Here $`s_i`$ is parity. The contrast $`s^\top P`$ vanishes, so the following symmetric weight is quadratic for each $`t\gt0`$,

```math
Q_t(i,j)\ \propto\ \sqrt{p_i p_j}\exp(-t(P_i+P_j)/2)\,t^{d(i,j)}. \qquad (4)
```

Both marginals have derivative $`-ks`$ at zero. The unnormalized derivative at $i$ is $`p_i(L_i-P_i)`$ and its sum is zero. The correction points toward positive score since $`k\gt0`$ at each contact and $`s^\top w\lt0`$. At $`t=10^{-5}`$ the [interval calculation](compare.py) gives the following bounds under this law, with $`F\gt0`$ and strict positive opposite-parity tilt sums at both sites.

| Contact | Price | $h$ in nats | $`\Delta_\lambda`$ in nats |
|---|---|---|---|
| $a$ | $`.505`$ | $`(.000350,.000351)`$ | $`(.0473,.0474)`$ |
| $`c,c'`$ | $`.598`$ | $`(.000288,.000289)`$ | $`(-.030,-.029)`$ |

For each ordered pair of past letters the script convolves the two actual conditional rows of (4) to evaluate the subtracted entropy in (3). The later test is identical in either order. Thus the full-charge failure at the old price survives both a nonzero error of prediction and a strictly positive one-letter score. The weak-predictability theorem requires small information with the **whole exterior**, a hypothesis violated here.

## Scope and verification

All these examples have strictly negative [original score](../cr-rate/dilution.md) on the unpinned four-spin words. In (2) and (4) the mutual information between $X$ and $Y$ exceeds $`1.7`$ nats. Each of those blocks contributes at most $`\ln8+\max_i w_i`$ to the sum of marginal scores, since the orientation contributes at most $`\ln2`$. For (2) each unused pair of fair signs in $`U,V`$ together with the independent first sign makes the relative triple uniform. Their marginal scores are at most $`\ln8+\sum_i w_i/8\lt-.14`$. Subtract at least $`I(X;Y)`$ from the sum by the entropy chain rule. Even the two main blocks alone give less than $`-.44`$ nats together. The pair also has negative score on the all-plus pin. A genuine minimal violation would have positive score on every nonempty subset, by pinning the subset and applying minimality to the complement.

The incompatible prices concern the joint lower estimate $`J_B`$ in a specified order. They leave open using extra mask information, selecting an order by a different argument, or exploiting the full subset constraints. The two-block example rules out extending the **particular** $`.505`$ price to full $J$ at near revelation. These are distinct failures.

Run `python3 -B compare.py` with [cutoff.py](cutoff.py) and the sibling [one-block interval arithmetic](../cr-rate/single.py) present. Square roots use integer floor and ceiling bounds. The displayed choices were found by numerical exploration and checked by direct interval evaluation. [Order.lean](Order.lean) verifies the obstruction to decreasing prices given the two strict deficiencies at an intermediate price and the signed marginal correction. Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero, warnings as errors. The only printed axioms are `propext`, `Classical.choice` and `Quot.sound`. The information identities and realization remain hand arguments.
