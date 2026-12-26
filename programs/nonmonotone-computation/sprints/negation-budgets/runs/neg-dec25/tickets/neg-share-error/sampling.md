# Moving a sampled tournament below a short prefix

This lemma compares distributions of **whole comparison rows**. It controls the sum of absolute errors across every row pattern at once. Everything concerns finite signed measures. Write $`\|\lambda\|_1=\sum_x|\lambda(x)|`$. We use $`(a)_j=a(a-1)\cdots(a-j+1)`$.

## Signed sizes

Fix a positive integer $b$ and $`\eta\gt 0`$. For every sufficiently large integer $Q$ there is a signed law $`\pi`$ of norm at most $`1+\eta`$ on integer sizes in $`[\rho Q,Q/2]`$ for some fixed $`\rho\gt 0`$, such that

```math
\sum_a\pi(a)f(a)=f(0)\qquad(\deg f\le b). \qquad (4)
```

Take $`b+1`$ distinct positive fractions below one half. Fix all but the smallest. As the smallest tends to zero, the Lagrange coefficients at zero tend to one there and zero elsewhere, since the limiting nodes are still distinct. Fix the fractions so the absolute sum is strictly below $`1+\eta`$. Round down after multiplication by $Q$ and use the actual interpolation coefficients. Continuity after dividing nodes by $Q$ gives (4), with $`\rho`$ half the smallest fraction. This is equality for polynomials, with no assumption that the coefficients are nonnegative.

## Conditional comparison

Fix integers $`1\le t\le s\le M`$, with $t$ fixed and $`p=s/M`$ in $`[\rho,1/2]`$. Take a tournament on $M$ vertices in which every $t$-set has at least $`M^\alpha`$ common dominators, for a fixed $`0\lt \alpha\lt 1`$. A common dominator beats every member of the set. Place a uniform sample without replacement of $`s-a`$ vertices of this tournament in positions $`a+1,\ldots,s`$ of a tournament on $`m\ge s`$ vertices. Earlier positions through $a$ beat the whole sample. The sample beats every later position. Give the $m$ positions a uniform bijective labeling independent of the sampling. Internal orders before and after the sample will play no role.

Mark $t$ fixed labels. Let $`R_a`$ be the subprobability law of all comparisons incident with at least one mark, **restricted to all marks landing in the sample**. It includes this landing probability. Given any $`H\gt 0`$ there is an integer $`b=b(H,\alpha)`$ such that for any signed law of sizes $`0\le a\le M^{\alpha/12}`$ of norm at most two satisfying (4),

```math
\left\|\sum_a\pi(a)R_a-R_0\right\|_1=O(M^{-H}). \qquad (5)
```

The bound is uniform in the tournament and in $m$. Constants may depend on $`t,\rho,H,\alpha`$. In particular the degree can be chosen **before** $`\rho`$.

Condition on the identities in the original tournament of the $t$ marked vertices, in fixed label order. Given landing, they are a uniform ordered sample independently of $a$. Among the other $`M-t`$ vertices classify each by its vector of responses against the marks. Call the counts of the all-winning and all-losing types $D$ and $E$. These are distinct types. The only bound needed on type sizes is $`D\ge M^\alpha`$.

For a row observation let $w$ be its number of common dominators. For the winning type the sample supplied $`w-a`$ vertices. For the losing type subtract $`m-s`$ before computing the number supplied. For all other types the observed count is the supplied count. Conditional on the resulting counts the assignment of types to unmarked labels is uniform, including the contributions from the two outside parts. The marked comparisons themselves are fixed by the conditioning.

All count probabilities on the common support have the following ratio to their $`a=0`$ values. Each unaltered type factor cancels. The first ratio is the ratio of landing probabilities.

```math
\begin{aligned}
L_a(w)&=\frac{(s-a)_t}{(s)_t}
\frac{\binom{M-t}{s-t}}{\binom{M-t}{s-t-a}}
\frac{\binom D{w-a}}{\binom D w}\\[0pt]
&=\prod_{j=0}^{a-1}
\frac{(M-s+1+j)(w-j)}{(s-j)(D-w+1+j)} . \qquad (6)
\end{aligned}
```

In particular the expression handles the landing probability and does not require an additional normalization. The total observed size is fixed, so any vector possible for one law with $`a\le w\le D`$ is possible under the other.

## A polynomial in the displacement

Use the window $`|w-pD|\le D^{2/3}`$. It lies on the common support as regards the winning type for all large $M$. The total mass outside it under each $`R_a`$ is at most $`2\exp(-\Omega(D^{1/3}))`$. In fact $`w-a`$ counts the intersection of a fixed $D$-set with a uniformly chosen $`(s-t-a)`$-set among $`M-t`$ names. Equivalently draw **$D$ names** from the latter population with $`s-t-a`$ successes. Its mean after adding $a$ differs from $`pD`$ by $`O(t+a)`$. Apply the [sampling without replacement bound, Proposition 1.2](https://arxiv.org/pdf/1309.4029#page=2) to both tails with sample size $D$. This accounts for possible atoms missing from the common support as well.

Write $`e=w-pD`$. Cancelling the leading factors in (6) gives the following ratio at index $j$.

```math
\frac{(1+(1+j)/(M-s))(1+(e-j)/(pD))}
     {(1-j/s)(1+(1+j-e)/((1-p)D))}.
```

Every perturbation of one has magnitude $`O_\rho(D^{-1/3})`$ uniformly in the window, since $`a\le D^{1/12}`$. Expand each logarithm to order $h$ in its perturbation, for fixed positive integer $h$. Sum these polynomials in $j$ for $`0\le j\lt a`$. The result $`U(a)`$ is a polynomial of degree at most $`h+1`$ in $a$ with zero constant term, for instance by summing in the binomial basis. The full logarithm and $U$ are $`O(D^{-1/4})`$. Taylor remainder bounds on a fixed neighborhood of one give

```math
|\log L_a(w)-U(a)|=O_h(D^{1/12-(h+1)/3}).
```

Truncate $`\exp U`$ at order $h$. This gives a polynomial in $a$ of degree at most $`h(h+1)`$, constant term one and uniform error $`O_h(D^{-(h+1)/4})`$ for $`L_a(w)`$. The constants here can depend on $`\rho`$. Choose $h$ so $`\alpha(h+1)/4\ge H`$ and take $`b=h(h+1)`$. By (4) the signed average of the polynomial is one. On the window the remaining absolute error is $`O(M^{-H})`$ times the **original probability** of each observation. Sum these probabilities, add the tails with the bound on the norm of $`\pi`$, and average over the marked identities. This proves (5) without multiplying by the number of row patterns.

The requirement that the right endpoint $s$ stay fixed is used in (6). Translating an entire block with a moving right endpoint would alter the all-losing count too. No lower bound on $E$ has been assumed.
