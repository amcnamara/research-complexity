# Fixed counts give a nearly logarithmic saving

**CONSTRUCT · author derivation and stress test.** The [supervisor's sharper construction](https://github.com/amcnamara/research-complexity/blob/6ae900fadaeeff9eb475295df56eeabbefd17285/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/reports/2026-12-31-rectangular.md#a-sharper-bound-by-holding-two-counts-fixed) at `6ae900fadaeeff9eb475295df56eeabbefd17285` works at the stated cap. The supervisor combined the second count restriction and binary spanning maps with digit batching from [CONSTRUCT](construction.md) and [TENSOR](https://github.com/amcnamara/research-complexity/blob/e45cfb1a888ab3eb8c60c6a2328d052900ef5d57/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/proof.md).

**Attribution and improvement.** [Keewoo Lee, arXiv:2612.07975v2, 12 December 2026, Lemmas 5.1–5.2 and Section 5.3](https://arxiv.org/pdf/2612.07975v2#page=7) already gives the two fixed counts, binary extraction and a bound on the number of surviving products. Using that count improves the supervisor's exponent on $`\log\log u`$ from $`3/2`$ to one. The argument below supplies both versions directly, with all bases, address ranges and costs for this query model. This is author evidence for [equation (1)](../../../../SPRINT.md), pending separate review.

For each integer $`u\ge2`$, store at most $`u^3`$ real scalar linear measurements of an arbitrary real $`u\times u`$ matrix $W$. For every $`a\in\{0,\ldots,u^4-1\}^u`$, a single query-dependent set of readings recovers $`W^\top a`$ by real linear combinations, exactly for every $W$. The worst number of distinct readings satisfies

```math
 T(u)=O\left(\frac{u^2\log\log u}{\log u}\right)
       =o(u^2).
```

The claim holds for all sufficiently large $u$ with an absolute implied constant. The dictionary depends only on $u$. The selection is deterministic given $a$ and the dictionary. There are no free observations, random errors, adaptive probes or restrictions on precision.

## Exact restriction of five products

Use Schönhage's partial product as displayed by [Coppersmith, proof version 1, pp. 467–469](https://theory.stanford.edu/~virgi/cs367/papers/copper-rect1.pdf). Use the following local entry names only in this calculation.

```math
 A=\begin{pmatrix}a&b&c\\[0pt]0&d&e\end{pmatrix},\qquad
 B=\begin{pmatrix}f&g\\[0pt]h&0\\[0pt]i&0\end{pmatrix},\qquad
 C=\begin{pmatrix}j&k\\[0pt]l&o\end{pmatrix}.
```

At parameter one take

```math
 P=(a+b)(h+f)j+(a+c)i(j-l)+(a+d)(h-g)k+(a+e)(i+g)(k+l)-a(h+i)(j+k).
```

Actual expansion, including all errors, gives

```math
 \begin{aligned}
 P &= \mathrm{tr}(ABC)+bfj-cil-dgk+eil+egk+egl,\\[0pt]
 \mathrm{tr}(ABC)&=afj+agl+bhj+cij+dhk+eik.
 \end{aligned}
```

For a monomial $`A_{ij} B_{j'k} C_{k'i'}`$ define

```math
 \Delta=2(\mathbf1_{j'=1}-\mathbf1_{j=1})+\mathbf1_{k'=2}-\mathbf1_{k=2}.
```

Each trace term has zero imbalance. The six errors in the order displayed have imbalances $`2,1,1,1,1,2`$. In particular, errors of opposite sign **cannot** compensate in this count.

For $M$ copies use arrays with word indices and the allowed entry pairs in every coordinate. For each $`\lambda\in\{1,\ldots,5\}^M`$ define three linear forms $`F_\lambda,G_\lambda,H_\lambda`$. At a word entry take the product of the $M$ corresponding coefficients in the indicated local forms of $P$, assigning the minus sign of term five to the first form. The coefficient of any triple of entries in $`\sum_\lambda F_\lambda(A)G_\lambda(B)H_\lambda(C)`$ is the product of the local expanded coefficients, by distributivity. This does not require the input arrays to factor into smaller arrays.

Take the following parameters, using either choice consistently. The first is the supervisor’s and the second applies Lee’s term bound.

```math
 t=\lceil4\log_2 u\rceil,\quad d=\lceil\log_2(2t)\rceil,\quad m\in\{8d,10d\},
 \qquad M=m+2d,\qquad R=2^{m-1},\qquad J=\binom{M}{m}2^m.
```

Keep precisely the $J$ column words $j$ of $A$ and row words $`j'`$ of $B$ with $`2d`$ occurrences of symbol one. Keep only the column words $k$ of $B$ and row words $`k'`$ of $C$ with $d$ occurrences of symbol two. Zero all other entries. In every remaining monomial the sum of the local imbalances is zero, even for mismatched indices. A nonzero coefficient must therefore come entirely from trace terms. Conversely each matching triple has coefficient one. Consequently

```math
 \sum_\lambda F_\lambda(A)G_\lambda(B)H_\lambda(C)
   =\sum_j\sum_{i\in I_j}\sum_{k\in K_j} A_{ij} B_{jk} C_{ki}. \qquad (5)
```

Here $i,k$ are binary words on symbols one and two. For $`I_j`$ choose $`i_\nu=1`$ where $`j_\nu=1`$ and either symbol elsewhere. For $`K_j`$ choose the $d$ twos of $k$ within those $`2d`$ coordinates where $`j_\nu=1`$. Thus

```math
 |I_j|=2^{m}=2R,\qquad |K_j|=\binom{2d}{d}\ge2^d\ge2t .
```

The binomial inequality follows by selecting one of each of $d$ disjoint pairs. The sum of absolute coefficients of every $`H_\lambda`$ is at most $`2^M`$, since each local factor has at most two unit coefficients.

**Adverse test.** Dropping the restriction on $`j'`$ alone admits $bfj$ and dropping the one on $`k'`$ alone admits $`-cil`$. In each example fill the other $`M-1`$ coordinates with $d$ copies of $agl$, $d$ copies of $afj$ and $`m-1`$ copies of $bhj$. The other three counts hold and the raw tensor coefficient is respectively one or minus one in place of zero. This tests the tensor before any basis choice.

## Which products must we actually store?

For $`m=8d`$ take all $`N=5^M`$ products to reproduce the supervisor’s estimate. For $`m=10d`$ keep exactly the paths $`\lambda`$ with at least $m$ coordinates among the first four terms. Indeed, the fifth term forces the column of $A$ to be one at that coordinate. A retained column has $m$ non-one symbols. If the path fails the test then $`F_\lambda`$ vanishes identically on the allowed input. Deleting it is independent of the query. This is Lee's Lemma 5.1, with the local symbols numbered from one.

For the second choice, write $`W_r=\binom Mr4^r`$ for the number with exactly $r$ choices from the first four. Thus

```math
 N=\sum_{r=m}^M W_r,\qquad W_m=2RJ,\qquad
 \frac{W_{r+1}}{W_r}=\frac{4(M-r)}{r+1}\lt\frac45\quad(m\le r\lt M).
```

The last inequality uses $`M-m=2d`$ and $`m=10d`$. Hence $`N\le5W_m=10RJ`$. In every subsequent sum and table take only the paths specified by the chosen version. Equation (5) stays exact.

## Encode one arbitrary tile

Fix binary vectors $`p_i\in\{0,1\}^R`$ and $`q_k\in\{0,1\}^t`$ such that for every retained $j$ the vectors on $`I_j`$ and $`K_j`$ span their respective spaces over the reals. To see existence choose all vectors independently and uniformly. For any nonzero binary linear functional in dimension $R$ the probability of vanishing modulo two on a given $`I_j`$ is $`2^{-2R}`$. Summing over nonzero functionals and applying the analogous argument for $`K_j`$ bounds the probability of any failure by

```math
 J(2^{-R}+2^{-t}).
```

This tends to zero since $`M=O(\log t)`$, $`J\le3^M`$ and $`R\ge t`$. A minor with odd determinant works over the reals. Use the first successful assignment and bases in lexicographic order. The existence argument costs no random probes. Overlap between supports for different columns requires no independence of failure events.

Order the retained $j$ as the $J$ output positions. For $`U\in\mathbb R^{R\times J}`$ and $`z\in\mathbb R^J`$, take the following linear maps using the fixed bases, with all unused entries zero. Write $`b=(1,2,\ldots,2^{t-1})^\top`$ for the vector of consecutive powers of two.

```math
 \sum_{i\in I_j}A(U)_{ij}p_i=U_{:j},\qquad
 \sum_{k\in K_j}B(z)_{jk}q_k=z_j b .
```

Only these two maps use inverses. For binary digits $`X\in\{0,1\}^{t\times R}`$ put $`C(X)_{ki}=q_k^\top Xp_i`$ on all retained $k$ and all $i$. These are integers between zero and $tR$. Substitution in (5) yields

```math
 \begin{aligned}
 \sum_\lambda F_\lambda(A(U))G_\lambda(B(z))H_\lambda(C(X))
 &=\sum_j\left(\sum_{k\in K_j}B(z)_{jk}q_k\right)^\top
 X\left(\sum_{i\in I_j}A(U)_{ij}p_i\right)\\[0pt]
 &= b^\top XUz.
 \end{aligned} \qquad (6)
```

In particular $`H_\lambda(C(X))`$ is integral of magnitude at most $`H=tR2^M`$. The estimate avoids any assumption on conditioning of the two basis inverses.

## Store once and choose one common list

Take $g$ maximal with $`(2H+1)^g\le u`$. If $`g=0`$, the span test fails or the count $s$ below is at least $`u^2`$, store and charge all $`u^2`$ coordinates instead. Otherwise tile $W$ into blocks of $gR$ rows and $J$ columns with zero padding. Split each block into $g$ successive slices $`U_r`$ of size $`R\times J`$. For every block and $`\lambda`$, store one measurement for **each** $`y\in\{-H,\ldots,H\}^g`$ by the rule

```math
 W\longmapsto\sum_{r=1}^g y_r F_\lambda(A(U_r)).
```

This is a fixed real linear functional. Its matrix entries are its evaluations on the matrix units. Each $`U_r`$ comes from fixed coordinates or zeros, with no paid measurements omitted.

For a query write the entries for slice $r$ as $`b^\top X_r`$ using all $t$ digits, including leading zeros and zero rows of padding in the original matrix. This works up to $`u^4-1`$ since $`2^t\ge u^4`$. Select exactly the vector $`y_r=H_\lambda(C(X_r))`$ at each block and term. For any global test vector use the matching piece $z$ of length $J$ with zero padding. Multiply the selected reading by $`G_\lambda(B(z))`$ and sum. Equation (6) gives the sum of $`b^\top X_r U_r z`$ across slices and blocks, exactly the global bilinear answer. In particular the list never depends on the test vector, the matrix or any readings. Standard basis tests give all outputs on that list.

## Count, including the cap

Even with duplicate and zero readings the list size and dictionary size are respectively

```math
 s=\left\lceil\frac{u}{gR}\right\rceil\left\lceil\frac{u}{J}\right\rceil N,\qquad
 s(2H+1)^g\le su\lt u^3
```

on the fast branch. Full density can again be imposed by a single extra common offset reading as in [the original proof](construction.md), with $`su+1\le u^3`$. The tile restriction alone bounds the number of touched columns by $J$. Substituting this allowance in the column-incidence control only forces order $`u^2/J`$ readings.

For the supervisor’s choice $`m=8d`$ only, $`2RJ/N`$ equals the probability of $`8d`$ successes in $M$ independent trials of probability $`4/5`$. This is a mode, since the ratio from $r$ to $`r+1`$ successes is $`4(M-r)/(r+1)`$. The mean is $`8d`$ and the variance is $`4M/25`$. At most $`4/25`$ of the mass can lie at distance greater than $`\sqrt M`$ by the second moment about the mean. The remaining interval has at most $`2\sqrt M+1`$ integers. Hence $`N/(RJ)=O(\sqrt M)`$.

Finally $`\log(2H+1)=\Theta(M)`$, so $`g=\Theta(\log u/M)`$. Both $gR$ and $J$ are polynomially bounded in $`\log u`$, and $`M=\Theta(\log\log u)`$. Thus ceilings cost at most a constant factor eventually. The two reading bounds are

```math
 s=O\!\left(\frac{u^2N}{gRJ}\right)
  =O\!\left(\frac{u^2 M^{3/2}}{\log u}\right)\quad(m=8d),\qquad
 s=O\!\left(\frac{u^2}{g}\right)
  =O\!\left(\frac{u^2 M}{\log u}\right)\quad(m=10d).
```

Both bounds are $`o(u^2)`$, so all fallback conditions eventually disappear. This gives no running-time guarantee. Both smaller proposed lower bounds are consistent with this construction. Under the [separate transfer](../../../../TRANSFER.md), its right side $`bT(u)`$ is at most order $`n^3\log\log n/\log^2 n`$. This limits the method and gives no upper bound on physical maxima or lift inequalities.

## Verification scope

[FixedCounts.lean](FixedCounts.lean) proves (5) coefficient by coefficient, the vanishing of omitted products and the digit-form mass bound. [rectangular.py](rectangular.py) tests the errors, restriction failures, two inverse maps, exact decoding and counts. The binary span existence, general maps, schedule, all-size estimates and cap argument for this sharper version are hand proofs. [Tables.lean](Tables.lean) proves the quadratic refutation independently by the simpler square construction. No assumption about priority or an unverified multiplication exponent enters either proof.
