# Independent cancellations after optimizing the response coordinates

**Signed · author deduction.** The [parent size test](https://github.com/amcnamara/research-complexity/blob/c4af289580a0276041083cf577ecb2ca30b82225/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/two-changing-banks/size.md) charges the sum of magnitudes of a supplied representation. Here one may change the scale of each gate response, combine small groups by arbitrary signed weights, reuse any label in many such combinations and choose a common output projection. The obstruction takes the form of **many** small positive singular values even after that optimization. All norms concern a finite table of true responses. Computation with unbounded precision remains allowed.

## Statement

Use [the anchored identity (8)](advantage.md) on the full bank product at one reference. Write $`e=m^2`$, $`d=tq`$ and $G$ for the physical label count. Sample $`A,C`$ independently uniformly for measurement. For an output-valued function $v$ put

```math
       \Pi v=v-\mathbb E[v\mid A]-\mathbb E[v\mid C]+\mathbb E v .
```

This is orthogonal projection off all separate functions of the two banks. Use mean square inner products on the finite table. Allow any fixed linear map $B$ on the destination vectors with $`\|B\|_{\rm op}=1`$ and $`\beta=\|B\|_F^2`$. It may be chosen after seeing the table. Identity gives $`\beta=d`$.

Assume each participating slot $`v_g`$ is on at most $K$ affine lines modulo separate terms. In the space of functions, form an arbitrary nonempty finite list of nonzero columns $`f_i`$, each a linear combination of at most $s$ different $`B\Pi v_g`$. Include arbitrary real rescalings and unlimited overlaps. Let $F$ be the map from coefficient vectors to linear combinations of these columns, using Euclidean norm on the coefficients. Require only that its image still contains the centered, transformed observed data columns $`B\Pi M`$. Using the original responses and discarding zeros always supplies such a list by (8).

Set $`p=\max(1,\lceil 4s\ln K\rceil)`$ and $`H=4\exp(1)(5s+2p)(1+2p)`$. For $`0\lt\epsilon\lt1`$, at least $`(1-\epsilon)e`$ **positive** singular values of $F$ are at most

```math
            \sqrt{\frac{HG}{\epsilon\beta e}}\ \|F\|_{\rm op}.               \qquad (26)
```

For balanced parameters, $K$ polynomial, $`\beta=\Omega(d)`$ and $`G=O(n^2\log n)`$, this ratio is $`O_\epsilon(s\log^{3/2}n/n)`$. Conversely if some such list has fewer than $`e/2`$ positive singular values at or below $`n^{-1/2}`$ times the largest, then

```math
                      G=\Omega\left(\frac{n^3}{s^2\log^2 n}\right).           \qquad (27)
```

Thus bounded group sizes give a near-cubic count under a quantitative hypothesis even when the single-gate flip readings are at chance. A constant lower ratio outside those exceptions gives $`\Omega(n^4/(s^2\log^2 n))`$. A few duplicate columns or exact linear dependencies are immaterial. The rank of $F$ is always at most $G$, regardless of the number of columns used in this test.

## Proof

Let $`Z_{ij,ab}=(2A_{ia}-1)(2C_{jb}-1)`$. We have $`\Pi M=Z/4`$. The functions $`B Z_{:,h}/\sqrt\beta`$, over data positions $h$, are orthonormal since the entries of $Z$ are pairwise orthogonal. Let $T$ be their $e$-dimensional span.

**Projection estimate.** Every allowed column $f$ satisfies

```math
                       \|P_T f\|^2\le H\|f\|^2/\beta.                      \qquad (28)
```

Introduce independent copies $`A',C'`$ and write
$`D f=f(A,C)-f(A,C')-f(A',C)+f(A',C')`$.
Since $f$ is centered on both banks, the four terms are pairwise orthogonal in mean square. Hence $`\mathbb E\|D f\|_{\rm Eucl}^2=4\|f\|^2`$. For a fixed unit data direction $x$,

```math
               \langle f,BZx\rangle
                   =\mathbb E\langle D f,B Z(A,C)x\rangle_{\rm Eucl}.
```

The three other terms have mean zero against this mixed test by conditioning. The difference cancels **all** separate terms pointwise, including the centering terms. Therefore $D f$ is in a union of at most $`K^{4s}`$ fixed linear spaces of dimension at most $`5s`$. Indeed the four-corner sum of four affine lines from a given label has at most four variable directions and a possible nonzero translation. Its linear span costs at most five dimensions per label.

For a fixed output subspace $S$ of dimension $k$ and integer $`p\ge1`$,

```math
      \mathbb E\|P_S B Z x\|_{\rm Eucl}^{2p}
        \le\prod_{a=0}^{p-1}(k+2a)(1+2a).                                 \qquad (29)
```

For completeness, for every fixed unit vector $y$, $`y^\top BZx`$ is a bilinear form in two independent sign vectors with coefficient matrix of Frobenius norm at most one. Replacing signs individually by standard normals increases even moments by the binomial expansion in the chosen variable. Conditional on the second Gaussian, the scalar moment is then its conditional variance to power $p$ times $`\gamma_p=\prod_{a=0}^{p-1}(1+2a)`$. That variance is distributed as a sum of independent normal squares with nonnegative weights of total at most one, so its $p$th moment is at most $`\gamma_p`$ by convexity. Finally take $y$ to be an independent standard Gaussian in $S$, using homogeneity instead of unit length. Its squared length has $p$th moment $`\prod_{a=0}^{p-1}(k+2a)`$ by integration by parts. Integrating over $y$ first gives the left side of (29) times $`\gamma_p`$, proving the estimate. Compare [the parent's (26)](https://github.com/amcnamara/research-complexity/blob/c4af289580a0276041083cf577ecb2ca30b82225/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/two-changing-banks/size.md#projection-proof).

Use (29) for the largest projection over the list of spaces. The expectation of its square is bounded by the root of order $p$ of the sum of the $`2p`$ moments, at most $`\exp(1)(5s+2p)(1+2p)`$. Cauchy–Schwarz and the exact norm of $D f$ give (28), taking the supremum over $x$ and dividing by $`\beta`$ in the squared estimate.

**Many small directions.** Let $R$ denote the range of $F$. Since $`T\subseteq R`$, the operator $`FF^\top`$ on $R$ is positive definite, and

```math
   \mathop{\mathrm{tr}}(P_T FF^\top P_T)
    =\sum_i\|P_T f_i\|^2
    \le H\|F\|_F^2/\beta
    \le HG\|F\|_{\rm op}^2/\beta .
```

At most $`\epsilon e`$ eigenvalues of the compression to $T$ can exceed the squared cutoff in (26). The subspace of $T$ on which the Rayleigh quotient is at most that cutoff has dimension at least $`(1-\epsilon)e`$. If the full operator on $R$ had fewer eigenvalues at or below it, its strictly higher eigenspace would intersect this subspace nontrivially. This proves (26), and (27) follows by taking $`\epsilon=1/2`$.

The comparison with [scalable frames, Definition 2.1](https://arxiv.org/pdf/1204.1880#page=4) concerns diagonal rescaling to a Parseval frame. The estimate here also permits sparse changes of generators and quantifies the dimension of the failure. Dense changes can take an orthonormal basis of the span, and no uniform control of (26) in the opposite direction has been proved for sparse changes on a minimum signed graph.
