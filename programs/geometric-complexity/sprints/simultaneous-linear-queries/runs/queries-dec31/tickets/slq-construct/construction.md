# A subquadratic common list for the whole integer grid

**CONSTRUCT · author result.** This refutes (1) in the [sprint brief](../../../../SPRINT.md). Let $`\delta=3-\log_2 7\gt0`$. For all sufficiently large integers $u$,

```math
 T(u)=O\left(u^2\left(\frac{\log\log u}{\log u}\right)^\delta\right)=o(u^2).
```

The dictionary uses at most $`u^3`$ fixed scalar linear measurements of an arbitrary real $`u\times u`$ matrix $W$. One list per query $`a\in\{0,\ldots,u^4-1\}^u`$ works for every output, with exact real linear decoding and no other observations. Even integer matrices and integer decoders suffice. The bound concerns **distinct readings**, with free selection and recombination. It supplies no circuit or pair of lifts and leaves both smaller proposed lower bounds open.

## Why share digit sums?

RECURSE's sign table after (19) in [subspaces.md](https://github.com/amcnamara/research-complexity/blob/84256cd220b5ec5739d76f49bfd178853459c594/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md) reads one sign block per output. At cubic storage a block of order $`\log u`$ signs fits, but even one coordinate with $`u^4`$ possibilities exceeds a direct table per output. Repeating a binary table independently for the order $`\log u`$ bit planes gives a quadratic count.

