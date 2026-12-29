# A common list with no repeated triple across all rows

Use either the [ordered pools and loop](pools.md#the-loop) or the [field pools](whole.md#legal-names) with their outer choices held fixed. Write $k=m-n$ and $`p=|H|`$. Concatenate the three $h$-bit indices in every row, first successor rows then predecessor rows. Append the seven noninitial truth entries of every row except the successor rows on $H$, in print order. The parameter cube has dimension

```math
D=6kh+7(2k-p).
```

Every parameter vector prints a legal loop, and one can recover the vector from the print. The leading bit of every name is zero. The low $`\ell`$ bits are affine in its index. All truth slots are either constants or single parameters. Thus every affine form of printed names and truth entries restricts to an affine form on this cube.

## Parameters and enumeration

Choose fixed integers $`a\ge0`$, $`w\ge1`$ before constructing the list. With base-two logarithms set

```math
\begin{aligned}
M&=m^a,\qquad z=\lceil\log_2(16M)\rceil,\\[0pt]
L&=z\quad(w=1),\qquad L=2^w z\quad(w\ge2),\\[0pt]
t&=\lceil\log_2(64MDw^L)\rceil,\qquad Q=2^t.
\end{aligned}
```

Enumerate all monic irreducible binary polynomials $f$ of degree $t$, then all **nonzero** binary linear forms $y$ on the field $`K_f=\mathbb F_2[T]/(f)`$ in the monomial basis. Here and below the field for a form is the one specified by its seed $`(f,y)`$. The parameter vector of this seed is

```math
u_i=y(T^i\bmod f),\qquad 0\le i\lt D.
```

This is [Alon, Goldreich, Håstad and Peralta, Construction 1 and Proposition 1](https://johanhastad.se/almostindep.pdf#page=7) with zero initial vector omitted. Multiplying the relation $f(T)=0$ by consecutive powers and applying $y$ gives their recurrence. The omission costs a little bias and makes every print distinct. We give the argument directly.

## Counting and bias

Let $`I_t`$ count the polynomials enumerated. For $`t\ge4`$ the finite field theorem gives

```math
\frac{Q}{2t}\le I_t\le\frac Qt,\qquad J=(Q-1)I_t.
```

Indeed each degree-$t$ polynomial on this list accounts for $t$ distinct roots in the field of size $Q$. Every element whose minimal degree is smaller belongs to a proper subfield of degree at most $`\lfloor t/2\rfloor`$. Their number is at most $`\sum_{i=1}^{\lfloor t/2\rfloor}2^i\le Q/2`$.

A parity on any nonempty subset of the parameter positions has value $y(A)$ for the corresponding nonzero polynomial $A$ of degree at most $D-1$. At most $`(D-1)/t`$ choices of $f$ divide it. For any other $f$, $A$ has nonzero residue. Among **all** forms the two signs cancel by adding a form taking value one there. Dropping the zero form leaves average sign $`-1/(Q-1)`$. The absolute average sign on the list, also after adding a constant, is thus at most

```math
\beta=\frac{2(D-1)}Q+\frac1{Q-1}\le\frac{4D}{Q}\le\frac1{16Mw^L}.
```

For every affine region $F$ of the cube the fraction of the list in $F$ is at most its uniform mass plus $`\beta`$. For a nonempty region average the parity signs for all linear combinations of independent defining equations, moving the constant to the left. This equals the indicator of $F$ by cancellation on a violated equation. Only the empty combination has zero linear part, contributing exactly the uniform mass. The bound follows by averaging the remaining biases. This estimate is independent of the number of equations.

## Distinctness and the old incidence test

For large $m$, $`D\ge2t`$. For a fixed $f$ the first $t$ outputs specify $y$. If another polynomial $g$ of the same degree produced the same first $2t$ outputs, agreement would hold on every polynomial of degree less than $2t$ by linearity. The form for $g$ vanishes on $`g,Tg,\ldots,T^{t-1}g`$. For $`f\ne g`$ these residues form a basis modulo $f$ because multiplication by the nonzero residue of $g$ is invertible. Then $y$ would vanish on a basis, which is impossible. Hence the $J$ backgrounds and all $J$ products at any fixed core are distinct.

In fact **no seed** passes the test that every background row reads the same unordered triple. By [disjointness of the slot alphabets](pools.md#three-disjoint-pools) this would force a common ordered triple, and therefore a period $3h$ on the initial $6kh$ parameters. Eventually $`t\gt3h`$ since $`t\ge\ell=bd`$ and $`h\le b/2`$, and $`6kh\ge t+3h`$. A period would give

```math
y\big(T^i(T^{3h}+1)\bmod f\big)=0,\qquad 0\le i\lt t.
```

Again the multiplier is nonzero modulo $f$ and the displayed inputs form a basis. This also excludes any period between one and $t-1$ on a prefix long enough for the same argument. The ordering with name indices first matters for this particular test.

For the field pools we add an outer seed to the first truth parameters by bitwise exclusive or. This fixed translation for each outer seed preserves absolute bias and leaves the name prefix unchanged. Distinct inner seeds still give different high name bits. Two copies of the same inner seed with different outer seeds differ in their truth entries.

## Uniform generation cost

Enumerate polynomials by their $t$ lower coefficients. Trying monic divisors through degree $`\lfloor t/2\rfloor`$ costs $`O(Q^{3/2}t^2)`$ bit operations in all. This explicit enumeration accounts for the field representation issue addressed in the [construction addendum](https://www.csc.kth.se/~johanh/almostindepadd.pdf#page=1). For a seed, compute successive residues by multiplying by $T$ and reducing. Store indices on a sequential tape. In row order read indices and generate any required truth entries from the continued sequence. For the original pools, to test membership of an output coordinate in $H$, handle $m$ separately and use the high $h$ bits to reconstruct the three candidate labels. No table indexed by the entire set of names is required.

With $`N_m=m+1+2m(10+3(\ell+1))`$ printed bits, the cost per seed including the core copy is $`O(Dt^2+m\ell h+N_m)`$. In particular computing the three names and checking for a forced successor table take $`O(\ell h)`$ per row by binary matrix scans. Seed counters and binary coordinate counters fit this bound. Parameters and the greedy matrix take $`O(2^{2h}\ell^3)`$ preprocessing by direct enumeration for the main choice $`h=\lfloor b/2\rfloor`$. All lengths, divisibility tests and orderings are determined by the dimension and fixed integers. Since $`D=O(m\log m)`$ and $`w^L\le(32M)^{2^w\log_2 w}`$,

```math
Q=O_w(m^\rho\log m),\qquad
\rho=1+a(1+2^w\log_2 w),\qquad J\le Q^2/t .
```

The exponent is for fixed width. [sample.py](sample.py) checks signed counts, distinctness and the common-triple obstruction on small examples. There is no claim of a practical list size.
