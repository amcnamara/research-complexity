# A price on changing directions at strictly positive orders

**TENSOR · signed · author deduction.** This test uses the original [positive-price maps](span.md), without the secondary prices of [the selector test](anchor.md). It allows a gate to choose different input rows and output subspaces as the order changes. Large signed coefficients cost extra. The test is distributional only as a proof of necessity. No randomness is required of the graph.

## An order left unpredictable by all the right labels

Use independent uniform priorities $`L_{ia},R_{ij}`$ in the unit interval, smaller first. Here $L$ denotes left priorities, separate from the raw matrix in [equation (3)](span.md#what-is-available-in-an-actual-signed-graph). This samples independent uniform total orders in the selectors. Set $`A^j_{ia}=\mathbf1\{L_{ia}\lt R_{ij}\}`$ and $`N_0=tpq`$. Put $Z$ in the same space as $`M_A`$, with entries $`A^j_{ia}-R_{ij}`$ at positions $`(i,j;a,j)`$. The other entries are zero. Direct conditioning gives

```math
 \mathbb E[Z\mid R]=0,\qquad
 \mathbb E\langle Z,M_A\rangle=\mathbb E\|Z\|_F^2=N_0/6.                   \qquad (13)
```

Each entry contributes the integral of $`r(1-r)`$. For fixed output vector $u$ and unit input vector $b$, conditional on $R$,

```math
 \mathbb E[\exp(\lambda u^\top Z b)\mid R]\le \exp(\lambda^2\|u\|^2/8).      \qquad (14)
```

Indeed, for each $`i,a`$ group all terms sharing $`L_{ia}`$. These groups are independent and centered. The range length of one is at most $`\sum_j |u_{ij}b_{aj}|\le\|u_{i,:}\|\|b_{a,:}\|`$. The sum of their squared lengths is at most $`\|u\|^2`$. Apply the bounded-variable estimate in [Hoeffding's proof of Theorem 2](https://www.cs.rpi.edu/academics/courses/spring06/random/hoefding.pdf). For completeness, the second derivative of the log moment generating function is a variance under exponential tilting, at most the squared range divided by four by comparison with its midpoint. At zero the value and first derivative vanish. Integrating twice and multiplying the bounds proves (14). All vectors in this step may be chosen after seeing $R$.

## Menus of output subspaces

Allow a square-integrable bypass $`B(R)`$ and a finite menu per physical label. After seeing **all of** $R$, menu entry $h$ of label $g$ specifies a unit input row $`b_{gh}^\top`$ and an output subspace $`S_{gh}`$ of dimension $`d_{gh}`$. These choices are measurable in $R$. The index $`\theta_g`$ and output vector $`v_g\in S_{g,\theta_g}`$ may then depend on the entire order and be arbitrarily correlated across labels. Define

```math
 \begin{aligned}
 \widehat M&=B(R)+\sum_g v_g b_{g,\theta_g}^\top,\qquad
 \rho^2=\mathbb E\|\widehat M-M_A\|_F^2,\\[0pt]
 a_g^2&=\mathbb E\|v_g\|^2,\qquad
 h_g=H(\theta_g\mid R),\qquad d_g=\mathbb E d_{g,\theta_g}.
 \end{aligned}
```

Here $H$ is conditional Shannon entropy of a discrete index, in nats. Thus $`h_g\le\ln K_g`$ if each menu has at most $`K_g`$ entries. The cost $`a_g`$ is the root mean square Frobenius norm of this label's whole contribution. A reciprocal scalar rescaling of the two factors leaves it unchanged.

**Theorem.** For finite costs,

```math
 \boxed{\displaystyle
 \frac{N_0}{6}-\sqrt{\frac{N_0}{6}}\,\rho
 \ \le\ \sum_g a_g\sqrt{h_g+\tfrac12(\ln 2)d_g}.}                           \qquad (15)
```

Fix $`R,g,h`$ and take an orthonormal basis matrix $P$ for $`S_{gh}`$, with $d$ columns. For a fresh standard normal vector $Y$ of dimension $d$, write $`T=P^\top Z b_{gh}`$. The Gaussian exponential moment, followed by (14) at $`u=PY`$, gives

```math
 \mathbb E[\exp(\|T\|^2)\mid R]
   =\mathbb E[\exp(\sqrt2 Y^\top T)\mid R]
   \le\mathbb E[\exp(\|Y\|^2/4)]=2^{d/2}.
```

Both Gaussian identities follow by completing the square independently in each coordinate. On an index event of conditional probability $`p_h\gt0`$, the conditional mean of this exponential is at most $`2^{d/2}/p_h`$. Taking logarithms and applying Jensen bounds the conditional second moment of $`\|T\|`$ on that event by $`(\ln 2)d/2-\ln p_h`$. Weight by the event probabilities and average over $R$. Thus the **selected** projection has second moment at most $`h_g+(\ln 2)d_g/2`$. This is an elementary selection bound related to [Russo and Zou, Proposition 2](https://arxiv.org/pdf/1511.05219#page=4), which controls squared error for an adaptively chosen scalar statistic via mutual information.

Now pair $`\widehat M`$ with $Z$ in expectation. The bypass contributes zero by (13). The absolute contribution at each gate is bounded in expectation by Cauchy–Schwarz applied to the vector norm and the selected projection norm. One more application to the error in (13) gives (15). The argument permits every cancellation between terms.

## Actual gate costs and thresholds

Use (4) of [the span proof](span.md) on **any** one choice of genuine prefix continuations per order. For a nonzero raw row $`\ell_g^\top`$ restricted to the left-right prices take $`b_g=\ell_g/\|\ell_g\|`$ and $`v_g=\|\ell_g\|q_g(A)`$, where $`q_g(A)`$ lists that physical hinge's through-minus-before adjoints across the $tq$ destinations. Omit zero rows. One may first subtract a reference vector per gate into the bypass, even a reference depending on $R$. These are exact observations with $`\rho=0`$. This formulation allows signed fan-out, arbitrary depth and bases at ties. The price is on the actual product of the raw row norm and the size of the resulting coefficient vector.

For one fixed raw unit row and unrestricted output, the factor multiplying $`a_g`$ on the right of (15) can always be replaced by $`\sqrt{t/6}`$. Indeed $`\mathbb E\|Z b_g\|^2=t/6`$ by expanding one destination at a time and using conditional independence across left labels. If instead one subspace of dimension $d$ is fixed given $R$, (14) or the same range bound gives factor at most $`\sqrt{d/4}`$, by summing variances over an orthonormal basis. Use the best applicable bound at each gate.

In balanced sizes, write $`\overline{a^2},\bar h,\bar d`$ for averages over the $G$ physical gates, allowing unused gates with zero cost. For $`\rho\le(1-\epsilon)\sqrt{N_0/6}`$ with fixed $`\epsilon\gt0`$, Cauchy–Schwarz over gates yields

```math
              G\sqrt{\overline{a^2}\,(\bar h+(\ln 2)\bar d/2)}
                   \ \ge\ \epsilon N_0/6.                                  \qquad (16)
```

* If each gate has polynomially many possible lines after revealing the right priorities, even $`\overline{a^2}=O(n)`$ forces $`G=\Omega(n^{5/2}/\sqrt{\log n})`$. This includes sublinear numbers of lines. No bound on individual settings of the scalar on a line is needed beyond the stated aggregate moment.
* For average subspace dimension $`\bar d=o(n)`$ and $`\bar h=o(n)`$, the weaker gain target $`G=\omega(D\log D)`$ already follows if $`\overline{a^2}=O(n/\log^2 n)`$. With $`\overline{a^2}=O(n)`$ it suffices to have $`\bar h+\bar d=o(n/\log^2 n)`$.
* For the exact graphs even without a menu restriction, the fixed-row estimate forces $`\sum_g a_g\ge pq\sqrt{t/6}`$. A graph of counting-scale size must therefore have average gain at least of order $`\sqrt n/\log n`$.

These thresholds concern observable responses and impose no bit bound. The [square control](controls.md#a-change-of-continuation-with-identical-winning-vertices) explains the need to test signed gain separately. Its inflation concerns a supplied graph. It gives no necessary large gain in a minimum redesign. The error $`\rho`$ measures coefficient maps. Uniformly bounded scalar error over all real prices gives exact homogeneous support, hence exact maps. Finite-box scalar errors need a separate transfer.

## Robustness of the fixed span without any gain bound

The uniform orders also give an elementary robust version of the fixed-bank result. The pair-comparison moment is classical, see [Peng, Mukerjee and Lin, Theorem 2 and (7)](https://arxiv.org/pdf/1805.04648#page=5). With zero-one coding the covariance on the $pq$ positions in a selector, in left-then-right index order, is

```math
 \frac{I_{pq}+I_p\otimes J_q+J_p\otimes I_q}{12}
                    \ \succeq\ I_{pq}/12 ,
```

where $J$ is all ones. A bit has variance $`1/4`$. Distinct pairs sharing one label have joint probability $`1/3`$ and covariance $`1/12`$. Disjoint pairs and different selectors are independent. If every approximant lies in one fixed affine space of dimension at most $d$, project first to the allowed positions and then onto the orthogonal complement of that space's directions there. The residual variance alone gives $`\rho^2\ge(N_0-d)/12`$. So a small coefficient error cannot evade the fixed span by using arbitrarily large opposite terms. This last bound assumes the same affine space on all orders.
