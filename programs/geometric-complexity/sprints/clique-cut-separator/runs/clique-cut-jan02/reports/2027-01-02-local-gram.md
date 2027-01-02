# Small rectangular tests for an exact positive decrease

**Supervisor calculation · [slack](../../../../../OBLIGATIONS.md) · candidate.** On the [signed grid](../../../MODEL.md) keep one common list of nonnegative products. Its errors may be almost as large as the desired shift on individual entries. Require a Euclidean norm bound on small completely observed rectangles. Each rectangle can use its own vectors. This condition suffices to restore an exact positive shift at nearly linear extra cost in the rank for polynomially small slack. Conversely every exact list meets it. The short complementary parity lists fail this condition even with **arbitrarily small** positive slack.

I use the physical folded distances in [threshold.md](../tickets/cc-reflect-suffix/threshold.md) at `bf0f05490ae032a6f00f10d51cdaa1f6bcc378cf`. The rule below is separate from the review of additive entry errors. Its application with omissions uses the copy and counting arguments there and in [interior.md](../tickets/cc-reflect-suffix/interior.md) at that same revision. No new upper or lower rate for the full promise follows.

## Cost and quantifiers

Let $D$ be the squared difference of two integer locations. On the physical grid the location is $`(f_1+2^L-1)/2`$ on $L$ bits, using the [fold](../../../MODEL.md#pay-for-one-common-decrease) in any fixed order. Use any positive $`\epsilon\le1`$ and any sum $P$ of $u$ nonnegative products on the promised rows and columns. Define
```math
 E=(P-D)/\epsilon+\mathbf1,\qquad h=u+3,\qquad b=1+h(h+1)/2 .
```
Here $`\mathbf1`$ is the constant table. Even untested entries are defined, allowing zero extension of wholly missing factors. The ordinary rank of $E$ is at most $h$ by expansion of the shifted square.

**Test.** For every entirely tested rectangle $`I\times J`$ with $`|I|+|J|\le b`$, require vectors giving
```math
 E_{xy}=s_x^\top t_y,\qquad
 \|s_x\|^2,\|t_y\|^2\le1-\delta,\qquad 0\lt\delta\le1.               \qquad (1)
```
The margin $`\delta`$ is common. The dimension and vectors may change even between overlapping rectangles. This is the factorization norm $`\gamma_2`$ bound in balanced coordinates. There is no continuity, computation or bit assumption on the witnesses.

On a full rectangle, (1) implies a nonnegative factorization of
```math
 D-(\epsilon\delta/4)\mathbf1
 \quad\text{of width at most}\quad
 u+(2p+4)h+2,\qquad
 p=\left\lceil\tfrac12\log_2(h/\delta)\right\rceil .               \qquad (2)
```
More generally take $b$ copies with separate row lists and separate column lists. The target on all copies is the same formula with their actual locations. If every comparison between **different** copies is tested, (2) holds on one complete internal rectangle even if every internal entry is untested. This last assertion does not require identical copies.

## Why local vectors suffice

Fix any rank factorization $`E_{xy}=a_x^\top b_y`$ in $`\mathbb R^h`$, padding with zeros. Put $c=1-\delta/2$. In the vector space of symmetric $h$ by $h$ matrices impose one convex constraint per endpoint on the positive definite variable $G$,
```math
 a_x^\top G a_x\le c\quad\text{or}\quad b_y^\top G^{-1} b_y\le c
```
according to its side. The second constraint is equivalent to $`cG-b_y b_y^\top\succeq0`$ by Cauchy–Schwarz after changing coordinates by $`G^{1/2}`$.

Take endpoints of a rectangle passing (1). Put $U$ equal to the span of its $`a_x`$. Project the local row vectors onto the span of the local column vectors. There is a linear map $T$ on $U$ taking $`a_x`$ to these projections. Indeed each vanishing combination of $`a_x`$ pairs to zero against every $`b_y`$, so the corresponding combination of projected vectors is zero. On $U$ the functional $`b_y`$ therefore acts as $`T^\top t_y`$. Use
```math
 G|_U=T^\top T+\eta I_U,\qquad G|_{U^\perp}=C I_{U^\perp}
```
with zero cross terms. For sufficiently small $`\eta\gt0`$ each row costs at most $c$. For a column the inverse form costs at most $`\|t_y\|^2+\|\mathrm{proj}_{U^\perp}b_y\|^2/C`$. For the first summand use the supremum of $`2t_y^\top Tz-\|Tz\|^2-\eta\|z\|^2`$ on $U$. Take $C$ large enough for all columns. Purely one-sided lists use small or large scalar matrices. Finiteness suffices even at rank drops.

The matrix space has dimension $b-1$. For a full table, Helly's theorem gives simultaneous feasibility. For the copy assertion use one color per copy, including both its row and its column constraints. Every choice of one constraint per color is feasible since all selected row-column pairs are between different copies. By [the colorful Helly theorem, Arocha et al., Theorem 9, p. 151](https://www.renyi.hu/~barany/cikkek/115.pdf#page=10) one color is feasible in full. For compactness choose a finite closed spectral interval bounded away from zero containing one witness for every such choice and intersect all constraints with it. On the resulting rectangle take vectors $`G^{1/2}a_x,G^{-1/2}b_y`$. This pays the same errors with squared norms at most $c$ simultaneously.

## Turning the reserve into nonnegative products

Set $M=2^p$. Round each coordinate of a vector to the two adjacent grid values in $`[-1,1]`$ of step $`1/M`$, keeping the expectation equal to the coordinate. At a grid point use it exactly. Use independent rounding across endpoints. The expected squared norm $A_x$ of a rounded row and $B_y$ of a rounded column are at most
```math
  c+h/(4M^2)\le 1-\delta/4=R
```
by the variance of one rounded coordinate. For rounded vectors $`\hat s,\hat t`$ use
```math
 R-E_{xy}=\tfrac12\left(R-A_x+R-B_y+
                     \mathbb E\|\hat s-\hat t\|^2\right).
```
The first two terms each cost one nonnegative product. On the scalar grid, square distance to the opposite argument costs at most $2p+4$ products. First take absolute values, adding four times the product of magnitudes for opposite signs in each of the two orientations. On the resulting interval with $M$ steps, recenter at its midpoint and repeat until only one step remains. Each reflection halves the number of steps after the first fold, and the last binary difference costs two directed products. Each product for two rounded scalars survives expectation by taking its two means separately. Add $`\epsilon(R-E)`$ to $P$ to obtain (2). The powers and adjacent means in the scalar identity are explicit. The existence of the original list and of $G$ involves arbitrary reals.

Compare the dyadic square in [the earlier ball calculation](../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports/ball.md#lift-and-bit-costs) at `50fa874865ef8077a4c3aaa862cedafe09b83886`. Here the mean of the distance factors supplies the correction directly. For the [matching comparison](../tickets/cc-adversary/matching.md) the norm bounds are on the individual signed mismatch terms. In (1) only the total residual is tested.

## Return to the physical grid

For a full promise rectangle, (2) gives $`p_{\rm grid}\le u+(2p+4)h+2+6L`$ by the [physical return](../tickets/cc-reflect-suffix/window.md#price-of-the-return), including the box. Explicitly the fold gives the square as a sum on mismatch rectangles of positive products of tails between one and $2^L$ after normalization. Complement each such product to $`2^{2L}`$ in two nonnegative terms per rectangle. Add these to (2) and rescale to obtain Hamming distance minus a positive constant. One nonnegative variable per product with equations against all forbidden columns then works. On a required corner use the left factors. At the forbidden corner itself the right hand side of its column equation is negative.

The same **polynomial and quasipolynomial decisions** hold with (1) imposed only on the retained physical pairs of [the interior test](../tickets/cc-reflect-suffix/interior.md#restricted-test), allowing exactly its stated omissions, fixed exponents and choice of shift. Here $u$ and $`\log(1/\delta)`$ must each fit the corresponding growth budget. Indeed, among $K$ disjoint copies with at most $S$ unavailable comparisons the conflict graph has at most $S$ edges. Some $`K^2/(K+2S)`$ or more tags have all their crossings available, by keeping each tag preceding all its neighbors in a random order and applying Cauchy–Schwarz. By [the count](../tickets/cc-reflect-suffix/interior.md#count-the-untested-pairs) this exceeds $b$ at the polynomially enlarged size for either budget. Use those tags as colors. Apply (2) to one recovered copy. The earlier pullback adds $`6L+O(L_{\rm old})+d_{\rm old}`$ inequalities, where the final term rejects negative old edges. This invokes the signed padding, free-region proof and exact subtraction of the common background there. Each old word loss is restored including its ties. The common winner, all real mixtures and strict deficits use the [grid comparison](../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md) only after obtaining the old separator. Conversely exact lists at optimized positive shifts have zero residual and meet (1) everywhere. The [optimized scalar comparison](../tickets/cc-check-scale/review.md) supplies these at the same growth order as the full separator, with a smaller shift if necessary.

**Comparison with entry errors.** On any tested rectangle, $`|E_{xy}|\le1/\sqrt{h+1}`$ suffices for (1) with $`\delta=1-\sqrt{h/(h+1)}`$. In actual rank $k\gt0$ use row coordinates $a$ spanning $`\mathbb R^k`$ and corresponding column coordinates $b_y$. Choose a convex combination $A$ of $`aa^\top`$ maximizing its determinant. It is positive definite. Differentiation toward each $`aa^\top`$ gives $`a^\top A^{-1}a\le k`$. Also $`b_y^\top A b_y\le1/(h+1)`$ by the entry bound. Apply the two inverse square-root changes of coordinates and balance the norms by reciprocal scalings. Zero rank is immediate. At this endpoint (2) adds $`O(h\log(2h))`$ products. The earlier [direct row repair](../tickets/cc-reflect-suffix/threshold.md#repair-via-a-short-list-of-rows) adds a quadratic number at the endpoint. Away from the endpoint its constant-factor tighter tolerance already gives a linear cost. Conversely a constant normalized residual $1/2$ passes (1) even for large $u$, as does any rank-one residual bounded by $1/2$.

## Why the cheap parity list cannot use this reserve

Consider a convex combination of $s$ complementary parity payments from [threshold.md](../tickets/cc-reflect-suffix/threshold.md#a-cheap-payment-below-the-threshold), over any subsets and any nonnegative weights summing to one. Keep the exact fold correction. If $`\chi_B`$ is the sign of parity on a subset, then
```math
 E_{xy}=v(x)^\top v(y),\qquad
 v(x)=\left(\sqrt{\lambda_B/2}\,(\chi_B(x),\chi_{\bar B}(x))\right)_B .
```
Indeed each mismatch of parities equals half of one minus the product of signs. Thus every vector is a unit vector. The bound one on $`\gamma_2`$ is immediate. It is **attained** already on the disjoint promised lists whenever
```math
                         1+\binom{2s}{2}\lt 2^m,                    \qquad (3)
```
where $m$ is the number of segments in [the Walsh restriction](../tickets/cc-reflect-suffix/walsh.md#the-two-lists). This even rules out (1) for polynomial or quasipolynomial $s,u$ on the retained interior entries with the allowed exceptions, using the literal copies in [energy.md](../tickets/cc-reflect-suffix/energy.md#many-literal-copies-in-the-interior) at `4987c732cfa54e7ef1f02b5c4abd151c565078c3`. In that version $m$ is the stated smaller power of the enlarged size. These conclusions allow any positive margin, with no restriction on its bit length.

Indeed in a fixed copy every raw bit is constant or a literal in two lists of $m$ bits $c,z$. The class sign is $`W(c,z)=(-1)^{c\cdot z}`$ with negative required and positive forbidden, by [the two-color and alternating identities](../tickets/cc-reflect/cycles.md#the-restriction). Every entry of $`v v^\top`$ is a scalar multiple of a character on the $2m$ free bits. Collect those characters and the constant in a set $F$ of size at most the left side of (3). For the uniform cube the Fourier coefficient of $W$ at $`(i,j)`$ is $`2^{-m}(-1)^{i\cdot j}`$ by summing first over $z$. Hence
```math
            W-\sum_{\chi\in F}\widehat W(\chi)\chi
```
has exactly the same strict signs as $W$ and is orthogonal to every member of $F$. Its positive and negative parts have equal nonzero total. Normalizing gives a probability measure on each side with **identical** second moment of $v$.

Suppose a strict norm saving were possible. Use the preceding matrix argument with both original vector lists equal to the restrictions of $v$. At each required point $`v^\top Gv\lt1`$. At a forbidden point $`v^\top G^{-1}v\lt1`$, hence $`v^\top Gv\gt1`$ since the norm is one. The equal second moments contradict this. On a full table first apply the result for rank at most $h$ to obtain the strict saving, then use $v$ as just described. For the interior case, the same tag count gives $b$ fully crossing literal copies. Colorful Helly would give a strict saving on one copy, again impossible. Thus even among the retained comparisons a small fully observed rectangle must fail (1). For this last argument it is enough to take $h=u+3$ for the global residual.

The obstruction concerns the residual of these lists. The literal restriction itself has a [cheap exact payment](../tickets/cc-reflect/cycles.md#a-common-unrestricted-payment-on-these-same-strings). A different list can change its residual. The missing step is a paid choice of products meeting the norm condition across the actual promises, or a lower bound valid for every such choice. Searching all small rectangles has no claimed efficiency.

## Verification

[LocalGram.lean](LocalGram.lean) checks the two-coordinate estimate, slack, variance, reflection, correction and strict moment contradiction. All six declarations at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. [local_gram.py](local_gram.py) replays 37,538 exact product entries, 361 crossing tests in rank one including 130 failures of one internal rectangle, and 2,600 signed orthogonality examples. The general factorization, convex intersections, asymptotics and use of the published copies are hand deductions. I checked the compact-family formulation of the cited colorful theorem, the local square comparisons and the earlier parity calculations. No priority or independent review is claimed.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/reports
python3 -B "$d/local_gram.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/LocalGram.lean")
```
