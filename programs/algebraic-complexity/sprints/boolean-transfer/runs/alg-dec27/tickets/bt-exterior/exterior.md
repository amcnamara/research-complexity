# Near the Boolean degree bound

## Finite statement

Take a single output on all of $`\mathbb F_2^N`$ computed with $g$ binary AND gates, free XOR, constants and fan-out. Write $P$ for its unique multilinear polynomial and $`P_d`$ for the homogeneous part of positive degree $`d=g+1-h`$, where $`0\le h\le g`$. The formal degree of an unreduced implementation may be exponential. No maximality or noncancellation is required of $`P_d`$. Count binary additions and multiplications in a division-free formal circuit over the same field, with free inputs, constants and reuse. Put

```math
 B_g(h)=[t^h](1+2t)(1+3t)^g,\qquad
 L=3g+3,\qquad D=2h+1 .
 \qquad (1)
```

The price polynomial here and all combinatorial bounds use ordinary integers. Write $`R_k(P_d)`$ for the dimension over the binary field of the span of all order $k$ mixed formal partial derivatives, including the polynomial itself at order zero. Then

```math
 \begin{aligned}
 C(P_d)&\le 100(N+L)L^3 D^2 B_g(h),\\[0pt]
 R_k(P_d)&\le \binom dk B_g(h),\\[0pt]
 \sum_{k=0}^d R_k(P_d)&\le 2^d B_g(h).
 \end{aligned}
 \qquad (2)
```

In particular $`B_g(h)\le3^h\binom{g+1}h=2^{o(g)}`$ for $h=o(g)$ by the binomial estimate, including $h=0$. This is the requested range. The derivative spaces of different orders have different degrees, so their dimensions add. If $`P_d`$ is zero the bounds hold trivially.

When all layers above $d$ vanish, even by cancellation, there is a sharper bound

```math
 \sum_k R_k(P_d)\le 2^d \sum_{q=0}^h\binom gq 2^{h-q}.
 \qquad (3)
```

We first give the supervisor's backward calculation and its formal compilation. A second calculation using affine systems improves the schedule count to (1). The top-layer argument for (3) is separate.

## Eliminate Boolean gates

Name the AND outputs $`y_1,\ldots,y_g`$ in topological order. Their inputs $`A_i,B_i`$ are affine in the original variables $x$ and the earlier placeholders. The output is affine in $x,y$. Remove its constant for the positive-degree question and call the remaining linear form $b$. This description allows the same output in both ports of any later gate.

Work in the Boolean algebra, reducing a repeated variable to a single occurrence. Identify its **vector space** of squarefree monomials with the exterior algebra on the variable names over the binary field. The exterior product is commutative here and a repeated factor gives zero. Use the operation appropriate to each step.

Eliminate $`y_i`$ backwards. A current polynomial splits as $`F_0+y_i F_1`$, with the two coefficients independent of $`y_i`$. The missed branch keeps $`F_0`$. The used branch keeps $`F_1`$ and multiplies it by $`A_i`$ then $`B_i`$ with Boolean reduction. Selection of $`F_1`$ is exterior contraction at that coordinate. A projection to zero implements the missed branch. Contraction of a simple wedge gives a simple wedge or zero. Indeed if a factor has nonzero coordinate, use it to clear that coordinate from all other factors, then delete it, accounting for its pivot. With no pivot the contraction is zero.

For one affine factor $`a=c+\sum_j a_j x_j`$ (including any remaining placeholders among the names), Boolean multiplication on the monomial $`x^S`$ splits as

```math
 a\cdot_{\rm Bool} x^S
 =\left(\sum_j a_j x_j\right)\wedge x^S
 +\left(c+\sum_{j\in S}a_j\right)x^S .
 \qquad (4)
```

Call these choices growth and loss. The two consecutive steps act on the support as updated by the first. Each missed gate costs one relative to maximal growth. Each used gate contracts once and can grow twice, losing one for each loss choice. A **schedule** fixes all those choices. With $q$ misses and $`\ell`$ losses its final degree is $`1+g-q-\ell`$ on every nonzero term. This proves the usual degree bound and selects exactly $`q+\ell=h`$ for the desired layer. All branch sums are binary. The reasoning applies to shared DAGs because each placeholder is eliminated once, after all uses have been combined.

