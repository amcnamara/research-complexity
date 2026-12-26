# Count curvature on the first list

MIX · cr-feedback-bits · intermediate lemma for the continuous prior

We will need observed second derivatives of log likelihood, even though the first list itself is fixed. Later choices may favor exceptional first records. This file proves the bounds used to justify that selection.

## One independent pool

There are $k$ independent active bits in the pool, with probabilities $`q_i\asymp v`$, $`q_i\le1/2`$, $`0\lt v\le1`$. Each probability depends on its own scalar coordinate $`x_i`$, with first two derivatives bounded by $`Cv^2`$. Coordinates may be held fixed, with zero derivatives. Use the actual count law $P$ and let $s$ and $B$ be the gradient and **negative** Hessian of the log probability of the observed count in these coordinates. Put $`a=(q_i')_i`$ and $`E=(v^3/k)I`$ on the pool coordinates. For any vector $z$, writing $`R=a^T z`$, I obtain

```math
 \begin{aligned}
 z^T\mathbb E B z=\mathbb E(s^T z)^2
 &\le C\left(R^2/(kv)+z^TE z\right),\\[0pt]
 \|s_i\|_\infty+\|B\|_{\rm op}&\le Cv,\\[0pt]
 \mathbb E\|Bz\|^2
 &\le C\left(v^2 R^2/(kv)+z^TE z\right).
 \end{aligned} \qquad (3)
```

All expectations here are at fixed coordinates. The expected diagonal Fisher information is $`O(v^3/k)`$ per site.

### Deletion bounds

