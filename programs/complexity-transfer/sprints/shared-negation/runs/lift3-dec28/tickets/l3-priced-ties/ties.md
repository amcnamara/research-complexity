# From conditional price to a single clipped test

**GUARD · reuse · candidate.** Work with [the prescribed masks](moments.md), $`N=2M`$, $`d=g-1`$, and any pair of laws on the two required signs. Here the matrix need not be typical. In fact the positive implication below uses only the common weight window. A test has to be a physical positive circuit on the mask. We choose **one** exterior, cutoff and circuit after seeing the laws. No exterior, trial outcome or conditioning event is input advice.

Take $`1\le r\le N/d`$, $`i=\lfloor r/2\rfloor`$ and $`\rho=dr/N`$. Let $`p_j(l)`$ be the probability of count $l$ in a uniform $r$-set given total weight $j$. Write $`p=p_M(i)=\Theta((1+r)^{-1/2})`$ by the central binomial estimates. For each $r$-set $E$ let $a,b$ be the masses of **equality** to $i$ under the positive and negative laws respectively, and put $`w_E=(a+b)/(2p)`$. Given this equality separately on the two signs, let a test have conditional rates $x,y$ and conditional advantage $`\gamma_E=x-y\ge0`$. This is one test on all patterns with that count. Different tests for different patterns require paid routing. If a sign is absent at the tie, use a constant correct there and set $`\gamma_E=1`$. When neither occurs the same convention costs nothing.

## The cost of unequal masses

At the tie choose the best of rejecting, accepting and using the test. The following bound is sharp for these three alternatives. Drop the subscript on $\gamma$ temporarily.

```math
     \max(0,a-b,ax-by)
        \ge\frac{a-b}{2}+\frac{a+b}{2}\frac{\gamma}{2-\gamma}.
                                                                       \qquad (23)
```

Indeed multiply the test by probability $`1/(2-\gamma)`$ and assign probabilities $`(1-x)/(2-\gamma)`$ to accepting and $`y/(2-\gamma)`$ to rejecting. The resulting two rates are $`1/(2-\gamma)`$ and $`(1-\gamma)/(2-\gamma)`$. The best deterministic choice attains at least the mixture. At $`x=1`$, $`y=1-\gamma`$, $`a=(1-\gamma)b`$ we have equality. For small $\gamma$, replacing $`\gamma/(2-\gamma)`$ by $\gamma$ can almost double the claimed centered gain. This is an obstruction to that inference from the two conditional rates alone.

For a chosen tie bit $H$ the positive output is

```math
   [\,|T\cap E|\ge i+1\,]\ \lor\space
          ([\,|T\cap E|\ge i\,]\land H).
```

If $H$ uses negative signs of exterior positions on the tie, supply the sign opposite position $j$ by $`[\,|T\cap(E\setminus\{j\})|\ge i\,]`$. It is correct on **every** tied pattern, including $`i=0`$. Positive gates suffice off the tie since the clip forces the output there. All these signs and count gates cost $`O((r+1)^2)`$ using prefix and suffix count tables and at most $`r+1`$ threshold pairs per omission. Every other producer is charged in the size $`u_E`$ of $H$. If it uses no opposite signs, the same bound applies.

## Averaging with a different price at each exterior

Put $`\beta_E=\gamma_E/(2-\gamma_E)`$. Let $E$ be uniform among the $r$-sets. Fix constants $`0\lt\theta\lt1`$, $`\eta\gt0`$. Retain the tests only on the set $`\mathcal H=\{E:w_E\ge\theta\}`$. Elsewhere give just the two constant tie alternatives. Suppose

```math
 \begin{aligned}
      V&=\mathbb E_E[w_E\beta_E\,1_{\mathcal H}]
                           \ge(1+\eta)\rho,\\[0pt]
      u_E+(r+1)^2&\le Q\gamma_E^2
                             \qquad(E\in\mathcal H).
 \end{aligned}                                                        \qquad (24)
```

Then some single clipped test of actual size $s$ and positive advantage $\delta$ attains

```math
                   s/\delta^2=O_{\theta,\eta}((1+r)Q).               \qquad (25)
```

In particular (24) suffices with **no common size or common conditional advantage** and no independence of the computed bits. The price condition for an absent sign just requires $`Q\ge(r+1)^2`$, necessary anyway for nonempty $\mathcal H$. One may also drop any other tests as long as the first line still holds with the reduced set and its total expected weight stays bounded below.

Here is the count computation. For each fixed word in the window the conditional masses under the uniform choice of $E$ satisfy $`p_{M+j}(i)=p(1+O(d^2/M))`$ for $`0\le j\le d`$. Use the adjacent ratio

```math
 \frac{p_{M+j+1}(l)}{p_{M+j}(l)}-1
    =\frac{(2l-r)M-(r-l)-rj}{(M-j)(M+j-l+1)} .                      \qquad (26)
```

This follows by cancellation in the hypergeometric probability. It works also at $`l=i-1`$ when nonnegative. Thus $`\mathbb E w_E=1+O(d^2/M)`$. Average the positive-minus-negative difference of open tails plus half the tie masses. This is the difference of expectations of a nondecreasing score, so by nesting its minimum uses weights $M$ and $`M+d`$. At those extremes it equals

