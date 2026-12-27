# How often can a short list predict the NOT inputs?

**ESCAPE · necessary condition · hand deduction.** This comparison applies to an **arbitrary** separator on the [same host](host.md#frozen-comparison), with no requirements on the gate locations or on the number of transcripts. Fix any one of the allowed observation maps, before applying [the projection](fibers.md#prepare-copies-with-a-common-score). We give a distributional consequence if the monotone window price exceeds a stated threshold. The conclusion concerns only distributions we can choose. There is no claim about uniformly random port words.

## A bound even with exceptions

Write $s$ for the separator size and $`M=2^k`$ for the transcript range bound. Fix any integer $`R\ge2`$, now independent of $M$. Take $R$ copies of one span predicate $f$ on an interval $`[u,h]`$ with $`h-u+1\le d`$, as in [the bypass construction](fibers.md#prepare-copies-with-a-common-score). Assume the embedding fits, for example
```math
R n^2/\log_2(2n)\le c v/\log_2^2 v .
```
Use $`L\ge c_0 v`$ padding positions, with $`c,c_0`$ chosen as there for the fixed host and observation bounds. Assume $I$ below is nonempty. Choose an integer $`Q\ge2`$ and put
```math
T=2n(4(QR)^2-2),\qquad
I=[Rh+R-1,\ Ru+L-(R-1)d]\cap\mathbb Z .
```
If the minimum monotone size of $f$ on the interval exceeds $`Ts+T(T+1)`$, there is a law on **positive** projected words with this property. A predictor given only the observation may supply a list of $b$ possible values of the entire actual NOT input transcript. Even if the predictor is arbitrarily expensive, its probability of including the correct value is at most
```math
\frac1Q+\left(1-\frac1Q\right)
\left(\frac bR+\frac{(R-1)d(M-1)}{R|I|}\right).
\qquad (1)
```
The same law works for all lists and all sizes $b$. In fact (1) allows the predictor to see the score, even when the observation does not determine it. Variable lengths can use their mean for $b$.

This gives another sufficient condition for a monotone simulation. For example with $`Q=4`$, $`R=4b`$ and $`|I|\ge4Md`$, the right side is at most $`5/8`$. If a list of length $b$ succeeds with probability above $`5/8`$ on **every** law of the indicated form, allowing a different list rule for each law, the stated monotone upper bound follows. Thus the cost argument can tolerate errors in predicting the transcript even though the separator itself is still exact.

## Constructing the law

Use [the integer update proof](fibers.md#convert-the-gap-into-a-deterministic-decision) with $`QR`$ as the denominator of the desired test gap. If there were a monotone test of size at most $s$ with gap at least $`1/(QR)`$ for every pair of laws on the true and false sides, the $T$ updates would give a monotone decision at the forbidden price. Hence take two laws for which every such test has strictly smaller gap. Only nonempty sides need be considered.

Choose $w$ uniformly in $I$ and $i$ uniformly in $`0,\ldots,R-1`$, independently. Sample the [copies](fibers.md#align-the-scores-for-analysis-only) at stage $i$ from these two laws, earlier copies false and bypassed, all others true. Adjust the padding to score $w$. The resulting word is always above some coherent assignment. Its distribution depends on the original predicate and embedding, and may depend on the separator size. It is fixed before choosing a predictor. Write $`P_i(w)`$ for its transcript conditional on $`w,i`$.

Put $`\eta=1/Q`$. For any $`0\lt z\le1-\eta`$ take the upper-tail quantiles of the $`P_i(w)`$ at levels
```math
z+\eta-i/(QR).
```
These lie in $`(0,1]`$ and drop by $`1/(QR)`$ per step. The [score alignment proof](fibers.md#align-the-scores-for-analysis-only) uses only this gap. Thus for fixed $z$, equation (5) there holds on the full score interval $J$. Its proof uses the exact accepted and rejected answers on the compared words regardless of how well a list performs.

For this fixed $z$, a list at $w$ can catch at most $b$ stages that have values appearing for the first time there. Every further hit is a repetition of a quantile of an earlier stage. By [the charging lemma](fibers.md#repetitions-force-too-much-growth) there are at most $`(R-1)d(M-1)`$ repetitions summed over $I$ and the stages. This bounds the fraction of caught quantiles at every $z$ by the term in parentheses in (1).

Finally a finite integer random variable has its own distribution when read at a uniformly random upper-tail quantile in $`(0,1]`$. Indeed each value occupies an interval of length equal to its probability. For fixed $i$, translating the interval $`0\lt z\le1-\eta`$ by $`\eta-i/(QR)`$ omits length exactly $`\eta`$ from the full unit interval. Integrate the preceding bound in $z$ and charge the entire missing length as successes. This proves (1). The proof is just addition of lengths of finitely many intervals. It also allows randomized lists independent of the hidden input given the observed score.

## An asymptotic consequence on the difficult side

Assume $`s\le P^a`$ for a fixed positive $a$ and $`M=o(v)`$. Fix $`0\lt\epsilon\lt1`$. Use
```math
R=\lfloor v^{1-\epsilon/2}\rfloor,\qquad
n=\left\lfloor c' v^{\epsilon/4}/\sqrt{\log_2 v}\right\rfloor,\qquad
d=\min(n+1,\lfloor\sqrt{v/M}\rfloor),\qquad Q=v
```
for small fixed $`c'\gt0`$. The embedding fits. We have $`Rd=o(v)`$ from $`d\le n+1`$, $`Md=o(v)`$, $`|I|=\Omega(v)`$ and $`d\to\infty`$. Both $T$ and the test price are polynomial in $n$ with fixed exponents depending only on $`a,\epsilon`$.

Suppose **additionally** that the common polynomial bound on growing monotone windows fails even along any unbounded sequence of input orders. Then eventually there is a question exceeding this price. Otherwise a successful subsequence of $`(n,d)`$ for the worst-case price would contradict the assumption. On the corresponding all-positive law, even lists of size $`\lfloor v^{1-\epsilon}\rfloor`$ have success $`o(1)`$ by (1). In particular a large transcript range attained only on a few exceptional inputs of that law cannot explain the separation.

This is a necessary spread of the transcripts conditional on the unresolved window failure. It does not preclude a circuit producing so many distinguishable transcripts. The finite comparison (1) needs only the embedded instance, its specific monotone price hypothesis and the upper budget. It does not invoke the three independent lower premises.
