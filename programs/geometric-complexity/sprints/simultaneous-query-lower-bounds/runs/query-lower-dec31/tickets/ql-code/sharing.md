# How many request rescalings can one decoder support?

**CODE · necessary condition for every exact real scheme and a conditional cost bound.** Even changing every measurement arbitrarily, one fixed family of decoder coefficients permits at most $`2u-1`$ independent scalar rescalings of the requests outside a small exceptional set. This is sharp. Close to that maximum, the same decoder must read many labels. The missing implication is a **lower** bound on the number of rescalings under a hypothetical low-cost policy, possibly after redesign. The model does not stipulate this freedom.

## The joint test

Use the [stacked maps](joint.md) at $`u\ge 3`$, with $`L=u^3`$ labels after padding and $`K=u^4`$. On each grid word $x$ choose a common list $`S_x`$ and numerical coefficient map $`C_x:\mathbb R^u\to\mathbb R^L`$ supported there. Suppose one fixed dictionary realizes all the requests exactly for all real matrices. Average $`s=\mathbb E |S_x|`$ over the full grid. Write $Q$ for the nonzero words.

Define a space of scalar functions on $Q$ by

```math
 \begin{aligned}
 \mathcal A
 &=\{\lambda:\exists D_\lambda,\quad D_\lambda C_x z=\lambda(x)xz^\top
                    \text{ for all }x\in Q,\ z\in\mathbb R^u\}\\[0pt]
 &=\left\{\lambda:\sum_x C_x z_x=0\ \Longrightarrow\space
                    \sum_x \lambda(x)x z_x^\top=0\text{ for every tuple }(z_x)\right\}.
 \end{aligned}                                                    \qquad (5)
```

Here $`D_\lambda`$ is any one real linear map on the label space. The equivalence is the same factorization test as in (1). The constant one belongs to $`\mathcal A`$. Simultaneous linear dependence on overlapping lists determines *all* constraints in the second line. A change of basis $`C_x\mapsto M C_x`$ with the same invertible $M$ for every request leaves this space unchanged. One must charge the supports in the basis actually used.

Take the least remaining dimension after a small deletion,

```math
 \rho=\min_{F\subseteq Q,\ |Q\setminus F|\le 2u K^{u-1}}
                  \dim(\mathcal A|_F).
```

Then $`\rho\le 2u-1`$. For any integer $`k\ge1`$ with $`k(k+1)\lt 2u`$ put $`d=2u-k`$ and $`m=1+u\binom k2`$. The quantitative implication is

```math
 \boxed{\quad \rho\ge d\quad\Longrightarrow\quad
 s\ge (L-m+1)\left(1-\left(\frac{2d-1}{K}\right)^{1/m}\right).\quad}    \qquad (6)
```

In particular, $`k=O(\log u)`$ gives $`\Omega(u^2/\log u)`$, while $`k=O(u^{1/4}\sqrt{\log u})`$ gives $`\Omega(u^{3/2})`$. Indeed the second factor is bounded below by a constant times $`\min(1,(\ln u)/m)`$, by concavity of $`1-e^{-t}`$ on the unit interval and monotonicity after it. Thus a putative sequence with cost $`o(u^{3/2})`$ must have

```math
             \frac{2u-\rho}{u^{1/4}\sqrt{\log u}}\longrightarrow\infty.
```

These are constraints on a feasible **global** decoder. Arbitrary choices of new decoder coefficients can change $`\mathcal A`$. For any fixed lists, finding even one compatible decoder on them with the hypothesis in (6) would price those lists. This does not price other lists.

## Product dimension forced by the coefficients

We first allow either $`d=2u`$ or the value in (6), assuming $`\rho\ge d`$. Choose $d$ members of $`\mathcal A`$ including one, whose restrictions are independent on **every** allowed $F$. For each $F$ some extension of one works there, hence some minor is a nonzero polynomial in the coefficients of the other choices. The finite product is nonzero and the field is infinite. Write $`p_x\in\mathbb R^d`$ for their values, first entry one.

Stack the $d$ witnessing maps $`D_\lambda`$. They send the columns of $C$ to the columns $`x\otimes p_x\otimes f_j`$ up to reordering of factors, with $`f_j`$ a unit output. Thus

```math
 U=\mathrm{span}\{x\otimes p_x:x\in Q\}\subseteq\mathbb R^u\otimes\mathbb R^d,
 \qquad u\,\dim U\le\mathrm{rank}(C)\le L.                     \qquad (7)
```

In row language, **each** scalar function in the span of the products $`x_i(p_x)_b`$, in **each** output, belongs to the span of the label functions (rows of $C$). In particular $`\dim U\le u^2`$.

