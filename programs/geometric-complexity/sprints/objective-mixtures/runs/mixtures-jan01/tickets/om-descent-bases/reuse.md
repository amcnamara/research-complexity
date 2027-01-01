# One copy below exponentially many changes of base

**DESCENT · [faces](../../../../../../OBLIGATIONS.md) · conditional barrier.** Start with **any** negative lift of size $a$ and width $b$ for the [full joint table](../../../../MODEL.md). If the target rank is minimal on each full optimizer cell, the construction preserves that property. For $`m=\lfloor r/3\rfloor\ge3`$ split $m$ indices into $L$ nonempty ordered groups. One redesign on the same bits has costs

```math
           a'\le (L+1)a+O(D),\qquad b'\le (L+1)b+O(D).                    \qquad(1)
```

Below one parent it has $`2^m`$ disjoint winning faces at the ends of depth $L$ paths. Each step **excludes the old base** and ties a new cube with different complementary pairs. Each leaf keeps $m$ free bits. After relabeling, all leaves use the **same physical inequalities, preimages in the last lift and joint factors** for every further sufficiently small perturbation. This includes every word and every vertex of the surviving face, even when it loses. The global count includes all other losses and ties too.

With minimal full-cell rank, an additional refinement forces $`2^m`$ distinct rays among the actual local bases, for **every** choice of those bases. Thus [the four-way obstruction](faces.md) can require real splits while the costs of the subsequent tests overlap completely. The claim concerns a specified tree of restrictions. It supplies no initial polynomial witness.

## Notation and prices

Use label-pair frequencies $`y_e`$, $`e\in\binom{[3r]}2`$, with $d$ such pairs. Each single frequency is its incident sum divided by $`r-1`$ and the total pair sum is $`\binom r2`$. The four direct losses are $`\binom j2,g(j),j+\binom j2,\binom j2`$ in mode order, with $`g(j)=(j-1)(j-2)/2`$. Thus $`G_y(x)=b(x)\cdot y`$, equivariantly under label swaps. For mode $`(s,t)`$ and label bits $`v_i`$, each coefficient
```math
 b_{ij}(x)=\frac{2t(1-s)}{r(r-1)}+\frac{(s-t)(v_i+v_j)}{r-1}+v_i v_j
```
depends only on the mode and those two bits. The zero word wins. Pair columns occur in the first mode and are independent. In a zero combination, exchanging two labels makes the sums of their coefficient differences zero on all $`(r-1)`$-sets of other labels. Another exchange makes the differences constant, hence zero. All coefficients then coincide and vanish.

