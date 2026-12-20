# Positive quadrature for the graph Gram criterion

**CHECK · i20-check-gram · 20 December 2026.** I verified [SYNTH](i20-synth-gram.md) at `3230bd9e5`. Before opening it I flagged the sign, zero eigenvalues, forbidden edges, truncation and the passage to uniform relative error. I had seen the title. Below are a second finite-mixture proof by matching moments, an exact signed test and an independent count including repeated directions.

## Claim and normalization

For an allowed graph on $n$ sites, use visible signs $`x_i,y_i`$. The target $P$ independently repeats the same strictly positive correlated pair, so its log density is a constant plus $`\sum_i(hx_i+ky_i+Jx_i y_i)`$ with fixed nonzero $J$. A component allows unary terms and cross-site quadratic terms along graph edges only. Let $B$ have real unit columns orthogonal across every nonedge, $`G=B^\mathsf T B`$ and

```math
L=\log\det(I+G).
```

Use natural logs. When $`L=o(n)`$ there are finite positive mixtures $Q$ of the allowed laws with $m$ components satisfying $`\log m=o(n)`$ and $`\sup_w |Q(w)/P(w)-1|\to0`$. Equivalently, the number of components is subexponential. Rank $`d=o(n)`$ suffices by $`L\le d\log(1+n/d)`$. The graph may have bounded clique size.

Write $`j=|J|`$, $`\sigma=\mathrm{sign}(J)`$, $`s_i=\sqrt{j}(x_i+\sigma y_i)`$ and $`\mu=Bs`$. The key family of **unnormalized** positive tables is

```math
T_z(w)=P(w)\exp(z^\mathsf T\mu-\|\mu\|^2/2).
```

Since $`s_i^2/2=j+Jx_i y_i`$, the diagonal cancels the within-site term for either sign. What remains is unary plus $`-\sum_{i\lt k} G_{ik}s_i s_k`$, which vanishes termwise at nonedges. All operations are finite on every fixed word and field. Integrating against standard Gaussian measure gives exactly $P$ by completing the square.

For any positive quadrature weights $`a_z`$, use atoms $`T_z/\sum_w T_z(w)`$ with probabilities proportional to $`a_z\sum_w T_z(w)`$. This normalizes the raw integral **once**. If its ratio to $P$ is within $u$ of one uniformly, the total mass lies in the same interval and the normalized ratios lie in

```math
\left[\frac{1-u}{1+u},\frac{1+u}{1-u}\right]\quad (u\lt1).
```

Hence TV tends to zero and the reverse second moment tends to one.

## An independent finite construction

Restrict to the column span of $B$, of dimension $`d\le n`$. Put $`E=\sum_i\lambda_i/(1+\lambda_i)`$ where the eigenvalues are those of $G$. The condition $`E=o(n)`$ is equivalent to $`L=o(n)`$. Indeed $`E\le L`$. Conversely weight each positive eigenvalue by $`w_i=\lambda_i/(1+\lambda_i)`$. Using $`\log(1+x)\le x`$ and concavity,

```math
L=\sum_i w_i(1+1/\lambda_i)\log(1+\lambda_i)\le E+\sum_i w_i\log(1+\lambda_i)\le E\left(1+\log(1+n/E)\right).
```

There is no division by a zero eigenvalue. Split the **output** directions of $B$ by eigenvalues of $`BB^\mathsf T`$ above or at most $`\tau=\sqrt{E/n}`$. Denote dimensions by $`d_1,d_2`$. Then $`d_1\le 2E/\tau=o(n)`$, $`d_2\le n`$. Since $`\|s\|\le2\sqrt{jn}`$, the second part satisfies $`\|\mu_2\|\le2\sqrt{jn\tau}`$. The first part may be as large as order $n$ in norm. We therefore use a region adapted to the shifts.

Take the compact set of fields

```math
\mathcal K=\{Ba+u:\|a\|\le 2\sqrt{jn},\ \|u\|\le4\sqrt n\}.
```

Each shifted Gaussian gives this set probability at least $`1-2^{n/2}\exp(-4n)`$ by the exponential moment of one quarter the squared standard Gaussian norm. A ball of radius only $`O(\sqrt n)`$ around zero would fail here. For instance all columns could agree, and signs could give $`\|\mu\|=2\sqrt j\,n`$.

Use the small directions as one block and split the other directions into $`(\tau,1]`$ and $`(2^k,2^{k+1}]`$ for integers $`k\ge0`$. Omit empty blocks. In a block with upper eigenvalue bound $b$ we have

