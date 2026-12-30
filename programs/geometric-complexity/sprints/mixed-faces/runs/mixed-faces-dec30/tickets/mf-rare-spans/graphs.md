# Small pairwise intersections with large fourth correlation

**An adverse test for [the projection estimate](projection.md)** at `34fd785db83bce02e5008f3dd79dd7ec5a45d19c` and [the pairwise estimate](pairwise.md) at `169af27886117363f4a17cf7cdcfb5c43ed33852`. Even very long changes of basis and small pairwise intersections permit the projection event (7) and the fourth correlation (10). Here they coexist on both banks, with independent products. The example has a cheap signed grouping and fails the local identity. It distinguishes the tests, leaving the general decision open.

## 1. The list

Take $`r=2^t`$ with $`t\ge8`$, $`m=r^2`$ and $`d=m^2=r^4`$. On each bank split the first $`b=3t-2`$ bits into a triple $`(A,B,C)`$. Read the first two components as elements of the field with $r$ elements and the last as a symbol with $r/4$ possibilities. There are $`N=r^3/4`$ triples. Slot indices are the $d$ polynomials $P$ of degree at most three over the field. Its support on each bank is

```math
                              B=P(A).
```

On each permitted triple choose a positive real value for that factor. The values for different triples, slots and banks are separate parameters. Take them generic, in the precise finite-minor sense below. Factors vanish on all other triples and ignore the suffix.

Each support has $`r^2/4`$ triples and density $1/r$. Each triple activates $`r^3`$ slots. Two distinct masks meet on at most $`3/r^2`$ of the words because a nonzero polynomial of degree at most three has at most three roots. In particular (2) holds with $K=3$ in both directions. The support sum is $`s=2r^3=2m^{3/2}`$. All slots pass the light threshold $`16s/d=32/r`$.

## 2. Numerical ranks and density in every basis from the factors

Use the matrix whose rows are triples and whose columns are factors of one bank. Every square minor with a perfect matching in its support is nonzero for generic values. In the determinant each matching has its own monomial. The same is true for the matrix of product factors on ordered triple pairs. Indeed each column uses one left and one right parameter and thus determines both members of its matched pair from the monomial. Finitely many nonzero polynomials can be kept nonzero simultaneously on the open positive orthant. This is the only genericity used. No numerical reassignment in an alleged decoder is made.

For any set of $j$ masks on one bank the union has size at least

```math
               \frac{j r^2/4}{1+3(j-1)/r}.                              \qquad (15)
```

Sum the multiplicity and its square, using the pairwise intersection bound, and apply Cauchy–Schwarz. The analogous lower bound for products on the two banks is

```math
               \frac{j r^4/16}{1+9(j-1)/r^2}.                           \qquad (16)
```

For $`j\le r^3/16`$ the first bound is at least $j$, and for $`j\le d`$ the second is at least $j$. Thus Hall's condition gives independence of every set of at most $`r^3/16`$ factors on either bank and independence of **all** the products. For recall, in a bipartite incidence graph a maximum matching missing a column starts an alternating search from that column. If one reaches an unmatched row the matching can be enlarged. Otherwise all neighboring rows of the reached columns are matched back to reached columns, leaving fewer such rows than columns, which contradicts the union bound.

There are $4r$ disjoint bases on each bank. Fix the cubic coefficient and let the quadratic coefficient run over one of four parts of size $r/4$ in a partition of the field. Let the other two coefficients vary freely. The resulting $N$ columns and $N$ rows have constant degree $`r^2/4`$ on both sides. Counting edges from any subset verifies Hall's condition. This also gives rank exactly $N$.

In any basis from that bank's factors, each nonbasic factor has at least $`r^3/16`$ nonzero coordinates by the independence guarantee. Thus the mean expansion length is $`\Omega(r^3)`$ for every such basis. The same conclusion holds after any deletion of at most $d/8$ products, since there can be at most $N$ basis members among the survivors. All the original weights $`h_i`$ are equal.

For each nonempty set of factors selected by one signed functional, at least $`r^3-N+1`$ factors are selected. To see this, express the functional by weights on the triples and let $R$ be the nonzero weights' index set. At least $`r^3`$ columns meet $R$. At most $`|R|-1`$ of these columns can be killed. Otherwise among the killed columns meeting $R$ there is a minimal nonempty sublist with at most as many neighbors **in** $R$ as columns. It has equally many neighbors as columns by minimality and the absence of isolated columns on this list. The corresponding square submatrix admits a perfect matching by minimality, hence is invertible. Killing its columns forces the weights to vanish on its rows, a contradiction.

The opposite factors have rank at most $N$, so their ordinary nullity on any such selected set $S$ is at least $`2|S|/3`$. The right side of [the signed deletion test (10)](../mf-one-product/product.md#3-deleting-sets-using-the-actual-factors) at `1f1a29160dd6f9fb59dd035f0c892c8b06ea1cc0` is $`|S|/16`$. That test cannot start, even with ordinary nullity. Pointwise opposite rank is at least $`r^3/16`$ and nullity at least $`3r^3/4`$. No dependence between all products was used.

## 3. The projection tests are consistent with these masks

On either bank the row space can be rescaled to have every diagonal entry of its orthogonal projection at most $`1/(2r)`$. Here is a direct argument. Multiply column $i$ by $`e^{-z_i/2}`$ and minimize over $`z_i\ge0`$ the log determinant of the scaled matrix times its transpose, plus $`\sum_i z_i/(2r)`$. The determinant expansion includes the $4r$ disjoint bases. Bounding the log from below by the mean log of their positive terms gives a constant minus $`\sum_i z_i/(4r)`$. Thus a minimum exists. Differentiating as in §2 of the projection proof yields the claimed upper bound. The scaling preserves supports and is fixed for every word.

Now take the projection onto the scaled space of differences annihilating affine functions, as in that proof. Its diagonal is no larger. Its complementary component on the scaled column of any word is affine and nonzero as a function of the word, since the factor span contains the constant function on all triples. Therefore the proof of (7) applies directly for sufficiently large $r$, with no decoder premise needed. So do (8) and (10). In particular the signed sum of fourth moment differences is bounded away from zero for large $r$. This establishes the projection properties themselves. It does not produce decoder matrices realizing the scaling in (5).

The standardized indicator covariance has norm at least $`d/N=4r`$, since it has trace $d$ and rank at most $N$. Small pairwise intersection ratios have not kept that norm bounded. In particular the pairwise amplitude result with bounded covariance cannot be applied here.

## 4. A cheap signed grouping and a fatal missing direction

In [the signed grouping test (24)](../mf-one-product/groups.md) at the same earlier revision, take the differences from the zero word to the units outside the prefix as a single group. They touch **no** slots and supply every suffix direction. Take the evaluations at the zero word and the $b$ prefix units as one further group. Their images together with the suffix directions span the entire translated word space, for either translation. Activate both groups everywhere. At most $`(b+1)r^3`$ slots are touched by the second group, so (22) has cost at most $`(1+1/r)(b+1)r^3=o(d)`$.

In fact (1) itself fails already on taking differences at the suffix units. They force the tensor product of all suffix directions with the entire opposite bank into $H$, requiring $`(m-b)m\gt d/8`$ dimensions. The example is a failure of low pairwise overlaps to suppress the fourth moment, **not** a local realization. The three component lengths here grow only logarithmically with $m$. A surviving construction would have to avoid such direction loss on every large collection of words as well.
