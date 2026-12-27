# Uniform targets with unequal probabilities

Let $`N=2^q`$, $`q\ge2`$, and let both targets at every pair be $`b_N=(3N-2)/(4(N-1))`$. I obtain a cut solution with

```math
t_*(N)=N+4q-6
\qquad (7)
```

**distinct** rows. For $`N\ge16`$ this is strictly between $N$ and $`2(N-1)`$. At $N=16$ it uses 26 rows instead of 30. At $N=1024$ it uses 1,058 instead of 2,046. The weights below are part of this construction. They can be prescribed before seeing any source.

## Sign moments

Write a random cut row as a sign vector $y$ with one positive entry for each positive color and one negative entry for each negative color. Let $`\mathbf1`$ be the all-ones vector and $`J=\mathbf1\mathbf1^\top`$. The uniform targets in [the cut equations](cuts.md) say both the $++$ and the $--$ events at each pair have probability

```math
\lambda=1-b_N=\frac{N-2}{4(N-1)}.
```

Their equality gives $`\mathbb E y_i+\mathbb E y_k=0`$ at every distinct pair, forcing all means zero by triangles. Their sum determines the pair correlation. Conversely expanding the indicators of the two events recovers both probabilities from

```math
\mathbb E y=0,\qquad
\mathbb E yy^\top=\frac{NI-J}{N-1}.
\qquad (8)
```

The second equation itself forces balance since $`\mathbb E(\sum_i y_i)^2=0`$.

## Split into equal and opposite halves

For $`N=2m`$, with probability $`(m-1)/(2m-1)`$ take a row $a$ of a solution for length $m$ and return $`(a,a)`$. With probability $`m/(2m-1)`$ take $m$ pairwise independent fair signs $z$ and return $`(z,-z)`$. At $`m=1`$ omit the first branch. Both branches are balanced with zero mean. For $`m\ge2`$, the first contributes $`(mI-J)/(2m-1)`$ to each of the four second-moment blocks. The second contributes $`mI/(2m-1)`$ to diagonal blocks and its negative to off-diagonal blocks. Their sum is exactly (8).

Unroll this recursion. For each $`m=1,2,4,\ldots,N/2`$, take $`L_m`$ equiprobable rows for the signs $z$ at that scale. Append $`(z,-z)`$ repeated $`N/(2m)`$ times as one row at the final length. Each such row has weight

```math
w(m)=\frac{m}{(N-1)L_m},\qquad
L_1=2,\quad L_2=4,\quad L_m=m+4\ \ (m\ge4).
\qquad (9)
```

These weights sum to one by the geometric series. Rows from different scales are distinct since the smaller scale repeats across the two halves of a larger period, while the larger scale reverses sign. Summing $`L_m`$ gives (7). Thus (7) is also an upper bound for the minimum support with freely chosen real weights.

## Sign arrays at each scale

Take $m$ nonconstant mutually orthogonal columns orthogonal to a column of ones in a normalized Hadamard matrix of order $`L_m`$. Its uniform row gives the required fair signs and identity second moment. This standard use of Hadamard matrices for pairwise independence is discussed by [Gavinsky and Pudlák, p. 334](https://dml.cz/bitstream/handle/10338.dmlcz/145838/CommentatMathUnivCarolRetro_57-2016-3_7.pdf#page=3). For $`m=1,2,4`$ take the binary character table of order $`2m`$ and columns numbered $1$ through $m$ starting the constant at zero. These include every coordinate form, hence distinguish all rows. For $`m\ge8`$ keep any $m$ nonconstant columns. Deleting four columns cannot identify two rows since their distance is $`(m+4)/2\gt4`$.

Here is the specific order construction to avoid any general Hadamard existence assumption. Use the classical Golay pair and Goethals–Seidel method, as catalogued in [Egan, Kotsireas, London and Ó Catháin v3, Theorem 3](https://arxiv.org/pdf/2610.27175v3#page=3) and [their table of ingredients](https://arxiv.org/pdf/2610.27175v3#page=8). For $`m\ge4`$, form sign sequences $a,b$ of length $`m/4`$ starting from two singletons $`(1)`$ and doubling by $`(a,b)\mapsto(a\Vert b,a\Vert(-b))`$, where $`\Vert`$ concatenates. Interpreting sequences as polynomial coefficients, the sum of squared moduli on the unit circle doubles at every step. Write $`k=m/4`$ and take four sequences

```math
a\Vert(1),\quad a\Vert(-1),\quad b\Vert(1),\quad b\Vert(-1).
```

The sum of squared moduli is $`2(2k)+4=4(k+1)`$. Thus their circulant matrices $A,B,C,D$ satisfy $`AA^\top+BB^\top+CC^\top+DD^\top=4(k+1)I`$, by evaluation at all $`(k+1)`$-st roots of unity. For the permutation matrix $R$ of index negation modulo $`k+1`$, take the array

```math
\begin{pmatrix}
A&BR&CR&DR\\[0pt]
-BR&A&D^\top R&-C^\top R\\[0pt]
-CR&-D^\top R&A&B^\top R\\[0pt]
-DR&C^\top R&-B^\top R&A
\end{pmatrix}.
```

Its product with its transpose is $`4(k+1)I`$ by the displayed circulant identity, commutation and $`RX=X^\top R`$ for each circulant $X$. This gives order $`m+4`$. Multiply each row by its first entry to normalize.

## Prescribing the list

If the supplied probabilities can be grouped into masses (9), repeat the corresponding vector on each group. Hence every list length at least (7) **admits a choice** of probabilities giving the unconditional [maximum price](cuts.md#when-the-cuts-exist) $NB$. The minimum number of distinct cuts concerns the merged list. Splitting masses changes the list length without increasing that number.

For equal probabilities the reduced denominator of $`\lambda`$ is $`2(N-1)`$. Thus no equal list in the intervening range can work. Both orientations of all nonzero binary linear forms give that denominator exactly, as in the [supervisor's control](https://github.com/amcnamara/research-complexity/blob/77469559ec350e727812844e7f4d445a8af7c65a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/2026-12-27-004346-balance.md#control-and-scope). In particular a single support bound cannot classify arbitrary **prescribed** laws in the range where (7) works. For those laws [the exact extraction](cuts.md#weak-comparisons-suffice) uses their actual weights and targets.

[build.py](build.py) generates (9), checks full row orthogonality of the arrays of orders $`m+4`$ for dyadic $`4\le m\le512`$, tests distinctness and balance, and counts both signs on every pair with integer-scaled masses at $`N=4,8,\ldots,1024`$. The recursion is a hand construction. The ingredient arrays are standard.
