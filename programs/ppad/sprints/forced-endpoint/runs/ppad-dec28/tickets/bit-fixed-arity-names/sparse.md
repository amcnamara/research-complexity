# Sparse forbidden patterns and mutual edges

This estimate generalizes [the two-field count](../bit-paired-exclusions/base.md) at `5f6cba3b3760eef17c89f1a0002e2fb7c4fa29a7`. It uses the original independent records before imposing **any** exclusions. This permits a single calculation for all arities, including internal exclusions.

## Hypotheses

There are $u$ positions and two maps $S,P$, each with one record per position. Each record has three ordered distinct internal names and seven free truth bits, with the initial bit zero. Start with independent uniform records. A slot is one particular name field. A literal fixes its value. A pattern $e$ prescribes a possible combination of values at distinct slots. Its size counts slots, even when several belong to the same record. Forbid an antichain $`\mathcal F`$ of nonempty patterns of size at most a fixed $h$. A print is allowed if it contains no forbidden pattern.

Put $`w_e=u^{-|e|}`$, $`\lambda=\sum_e w_e`$. Let $`a_r`$ be the sum of weights of patterns using record $r$, and $`b_j`$ the sum for those prescribing label $j$ anywhere. For a nonempty set of literals $C$ put

```math
L(C)=\sum_{e\in\mathcal F,\ C\subsetneq e}u^{-|e\setminus C|}.
```

Assume for some fixed $`\xi\gt0`$, with uniform constants,

```math
\begin{aligned}
\lambda&=o(\sqrt u),\qquad
\max_r a_r+\max_j b_j+\max_{C\ne\varnothing}L(C)=O(u^{-\xi}),\\[0pt]
\sum_r a_r^2+\sum_j b_j^2+\sum_{C\ne\varnothing}u^{-|C|}L(C)^2&=O(1).
\end{aligned}
```

We prove the following statements.

* The allowed fraction is at least $`\exp(-O(1+\lambda))`$.
* In the uniform allowed law any prescribed values at a fixed number $s$ of distinct slots occur with probability $`O_s(u^{-s})`$.
* In that law the expected number of mutual tails, the words $v$ with $P(S(v))=v$, is bounded.

The [guard argument](guards.md) uses these three conclusions to give a large count with exactly one mutual tail.

## Logarithm of avoidance

Consider any subset of the forbidden events $`E_e`$, also allowing a change to each independent record law with density bounded by a fixed constant. Put $`p_e=\Pr(E_e)`$ and $`\Lambda=\sum p_e`$ over the retained events. We have $`p_e=O_h(w_e)`$ with constants also depending on the density bound, by counting ordered distinct names. Adjacent events share a record. Write $`d_e`$ for the sum of probabilities of other adjacent events. Then

```math
\max_e d_e=o(1),\qquad
\sum_e p_e(p_e+d_e)=O_h\left(\sum_r a_r^2\right).
```

The sum of intersection probabilities over distinct adjacent pairs is bounded. With no common literal the cost is $`O_h(w_e w_f)`$, also when the requirements disagree. With common literals $`C=e\cap f\ne\varnothing`$, the intersection costs $`O_h(u^{-|e\cup f|})`$. The antichain makes $C$ proper in both, so the sum here is bounded by a constant times $`\sum_C u^{-|C|}L(C)^2`$ over nonempty $C$.

For any set of other events conditioned absent, the conditional probability of $`E_e`$ is at most $`p_e/(1-2d_e)\le2p_e`$. Induct on the conditioning size, first imposing the nonneighbors, independent of this event. If neighbors remain, conditioned on these nonneighbors their union probability is at most $`2d_e`$ by induction. This also proves positivity of the successive avoidance probabilities. For any test on a fixed number of rows the same argument bounds its conditional probability by at most twice its original probability, since its neighbor sum is $o(1)$. This proves the marginal assertion in the original law.

For a lower bound after conditioning on the nonneighbors, subtract the intersections with neighbors still to be excluded, using the last estimate on tests of at most $2h$ records. Dividing by the probability of excluding these neighbors can only increase the nonnegative remaining probability. Thus, multiplying successive avoidance probabilities and taking natural logarithms, we get

```math
\log\Pr[\text{avoid}]=-\Lambda+O(1). \qquad (1)
```

Indeed the errors from the upper bound, intersections and logarithm expansion sum to a bounded quantity by the preceding square estimates. This proves the first assertion. In (1) events of all arities can coexist even if the product of the largest local load with the entire mass is large.

## Weights of two words

Identify words with their supports. For $`|I|=i, |J|=j`$ put $x=i/u$, $y=j/u$ and

```math
b(x)=\frac{1-(1-x)^3}2,\qquad
p(x)=\frac12\left(1-\frac{(u-i)_3}{(u)_3}\right)=b(x)+O(1/u)
```

with falling factorials. For each pair $I,J$ the unconditioned probability of $`S(I)=J,\ P(J)=I`$ is

```math
p(x)^j(1-p(x))^{u-j}\,p(y)^i(1-p(y))^{u-i}.
```

Multiply this by the ratio of the avoidance probability under independent records conditioned on these outputs to the original avoidance probability. Call the numerator laws tilted. Sum over $I,J$ for the expected number of tails. The zero pair contributes one. Other pairs with an empty word contribute zero.

### Small and distant weights

For $`0\lt i,j\le u/100`$ the contribution at these weights before the ratio is at most

```math
\exp\big((1+\ln(1.52)-1.44)(i+j)+(j-i)\ln(i/j)\big).
```

