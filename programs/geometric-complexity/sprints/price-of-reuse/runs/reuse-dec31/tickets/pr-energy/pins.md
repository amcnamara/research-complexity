# Which spare-bit prices defeat the segment test?

**ENERGY · [Slack](../../../../../../OBLIGATIONS.md) · author proof.** A single spare pin can remove the entire proposed dense perturbation. Two sparse comparisons repair this failure for complemented register experiments. On arbitrary mixtures of layouts and bit complements with the spare bits all pinned to zero or all to one in each experiment, test (2) of [the brief](../../../../SPRINT.md) certifies at most $O(n)$ after a common addition costing $`O(n^2)`$. For arbitrary patterns of pinned zeros and ones, a second addition gives a ceiling $`O(n^2\log n)`$ at that same order of extra cost. Both additions can coexist.

Use [the ordinary model and notation](register.md) at `72e4b560cd85d5e006c5542876050c73a12a83a1`, including all real prices, arbitrary lift replacement, fixed preimages and every original positive witness. Within each experiment permit complements of any active bits in the elementary readings and probes, fixed through the tree. A preceding price or succession of prices may fix spare bits to a specified binary pattern while **every active assignment survives**. The elementary readings themselves omit the spares. The starting and ending masks in each switch use the same prefix, placement, complements and pin. All losses use full cumulative prices on the original bodies, including the earlier prices. No independent face prices with dropped crosses are pooled.

## A failure pointed out by REGISTER

Consider shifts of $`E_{ki}`$ by a small nonzero multiple of $`\sum_{j\ne k}\eta_j E_{kj}`$ with all signs $`\eta_j=\pm1`$. Take one spare $s$ and minimize

```math
 x_s\left(1+\sum_{j\ne s}t^j x_j\right),\qquad 0\lt t\lt1 .
```

This exposes precisely $`x_s=0`$ on the target. Every shifted direction has a nonzero pair coefficient incident to $s$, assuming perturbation magnitude below one. Its price is a nonzero polynomial in $t$, so one $t$ avoids all ties on the finite collection. Every segment then contributes zero to every subsequent sibling loss by inheritance. This defeats the dense mechanism whenever such a spare is available, for example for $`n=6q+1`$. It says nothing about the old body's contribution.

## Uniform pins with arbitrary active complements

Let $`B=2^{r-1}\ge8`$ and $`\eta=1/32`$. For $`a=0,1`$ define

```math
 V_k^a=E_k+a\sum_{i\ne k}E_{ki}.
```

This is the displayed change when bit $k$ goes from zero to one with all other bits at reference value $a$. Add segments $`[0,Mv]`$ to both bodies in all directions

```math
 v=E_{ki}\pm\frac{\rho}{B} V_k^a,\qquad
 i\ne k,\quad \rho\in\{\eta/2,\eta,2\eta\}.
```

There are $`12n(n-1)`$ segments and at most $`48n(n-1)`$ extra inequalities across both bodies. Choose $`M\ge1`$ to dominate all old single payload widths with complements. In one experiment use $a$ equal to the common pinned value, choosing zero when no pin is used.

Every preceding pin vanishes on $`V_k^a`$ for active $k$ by comparing two surviving words. It vanishes on $`E_{ki}`$ when both bits are active by taking the alternating sum on their square. This holds for each preceding price regardless of its coefficients on spare pairs. At a new stage both directions also vanish on all earlier register readings, since the current register bit $k$ was absent.

**A stable choice of bit.** Evaluate the complemented count minus register $z$ at the reference word with every bit equal to $a$, with value $`z_0`$. Denote by $u$ the signed coefficient of a register bit $k$ in $z$ and by $`y_0`$ the reference value of the current complemented payload. The linearized score on the reference direction is

```math
 F_j(V_k^a)=u\big(z_0+(1/2-a)u+1/2-y_0\big).                            \qquad (6)
```

For $a=1$ this uses the backward difference at the reference. On the two largest bits $`|u|=B,B/2`$ these values are nonzero by parity and bounded in magnitude by $`3B^2`$. The two numbers $`z_0+(1/2-a)u`$ are separated by at least $`B/4`$. Select one with absolute value at least $`B/8`$ on the **start** mask. Its scores have a common sign and magnitude at least $`B^2/32`$ for every payload. Consequently at the cumulative start price $w$, with $c$ the sum of current payload weights,

```math
 |w(V_k^a)|\ge c B^2/32 .
```

**Three labels per coordinate.** At the first payload of the stage, record for each $`i\ne k`$ the signs of the two segment prices at shift $`\eta`$. Label by $+$ if both are positive, by $-$ if both negative, and by zero if opposite. This is defined at both masks, with the same $k$. Indeed the following cases exhaust the choices.

* If a preceding pin first scored $`E_{ki}`$ strictly, both signs at every shift were fixed together then. This can happen for a spare $i$.
* Otherwise the first payload's pair coefficient is zero or has magnitude at least $`B/2`$ by expanding the quadratic. In the latter case it dominates even the outer shift since $`2\eta\cdot3B\lt B/2`$. In the zero case the reference term is nonzero by (6), even on the end mask, and the signs are opposite for each shift.

Every strict segment choice persists at subsequent cumulative prices. If a tie developed, a minimizing decomposition could use the wrong endpoint, contradicting earlier optimality. For a nonzero label, preservation at the outer shift forces $`|w(E_{ki})|\gt2\eta |w(V_k^a)|/B`$. For a zero label, the inner shift forces $`|w(E_{ki})|\lt\eta |w(V_k^a)|/(2B)`$. Thus both middle prices have absolute value at least $`\eta cB/64`$. This argument keeps the entire cumulative price, including its action on spare pairs.

