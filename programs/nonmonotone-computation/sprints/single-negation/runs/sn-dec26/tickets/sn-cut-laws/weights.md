# Tests on the prescribed masses

Assume uniform targets on even $`N\ge4`$ and retain $Y,c,C,r$ from [the moment equations (15)](growth.md#a-low-dimensional-gram-matrix). A list in the intermediate range can fail for arithmetic reasons even if some other mass vector of the same length succeeds.

## Dispersion

For the $t$ prescribed list entries put

```math
W=\sum_j\frac{(1-c_j)^2}{c_j},\qquad c_j=(N-1)w_j,\qquad r=t-N+1 .
```

A necessary condition is

```math
W\ge
\begin{cases}
1& t\text{ odd},\\[0pt]
1+(r^2-1)/N& t\text{ even}.
\end{cases}
\qquad (20)
```

Indeed $`\|Ya\|^2\le N\sum_j a_j^2/c_j`$ for every vector $a$ by the projection in (15). For odd $t$ take $`a_j=1-c_j`$. Since $`Yc=0`$, $Ya$ is a vector of odd integers. For even $t$, fix a raw position $i$ and take $`a_j=(1-c_j)Y_{ij}`$. Now $Ya$ is column $i$ of

```math
YY^\top-NI+J .
```

Its diagonal entry is $r$ and the others are odd integers. This proves (20). It applies to real weights without comparing them to any denominator grid.

For example all lists with $`1-c_j\le K r/N`$ and $`r=o(\sqrt N)`$ are impossible at large lengths for fixed $K$. Indeed any solution has $`1-c_j\ge0`$, $`\sum_j(1-c_j)=r`$ and $`W\le (Kr/N)r/(1-Kr/N)=o(1)`$. In particular lists within a constant times $`r/N^2`$ of $`1/t`$ per entry are impossible there. This covers the whole range up to the [logarithmic overhead construction](construction.md), which needs uneven probabilities. In the other direction merely having large dispersion does not supply the individual pair equations.

### All four pattern masses can be available individually

Suppose $`N=2^q\ge32`$ and $`t=N+s`$ is a multiple of four with $`N+4q-6\le t\lt2N-4`$. This range contains $`N+4q`$. Divide the draws into four groups of size $`t/4`$. Set $`c_j=(N-2)/t`$ on two groups and $`c_j=N/t`$ on the other two. The corresponding probabilities sum to one and obey [the cap (11)](small.md#cap-on-one-mass). For any single pair, label the first two groups $++$ and $--$, the others $+-$ and $-+$. This gives exactly the required masses and each pattern can be extended to a balanced coloring in every draw.

Yet these pair assignments cannot be made simultaneously, because

```math
W=\frac{(s+2)^2}{2(N-2)}+\frac{s^2}{2N},\qquad
W-1-\frac{r^2-1}{N}=\frac{(s+2)^2-(N-2)^2}{N(N-2)}\lt0 .
```

At the very same $t$ the constructive weights, split as needed, work. Thus even a test checking the cap and the exact joint law of the two endpoint colors separately for every pair can miss an obstruction. On this prescribed failure family, [polynomially dense lengths](cuts.md#lengths-and-cost) allow exact extraction from universal vector laws under full redesign.

## Rational dimension

Let $d$ be the dimension over the rationals of the span of the real masses, and $`T(N)`$ the minimum number of cut rows for the uniform targets with freely chosen positive weights. Then

```math
t\ge T(N)+d-1 .
\qquad (21)
```

In fact take the matrix with one column per assigned cut, one row per signed coverage bit and a final row of ones. The product with the weight vector is rational. Expand the weights in a rational basis of their span containing one, possible because their sum is one. Each nonconstant basis coefficient vector is in the matrix kernel, and the $`d-1`$ such vectors are independent because the weights span the whole space. Thus the matrix rank is at most $`t-d+1`$. While the positive support columns are dependent, move the weights along a dependence until one vanishes. The last row ensures any nonzero dependence has both signs. This preserves all equalities, so $`T(N)\le t-d+1`$. This shortening is for the lower bound alone. It does not replace the prescribed distribution in the circuit reduction.

The dependence on $d$ is sharp for the **choice** of weights. A minimal list has independent columns by the same argument and thus rational weights. Split one atom into $d$ positive pieces, taking the first $`d-1`$ sufficiently small and rationally independent together with one. At each choice the rational span so far is countable. The final piece is the rational mass minus the others. This realizes equality in (21) with repetitions. For explicit dyadic solutions the same splitting on [the weights (9)](construction.md#split-into-equal-and-opposite-halves) gives length $`N+4\log_2 N-6+d-1`$ and rational dimension $d$.

A different elementary obstruction is that $`\lambda=(N-2)/(4(N-1))`$ must be a subset sum of the prescribed weights. For dyadic $`N\ge4`$ and $`t\lt2(N-1)`$ equal weights already fail this test. Even when each individual sum is available, (20) and (21) still apply. [gram.py](gram.py) checks (20) on the constructions with two choices of weights and the strict obstruction on 3,998 lists with separately realizable pair patterns.