```math
|z_b^\mathsf T\mu_b|\le (2\sqrt{jnb}+4\sqrt n)\,2\sqrt{jnb}=:A_b
\qquad(z\in\mathcal K).
```

Use a Taylor polynomial for each factor $`\exp(z_b^\mathsf T\mu_b)`$ of degree $`m_b=\lceil8(A_b+\log(n+2))\rceil`$. The relative error for $`|x|\le A_b`$, with $`p=m_b+1`$, is at most

```math
\exp(2A_b) A_b^p/p!\le\exp(2A_b)(\mathrm e A_b/p)^p\le (n+2)^{-5}.
```

There are at most $n$ nonempty blocks. Multiplying the polynomials and the exact scalar $`\exp(-\|\mu\|^2/2)`$ therefore gives uniform relative error $`u_n=o(1)`$ for the likelihood factor on the whole set. Positivity holds for large $n$.

Match all monomials having total degree at most $`m_b`$ in each block separately under standard Gaussian measure restricted to $`\mathcal K`$. After normalizing that measure the moment vector lies in the convex hull of a compact set. Carathéodory, using the constant coordinate, gives at most

```math
\prod_b \binom{d(b)+m_b}{d(b)}
```

nodes with positive weights, where $`d(b)`$ denotes block dimension. Restore the restricted mass. The same nodes work for all words. The true restricted integral and the weighted sum of exact likelihood factors agree on the polynomial approximation. If the true mass is $p$ and the weighted mass is $q$, the common approximation is between $`(1-u_n)p`$ and $`(1+u_n)p`$ and also between the corresponding multiples of $q$. Thus $`|q-p|\le4u_n p`$ once $`u_n\le1/2`$. Since the true restricted mass tends uniformly to one, the normalization argument above finishes the construction.

To check the node count, the small block has degree $`O_j(n\sqrt{\tau}+\log(n+2))=o(n)`$ in at most $n$ dimensions. The middle block has degree $`O_j(n)`$ in $`o(n)`$ dimensions. Both log counts are $`o(n)`$ by the binomial bound using the smaller parameter. For block $`b=2^{k+1}`$, let $`d_k=d(b)`$. We have $`d_k\le n2^{-k}`$ by trace, and $`d_k=o(n)`$ for each fixed $k$. Its log cost divided by $n$ is bounded above by

```math
\frac{d_k}{n}\log\left(\mathrm e\left(1+C_j\,n2^k/d_k\right)\right)
\le 2^{-k}\log\left(\mathrm e(1+C_j 4^k)\right),
```

using monotonicity in dimension and a fixed constant $`C_j`$. This tends to zero termwise on the left and has a summable upper bound on the right. The total is $`o(1)`$. This argument allows arbitrarily small positive singular values and does not require an explicit efficient moment solver.

## Audit of the proposal bound

The parent's alternative uses the density of $`N(0,I+cBB^\mathsf T)`$ for $`c\ge1`$. In one singular direction with value $b$, coefficient $t$ and observation $z$, the excess in the claimed quadratic upper bound after multiplying by $`c(1+cb^2)`$ is

```math
t^2(1+cb^2)+c((z-bt)^2(1+cb^2)-z^2)=(t-cb(z-bt))^2 .
```

Left null directions contribute zero log ratio and right null coordinates merely enlarge the bound. The density ratio to this proposal for every shifted Gaussian is bounded by $M$ with

```math
2\log M=\log\det(I+cG)+4jn/c\le cL+4jn/c .
```

Choosing $`c=\sqrt{n/L}`$ works since $`0\lt L\le n`$. For rank $d$ one may instead use $`c=n/d`$ and $`\log\det(I+cG)\le d\log(1+n^2/d^2)`$. Scaling ratios by $M$ gives independent variables in the unit interval of mean $`1/M`$ for each word. Multiplicative Chernoff and a union over $`4^n`$ words give failure at most one half with the proposed $`\lceil3M\epsilon^{-2}(n\log4+\log4)\rceil`$ nodes. Importance weights for each node must include its atom normalizer. With $`\epsilon=1/(n+1)`$ this proves the same uniform claim and the stated rank-dependent count.

## Limits of the Gaussian comparison

For the balanced shifts, the output covariance is $`I+\mathrm{Var}(s_i)BB^\mathsf T`$ by independence. Maximum entropy gives sublinear mutual information if $`L=o(n)`$. For the reverse implication consider exact linear Gaussian observations with independent nonsingular noise, whitened to identity. Let $A$ have paired columns $`a_i,b_i`$ and write $`Z=Aw+\xi`$. Requiring the exact conditional on the word given $Z$ to be an allowed law forces $`a_i^\mathsf T b_i=J`$ and every nonedge column pairing to vanish, by uniqueness of the sign monomial expansion. Normalize the longer column at each site to obtain a representation $B$ with $`AA^\mathsf T\succeq jBB^\mathsf T`$.