Write the original negative body in these readings as $Q$, with support $`h_Q(y)`$. Every reading has an ambient representative and we use one linear section. Projection costs nothing. Use an old vertex over each image vertex, preserving deficits and the full-cell hypothesis. For repeated prices one can fix a representative mixture per frequency vector. The [one-way comparison and fixed-order limitation](../om-descent/descent.md#entry-from-the-direct-model) are unchanged.

## A single step

Work from the last group backwards. The inner body $R$ starts as $Q$. In this step there are $t$ disjoint pairs of labels to swap. Later groups are disjoint from these. Let $`\alpha`$ be the sum of single frequencies on all labels in current and later swap pairs. Inductively $`|h_R(y)-h_Q(y)|`$ is bounded by a constant times the later sum. Choose $B$ larger than one, that constant and the absolute coordinates of all points of $R$ and all $`b(x)`$. Constants need no bit bound. Write

```math
 U=Bd\alpha,\quad M=160tBd,\quad s_i=p_{i,0}-p_{i,1},\quad \delta_i=|s_i|,\quad A=M\sum_i\delta_i,\quad l=M\min_i\delta_i .
```

Here $`p_{i,j}`$ are the two single frequencies in current pair $i$. Let $`z_i=1_{s_i\lt0}`$ and let $`\pi_z`$ swap exactly these pairs. Put $`\hat y=\pi_z y`$. Only slots touching the current pairs move, each with frequency at most $`\alpha`$. Hence

```math
     |h_R(\hat y)-h_Q(y)|\le 3U .                                      \qquad(2)
```

Take the convex hull of two polytopes of readings.

**First polytope.** Use $`Q+W`$, with $`h_W=A+32U-l`$. Take scores $`32U+M\sum_i v_i s_i`$ with $`|v_i|\le \rho_i\le1`$ and $`\sum_i\rho_i\le t-1`$. Dropping a smallest magnitude gives the support.

**Second polytope.** Use **one** $`q\in R`$, variables $`T_i\in[0,1]`$ and output $w$. Its reading is
```math
                P_y=M\sum_i (1-2T_i)s_i + w\cdot y .
```
For each slot $e$ let $`I_e`$ be the at most two current swaps touching it. If it is empty, impose $`w_e=q_e`$. Otherwise use $`|w_e|\le B`$ and for all patterns $`\eta`$ on $`I_e`$ impose
```math
        |w_e-(\pi_\eta q)_e|\le 3B\sum_{i\in I_e}|T_i-\eta_i| .           \qquad(3)
```
The right side is affine. Every integral $T$ permits exactly $`w=\pi_T q`$.

Call the total support $H$, put $`H_*=A+h_R(\hat y)`$, and $`D_i=|T_i-z_i|`$. Integral $`T=z`$ gives $`H\ge H_*`$. On the whole second polytope (3) gives
```math
 P_y\le H_*-\sum_i\left(2M\delta_i-3B\sum_{e:i\in I_e} y_e\right)D_i\le H_*+6U . \qquad(4)
```

The first support lies between $`H_*+29U-l`$ and $`H_*+35U-l`$ by (2). For $`U\gt0`$ and $`2l\le7U`$ it strictly dominates. For $`2l\gt7U`$ the second polytope attains its own maximum only at $`T=z`$, with $q$ winning at $`\hat y`$. In the **open region** $`l\gt40U`$ it wins strictly over the first. At $`U=0`$ both supports equal $`h_Q(y)`$ and every choice in the second polytope scores $`q\cdot y`$. These estimates also give $`0\le H-h_Q\le(M+40Bd)\alpha`$, proving the inductive bound for the next step.

Every vertex cell from the first polytope lies in a cell of $Q$ by a fixed decomposition. For a full cell from the second, fix one preimage. It wins somewhere with $`U\gt0`$, so $T$ is integral. Throughout that cell the fixed $q$ wins on the prices relabeled by this same $T$, including at $`U=0`$. The image of a full cell under this permutation affinely spans the simplex. Thus full cells inherit independent target bases from the respective full cells, using the corresponding word permutation. No equality of ranks on smaller restrictions is needed.

The lift costs the two input lifts plus $`O(t+|\{e:I_e\ne\varnothing\}|)`$. Use two nonnegative mixing weights summing to one and homogenize each system with its weight. A zero weight allows recession directions only, of zero output since each projected polytope is bounded. This includes unbounded fibers and free equations.

## One fixed dictionary, including fractional losers

Separate the columns by the two polytopes, using one fixed source per output vertex and extending functions by zero on the other block. For a first-block vertex fix its decomposition into vertices of $Q$ and $W$. Take the old joint factors, the slacks of a fixed lift preimage on $W$ with optimal row multipliers, and one indicator for the nonnegative difference $`H-h_Q-h_W`$.

For every second-block vertex fix $`T,q,w`$ once. Round each $`T_i`$ to a nearest bit $`u_i`$ with ties fixed. Use the **same inner dictionary** on row $`\hat y`$ and column $`(\pi_u x,q)`$. A nonvertex $q$ uses fixed convex coefficients. This first payment is
```math
                  G_{\hat y}(\pi_u x)+h_R(\hat y)-q\cdot\hat y .
```
It remains to pay the exact difference, even when a fractional point loses. Define
```math
 \Delta_e=(\pi_z q)_e-w_e+b_e(x)-b_e(\pi_z\pi_u x),\qquad E_i=7B\sum_{e:i\in I_e}y_e,\qquad p'_i=2M\delta_i-E_i .
```
The last two word coefficients agree unless a touched bit rounds differently from $z$, in which case the corresponding $`D_i\ge1/2`$. By (3) the following bracket is nonnegative. Add
```math
             \sum_{e:I_e\ne\varnothing} y_e\left[\Delta_e+7B\sum_{i\in I_e}D_i\right]. \qquad(5)
```
For each slot the bracket is a **fixed column function** once the at most two touched bits of $z$ are specified. Use at most four functions per slot with the row selecting its own pattern. Untouched differences are zero.

Writing $`v_+=\max(v,0)`$, finally add
```math
 \sum_i\big[(p'_i)_+D_i+(-p'_i)_+(1-D_i)\big]
       +\left[H-H_*-\sum_i(-p'_i)_+\right].                             \qquad(6)
```
Use four functions per pair according to the two options for $`z_i`$, then a single constant. The last bracket is nonnegative. If a coefficient $`p'_i`$ is negative, then $`2l\lt7U`$, the first support exceeds $`H_*+25U`$ and $`\sum_i E_i\le14U`$. Otherwise use $`H\ge H_*`$.

The first sum in (6) equals $`\sum_i p'_iD_i+\sum_i(-p'_i)_+`$. This cancels the reserve in (6) and the $`E_iD_i`$ charges in (5). The word difference in (5) corrects exactly from $`G_{\hat y}(\pi_u x)`$ to $`G_y(x)`$. The remaining terms give $`H-P_y`$. Thus the dictionary works on all mixtures, with all ties and losses. No constraint is placed on signed kernel corrections of the input. If $f$ slots are touched, this step adds at most $`5t+10f+3`$ inequalities and $`7t+4f+3`$ factors beyond the two inputs. Each slot is touched in at most two steps, once per endpoint. Summing these extras gives $`O(D)`$, with one original copy per step plus the final inner copy. This proves (1).

## Exactly which payments recur

Inside $`l\gt40U`$ the winning face is the translated relabeling of $`R^{\hat y}`$. Here the superscript denotes the price in pair coordinates. This is an affine isomorphism since the map on the whole slice $`T=z`$ is translation plus a permutation. Faces for different patterns are disjoint. A common point would have a fixed preimage that had to use both patterns. At a vertex of the winning face the input point $q$ is a vertex. For **all** further prices in this region with the same pattern, keep these vertices even if they lose. Both (5) and (6) vanish on these columns. The joint factors left on them are exactly the inner factors, up to the word permutation.

In the physical lift choose the unused first block zero, the second weight one, $`T=z`$, $`w=\pi_z q`$, and the same fixed inner preimage of $q$ for every copy. A negative certificate on this second block is
```math
 H-P_y=h_R(\hat y)-q\cdot\hat y+
 \sum_{e:I_e\ne\varnothing} y_e\left[(\pi_z q)_e-w_e+3B\sum_{i\in I_e}D_i\right]
 +\sum_i\left(2M\delta_i-3B\sum_{e:i\in I_e}y_e\right)D_i .
```
The last two sums use (3) and the tag bounds with nonnegative multipliers. They vanish throughout that fixed slice. The first term uses exactly the same inner lift multipliers for the same relabeled price. Homogenize this identity and the first-block certificate, adding the difference of supports times the first weight. Thus further winning subfaces of the retained slice are distinguished on the **same inner indices**. The nonmatching inequalities of (3) are strict there and need no payment. This comparison uses actual common preimages in the inner block, even across different paths.

## A tree where each step loses the base

Take $m$ triples of labels $`a_i^0,a_i^1,c_i`$, two pins fixed on and all other labels fixed off. There are at least $`r+2`$ zero fillers. Use mode $`(0,1)`$. Initially the triples are free and their base is all off. The initial mask consists of both pins padded by zeros. At a group of size $t$ use the first two labels of each triple as its swap pair. For every pattern $z$ take this distribution, padding every mask to size $r$ by the same ordered zero pool.

* Weight $`3/4`$ on both pins together with the $t$ labels $`a_i^{z_i}`$.
* Weight $`1/(8t)`$ on each pair $`a_i^{1-z_i},c_i`$ alone and again with the first pin.

Mix a sufficiently small fraction $`\epsilon\gt0`$ of it into the preceding row. Among the old displayed ties exactly the words with
```math
       a_i^{z_i}=0,\qquad a_i^{1-z_i}=x_i,\qquad c_i=1-x_i
```
survive for this group. The two pins force the zeros. The other two masks force exactly one hit in the remaining pair. The previous all-off choice really loses. The new group has $`\delta_i\ge\epsilon/2`$, $`\alpha\le t\epsilon`$, so $`l\gt40U`$. Previous strict regions persist by continuity, and a common small step keeps all previous strict vertex losses at all finitely many nodes. Every new winning face lies in its parent. The swaps commute across groups. After applying the selected swaps, the rows of every path at a given depth agree. All future groups see zero tag frequencies until reached.

At each leaf we therefore retain one copy of the **same** original winning face. All sufficiently small continuations of the canonical leaf, transported by the chosen swaps, keep the strict regions. This includes [the complementary tests](faces.md) with private zero replacements for all $2m$ literals and enough further zeros to reach size $r$. In the rank-minimal case the four even labels on any three bits cannot share a winner. The split of these tests and every further split are paid in parallel by the same inner block.

## The generators really do change

At each leaf set all $`x_i=1`$ and call the resulting active label set $V$. Refine by an arbitrarily small positive average over **all** masks hitting $V$ once or twice. All preceding masks are tight there. Use generic weights as in [the intersection proof](faces.md). Choose one canonical refinement and its relabelings, avoiding the finite union of exceptional proper ties for all these choices. The strict regions persist. Every width $d$ basis on every incident full cell must include the ray $`g(|A\cap V|)`$ on the original masks $A$.

Indeed each generator used for this word is a quadratic on the mask layer vanishing on all those tight masks. Express it using pair coefficients. Exchanging two labels outside $V$ gives a linear sum of differences over the other $`r-1`$ positions. This vanishes for one and two hits. Swapping within each class in the one-hit lists makes the differences constant inside and outside $V$. This is possible since $`|V|\ge2`$ and there are at least $`r+2`$ outsiders. The two hit counts then make both constants zero. Hence all outsiders are interchangeable. Averaging over their permutations leaves a quadratic on the membership bits of $V$, since the number of needed outsiders is affine. Evaluating at singletons and pairs shows it is its constant times $`g(|A\cap V|)`$. The scalar is nonnegative by positivity on the full cell, and at least one is positive. Distinct patterns have distinct rays by testing a differing singleton padded with common zeros. There are at least $`2^m/d`$ different bases. This conclusion uses the actual independent generators of each full cell, with no compatibility condition between cells.

**Decision.** Neither the distinct forced generators nor the disjoint sibling faces justify multiplying the cost of later tests along these paths. This works at counting order for fixed $L$ if the input already has that order and rank property. The [independently checked local result](../om-check-local/review.md) also supplies polynomial negative size and minimal local rank without a joint budget, giving an unconditional example for the negative side alone. The [checked GROUP transfer](../om-check-regions/review.md) gives the latter property only at a changed polynomial budget in general. The [simultaneous kernel ranks](../om-check-ranks/review.md) still concern a single row. No proof excludes a polynomial input or bounds sharing for next tests that cannot be identified by these permutations. [Verification and comparison](checks.md) separate the dependencies and replay.
