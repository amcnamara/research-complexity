# Random local maps subject to sparse pair restrictions

Use a block of $U$ positions with $2U$ ternary records, three ordered distinct names per record, all names internal. Each initial table bit is zero. A literal specifies a slot and a value of that name. There are unary bans on literals and conflicts between literals of different slots, including within a record. Allow a scale $z$ tending to infinity with $`U=\Theta(z^{10000d})`$ for a fixed integer $`d\ge2`$. Assume the following bounds.

* The unary counts in record $r$ and at label $c$, divided by $U$, are $`\delta_r`$ and $`\kappa_c`$. Their maxima are $`O(z^{-1800})`$ and $`\sum_r\delta_r^2=O(1)`$.
* There are $`O(U^2 z^{600})`$ conflicts and at most $`O(U z^{-2000})`$ at any literal. Discard conflicts involving banned literals.

Choose a uniform allowed print, **before** requiring the loop property. We prove that the expected number of mutual tails is bounded uniformly. We will also use two supply bounds. Relative to unrestricted ternary records zero at zero, the permitted fraction is at least

```math
\exp\big(-O(\textstyle\sum_r\delta_r+z^{600})\big).
```

For any fixed number $j$ of specified slots, the probability of specified labels there is $`O_j(U^{-j})`$. The constants are uniform under the displayed bounds. These conclusions do not by themselves force a unique loop. [Four-position guards](guards.md) give that step.

## The avoidance estimate

First choose independent uniform ordered distinct triples conditioned within each record on its unary and internal pair bans. Write $`\eta_r`$ for the fraction rejected in record $r$ before this conditioning. The union bound gives

```math
\eta_r\le\delta_r+\frac{e_r}{U(U-1)},\qquad
\sum_r\eta_r^2=O(1),\qquad \max_r\eta_r=O(z^{-1800}),
```

where $`e_r`$ counts internal conflicts. Indeed $`e_r=O(U^2z^{-2000})`$ and $`\sum_r e_r=O(U^2z^{600})`$. Draw the noninitial truth entries independently and fairly.

For two distinct records use a single event $E_i$ that some conflict between them occurs. Write $`p_i`$ for its probability and $`\Lambda=\sum_i p_i`$. We need the argument also when each independent row law has been reweighted by a bounded density, and for any subset of the events. In all cases $`\Lambda=O(z^{600})`$. At each record the sum of the probabilities of its incident events, **even conditional on any fixed contents there**, is at most $`\rho=O(z^{-2000})`$. Each selected literal has at most $`O(Uz^{-2000})`$ neighbors and each individual neighbor has probability $`O(1/U)`$. Use the same upper bound $`\rho`$ for all records. In particular for two events sharing a record, summing their intersection probabilities over unordered adjacent pairs costs at most $`O(\rho\Lambda)`$ by conditioning on that record.

Here is the needed local lemma calculation. Two events are neighbors if their record pairs meet. For any set of other events conditioned absent, the conditional probability of $E_i$ is at most $`2p_i`$. Induct on the size of the conditioning set. First impose absence of nonneighbors, which leaves the original probability. The remaining denominator is at least $`1-4\rho`$ by the induction bound and the union bound over neighbors. If no neighbors were present the conclusion already holds. This induction also gives positivity and the sharper bound $`p_i/(1-4\rho)`$. For a test on any fixed $s$ records the same argument gives an upper bound of its original probability divided by $`1-2s\rho`$.

For a lower bound on the conditional probability of $E_i$, first condition on absence of nonneighbors, subtract the intersections with the remaining neighbors and use a denominator at most one. The subtractions are bounded by twice the original intersection probabilities by the test estimate on at most three records. Multiplying successive avoidance probabilities, using $`\sum_i p_i^2\le\rho\Lambda`$ and expanding the logarithms, gives

```math
\log\Pr[\text{no event}]=-\Lambda+O(\rho\Lambda). \qquad (1)
```

Logs here are natural. This proves both supply bounds, including the product of the within-record acceptance fractions. The test estimate on fixed slots uses distinct ordered names in the original row law. It makes no claim of independence after conditioning.

## Tail weights