Instead write a tile of $`az^\top`$ as a matrix product. The left factor has the digits of $a$, the right factor has the place values times the variables of $z$. Apply [Strassen's seven products](https://doi.org/10.1007/BF02165411) to this product **before** making tables. The left linear form at each leaf has small integer range, so we can look up a whole vector of such values at once. The output pattern of that leaf determines a single measurement. Its right linear form gives the coefficients for all the outputs.

## Parameters and edge cases

Use zero-based indices. Take $`t=2^m`$ the smallest power of two with $`t^t\ge u^4`$. Take $g$ the largest nonnegative integer with

```math
 (2t^2+1)^g\le u.
```

For $`g\ge1`$ define

```math
 P=\left\lceil\frac{u}{tg}\right\rceil,\qquad
 Q=\left\lceil\frac{u}{t}\right\rceil,\qquad
 s=PQ\,7^m.
```

If $`g=0`$ or $`s\ge u^2`$ use the $`u^2`$ individual entries as charged measurements and read them all. Otherwise use the construction below. The test involves only $u$.

## The seven products and the tables

For ordinary scalar $`t\times t`$ matrices $X,Y$, write the recursive identity as

```math
 XY=\sum_{\lambda\in\{1,\ldots,7\}^m}
   L_\lambda(X)R_\lambda(Y)C_\lambda . \qquad (2)
```

For clarity, split the two inputs into quadrants $`(A,B;C,D)`$ and $`(E,F;G,H)`$ in row order. Recursively multiply the following pairs.

```math
\begin{aligned}
 M_1&=(A+D)(E+H), & M_2&=(C+D)E, & M_3&=A(F-H),\\[0pt]
 M_4&=D(G-E), & M_5&=(A+B)H, & M_6&=(C-A)(E+F),\\[0pt]
 M_7&=(B-D)(G+H).
\end{aligned}
```

Expansion gives the four output quadrants in row order

```math
 (M_1+M_4-M_5+M_7,\ M_3+M_5,\ M_2+M_4,\ M_1-M_2+M_3+M_6).
```

At size one, use the scalar inputs and output pattern $`[1]`$. A leaf path specifies the left and right linear forms by successive input combinations and the fixed integer matrix $`C_\lambda`$ by propagating a one at that leaf and zeros elsewhere through the output combinations. This defines (2) by induction. Each child input entry is a signed sum of at most two parent entries. In particular each left form on digits from $`0,\ldots,t-1`$ has absolute value at most $`2^m(t-1)\lt t^2`$.

For each row tile $`0\le p\lt P`$, column tile $`0\le q\lt Q`$, leaf $`\lambda`$ and vector $`v\in\{-t^2,\ldots,t^2\}^g`$, store the single reading with matrix

```math
 (D_{p,q,\lambda,v})_{(pt+i)g+r,\,qt+j}
    =v_r(C_\lambda)_{ij}
 \qquad (0\le i,j\lt t,\quad 0\le r\lt g). \qquad (3)
```

Omit out-of-range entries and set all other entries to zero. This step uses neither query nor decoder. Different indices may hold equal matrices. Even counting duplicates and zeros, storage is $`s(2t^2+1)^g\le su\lt u^3`$.

## One list and all of its decoders

Extend $a,z$ by zeros beyond $u$. For each $`p,r`$ make a scalar matrix $`X^{p,r}`$ and for each $q$ make the formal matrix $`Y^q(z)`$ by

```math
 a_{(pt+i)g+r}=\sum_{k=0}^{t-1} t^k X^{p,r}_{ik},\qquad
 0\le X^{p,r}_{ik}\lt t,\qquad
 Y^q(z)_{kj}=t^k z_{qt+j}.
```

Use the ordinary integer digits in base $t$, including leading zeros. The largest allowed integer is at most $`t^t-1`$. Thus $`(X^{p,r}Y^q(z))_{ij}=a_{(pt+i)g+r}z_{qt+j}`$.

**Select** for each $`p,q,\lambda`$ exactly the index in (3) with

```math
 v=v(p,\lambda,a)=\left(L_\lambda(X^{p,r})\right)_{0\le r\lt g}.
```

All components fit the table. The union has exactly $s$ labeled indices under this rule, even if some readings could be skipped. No choice uses $z$, $W$ or the readings.

**Decode** using the identity

```math
 az^\top=\sum_{p,q,\lambda} R_\lambda(Y^q(z))\,
 D_{p,q,\lambda,v(p,\lambda,a)} . \qquad (4)
```

Indeed, every actual position has exactly one $`p,q,i,j,r`$. At that position the right side is (2) applied to $`X^{p,r},Y^q(z)`$. The same right coefficient works for **every** $r$ in the bundle. This is why (3) stores one scalar instead of $g$ scalars. Zero padding cannot change the checked entries. Pair (4) with $W$ and take $`z=e_\ell`$ for each $`0\le\ell\lt u`$ to recover $`(W^\top a)_\ell`$. In particular all unwanted columns cancel on the common list. All operations in (2)–(4) for those basis tests use integer coefficients.

## The saving

With logarithms to base two, minimality gives $`(t/2)\log(t/2)\lt4\log u\le t\log t`$. Thus $`t\log t=\Theta(\log u)`$, $`t=\Theta(\log u/\log\log u)`$ and $`g=\lfloor\log u/\log(2t^2+1)\rfloor=\Theta(t)`$. In particular $`tg=o(u)`$. Both ceiling factors eventually cost at most twice their unrounded values, so

```math
 \frac{s}{u^2}\le\frac{4\cdot7^m}{g t^2}
   =O\left(\left(\frac78\right)^m\right)=O(t^{-\delta})\longrightarrow 0.
```

This also proves the fallback is eventually absent. Ordinary multiplication instead of (2) would pay $`t^3`$ leaves per tile, losing the saving.

## Stress against the three controls

1. Arrange (3) flattened in row-major order as the rows of a matrix. For each query use the $u$ rows of coefficients in (4) evaluated on the basis, extended by zeros outside the list. Their product is exactly $`a^\top\otimes I_u`$, and the union is bounded as above. One output alone costs at most $u$ with coordinates. For any fixed family of at most $`u^2`$ queries, storing the $u$ answer functionals of each also fits. Our tables serve the full $`u^{4u}`$ queries at once.
2. A list of $j$ readings covers a query subspace of dimension at most $`\lfloor j/u\rfloor`$ by independence of the $u$ outputs for each basis query and across basis queries. Projection to pivot coordinates then bounds its grid count by $`(u^4)^{\lfloor j/u\rfloor}`$. Even the binomial factor at $`j=3u`$ is at least $`(u^2/3)^{3u}\gt u^{4u}`$ for large $u$. Independent counting stops before the scale of our upper bound.
3. For $`h=\lfloor u/2\rfloor`$ the fraction of queries lying in some span of at most $h$ dictionary columns at some single output position is at most $`u(u^3)^h(u^4)^{h-u}\lt1`$ by the same projection argument. Fix a query outside these spans. To decode output $`\ell`$, more than $h$ used matrices must be nonzero in column $`\ell`$. So if each touches at most $b$ columns, we need $`u(h+1)/b`$ readings. Our matrices touch up to $t$ columns. Even for this hard query the ratio of total required column incidences to list length tends to infinity. An argument bounding reuse by a constant **after** imposing the simultaneous zero equations fails.

One can even require all stored entries to be nonzero. Add the same matrix $J$ of all ones multiplied by a positive integer greater than every absolute entry to every dictionary matrix, and store that common offset once as well. Subtract its reading once per selected term using the same offset index. This costs at most $`s+1`$ distinct readings and $`su+1\le u^3`$ storage on the fast branch. On the coordinate branch $`u^2+1\le u^3`$. To make every nonzero leaf decoder use every output too, first replace $D$ by $`DH`$ in the dictionary and $z$ by $`H^{-\top}z`$ in (4), then apply the offset. Choose a fixed rational invertible $H$ avoiding zeros in the transformed nonzero decoder vectors. Each forbidden coordinate is a nonzero linear polynomial in the entries of $`H^{-1}`$, and their finite product times the determinant is nonzero somewhere over the rationals. The radix construction itself already gives the saving without these changes.

## Boundary of the result

The historical sign control and RECURSE's [redesign warning](https://github.com/amcnamara/research-complexity/blob/bae864654b2b101f5b2cc7b54a35b0f6bc4a05aa/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/redesign.md) were read at `2bd7508b0fec6dd454d9c441a1be88bca1313bd2`. Here the dictionary can be chosen freely. No assertion is made that its elements arise from strict gates or tight inequalities. Even if the separate transfer holds, its right side $`bT(u)`$ for $`u=\lfloor n/5\rfloor`$ and $`b=\Theta(n/\log n)`$ is $`o(n^3/\log n)`$. This limits that lower-bound method and gives no upper bound for either cancellation cost. There is no class conclusion. The proof above is self-contained. Priority and independent review are separate.
