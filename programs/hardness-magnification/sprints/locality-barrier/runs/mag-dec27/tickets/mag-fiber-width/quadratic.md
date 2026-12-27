# Real affine spans and joint tests of two outputs

**Density · candidate hand proof.** Fix a seed obeying the [averaged guarantee](paths.md) with no false acceptance and conditional rejection $`\alpha\le m^{-3}`$ on uniform distinct lists. Take $`m=2^w`$, $`Q=m^2`$ and at most $`K=2^{w^4}`$ correctly accepted images. The arguments below allow each representative to have affine depth $`r=m^{o(1)}`$. The representative vector $Y$ contains one bit per nonaffine function modulo complement. Its length is $W$. Treat the affine outputs by a common prefix and measure distances using only the representatives, with no duplicated coordinates.

Suppose $`W\le m^{2-\varepsilon}`$ for fixed $`0\lt\varepsilon\lt1`$. Write $A$ for the correctly accepted lists, $D$ for the distinct lists and $`D^{(1)}`$ for those with exactly one colliding pair. Even after a common adaptive affine prefix of depth $`m^{1-\zeta}`$ for fixed $`\zeta\gt0`$, with $`C(x)`$ its cell at $x$, we obtain

```math
\boxed{\quad
\mathop{\rm dist}_2\big(Y(x),\mathop{\rm aff}_{\mathbb R} Y(A\cap C(x))\big)
=o(1)\quad\text{in probability for uniform }x\in D^{(1)}.
\quad} \qquad (32)
```

Take distance to the empty set as infinite. The distance tends to zero even against a threshold $`m^{-o(1)}`$. This uses the real affine span and the unscaled Euclidean norm. The [binary span conclusions](hull.md) concern exact membership in a different space.

A second consequence is a width bound for **joint rejection tests**. On each prefix cell let a family of tests forbid specified values on one or two representatives, with at most $L$ tests involving any one representative. Suppose the tests are all silent on successes and at least one fires on every collision. Then

```math
\boxed{\quad
W\ge m^{2-o(1)}\text{ if }L\le m^{1+o(1)},
\qquad W\ge m^{3/2-o(1)}\text{ for unrestricted }L.
\quad} \qquad (33)
```

Repeated tests can be omitted. This covers a conjunction of clauses of length at most two, including an arbitrary graph of forbidden co-occurrences of hits. It does not impose a separate bound on the number of active bits in the input. With $`L=m`$ the number of tests can be of order $`Wm`$. Applying (7) to that many tests separately would lose a power of $m$.

## Expose frequent outcomes once

Include in the prefix the affine outputs, which have rank at most $`w^4+2`$. On each reached affine cell, if any representative takes each of its values with probability at least $`\tau=m^{-1+\varepsilon/4}`$ on the uniform law of that entire cell, expose its full path. Repeat until none exists, stopping unsuccessfully if the number of exposures reaches

```math
k=\left\lceil(\ln K+10w)/\tau\right\rceil.
```

These choices are deterministic on the current cell, as in [the proof of (12)](dense.md). The probability of reaching the limit and matching any specified accepted image is at most $`(1-\tau)^k`$. Under the unconditional uniform list law $U$, the unsuccessful stops therefore have distinct mass at most $`e^{-10w}+\alpha`$. The whole prefix has depth $`h\le m^{1-\zeta}+w^4+2+kr=m^{1-\Omega(1)}`$. By [the prefix case of (28)](variation.md) the unsuccessful stops have probability $`o(1)`$ also on uniform single collisions. That case uses no observed suffix bits.

On each successful stop choose a center consisting of the majority value per representative. Write $`z_i`$ for disagreement with this center. The coordinate changes preserve Euclidean distance and the binary cube. Refine by the [short row deletions before (19)](moments.md) and fix the removed positions. In detail use $`J=10w`$, $`b_0=2J+2`$ and remove rows of residual support at most $`B=(2r+1)b_0`$ by fixing their support words. This costs at most $`Bh=o(m)`$ fixed words. Use the [nested closures](thinning.md) with at most two further paths. The center is chosen **before** this refinement.

Write $C'$ for a refined cell with distinct fixed labels, $u$ for uniform on it and $`I`$ for its remaining positions. As in (19)–(20), let $`\nu`$ first choose a pair $e$ uniformly in $I$, then draw from $u$ conditioned on equality there, retaining only lists with exactly this collision, without renormalization. Write

```math
p_T=\mathbb E_u[\mathbf1_D\prod_{i\in T}z_i],\quad
\rho=(1-(m-1)/Q)^{-1},\qquad
\eta=8\cdot 2^{-J},\qquad
\Delta=\binom B2/\binom{|I|}2=m^{-2+o(1)} .
```

Use subscripts $i$ and $ij$ for singleton and pair sets. Uniformly averaging with weights $`U(C')`$ over the retained cells gives

```math
\sum_{C'}U(C')\sum_i p_i\le W\tau .
```

Indeed each disagreement before refinement had probability below $`\tau`$. Conditioning on the fixed labels can increase it on particular cells.

## Charge one coordinate at a time

On the planted space only, reset $`z_i`$ to zero when $e$ is internal to the closure of the path of $i$. Call the new bit $`z'_i`$. This is a proof device. No observer needs to know $e$. The mass of changing any bit is at most $`W\Delta`$ by the partition argument for (20) starting from the empty collection. Put $`q_T=\nu[\prod_{i\in T}z'_i]`$. Then for an absolute $c$,

