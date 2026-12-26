# A slowly growing matching number can force superpolynomial cost

[Surplus register](../../../../../../OBLIGATIONS.md) · [Exact checks](stars.py) · [Sign cancellation](Signs.lean)

Fix $`m=2n`$ rows and $n$ holes. A graph $G$ on the holes specifies which pairs are exempt from the within-row rule in every row. Keep as sources the $m$ empty rows, the $`n\binom m2`$ same-hole collisions between distinct rows and the $`m(\binom n2-|E(G)|)`$ within-row pairs outside $G$. Every source indicator may be multiplied by any conjunction of board literals of either polarity. Call this a column. Let $`T(G)`$ be the least sum of absolute real coefficients for an identity equal to one on the whole Boolean cube of $mn$ bits. This is the pointwise model of [Potechin and Zhang, Definitions 5–9 and Proposition 12](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), with selective functionality. There are no promises, auxiliary variables, degree caps or errors.

Label each term by a source it refines, breaking ties arbitrarily. Let $`E_*(G)`$ be the infimum of the empty-row charge alone, allowing unlimited total payment to all other sources. Both costs are nondecreasing under adding edges to $G$ since this deletes sources.

**Answer.** Take $`1\le c\le n/4`$ vertex-disjoint stars with $`q=\lfloor(n-c)/c\rfloor`$ leaves each, plus any remaining isolated vertices. Then

```math
T(G)\ge E_*(G)\ge
\sqrt n\, e^{-O(c)}(n/c)^{c/2}. \qquad (1)
```

In particular one can use $`c=\lceil\log\log n\rceil`$ for all large $n$. The matching number and the minimum vertex cover size are both $c$. There are fewer than $n$ missing pairs per row. Yet $`\log T(G)/\log n`$ tends to infinity. Even the graph containing **all** pairs meeting the centers has matching number $c$ and obeys this lower bound. This refutes sufficiency of the matching criterion in [the earlier question](../ge-surplus-pairs/verification.md).

The proof works with a single signed measure supported on boards with no collisions and at most two marks in each row. Every double uses a center and its own leaf. Thus all collision and retained within-row sources vanish on the support. If every refined empty-row column has absolute mass at most one, applying the measure to an arbitrary identity gives the lower bound by its total mass. The measure is fixed before any coefficients or labels are chosen.

## A star with many leaves

For one center and $`q\ge3`$ leaves use $`2q`$ private row labels. In a hole the letter zero means empty and a nonzero letter specifies its unique marked row. Any literal conjunction in that hole gives the empty set, a singleton nonzero label, or an arbitrary set containing zero.

Partition the labels into $q$ fixed pairs. Assign them to the leaves by a uniform random bijection. Independently orient each assigned pair by a fair coin, writing $`u_i`$ for the candidate of leaf $i$ and $`v_i`$ for its mate. With this choice fixed, use the product of the following signed weights.

* In leaf $i$ give $`u_i`$ weight two and zero weight minus one, with all other letters absent from the support.
* The center is always marked. On each $`u_i`$ give it weight $`1/(2q)-1`$ and on each $`v_i`$ weight $`1/(2q)+1`$.

Average over the bijection and orientations. All factors have signed total one, including the single center factor summed over its $`2q`$ labels. Distinct leaves can never share a nonzero label. Only one leaf can share its candidate with the center.

**Calibration.** Every product of the allowed tests has absolute mass at most one. Give the center any allowed subset $U$ of its nonzero labels. With orientation signs $`\epsilon_i\in\{-1,1\}`$ its tested sum equals

```math
\frac{|U|}{2q}+\sum_i(\mathbf1_{v_i\in U}-\mathbf1_{u_i\in U})
=\frac{|U|}{2q}+\sum_i d_i\epsilon_i,
\qquad d_i\in\{-1,0,1\}. \qquad (2)
```

Let $t$ leaves have nonzero singleton tests. They must specify labels in distinct pairs, or the mass is zero. The chance the bijection assigns the required pairs is $`1/(q)_{\underline t}`$ with falling factorial notation. Condition on this assignment and the other pair assignments. Averaging over the $t$ pinned orientations fixes their candidates, with the factors two exactly offsetting their probabilities. The constant in (2) after this conditioning has absolute value at most $`1+t`$.

Each unpinned leaf test has the form $`2\mathbf1_{u_i\in S_i}-1`$ if zero is allowed. A contradictory test kills the entire term. As a function of its own remaining sign each factor is a constant sign or that sign times a constant sign. Hence up to an overall sign the product is a product of distinct independent signs. Its expectation times (2) is either the constant term, one linear coefficient, or zero, according as the product involves zero, one or more than one sign. This proves an absolute bound of

```math
(1+t)/(q)_{\underline t}\le1. \qquad (3)
```