Write $`x\otimes p\in U`$ as $`M(x)p=0`$ by taking a basis of the annihilator of $U$. The entries of $M$ are linear forms. Let $r$ be its maximum real rank and $`b(x)`$ one nonzero minor of size $r$, with the empty minor equal to one. A nonzero polynomial of degree $t$ vanishes on at most $`tK^{u-1}`$ grid points. Induct on the variables, applying the root bound in the last variable except where its leading coefficient vanishes and using its degree at most $t$ minus the last-variable degree on that exceptional set. Consequently $`r\lt d`$, since a full minor would have to vanish on all of $Q$. On the good words $`b(x)\ne0`$ the vectors $`p_x`$ still span $`\mathbb R^d`$.

Let $`l=d-r`$. Over $`b(x)\ne0`$ write a polynomial parametrization of the kernel with parameters $`y\in\mathbb R^l`$ by taking its free coordinates to be $`b(x)y`$ and using the adjugate of the chosen minor for the pivot coordinates. Denote the result by $`P(x,y)`$. It has coordinates homogeneous of degree $r$ in $x$ and linear in $y$. The chosen rows span all rows there, so $`x\otimes P(x,y)\in U`$. This polynomial identity against the annihilator extends everywhere, since a real polynomial vanishing on a nonempty open set vanishes identically.

The $d$ coordinate polynomials of $P$ are linearly independent. Their evaluation vectors include the $`p_x`$ on good words. The span of their products by the variables $`x_1,\ldots,x_u`$ has dimension at most $`\dim U`$, by the same annihilator identities. We next lower bound this product dimension.

## Why only one free parameter survives

Use a monomial order and an echelon basis with $d$ different leading monomials, each of the form $`y_i m(x)`$. Every $`y_i`$ occurs because $`b(x)y_i`$ itself is among the coordinate polynomials, and any nonzero member of the span has one of the pivot leading monomials. Distinct monomials among the products with $`x_j`$ give independent products by their leading terms.

For a group of $a$ leading monomials with the same $`y_i`$, ignore that factor. By **Macaulay's theorem** at least the number of different products obtained by the first $a$ monomials in descending lexicographic order occurs. The exact input is [Mermin and Peeva, author text, Theorem 2.18(1), p. 8](https://pi.math.cornell.edu/~mermin/papers/Hilbert_functions_and_lex_ideals.pdf#page=8) for ordinary polynomial rings, an established result. See also the [2007 journal article](https://doi.org/10.1016/j.jalgebra.2007.03.036). This use concerns the dimension of a single multiplication by the variables.

For $`1\le a\le 2u-1`$ the minimum is

```math
 g(a)=ua-\binom a2+(u-1)\max(0,a-u).
```

Indeed one may multiply the entire set by a common power of the first variable to ensure degree at least two. At that degree the first $`2u-1`$ lex monomials are, after discarding a common power, the quadratics $`x_1 x_j`$ for $`1\le j\le u`$ followed by $`x_2 x_j`$ for $`2\le j\le u`$. The first $a$ in the first row give $`ua-\binom a2`$ products. The second row adds successively $`u-1,u-2,\ldots,1`$ new products. The total at $`2u-1`$ is $`u^2`$. At $`2u`$ the next monomial adds at least one more, since $`u\ge3`$ and it contributes a product with neither of the first two variables.

When $`a,b\ge1`$ and $`a+b\le 2u-1`$,

```math
 g(a)+g(b)\ge g(a+b)+\max(0,a+b-u).                         \qquad (8)
```

For $`a+b\le u`$ the surplus over $`g(a+b)`$ is $ab$. For $`a+b\ge u`$ with both at most $u$, the surplus after the extra term is $`(u-a)(u-b)`$. For $`b\ge u`$ it is $`(a-1)(b-u)`$, and the other ordering is symmetric.

If $`d=2u`$, one group already exceeds capacity, and with two or more groups keep just $`2u-1`$ leading terms still in at least two groups. Combine groups using (8), retaining the extra term at the last merge. This requires at least $`u^2+u-1`$, again impossible. This proves the unconditional ceiling.

Now use $`d=2u-k`$ as in (6). Two or more groups would require

```math
             g(d)+d-u=u^2-\binom k2+u-k\gt u^2 .
```

Hence $`l=1`$, $`r=d-1`$. In particular, on all good words $`p_x`$ is a **nonzero** multiple of a single vector $`P(x,1)`$. No regularity of the initially selected rescalings was assumed.

## Dense functions and missing labels

Choose $`g(d)`$ products $`x_i P_b(x,1)`$ linearly independent as polynomials, as supplied above. Any nonzero scalar combination has degree at most $d$ and vanishes on at most $`d K^{u-1}`$ grid points. On good words replacing $`P(x,1)`$ by $`p_x`$ preserves vanishing. The bad words cost at most $`(d-1)K^{u-1}`$, including zero since $`r=d-1\gt0`$. Hence these same indexed products with $`p_x`$ are independent as functions on $Q$. Extend them by zero at zero.

By (7), in each output their restrictions to $Q$ belong to the span of the rows of $C$ on $Q$. Taking all outputs gives a space $V$ of dimension $`u g(d)=L-m+1`$. Every nonzero member vanishes at no more than $`(2d-1)K^{u-1}`$ words including zero, by just one of its nonzero scalar components.