As in [cr-early, (2)](../cr-early/converse.md#the-cost-of-one-and-two-deletions) at `f811b73867047803d167a13f3fec04392fc4fefd`, write $`d_J`$ for the coefficient of $`(z_0-1)^{|J|}P_{-J}(z_0)`$ at the observed count divided by its probability. Here $`P_{-J}`$ denotes the probability generating polynomial with the factors indexed by $J$ deleted. In subscripts we list distinct indices. Put $`m=kv`$. We use

```math
 \mathbb E d_J^2\le C m^{-|J|}\quad(1\le |J|\le3),\qquad
 \mathbb E d_J^4\le C(m^{-2}+m^{-3})^{|J|}\quad(1\le |J|\le2).
```

For one deletion, replace the designated bit in the denominator by a common mean $`c v`$ below all means. This loses only a constant because the original probabilities dominate that law pointwise up to a factor two, and the numerator is unchanged. Represent each other bit as an independent mixture of a bit of mean $`cv`$ and a forced one, with random component probability at least half. Condition on the mixture indicators. With $r$ random bits including the designated one the score is the centered binomial count divided by $`r c v(1-cv)`$ by symmetry. The second and fourth moments are bounded by $`C/(rv)`$ and $`C((rv)^{-2}+(rv)^{-3})`$ by expansion. For each fixed positive integer $j$, $`\mathbb E r^{-j}\le C_j k^{-j}`$ by the binomial lower tail. Mixing back uses conditional Jensen. For multiple deletions split the pool into comparable parts separating these positions, multiply the independent scores and condition on the total to recover the stated ratio.

We have $`s_i=a_i d_i`$ and $`d_i-d_j=(q_j-q_i)d_{ij}`$. Subtract one anchor from all first derivatives and use the second-moment estimates. The residual squared norm is bounded by $`C v^6 k\|z\|^2/m^2\le C z^TEz`$. This proves the first bound in (3), including the Fisher identity by finite differentiation.

### Pointwise size

With $`K_{ii}=d_i^2`$ and $`K_{ij}=d_i d_j-d_{ij}`$ off diagonal,

```math
 B=\mathrm{diag}(a)K\mathrm{diag}(a)-\mathrm{diag}(q_i'' d_i).
```

Indeed the generating polynomial is affine in each bit mean. Each $`|d_i|\le C/v`$ by conditioning the labeled score. For distinct indices $K_{ij}$ equals minus the conditional covariance of the two bits given the count divided by $`q_i(1-q_i)q_j(1-q_j)`$. This covariance is nonpositive. In the two-bit conditional table the sign is that of $`p_{h-2}p_h-p_{h-1}^2`$ for count $h$ and remaining-count probabilities $p$. Log concavity follows inductively by convolving a log concave sequence without internal zeros with a bit. Expanding the new difference of square and product gives two shifted old differences and a nonnegative multiple of $`p_h p_{h-1}-p_{h+1}p_{h-2}`$. The conditional covariance matrix has zero row sums since the total is fixed. Hence the absolute off-diagonal row sums before denominator division are bounded by one. This gives $`\|K\|_{\rm op}\le C/v^2`$ and the pointwise bound in (3).

### Second moment of the Hessian

The diagonal term containing $`q_i''`$ costs $`Cv^4/m`$ per coordinate using one deletion. For the other term:

* When $`m\lt1`$, $`\mathbb E K_{ij}^2\le C m^{-3}`$ for all entries by the deletion bounds. The expected squared Frobenius norm after the two diagonal scalings is at most $`C k^2 v^8/m^3=C v^5/k`$, sufficient for (3).
* For $`m\ge1`$, entries have second moments at most $`C/m^2`$. For distinct $`i,j,l`$,
  $`K_{ij}-K_{il}=(q_l-q_j)(d_i d_{jl}-d_{ijl})`$,
  with second moment at most $`C v^2/m^3`$ by the fourth moments and Cauchy–Schwarz. For each row $i$ take an anchor $`l\ne i`$. After separating $`a_i K_{il} R`$ in the matrix product, the diagonal exception costs at most $`Cv^8\|z\|^2/m^2`$ summed over rows. The remaining differences cost at most $`C k^2 v^{10}\|z\|^2/m^3`$ by the squared Frobenius norm. Both fit $`C z^TEz`$. The anchor itself costs at most $`C k v^4 R^2/m^2\le C v^2 R^2/m`$. For $`k=1`$ use the diagonal estimate directly.

This proves (3).

## A simultaneous bound for the record

Now sum independent pools in a fixed list. Embed their vectors and matrices in the common coordinate space of dimension at most $n$. Retain only coordinates whose total charge $`e_i=\sum_{\rm pools\ containing\ }i v^3/k`$ is at most $`1/\log n`$. Zero derivatives elsewhere. Assume $`v\le1/\log n`$ and at most $`n^3`$ pool observations. Put $`G=\sum s`$ and $`B_*=\sum B`$. For any fixed diagonal scaling $J$ with bounded entries, put

```math
 M=I+\sum \frac{Jaa^TJ}{kv}.
```

Then except with probability at most $`n^{-40}`$,

```math
 \max_i |G_i|\le C,\qquad J B_* J\preceq C M . \qquad (4)
```

The constant is absolute for fixed derivative and scaling bounds. Scalar Bernstein gives the first conclusion from the diagonal Fisher bound, centered scores and the pointwise estimate, using a union bound. For the second apply [Tropp, Theorem 1.4](https://arxiv.org/pdf/1004.4389#page=4) to the independent centered self-adjoint matrices

```math
 X=M^{-1/2}J(B-\mathbb EB)JM^{-1/2}.
```

Their norms are bounded by $`C/\log n`$. The norm of the sum of their second moments is at most $`C/\log n`$ as well. Indeed centering can only decrease the second moment in positive semidefinite order. In the middle of the square, $`JM^{-1}J\preceq C I`$. Apply the last estimate in (3) to $`JM^{-1/2}z`$ and sum, using $`\sum E\preceq I/\log n`$ on retained coordinates. The sum of the rank-one terms without $`v^2`$ is bounded by the identity after normalization. Thus the upper tail at a sufficiently large constant is at most $`n^{-41}`$. The mean matrix is bounded by the first estimate of (3). This proves (4) with room for the scalar union bound.

We also have $`\mathbb E\|G\|^2\le C\sum e_i`$. The logarithmic threshold in (4) buys a bound for **every vector at once** in the observed first record. It does not require the vector to be chosen independently of that record.
