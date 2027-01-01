# Both sides must change support repeatedly

DUAL · [slack](../../../../../../OBLIGATIONS.md) · Author obstruction on the [direct fixed-winner simplex](../../../../MODEL.md). Keep the [supplied uncentered SWITCH body](../om-switch-local/local.md) with reversed pair slots and [regional premise](../om-check-local/review.md#exact-geometric-input-and-cost). Use the [direct sign and price checks](payment.md). Only the residual hypothesis on actual mixtures used in [the volume estimate](volume.md) is needed. Write $`r=\lfloor n/12\rfloor\ge3`$ and $`d=\binom{3r}2`$.

**Result.** Fix two labels. Restrict to masks hitting this pair, and to the zero word paired with boundary-only vertices. There is a finite grid of mixtures with a unique winning **boundary-only** vertex $`z(w)`$ at every grid point. Every nonnegative factorization at every $`\gamma\gt0`$, with row coordinates $`f_e(w)`$ and column coordinates $`g_e(z)`$ of width $b$, satisfies the following for large sizes.

* Some single segment of honest mixtures has at least $`2^{\Omega(d^2\log d)}`$ successive distinct winning intervals. If $`\log b=o(d^2\log d)`$, on this **same segment** at least $`\Omega(d^2\log d)`$ common indices $e$ each have at least $`2^{\Omega(d^2\log d)}`$ changes on **both** sides,

```math
       \mathbf1_{\{f_e(w)\gt0\}},\qquad
       \mathbf1_{\{g_e(z(w))\gt0\}} .                                \qquad (1)
```

* Across all the grid segments, at least $`\Omega(d^3\log d)`$ common indices have this many changes on both sides, allowing the segments to differ. The varying parts along these coordinates must have large **linear dimension** even after removing all variation needed merely to reproduce the numerical table. Section 4 gives the bounds.
* If all but $q$ coordinates have at least one side with at most $L$ changes on every grid segment, then

```math
               q+(d-1)\log_2(1+bL)\ \ge\ \Omega(d^3\log d).           \qquad (2)
```

For example, if all the row functions have convex zero sets, including nonnegative quasiconvex functions, $L=2$ suffices with $q=0$. Such a factorization needs width at least $`2^{\Omega(d^2\log d)}`$. In contrast, the restricted table has width at most $`\mathrm{xc}(H)`$ by ordinary support multipliers. The [full subexponential upper bound](terminal.md) at `702be900fc84a5eea8983aada04ef3fec5f1b41f` is also within the range that forces the changes. Thus the obstruction concerns the geometry of **any** small factorization. It does not exclude polynomial width with unrestricted factors.

A change is counted between consecutive samples in their order on the segment. No continuity, bounded precision, predetermined slacks or common formula for the factors is assumed. All support claims survive arbitrary changes of values preserving the zero pattern. Section 3 treats a finite additive tolerance too.

## 1. A product grid with high winner entropy

Use [the tight mask volume argument, sections 1–4](volume.md#1-from-volume-to-distinct-missing-vertices) at `700ee43c77b819e7151c358449b89f45ed569bf9`. Write $p=d-1$, $m=d-2$. The tight mask vectors span the hyperplane of the chosen absent-pair loss. Fix $p$ independent ones $`u_1,\ldots,u_p`$. Use the box of positive linear combinations

```math
               y(X)=\frac1{2p}\sum_{i=1}^p X_i u_i,\qquad 1\le X_i\le2 .
```

This is in the cone patch of that argument, with intrinsic volume at least $`(2p)^{-p}`$ since the Gram determinant is a positive integer. Normalize to the actual mixture $`w(X)=\sum_i X_i u_i/\sum_i X_i`$. Varying one coordinate with the others fixed gives a segment towards one pure mask, in its natural order. No new prices are used. Away from finitely many proper hyperplanes in the box the exposed edge has one full winner and one boundary-only winner, by [the same tight-face argument](volume.md#1-from-volume-to-distinct-missing-vertices).

Here are the volume constants to account for the smaller domain. Use $`C=32dU_0+2`$ and $`J=1+d^2\ln C`$ from the volume proof, and set

```math
 \begin{aligned}
 B&=8d(2p)^p C(4d)^d J^d,\quad
 S_h=\sum_{i=1}^h(d-i-1),\quad L_h=(C/3)^{S_h}/B,\\[0pt]
 E&=\sum_{h=1}^m S_h=m(m+1)(2m+1)/6,\\[0pt]
 \beta&=(2p)^p C 2^d B^m (3/C)^E .
 \end{aligned}
```

In the notation there, $`P_h=\prod_{i\le h}q_i`$ for the positive integer denominators of a common regional label. The [short-product boxes](volume.md#4-typical-prefixes-and-the-final-volume) at any one length have total intrinsic volume bounded by

```math
        C2^d(2d)^h (3/C)^{S_h} L_h J^{h-1}
                            \le 1/(8d(2p)^p).
```

Thus their union over lengths occupies at most one eighth of the present box. Any winning region meeting the generic remainder has all $`P_h\gt L_h`$ in its common description. The [regional determinant bound (3)](volume.md#3-the-determinant-and-the-count-cancel-once) at length $m$ uses $`Q_m=\prod_{h\le m}P_h`$. It bounds the entire region's relative volume in the box by $`\beta`$, even if only one generic point was in the remainder. Here $`\ln B=O(d\log d)`$, so

```math
                \log_2(1/\beta)=\Omega(d^3\log d).
```

Take independent uniform coordinates on a common sufficiently fine finite mesh in their respective intervals, with separate generic offsets. All grid points can avoid the finitely many proper hyperplanes. Indeed for any finite mesh each forbidden condition excludes at most a hyperplane in the offsets. Frequencies of the finitely many polyhedral regions approach their box probabilities uniformly over such offsets, since only mesh cells meeting a boundary can affect convergence. Hence the set of small regions above has total probability at least $1/2$ and each has probability at most $`2\beta`$. With $`Z=z(w(X))`$ and base-two entropy,

```math
        \mathrm H(Z)\ge \rho:=\tfrac12\log_2(1/(2\beta))
                                =\Omega(d^3\log d).                 \qquad (3)
```

The mesh can be fixed before the factorization, independently of its size and of the dilation.

## 2. A choice of sides

At each grid point and coordinate choose one bit in (1). The side chosen for each coordinate is fixed across the grid but can vary arbitrarily from coordinate to coordinate. **The resulting bit string determines $Z$.** If two strings agree and their winners differ, there is a coordinate carrying a positive contribution from the first row to the second winner, by positivity of this cross gap. If the row bit was chosen it gives a positive diagonal term at the second point. If the column bit was chosen it gives one at the first point. Both are impossible.

For a deterministic tuple $Y$ on the product grid, write $`X_{-i}`$ for the other coordinates. Independence and the entropy chain rule imply

```math
                       \mathrm H(Y)\le\sum_{i=1}^p
                                      \mathrm H(Y\mid X_{-i}).      \qquad (4)
```

Indeed expand $`\mathrm H(X)-\mathrm H(X\mid Y)`$ along the coordinates. Each summand is bounded above by $`\mathrm H(X_i)-\mathrm H(X_i\mid X_{-i},Y)`$ since extra conditioning reduces entropy. This equals $`\mathrm H(Y\mid X_{-i})`$ by independence and determinism. The proof uses only finite probabilities.

On each nonexceptional coordinate in (2) choose the side with at most $L$ changes. Their joint string has at most $`1+bL`$ values on each coordinate segment, by counting consecutive changes. Apply (4) to this string and add at most $q$ bits of entropy for the remaining coordinates. The winner is determined, proving (2) with right side $`\rho`$.

Apply (4) to $Z$ itself. Some fixed coordinate segment has conditional winner entropy at least $`\rho/p`$, with the coordinate and the other positions fixed to specify the segment. Thus it has at least $`2^{\rho/p}`$ different winners. The same vertex cannot disappear and reappear at the sample points since its normal cone is convex. On this segment let $`q_0`$ count coordinates for which both sides change more than $L$ times. By the same choice of sides on this segment,

```math
                  q_0+\log_2(1+bL)\ge \rho/p .                       \qquad (5)
```

For $`\log b=o(d^2\log d)`$ choose $`L=\lfloor2^{\rho/(4p)}\rfloor`$. Then $`\log_2(1+bL)\le\rho/(2p)`$ eventually. Thus at least $`\rho/2`$ coordinates of the whole grid, and at least $`\rho/(2p)`$ along the single segment, have the claimed two-sided changes. In (2) the qualifying side must work on all segments for that coordinate. In (5) only its behavior on the one segment matters.

## 3. Finite additive tolerance

Use the sampled rows and just the columns of their winners. Let $M$ be the largest entry of the true gap table at the chosen scale and $`\eta`$ its least positive entry. For an approximating nonnegative product of width $b$ suppose the entrywise absolute error is at most

```math
                       \epsilon=\eta^2/(32 b^2 M) .                 \qquad (6)
```

Normalize each column factor coordinate to have maximum one, with the inverse change on its row factors. A coordinate zero on all sampled columns can be set to zero on both sides. Every row coordinate is then at most $`M+\epsilon\le2M`$. Use the bits of exceeding $`\eta/(2b)`$ in the row and $`\eta/(4bM)`$ in the column. At a true zero both cannot be set, since their product would exceed $`4\epsilon`$. At a true positive entry some individual product exceeds $`\eta/(2b)`$ by summation, so both bits are set there by the upper bounds. This is exactly the property needed in section 2. It gives (2) and (5) for superlevel sets with these thresholds, including the quasiconvex row obstruction. The thresholds are fixed across the finite grid after coordinate scaling. There is no claim of a dimension-independent tolerance or of an approximation to a related optimization problem.

## 4. Dimension of the changing coordinates for exact factors

Write $F$ for the sampled matrix of row vectors and $G$ for the matrix whose rows are the chosen column vectors, one per grid point in corresponding order. Then $`S=F G^\top`$ records the sampled gaps. Use either the whole grid or the one segment, restricting both matrices accordingly. Let $`J'`$ be the coordinates changing more than $L$ times on **both** sides in the sense applicable there. Put

```math
 (R,s)=
 \begin{cases}
   (\rho,p)&\text{on the grid},\\[0pt]
   (\rho/p,1)&\text{on the segment}.
 \end{cases}
```

For either $`A=F`$ or $`A=G`$ the following holds, writing $`A_{J'}`$ for column restriction,

```math
 \mathrm{rank}(A_{J'})\ge
           \frac{R-s\log_2(1+bL)}{\log_2(b+1)} .                    \qquad (7)
```

To see this, choose the slow bits as before, and for all coordinates in $`J'`$ use the side $A$. In a row span of dimension $l$, the coordinate functionals vanishing at a point have a basis of at most $l$ such functionals. Their span determines exactly the full zero set by testing membership of each functional. Thus there are at most $`(b+1)^l`$ zero sets, coding such a basis with padding. Apply this to $`A_{J'}`$ in place of the unrestricted bit count in section 2. This proves (7).

The rank of $S$ is at most $d+1$ by the height and pair formula, and at most three on a segment by affine dependence of the pair vector on the mixture parameter. Consider the linear combinations of rows of $F$ whose products against all rows of $G$ vanish. Their projection onto $`J'`$ has dimension at least $`\mathrm{rank}(F_{J'})-\mathrm{rank}(S)`$, by extending a basis of the kernel of this evaluation on the row span. The same statement holds with $F$ and $G$ exchanged. For the possibly smaller kernels annihilating **all** opposite factors, apply the same argument with the full opposite evaluation and subtract its rank instead. On the row side this still costs at most $d+1$, or three on the segment, because every column is a linear expression in the same height and pair readings. On the column side full row evaluation costs at most $d+1$ even for columns chosen along the segment.

In particular at polynomial width (7) gives $`\Omega(d^3)`$ projected kernel dimensions on both sides on the grid and $`\Omega(d^2)`$ on the segment, including for the full evaluation ranks just described. These are unavoidable dependencies in the given factorization. They do not require a change to the representation or dictate how its free kernel corrections are chosen.

## Verification

[Oscillation.lean](Oscillation.lean) checks the mixed-bit collision, diagonal and cross bounds, the large-contribution implication, summation of the entropy inequalities and the final two-sided scalar estimate. All six declarations passed at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. [Exact controls](oscillation.py) use three actual tight masks at $r=3$ and a small tangent-plane control body on their private pairs. They check all binary events on the two-by-two-by-two grid and 131,580 mixed keys on three grid sizes, both exactly and with a diagonal perturbation of size (6). The entropy comparisons use integer products of empirical counts. These tests do not instantiate the supplied comparison graph. Its [intermediate premise](../om-switch-local/checks.md#what-the-external-input-supplies) is external. The box argument, entropy identity, assembly and dimension counts are hand proofs.

For the elementary conditioning and chain rule used here compare [Madiman and Tetali, Lemma IV](https://arxiv.org/pdf/0901.0044#page=4). Program and history comparisons covered support intervals and oscillatory factors, with a stale history warning. Academic searches included entropy inequalities, the citation and reference records for arXiv `0901.0044` and DOI `10.1109/TIT.2010.2046253`, with partial S2AG CS coverage through 10 November 2026, arXiv through 29 December and Crossref links through July. The [earlier volume comparison](volume.md#verification-and-limits) concerns the number of cells. The additional claims here concern where support changes must occur and their cost on both sides. Priority and independent review remain open. No width lower bound for a redesigned body or a superpolynomial unrestricted width for this one follows.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers
python3 -B "$d/oscillation.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Oscillation.lean")
node graph/github_math.cjs "$d/oscillation.md"
```