Choose a linear section expressing members of $V$ by the $L$ rows on $Q$. For **any** set $X$ of $m$ labels, impose zero coefficients on its $`L-m`$ complementary labels. A nonzero member survives by dimension. Where the actual list misses $X$ that member vanishes, also true at zero by extension. Therefore

```math
             \Pr_x[S_x\cap X=\varnothing]\le (2d-1)/K .            \qquad (9)
```

This is a necessary event for every sample, obtained from the joint constraints. It can be much stronger than counting the probability that a sample contains most of an individual list.

Average (9) over uniform $m$-sets. Given $`|S_x|=t`$, the miss probability is $`\binom{L-t}m/\binom Lm`$. The product of successive ratios bounds this below by $`\max(0,1-t/(L-m+1))^m`$, also when $`L-t\lt m`$. The latter function is convex in $t$. Jensen's inequality now gives (6), with the mean cost in place of $t$.

## Controls and first gap

**Attaining the dimensional ceiling.** Write $`y_1=\sum_i x_i`$ and $`y_j=x_j`$ for $`j\ge2`$. Take all $`2u-1`$ distinct quadratic monomials divisible by $`y_1`$ or $`y_2`$, divided by $`y_1^2`$ on nonzero words. They include one and remain independent under the allowed deletions by the degree-two zero count. The denominator is positive there. Take the $`u^2`$ distinct cubic monomials obtained by multiplying by all $`y_i`$, with the same denominator. Use these scalar functions in each output as the $L$ decoder rows, zero at zero. They include in their span every required product of a quadratic quotient with each $`x_i`$ in each output, since the row change is invertible. Expressing the products supplies the maps in (5), including an exact dictionary for the constant one. This proves sharpness. The cost can be nearly $L$. Even after dense mixing (6) at $k=1$ forces mean at least $`L(1-(4u-3)/K)`$. A new decoder can discard these rescalings.

**Few rescalings are possible in simple schemes.** For coordinate readings with the usual coefficients the only rescalings are constant. Otherwise a common linear map on rows would send each $x$ to $`\lambda(x)x`$ with different eigenvalues. The unit vectors and their pairwise sums force it to be scalar. On [sign blocks](https://github.com/amcnamara/research-complexity/blob/08fb2772a08f448efcea1af6ab6fe8ecd769cd3e/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/TRANSFER.md) with at least three blocks the analogous space is also just the constants. Each $`\lambda x_i`$ has Fourier support on subsets of single blocks. A nonempty Fourier set $S$ of $`\lambda`$ would require $`S\mathbin{\triangle}\{i\}`$ to be contained in one block for every $i$. Choose a member of $S$ and take $i$ from two distinct other blocks in turn, an impossibility. The grid root count is not applied to signs.

**Full-grid stress.** The [checked address construction](https://github.com/amcnamara/research-complexity/blob/abd149c26812e2b05651285c69e6307c2260ebcd/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md) uses at most $`u s_0=O(u^3/\log u)`$ labels before padding. It has $`\rho=O(u/\log u)`$ directly. For $`d=\min(u,\rho)`$ with $`d\ge1`$, the same product proof through (8) gives $`u g(d)\le u s_0`$, since only nonzero decoder rows contribute to (7), and $`g(d)\ge ud/2`$. This estimate holds in every transported basis by rank. So the high-dimension premise in (6) fails even for a design at the target order. Excessively many rescalings are ruled out for any sparse hypothetical improvement. Producing them on some comparably cheap design from a *strict* improvement remains open. Merely changing basis cannot do so.

[DIMENSION's directional polynomial test](https://github.com/amcnamara/research-complexity/blob/94f6257c5eca621f84e9646d0fd0f32298ef862a/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-dimension/tiles.md) controls a polynomial's degree separately along readings. Here the linear system comes from the space of all simultaneous relations on the coefficient maps, and polynomial degree controls the zero fraction of functions in their span. No directional degree assumption enters. Priority remains open.

## Verification

[Sharing.lean](Sharing.lean) proves (8) in doubled integers, the excess for two groups, and the rank-to-miss argument given the dimension, zero count and linear section. Lean 4.19.0 with `--trust=0` and warnings as errors reports only `propext`, `Classical.choice` and `Quot.sound`. The product dimension, polynomial kernel, Macaulay application, Jensen step and asymptotics are hand arguments. No independent verdict is claimed.

[check_sharing.py](check_sharing.py) tests 115,500 group merges, 340 codimension budgets, exact lex growth at several degrees and the finite binomial comparison. It also computes the rescaling dimension from joined rational ranks for the normalized quadratics on four finite grids and for raw coordinates. The $u=2$ check uses all 256 words only to test the sharp example. The block support test runs through eleven signs. Replay with SymPy 1.14.

```sh
t=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-code
.research-cache/venv/bin/python -B "$t/check_sharing.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Sharing.lean"
)
```
