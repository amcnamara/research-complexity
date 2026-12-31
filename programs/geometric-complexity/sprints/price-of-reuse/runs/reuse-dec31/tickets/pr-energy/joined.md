# A common addition limits weighted tests on every register column

**ENERGY · [Slack](../../../../../../OBLIGATIONS.md) · author proof.** The obstruction extends beyond the sibling diagonals. There is a polytope $Z$ of cost $`O(n^2\log n)`$, chosen before $Q$, with the following property. On $`Q+Z`$ and $`Q+Z+C_n`$ use **all** cumulative register prices of the [brief](../../../../SPRINT.md) in any finite collection, mixing layouts, masks, prefixes, payload orders, bit complements and legal scales. Use any translations and all words, including losers. For the resulting joined nonnegative matrix $J$,

```math
 \tau_+(J)\ \le\ \tau_+(S^0)+O(n^2\log n)\ \le\ a+O(n^2\log n).        \qquad (7)
```

Here $`S^0`$ is the negative loss table on the old $Q$ at the same prices and all its vertices. The self-scaled bound $`\tau_+`$ permits arbitrary signed linear tests on **every entry**. It bounds from above the best reciprocal energy in (2) and every diagonal score in (3) of the brief. Consequently any super-benchmark gain by these weighted tests on this family must already occur on the old negative side. The construction does **not** bound the exact nonnegative rank of $J$ by the right side of (7).

For a preceding pin to a specified pattern of spare bits, add $`\tau_+(P)`$ on the right for the pin losses on the target words. Multiple pins must keep all active assignments through their succession. If only the two diagonal tests are sought, no pin term is necessary when each selected word wins its **own** pin, even if it loses at other pins. In particular the countertest covers all sibling witnesses with those pins. For arbitrary words and arbitrary pins the extra term is real. No bound on that term for unrestricted pin prices is asserted.

## The certificate and a small residual

