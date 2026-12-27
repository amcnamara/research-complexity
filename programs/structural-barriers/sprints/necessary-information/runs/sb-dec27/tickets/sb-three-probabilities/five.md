# Dimension five and an unbounded number of fresh rows

**Candidate theorem with a finite step.** The [dimension-four theorem](four.md) extends to $K=5$ under the same hypotheses. In particular the three given probabilities and their multiplicities are arbitrary. This includes the dimension where [the earlier reciprocal comparison fails](../sb-erasure-mean/obstruction.md).

Use the same reduction as for dimension four. Once coloop bits are averaged out, dimension at most four already works by that proof. Thus take a spanning prefix $X$ with no coloops in dimension five. The arrays $F_i$ obey $s_i\le5/9$ by [extension counting](four.md#bounding-the-mass-on-a-set-of-normals). We use the weights

```math
\lambda_1=89/100,\qquad\lambda_2=\lambda_3=167/250
```

with multiplicities at least $2,3,3$ respectively. The test (4) in [the tilt comparison](tilt.md#conclusion) holds by the rational checks in [light.py](light.py). More explicitly use the series for $\log(1+x)/x$ through the term $x^4/5$ at $x=1/31$ as an upper bound, and truncate $B$ at $j=40$ subtracting $(5/9)^{39}/(41(1-5/9))$ for the remainder. It remains to bound $\sum_v\max_i\lambda_i F_i(v)$ by one.

Call the words $Xv$ with weight two or three light. They are nonzero and the map $v\mapsto Xv$ is injective.

## Light words do not span the image

Let $r$ be the rank of the weight-two words. As in [the transposition argument](four.md#distribute-the-weight-two-directions), assign each normal to a maximizing group with fixed tie priority. Write $r_i$ for its group's rank at weight two and $b_i$ for its group's rank through weight three. Then

```math
\sum_i r_i=r,\qquad
\alpha_i\le \frac54+\frac{b_i}{12}+\frac{r_i}{6}.
```

The second inequality allows $1/4$ per independent normal, an extra $1/12$ for weight at most three and a further $1/6$ for weight two.

In the quotient by the span of the weight-two words, let $t$ be the rank of the images of the weight-three words. Here $t\le4-r$. The number of their distinct cosets is at most $2^{t-1}$ for $t\gt0$ by odd parity, and zero for $t=0$. Every weight-three word uses at most one position of each weight-two clique since otherwise subtracting a pair gives a forbidden weight-one word. Hence two such words in one coset differ just by choices within cliques. They have the same parity in each clique, including singleton positions. The transpositions show that a whole coset of weight-three words is assigned to one group.

A group given $u_i$ such cosets has $b_i\le r+u_i$. A group given none has $b_i=r_i$. Thus the following bounds hold, using at most one group receiving a coset in the fourth line.

| $r$ | Maximum number of cosets allowed by parity | Upper bound for $\sum_i b_i$ |
|---|---|---|
| 0 | 8 | 8 |
| 1 | 4 | 7 |
| 2 | 2 | 8 |
| 3 | 1 | 7 |
| 4 | 0 | 4 |

Consequently $\sum_i\alpha_i\le29/6$. By extension counting and Cauchy,

```math
\sum_v\max_i\lambda_i F_i(v)
\le\sum_i\lambda_i\frac{\alpha_i}{2+\alpha_i}
\le\sum_i\lambda_i-2\frac{(\sum_i\sqrt{\lambda_i})^2}{6+29/6}\lt1 .
```

The last inequality holds even replacing the square roots by the lower bounds $94339/100000$ and $81731/100000$ for the two weights.

## Light words span the image

Choose a basis of $r$ weight-two words extended by $5-r$ weight-three words. Use the corresponding normals as coordinates. The columns of this basis of words are the rows of the fixed matrix in these coordinates. There are at most $15-r$ nonzero rows. Discard zero positions by conditioning on how many of them were sampled. For each score also condition on the number $b$ of sampled fresh tail rows, excluding the current row $y$. This leaves a uniform choice of $j$ positions from the nonzero prefix with $y$ adjoined. The score at fixed $j,b$ is the sum over those subsets of their probabilities of spanning after $b$ fresh rows, divided by the number of subsets. Normalizing a nonnegative mixture by its mean gives a convex combination of the normalized components with positive mean.

For a subset of ordinary prefix rows leaving dimension $d$, let $s(b,d)$ denote full-rank probability on $b$ independent uniform rows of length $d$. Without $y$ the component contributes $s(b,d)$ to its unnormalized sum at index $j$ equal to the subset size. With $y$ it contributes $s(b+1,d)$ to the mean at index $j$ one larger. When $d\gt0$ its contribution to the magnitude at each nonzero normal annihilating that subset is

```math
\frac{s(b+1,d)-s(b,d)}{2^d-1}
= 2^{-b-1}s(b,d-1).
```

Indeed the success gain from $y$ outside the span is $s(b,d-1)-s(b,d)$, and the indicator of that span has equal character coefficients $2^{-d}$ on the annihilator. The column product for $s$ gives the equality including infeasible sizes. At $d=0$ the magnitude is zero.

For $b\ge4$ the magnitude is nonincreasing in $b$. For $d=1$ it halves, and for $2\le d\le5$ the next ratio is

```math
\frac{1-2^{-b-1}}{2(1-2^{d-2-b})}\le1 .
```

The mean is nondecreasing. For $j\ge1$ it is positive at $b=4$ since a subset can include $y$. At $j=0$ there is no dependence on $y$. It suffices to check $0\le b\le4$ for the pointwise maximum over normalized arrays, irrespective of the total tail length.

### Arithmetic and enumeration

[light.py](light.py) adds basis words in order. Within a block of equal earlier columns only the number of new ones matters. New positions start with all earlier bits zero. Rejecting a dependent next word is safe, and the final tests impose minimum weight two and exact weight-two rank. Every valid presentation up to permutations of positions is covered. Different bases can give multiple presentations of the same prefix.

For each presentation the program sums integer counts, scaling probabilities by $2^{25}$. It bounds the maximum of **all** the normalized arrays over $b,j$ before using the weights. The largest sums of these coordinatewise maxima are shown below.

| $r$ | Presentations | Largest sum |
|---|---|---|
| 5 | 447 | $49570/64701$ |
| 4 | 469 | $326013236/441313665$ |
| 3 | 491 | $11251739273/15832409775$ |
| 2 | 635 | $72111174235/106119077526$ |
| 1 | 974 | $88315829/136533681$ |
| 0 | 1704 | $1148222/1871793$ |

Every entry is below one, so the same mass bound holds for the weighted maximum of any three mixtures. This completes the comparison. [light_check.py](light_check.py) cross-checks the set of presentations by grouping columns by their first one and checks the arrays directly by enumerating fresh rows for two smaller examples. The counting routines import the [parent code](../sb-erasure-mean/finite.py) at `baedee31fb2cdcf83f2ee19cdc805eea8895dece`. The dimension-five proof depends on integer enumeration, with no formal verification of that computation.
