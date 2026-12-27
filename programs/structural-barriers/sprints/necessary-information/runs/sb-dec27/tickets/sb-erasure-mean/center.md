# A comparison through the receiver with fewest rows

**Candidate, arbitrary finite field, source dimension and number of users.** Condition on the individual counts $m_1,\ldots,m_L$ with the masks still independent uniform subsets of those sizes. If all counts except possibly one equal $m$ and the exception has count at most $m$, the [actual mean dominates the redraw](fibers.md). In particular the result holds conditional on every equal-count profile. We average over the actual intersection, including its size. The proof does not replace that intersection by independent rows.

There is an intermediate comparison for **arbitrary counts and even fixed masks**. Pick a receiver with fewest rows as center. Share every row it receives among all recipients of that row. Redraw independently per occurrence on all other rows. Write $S$ for the success probability of this intermediate experiment. Then

```math
S\ge R
```

even on the six-pair example where $T=0\lt R$. The difficult comparison for general counts is between the actual sharing and this intermediate experiment.

## The center comparison for fixed masks

Write $A$ for the center's set of rows and $B_i$ for each other set. Condition on the values of the rows in $C=A\cap\bigcap_i B_i$. Project away their span, leaving dimension $d$. Drop these positions everywhere, retaining the notation $A,B_i$ for the remaining sets. Write $`a=|A|`$, $`b_i=|B_i|`$, $I_i=A\cap B_i$. Thus $a\le b_i$. Use $s(b,d)$ for the span probability with $b$ uniform rows. The redraw now succeeds with probability $s(a,d)\prod_i s(b_i,d)$. We may assume $a\ge d$, since otherwise the bound is trivial.

Let $E$ be the event that the center spans. Given its matrix $X_A$, the leaves succeed independently in the intermediate experiment. For leaf $i$ write $`t=|I_i|`$, let $r$ be the rank on $I_i$, and set

```math
f(r)=s(a-t,d-r),\qquad g(r)=s(b_i-t,d-r).
```

The leaf success probability given $X_A$ is $g(r)$. The conditional probability of $E$ given just $r$ is $f(r)$. Thus $\mathbb E f=s(a,d)$ and $\mathbb E g=s(b_i,d)$. Where $f$ is positive, $g$ is positive. The function $g$ is increasing weakly with $r$. The ratio $f/g$, defined to be zero when $g=0$, is also weakly increasing. Indeed

```math
s(b,h)=\prod_{j=0}^{h-1}(1-q^{j-b})
```

for $h\le b$ by exposing independent columns, with zero probability when $h\gt b$. Increasing $r$ removes one factor at most one in the positive ratio, since $a\le b_i$.

The covariance of $f/g$ and $g$ is therefore nonnegative. Taking $Z_i=g(r)/s(b_i,d)$ under the center-success law gives

```math
\mathbb E[1/Z_i\mid E]=\frac{\mathbb E g}{\mathbb E f}\mathbb E[f/g]\le1 .
```

The rank variable and the two functions here can differ for every leaf. All the $Z_i$ are positive on $E$. For any positive numbers $z_i$,

```math
\prod_i z_i - 1 \ge \sum_i\ln z_i \ge \sum_i(1-1/z_i).
```

Take the conditional expectation to obtain $\mathbb E[\prod_i Z_i\mid E]\ge1$. Multiplying by the center probability and individual leaf means proves the result. No independence of the ranks on the $I_i$ was assumed. [Center.lean](Center.lean) verifies the reciprocal product estimate and the finite covariance comparison, allowing zero denominators off the conditioning event.

## From the actual experiment to the center experiment

Return to the original dimensions and notation before projecting. Fix $A$ and $X_A$. For a matrix of all rows define $h_b$ as the fraction of its $b$-subsets that span. Given the individual counts, each other receiver samples a uniform subset independently. For the actual experiment the probability of all leaf successes conditional on this fixed center is

```math
\mathbb E_{X_{A^c}}\prod_i h_{b_i}(X_A,X_{A^c}).
```

For the intermediate experiment it is the product of the separate means. When all $b_i=m$, Jensen for the power $L-1$ proves the comparison. Multiply by the center-success indicator and average, then use the preceding fixed-mask inequality. This includes $m=K$ for every user. The Jensen step uses independence conditional on the counts, **before** fixing the intersection. It would not apply directly after imposing an exact size of intersection or a prescribed pattern.

For equal counts, the argument even allows any common nonnegative bounded symmetric score on the selected rows in place of the full-rank indicator, comparing expected products. Conditional on $C$, write $H$ for the center score and use the probability law tilted by $H/\mathbb E H$ if its mean is positive. With equal counts, each conditional leaf mean is $\mathbb E[H\mid X_{I_i}]$ including the fixed common values. Its reciprocal after normalization has tilted expectation at most one, by cancellation on the positive part. The same product argument and Jensen apply.

## An exact remaining test for this approach

A sufficient condition for arbitrary count profiles is positive product correlation of the $h_b$ when some rows are fixed and the rest are fresh and uniform. Fixing the rows of the successful center is enough. One can expose the fresh rows successively. With one current row $y$, average all as yet unexposed rows separately inside each $h_b$ to form $F_b(y)$. If these functions always satisfy

```math
\mathbb E_y\prod_i F_{b_i}(y)\ge\prod_i\mathbb E_y F_{b_i}(y),
```

then induction on the number of unexposed rows proves the required comparison. This test averages without replacement from **all** positions, including the current one. It differs from [the earlier row comparison](ordered.md) in which the current recipients were fixed. A negative result on the sufficient test alone would not falsify the erasure theorem.
