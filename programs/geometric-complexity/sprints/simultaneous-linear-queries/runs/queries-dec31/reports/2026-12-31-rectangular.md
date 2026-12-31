# Almost a full logarithm saved by grouping partial products

**Supervisor derivation, 31 December 2026.** For the full model of [question (1)](../../../SPRINT.md) I obtain, for all sufficiently large $u$,

```math
 T(u)=O\!\left(\frac{u^2(\log\log u)^2\log\log\log u}{\log u}\right).
```

This is a refutation at author level. The [CONSTRUCT proof](../tickets/slq-construct/construction.md) at `25edad1cd6c1e951330dc872b752f1312f198a32` already gives a subquadratic bound. I took the idea of batching digits in small tables from the parallel work of CONSTRUCT and TENSOR. Here the rectangular product itself needs a new check. An unrestricted rank estimate need not give a small alphabet for its digit forms. Also, throwing away all but one size of partial product loses a growing factor. I put the digit data on the leg **without inverses** and group columns of different sizes into a single output.

## Five products

Use the partial product from [Coppersmith, SIAM J. Comput. 11 (1982), proof version 1, pp. 467–469](https://theory.stanford.edu/~virgi/cs367/papers/copper-rect1.pdf), credited there to Schönhage. Take $A$ of shape $`2\times3`$ supported on $`11,12,13,22,23`$, $B$ of shape $`3\times2`$ on $`11,12,21,31`$, and $C$ of shape $`2\times2`$ unrestricted. Write their entries in those orders, using $`j,k,l`$ for the first three entries of $C$ in row order. With entries $`a,b,c,d,e`$ for $A$ and $`f,g,h,i`$ for $B$, take

```math
\begin{aligned}
 P(x)={}&(a+x^2 b)(h+x^2 f)j+(a+x^2 c)i(j-xl)\\[0pt]
 &+(a+x^2 d)(h-xg)k+(a+x^2 e)(i+xg)(k+xl)\\[0pt]
 &-a(h+i)(j+k).
\end{aligned}
```

Expansion gives $`P(x)=x^2\mathrm{tr}(ABC)+x^3R(x)`$ with degree at most four for $P$. In particular the missing entry of $C$ has no partner in the trace. Take the tensor power of order $M$ with a **single** variable $x$. Each product gives three linear forms on the enlarged arrays by multiplying the corresponding coefficients coordinate by coordinate. Thus degree is at most $`4M`$, and the coefficient of $`x^{2M}`$ is the trace on the enlarged supports. This follows on basis arrays by multiplying the leading identities and extends by trilinearity. Recover that coefficient exactly by interpolation at the integers $`0,\ldots,4M`$. Denote the resulting signed weights by $`w_\lambda`$, including the minus signs from the fifth product. There are

```math
 N=(4M+1)5^M
```

terms $`w_\lambda F_\lambda(A)G_\lambda(B)H_\lambda(C)`$. The coefficient vector of each $`H_\lambda`$ is integral with sum of absolute values at most $`(4M+1)^M`$. Indeed each factor has sum at most $`1+4M`$. This estimate applies to the evaluated forms **before** interpolation. All weights can stay on the decoder.

## Packing different supports

Let $`t=\lceil4\log_2 u\rceil`$, $`d=\lceil\log_2(2t)\rceil`$, $`M=10d`$, $`R=2^{9d}`$ and $`F=5^M`$. Rows $i$ and digit positions $k$ in the enlarged partial product are binary strings of length $M$ on symbols $`1,2`$. Columns $j$ of $A$ are words on $`1,2,3`$. For each $j$ its allowed rows $`I_j`$ and allowed positions $`K_j`$ in row $j$ of $B$ satisfy

```math
 |I_j|=2^{m(j)},\quad |K_j|=2^{M-m(j)},\quad
 m(j)=\#\{\nu:j_\nu\ne1\}.
```

The trace sums exactly over $j$, $`i\in I_j`$, $`k\in K_j`$. Retain only $`m(j)\le9d`$. Every such column has at most $R$ rows and at least $`2t`$ digit positions. The retained incidence count is at least $`F/9`$. Indeed $`\sum_j |I_j|=F`$ and under these weights $m$ is binomial with mean $`4M/5`$. Apply Markov at $`9M/10`$.

**Claim.** We can make disjoint groups of columns, each seeing at least $`2R`$ distinct rows, with the number $J$ of groups satisfying $`RJ=\Theta(F)`$.

For each row $i$ let $`n_i`$ count all columns containing it, before the cutoff. One coordinate contributes either three choices or two. Hence $`\sum_i n_i^2=13^M`$. Any set of fewer than $`2R`$ rows meets at most

```math
 \sqrt{2R\cdot13^M}=o(F)
```

incidences by Cauchy–Schwarz, since $`2^{9/10}\cdot13\lt25`$. While at least $`F/18`$ incidences remain in unused retained columns, form one group. As long as its union has size below $`2R`$, add a fresh column having at least half its rows outside that union. Such a column exists for large $M$. The group has so far consumed fewer than $`4R`$ incidences, and thus at least $`F/18-4R`$ remain. If every remaining column had more than half its rows in the union, this would violate the displayed bound. The last column adds at most $R$ incidences. Each group thus consumes at most $`5R`$, and the groups consume at least $`F/18`$ in total. Also each consumes at least $`2R`$. This proves the claim, including a deterministic choice by taking the first qualifying column each time.

## Put arbitrary inverses on the other two legs

Fix binary vectors $`p_i`$ of length $R$ indexed by rows and $`q_k`$ of length $t$ indexed by digit positions. Require the $`p_i`$ in the row union of each group to span $`\mathbb R^R`$ and the $`q_k`$ in every used $`K_j`$ to span $`\mathbb R^t`$. Such vectors exist. Independent uniform binary vectors fail to span over the field of two elements on any given group with probability at most $`2^{R-2R}`$, by a union bound over nonzero annihilating vectors. The other probability is at most $`2^{-t}`$ per column. There are at most $`3^M`$ of either, and $`3^M(2^{-R}+2^{-t})`$ tends to zero. A nonzero minor modulo two is nonzero over the reals. Fix the first successful assignment in lexicographic order. The choices are fixed before the query. The model charges only the readings.

For an arbitrary $`R\times J`$ real tile $U$ and an output test $`z\in\mathbb R^J`$, write $`b=(1,2,\ldots,2^{t-1})^\top`$ for the $t$ binary place values. For each group $v$ fix linear maps using any bases from the preceding spans.

* Distribute column $`U_{:v}`$ among its incidences as scalars $`A_{ij}`$ with $`\sum_{j\in v}\sum_{i\in I_j} A_{ij}p_i=U_{:v}`$. Use only one occurrence of any selected basis row.
* On **each** column $j$ in group $v$ choose $`B_{jk}`$ so $`\sum_{k\in K_j}B_{jk}q_k=z_v b`$. Give unused slots zero.

For a binary $`t\times R`$ digit matrix $X$ put $`C_{ki}=q_k^\top Xp_i`$. These entries are integers in $`[0,tR]`$. For fixed $X$ the identity is

```math
\begin{aligned}
 \sum_\lambda w_\lambda F_\lambda(A(U))G_\lambda(B(z))H_\lambda(C(X))
 &=\sum_v\sum_{j\in v}\sum_{i\in I_j} A_{ij}
       \left(\sum_{k\in K_j}B_{jk}q_k\right)^\top Xp_i\\[0pt]
 &=b^\top XUz .
\end{aligned}
```

This is where repeated output variables matter. The same $`z_v`$ can be encoded separately in every column belonging to its group. Overlaps of the $`I_j`$ within a group are harmless because only their **union** must span. The digit side has no basis inversion.

## Dictionary, common selection and exact decoding

Let $`H=tR(4M+1)^M`$ and $`g=\lfloor\log u/\log(2H+1)\rfloor`$. Partition the rows of $W$ into blocks of $`gR`$ and the columns into blocks of $J$, padding at the ends by zeros. In each tile take $g$ consecutive $`R\times J`$ slices $`U_r`$ and write the corresponding query entries in binary as $`b^\top X_r`$ for $`1\le r\le g`$. All entries are less than $`u^4\le2^t`$.

For each tile and term $`\lambda`$ store, for **every** vector $`y\in\{-H,\ldots,H\}^g`$, the one scalar measurement

```math
 D_{\lambda,y}(W)=\sum_{r=1}^g y_r F_\lambda(A(U_r)).
```

The tile index is implicit. Each is a fixed real linear functional and thus a matrix under the prescribed pairing. At a query select just the vector with $`y_r=H_\lambda(C(X_r))`$ at each term. It fits by the coefficient bound. This list uses only the query and fixed tables. Multiply the selected reading by $`w_\lambda G_\lambda(B(z))`$ with the local output test, and sum over terms and tiles. The last identity gives exactly $`a^\top W z`$. Taking every standard basis test recovers $`W^\top a`$ on that **one list**, with no other readings.

The count and storage, even counting duplicates, are

```math
 s=\left\lceil\frac{u}{gR}\right\rceil\left\lceil\frac{u}{J}\right\rceil N,
 \qquad s(2H+1)^g\le su .
```

Here $`M=\Theta(\log\log u)`$, $`R,J`$ are polynomially bounded in $`\log u`$, $`\log(2H+1)=\Theta(M\log M)`$ and $`g=\Theta(\log u/(M\log M))`$. Hence $`s=O(u^2M/g)`$, giving the claimed rate. If grouping or the binary span search fails, $`g=0`$, or $`s\ge u^2`$, use the charged coordinate dictionary instead. These alternatives disappear eventually and guarantee the cap $`u^3`$ at every size.

## Checks, scope and attribution

The grid is complete and no answer table for a subfamily is used. The factorization uses the common union just counted. Charging all lists separately already fails at $`3u`$ as in [the brief](../../../SPRINT.md). The column incidence control only forces order $`u^2/J`$ here, since one tile can touch $J$ outputs. Even full density can be imposed with a single extra offset reading as in CONSTRUCT. On the fast branch $`su+1\le u^3`$. No bound on decoding work or numerical stability is claimed.

[PartialProduct.lean](PartialProduct.lean) checks the polynomial expansion and product induction over commutative rings with Lean 4.19.0 at trust zero. The reported axioms are propositional extensionality and quotient soundness, plus classical choice for the induction. [The exact test](partial_product.py) checks the tensor coefficients and a grouped example with repeated output, cancellation and multiple slices. All 80 base triples and 4,096 scalar checks passed. Omitting a repeated output encoding broke 768 checks. The small example tests the identity with prescribed groups, outside the asymptotic packing regime. Group packing, binary span choice, interpolation, growth and the general dictionary argument are hand proofs.

The starting sign table is RECURSE's [control after (19)](https://github.com/amcnamara/research-complexity/blob/84256cd220b5ec5739d76f49bfd178853459c594/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md). Coppersmith compresses at a single chosen size and balances the dimensions. The [TENSOR proof](../tickets/slq-tensor/proof.md), [RIGIDITY construction](../tickets/slq-rigidity/construction.md) and [INFORMATION construction](../tickets/slq-information/proof.md) also batch digit queries. These are overlapping approaches. The grouping and use of small binary maps on the digit leg above are separate deductions. This argument uses the displayed identity directly and does not invoke a direct-sum theorem, a matrix multiplication exponent or an unproved external result. Priority remains open.

The two smaller lower targets are compatible with this upper bound. If the [separate transfers](../../../TRANSFER.md) stand, the quantity $`bT(u)`$ in their notation is at most order $`n^3(\log\log n)^2\log\log\log n/\log^2 n`$. This limits the lower bound obtainable from that quantity. It supplies neither a circuit nor a pair of lifts. The opening independent review does not assess this proof.

## A sharper bound by holding two counts fixed

There is a simpler way to avoid the interpolation loss in the preceding construction. I get

```math
 T(u)=O\!\left(\frac{u^2(\log\log u)^{3/2}}{\log u}\right).
```

Use the same $`t,d,M`$ as before. Retain precisely the columns with $`m(j)=8d`$. Use each as one output without grouping. On **both** the $B$ and $C$ legs keep only positions $k$ with exactly $d$ occurrences of symbol $2$. Each retained column now has $`2^{8d}`$ possible rows and $`\binom{2d}{d}\ge2^d\ge2t`$ possible digit positions. Set $`R=2^{8d-1}`$ and $`J=\binom{10d}{8d}2^{8d}`$. The same binary spanning argument still applies.

Evaluate **only at $`x=1`$**. To see why this is exact, consider a coefficient with indices $`A_{ij},B_{j'k},C_{k'i'}`$ in the single-copy formula. In every product where the three variables appear, its power of $x$ is

```math
 2+2(\mathbf1_{j'=1}-\mathbf1_{j=1})+\mathbf1_{k'=2}-\mathbf1_{k=2}.
```

Indeed the $A$ factor contributes zero for column one and two otherwise. The $B$ factor contributes two for $f$, one for $g$ and zero for $`h,i`$. The $C$ factor contributes one for $l$ and zero for $`j,k`$ in the entry notation above. Tensoring adds these degrees. The two count restrictions force the total to be exactly $`2M`$ even on terms where indices fail to match. Thus evaluation at one returns the desired coefficient, with every unwanted term cancelled. Dropping either count restriction without restoring interpolation need not work.

The same dictionary and decoding apply with $`N=5^M`$, $`H=tR\,2^M`$ and $`g=\lfloor\log u/\log(2H+1)\rfloor=\Theta(\log u/M)`$. The evaluated digit forms have at most $`2^M`$ total absolute coefficient mass. By Stirling's formula $`RJ=\binom{10d}{8d}4^{8d}/2=\Theta(5^M/\sqrt M)`$, since the binomial mass at its mean for parameter $`4/5`$ is of order $`1/\sqrt M`$. Hence $`s=O(u^2\sqrt M/g)`$ with the very same cap and fallback. This second argument uses Coppersmith's choice of a single size. Restricting the digit positions as well removes the evaluation overhead. It needs neither the grouping lemma nor coefficient interpolation in the actual measurements.

The exact script also tests the degree rule on each base coefficient and the restricted two-copy contraction. Only the hand proof extends these count restrictions to arbitrary tensor powers. The resulting ceiling on the transferred quantity improves to $`O(n^3(\log\log n)^{3/2}/\log^2 n)`$.
