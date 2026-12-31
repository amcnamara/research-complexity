# A common mixture test with an explicit charge for earlier rows

**Structural sign and support test · [Recourse](../../../../../../OBLIGATIONS.md) · Open.** One payload price works against every mask on the full tree, even if the order, translation and preimages respond to that price. On a single path, the rank of the changes on the newly paying rows plus the rank needed to make the original reference respect earlier zeros is $`\Omega(m/\log n)`$ at polynomial cost. The two ranks can be charged on disjoint sets of physical rows. This is a necessary condition. It does not provide $`ptm`$ disjoint positions.

## Columns chosen before branching

Use the [prefix setup](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678`, with $`p=t=m=\lfloor n/3\rfloor`$ and $`k=m-1\ge1`$. Fix arbitrary real lifts of $Q$ and $`R=C_n+Q`$, with $a,b$ physical rows, free equations, affine outputs and possibly unbounded fibers. The root target has one selector and zero spares. The preimage of its positive face has direction space $`L_0`$ and physical slack differential $S$. Use a generic root exposure as in the prefix setup. Consider the root, any prefix, or any terminal face of the full selector tree in any order. At such a node $v$ let $`L_v`$ be the positive lifted direction space, and $`J_v`$ the rows tight there. We use
```math
 L_v=L_0\cap\ker S_{J_v},\qquad
 R_v=C_v+Q_v,\qquad \mathrm{dir}(Q_v)\subseteq\mathrm{dir}(C_v).       \qquad (1)
```
The usual generic refinement at the end of each mask suffices, including after [the calibrated refinements](../sf-partners/partners.md) at `685f7000f5c69513b38eae2ef209f0b33ed728cd`. Use completed masks as nodes in that case.

Number the payload bits from zero through $k$. Fix the selector and controls to any compatible word. For each $`B\subseteq[k]`$ give weight one half to the payload $`(0,\mathbf1_B)`$ and one half to its full complement. Call the resulting target point $`c_B`$. One may also average the compatible words by any one common law for all $B$. The payload singles are all $`1/2`$. Thus
```math
          d_B=c_B-c_\varnothing
```
has only payload-pair coordinates, independent of the node, label, controls and common law. **One list of output differences is fixed before any branching.** The base point itself changes. A mixture with a positive weight on a violating word cannot remain in a later face, as in [the common-direction proof](directions.md) at `439aeace4d577706d65e561d24eeba784484f50d`.

For every nonempty $`A\subseteq[k]`$ use the loss
```math
 W_A=\left(1-\sum_{i\in A}(1-z_0z_i)/2\right)^2,\qquad z_i=1-2y_i.
```
Expand on words using $`z_0^2=z_i^2=1`$. This gives an affine reading of singles and pair products. Its minimum is zero on every indicated target face since the payload is free. Both complementary words have value
```math
                   H_A(B)=(1-|A\cap B|)^2.                             \qquad (2)
```
This is a direct special section. It uses the shifted rank input of [the earlier section](../sf-mix/sections.md) but requires no assumption about preserving preimages supplied by that theorem.

Fix a list of $`N\ge1`$ reference tables before choosing $A$. Each is $`B\mapsto S T_B`$ with $`T_B\in L_0`$ projecting to $`d_B`$. For example take any one set of actual preimage differences at a fixed root translation. Denote the scalar row functions in a selected table by $`g_i`$. Only the displayed differences must agree.

## Choices after the price

For a price $A$, take any node $v$, any compatible common law, and one $`q\in Q_v`$ minimizing the linear part of $`W_A`$ on that face. Choose arbitrary preimages $`y_B`$ over the actual mixtures $`q+c_B`$, allowing a fresh choice even at coincident outputs. Define
```math
 f_i(B)=s_i(y_B)-s_i(y_\varnothing).
```
Take any optimal nonnegative multiplier $`\lambda`$ for the price on the positive lifted face. It can omit the identically tight rows by setting their coefficients to zero. Write $I$ for its remaining support. By additivity and duality,
```math
 \sum_{i\in I}\lambda_i s_i(y_B)=H_A(B).                                \qquad (3)
```
The same coefficients give the whole price on the lifted parent at $v$. Every row of $I$ is newly tight at the payload exposure, since it is tight on every winning preimage and was not identically tight at $v$.

Choose any reference in the original list. Put
```math
 U=\mathrm{span}\{g_i:i\in J_v\},\qquad e=\dim U,\qquad\space
 r=\dim\big((U+\mathrm{span}\{f_i-g_i:i\in I\})/U\big).              \qquad (4)
```
There is also a version counting only physical rows that pay strictly on the chosen columns. Delete from $I$ any entries with $`s_i(y_B)=0`$ throughout, and add their $`g_i`$ to $U$. Use (4) with that convention throughout. Their changes equal $`-g_i`$, so $`e+r`$ is unchanged.

For any integer $`d\ge1`$, the number of nonempty prices admitting **any** such choices with $`1+e+r\le d`$ is at most
```math
 2^k-1-\max\{0,2^{k/16}-1-N(b+1)^d(1+4b(d+1)(k+1)^2)^{d+1}\}.         \qquad (5)
```
In particular if $`b\le n^3`$ and $`\log_2 N=o(m)`$, there is one $A$ with $`e+r=\Omega(m/\log n)`$ simultaneously for every choice above. This follows by taking $d$ a sufficiently small constant times $`m/\log_2 n`$, rounded down. An independent basis for $U$ uses $e$ distinct early or deleted rows, and $r$ independent classes require $r$ distinct rows still in $I$. These are different physical positions. No assumption bounds the number of labels using any one position.

## Proof of the sign test

The differences of the actual lifts and the reference directions need not agree on earlier zeros. But $`\sum_{i\in I}\lambda_i(f_i-g_i)`$ belongs to $U$. Indeed the linear functional given by the multiplier minus the output reading of $`W_A`$ is zero on $`L_v`$. By (1) its restriction to $`L_0`$ is a linear combination of the earlier slack readings. Apply this relation to all $`T_B`$. At the actual columns the price difference is exactly the reading on $`d_B`$. For the deletion convention the omitted differences are already in $U$.

The classes of $`f_i-g_i`$ modulo $U$ thus have a positive dependence with weights $`\lambda_i`$. By the [minimal support argument](circuits.md#why-a-short-dependence-can-be-combined-with-other-payments) at `eeb4e5807b341e9c669e870a66f6f60945b5a80e` decompose these weights into at most $b$ nonnegative groups on at most $`r+1`$ indices each, cancelling separately modulo $U$. For a group's weights $`\theta`$ the entire payment function is
```math
        B\longmapsto \sum_i\theta_i s_i(y_B)
        =\sum_i\theta_i s_i(y_\varnothing)+\sum_i\theta_i g_i(B)+u(B)
        \quad\text{with }u\in U.
```
It is nonnegative and bounded by $`(k+1)^2`$ by (3). It lies in the span of the constant and at most $`r+1+e`$ rows of **one of the fixed tables**. Here we use a basis of $U$ from those same rows. It is immaterial how many histories give the same span. The whole group must use the same column at each $B$. A price-specific interpolation on arbitrary signed entries without (3) would give no lower bound.

For every price admitting the small bound pick one such witness. Across all these choices at most $`N(b+1)^d`$ spaces are used. The [grid interpolation proof](circuits.md#turning-these-spaces-into-an-exact-shifted-rank-test) gives at most $`(1+4b(d+1)(k+1)^2)^{d+1}`$ nonnegative functions per space, with at most $`1/4`$ total added shift per price. Fill out the shift to one and the empty price with one constant function. For every nonempty price without the small bound, allow one additional function, its own $`H_A+1`$. This gives an exact nonnegative factorization of the full shifted table. Its [reviewed rank bound](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) at `b68593cc3391d01059190648b0045c729fdae37e` is $`2^{k/16}`$ by [Braun and Pokutta, revision 5, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14). Rearranging proves (5).

## Actual payment and nested revisions

With the undeleted support, positive payment by every row in $I$ can also be observed at a **single** additional actual column. Take a relative interior target mixture at $v$ and the same $q$. Its sum is relatively interior in $`R_v`$ by (1), since the target neighborhood translates inside the sum and spans its affine hull. Choose a relative interior preimage, by extending a segment from the output of a relative interior lifted point and interpolating. Its slacks are positive on all of $I$. This additional observation may be fixed together with the other preimages. It is unnecessary for the deletion version. Payment on this column alone does not imply a nonzero difference on the complementary words.

Suppose a reference is changed successively on a nested sequence of nodes, always projecting to the same $`d_B`$ and lying in the current lifted direction space. Measure changes using the **net** table from the starting reference to the chosen compatible reference at $v$. Its rank is at least $e$ in the undeleted convention, by restriction to the earlier rows. This also lower-bounds the rank required in the horizontal stack of revisions. If the final table of actual differences is used, its net change from the original reference has rank at least $`e+r`$ on the earlier and multiplier rows together, by (4). This last assertion includes the deletion version. The rank of an intermediate revision must not be added a second time after cancellation.

If one first fixes $v$ and then picks a reference inside $`L_v`$ before choosing the payload price, one can take $`e=0`$ in the undeleted version. This forces the full rank charge on the newly tight support alone, with a price that can now depend on $v$. Requiring one price before selecting the node instead needs the earlier-row term. A different reference chosen freely after seeing the price is outside (5).

## One translation with the original opposite-word pivots

The following accounting keeps all $`ptm`$ original tests. Fix a full tree, and for each terminal $`\sigma`$ fix one compatible label and one reference $`g^\sigma`$ in that terminal's lifted direction space. Both may be chosen after the path is known, before its payload price. For each terminal use (5) with the one compatible reference to choose a price $`A_\sigma`$. These prices may differ across terminals. Take a winning vertex $`q_\sigma`$ of the terminal negative face, hence an original vertex of $Q$.

Fix **one** lift of every translated word for all negative vertices, shared across every price. These choices may even follow the tests since the support bound is uniform. Let $`F_\sigma`$ be the matrix of unit-payload slack differences at $`q_\sigma`$ on all labels and control words in the [reviewed parent](../sf-residual/proof.md) at `f06d6b72acf956fde53a312a6ce743da235c142e`. On the designated matching label use the averages of those same lifted words and their payload complements for the extra columns in (2). This gives a matrix $`P_\sigma`$ of differences from the empty-set column. In particular the unit words in the averages have their original preimages. No law on the opposite words was changed.

Take any comparison $`G_\sigma`$ with the parent's endpoint zeros and fixed row menus of dimensions $`d_i`$ and sizes $`L_i`$. Write $J$ for the union of the earlier newly tight mask rows on this path. Set
```math
     Z_\sigma=[\, F_\sigma-G_\sigma\ \mid\ P_\sigma-g^\sigma\,].
```
On the right block, the $J$ rows vanish. The new multiplier rows read rank at least $`c m/\log_2 n`$ there by (5) for an absolute $`c\gt0`$ and $`b\le n^3`$. Hence
```math
 \mathrm{rank}\,Z_\sigma\ge\space
 \mathrm{rank}\big((F_\sigma-G_\sigma)[J,:]\big)+c m/\log_2 n.
```
Indeed independent earlier rows remain independent on the left, and restriction to the right first separates the additional rows. The triangular minor in [the parent, (5)](../sf-residual/proof.md#summing-the-residual-ranks-only-once) uses only $J$ on the left. Taking expectations in its pivot and menu proof with this pathwise restriction gives
```math
 ptm+cpm/\log_2 n\ \le\ p\,\mathbb E\,\mathrm{rank}\, Z_\sigma\space
    +\sum_{i=1}^b\min\{p,25d_i+12\log_2 L_i\}.                          \qquad (6)
```
The [independent verdict](../sf-check-04/review.md) applies to the parent. The extra block, varying price and (6) are hand deductions here. This proves that the new rank can be charged separately on the **same** translation and whole-parent coefficients. It supplies no small-rank presentation. The list of terminal references is not being given to the menu bound for free. It appears only in the extra block, and the rank on the entire concatenation is charged.

All arguments apply anew to both replaced lifts, and after ordinary padding at total cost at most $`a+2b\le2(a+b)`$. The [SYNTH comparison](../sf-common/orders.md) at `af75f881c5ebe3983782bccea817ebe97cb6e00b` follows actual payments at successive calibrated prices. Here the final square uses payload pairs, so its minimizing face need not keep all future payloads. One cannot multiply this test by the number of earlier substeps. In particular the common pair differences have zero selector-payload readings. They do not supply the opposite-word pivots of [the supervisor's prefix proof](../../reports/2026-12-31-100034-prefix-rank.md). Controlling changes on the tests with those pivots, or making enough disjoint charges at successive exposures, remains open. This is an author hand proof.
