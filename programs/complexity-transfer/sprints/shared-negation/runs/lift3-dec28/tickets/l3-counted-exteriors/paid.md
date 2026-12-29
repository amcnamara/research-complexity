# Paying for the large omission by a shared positive trial

**GUARD · reuse · candidate.** The [joined-weight construction](../l3-joined-weights/result.md) at `004ef366bd9a06a25aa1ad730b2cf5b6e12b3809` and [the check of its pinned construction](../l3-review-middle/review.md) at `b91f575a9a92cafe56fc8489b8dded7c359bb4f5` give an actual escape from the obstruction, including at the upper endpoint. This updates the comparison in the earlier intermediate [price](price.md) and [transfer](transfer.md) notes. The reviewed construction already gives the endpoint directly. Here we use it to answer what the counted tests can achieve, including the price of sharing through all cutoff levels.

Use [the exact mask problem](slices.md) as stated, with $`h=g`$, $`M=16P`$ and $`N=2M`$. Write

```math
                 E(z)=2^{37g+O(\sqrt{\log_2 z})}.
```

The absolute constant in this notation can increase to absorb fixed polynomial factors in $`\log z`$. The [packed single trial](../l3-review-middle/review.md#paying-once-for-the-repetitions) is a distribution of positive binary circuits on the mask of size at most $`M^3 E(M)`$. For **each fixed required mask**, the probability of a wrong answer is at most $`2^{-g}`$. This is the only trial property used here. It includes the internal votes of the construction. Individual draws need not be exact on all masks. Its guarantee for upper nullity $`7g`$ includes the interval of nullities in (1).

## A single clipped choice after the two laws

Choose any exterior of size $`r\gt0`$. Mark one exterior bit $x$. For one draw $H$ let $`H_0,H_1`$ be its restrictions setting that input to zero and one respectively. Use **the same draw** for the two restrictions. For a cutoff $i$ and exterior count $X$, let $`Z=X-x`$ be the count of the other exterior bits. Make the positive cut

```math
 [X\ge i+1]\lor
      \left([X\ge i]\land
         (([Z\ge i]\land H_0)\lor(x\land H_1))\right).              \qquad (39)
```

At equality $`[Z\ge i]=1-x`$, hence this routes exactly the evaluation on the actual mask. It is immaterial whether the other restriction meets the promised nullity. This gives an actual use of the two exterior signs. When $`r=0`$ simply use $H$ on the tie. For general $r$, both complete sets of count thresholds cost $`O(r^2+1)`$ gates. If all exterior negative rails are desired for a single cutoff, the omission thresholds in (25) give them at the same order. At all cutoffs together the two restricted copies suffice, with just $`O(r+1)`$ extra binary gates once the threshold tables have been paid.

For any two required laws and this fixed count and cutoff, the expected advantage loss against a perfect tie is at most

```math
                   2^{-g}\big(\mu[X=i]+\nu[X=i]\big).
```

Indeed only a wrong answer on equality can cause loss. This comparison needs no independence between trials on different words. Thus some deterministic choice does this well. To reach the transition precision for every growing $g$, choose a fixed desired $`H_*\gt0`$ and use an odd majority of $R$ independent draws before restricting. Majority error for one word is at most

```math
                 2^R 2^{-gR/2}\le 2^{-gR/4}.                       \qquad (40)
```

The least odd $`R\ge4(H_*+2)\log_2 M/g`$ makes the total loss below $`M^{-H_*}`$ for all sufficiently large orders. Trial copies, majority and counts still cost $`u\le M^3 E(M)`$. The hidden constant may depend on the fixed desired exponent. This proves that the perfect-tie optimum, even for one prescribed exterior and cutoff, can be approached to arbitrary fixed inverse-polynomial error at that price. The comparison with perfect ties holds pointwise for each pair of laws, then for the best choices and the minimum over pairs.

In particular at $`r=\lfloor N/(2d)\rfloor`$ and the middle cutoff, with $`d=g-1`$, we obtain a positive test of advantage $`\Omega(\sqrt{g/M})`$ for **every** pair of laws. In fact one draw suffices there. Average over the uniform exterior and the trial. The two average tied masses are $`O(\sqrt{g/M})`$ by the hypergeometric atom bound for every weight in the interval. The loss is thus $`O(2^{-g}\sqrt{g/M})`$, absorbed by the [ideal margin](boundary.md#what-the-tie-must-supply). At the transition one uses (40) to preserve the strict gap on either side of (13). Exact completion on every tie can instead use the whole reviewed exact supplier for $`M^4 E(M)`$. None of these displayed bounds on a **single** test establishes $`O(M^3)`$ for unbounded $g$.

With the actual larger advantage the [sampling receiver (28)](price.md#three-ways-of-using-a-completion) gives

```math
               s=O(M^5 E(M)/g+M^4/g^2).
```

For example $`g=\lfloor\ell/64\rfloor`$ makes this $`O(M^6)`$ and the total in (30) strictly below $`P^8`$ eventually. The next construction removes this sampling cost.

## One common partition with a tunable number of mistakes

Fix any $`0\le k\le g`$ and a partition into $`q=g+2k`$ nonempty exterior parts. In every part use (39) for all cutoffs, with one independent majority for that part, shared across its levels. In (40) let $R$ be the least odd integer at least

```math
                         \frac{16M}{g(k+1)} .
```

For a fixed input each part contributes its exterior count plus the answer of its own majority on the actual mask, by (29) and (39). The probability that at least $`k+1`$ answers are wrong is at most

```math
          2^q 2^{-gR(k+1)/4}\le 2^{q-4M}.
```

Indeed a prescribed set of wrong answers requires independent failures in those parts. There are at most $`2^{2M}`$ required inputs. Since $`q\le3g=o(M)`$, fix all the draws simultaneously with at most $k$ wrong parts on **each** promised word, on both signs. Correlated errors across words or cutoffs do not enter. The threshold at $`M+q-k`$ on the sum of all cut outputs is exact because

```math
         M+g-1+k\lt M+q-k.
```

Thus $`k=0`$ uses exactly $g$ parts and perfect ties on their actual counts. For even $g$ choose $`k=g/2`$ for $`2g`$ parts. For odd $g$ one may take $`k=\lfloor g/2\rfloor`$ and split one part into two with independent draws to get exactly $`2g`$ parts. The same bound with $`q=2g`$ still gives strict separation. The construction of [the simultaneous obstruction](linear.md#limit-of-the-statement) cannot extend through this range even at physical price.

The total size, counting the two restricted copies, is at most

```math
 \begin{aligned}
 s&=O\left(M^2+\sum_{j=1}^q r_j^2
                  +q(R M^3E(M)+R^2)\right)\\[0pt]
   &=O\left(M^2+ M^4 E(M)/(k+1)\right).                          \qquad (41)
 \end{aligned}
```

There are $`N+q`$ cutoff outputs and one quadratic threshold table on them. The part sizes sum to $N$. The number of actual trial copies is $`O(M/(k+1))`$. In particular a tolerated error budget of order $g$ reduces the required repetitions per part by order $g$ relative to the exact-ties implementation. This compares two implementations of this same counted construction.

## Both full closures and fixed degrees

At $`k=\lfloor g/2\rfloor`$ the price in (41) is $`O(M^4 E(M)/g+M^2)`$. At $`g=\lfloor\ell/32\rfloor`$ the supplier therefore costs $`P^{4+37/32+o(1)}`$ or less, within $`O(M^6)`$. Substitute this actual positive price into [the exact grid reduction (30)](transfer.md#fixing-the-draws-and-counting-physical-gates). The result on both full closures has size

```math
     O(P^6 E(P)/g^3+P^4/g^2+P^3)=o(P^8),\qquad
     \lceil\log_2(1+\lfloor P/g\rfloor)\rceil=\ell-L+O(1)
                    \quad\text{NOTs}.
```

The last asymptotic equality uses this logarithmic width. The extra $`P^4/g^2`$ term allows all separate cutoff tables. It is absorbed by the first term. All choices are fixed before the raw input. The graph, closures, singleton charge, shared selector and physical basis are exactly as in (30).

One may instead fold a **single** counted trial into the same outer draws. Use $`q=2g`$, $`k=\lfloor g/2\rfloor`$ with one draw per part. The probability of too many errors for each required input is at most $`2^{2g-g(k+1)}\le2^{-g}`$ for $`g\ge16`$. The price of this trial is $`O(M^2+g M^3 E(M))`$. For a fixed outer draw that requires an answer on a valid mask, apply the bound conditionally with fresh independent trials. At each required grid index the total failure is at most $`9\cdot2^{-g}`$ instead of $`8\cdot2^{-g}`$ in (30). The same majority bound $`2^{-Bg/4}`$ holds for $`B\ge16P/g`$ odd since $`1+(\log_2 9)/2\le g/4`$. Fix all choices by the very same union bound. This uses the positive dual on the complementary side, with the same trial error event as before dualization. The size is

```math
        O(P^5 E(P)/g+P^4/g^2+P^3) .
```

This version uses only the joint probability guarantee at a grid call. It does not charge one trial as a standalone exact circuit. For every fixed $`a\gt5`$, choose $`g=\lfloor\theta\ell\rfloor`$ with $`0\lt\theta\le1`$ and $`37\theta\lt a-5`$. This gives size $`o(P^a)`$ and $`\ell-L+O_a(1)`$ NOTs. For $`g=\Theta(\sqrt\ell)`$ or any more slowly diverging width the bound is $`P^{5+o(1)}`$ with saving $`\log_2 g-O(1)`$. The unscaled full width $`g=\lfloor\ell\rfloor`$ is covered by this estimate at degrees above 42. No restriction of the input classes or subsequence of orders is needed.

The [reviewed direct construction](../l3-review-middle/review.md#paying-once-for-the-repetitions) already gives $`P^5 E(P)/g^2+O(P^3)`$ with joint repetitions. Its unrestricted upper bound and the three original lower premises give $`K_a(P)=\ell-L+O_a(1)`$ for every fixed $`a\gt5`$. At eight this rules out the proposed lower midpoint and the stronger lower endpoint. The counted versions here explain precisely which extra information evades (38) and how much paying for it costs. No improvement to that unrestricted order is claimed.