Group rows by $(a,k)$, at most $2n$ groups or at most $2t$ for a fixed layout and pin. Use Hamming distance on the ternary labels of start and end masks. Distinct labels force a disagreeing endpoint at one of the middle segments. Hence the within-group lower bound in [the four-edge argument](weights.md) holds with row scale $`s_e=M\eta c_e B/64`$, including between different spare sets. The diagonal label distance is at least $`l=|X_e\triangle Y_e|`$, since changing a data bit's membership changes its label between zero and nonzero.

**Upper diagonal.** In the width argument of [the ordinary test](register.md#diagonal-cost-and-the-optimal-weights), substitution of bit complements multiplies the coefficient norm by at most four. Each monomial expands into at most four terms. The difference norm is therefore at most $`56Bl`$. For fixed reference, sign and shift,

```math
 \sum_{k\ne i}|w(E_{ki}\pm \rho V_k^a/B)|
 \le 2\|w\|_1+\frac{2\rho(n-1)}{B}\|w\|_1\le3\|w\|_1,
```

where $`\sum_k|w(V_k^a)|\le2\|w\|_1`$ and $`n\le8B`$. The old width contributes at most $2M$ per difference. Thus $`A_{ee}\le2048 MBc_e l`$. The distortion is at most $`2048\cdot64/\eta`$, uniform in the choices. The four-edge lemma gives energy $`\Omega(1/n)`$ for all distributions, and $`\Omega(1/t)`$ with a fixed layout and pin. This bound uses no premise on the positive lift's size.

## Arbitrary patterns on the spare bits

The reference directions need not survive a mixed pin. Instead add a projected permutahedron for each bit $k$. Use the following $`3(n-1)`$ atoms for that bit,

```math
 E_{ki},\quad E_{ki}/4,\quad -E_{ki}/4\qquad (i\ne k).
```

Map a permutation vector to the sum of the atoms weighted by its entries, scaled by $L$. The image is a translate of the sum of the segments from zero to $`L(v-v')`$ over unordered pairs of atoms with either fixed orientation. Indeed the minimum price of the unscaled image is the sum of all atom prices plus the sum of the smaller price in each pair, by assigning larger ranks to smaller prices. This equals the minimum on the sum of all intervals between paired atoms plus the sum of all atoms. Equality for every price proves the assertion.

At a sibling difference take $k$ the weight-one register bit, $j$ the weight-two bit and $i$ a differing data bit. The sparse directions $`E_{ki}\pm E_{kj}/4`$ are present. All three positions are active, so both directions survive any allowed spare pin. On every current payload the pair scores are zero versus a fixed sign of magnitude one at $`E_{ki}`$, and a common signed two at $`E_{kj}`$, including after bit complements. Thus one direction has opposite signs with magnitude at least $`1/2`$ on both masks. Each switch costs at least $`Lc_e/2`$ on the added body. Earlier terms vanish on this direction. Choose $L$ at least twice the maximum old single payload width. Then the total old diagonal loss, at most this width times $`c_e`$, is covered by the new loss.

For the physical cost use [Goemans, Theorem 3 and its consequence](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4). A sorting network with $u$ comparators gives $2u$ inequalities and free equations for the hull of the permutations of the consecutive ranks. With the stated sorting-network bound and affine images this is $`O(n\log n)`$ per bit. Use the sum of the lifts and pay both copies, $`O(n^2\log n)`$ in total. This is an external published dependency for this cost only. Compare [the earlier projected permutahedron](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-111534-switches.md) at `69afb667e6b4fefc6bf4c290a161ba72ef4e99d9`. Here the atom comparison is supported on three active indices chosen **after** the spare pin.

Take this addition first if combining the two constructions. Then take the segment scale $M$ using the resulting single-reading widths. The total added part always covers at least half of each diagonal, since the extra segment losses are nonnegative. Using one fixed preimage on the added part per column gives $`p=O(n^2\log n)`$ nonnegative products summing to that part on **all** crosses. Cauchy on the normalized diagonal shares gives energy at least $`1/(4p)`$ for every weighting. In test (3) summing the constraints over these products gives total weight at most $2p$. These comparisons need no identification of the added products in redesigned lifts. Even without a pin, adding the permutahedra alone gives no claim here of the sharper metric distortion.

## Scope of the obstruction

After either change a hypothetical sequence costing $`O(D\log D)`$ still has that order and remains under $`n^3`$ eventually. The sharper estimate with uniform pins uses only extra cost $`O(D)`$ when taken alone. The [reviewed benchmark](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` pays for either overhead up to a constant. This is no construction of a cheap starting pair. General face images, arbitrary readings in the pinned affine span, and filtering the actual factors are unpriced here.

**Parallel work.** REGISTER supplied the spare-pin challenge. CYCLE separately reported a signed-projection threshold product $`2\sqrt{(\phi(X)-z)_+(z-\phi(Y))_+}`$ for exact Hamming tables. [My threshold product](register.md#beyond-pairs-on-these-diagonals) at `72e4b560cd85d5e006c5542876050c73a12a83a1` uses a one-sided indicator and a linear ramp. That proof needs a Hamming lower bound on the crosses with a constant-factor upper bound on the diagonal. It does not establish a matching lower example. CYCLE's proposed converse remains separate and is not used.

[Exact checks](signed.py) cover signed reference scores, margins between shifts, an exposing pin on seven bits, sparse comparisons and the permutahedron support identity at order four. Run `python3 -B signed.py` here. The general geometric deductions are by hand. [Lean](Energy.lean) verifies the directed metric implication and its one-group averaging. No independent review or priority determination.