## The diagonal action and a single coefficient

Give each loss a distinct formal parameter $`z_i`$. For this step multiply by $`1+c z_i`$ and make the diagonal linear substitution

```math
 x_j\longmapsto (1+a_j z_i)x_j
 \quad\text{in the exterior algebra}.
 \qquad (5)
```

The coefficient of $`z_i`$ on a monomial is precisely the second term in (4), including its constant. The entire desired output of the schedule is the coefficient of $`z_1\cdots z_\ell`$ after all the exterior operations. All intermediate steps are linear in their current exterior argument over the parameter ring. Later steps do not reuse the same loss parameter. Over the field of rational functions the unspecialized result is simple or zero by projection, contraction, linear substitution and wedging with one vector. This holds even when its constant term is zero.

To use just one univariate coefficient, for each subset $`E\subseteq[\ell]`$ set $`z_i=z`$ on $E$ and $`z_i=0`$ elsewhere. Sum these specializations, then take degree $`\ell`$ in $z$. Each monomial of parameter support $J$ occurs $`2^{\ell-|J|}`$ times. This is zero in the field unless $J$ is full. At total degree $`\ell`$, full support forces exponent one at every position. This costs $`2^\ell`$ specializations. The empty case costs one.

**A plain tie fails.** Take $`y_1=(1+x_1)x_2`$ and $`y_2=x_1y_1`$ with output $`y_2`$. Use both gates, with both growth choices at the second gate and both losses at the first. After contracting $`y_1`$ the support is just $`x_1`$. The first loss gives multiplier $`(1+z_1)^2`$ and the second gives one. Coefficient $`[z_1z_2]`$ is zero. A plain tie would give coefficient one at $`z^2`$. In fact the entire Boolean function is zero. Subset cancellation must precede the coefficient test in this implementation.

## Compile squarefree coefficients without listing supports

Fix the used set $U$ of size $u=g-q$. Set every missed placeholder to zero throughout. Postpone the used contractions by keeping their columns as required final indices, called sinks below. This is valid since after its contraction no subsequent affine factor involves that placeholder. Its retained column would neither be changed by a loss nor enter a growth vector. A missed column can likewise be projected away at the beginning since its early presence could never turn into absence under the exterior operations. Equivalently, wedging and the diagonal changes commute with the later deletion when their factor avoids the deleted letter.

Start a matrix $W$ with the row of $b$ on the original and used names. At growth append one row of linear coefficients. At loss apply (5) to the columns of the rows **already present**. Collect the scalar multipliers in $p$. At the end $W$ has $m=d+u$ rows. Write $`W=(V\ H)`$ with $N$ original columns and $u$ sink columns. For a set $S$ of $d$ original names the coefficient of its wedge after contraction is

```math
 w_S=p\,\det(V_S\ H).
 \qquad (6)
```

This is the alternating expansion, with signs trivial. It remains valid in singular cases. No pivot or division is used by the circuit.

For an indeterminate diagonal matrix $`X=\mathrm{diag}(x_1,\ldots,x_N)`$ compute the ordinary polynomial

```math
 p^2\det
 \begin{pmatrix}
 VXV^{\mathsf T}&H\\[0pt]
 H^{\mathsf T}&0
 \end{pmatrix}
 =\sum_{|S|=d} w_S^2 x^S .
 \qquad (7)
```

Indeed give the sink columns an extra diagonal of distinct indeterminates in $`W\,\mathrm{diag}(X,Z) W^{\mathsf T}`$. Cauchy–Binet gives squared minors times squarefree products of the diagonal entries. Selecting every sink entry gives the bordered determinant on the left. To see the last equality directly, take the determinant of the block matrix with blocks $`VXV^{\mathsf T},H,H^{\mathsf T},Z^{-1}`$ and multiply by $`\det Z`$. Eliminate the invertible lower block over the rational function field. In characteristic two the result is the determinant with the extra diagonal. The coefficient containing every sink indeterminate comes from the terms using no entry of $`Z^{-1}`$. This proves the polynomial identity, also with no sinks.