```math
 -\frac12\sum_{j=0}^{d-1}
      \frac{(r-i)p_{M+j}(i)+(r-i+1)p_{M+j}(i-1)}{M-j}
              =-p\rho(1+O(d^2/M)).                                   \qquad (27)
```

Indeed adding a uniformly missing bit crosses either threshold at the stated rate. Here $`p_M(i-1)/p=i(M-r+i)/((r-i+1)(M-i+1))`$, including the zero case. Hence the numerator at $`j=0`$ is $`rp(1+O(1/M))`$. The error term in (27) is relative even for $`r=1`$.

Choose the best alternative at each $E$. Equations (23) and (27) give average advantage at least $`p(V-(1+O(d^2/M))\rho)=\Omega_\eta(pV)`$. For the mean square root of the gate price use the upper budget $`s_E^*=C(r+1)^2+u_E 1_{\mathcal H}`$ with an absolute $C$. Then

```math
  \mathbb E\sqrt{s_E^*}
       \le \sqrt C(r+1)+2\sqrt Q\,V/\theta
       =O_\theta(\sqrt Q\,V).
```

The first term is absorbed since $`\mathbb E[w_E 1_{\mathcal H}]\ge1-\theta-o(1)`$ and $`\beta_E\ge\gamma_E/2\ge(r+1)/(2\sqrt Q)`$ there. The maximum advantage divided by square root of budget is at least the ratio of the averages. This proves (25). The maximizer uses one actual cutoff. No averaging circuit is charged or needed for this step.

For example if every relevant conditional test satisfies $`\beta_E\ge(1+2\eta)\rho`$, take $`\theta=\eta/(4(1+2\eta))`$. Then (24) follows under the price hypothesis. For $`\rho=o(1)`$ a uniform margin $`(2+\epsilon)\rho`$ suffices for any fixed $`\epsilon\gt0`$. The rates can also be concentrated on selected exteriors, subject to (24). The test on a chosen exterior may depend on the conditioned laws.

## A converse at central even cuts

Return to [the single admissible matrix and two laws](boxes.md). Now take $r$ **even** and retain the central cutoff. For every exterior both signs occur at that same count. The actual conditional advantage $\gamma$ of the chosen answer on equality, of either sign, satisfies

```math
             \delta/p=\gamma-\rho+O(\rho d/M) .                    \qquad (28)
```

To see this directly, (7) of the box comparison gives both count distributions up to exponentially small relative errors on every pattern. At $`l=r/2`$ the first term of the numerator in (26) vanishes. Uniformly in $`0\le j\le d`$, the relative deviation from $p$ is thus $`O(rd^2/M^2)=O(\rho d/M)`$. On the two ordinary layers the open-tail difference is the negative of the first summand in (27) summed over $j$ **without** the factor one half, hence $`-p\rho(1+O(d/M))`$. Multiplying each conditional rate by its own mass proves (28). Odd $r$ can have a first-order imbalance at this scale.

In particular at $`s/\delta^2\le R`$, $`\delta\gt0`$ the tied computation must have

```math
          \gamma\ge(1-O(d/M))\rho
                      +\Omega(\sqrt{(1+r)s/R}).
```

The actual test can be used unchanged on equality. A nonconstant positive test attaining an inverse-polynomial advantage here needs $`s=\Omega(M)`$ since otherwise its output depends on at most $`s+1`$ positions, covered by (7) and uniform nesting. This fan-in bound follows by counting edges of the connected predecessor graph of the output. The price of the actual conditional witness relative to $\gamma^2$ must be $`O(R/(1+r))`$. Thus even where displacement is small, conditioning cannot avoid the factor of order $`1+r`$ in this comparison. The [restricted-query exclusions](queries.md) and [relaxed intervals](relax.md) prevent those answers even for a full exterior pattern. Averaging patterns of the same count changes their conditional probabilities by an exponentially small amount by (7).

For orientation, take a diverging even $`r=o(M/g)`$ and a conditional advantage of order $\rho$ above the sufficient constant. Then the target $`Q=o(M^3g^2/(1+r))`$ in (24) asks for $`u_E+(r+1)^2=o(Mg^4 r)`$. This is an almost linear price when $`r=M^{o(1)}`$. At $`r=\Theta(M/g)`$ bounded away from the transition it instead asks for a constant advantage and price $`o(M^2g^3)`$. Both comparisons concern a single positive bit. Neither small price has been obtained.

## Coverage

[Ties.lean](Ties.lean) checks (23), its sharpness, the cancellation in (26), the even case and the ratio-of-averages choice. [ties.py](ties.py) compares 7,986 imbalance configurations, including 1,118 failures of replacing the centered margin by the full conditional advantage, and 121 sharp cases. It checks 5,978 adjacent ratios, 590 centered tails and 2,574 even-cut comparisons. In 243 odd-cut examples the absolute error after dividing by $p$ is at least $`\rho/2`$. The finite examples test the stated mechanism. The asymptotic estimates and the circuit interpretation are hand proofs.
