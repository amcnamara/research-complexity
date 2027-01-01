# Most cuts require many products with two unrestricted factors in every positive slice

Let $`M=2^n`$, $`K=2^{n/3}`$. Fix a feature map $`z:\{0,1\}^n\to\mathbb R^d`$ whose coordinates include one and the input bits. On either side of any cut, call a function **linear in the features** if it is the restriction of $`w\mapsto c\cdot z(w)`$ for some real $c$. The extension can take negative values off that side.

For a nonconstant Boolean labeling, write $A$ for the accepting words, $B$ for the rejecting ones and $`X_e(x,y)=H(x,y)-e`$ on $`A\times B`$, where $H$ is Hamming distance and $`0\lt e\le1`$. Each exact product uses a nonnegative row function and a nonnegative column function. Factor descriptions and real coefficients are unrestricted. Define a product to be **exceptional** for $z$ when neither factor is linear in the features.

**One-copy assertion.** For all sufficiently large $n$, if $`d\le K/64`$, at most $`2^{M/16}`$ labelings admit even one choice of $e$ and one list of at most $`K^2/n`$ products for $`X_e`$ with at most $`K/64`$ exceptional products. A factor can be linear on either side, with a different choice for each label. The other factor of such a label can be an arbitrary function.

**Grouped assertion.** Outside that same set, in any exact decomposition

```math
 X_e(x,y)X_e(u,v)=\sum_{i=1}^R f_i(x,u)g_i(y,v),
 \qquad R\le K^2/n, \qquad (1)
```

fix **any** $`(u,v)\in A\times B`$ with $`H(u,v)\gt e`$. More than $`K/64`$ indices simultaneously satisfy

```math
 f_i(\cdot,u)\notin\mathrm{span}(z|_A),\qquad
 g_i(\cdot,v)\notin\mathrm{span}(z|_B). \qquad (2)
```

Here the spans are of the coordinate functions. The same statement holds with the copies exchanged. Indeed divide the fixed slice by its positive value and apply the one-copy assertion. This scaling preserves linearity in the features. The argument requires no splitting of either grouped function, and no union bound over slices, shifts or decompositions.

One choice for $z$ consists of the squarefree monomials through degree $`\lfloor n/20\rfloor`$. Their number is at most $`(1+1/16)^n16^{n/20}\lt 2^{0.3n}`$, by weighting the binomial sum with $`1/16`$. This is below $`K/64`$ eventually. Thus both remaining factors in (2) require degree above $`n/20`$ even on their own sides of the cut. This is about exact representation by polynomials in the specified bits.

## Compressing the labels that are linear on just one side

Consider a one-copy list of length at most $R$, of which at most $k$ are exceptional. Pad the exceptional part to length $k$. Every remaining label has a linear factor on the column side or on the row side. Choose one if both apply. For those with linear column, collect the extension coefficients multiplied by their nonnegative row values into a vector $`p_x\in\mathbb R^d`$. For linear row do the transpose to get $`q_y\in\mathbb R^d`$. Thus

```math
 H(x,y)-e=p_x\cdot z(y)+z(x)\cdot q_y+r_x\cdot s_y,
 \quad r_x,s_y\in\mathbb R^k_{\ge0}. \qquad (3)
```

The vectors $`p_x,q_y`$ need not have nonnegative coordinates.

Record, for every chosen linear factor, its side and the negative locus of its extension on all $M$ words. A negative value of a column extension forces the word to accept. A negative value of a row extension forces rejection. This determines the answer on their union, without any knowledge of the other factors. At all other words we have the following two diagonal inequalities whenever the indicated label holds,

```math
 p_x\cdot z(x)\ge0\quad (x\in A),\qquad
 z(y)\cdot q_y\ge0\quad (y\in B). \qquad (4)
```

They follow by summing the respective products of same-word values. The extensions need only work on their actual sides to obtain these inequalities off the recorded sets.

Form the real linear span

```math
 E=\mathrm{span}\{(z(x),r_x,p_x):x\in A\}\subseteq\mathbb R^{2d+k}.
```

On a word $w$ outside the recorded sets, use the test

```math
 \exists r\in\mathbb R^k_{\ge0},\ p\in\mathbb R^d:\quad
 (z(w),r,p)\in E,\qquad p\cdot z(w)\ge0. \qquad (5)
```

Each accepting word passes by (4). For each rejecting $y$, let $`h_y`$ be the linear form on the features satisfying $`h_y(z(x))=H(x,y)-e`$ on the full cube. Such a form exists since the distance to $y$ is affine on the bits. By (3) the linear form

```math
 (z,r,p)\longmapsto h_y(z)-p\cdot z(y)-z\cdot q_y-r\cdot s_y
```

vanishes on $E$. At $`z=z(y)`$ its first term is $`-e\lt0`$ and the other three contributions are nonpositive by (4), (5) and nonnegativity. Hence $y$ fails. This is the step that permits mixing the two orientations. Keeping all the unrestricted factors in separate auxiliary variables would charge for the whole list.

## Counting the tests, including zero signs

Use the [Warren–Alon sign bound with zeros, Theorem 10](https://arxiv.org/pdf/2105.11996v1#page=7) in both counts. For $b$ real polynomials of degree at most $a$ in $v$ parameters with $`2b\ge v`$, there are at most $`(8\exp(1)ab/v)^v`$ sign patterns, for $`a,v\ge1`$.

For a chosen linear factor the $M$ evaluations are linear in its $d$ coefficients. Thus at most $`(24M)^d`$ possible sign patterns suffice. Including side assignment and padding with zero extensions, the record of forced labels takes at most $`R(1+(n+5)d)`$ bits in the sense of the base-two log of the count.

For (5) set $`T=2d+k+1`$. Describe $E$ by a square system of $`T-1`$ linear equations, padding by zero rows. Allow arbitrary real entries. Write $`p=p^+-p^-`$ with both parts nonnegative, and enforce $`p\cdot z(w)=s`$ with a nonnegative slack $s$. After substitution of $`z(w)`$ the test has $T$ equations in $T$ nonnegative unknowns, with coefficients and right-hand side affine in at most $`T^2`$ parameters. This one system of parameters covers all possible $E$ and all shifts.

The signs of all minors of the augmented matrix determine feasibility. A minimum-support nonnegative solution has independent supporting columns. Otherwise choose a column dependence on the support with some positive coefficient and subtract the largest permissible positive multiple of it, decreasing support. On any independent support, ranks test consistency and ratios of minors give the unique coefficients. Empty support is detected by the zero right-hand side. Thus zeros matter.

Across the cube at most $`M2^{2T+1}`$ polynomials of degree at most $T$ suffice by choosing row and column subsets. Pad the variables with unused parameters and the polynomials by repetitions to these bounds. The base-two log of the sign count is at most

```math
 T^2\big(\log_2(24T)+n+2T+1\big)\le5T^3
```

for large $n$, since $`T\ge2n+3`$. Consequently the log of the number of possible labelings is at most

```math
 R(1+(n+5)d)+5(2d+k+1)^3. \qquad (6)
```

For $`R=\lfloor K^2/n\rfloor`$, $`k=\lfloor K/64\rfloor`$ and $`d\le K/64`$, the first summand is at most $`M/32`$ for sufficiently large $n$, and $`T\le K/16`$. This yields the claimed $`M/16`$ bound. If desired the same union argument permits a predetermined family of up to $`2^{M/16}`$ feature maps, with $`2^{M/8}`$ as the new count of exceptional labelings. Arbitrary selection of the features after seeing the labeling would invalidate this last conclusion without a charge for that selection.