For each enabled subset in (5) evaluate (7) with one formal parameter, sum and take **degree $`2\ell`$** in $z$. This is the promised single coefficient. Squaring in characteristic two doubles the parameter exponents and fixes binary coefficients. The $x$ variables in (7) were never squared. Evaluating the resulting circuit only at bits or replacing $`z^2`$ by $z$ in the computation would miss the formal assertion.

## Mixed derivative dimension of a schedule

For any degree $d$ exterior coefficient vector $w$, form the matrix with rows indexed by $k$-sets $I$, columns by $(d-k)$-sets $J$, entry $`w_{I\cup J}`$ if disjoint and zero otherwise. Its rank is exactly the order $k$ derivative dimension for the corresponding multilinear polynomial. A simple $d$-vector has matrix rank at most $`\binom dk`$ by expanding its minors along the first $k$ columns, with repeated-column determinants zero. Apply this over the rational function field to the unsquared (6).

Taking a formal partial derivative of a polynomial matrix of rank $R$ raises rank to at most $2R$. Factor it through $R$ columns over the rational function field, differentiate both factors by the product rule and add the two products. This works also for rank zero. The result is again a polynomial matrix even if the factors had poles. Its rank at specialization cannot increase, by vanishing of minors. Differentiate once in each of the $`\ell`$ distinct parameters and set them all to zero. This selects exactly the required mixed coefficient and gives

```math
 R_k(\text{one schedule})\le 2^\ell\binom dk .
 \qquad (8)
```

This argument never differentiates the squared minors in (7). The factor $`2^\ell`$ in (8) uses no interpolation or degree bound.

The uncompressed backward schedules, with either the specialization count or the rank multiplier, cost

```math
 \sum_{q=0}^h\binom gq\binom{2(g-q)}{h-q}2^{h-q}
 =[t^h](1+5t+4t^2)^g .
 \qquad (9)
```

A binomial coefficient outside its range is zero. Even this first count suffices when $h=o(g)$.

## Project first to reduce the price

For every input, the gate equations have exactly one solution in the placeholder bits. Thus up to the discarded output constant the function equals

```math
 \sum_{y\in\mathbb F_2^g} b(x,y)\prod_{i=1}^g(1+y_i+A_i B_i).
 \qquad (10)
```

Expand each factor by choosing $`1+y_i`$ for a miss and $`A_i B_i`$ for use. In a fixed branch every missed variable is zero. The remaining sum over $u$ placeholder bits is the parity of the solutions of $`2u+1`$ affine equations, requiring $b$ and each selected port to be one. This also follows from the backward calculation before choosing the growth positions, since summing a multilinear polynomial over a Boolean variable extracts its coefficient.

If the placeholder coefficient matrix has column rank below $u$, every nonempty fiber has even cardinality. Otherwise eliminate $u$ pivots. Each consistent residual input has a unique lift. A contradictory system gives zero. After removing dependent equations the term on the cube is the indicator of an affine flat of codimension

```math
 r\le u+1=g+1-q .
 \qquad (11)
```

In particular it is a Boolean product of $r$ affine forms. This step uses only the supplied circuit coefficients, so all pivot choices are on field constants. It can be done separately for each retained branch by binary elimination in polynomial time. No tests on the unknown input enter the circuit.

For $`r\lt d`$ discard the term. Otherwise start at one and choose $r-d$ losses among those $r$ factors. Equations (4)–(8) apply, now with no sinks. The price per branch is $`\binom r{r-d}2^{r-d}`$, increasing with $r$ for fixed $d$. Substituting (11), summing over the missed sets and using the binomial theorem gives

```math
 \sum_{q=0}^h\binom gq\binom{g+1-q}{h-q}2^{h-q}
 =[t^h]\sum_q\binom gq t^q(1+2t)^{g+1-q}
 =B_g(h).
 \qquad (12)
```

