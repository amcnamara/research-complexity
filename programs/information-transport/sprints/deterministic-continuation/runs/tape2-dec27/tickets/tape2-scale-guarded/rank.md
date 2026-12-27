# One fixed degree suffices for the list decision

Let $`\mathcal V(G)=\mathcal R_1\cup\mathcal L\cup\mathcal D`$ be the answers to [the two one-selector tests](price.md#the-price-of-selecting-the-other-section) and [the five-gate test](tight.md). Each answer $V$ has $`m'=4\cdot2^a`$ bits. Use $`M=|\mathcal V(G)|`$. Equations (8) and (9) give

```math
 M\le 2|Y|,\qquad |Y|\le 3^t M^8 . \qquad (13)
```

Form a matrix with one row for each allowed witness from these tests. Use **all** sets of at most $`L=\lfloor\log_2 S\rfloor`$ terminal addresses as columns, including the empty set. Its entry is one precisely when all answers there are one. Write

```math
 \rho(G)=\mathop{\mathrm{rank}}\nolimits_{\mathbb F_2}
 \left(\prod_{i\in I}V_i\right)_{V,\ I\subseteq [m'],\ |I|\le L}.
```

One may repeat rows arbitrarily. This concerns only the $`r_1,r_2,p`$ coordinates in a terminal section. Neither the large set of selected patterns nor any supplied gate labels are column indices.

**Criterion.** The guarded lists are polynomial on a given set of rows if and only if $`\rho(G)`$ is polynomial there. The degree is fixed before choosing the polynomial. More quantitatively, for each fixed integer $`D\ge0`$, at all sufficiently large lengths,

```math
 \rho(G)\le 2|Y|,\qquad
 \rho(G)\le S^D\quad\Longrightarrow\quad |Y|\le S^{8\cdot2^{D+1}+1}.
 \qquad (14)
```

Equivalently, the first new property to prove for a small list is the existence of polynomially many common products of at most $L$ output bits such that every such product is a **fixed parity** of those common products across all allowed changes of the near-minimum circuits. The products and coefficients can depend on $G$, and have to serve all witnesses for that $G$. For a large list one needs arbitrarily large powers of $S$ as orders of nonsingular submatrices on the stipulated mass. This property uses no sampling or distinction between different circuits giving the same result. It does not suggest the machine evaluates such a matrix.

## Dimension argument

Here is the standard Boolean evaluation-rank estimate in the form needed. On any set $A$ of $m$ distinct Boolean strings, let $`h_d(A)`$ be the rank of the products of degree at most $d$. For every nonnegative integer $b$,

```math
 m\ge 2^b\quad\Longrightarrow\quad h_d(A)\ge\sum_{j=0}^d\binom bj . \qquad (15)
```

For the binary field compare [Abbe, Shpilka and Wigderson, Lemma 4.10 and the argument via Wei's theorem](https://www.ias.edu/sites/default/files/math/csdm/14-15/AbbeShWi2014.pdf#page=25). We include an elementary proof to cover the equality endpoint. The affine Hilbert function interpretation is also used by [Moran and Rashtchian, Section 3](https://arxiv.org/pdf/1511.08245v3#page=7).

Define $`f_d`$ by linear interpolation through zero at zero and $`\sum_{j=0}^d\binom bj`$ at $`2^b`$. Use zero for binomial coefficients above the top index. Each $`f_d`$ is nondecreasing and concave. For $d=0$ this is immediate. For $`d\ge1`$ the slope from $`2^b`$ to $`2^{b+1}`$ is $`2^{-b}\sum_{j=0}^{d-1}\binom bj`$, the probability of at most $`d-1`$ ones in $b$ independent fair bits. These probabilities decrease weakly and start at one. By Pascal's identity and interpolation, for $`x\ge2`$ and $`d\ge1`$,

```math
 f_d(x)=f_d(x/2)+f_{d-1}(x/2).
```

Induct on the number of coordinates to show $`h_d(A)\ge f_d(m)`$. The cases $`m\le1`$ or $d=0$ are immediate. Split on one coordinate into projected families $`A_0,A_1`$, naming the smaller one $`A_1`$ with size $u$. Lift independent products from $`A_0`$ and add independent products of degree at most $`d-1`$ on $`A_1`$ multiplied by the indicator of its side. This indicator is the bit or its complement. The second collection vanishes on the first side, so the combined polynomials are independent. Hence

```math
 h_d(A)\ge h_d(A_0)+h_{d-1}(A_1)\ge f_d(m-u)+f_{d-1}(u)\ge f_d(m).
```

Indeed the middle expression in $u$ is concave on $`[0,m/2]`$ with both endpoint values $`f_d(m)`$. This proves (15).

For (14) we have $`\rho(G)\le M`$. Put $`K=2^{D+1}`$. If $`M\ge 2^{KL}`$, apply (15) with $b=KL$ and use

```math
 \rho(G)\ge\binom{KL}L\ge K^L\gt S^D
```

for $L\gt D$, by choosing one index from each of $L$ disjoint blocks of size $K$. Thus $`M\lt 2^{KL}\le S^K`$ under the rank cap. Apply (13) and $`3^t\le S`$.

## Why use this degree?

There is a general obstruction to shortening it. For any prescribed sequence $`d=o(L)`$ of positive degrees, let a family of answers be arbitrary on $`b=L\lfloor L/d\rfloor`$ coordinates and fixed zero on the rest. This fits in $`m'`$ for large lengths and has $`2^b=S^{\omega(1)}`$ answers. Yet the log rank at degree $d$ is at most $`d\log_2(\mathrm e b/d)=o(L)`$ by the binomial sum bound. This example tests the rank implication for arbitrary answer sets only. Realizability of these answers by the guarded circuits would be an additional requirement.

The [earlier common parity tests](https://github.com/amcnamara/research-complexity/blob/2595a8fb1d61518078b1fcc7cf44b41b1389c973/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-scale-typical/price.md#a-scalar-cost-without-listing-any-final-tables) also convert counting to a cost question. Here every product uses at most the same $L$ addresses even when testing an arbitrarily high polynomial cap. The dimension estimate is prior mathematics. The application uses the guarded section identities and the absolute three-gate excess of (10).