Indeed for $`1\le t\lt q`$ the first denominator factor is at least $`t+1`$. For $`t=q`$ use $`q!\ge q+1`$ since $`q\ge3`$. Averaging over assignments preserves the bound. The distinction at small $q$ is real. For $`q=2`$ pin the two leaves to specified labels from different pairs and allow the center exactly the other two labels. This gives $`(1/2+2)/2=5/4`$.

## Counting occupied labels

Write $p$ for the number of distinct nonzero labels occurring in a word. Let $`H_q(y)`$ be the signed sum of $`y^p`$ on the star. Counting the center as a new label would give $`y(2y-1)^q`$. Correct this count when it takes the label of a present leaf. These $q$ events are disjoint, and each requires the leaf weight two and the center weight at its candidate. Thus

```math
\begin{aligned}
H_q(y)&=y(2y-1)^q+(1-y)2yq\left(\frac1{2q}-1\right)(2y-1)^{q-1},\\[0pt]
x^{q+1}H_q(1/x)&=(1+v)^{q-1}(1+2qv),\qquad v=1-x .
\end{aligned}\qquad (4)
```

In particular a single center makes a contribution proportional to the **number of its leaves** in the linear factor. Inequality (3) explains how this survives the literal tests.

## Deleting and restoring one row

More generally suppose $G$ contains disjoint stars with leaf counts $`q_1,\ldots,q_c\ge3`$, and write $`h=n-c-\sum_i q_i`$. Extra edges can be ignored. Use the signed star factors and give each of the other $h$ holes two private labels, each of weight one, with weight minus one at zero. The latter factors also pass every test and their analogue of (4) is $`2-x=1+v`$.

All $`2(n-c)`$ labels fit in $`m-1`$ rows. Inject them uniformly without replacement and average the product of the block laws over injections. This gives a signed law $L$ of total one, invariant under relabeling the $`m-1`$ rows. For fixed injection each literal test pulls back to an allowed test, so the product bound survives. Injectivity ensures disjoint labels across factors, making their distinct counts additive.

Use the principle of [Tripodo, Lemmas 8–9](https://hexagonmath.org/pdf/2611.01187v1#page=3). For each word on $m$ rows give it the weight of any one word with the same zero positions and nonzero equality pattern on $`m-1`$ rows. Such a word exists since $`n\le m-1`$. Give all boards with same-hole collisions weight zero. Restricting to any empty row and deleting it returns exactly $L$ on the remaining rows. This proves the required bound for every literal refinement of every empty row.

A pattern with $p$ distinct nonzero labels has $`(m)_{\underline p}/(m-1)_{\underline p}=m/(m-p)`$ times as many realizations as before. Hence the total mass of the extended test is

```math
\begin{aligned}
M&=m\int_0^1\mathbb E_L x^{m-1-p}\,dx\\[0pt]
 &=m\int_0^1 (1-v^2)^{n-1}(1+v)
   \prod_{i=1}^c\frac{1+2q_i v}{(1+v)^2}\,dv .
\end{aligned}\qquad (5)
```

This follows by (4) applied to a finite signed sum. All the integrand factors on the last line are nonnegative, so there is no parity requirement on $c$ or $n$.

For the balanced stars of (1) restrict to $`\sqrt{c/n}/2\le v\le\sqrt{c/n}`$. Here $`v\le1/2`$, $`\log(1-v^2)\ge-2v^2`$ and $`q\ge n/(2c)`$. It follows that

```math
E_*(G)\ge M\ge\sqrt{nc}\,e^{-2c}
     \left(\frac{2}{9}\sqrt{\frac nc}\right)^c . \qquad (6)
```

This proves (1). For $c$ proportional to $n$ a direct positive rate also follows from (5). Indeed for $`q_i\ge3`$ and $`0\le v\le1/2`$ each ratio is at least $`1+v`$ because $`1+6v\ge(1+v)^3`$. On $`[c/(16n),c/(8n)]`$ the log integrand without $m$ is at least $`-2nv^2+cv/2\ge c^2/(64n)`$. Thus $`M\ge(c/8)\exp(c^2/(64n))`$.

If all pairs meeting a given set of $c$ holes are omitted, choose the balanced star subgraph for $`c\le n/4`$. For larger $c$ first take any $`\lfloor n/4\rfloor`$ of those holes as centers, allowing the others to supply leaves. This gives exponential cost at every positive density of centers. For unbounded $`c=o(n)`$ the factor in (6) has logarithm $`(c/2)\log(n/c)-O(c)`$ beyond its polynomial prefactor. Dividing by $`\log n`$ gives unbounded ratios along any subsequence with $`c\to\infty`$, by splitting at $`c=\sqrt n`$. The earlier [fixed-cover construction](../ge-surplus-pairs/blocks.md) supplies the reverse polynomial implication. Thus for this incident-pair family the exact criterion for polynomial mass is $`c=O(1)`$.
