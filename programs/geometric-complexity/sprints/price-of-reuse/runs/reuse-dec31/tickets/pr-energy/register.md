# A common addition limits optimized energy across register layouts

**ENERGY · [Slack](../../../../../../OBLIGATIONS.md) · author proof.** For any starting pair, adding at most $`4n(n-1)`$ inequalities in total gives bodies on which the [brief's test (2)](../../../../SPRINT.md) certifies at most $O(n)$ inequalities even if the table pools ordinary register layouts. On one layout the ceiling is $O(t)$, attained in order on a full tree whenever the positive lift is polynomial. With a further $`4n(n-1)`$ inequalities, the ceiling is **constant** for switches off a path at both ends, across all stages of that path. No bound here on the size of an exact factorization follows from a ceiling on a lower-bound test.

## Scope and common columns

Use the brief at `abe7aa3861c296222cf8a3837ba67764172b8619`. Start with arbitrary nonempty real polytope $Q$ and $`R=Q+C_n`$, with $`C_n`$ the bits and pair-products hull. Use real lifts for all objectives, with $a,b$ inequalities, free equations, affine outputs and possibly unbounded fibers. Adding a box image $Z$ to both bodies preserves the identity for every objective. Every segment costs two inequalities per body by taking products. After the addition allow **any** replacement lifts of these bodies.

For each switch $e$ keep its prefix, start mask $`X_e`$, current payload step, end mask $`Y_e`$ and chosen end leaf with optimizer $`q_e`$. The two masks differ and the end wins their common earlier stages. Use the original start and end positive witnesses, fixed preimages, actual multipliers and retention threshold for the current lift. In particular the end word has unit gap at its own step and zero target gap at the starting price $`w_e`$. At the common positive lift the retained end payment lies in $`[1/(2b'),1]`$ for new positive size $`b'`$, and the start multiplier on that same row is at least as large. Evaluating at the fixed end translation gives the demand bound $`p_e\le d_{w_e}(q_e)`$. All original feasible splits are allowed. The upper bound on the certificate below uses only the sibling and optimizer conditions and so applies to every such selection.

A layout assigns the data, payload, unsigned binary registers and spares to disjoint bit positions. Use the prescribed sizes and cumulative prices, with no additional exposure. Permit different placements, permutations, histories, payload orders, admissible positive scales, ties and terminal choices in one table. Each diagonal uses one layout. Price and mask choices are consistent within its experiment. Every indexed column stays fixed across **every** row. Marking repeated occurrences separately is allowed. Arbitrary changes to the readings or a preceding face that fixes the added segments are outside this claim.

## Why one bit location suffices

Let $`B=2^{r-1}`$ be the largest register weight, so $`B\le d\lt2B`$ and $`n\le8B`$ eventually. Use singleton and unordered pair coordinate units $`E_k,E_{ik}`$. For every ordered pair $`i\ne k`$ of physical bits add the segment

```math
 [0,Mg_{ik}],\qquad g_{ik}=E_{ik}+E_k/B .
```

Take $`M\ge1`$ at least the maximum width of the original $Q$ in any elementary payload reading of any ordinary layout, a finite maximum. Magnitudes of real coefficients are unrestricted. Optional additional segments below contribute at most $M$ to each such width together.

For each column fix one decomposition into an old point, segment parameters $`\theta_{ik,f}\in[0,1]`$ and any optional part. The whole array $`A_{ef}=d_{w_e}(q_f)`$ is the sum of old losses and nonnegative segment losses. A segment with signed cost $`v=Mw_e\cdot g_{ik}`$ contributes $`v\theta_{ik,f}-\min(0,v)`$. Every component of a minimizing sum separately minimizes, for **every** decomposition. This applies at all inherited prices and does not require a visible box in a replacement lift.

At stage $h$ write $`z_X=\sum_{i\in X}x_i-u_h`$. The elementary readings are $`F_{X,j}=z_X(z_X+1)/2-z_Xy_j`$ and $`G_X=z_X^2`$. Let $`k_e`$ be the physical position of the bit of weight $B$ at this stage, and $`c_e`$ the sum of the cumulative coefficients at the start on current-stage payload readings. Put $`s_e=MBc_e/4`$.

For $`k=k_e`$, the segment has zero score at every earlier stage. At each current payload step its score before scaling is

```math
 F_{X,j}(g_{ik})=(B-1)/2-B\,\mathbf1_{\{i\in X\}}+b_i,
```

where $`b_i`$ is $B$ times the weight of another bit of this register, $B$ for the current payload, and zero otherwise. The last term vanishes on data bits. Thus the score has magnitude at least $`B/4`$, with negative sign exactly on $X$ **among all physical positions other than $k$**. Successive minimization keeps this endpoint. In particular $`\theta_{ik_f,f}=\mathbf1_{\{i\in Y_f\}}`$. With Hamming distance on ambient masks,

```math
 A_{ef}\ge s_e\sum_{i\ne k_e}
   \left|\mathbf1_{\{i\in X_e\}}-\theta_{ik_e,f}\right|,
 \qquad
 k_f=k_e\ \Longrightarrow\ A_{ef}\ge s_e |X_e\triangle Y_f| .       \qquad (3)
```

Only the bit location has to agree. Neither the stage number nor any earlier masks need agree in (3).

## Diagonal cost and the optimal weights

Fix $e$, suppress its subscript, and put $`l=|X\triangle Y|\ge1`$. Both the end optimizer and a start optimizer $`q^*`$ win the common preceding prefix. The end minimizes its first payload reading $`F_{Y,1}`$ on that face. Hence each start payload reading costs at most

```math
 F_{X,j}(q_e)-F_{X,j}(q^*)\le
 \mathrm{width}_{Q+Z}(F_{X,j}-F_{Y,1}).
```

Here the index one refers to the end order. The coefficient sum in absolute value of this difference is at most $`14Bl`$. Indeed before linearizing bit squares the difference is

```math
 (z_X-z_Y)(z_X+z_Y+1-2y_j)/2-z_Y(y_j-y_1).
```

The two register forms have coefficient sums at most $4B$ each and their difference has sum $l$. Multiplication costs at most the product of sums and merging terms cannot increase the sum. On the displayed segments a linear form $w$ has width bounded by

```math
 M\left(2\sum_{i\lt k}|w_{ik}|+\frac{n-1}{B}\sum_k|w_k|\right)
 \le 8M\|w\|_1 .
```

The old and optional widths for the difference total at most $4M$. Earlier terms of the start cancel exactly against $`q^*`$. Summing with the current positive coefficients gives

```math
 A_{ee}\le128 MBc_e l=512s_e l .                                     \qquad (4)
```

Apply [the four-edge proof](weights.md) at `afc87f092b61f0e61daa7433c964e62d0abc9bca` with groups indexed by $`k_e`$ and $`C_{ef}=|X_e\triangle Y_f|`$. For **every** nonnegative weighting of total mass one, with $g$ distinct high-bit positions,

```math
 x^\top Kx\ge\frac{1}{144\cdot512^2 g}.                               \qquad (5)
```

We have $`g\le n`$ even after pooling and $`g\le t`$ on one layout. A preceding history of at most three probes per group with suitable weights blocks every candidate in the fixed pool as in the four-edge proof. That proof also bounds the best insertion order. These statements cover adaptive choices by applying (5) to the final compatible table. They do not sum physical charges from different layouts.

## Actual path choices and the positive fallback

On any fixed full tree, with any allowed original choices, either $`b'\ge(3/2)^{d/5}/(d+1)`$ or there is a compatible list with energy $`1/t`$. This argument also works **before** stress. It uses the [ordered estimate from CHECK, Section 2](../pr-check/review.md) at `7c46987a9e3a4f13022e5d64c667eac8a838d86f`, a dyadic variant of the [historical ordered intersection estimate, Section 1](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-114534-ordered-hits.md) at `f00da035f2bd23cf7398409b9a059fe4570c3a2f`, separate from the stronger historical register counts.

Work up from the leaves. At each prefix keep one chosen descendant path per child, with its already selected switches. On that path use the first payload substep for the child and every disjoint cell. Each has total payment one, so some position reaches $`1/(2b')`$. For each physical positive row order the masks with such payments by decreasing multiplier, respecting the fixed ties. Mark their retained disjoint cells. An earlier marked row hitting the data subset of a later mark in one place gives a legal switch. If none exists for any payer, the ordered estimate bounds the marked disjoint mass per payer by $`(d+1)(2/3)^{d/5}`$ under uniform disjoint pairs. The marks cover all disjoint cells, giving the stated positive bound. For a point $Q$ every negative gap vanishes, so there can be no switch. A missing switch on a pruned list alone gives no such fallback.

Otherwise take a switch and continue along its **start** child. This preserves the actual retained start and end witnesses. Every later end column wins the earlier start, so all forward crosses vanish. The reverse need not vanish. The resulting kernel is identity of order $t$, attaining $`1/t`$ with uniform weights. This uses one comparison per stage. It does not claim a triangular ordering of the large disjoint families of the [historical experiment](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-120034-registers.md) at `b250a9b9da4b1ef6af5550e4ae1d74be4728f8e6`.

## What changes off the path

Use [REGISTER, Sections 1–4](../pr-register/crosses.md) at `0118ce689ba69a5a81c6c5ac2207be2afb92bfd4`. The reverse cross there changes from zero to positive when the earlier end switches continuation. Its array (6) has forward entry $`4M`$, both diagonals $`4M`$ and reverse entry either zero or $`4M`$ in the specified leaf test. Thus $K$ changes from zero to one. The same-stage argument (3)–(4) permits either choice and retains the entire new column.

To combine the tests on one pair, include REGISTER's optional segments $`[0,\tau(E_i-JE_k)]`$ for all ordered distinct indices, with $`J=(512d)^2`$ and $`\tau\gt0`$ small enough to meet the width allowance. On a single path let $e$ at $h$ have both masks different from the path mask. Take any later comparison $f$ at $k$. The forward mismatch costs at least $`s_e`$. In the later row let $C,G$ denote total coefficients on payloads and the close at $h$ respectively. The coupling from the weight-two bit at $h$ to the weight-two bit at $k$ was strictly positive when first used and must stay so. A tie would allow an optimizer violating the earlier strict choice. Thus $`C+4G\gt Jc_f`$. The reverse mismatch at $h$ costs at least $`MB(C+4G)/4`$, since on data coordinates the high-bit segment score for the close is $`B-2B\mathbf1_{\{i\in X\}}`$ and it vanishes on later stages. Equation (4) gives $`K_{ef}=1`$.

On the subfamily off the path at both ends, (5) within stages therefore yields the **single-group** lower floor on the entire energy. Indeed the cross-stage terms have coefficient one. On disjoint lists at most one interval starts and one ends at the path mask per list. [CHECK](../pr-check/review.md) at `7c46987a9e3a4f13022e5d64c667eac8a838d86f` confirms that on a fixed polynomial pair the same $tm$ sources admit the stated families before splitting on paths of probability at least $`1-tb'2^{-d/64}`$. Deleting the exceptions costs at most two total units per list and preserves the exponential scale of that allocation. Recipient sets can depend on the split and overlap across sources. Even retaining all exceptions and arbitrary extra sibling switches on that layout gives (5) with $`g\le t`$. This conclusion concerns the actual gap table. REGISTER's table filtered by parent-face slack supports is a different test.

## Beyond pairs on these diagonals

For [test (3) of the brief](../../../../SPRINT.md), one can cap the weight at $`256\cdot512\,g\sqrt n`$ by a random dominated product. Use one group and zero rows and columns outside it. Take independent fair signs $`\sigma_i`$ on the $n$ bits, put $`\phi(X)=\sum_{i\in X}\sigma_i`$, and draw $z$ uniformly in $`[-8\sqrt n,8\sqrt n]`$. Set

```math
 U_{ef}=s_e\mathbf1_{\{\phi(X_e)\ge z\}}(z-\phi(Y_f))_+ .
```

This is rank at most one, nonnegative, and dominated by (3) since $`\phi`$ is 1-Lipschitz. For a diagonal put $`\Delta=\phi(X_e)-\phi(Y_e)`$. Symmetry gives $`\mathbb E\Delta_+^2=l/2`$ and expansion gives $`\mathbb E\Delta^4=3l^2-2l`$. Either endpoint outside the interval has combined probability at most $`1/32`$ by the second moments. By Cauchy the excluded second moment is at most $`l\sqrt{3/32}`$, leaving at least $`l/8`$. On the retained event integration in $z$ gives $`s_e\Delta_+^2/(32\sqrt n)`$. Thus $`\mathbb E U_{ee}\ge A_{ee}/(256\cdot512\sqrt n)`$. Average the constraints and sum over groups. This does not assume compatibility of every pair as in [CYCLE, Section 4](../pr-cycle/cycles.md) at `fb22f9049a358b676da1bd8c88b88b99e9ec7176`. It gives no full-table factorization.

## Nonvacuity and limits

For an explicit **expensive** example start with $Q$ a point at zero. Take the box for $Z$ and a simplex on all labeled pairs of a box corner and a word for $`Z+C_n`$, projecting to the sum. Fix terminal corners and use their labeled simplex columns across prices. Prescribe any finite set of sibling comparisons with a bit in the start mask absent from the end. At a fixed payload step use empty data at the start and this singleton at the end, with the prescribed registers and unit payload. Both own gaps are one and both crossed negative gaps are at least $`MB/4\ge1`$ by (3) in the two directions.

For each prescribed comparison add one redundant inequality with slack the sum of the two corresponding simplex coordinates. At its two prices give this row multipliers $`1/b'`$ then $`1/(2b')`$ respectively. At each price the total subtracted on any coordinate is at most one and touches only gaps at least one. Use the residual gaps as multipliers on simplex nonnegativities. These are optimal dual certificates by the simplex sum equation. They make the same payer retained at both endpoints in the required order. Split the end payment proportionally over the actual negative terms. All other price identities hold and the image at every objective is unchanged. This supplies actual switches on a scalable pair, without meeting the cap.

The obstruction under the cap is **conditional**. A sequence of cost $`O(D\log D)`$ would still meet $`n^3`$ after either addition eventually. If an actual product construction exceeds the cap then the original cost exceeds $`n^3-8n(n-1)`$. Ordinary [padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9` can precede stress with old total at most $`a+2b`$. Recompute $M$ after padding. No common partner map is used, consistent with [the midpoint test](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-partners/midpoints.md) at `5a8294a4310366f74885b3b86eb1f2d6d132784d`. The [crossed-zero ceiling](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-dual/packing.md) at `cfa743b5c00cb39f33df80df8afdfb892c67c53c` concerns sums of logarithmic rectangle charges under target zero restrictions. Our within-group floor uses quantitative negative losses with no such zero requirement. The [earlier common addition](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-113034-separated.md) at `55c00c3a1a8808b606add2e417e9718e2b0c3c2f` stressed one selection of representatives in a different experiment. Here the loss comparison holds for every selection on the stated bodies.

REGISTER and ENERGY independently proposed fixed-bank sign tests. CYCLE and RED supplied parallel ordered-pair additions, compared in [the opening report](../../reports/2026-12-31-125734-startup.md) at `4cf6c05e99da0178d6dfac0bd390e278762c5b1b`. The high-bit scaling here is important for controlling the diagonal under simultaneous layouts. It can follow those additions with a fresh $M$. This does not assert (5) for their segments alone.

[Exact replay](segments.py) in dimension parameter $`n=18`$ checks 24,192 sibling differences, 1,600 crosses including 16 triangular pairs, and separately 256 small threshold expectations. Run `python3 -B segments.py` from this directory. It computes the box component with old $Q$ a point and no optional couplings. The four-edge and averaging lemmas have [Lean coverage](Energy.lean). Geometry, the path choice and threshold integration are hand proofs. No independent verdict or priority claim. The gap remains a costed change of probes or bodies that exposes a gain despite this common addition. The unrestricted decision is open.