This proves the derivative assertions of (2). No independence of the terms in (10) is assumed.

## Gate accounting

Here are loose explicit bounds covering either construction. The original input lists have size $O((g+1)(N+g+1))$ after collecting free affine operations. Each specialized matrix has fewer than $L$ rows and at most $N+g$ columns. At most $2g+1$ steps update its columns and the scalar. Including the construction of the weighted Gram entries, this costs at most $`8(N+L)L^2`$ binary gates over the polynomial ring.

For clarity a division-free determinant of order below $L$ costs at most $`10L^4`$ gates. To see this, for a leading scalar $a$, off-diagonal row and column $v,w$ and the remaining square matrix $T$, use the formal series identity for an order $j$ matrix $M$,

```math
 \det(I+tM)=\det(I+tT)
 \left(1+ta+t^2\sum_{i=0}^{j-2}t^i vT^iw\right)
 \pmod {t^{j+1}} .
```

The inverse of $I+tT$ as a series proves the identity by block elimination. Use repeated matrix-vector products, dot products and truncated convolution. Each of the at most $j$ vector steps costs at most $`2j^2`$ gates including its dot product, and the convolution through degree $j$ costs at most $`2(j+1)^2`$. Recurse on $T$ and return coefficient $j$. This works over the polynomial ring, with a scalar base case.

For the outer variable $z$ keep a vector of coefficients through $`2\ell`$. A binary product takes at most $`2D^2`$ binary gates by convolution and a sum takes at most $D$. A formal parameter specializes to a constant vector. Include squaring and multiplying the scalar, and adding the final terms. With the count (12) these costs fit (2). Branch enumeration uses only missed sets of size at most $h$. The count already pays at least one per such set.

## When the requested layer is the top

In (10) retain only terms with $`r\ge d`$. Calling their sum $F$, we have $`F_d=P_d`$ and $`\deg F\le d`$ if all higher layers of $P$ vanish. Indeed the discarded terms have smaller degree. The translation span of each retained indicator has dimension at most $`2^r`$, since all its translates are indicators of cosets of the same direction space. Their sum therefore has translation span of dimension at most the right side of (3).

For a squarefree polynomial the difference in a coordinate unit direction equals the formal partial derivative. Every mixed derivative of $F$ is consequently in the translation span. For each $k$ choose a basis of order $k$ derivatives of $`P_d`$ from the individual derivatives and apply the same operators to $F$. The lifts have those derivatives as independent leading parts. Different orders have different leading degrees, so all lifts are jointly independent. This proves (3). Without the hypothesis on higher layers, this particular lifting argument is unavailable.

## Checks and attribution

The supervisor proposed the backward contraction, diagonal loss substitution and Cauchy–Binet test. The [earlier Boolean degree calculation](https://github.com/amcnamara/research-complexity/blob/ae687a857fea4f6822a2edc20779c72d952a36b5/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-decision/degree.md) records reverse placeholder elimination for degree alone. The support sieve, bordered determinant, rational-function derivative bound, projection before scheduling and comparison by translations above supply the cost calculation. No outside graph bound is used.

[Loss.lean](Loss.lean) verifies the linear coefficient in (5), the characteristic-two subset sieve on each monomial and the final no-repeat count. With Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors, the three printed declarations report `propext`, `Classical.choice` and `Quot.sound`. The remaining arguments, including the full compiler and rank estimates, are hand proofs.

[exterior.py](exterior.py) compares both calculations with direct evaluation followed by the Boolean subset transform. Seven directed cases, 1,024 one-gate circuits on two variables and 256 seeded examples passed, including repeated AND outputs, constants, vanishing maximal wedges and independent collisions. It compared 98,580 raw and 7,532 projected schedules and computed 19,226 small formal determinants by expansion, testing the border, exponents and extraction before evaluating any formal variable at bits. It also checks the failure of a plain tie and 1,275 instances of (12). Run `python3 -B exterior.py` here.
