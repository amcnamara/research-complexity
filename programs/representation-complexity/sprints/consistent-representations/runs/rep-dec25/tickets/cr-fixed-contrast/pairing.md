# Exact squares without dividing by a multiplier

COINS · `rep-dec25/cr-fixed-contrast` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate partial result

**Claim.** For arbitrary full binary trees with positive internal tables, root included, of within-table ratio at most $`1+2^{-32}`$, arbitrary nonnegative Boolean leaves, and bond at most $r$, there are compatible real squares giving the contraction **exactly**, with total expanded edge cost

```math
(1+r)^{O(1)}2^{O(\log^2(n+1))}. \qquad (15)
```

The tree may be redesigned. The vector is common to all cuts. For polynomial bond the general cost here is quasipolynomial. The remaining question is whether a polynomial bound suffices. No unambiguous evaluation is needed. The price paid in this argument is the simultaneous use of logarithmically many truncated powers.

We use the [marked coefficient certificate](local.md#statement) at `65630dd3303d7a1e816749b7dd9074c1f91bdf34` and the [fractional truncations](power.md#truncate-by-component-degree) at `c72031b957f1e9ae924bcd2bf02c2dac1724f527`. Here is the idea. Construct two vectors of functions like a square root and its reciprocal. Require their *inner product* to equal one. Their individual entries need no exact division. This permits an exact quadratic expression for the source in which **all matrix corrections have total exponent zero**. The previous certificate then applies to each scalar correction.

## Truncation with complex exponents

The case $`n=1`$ uses the singleton square root. Otherwise use $`P=LZ`$, $G$, $`m=n-1`$ and $`Z(y,x)`$ as in [the normalization](power.md#normalize-and-introduce-marks), with $`\delta=2^{-32}`$. Put $`K=\lceil\log_2(n+1)\rceil`$. For complex $`|p|\le1`$ define $`A_p`$ by retaining terms in $`Z(y,x)^p`$ in which every connected component has degree below $K$. We suppress $x$ and the substitution $`y=\delta\mathbf1`$ when appropriate. The coefficient bound (8) there persists. Indeed $`|\log g_v|\le-\ln(1-1/4)`$ by the series for the logarithm, so the modulus of each $`\exp(p\log g_v)`$ is at most $`4/3`$. Every coefficient of mark degree $j$ is a polynomial in $p$ of degree at most $j$ by expanding the exponential of $`p\log Z`$ with zero constant in $`\log Z`$. The constant coefficient of $`A_p`$ in the marks is one. A nonempty connected coefficient vanishes at $`p=0`$, so dividing by $p$ and using the maximum modulus bound on the unit circle gives

```math
\left|[y^d]A_p\right|\le |p|32^{|d|}
\quad\text{for connected nonempty support}. \qquad (16)
```

The exact $Z$ obeys the same connected bound with $`p=1`$. Both kinds factor over components. The marked edge ranks of $`A_p`$ are $`2^{O(K)}`$ as before, now over the complex numbers. Both parts of a complex tensor of rank $s$ on a cut have real rank at most $2s$ there by expanding the two parts of a separated sum.

Consider any product of such factors with $`\sum |p|\le16`$ and $`\sum p=0`$. The argument for [zero total exponent](power.md#zero-sum-of-exponents) gives vanishing unless each component of a nonconstant coefficient has degree at least $K$. We need a bound allowing many factors. For fixed marks of total degree $j$ split a contributing term into single connected components colored by their factor. To list these, choose the first remaining marked site in a fixed order, choose one of the components covering it and subtract its marks. Iterate. Every term has such a description, retaining its choice of factors even if several factors are equal. Given a component degree $b$, there are at most $`10^{b-1}`$ connected mark choices anchored there by [the walk count](local.md#separate-coefficients-from-evaluation). The observed strings are already fixed. Summing the coefficient bounds over colors costs at most $`16\cdot32^b`$ by (16). Dropping incompatibilities gives an upper bound. Summing over ordered compositions of $j$ yields

```math
32^j\sum_{\ell=1}^j\binom{j-1}{\ell-1}16^\ell 10^{j-\ell}
=32^j\cdot16\cdot26^{j-1}\le 2^{10j}. \qquad (17)
```

In particular the number of factors does not appear in this coefficient estimate. Dependence on that number remains in the edge ranks.

## A positive finite average with prescribed splits

Take $`h=128K`$. Use the list of $4h$ complex constants $`c_\ell`$ consisting of

```math
2^{-j-1},\quad -2^{-j-1},\quad \mathrm i2^{-j-1},\quad
-\mathrm i2^{-j-1},\qquad 1\le j\le h.
```

Their sum is zero, their absolute sum is below two, and their largest modulus is $`1/4`$. The polynomial

```math
F(z)=\prod_\ell A_{z c_\ell}
```

has degree at most $`D=4hnK`$ in $z$ since the total degree of each truncation is at most $`m(K-1)`$. Also $`F(0)=1`$. We will find $`Q=2D+1`$ nodes $`z_j`$ and positive weights $`w_j\le 2/Q`$ such that

```math
\sum_j w_j F(z_j)=1,\qquad
|z_j|\le2,\qquad
\sum_{\ell\in S_j} z_j c_\ell=1/2 \qquad (18)
```

for some subcollection $`S_j`$ at **each** node. The weights and subcollections are independent of the input and all tensors.

For the $Q$-th roots of unity $`\zeta_j`$, approximate $`1/(2\zeta_j)`$ by a subset sum $`s_j`$ of the $`c_\ell`$, rounding the real and imaginary magnitudes down on the dyadic grid with maximum $`1/2-2^{-h-1}`$. The error is at most $`2^{-h}`$ including endpoints. Set $`z_j=1/(2s_j)`$. Then $`|z_j-\zeta_j|\le4\cdot2^{-h}=\varepsilon`$, and the desired split holds exactly.

For completeness take the square moment matrix with rows $`0,\pm1,\ldots,\pm D`$. Its entries in column $j$ are one and the powers $`z_j^k,\overline{z_j}^k`$ respectively for $`1\le k\le D`$. At the ideal roots the inverse is the conjugate transpose divided by $Q$, of maximum absolute row sum one. Each perturbed entry differs by at most $`D\varepsilon(1+\varepsilon)^D\le2D\varepsilon`$ by telescoping. The maximum absolute row sum of the perturbation is at most $`2QD\varepsilon\lt1/4`$, using $`D=512nK^2`$, $`n\lt2^K`$ and $`K\ge2`$. Multiplying by the ideal inverse and summing the geometric series shows that the solution for moments $`(1,0,\ldots,0)`$ differs from the uniform vector in maximum norm by at most $`1/(3Q)`$. It is real by conjugation and uniqueness. This proves (18) for every polynomial of degree at most $D$ with constant one. The use of conjugate rows permits the nearby nodes to leave the unit circle.

## An exact real pairing

At node $j$ form $`U_j`$ from the product of factors in $`S_j`$ and $`V_j`$ from the complement. These products have exponents summing to $`1/2`$ and $`-1/2`$ respectively. Let the real vectors $`a,b`$ of dimension $`J=2Q`$ have successive pairs

```math
a_{[j]}=\sqrt{w_j}(\Re U_j,\Im U_j),\qquad
b_{[j]}=\sqrt{w_j}(\Re V_j,-\Im V_j).
```

Thus $`a^\top b=1`$ by (18), even as a polynomial identity in the marks. At zero marks the vectors agree and have squared norm one. Write

```math
R_{ij}=(Z+\lVert a\rVert^2)b_i b_j-b_i a_j-a_i b_j .
```

The constant coefficient is zero. Direct expansion gives

```math
\begin{aligned}
a^\top(I+R)a &= \lVert a\rVert^2+
 (Z+\lVert a\rVert^2)(a^\top b)^2-2\lVert a\rVert^2(a^\top b)=Z,\\[0pt]
4J Z &= \sum_{i,j}
\left[(1+J R_{ij})(a_i+a_j)^2+(1-J R_{ij})(a_i-a_j)^2\right].
\end{aligned} \qquad (19)
```

The sum runs over ordered pairs, including the diagonal.

Every $`J R_{ij}`$ is a linear combination of balanced products in (17). Indeed taking a real or imaginary part uses the product and its coefficient conjugate, with absolute scalar sum one before the factor $`\sqrt{w_j}`$. Conjugating preserves the real total exponent of each group. Each group has absolute exponent sum at most four by (18) and the list of constants. At most four groups occur per product, or the exact $Z$ and two groups. In the expansion of $`\lVert a\rVert^2`$ the total absolute scalar sum is at most $`2\sum w_j=2`$. The two outside entries contribute at most $`2/Q`$ together. Therefore the absolute scalar sum for $`J R_{ij}`$ is at most $`J(2/Q)(1+2+1+1)=20`$. Each nonzero coefficient of degree $`j'\gt0`$ after substitution has magnitude at most

```math
20\cdot 2^{10j'}\delta^{j'}\le 2^{-12j'}.
```

The marks retain the component threshold. All coefficient tensors are real after combination. The [marked coefficient certificate](local.md#statement) therefore gives exact lists for both signs $`1\pm J R_{ij}`$. In (19) multiply each amplitude by $`(a_i\pm a_j)\sqrt{L/(4J)}`$ with the corresponding sign. This proves pointwise equality including the zero slices without division by any input-dependent quantity.

## Edge budget

Multiplying the factors as marked tensors uses local convolution of marks, with the same observed string on positive parts, as in [the original product bound](power.md#zero-sum-of-exponents). A group has at most $4h$ factors. Its edge ranks on $G$ are at most $`2^{O(hK)}`$ by tensor products, and its mark cap at a single vertex is at most $4hK$. Each summand of a correction uses at most four groups and one copy of $Z$ at most, with $`O(J)`$ summands overall up to a constant from real parts. Thus a bound on the ranks for each correction is

```math
O(J)(1+r)\, 2^{O(hK)} . \qquad (20)
```

The mark cap is at most $`16hK+1`$. The certificate construction uses a common hierarchy on $G$ with bounded exterior edge count and polynomial edge and slot costs in its parameters. The entries of $a$ have the same rank bound before conversion to the hierarchy. To multiply amplitudes with overlapping scopes on this tree one can multiply their rank factorizations at each cut and reconstruct in column bases on the tree. The rank bound multiplies only a constant number of times per final amplitude. After restoring $`\sqrt L`$, which has rank one, and summing over the $`2J^2`$ choices of pair and sign, the [quadratic cost per self-product and a final link per scalar](../cr-scope/scope.md#edges-and-sharing) preserve (15). This is an existence argument in the real scalar model. It gives no efficiency bound for computing bases or specifying weights in bits.

The first unresolved rank estimate is (20). The coefficient cost (17) is uniform, but a factor may carry its own connected pattern across the same edge as every other factor. In particular (15) is polynomial if the marked tensors of **both subproducts at the selected nodes** have polynomial ranks on the original cuts. One may check them jointly or individually since the number of nodes is polynomial and the conversion hierarchy is fixed. A rank bound on the combined polynomial $F$ alone need not supply such estimates.

## Verification and comparison

The [fractional approximation](power.md) gave an exact list with a multiplier. The weighted split (18) and pairing (19) remove the multiplier with the extra rank cost in (20). This uses the fixed-tensor conversion credited in [the simulation comparison](../cr-attribution/simulation.md), including the requirement for one vector before examining ranks. A related quadrature setting is [Austin and Trefethen, `1](https://arxiv.org/pdf/1612.04018#page=1) on perturbed trigonometric nodes. Our elementary finite matrix estimate also allows radial perturbations chosen to force the exact split. The cluster precedent and power references are in [the power comparison](power.md#what-changed). No priority claim is made.

[Pairing.lean](Pairing.lean) proves the correction identity assuming the unit pairing, the per-entry polarization and the full ordered pair sum in (19). The three axiom reports give `propext`, `Classical.choice` and `Quot.sound` at trust zero. [pairing.py](pairing.py) checks an exact small instance with eight signed constants, 24 nodes counting multiplicities, a single active site $`Z=1+\delta`$ and its degree-one truncations $`A_p=1+\delta p`$. Three rational weighted orbits give the moments through degree eight. For $`\delta=1/16`$ and $`2^{-32}`$ it checks the splits, the unit pairing and the correction for all 48 real coordinates, carrying radical weights symbolically. The first contrast is only a stress test. General quadrature existence, coefficient bounds, the two imported lemmas and the rank and edge analysis remain hand proofs pending review. Replay with [the same Lean setup](local.md#scope-and-replay).

```sh
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-fixed-contrast
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Pairing.lean")
python3 -B -Werror "$ticket/pairing.py"
node graph/github_math.cjs "$ticket/pairing.md"
```