Indeed $`1.46x\le p(x)\le1.52x`$ by the distinct-triple formula, the missing successor outputs cost at most $`\exp(-1.44i)`$, and likewise in reverse. Use $`{u\choose i}\le(eu/i)^i`$. This is [the small-weight estimate](../bit-name-exclusions/loops.md#small-weights) at `08640bbcb545680505fe123c19ff1e2015314e63`.

For the tilted numerator ignore events touching a record required to output one. This removes at most $`O_h((i+j)\max_r a_r)`$ from the original sum. All other rows may now use the tilt to zero output, with density bounded by two, leaving ignored rows untilted. An untouched input support gives density at least one, after averaging the truth entries. For a retained event the conditional probability a triple in its records hits the corresponding support is bounded by the indicator that a prescribed label lies in $`I\cup J`$ plus $`O_h((i+j)/u)`$, by uniform sampling of remaining distinct entries. Thus total additional loss of event probability is at most

```math
O_h\big((i+j)(\max_c b_c+\lambda/u)\big).
```

By (1) the log ratio is at most $`O(1)+o(1)(i+j)`$. The negative linear coefficient in the weight bound still gives a summable series.

Outside the small square and a fixed small open square about $`(\theta,\theta)`$, $`\theta=(3-\sqrt5)/2`$, one of $`|y-b(x)|,|x-b(y)|`$ is uniformly positive. The increasing function $b$ has just the two fixed points $`0,\theta`$, so compactness suffices. One of the two binomial masses is exponentially small in $u$ by the elementary binomial deviation bound. The reciprocal of original avoidance costs just $`\exp(O(1+\lambda))`$.

### Central weights

In a sufficiently small square about the positive fixed point $`|b'|\le3/4`$, and one and zero probabilities are bounded below. Write $`D=|y-b(x)|+|x-b(y)|`$. All tilted laws have bounded densities. Write $`\Lambda'`$ for the sum of event probabilities after tilting. By (1) the avoidance ratio is at most $`\exp(\Lambda-\Lambda'+O(1))`$. Now let $I,J$ be independent uniform supports at their given weights. We show

```math
\mathbb E_{I,J}\exp(\Lambda-\Lambda')\le
\exp(O_h(1+\lambda D)). \qquad (2)
```

For a fixed triple of names in a successor record, the probability of output one on $I$ after averaging the table is $q$, half the indicator of touching $I$. The tilted density on triples is $q/p(x)$ if its output bit in $J$ is one and $`(1-q)/(1-p(x))`$ otherwise. For predecessor records interchange the words and parameters. Thus $`\Lambda'`$ is a sum over patterns and possible triples in their participating records. Each coefficient is the unconditioned probability of these triples when they realize the pattern. It multiplies the product of the indicated densities.

For the expectation of each summand replace uniform supports by independent Bernoulli coordinates of parameters $x,y$. On at most $4h$ observed bits the total variation cost is $`O_h(1/u)`$, by coupling sampling without replacement with replacement. Repeated coordinates of one word remain identical. Make a directed graph on the participating records with an arrow to another record if the triple uses its output bit as an input. This only joins opposite maps. On an acyclic graph average an output which occurs in no other remaining factor as an input. For a successor the average at fixed inputs is

```math
yq/p(x)+(1-y)(1-q)/(1-p(x))=1+O(D+1/u).
```

Remove that factor and repeat, bounding the error at each step by boundedness of the other factors. This gives a mean $`1+O_h(D+1/u)`$ without assuming different triples have separate inputs.

Cyclic graphs have total coefficient $O_h(1)$. If a cycle uses a slot left unspecified by a pattern, one of the unspecified names must lie among at most $h$ specified output positions. For each fixed pattern this costs probability $`O_h(1/u)`$ conditional on its literals, so the total contribution is $`O_h(\lambda/u)`$. Otherwise a simple directed cycle of length $t\le h$ is prescribed. There are $`O_h(u^t)`$ choices including its slots. For a fixed cycle $C$ the total coefficient of patterns containing it is at most $`O_h(u^{-t})(1+L(C))`$ by the link bound. This covers cycles of every possible length. Thus $`|\mathbb E\Lambda'-\Lambda|=O_h(1+\lambda D)`$.

As a function of the two words at fixed parameters, one coordinate's change affects only products mentioning that bit. Its influence is bounded by a constant times the sum of their coefficients. In the output role at record $r$ this costs $`O_h(a_r)`$. As input at label $j$ it costs $`O_h(b_j+\lambda/u)`$ by the same unspecified-name bound. Therefore the sum of squared influences is $`O_h(1+\lambda^2/u)=O_h(1)`$.

Reveal the bits in decreasing order of these bounds. Conditional on the preceding bits the two possible continuations can be coupled by changing the revealed bit and changing one later bit of the same word in the opposite direction, using uniformity at fixed weight. The two conditional means thus differ by at most twice the current bound. At deterministic steps there is no change. Applying the bounded-variable exponential inequality to each centered martingale increment and iterating gives $`\mathbb E\exp(\mathbb E\Lambda'-\Lambda')\le \exp(O_h(1))`$. This proves (2).

The homogeneous binomial masses at $i,j$ have product at most $`O(1/u)\exp(-c uD^2)`$ for some constant $c\gt0$, by Stirling and the quadratic lower bound on binary relative entropy, with $p(x)-b(x)=O(1/u)$. The ratio averaged in (2) only adds a linear term in $D$ with coefficient $o(\sqrt u)$. Absorb it into half the quadratic with bounded cost. Contraction gives $`D\ge (|x-\theta|+|y-\theta|)/4`$. Each one-dimensional Gaussian sum is $`O(\sqrt u)`$, so the central contribution is bounded. This completes the expected-tail proof.