Use the notation of [the unary proof](../bit-name-exclusions/loops.md#expected-number-of-mutual-tails) at `08640bbcb545680505fe123c19ff1e2015314e63`. Identify a word with its support. For $`|I|=i, |J|=j`$ set $x=i/U$, $y=j/U$ and $`b(x)=(1-(1-x)^3)/2`$. Before conditioning on the cross-record events the row probability of a one on input $I$ differs from $b(x)$ by at most $`\eta_r+3/U`$. This follows by coupling with sampling with replacement. The deviations have bounded squared sum.

In the expectation of the number of tails sum over $I,J$ the probabilities of $`S(I)=J,\ P(J)=I`$. Relative to the independent row calculation for a fixed pair, the multiplier is the probability of avoiding all cross-record events under the independent row laws conditioned on these output bits, divided by the original avoidance probability. Zero-probability pairs contribute zero. Call the conditioned laws the tilted laws.

### Small and remote weights

The zero pair contributes one and no other pair with an empty support contributes. At $`0\lt i,j\le U/100`$ the [small-weight argument](../bit-name-exclusions/loops.md#small-weights) still gives a bound before the multiplier of

```math
\exp\big((1+\ln(1.52)-1.44)(i+j)+(j-i)\ln(i/j)\big)
```

per weight pair. To check its lower bound on total hit probability, the loss from a forbidden literal hitting $I$ sums to at most $`i\max_c\kappa_c`$. For an internal forbidden pair with a prescribed label in $I$, the sum of its probabilities over all rows costs $`O(i z^{-2000})`$, using at most $6U$ slots per label and the literal degree bound. A hit at an unspecified slot costs in total $`O((i/U)\sum_r(\delta_r+e_r/U^2))=o(i)`$ by sampling without replacement. The row upper bound follows from $`\max_r\eta_r=o(1)`$. Thus the constants in the cited estimate apply.

For the tilted numerator ignore all cross-record events touching rows required to output one. The original cost removed is at most $`(i+j)\rho`$. At every remaining row the tilt density is at most two. Except when a triple hits the input support its tilt density is at least one. Hence the reduction of the retained event sum is at most the sum of original event probabilities with such a hit in either incident record. Conditioning on that record bounds this by $`O((i+j)\rho)`$, since the sum of row hit probabilities is $O(i+j)$. By (1) the multiplier is at most $`\exp(O((i+j)\rho+\rho z^{600}))`$. The negative linear coefficient still gives a convergent sum.

Outside the small square and a fixed small neighborhood of $`(\theta,\theta)`$, $`\theta=(3-\sqrt5)/2`$, one of $`|x-b(y)|, |y-b(x)|`$ stays bounded away from zero. The [binomial deviation estimate](../bit-name-exclusions/loops.md#away-from-fixed-weights) gives exponential decay for the independent rows. The crude reciprocal avoidance cost $`\exp(O(z^{600}))`$ is subexponential in $U$.

### Central weights

In the small neighborhood take $`|b'|\le3/4`$ and all relevant one and zero probabilities bounded below. Put

```math
D=|y-b(x)|+|x-b(y)|.
```

Write $`\Lambda'`$ for the sum of event probabilities under the tilted laws. These laws have bounded densities, so (1) bounds the multiplier by $`\exp(\Lambda-\Lambda'+o(1))`$. For a moment regard $I,J$ as independent uniform subsets of their fixed sizes. We prove

```math
\mathbb E_{I,J}\exp\big(2(\Lambda-\Lambda')\big)
\le\exp\big(O(1+z^{600}D)\big). \qquad (2)
```

For each row and each chosen triple, average over its truth bits. The chance of a one is half the indicator of touching the input support. Divide the probability of the required output by its row mean to get the tilted density on triples. Replace these denominators by $b(x)$ or $1-b(x)$ for successor records and the counterparts at $y$ for predecessor records. The resulting sum $F$ differs from $`\Lambda'`$ uniformly by $`O((\max_r\eta_r+1/U)\Lambda)=o(1)`$.

For the mean of $F$ fix two triples contributing to one conflict event. At the finitely many distinct coordinates tested, the probabilities under the uniform fixed sizes differ from independent Bernoulli bits of parameters $x,y$ by $O(1/U)$ in total variation. This follows by sampling at most eight positions without replacement, treating repeated positions as the same bit. For two records of the same map the output bits are distinct and independent of the input bits in the Bernoulli comparison. For opposite maps, unless each triple reads the other's output position, at least one output bit is absent from both triples' input variables. The supports $I,J$ refer to separate words here. Average that output first. For example, if a successor triple has chance $q$ of output one given its inputs, its mean density over the output bit is

```math
yq/b(x)+(1-y)(1-q)/(1-b(x))=1+O(D).
```

The remaining density is bounded and has mean $`1+O(D)`$ by the same calculation. This also works with shared input positions. The reciprocal case has total original weight $O(1)$ even without the conflict requirement, since for each of $U^2$ opposite record pairs the two independent triples read both prescribed positions with probability $`O(U^{-2})`$. Thus $`|\mathbb E F-\Lambda|=O(1+\Lambda D)`$.

For concentration, write $F$ as a sum over conflicting pairs of triples with coefficients their original probabilities. Assign to each bit of $I,J$ an influence bound equal to a fixed constant times the total coefficient of terms mentioning that bit as input or output. The sum of bounds is $`O(\Lambda)`$. Each is $`O(\rho)`$. For the output role this follows from the record bound. For the input role condition on the row containing the label and use the same conditional incident bound, summed over $2U$ records that each use it with probability $O(1/U)$. Consequently the sum of squared bounds is $`O(\rho\Lambda)=o(1)`$.

Reveal the bits of each support in decreasing order of their bounds. Conditional on the preceding bits, the two continuations after revealing one bit can be coupled by changing it and swapping one later bit of the same word, by uniformity on the remaining slice. The two conditional means differ by at most twice the current bound. At a deterministic reveal there is no difference. The bounded-increment exponential estimate for the resulting martingale gives $`\mathbb E\exp(2(\mathbb E F-F))\le\exp(O(\rho\Lambda))`$. Equivalently apply the elementary exponential bound to each centered increment and multiply conditionally. This proves (2).

Finally use the [unary likelihood estimate](../bit-name-exclusions/loops.md#near-the-positive-fixed-weight) for each map. For clarity, relative to homogeneous independent probabilities $b(x),b(y)$, call the two point likelihood ratios $A,B$. For fixed $I$ it gives $`\mathbb E_J A^4\le\exp(O(1+\sqrt U D))`$. Indeed the proof there for power two uses $`1+s\le e^s`$, averaging products on uniform subsets and a bounded quadratic remainder. Replacing both factors two in its exponent by four gives the stated estimate under the same squared-sum bound. The reverse estimate holds for $B$. Hölder with exponents $4,4,2$ and (2) therefore costs at most $`\exp(O(1+\sqrt U D))`$, as $`z^{600}=o(\sqrt U)`$. The two homogeneous binomial masses together are bounded by $`O(U^{-1})\exp(-U D^2)`$ by Stirling and the binary relative entropy bound. Absorbing the linear loss and using contraction about $`\theta`$ gives a summable two-dimensional Gaussian bound as in the unary argument. This completes the expectation estimate.