```math
\begin{aligned}
|q_\varnothing-\rho p_\varnothing| &\le \eta,\\[0pt]
|q_i-\rho p_i| &\le c(\eta+\Delta)p_i,\\[0pt]
|q_{ij}-\rho p_{ij}| &\le c(\eta+\Delta)\min(p_i,p_j)\space
\quad (i\ne j).
\end{aligned}\qquad (34)
```

In fact for a set $T$ of one or two paths the external contribution is between $`(\rho-\eta)(1-\Delta)p_T`$ and $`(\rho+\eta)p_T`$ by (19). All those contributions survive by nesting. For a singleton this accounts for the entire term. For a pair the remaining contribution requires two active, individually external paths whose joint closure is internal. Starting with $i$ in (20) bounds this by $`2\Delta p_i`$. Starting with $j$ bounds it by $`2\Delta p_j`$. For the empty set every pair is external. This proves (34). Discarding the entire list whenever one of its many paths is internal could lose the relative estimates for other coordinates.

## A quadratic comparison

On each retained cell take a polynomial on the bits, with real coefficients that may depend on the cell,

```math
H(z)=a+\sum_i b_i z_i+\sum_{i\lt j}c_{ij}z_i z_j,\qquad
|a|\le W L,\qquad
\max_i\left(|b_i|+\sum_{j\ne i}|c_{ij}|\right)\le L
```

where the pair coefficients are read symmetrically. Suppose $`H\ge0`$ on the entire binary cube and $`H=0`$ on successful inputs in this cell. We may take $`W,L\ge1`$ since a purely affine map is already excluded by (12). From (34), summing over cells,

```math
\sum_{C'} U(C')\,\nu[H(z')]
\ \le\ O\left(W L(\alpha+\eta+(\eta+\Delta)\tau)\right).
\qquad (35)
```

Use the maximum $`\Delta`$ across cells. The constant term costs just $`W L\eta`$. The remaining difference is bounded per cell by $`O((\eta+\Delta)L\sum_i p_i)`$. On distinct inputs the polynomial is at most $`2W L`$ and can contribute only on errors.

The [global weighting argument](variation.md) discards $`o(1)`$ of the planted mass for pairs outside the remaining positions. If fixed labels have a repetition and the pair is inside, the required unique collision is impossible. On all remaining cells the exact weight for the planted integral before normalization is $`U(C')\binom{|I|}2/\binom m2\le U(C')`$. Thus a nonnegative integral can use (35) directly, even when $H$ is large. The total retained planting probability before discards is bounded below by $`1/2`$. Unsuccessful stops, the reset event and cells without any success have vanishing mass. For the last assertion, $`p_\varnothing`$ on such cells consists only of distinct errors, and (34) for the empty set applies. Consequently a right side of order $`m^{-\Omega(1)}`$ in (35) precludes $`H(z)\ge m^{-o(1)}`$ with nonvanishing probability on uniform unique collisions.

## Apply the comparison

For (32) on cells containing a success, choose one successful disagreement vector $v$. Let $P$ be the orthogonal projection perpendicular to the span of all differences between such vectors. Take $`H(z)=\|P(z-v)\|_2^2`$. Each row of $P$ has Euclidean norm at most one, hence absolute row sum at most $`\sqrt W`$. Its diagonal entries are at most one in magnitude. The constant term is at most $W$, each linear coefficient after multilinearization is bounded by $`1+2\sqrt W`$, and pair coefficients are $`2P_{ij}`$. Use $`L=5\sqrt W`$, setting $H$ to zero on empty cells. Then (35) is at most

```math
O(W^{3/2})\,m^{-3+\varepsilon/4+o(1)}\le m^{-5\varepsilon/4+o(1)} .
```

Distances on the original prefix cells can only be smaller because they include the refined successes. This proves (32).

For (33) take $H$ to be the sum of the forbidden pattern indicators after changing coordinates to the chosen center. It is nonnegative everywhere and vanishes on all successes. The row bound holds with $`2L`$ in place of $L$ since a pattern contributes at most one linear and one interaction coefficient per incident coordinate. The constant bound follows from the number of tests. At $`L\le m^{1+o(1)}`$, (35) is at most $`m^{-3\varepsilon/4+o(1)}`$, which contradicts rejection of every single collision. More generally, whenever $`W\le m^{2-\varepsilon}`$ we need $`W L\ge m^{3-o(1)}`$. Otherwise take a subsequence with $`W L\le m^{3-\delta}`$ for fixed $`\delta\gt0`$ and use $`\min(\varepsilon,\delta)`$ in the prefix. For arbitrary incidence, there are at most four different forbidden patterns per pair and two per singleton. If $`W\le m^{3/2-\gamma}`$ with fixed $`0\lt\gamma\lt1/2`$, use $`\varepsilon=\gamma`$ in the prefix and $`L=O(W)`$. The bound is then at most $`m^{-7\gamma/4+o(1)}`$, again a contradiction.

These results limit the geometry and the joint checks of a narrow encoder. An arbitrary decoder can separate a point from the successful images even when the point is inside their real affine span. The exact quadratic MCSP decision is not assumed to have the test structure in (33).
