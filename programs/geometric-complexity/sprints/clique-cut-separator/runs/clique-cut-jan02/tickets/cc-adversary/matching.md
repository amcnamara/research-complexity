# The shift lost in a matching comparison

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author argument. I tested the [proposed matching comparison](../../../../SOURCES.md#oa113-and-oa126--matching-23-september-and-5-october-2026) on the [two distance tables](../../../../MODEL.md#pay-for-one-common-decrease). The direct comparison fails on three rows and three columns. A second obstruction covers arbitrary positive polynomial combinations with a paid bound at zero shift. Signed support arguments have a separate norm issue.

Let $D$ be the Hamming table $H$ on **all** required versus forbidden strings, or the squared reflected distance $D'$ on the same strings. The only source facts needed are

```math
 D\ge\delta J,\quad \mathrm{rank}_+(D)\le 2N,\qquad
 \delta=1\ \text{for }H,\quad\delta=4\ \text{for }D'.
```

Here $J$ is all ones of the appropriate size. For $H$ use the directed disagreements. For $D'$ the [reflection identity](../../../../MODEL.md#pay-for-one-common-decrease) telescopes the squared distance into one product on each of the same $2N$ rectangles. Each mismatch contributes at least four. At a matching bit the squared distance is unchanged in the next suffix. The promises are disjoint, including all encodings of zero and cancellations. No assumption is made on a free corner.

The optimizer can insist on arbitrarily small $`e\gt0`$ at extra cost at most **one** product. Given any shift $`e_0`$ with nonnegative residual, add $`(e_0-e)J`$ for $`0\lt e\le e_0`$. This also explains why a bound for shifts above a chosen threshold needs a further implication.

Use $h$ even vertices for matching. Let $`C_{U,M}=|\delta(U)\cap M|`$ on odd sets and perfect matchings. The target is $C-cJ$ with $`0\le c\le1`$. The literature's positive slack shift is $`\rho=1-c`$.

## No single nonnegative row and column map

For $`0\lt e\le\delta/2`$ and even $`h\ge114`$ there are **no** entrywise nonnegative rectangular matrices $L,R$ with

```math
                   L(D-eJ)R=C-cJ.                                   \qquad (1)
```

This includes restrictions, repeated strings, independent randomization on both sides, arbitrary positive scalings and any reordering of the reflected bits. The failure persists for $c$ tending to zero. No rank theorem is needed.

For any two rows $x,w$ and columns $y,z$, put $Z=D-eJ$. By the three-edge path $x,z,w,y$, the triangle inequality for Hamming distance, and Cauchy–Schwarz for squared distance,

```math
 Z_{xy}\le 6(Z_{xz}+Z_{wz}+Z_{wy}).
```

Indeed $`Z\le D\le 2Z`$ and the path factor before shifting is at most three. Independent averaging over the four indices preserves this inequality.

Take three disjoint blocks of 38 vertices. In each block mark its first 19 as a row cut. Matching $i$ pairs across the halves throughout block $i$. In every other block cross once, then pair internally on each side. Pair any added vertices among themselves. The target submatrix has diagonal $`18+\rho`$ and off-diagonal $`\rho`$.

Each selected row sum $`s_i`$ of $L$ and column sum $`t_j`$ of $R$ is positive by the diagonal. Normalize to probabilities. Let $Y$ be the resulting average of $Z$, so $`s_i t_jY_{ij}`$ is the target. Choose $k$ maximizing $`s_k`$ on the three indices. Call the other indices $i,j$ with $`t_i\le t_j`$. Apply the path bound at $ii$ via column $j$ and row $k$. Multiplying by $`s_i t_i`$ gives

```math
 18+\rho\le 6(s_i t_jY_{ij}+s_k t_jY_{kj}+s_k t_iY_{ki})
            =18\rho ,
```

which is impossible. The argument also applies to a positive sum of normalized averages with **common** outside row and column scalings. Independent outer scalings per summand require another argument.

## A quantitative test for positive combinations

Fix any $`0\lt c_*\le1`$. Permit a new map $P$ for each $e$ and each size. Each entry is an arbitrary polynomial of degree at most $q$ in the entries of its matrix argument, with nonnegative coefficients, including arbitrary constant terms. This includes summing positive maps, restrictions and positive contractions of tensor powers. Suppose

```math
 P(D-eJ)=C-cJ,\qquad c\ge c_*,\qquad
 \mathrm{rank}_+(P(D))\le s,\qquad d=s+\binom h2+1 .
```

The premise at $D$ is essential. A rank transfer applicable to arbitrary factors with a stated cost bound normally supplies it by feeding in the $2N$ products. For instance $b$ summands of the form $`L_i Z R_i`$ cost at most $2Nb$ there, plus the actual cost of any fixed nonnegative addend. A claim only on selected factorizations must justify this substitution.

**Claim.** If $`\beta=qe/\delta\le c_* /(4dh)`$, then

```math
        \mathrm{rank}_+\big(C-(c_*/2)J\big)\le s+2d+1.                \qquad (2)
```

Thus a transfer with subexponential $s$ in $h$ and fixed target decrease cannot persist to those shifts for large $h$. In particular this excludes such a transfer with a fixed degree budget at each size valid down to arbitrarily small shifts. Choosing coefficients after seeing $e$, even extremely large real coefficients, does not change (2).

For each monomial the ratio lower bound follows by multiplying $`D-eJ\ge(1-e/\delta)D`$ and using Bernoulli's inequality. Summing gives

```math
 (1-\beta)P(D)\le C-cJ\le P(D),\qquad
 E=P(D)-(C-cJ),\qquad 0\le E\le 2h\beta J .
```

The last estimate uses $`\beta\le1/2`$ and $`C\le hJ`$. The ordinary rank $l$ of $E$ is at most $d$, since one product per edge gives $C$. There is an explicit error allowance. For **any** matrix $E$ with $`|E_{ij}|\le\eta`$ of rank $l$, and $`\tau\ge l\eta`$,

```math
                 \mathrm{rank}_+(\tau J-E)\le2l+1.                  \qquad (3)
```

Choose $l$ columns through a maximum absolute $l$-minor. They are a basis and every coordinate of every column in it has magnitude at most one, by replacing a column in that minor. Write $E$ as the sum of the resulting $l$ products with factors bounded by $`\eta,1`$, respectively. On each use

```math
 \eta-uv=\tfrac12(\eta-u)(1+v)+\tfrac12(\eta+u)(1-v).
```

Add the leftover constant. Rank zero needs just the constant. Now $`l(2h\beta)\le c_*/2\le c-c_*/2`$. Adding (3) with $`\tau=c-c_*/2`$ to $P(D)$ gives (2). More generally, **any** nonnegative $s$-product table approximating the target with entrywise absolute error at most $`c_* /(2d)`$ would give (2), regardless of how it was obtained. This last observation covers maps with signed intermediate operations if their output at zero shift is cheap and sufficiently close.

**External comparison.** [Braun and Pokutta, v6, 5 August 2015, Theorem 2.8 and the slack on p. 9](https://arxiv.org/pdf/1403.6710v6#page=9), [Theorem 3.1](https://arxiv.org/pdf/1403.6710v6#page=11), [SODA edition](https://doi.org/10.1137/1.9781611973730.57) give exponential nonnegative rank for $`(C-J+\rho J)/2`$ at each fixed $`0\lt\rho\lt1`$ for sufficiently large even $h$. Transposition and the factor two have no cost. Use $`\rho=1-c_*/2`$ in (2). This is an external published result, used at its fixed parameter. The size threshold may depend on it. No conclusion for an arbitrary $c(h)$ tending to zero follows here.

The closedness argument alone would only give a limiting contradiction at fixed dimensions. Compare [Bocci, Carlini and Rapallo, v3, 20 July 2011, Theorem 3.1](https://arxiv.org/pdf/1010.3566v3#page=4). [Hrubeš, 2020, Observation 3.8 and Lemma 3.9](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=15) treats the limiting rank and gives a sharper term count for a sufficiently large rank-one addition. In (3) the purpose of the elementary basis choice is the explicit size of the addition.

## Does a signed decrease avoid the problem?

Suppose instead a transfer produces real matrices $`D_f`$ on the matching edge rectangles $`f\in\delta(U), f\in M`$ and zero elsewhere, and

```math
      \sum_f D_f=J+W,\qquad W\ge0,\qquad
      b=\sum_f \mathrm{rank}(D_f)+\mathrm{rank}_+(W).
```

One must still show how the grid products pay $b$. Even granting this step, the [checked support conversion](https://github.com/amcnamara/research-complexity/blob/60b6b17981fd40c7e2126f7d24a3fea628649d0e/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-shrink/review.md#one-common-scale-pays-the-full-table) only gives some positive common decrease. This is the same issue at a different point of the proof.

Here is a sufficient quantitative condition for the PSD comparison. On each rectangle assume $`D_f`$ has a real inner product representation with the product of the two maximum vector norms at most $K$, the same constant for all edges and sizes. This is a $`\gamma_2`$ bound. We may reduce the dimension to $`d_f=\mathrm{rank}(D_f)`$ without increasing either norm. Project the right vectors onto the span of the left ones. Their new span has dimension $`d_f`$ by injectivity of the list of inner products with the left vectors on that span. Project the left vectors onto the new span as well.

Take $`\theta=1/(2\max(1,K))`$. After rescaling and balancing, write $`\theta D_f=x^\top y`$ with both vector norms at most one, using zeros for a zero slot. On the rectangle $`1-x^\top y`$ has a real PSD factorization of size $`d_f+1`$ given by the trace pairing of

```math
 \begin{pmatrix}1&-x^\top\\-x&I\end{pmatrix},\qquad
 \frac12\left[
 \begin{pmatrix}1\\y\end{pmatrix}\begin{pmatrix}1&y^\top\end{pmatrix}+
 \begin{pmatrix}1-\|y\|^2&0\\0&0\end{pmatrix}\right].
```

The first form on $(t,z)$ is $`\|z-tx\|^2+t^2(1-\|x\|^2)`$. The second matrix is a sum of PSD terms. Extend by zero outside the rectangle on the corresponding side. Direct sum and append diagonal factors for $`\theta W`$. The trace table is exactly $`C-\theta J`$, at PSD cost at most $`\binom h2+b`$.

[OA126, 5 October 2026, main theorem and endpoint, source lines 12–50](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Exponential-PSD-rank-of-positively-shifted-matching-matrices-October-5-2026/build/source/sections/introduction.tex#L12-L50) states exponential real PSD rank for every fixed $`0\lt\rho\lt1`$ at sufficiently large even $h$ depending on $`\rho`$. This application at $`\rho=1-\theta`$ is conditional on that external preprint. Thus subexponential signed cost at matching would require unbounded norm products even after refactorization. **Rank accounting alone supplies no such constant.** Already the reverse construction from $C-eJ$ can take $`D_f`$ equal to its rectangle indicator divided by $e$, and $W=(C-eJ)/e$. Each slot has rank one and norm product at least $1/e$. This example illustrates the scale failure while leaving the cost of $W$ entirely open.

## Check and scope

[Shift.lean](Shift.lean) checks the scalar path estimate, the three-index contradiction after choosing the largest row, the two-product identity and the absolute error budget. Each uses only `propext`, `Classical.choice` and `Quot.sound` under the [same Lean invocation](caps.md#verification-and-comparison) with file `Shift.lean`. [shift.py](shift.py) checks the actual 114-vertex example, all 36 strict order pairs, 4,816 shifted paths, 121 scalar splits, 6,561 PSD trace pairs and 726 monomial comparisons using exact arithmetic. Run `python3 -B shift.py` here. The general basis, rank and norm arguments are by hand. Neither external proof was audited. Priority is open.

The tests allow arbitrary real coefficients. They do not bound the optimized shifted rank of this grid. A factor-dependent construction that is invalid at zero shift, an operation with sufficient sensitivity or a lower theorem uniform up to the endpoint would need separate analysis. Nothing here licenses dropping the nonnegative remainder, setting the shift to zero in an exact price, or charging a single distance map for a general lift.