Full support of the fixed pair law makes its two-dimensional covariance positive definite. Hence $`\Sigma=\mathrm{Cov}(w)\succeq\delta I`$ for a fixed $`\delta\gt0`$. Independence makes the sum of the individual pair informations a lower bound on total information. For a single pair, the squared change of the two posterior means is at most eight times squared TV, at most four times posterior divergence in nats. Conditional expectation dominates the squared norm captured by the linear predictor. With $`T=A\Sigma A^\mathsf T`$ and $`e(T)=\mathrm{tr}(T(I+T)^{-1})`$ this gives

```math
4I(w;Z)\ge\mathrm{tr}((I+T)^{-1}A\Sigma^2 A^\mathsf T)\ge\delta e(T)\ge\delta\min(1,\delta j)e(G).
```

The last step uses ordered eigenvalues and equality of the nonzero spectra of the two Gram products. This proves necessity for **sublinear information of exact linear Gaussian observations**. It gives no count lower bound for arbitrary finite mixtures, including alternative discretizations.

For triangle-free graphs, every neighborhood gives orthonormal columns. Including the diagonal yields $`\mathrm{tr}(G^2)\le2n`$ by Bessel. Cauchy–Schwarz applied to the square roots of $`\lambda/(1+\lambda)`$ and $`\lambda(1+\lambda)`$ gives $`e(G)\ge n^2/(n+\mathrm{tr}(G^2))\ge n/3`$. The four-cycle frame below attains equality.

## Bounded cliques and exact controls

[Alon and Szegedy, Theorem 1.1 and consequence (1)](https://web.math.princeton.edu/~nalon/PDFS/orthog1.pdf#page=2) give the required orthogonal-pair property at fixed sufficiently large clique cap for $`d^2`$ vectors in dimension $d$. The exponent in (1) grows without bound with that cap, and the lower bound on $d$ is then fixed. Their introduction attributes the dimension-four, 24-direction example to Füredi and Stanley.

For the explicit cap I counted all distinct supports, including nonmaximal cliques. Take nonzero vectors in four coordinates from zero and the two signs, of weights one, two and four, with first nonzero entry positive. Connect distinct nonorthogonal vectors. Exact counts of cliques of sizes zero through six are $`1,24,168,416,336,96,0`$. There can be no larger clique. For an ordered string of 18 directions to have every pair nonorthogonal, its distinct support must be a clique. A given support of size $k$ has $`\sum_{i=0}^k(-1)^{k-i}\binom{k}{i}i^{18}`$ onto strings. The total is 356,327,724,014,280, including repetitions.

Normalize and sample $`\lfloor4.01^t\rfloor`$ independent tensor words of length $t$ uniformly with replacement. Each 18-index set must pass this support test independently in all coordinates. Its expected contribution summed over sets is at most

```math
\left[356327724014280(4.01/24)^{18}\right]^t\lt3.67^t.
```

Delete a member of every remaining offending clique in a realization meeting the expectation bound. The surviving size is asymptotic to $`4.01^t`$, so dimension $`4^t`$ is sublinear. Restricting to any prescribed size using the first sufficient lower bound preserves this order because successive bounds have bounded ratio. Clique covers still require at least one clique per 17 sites.

[Python](i20-check-gram.py) also uses a rank-two frame in three dimensions with columns $`(5,0,0),(0,5,0),(3,4,0),(4,-3,0)`$ divided by five. Its graph is $`K_{2,2}`$, with nonzero Gram eigenvalues two and two. Set $`(h,k,J)=(3,-2,\pm25)\log2`$. Use fields $`2\sqrt{\log2}(a,b,0)`$ for integers between $`-15`$ and 15 on both axes, weighted before normalization by $`2^{-2(a^2+b^2)}`$. Every unnormalized product is a power of two. Checking the allowed edge expansion against the shifted density on all 492,032 sign-word-node cases and summing exactly gives uniform relative error below $`2^{-29}`$. If one uses the uncorrected field probabilities to mix normalized atoms, the central atom alone makes one word more than $`10^{12}`$ times too likely. This fixed example tests global normalization.

[Lean](i20-check-gram.lean) checks the envelope identity as an inequality, the shared polynomial relative estimate and sign cancellation using `propext`, `Classical.choice` and `Quot.sound`. The parent Python and Lean checks replayed. Asymptotic moment, spectral and information arguments are handwritten. No priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-gram.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-gram.lean)
```
