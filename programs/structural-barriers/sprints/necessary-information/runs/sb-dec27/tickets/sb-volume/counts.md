# How many distinct sides does each axis need?

Use the [exact binary problem](upper.md) and let $c=c(k)$ be any real scale with $\ln k\le c=o(k)$. Put

```math
L=\ln(k/c),\qquad f=L/\ln L.
```

**Candidate theorem.** There is a cover at the actual supplier budget $M=2^{\lceil k\log_2(4/3)\rceil}$ using $O(f)$ distinct sides and $O(f)$ distinct index membership patterns per axis. One binary matrix gives a common report of length at most $k+(1+o(1))c$. Conversely, any cover of width at most $k+O(c)$ needs $\Omega(f)$ real incidence rank on $\Omega(k/c)$ axes by [the deletion and determinant bounds](geometry.md#how-many-different-sides-and-membership-patterns). Indeed $s\ln s\ge 2L-O(1)$ there. The rank lower bound implies both counting lower bounds and holds with arbitrary joint label choices.

In particular $c=\ln k$ gives the optimal order $\ln k/\ln\ln k$ for the maximum of either count at logarithmic overhead. The [other construction](upper.md) has a smaller additive error in its width estimate. Here we optimize the number of different sides as well. When talking about supplier cells we count the assigned **box sides**. Assigning each word to its first box can shrink some cell projections. Any lower bound applies to those projections too, by making them the box sides.

## From a signed matrix to sides

Suppose a square matrix $B$ of size $N$ with entries $0,1,-1$ has positive vectors $p,q$ satisfying

```math
Bq=\mathbf1,\qquad B^\mathsf{T}p=\mathbf1.
```

The sums of $p$ and $q$ agree by evaluating $p^\mathsf{T} Bq$. Call this sum $S$. Here $p$ is a vector of weights local to this proof, with the supplier budget written as $M$.

Expand each entry into a two-by-two block. For signs repeat the sign throughout. For zero use the two-by-two matrix with diagonal $+1$ and off-diagonal $-1$. Form a binary matrix indicating the negative entries and take two copies on the diagonal, zeros elsewhere. Its $4N$ rows represent possible omissions. Its $4N$ columns represent groups of indices. Each of the four row copies of $i$ gets sampling probability $p_i/(4S)$ and each column copy of $j$ gets target mass $q_j/(4S)$.

Each expanded row omits total target mass $(S-1)/(4S)$, since an entry $B_{ij}$ gives $1-B_{ij}$ omitted copies in its block. The transposed equation likewise gives every column omission probability $(S-1)/(4S)$. Thus putting

```math
c'=\frac{k}{3S},\qquad h=\frac{4k}{3},
```

the target side width is $h(3/4+1/(4S))=k+c'$. Round all group cardinalities down or up from $h$ times their masses, keeping sum $h$ by giving one extra symbol to as many nonintegral groups as needed. The side width increases by at most $4N$. A column's probability is unchanged and empty groups can be ignored.

Sample $M$ products, independently choosing a row by these probabilities on every axis in every product. Each word lies in one sample with probability $\pi=(3/4+1/(4S))^k$, so

```math
M\pi\ge(1+c'/k)^k .
```

If the latter quantity exceeds $k\ln h$ the union bound over all $h^k$ words gives an exact cover. All sides come from the same $4N$ possibilities. If the maximum width is $w$, assign independent uniform binary columns of height $w+\lceil\log_2(4N)\rceil$ to the indices. On any side the probability of a nonempty zero sum is at most $(2^w-1)2^{-w-\lceil\log_2(4N)\rceil}\lt1/(4N)$. Thus some single matrix has independent columns on every side. The report is a vector of that height giving the required inner products on the selected side. The reader only uses its actual index and the vector. The supplier fixes one box per word. No sampled choice, group identifier or extra label travels with the report.

## Tuning the two weights

The sign change in [Hansen et al., Proposition 19](https://arxiv.org/pdf/1206.1751#page=9) makes inverse row and column sums nonnegative in a matrix game. Here the sum must meet a prescribed scale. We give the matrices, the signs and the estimate directly.

Take a power of two $n\ge8$, $2\le m\le n/4+1$ and a multiple of four $4\le a\le n$. The following matrices have $N=n+m$. Use an $n$ by $m$ matrix $U$ with columns $u_i$ and an $m$ by $n$ matrix $V$ with rows $v_i^\mathsf{T}$.

* For $u_2,\ldots,u_m$ take distinct columns of a Walsh matrix of order $n/4$ and repeat each entry four times. These are sign columns of squared norm $n$, mutually orthogonal. Set $v_i=u_{i+1}$ for $i\lt m$.
* Give $u_1$ the pattern $(1,-1,1,-1)$ and $v_m$ the pattern $(1,1,-1,-1)$ on each consecutive group of four in the first $a$ positions. Elsewhere both vanish.

Thus $VU$ is $n$ times the matrix with ones on the first superdiagonal and zeros elsewhere, including its last row. Define

```math
A=\begin{pmatrix}I_n&-U\\[0pt]-V&I_m\end{pmatrix}.
```

It is nonsingular since $I_m-VU$ is triangular with diagonal one. Define sign vectors $x,y$ with last $m$ positions all $+1$. In the first $n$ positions use $u_1$ where nonzero and $u_2$ elsewhere for $x$, and $v_m$ where nonzero and $v_{m-1}$ elsewhere for $y$. Denote the first $n$ entries by $x_0,y_0$.

Write $A^{-1}y=(y_0+Uz,z)$. The bottom equations are

```math
z_m=a+1,\qquad z_i=nz_{i+1}+1+v_i^\mathsf{T}y_0 \quad(i\lt m).
```

The additive terms have absolute value at most $n+1$. Starting with $a+1\ge5$, each term is at least twice the following one. In particular each exceeds one plus the sum of all terms following it. The first nonzero column entry at each position therefore controls the sign of $y_0+Uz$ there. It comes from $u_1$ or $u_2$, so the sign vector of $A^{-1}y$ is exactly $x$. Transposing reverses the recurrence, starting at $1+u_1^\mathsf{T}x_0=a+1$. The last nonzero row entry controls the sign in the top part of $A^{-\mathsf{T}}x$, giving sign vector $y$.

Now take $B=\mathrm{diag}(y) A \mathrm{diag}(x)$. Then $q=B^{-1}\mathbf1$ and $p=B^{-\mathsf{T}}\mathbf1$ are strictly positive, with

```math
S=x^\mathsf{T}A^{-1}y=a^2 n^{m-1}\big(1+O(1/a)\big). \qquad (1)
```

Indeed $z_i=n^{m-i}(a+1+O(1))$ uniformly since $(n+1)\sum_{j\ge1}n^{-j}\le2$. The $z_1$ coefficient in $S$ is $1+x_0^\mathsf{T}u_1=1+a$. All other coefficients have absolute value at most $n+1$, contributing in total $O(a n^{m-1})$ by the geometric sum. The last term $x_0^\mathsf{T}y_0$ has magnitude at most $n$, also within that error since $m\ge2$.

## Parameters for every large size

Take $n$ to be the smallest power of two at least $8L/\ln L$, and set

```math
\eta=n^{-1/4},\quad X=\frac{k}{3(1+2\eta)c},\quad
m=\lfloor\log_n X\rfloor,\quad
a=4\left\lfloor\frac14\sqrt{\frac{X}{n^{m-1}}}\right\rfloor .
```

For all sufficiently large $k$, $m\sim L/\ln L$ so $2\le m\le n/4+1$. The square root is between $\sqrt n$ and $n$. Therefore (1) gives $S=X(1+O(n^{-1/2}))$, and

```math
(1+\eta)c\le c'\le(1+3\eta)c .
```

Here $c/k=e^{-L}=o(\eta)$. Consequently $k\ln(1+c'/k)\ge(1+\eta/2)c$ eventually. Since $n=O(\ln k)$ and $c\ge\ln k$, we have $\eta c\gg\ln\ln h$ with the ratio tending to infinity. This proves $(1+c'/k)^k\gt k\ln h$ as required. The symbol rounding and common matrix together add at most $4N+\lceil\log_2(4N)\rceil=o(c)$ to $k+c'$. This proves the theorem at each large $k$ without any divisibility beyond the ticket assumption.

## Checks and open implication

[Stem.lean](Stem.lean) proves the scalar dominance used for either direction of the recurrence, equal total weights and the signed sum needed to count omissions. [weights.py](weights.py) constructs and verifies both signed vectors, both matrix equations, the scale against a loose error bound and every row and column omission sum for all 340 choices with $n$ from eight through 64, plus six larger cases. It also checks the sufficient count at aligned sizes $k=3Sb$ for $b$ twice the binary length of $S$ plus four. Here $(1+1/(3S))^{3S}\ge2$, so $2^b\gt k\ln(4N)$ suffices by counting group words. This finite test uses integral group sizes. The uniform tuning and asymptotic estimates are hand arguments.

The [sampling barrier](batches.md) still applies. Achieving the right incidence rank at logarithmic overhead gives no joint selection of boxes with constant overhead.
