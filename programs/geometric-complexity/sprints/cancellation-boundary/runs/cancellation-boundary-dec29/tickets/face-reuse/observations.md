# How many old scores survive shared sections?

On the [same mixed display](../one-host/faces.md) as [the old face count](../one-host/old-faces.md) at `40124242ad92d2a35a4b3fbfcd0c7ecbf5dfa20e`, let a shared auxiliary system see a fixed linear image of each old answer. Allow arbitrary affine links and inequalities through that image, including a different convex test for every use. Old prices can still see **every** old coordinate. There is an exact rank test for the number of pieces on the matching control. It remains a lower bound on the mixed display after **every** common addition.

## Family and charged resource

Use $m$ a positive multiple of four, $`9m/2`$ matching rows and $`1\le r\le m`$ active third ports. Write $P$ for the mixed hull with these products restored and $`\pi`$ for their deletion to $`P_0`$. Each block has bit $`x_i`$, own-exit flag $`y_i`$ on its third row and restored product $`w_i`$. Both earlier products, every matching edge and every exit stay. For each $`\sigma\in\{1,-1\}^r`$ take the exposing score

```math
 a_\sigma=\sum_i \sigma_i(2w_i-x_i-y_i).
```

The positive slots require equality, the negative slots complementarity. Indeed the expression in parentheses is minus XOR on configurations, and all preferred values occur together. Put $`t_i=x_i`$ at positive slots and $`t_i=1-x_i`$ at negative ones. Winners have $`t_i=y_i`$. For any nonempty polytope $Q$ in the new coordinates take

```math
 A=\pi F_P(a_\sigma),\quad B=\pi F_Q(a_\sigma),\quad
 D=\pi F_{P+Q}(a_\sigma)=A+B,\quad S=P_0+\pi Q .
```

Here $F$ denotes maximization. Choose a common linear map $U$ on old space before the signs and allow $`L_\sigma`$ pieces for this query. A piece has form

```math
 K=G\cap\{s:Us\in H\},\qquad G=F_S(u).
```

The direction $u$ is arbitrary, including zero. The convex polyhedron $H$ may be projected from a lift of any size. This includes taking a section of the product of an old face with a common auxiliary polytope by equations involving $Us$ and auxiliary variables, then projecting back to $s$. The test on $Us$ may change with the signs, the old score and the piece. Repeated uses of one old score with different tests count separately. A bound on distinct prices follows if each price has just one convex admissible set per query. We require $D$ to be the convex hull of the union. Equivalently every piece lies inside $D$ and every vertex of $D$ belongs to some piece. The pieces are closed subsets of compact $S$. The result permits arbitrary real coefficients and charges no cost to finding the price, the test or a witness. Everything is exact and deterministic.

On the independent cube of the old display set every row to exit, fix all other choices and let each third row exit either to its own label or to one fixed alternative. Vary the active bits independently. All old coordinates on this family are affine in $`(x,y)`$ because both earlier flags are fixed. Singles recover all $2r$ inputs. Write $M$ for the linear part of $U$ on this affine cube and $b$ for its rank. Any further old observations used in the links count in this same joint map.

## Test and proof

For $`J\subseteq [r]`$ let $`M_J`$ be its restriction to the $`2|J|`$ input coordinates in those pairs. Define

```math
 \kappa_\sigma=\max\left\{|J|:
 \ker M_J\subseteq\{v:v_{x_i}-\sigma_i v_{y_i}=0\text{ for all }i\in J\}\right\}.
```

Equivalently the images of the $`|J|`$ normal vectors $`(1,-\sigma_i)`$ are independent modulo the span of the images of the tangent vectors $`(1,\sigma_i)`$, each vector supported on its own pair. This follows by expanding in those two bases per pair. Then

```math
 L_\sigma\ge 2^{r-\kappa_\sigma},\qquad
 \kappa_\sigma\le b,\qquad
 2(\kappa_\sigma+\kappa_{-\sigma}-r)\le b . \qquad (1)
```

Consequently with $`L=\max_\sigma L_\sigma`$ we need $`b\ge 2r-4\log_2 L`$ as well as $`b\ge r-\log_2 L`$. Recovering polynomially many pieces per query on a growing number of pairs requires observing all but logarithmically many independent cube directions. A menu of maps is covered by stacking them and charging joint rank.

Choose an old test $`\psi=\sum_i c_i(x_i-\sigma_i y_i)`$, constant on $A$. Pick the real coefficients generically **after** fixing $U$. For every $J$ failing the kernel test there exists a vector in $`\ker M_J`$ with nonzero contrast vector. Avoid the proper hyperplane annihilating that vector of contrasts, one hyperplane per bad $J$. Thus if $`\psi`$ vanishes on $`\ker M_J`$ then $J$ passes. Even integer coefficients in $`\{1,\ldots,2^r+1\}`$ suffice by counting grid points in the hyperplanes. This existential test needs no efficient search.

For each of the $`2^r`$ winning cube corners $`p_z`$ in old coordinates, indexed by the word $z$ of bits, take an actual vertex $`d_z=p_z+q_z`$ of $D$ with $`q_z\in F_B(\psi)`$. Indeed $`F_D(\psi)=A+F_B(\psi)`$. A signed singleton list on the full binary reading exposes $`p_z`$ uniquely on $A$. A small perturbation breaks all ties among distinct vertices of $`F_B(\psi)`$ while preserving this unique maximum. This gives a vertex of the face, hence of $D$. The $`d_z`$ are distinct because a direction exposing a sum vertex uniquely forces both components uniquely. The $`q_z`$ may differ.

