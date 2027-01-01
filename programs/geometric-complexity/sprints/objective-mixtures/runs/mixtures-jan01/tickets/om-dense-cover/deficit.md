# Counting fixed pairs removes the size logarithm

DENSE · [faces](../../../../../../OBLIGATIONS.md) · author improvement in [the direct edge model](order.md#1-prices-and-contacts). This strengthens [the two-copy obstruction](pairs.md) at `837ab83049e5d9c00260c6a29155999b75112e38` and [the direction-space estimate](../om-dense-triples/spaces.md) at `453ad2b8d287b9a6cea62667c75ff877b255fb41`.

**Two copies.** At a matching law on $`N=4m`$ labels as in [the two-copy test](pairs.md), let $`d=1+\dim F`$ for the winning face $F$. With exactly two copies of each sign there are at least

```math
            4\left(\binom m3 - 9m^2\sqrt d\right)                     \qquad (1)
```

patterns at a common vertex. In particular $`d=o(N^2)`$ suffices for a fraction tending to one of all patterns. At small $d$ the earlier estimate can be more useful when a **whole subset of bits** is wanted. Here we count triangles.

**Any number of copies.** Put $`p=\binom N2`$. Suppose $`M\ge1`$ linear spaces each of codimension at least $h$ in the physical pair space cover the edge directions of $R$. Then

```math
                    h=O\left(N H(R)^{1/3}\ln(2M)\right).             \qquad (2)
```

In particular one space of fixed fractional codimension containing every edge direction forces $`H(R)=\Omega(N^3)`$. At the requested contact bound the affine dimension must be at least $`p-O(N^{5/3}\log^{1/3}N)`$. The earlier estimate here had an additional factor of $`\log N`$ in the deficit. No lift or interpolation hypothesis is used. In particular (1)–(2) do not rely on the [corrected packing argument](packing-correction.md).

## 1. Pay only for active column pairs

Take any space $V$ of symmetric matrices on $`2m`$ indices with $`\dim V\le d`$ and $`d\ge1`$. Pair the indices into $m$ new bits and impose equality of the two **entire rows** in each pair up to a sign chosen for that pair.

Take $`r=\lceil\sqrt d\rceil`$. As in [the large-row step](pairs.md#2-spending-dimension-on-the-largest-rows-first), while any unpaired row has image of dimension above $r$, pair it with any other unpaired index and choose a sign dropping dimension by at least $`r/2`$. This follows by adding the two candidate difference maps. Keep these equations. There are at most $`2d/r`$ early pairs.

Fix **any** pairing of the remaining indices. Use independent fair signs on these later pairs. For each remaining row take its space of possible values on the remaining columns just after the early equations. Its dimension is at most $r$. Impose just the signed column equations on this one row, one pair at a time. Immediately before a sign is exposed, call its pair active if the current space is nonzero on at least one of the two coordinates. At an active pair one of the two signs must impose a nonzero equation. Otherwise both coordinates would vanish identically. Hence the conditional expected dimension drop is at least half the activity indicator.

The sum of the actual drops is at most $r$. Every pair on which the final space is nonzero was active at its own exposure. Thus the expected number of such pairs is at most $`2r`$ for the row. By symmetry every matrix satisfying all row equations also satisfies these column equations. Summing over at most $`2m`$ rows gives a choice of the signs with at most $`4mr`$ incidences of a row and a column pair on which **any** final matrix can be nonzero. No independence between rows is required.

Discard triangles of new bits meeting an early pair. Also discard triangles containing two later bits between which any surviving matrix can be nonzero. Every such unordered pair of later bits contributes an incidence just counted. Thus the number of discarded triangles is at most
```math
           (2d/r)\binom m2+4mr\cdot m\le9m^2\sqrt d .                \qquad (3)
```

Every retained triangle has all its off-diagonal interactions fixed. The diagonal can still change.

## 2. Getting actual laws, including a moving scalar

For (1) use $V$ from [the two-copy proof](pairs.md#2-spending-dimension-on-the-largest-rows-first), the span of projected face differences on the original positive representatives with one extra scalar line. Identify the original bits according to section 1 and perturb into a generic law on the new tight list arbitrarily close to the starting law. Its winning face lies in $F$. The [opposite-copy formula](erasure.md#3-a-small-space-of-invisible-changes) sends every difference of its winners to a matrix of $V$ satisfying the signed row equations. More explicitly, on distinct physical labels
```math
           E_{ij}=s_i s_j T_{ab}-g/2,\qquad T_{aa}=-3g/2 ,
```
where $`s_i,s_j`$ are their signs on the new bits $a,b$. On the original positive representatives add $`g/2`$ off the diagonal and use $`-3g/2`$ on the diagonal. The resulting matrix has the chosen signed row relations.

All evaluations on all signed patterns of retained triangles are therefore the same scalar $`-3g/2`$ for a fixed difference $E$. If there is any such triangle, take one vertex of the new winning face maximizing one representative pattern. It maximizes every retained pattern on that face. The [four-atom changes](pairs.md#3-actual-four-atom-contacts) then work simultaneously at one sufficiently small positive scale, by the strict deficits outside the new face. This proves (1). In particular the grouped-lift obstruction in [equation (3) there](pairs.md#4-an-application-to-lifts-with-shared-parameters) now applies at any right hand side $`o(N^2)`$.

The same reasoning works when the initial $`2m`$ bits already have multiple copies of both signs. Suppose $V$ contains the matrices $T$ describing differences of winners at a generic full tight law for this initial grouping. On further identification of the bits in signed pairs, all earlier tight atoms stay tight. The new differences lie in the earlier face and vanish on the entire new tight list. Their original matrices satisfy the new signed row equalities, including on the diagonal by the displayed formula. Thus (3) gives the same conclusion with $`d\ge\max\{1,\dim V\}`$. For the four-atom changes one can use any physical opposite mate for each of two labels on distinct bits.

## 3. A partial rank estimate in place of exact annihilation

Use $`b=2m`$ initial bits, $`m\ge512`$, and
```math
         L=\lceil2b\ln(2^{30}M)\rceil,\qquad h\ge 4NL+1 .             \qquad (4)
```

Reserve the last $`2b`$ labels, one for each sign of each bit. For every earlier label pick $`X_i`$ independently uniformly from the $`2b`$ signed coordinate vectors in $`\mathbb R^b`$. Use this signed placement and the reserved representatives.

For one listed space take its annihilating equations with coefficient sum zero, losing at most one dimension. This removes the scalar shift from the off-diagonal formula for $E$. Keep equations supported entirely on the earlier labels, losing at most $`2bN`$ more dimensions. At least $`2NL`$ independent equations remain. The size assumption is consistent with the reserve whenever (4) can hold, since $`h\le p`$. Put the equations in echelon form with distinct last pivots on pairs $`(i,j)`$, $`i\gt j`$, ordered lexicographically. There are at least $L$ first indices with at least $L$ pivots each, since otherwise the total is strictly below $`2NL`$.

Keep $L$ such rows and $L$ pivots per row. For one selected $i$ these equations on $T$ have the form
```math
           X_i^\top T Y_j+C_j(T)=0,\qquad
           Y_j=X_j+\sum_{l\lt j}c_{jl}X_l .
```
The term $`C_j`$ uses only labels before $i$. For this row let $u$ be the codimension of the span of the $`Y_j`$. Exposing them in pivot order, at current codimension $v$ at least $v$ coordinate vectors are outside the span. At least one of the two signs of each such vector stays outside after adding the already known shift. Thus
```math
                         \mathbb E u\le b e^{-L/(2b)}.               \qquad (5)
```

Just before revealing $`X_i`$ let $K$ be the space of symmetric forms $T$ surviving the earlier selected rows. Allow arbitrary diagonal for this upper estimate. Conditional on all earlier labels, the expected rank imposed on $K$ by this row is at least

```math
                       \frac{\dim K-bu}{2b}.                        \qquad (6)
```

Indeed subtract the maps for opposite choices of the same coordinate at $i$. The rank of this difference is the rank of that row of $T$ tested on the span of the $`Y_j`$. Adding the two ranks can only give more. All $b$ row tests together determine the restriction of $T$ to that span. Their joint kernel has dimension at most $`bu`$, since a linear map zero on that span is specified by at most $u$ columns in a suitable basis. This proves (6) even when the right side is negative.

Write $`a_s`$ for the expected remaining dimension after $s$ selected rows and $`\rho=1-1/(2b)`$. Equations (5)–(6) imply
```math
           a_s\le \rho a_{s-1} + \tfrac12 b e^{-L/(2b)},\qquad
           a_L\le 2b^2 e^{-L/(2b)} .                                \qquad (7)
```
Use $`a_0\le b^2`$, $`\rho^L\le e^{-L/(2b)}`$ and the geometric sum at most $`2b`$. The estimate (5) is **unconditional**. We take expectations after applying (6) for each history. No independence of $K$ from the given span, or simultaneous exact spanning event, is needed.

## 4. Sum the residual spaces before the final pairing

For each listed space take its residual space of forms after these $L$ rows. The equations and pivot choices are made before assigning the labels. The expected sum of the $M$ remaining dimensions is at most
```math
             2M b^2 e^{-L/(2b)}\le 2^{-27}m^2 .
```
Fix one placement achieving this bound. Take $V$ to be the sum of these residual spaces. At a generic positive law on all initial tight triples, every edge direction of the winning face belongs to some listed space and vanishes identically on the tight list. Its associated form belongs to the corresponding residual space. The form is linear in the difference, by using the reserved representatives and any fixed opposite entry for $g$. Edges span face differences, so $V$ contains all the required forms.

Now $`d=\max\{1,\dim V\}\le(m/256)^2`$. Section 2 gives at least
```math
                 4\left(\binom m3-9m^3/256\right)\ge m^3/4
```
common patterns under (4). For the last inequality use $`m\ge512`$. Taking the least integer $`m\ge512`$ with $`m^3/4\gt H(R)`$ contradicts (4) whenever it applies. This proves (2), since $`H(R)\ge1`$ for $`N\ge3`$.

A fixed fractional dimension deficit in a single space therefore has a cubic cost in actual contacts even when the projected body has arbitrarily many distinct directions. For covers of general size the dependence on $`\ln(2M)`$ remains. The test does not turn the affine dimension into a superquadratic lift bound and leaves arbitrary high-dimensional redesign open.