Use [Fawzi and Parrilo, v1, 11 April 2014, Definition 2, Theorem 2 and Lemma 1](https://arxiv.org/pdf/1404.3240v1#page=6). For a finite nonnegative matrix $A$, use atoms $`0\le U\le A`$ of rank at most one. The minimum total weight in

```math
 A=\sum_j c_j U^j,\qquad c_j\ge0
```

is $`\tau_+(A)`$ by their equation (9), with zero cost for the zero matrix. It equals the largest $`L(A)`$ for a linear functional satisfying $`L(U)\le1`$ on every atom. Only the upper-certificate direction is needed here, immediate by addition. An exact nonnegative factorization supplies unit weights. The converse with the same count is unavailable. Costs are subadditive because an atom of a nonnegative summand is dominated by the total. Applying the same nonnegative matrices on the left and right to all terms preserves domination and rank at most one. This includes duplicating rows and columns.

To see why (2) is capped, choose any list of positive cells, duplicate and restrict to make these the diagonal, and retain all crosses. Then

```math
 \sum_j c_j U^j_{ee} U^j_{ff}
 =\sum_j c_j U^j_{ef} U^j_{fe}
 \le \min\{A_{ee} A_{ff}, A_{ef} A_{fe}\}.
```

Use domination on one factor and the sum identity on the other, on either side of the equality. With $`y_e=x_e/A_{ee}`$, weighted Cauchy on $`\sum_e y_e U^j_{ee}`$ gives $`1\le(\sum_j c_j)x^\top Kx`$. Test (3) follows by summing its constraints with weights $`c_j`$. Compare [RED's unnormalized tests](../pr-red/addition.md) at `8a27dd147ae6701d6a63ca69ad7410a59c439e9e`.

In fact the reciprocal optimum in (2) is at most even the relaxation in [Fawzi and Parrilo, (16)](https://arxiv.org/pdf/1404.3240v1#page=8). Its feasible Gram vectors have $`\|g\|^2=t`$, $`\langle g,v_{ef}\rangle=A_{ef}`$, $`\|v_{ef}\|\le A_{ef}`$ and $`\langle v_{ee},v_{ff}\rangle=\langle v_{ef},v_{fe}\rangle`$. Thus each inner product is at most the same minimum by Cauchy, and $`1=\langle g,\sum_e y_e v_{ee}\rangle^2\le t x^\top Kx`$. These prior bounds supply no small value without a geometric argument.

**Approximation rule.** Suppose on $N$ columns a sum $D$ of $p$ nonnegative products satisfies $`(1-\epsilon)A\le D\le(1+\epsilon)A`$, for $`0\lt\epsilon\lt1`$. Each product divided by $`1+\epsilon`$ is dominated by $A$. The leftover lies between zero and $`2\epsilon A`$. Split it by columns, dividing each column matrix by $`2\epsilon`$ to obtain another atom of weight $`2\epsilon`$. Thus

```math
 \tau_+(A)\le p+2N\epsilon.                                          \qquad (8)
```

The decomposition is exact, including at zeros, and works for tests depending on the chosen scale. The $N$ extra products can be numerous. Compare [the earlier perturbation estimate](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/hamming-prior/limits.md) at `fb49aba9fee50b82df8d2279cea5fccca5e54110` and [the signed pullback](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-cert/pullback.md) at `3324fb7bf48fa2039365502fc37fd705236f1232`.

## The added body and what a column records

Let $`B=2^{r-1}\ge8`$, with register bit weights $`1,2,\ldots,B`$ in powers of two. For each physical bit $k$, take a permutahedron on the $`L=8(n-1)`$ atoms

```math
 \pm\alpha E_{ki},\qquad i\ne k,\quad
 \alpha\in\{1,1/B,1/(2B),1/(4B)\},
```

where $`E_{ki}`$ is a pair coordinate unit. Map permutation vectors to sums of these atoms weighted by their ranks, scaled by $M$. Let $Z$ be the sum over $k$. By [Goemans, Theorem 3 and its sorting-network consequence](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4), as applied in [the spare-bit test](pins.md#arbitrary-patterns-on-the-spare-bits) at `53d75a8d1b9d3c1573374ecbe0ca070cee5821d4`, this costs $`p_Z=O(n^2\log n)`$ inequalities. Add $Z$ to both old bodies, paying $`2p_Z`$ physically. This preserves the identity for all real prices. It allows any replacements of the lifts, including free equations, affine outputs and unbounded fibers.

For now use only a generating list of $N$ columns for the new part. A column gives a permutation for every $k$ and either the negative tag or a translated tag with a word. Set

```math
 N=(L!)^n(1+2^n),\quad W=(4B+1)^2,\quad
 \epsilon=1/(2N),\qquad M\ge 8W/(B\epsilon).
```

The same scale works for all old bodies. $W$ bounds each elementary target loss, since the data count and each register are below $2B$. Let $S$ be the loss on $Z$ and $H$ the target loss from just the register readings, zero on the negative tag. The matrix to approximate is $`A=S+H`$. All masks on one branch admit simultaneous zero target losses by setting each register to the count, including after a fixed complementation of the bits. Thus $H$ sums the elementary losses with their cumulative coefficients. Preceding active-assignment-preserving pin losses are separate.

Read the column's permutation at bit $k$ in **increasing rank**. A minimizer lists the atom scores in decreasing order. Any inversion of scores differing by $u$ costs at least $Mu$ on that component by swapping the ranks. Also, once there is a strict comparison at an earlier price, it must remain strict in the same direction at all descendant prices. Otherwise some minimizing permutation would violate the earlier choice. Every component of a minimizing sum must win each inherited price, so this reasoning works on the displayed bodies under arbitrary redesign.

## Decoding one visited stage

In one row take a stage visited through at least the first payload. Its physical bit of weight $B$ is $k$. Use the coefficient notation

```math
 z=\sum_{i\in X}\widetilde x_i-u_h,\qquad
 F_j=(z-\widetilde y_j)(z-\widetilde y_j+1)/2,\qquad G=z^2,
 \qquad C=\sum_j\lambda_j+2\mu .
```

Tildes and the register use the row's possibly complemented bits. The nonnegative cumulative coefficients of the payloads in visitation order are $`\lambda_j`$, and $`\mu`$ is the coefficient of the close, zero if absent. Write $Y$ for the physical first payload position. Let $`sB`$, $`s\in\{-1,1\}`$, be the signed coefficient of $k$ in $z$. Let $w$ be the full cumulative price, $`w_{ki}=w(E_{ki})`$. Ordinary register stages other than this one contribute zero to these pairs.

If a pin previously gave a nonzero score to a pair $`E_{ki}`$, then $i$ must be a spare bit, by taking alternating differences on an active two-bit square. Let $q$ count these earlier nonzero pairs at $k$. At the first nonzero reading even the atom at scale $`1/B`$ with positive score beats all atoms on other **active** positions. Strict persistence forces its raw magnitude to be greater than $B$ times the largest active raw magnitude at the current row. Spare pairs never exposed are zero. The row supplies $q$ as part of the label below. In the absence of pins $q=0$.

Among active positions $i$ other than $k$, normalize $`w_{ki}`$ by $BC$.

* For a register or data position with coefficient $u_i$ in $z$, the normalized value is $`s u_i`$. There is a unique maximum magnitude $`B/2`$, at the second-highest register bit. The other register magnitudes are the lower powers of two. Data magnitudes are zero or one.
* At the payload of step $j$ the magnitude is $`\lambda_j/C`$, with sign given by $s$ times its coefficient in $`-\widetilde y_j`$ if used. The first magnitude exceeds $`1/2`$ and all later ones are below $`1/8`$. Indeed, at the first step the positive raw atom at $Y$ beats the positive maximum-register atom scaled by $`1/B`$. Every other payload raw atom is below that register atom scaled by $`1/(4B)`$. The strict comparisons persist.

Let $`S_k`$ be the column's loss on this component of $Z$. Suppose $`S_k\lt MBC/8`$. From each pair of opposite raw atoms take the earlier one, and sort the chosen atoms by their positions. Skip the first $q$. These are exactly the previously exposed spares. The next atom has the true maximum active magnitude and its correct sign. Keep among the remaining entries, including that maximum, those ahead of this maximum atom's copy at scale $`1/(2B)`$. Its normalized score is $`1/4`$.

This recovers precisely the nonzero positions and signs of the first payload form $`z-\widetilde y_1`$ outside $k$. Indeed every kept true magnitude exceeds $`1/2`$, every excluded active magnitude is below $`1/8`$, and the gap between the maximum and any other active magnitude is at least one. A wrong sign on a needed entry, a wrong separation at one of these cuts or an incorrect order between different register magnitudes above one would invert scores differing by at least $`BC/8`$. Thus the first $`r-2`$ kept entries are the other register bits of magnitudes above one, in descending order. Treat everything else kept as unit magnitude. Multiply signs by $s$ to get the signed coefficients, and insert the known $`sB`$ at $k$.

Write $v_i$ for this signed vector and $u$ for the number of unit entries. The first form is

```math
 z-\widetilde y_1=\frac{u-2-2B-\sum_i v_i}{2}+\sum_i v_i x_i .
```

Indeed $u$ counts the data mask plus the weight-one register bit and the first payload. Before complementation the sum of coefficients was $`u-2-2B`$. Each complement contributes half its signed coefficient change in the indicated direction to the constant. Therefore even a tie between several unit entries causes no problem for the first reading.

For later readings take the last kept unit entry as the estimate of $Y$. Its coefficient $v$ determines that payload bit as $`(1+v)/2-v x_Y`$, which is added back to the first form to estimate $z$. When $`C\gt\lambda_1`$ the true $Y$ is the unique smallest unit entry in **current magnitude**. Getting it wrong requires

```math
 S_k\ge MB(C-\lambda_1).
```

This is the exact raw gap against a permanent unit. When $`C=\lambda_1`$, later readings have no weight. No lower bound on the ratio of later to earlier weights is required.

## Error paid on every column

Compute each estimated elementary loss from those column data. For a later payload supply its physical position and complement flag in the row label. For the first step always use the recovered first form directly. For malformed data define missing outputs as zero and clip every estimated loss to $`[0,W]`$. In particular a failure to recover $Y$ cannot change the estimate for the first step.

Let $`H_h,\widehat H_h`$ be actual and estimated total register losses of this stage. On the negative tag both are zero. If $`S_k\ge MBC/8`$, the error is at most $WC$. Below that threshold only the later readings can be wrong, costing at most $`W(C-\lambda_1)`$ in the ambiguity case above. Hence

```math
 |H_h-\widehat H_h|\le \frac{8W}{MB}S_k,\qquad
 |H-\widehat H|\le\epsilon S .
```

The second inequality uses **distinct** highest register bits in the visited stages of a single row. Their losses are disjoint summands of $S$. No summation of costs across rows is used.

For the factor count, each label consists of $`(k,s,q)`$ and one of the first reading, the close or a specified later payload bit and complement flag. Its row coefficient is the corresponding cumulative weight, summed over any repeat uses. Its column value uses only that label and the column's fixed permutations and word. Thus $`\widehat H`$ is a sum of at most

```math
 2n(p+1)(2+2n)
```

nonnegative products, with $`p=n-d-m-tr=O(\log n)`$ spare bits. Without pins use $p=0$ in the count. In particular the labels do not name the path, layout, first payload, mask or optimizer.

On both tags together $S$ uses $`p_Z`$ nonnegative products by the lift multiplier identities at all prices, with one preimage per column. Apply (8) to $`D=S+\widehat H`$. We get

```math
 \tau_+(S+H)\le p_Z+2n(p+1)(2+2n)+1 .
```

For every actual column decompose its point once into an old negative point, a point of $Z$ and on the positive side a target point. Express the latter two by convex combinations of the generating labels, independently of the row. Applying these combinations preserves every atom and its cost. The old point also uses one fixed combination of old vertices. Add the old negative and any target pin terms by subadditivity to obtain (7). A supplied lift with $a$ inequalities suffices for $`S^0`$ by duality. No new physical lift for the full positive body has been inferred. If only testing pin-winning diagonals, omit the pin term first. Restoring it increases only crosses, which increases energy and enlarges the set of dominated products in (3).

The same addition can be used on the [spare-bit stress](pins.md). Increase $M$ if necessary to cover the old single readings there. For a sibling, the directions $`E_{ki}\pm E_{kj}/B`$ with $k,j$ the highest two bits and $i$ a differing data index have a strict reversal of magnitude at least $`B/2`$ on one sign, even with complements. Both are present as permutahedron differences. The sharper uniform-pin segments may be added last, choosing their width scale after the permutahedra. In (7) they can be counted with the old negative body, costing only their extra $`O(n^2)`$ inequalities. Total overhead remains $`O(D\log D)`$ on both lifts. A hypothetical pair of benchmark size is still under the cap eventually. For a point as the starting body the old term vanishes, giving an unconditional stressed example for the certificate ceiling. The positive lift might be expensive.

## Comparison and verification

[JOINT's path argument](../pr-joint/path.md) at `60067bfc060b26f3dc9fa486c4ef8b1640997756` bounds **exact** nonnegative rank for a family tied to a single path. The [branching extension](../pr-joint/branching.md) at `a9da4d55c86911efaf788f5bfebdb8fd2827bfe5` obtains low exact rank for histories with restricted mask subcubes and a budget of exceptional stages. Here every path and layout is available together, with arbitrary legal weights and complements. The residual in (8) prevents drawing that rank conclusion from this proof. Prices outside the register family need their own comparison. In particular the full facet and generating-list converse does not follow from this row list.

[Atoms.lean](Atoms.lean) verifies the weighted atom implication for energy, in unnormalized form, and the scalar residual estimate. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [Exact checks](rankings.py) compare 82,944 local evaluations for a four-bit register, two potentially active data bits, two payloads, both signs of an earlier spare score or a tie, and all active complements. They include 6,144 later ambiguities below the first error threshold. The experiment checks a restricted bank and a finite set of orders, weights and words. The geometry, rank-order decoding, error summation, product count and application of (8) are hand proofs. No independent review or priority claim.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-energy
python3 -B "$d/rankings.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Atoms.lean")
node graph/github_math.cjs "$d/joined.md"
```