In a piece containing a nonempty set of such vertices, let $J$ be the positions varying among their words. Every $`p_z`$ in this group maximizes $u$ on $`P_0`$ and every corresponding $`q_z`$ maximizes it on $`\pi Q`$, by additivity. The price is affine on the cube. Its slopes in both variables of every varying pair vanish, since each variable takes both values at a maximum. At the average of the chosen vertices the cube component is strictly between zero and one on these pairs. Keeping the average summand fixed, move slightly either way in **any** $`v\in\ker M_J`$. These points stay on the old face and have the same observation as the average. Convexity puts the average in the piece, so both points belong to it. But the average already maximizes $`\psi`$ on $D$. Both moves can belong to $D$ only if the derivative of $`\psi`$ vanishes. Hence $J$ passes. At most $`2^{|J|}`$ words fit.

This proves the first bound. Each passing set needs $`|J|`$ independent normal images. Intersect maximizing sets for opposite signs. Restrictions to smaller sets still pass, so the map on their intersection has kernel contained in both complementary tangent spaces. It is injective there. This proves the other two bounds. If the pieces must cover **every point** directly, taking the average over all words and a fixed $`q\in F_B(\psi)`$ gives the same argument inside any piece containing that point. All slopes vanish there. Thus $`b=2r`$ for opposite signs, independently of the number of pieces.

## Sharp controls and the effect of sharing

Use disjoint copies of $`K_{3,3}`$ missing edge $`(1,2)`$ in the [matching endpoint](../one-host/width.md#controls-on-the-inference). The four perfect matchings have diagonal readings $`(x,y,xy)`$. Project to these three and forget the last for the old display. The other edges are hidden in this control. It fits $6r$ rows with any even forced padding. On the same order $`n=11m/2`$ take $`r\le\lfloor n/6\rfloor`$. The old observation is a product of squares and the new one a product of tetrahedra.

* For $`Q=\{0\}`$ and **every fixed map** on the squares, equality holds in the first bound of (1) for each sign. Fix both variables of each pair outside a largest passing $J$ to one of the two prescribed corners by a single old signed score, using all choices outside $J$. On the remaining pairs impose $`x_i-\sigma_i y_i=(1-\sigma_i)/2`$ through $Us$. These affine equations factor through the restricted map by the kernel test, with the fixed coordinates subtracted. Each section is exactly a product of segments and fixed corners. Together they contain all winning vertices and their convex hull is the target. This construction does not supply sections for the full mixed display.
* A fixed map of positive rank $b$ always has **some** signs with $`\kappa_\sigma\le b-1`$. Choose a nonzero tangent image at every pair where the map is nonzero. Any nonempty passing set must then spend at least one dimension on tangents. The empty set obeys the bound too. For $`b=1`$ this already determines the worst case.
* For $`b\ge2`$ and $`r\ge\binom{2b-2}{2}`$ this is sharp on matching. Use one pair per edge of a complete graph on $`2b-2`$ indices. Send its two tangent choices $`(1,1)`$ and $`(1,-1)`$ to the two endpoint vectors $`(1,j,\ldots,j^{b-1})`$ for distinct indices $`0\le j\lt2b-2`$. Zero-fill spare pairs. Any at most $b$ different endpoint vectors are independent by the Vandermonde determinant. The rank is $b$. Each sign pattern chooses one endpoint per edge as tangent. Some index is chosen at least $`b-1`$ times by averaging. Pick $`b-1`$ edges there. Their normal images are distinct neighbors independent modulo the common tangent. They pass. The optimal worst number of pieces among rank $b$ maps in this range is therefore exactly $`2^{r-b+1}`$. At $`b=3`$ six blocks save two binary choices for **all** 64 signs. Reserving two whole observations per saved pair would miss this possibility. The measurement entries are half-integers of $`O(b\log b)`$ bits. At most $2b$ columns per chosen star enter inversion. Determinant expansion bounds the bit length of the resulting rational coefficients by $`O(b^2\log b)`$ before aggregating fixed offsets, which adds $`O(\log r)`$ bits. The list of old prices remains exponential in the displayed exponent.
* With the full $2r$ observations one old score, zero, works on matching for **every** new face. Use four nonnegative masses per block summing to one, with marginals equal to the two old coordinates and product output equal to the mass at $`(1,1)`$. These equations give the entire new hull. Its $4r$ inequalities are shared by all scores. The single maximizing equation for any score keeps all maximizing matchings, including every combination of ties. Each of $`15^r`$ nonempty products of local vertex subsets occurs. For local values $`a,b',c,d`$ in order $`00,01,10,11`$ use $`a+(c-a)x+(b'-a)y+(d+a-b'-c)w`$. For arbitrary weights the maximum of four local values gives the right side per block. This uses linear arithmetic count, coefficients of absolute value at most two for subset tests and $`O(B_0+\log r)`$-bit totals on $`B_0`$-bit input. Any common summand with a lift can be included by one copy of its lift and a sum equation on the new output, tying the old coordinates to the projection of the sum. This last assertion prices the representation, with the exposing value taken as given for a general summand.

The rank bound applies after any further common addition by replacing $Q$ throughout. An invertible affine reparametrization transports the old faces, the observation map and the sum with translations accounted for once. Product to XOR preserves all pullbacks as in [the dictionary](../one-host/faces.md#objectives-and-ties). An arbitrary fresh output projection that can discard the old answer need not satisfy the model. Even matching can ignore the old face altogether and project only the shared masses. Neither the number of new faces nor the former old-face count lower-bounds the size of such a lift exponentially.

## Replay

[Exact rational checks](observations.py) enumerate the matching permutations and all local tie sets, check the rank bounds on 256 small tables, and test every sign of the rank two and three examples. The proof uses only elementary linear algebra, the exposed-sum rule and the full old cube in the pinned dictionary.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-reuse
python3 -B "$d/observations.py"
```
