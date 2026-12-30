# A second-layer obstruction independent of the first-layer groups

Use [the same product, sphere and physical counts](incidence.md), with **no restrictions on the first gaps' flag dependence**. Even groups containing all rows are allowed, with any overlap. We measure what changes in visible second comparisons while one row is held intact. Arbitrary signed cancellations are allowed.

## 1. Test and bounds

Fix an open relative ball $Q$ within one table orthant on which all pure table computations are affine. Its tangent space $V$ has dimension $`d=n^2-1`$. Use $z$ for displacement from its center. After expanding affine bypasses the two layers and outputs have the form

```math
\begin{aligned}
 h_i&=[f_i(B)+v_i(z)]_+,\\[0pt]
 y_s&=g_s(B)+w_s(z)+\sum_i C_{si}h_i,\qquad H_s=[y_s]_+,\\[0pt]
 T_{jb}&=p_{jb}(B)+u_{jb}(z)+\sum_i A_{jb,i}h_i+\sum_s D_{jb,s}H_s .
\end{aligned}
```

The flag terms are continuous piecewise affine. The table forms are linear on $V$. Call $s$ visible to row $j$ if $`D_{jb,s}\ne0`$ for some $b$. For each $j$ use the $`n+1`$ faces $`B_j=q`$ with $`q\in\{0,e_1,\ldots,e_n\}`$, all other rows ranging independently over their full boxes and the table over $Q$.

On each visible face classify $`y_s`$ as weakly nonnegative, weakly nonpositive or **changing sign**. For a zero function either weak sign is valid. Let $`U_j\subseteq V^*`$ be the span of all table slopes of $`y_s`$ on those visible faces of $j$ where it changes sign. Include slopes on both sides. At each fixed background use all open affine pieces in the table ball. In particular a sign change with no table dependence on that face costs zero. Set

```math
 E=\sum_{j=1}^n \dim U_j .
```

**Theorem.** For every real $`1\le r\le n`$,

```math
 n(n^2-1)-E\ \le\ 2(1+r)N_1+\frac nr N_2 . \qquad (4)
```

Consequently $`E\le(1-\epsilon)n(n^2-1)`$ for fixed $`\epsilon\gt0`$ forces $`\Omega_\epsilon(n^{5/2})`$ physical gates, by $`r=\sqrt n`$. This includes **weakly fixed signs on each visible face separately**, even with opposite choices forced by two rows for the same gate. It suffices to find one ball with the indicated deficit. Every $`o(n^{5/2})`$ graph must have $`E=n(n^2-1)-o(n^3)`$ on **every** such ball.

If weak signs on the fixed faces can be chosen so that no two different rows have opposite choices for the same gate, the stronger bound $`n(n^2-1)-E\le N_1+N_2`$ holds. Choices may differ among faces of a single row. These conditions are additional hypotheses. The comparison at the end describes their limits.

## 2. Linear equations for one first direction

Ignore the first hinges with $`v_i=0`$ in slope calculations. Group the others by the line $L$ spanned by $`v_i`$, and write $`v_i=\alpha_i l_L`$ for a fixed generator of each line. At a fixed background and away from the first table walls let $`\sigma_i`$ be the indicator that the first gap is positive.

Here is a useful rule for a connected family of backgrounds. Suppose that for constants $`a_i`$ and a fixed table form $u$ the slopes of

```math
 u(z)+\sum_i a_i h_i
```

always lie in a fixed affine space $`\lambda+U`$ on the open table pieces. For every $L$ outside $U$ the scalar

```math
 \sum_{i:v_i\in L,\ v_i\ne0} a_i\alpha_i\sigma_i \qquad (5)
```

is constant over those pieces and all backgrounds. Indeed a genuine break of the partial sum on $L$ would give a section of the ball whose relative interior contains a point away from every nonparallel wall. At that point the jump would be nonzero along $L$ and also in $U$, which is impossible. If the ball is one-dimensional there are no other lines. This gives affinity of the partial sum on the entire ball for each background. Its slope is continuous in the background by evaluating at fixed table points, and takes only finitely many values. Connectedness proves constancy. This adapts [the one-layer argument after (9)](../mf-two-layers/fanout.md) to slopes prescribed modulo a subspace.

Record the following equations in variables $`\theta_i`$ by setting (5), with $`\theta_i`$ in place of $`\sigma_i`$, equal to its measured constant. Each equation records its prescribed row or pair of rows and their words.

* On a face of $j$ choose $`\delta_{s,jq}=1`$ for a nonnegative visible gap, zero for a nonpositive one, resolving ties consistently on that face. Choose zero on changing faces and for invisible gates. In output $`jb`$ replace $`H_s`$ by $`\delta_{s,jq} y_s`$. The resulting table slopes agree with the required slope modulo $`U_j`$. This holds on every open first piece, since one can evaluate away from all further breaks inside it. Apply (5) to this expression on the face, with $`U=U_j`$ and $`a_i=A_{jb,i}+\sum_s D_{jb,s}\delta_{s,jq}C_{si}`$.
* For each visible gap changing sign on this face apply (5) also to $`y_s`$ itself, with $`U=U_j`$, $`\lambda=0`$ and $`a_i=C_{si}`$.
* If two visible fixed faces of **different** rows $`j,k`$ prescribe opposite weak signs for $`y_s`$, that gap vanishes on their entire intersection. Apply (5) there to $`y_s`$, with $`U=0`$ and $`\lambda=0`$.

All the background sets used here are connected. In particular the intersection in the last step has independent remaining flags. For any line, every collection of equations with pairwise disjoint row sets has a simultaneous solution. Impose the indicated words together, choose any remaining flags and take a point of the ball off the finitely many first walls with nonzero table form. Its genuine first signs solve all those equations. This property requires no independence of the gates.

## 3. Choose common references and count the exceptions

For each line separately take a maximal family of equations having linearly independent left sides and pairwise disjoint row sets. Mark for that line the rows of the chosen equations. Take any vector $`\theta`$ on its first gates satisfying the family, possible by the preceding paragraph. Every equation using only unmarked rows is satisfied as well. Its left side lies in the span by maximality, and its constant is the same linear combination of the chosen constants by joint solvability with the family. This includes equations with zero left side.

Use these references on all lines, taking zero on table-independent first gates. Let $`S_j`$ be the span of the lines marking $j$. A line can mark at most twice the number of its first gates, so

```math
 \sum_j\dim S_j\le 2N_1 .
```

Different lines need not use signs from a single input. Define common table forms

```math
 z_s^*=w_s+\sum_i C_{si}\theta_i v_i,\qquad
 u_{jb}^*=u_{jb}+\sum_i A_{jb,i}\theta_i v_i .
```

For each row $j$ the prescribed output slope on $q$ agrees modulo $`U_j+S_j`$ with

```math
 u_{jb}^*+\sum_s D_{jb,s}\delta_{s,jq} z_s^* . \qquad (6)
```

Indeed all line contributions outside the two exceptional spaces satisfy the first set of equations. Each gate changing sign on **any** visible face of $j$ has $`z_s^*\in U_j+S_j`$ by the second set. A pair of opposite fixed faces gives $`z_s^*\in S_j+S_k`$ by the third set, since the true gap slope there is zero.

Let $`J_s`$ consist of the rows seeing $s$ with all their faces fixed for this gate and with both choices occurring as the word varies. Taking differences of (6) from the zero word to the unit words gives

```math
 V^*=U_j+S_j+\mathop{\mathrm{span}}\nolimits\{z_s^*:j\in J_s\},
 \qquad
 z_s^*\in S_j+S_k\quad(j,k\in J_s,\ j\ne k). \qquad (7)
```

For the first equality the required differences across $`a,b`$ span all coordinate forms on $V$. For the second, choose opposite faces at the two rows. If opposite choices across rows never occur, no pair equations were needed and $`\sum_j\dim S_j\le N_1`$. Every $`J_s`$ then has size at most one, proving the stronger bound.

## 4. Pay for a shared reference only once

Include each row in a set $R$ independently with probability $`\rho=r/n`$. For any row $j$ all terms of (7) with $`(J_s\setminus\{j\})\cap R\ne\varnothing`$ belong to $`S_j+\sum_{k\in R}S_k`$. The sum over rows of the dimension allowances for the marked spaces is at most

```math
 \sum_j\dim S_j+n\sum_{k\in R}\dim S_k .
```

Its expectation is at most $`2(1+r)N_1`$. For $`t=|J_s|\ge1`$ the expected number of remaining charges for this gate is

```math
 t(1-\rho)^{t-1}\le\sum_{i=0}^{t-1}(1-\rho)^i\le 1/\rho .
```

Taking expectations in the dimension bound from (7) proves (4). All reuse, including several second gates reading all first hinges, is charged by distinct physical gates. No sample is used in the computation.

## 5. When the hypotheses hold

A sufficient condition for the **cubic** bound is the following. At every fixed background on every tested face, on each open first chamber in $Q$, the visible second gaps have nonzero table slopes, pairwise nonparallel and parallel to no nonzero first form. A visible second gap cannot vanish inside that chamber. Otherwise an output seeing it has an uncancelled break on a relatively open part of its section. For fixed flags the remaining zero set lies on first walls, where it is contained in finitely many sections of codimension at least two, by taking closures of the adjacent chambers and using nonparallelism. Two points off those sections can be joined avoiding them inside the ball, for instance through a generic intermediate point. Thus the sign is weakly fixed over the ball, and strict somewhere. The sets of backgrounds admitting positive and negative values are open, disjoint and cover the face's flag domain. Connectedness fixes the sign across backgrounds. Opposite choices across two rows would force a zero function at their common backgrounds. This is excluded by the nonzero slope hypothesis. This sufficient condition uses local isolation of a break as in [Dereich and Kassing, Lemma 3.1(i)](https://arxiv.org/pdf/2108.05643#page=5) for shallow ReLU representations. No nondegeneracy condition is needed for (4).

Opposite choices are possible even in an exact product. Pair rows and take one bit $`x,y`$ from each of the two rows at the same inner coordinate, with real entry $`z_0\in[-1,1]`$. Let $`t=(z_0+1)/2`$. Form a first hinge $`[t+1-x-y]_+`$ and a common second gap $`g=t-[t+1-x-y]_+`$. Return to row $x$ the quantity

```math
 2\big([g]_+ + [t-y-2(1-x)]_+\big)-x
```

and symmetrically to row $y$. Use the private hinges in layer one. When $`x=0`$ the gap is nonpositive and both terms vanish. When $`x=1`$ the gap is nonnegative and the two terms sum to $t$. Thus this gives $`xz_0`$ whenever required. Swapping the roles gives the other answer. The gap is zero at the opposite prescriptions, and takes strict signs on equal pairs for interior $t$. Summing over inner coordinates gives the product for even order with four physical hinges per pair and table position. No common choice works for the shared hinge. The two-row groups are small.

## 6. Cancellations and the remaining hypothesis

The raw $E$ can be made full at quadratic cost on top of any graph. At each table entry take the first hinge $`[t+1]_+`$ and $`u=[t+1]_+-1-\max(B_{11},B_{21})`$. Add $`[u]_+-[-u]_+-u`$ to every output. Both second hinges change sign on every zero-row face within any such table ball, as the other available flag ranges from zero to one. The table directions span $`V^*`$. The addition is identically zero and uses at most $`3n^2+1`$ gates. This is a failure of the raw diagnostic, with no saving in product cost.

One can use (4) **after taking signed sums** as follows. For each $j$ designate any subset $`P_j`$ of the visible gates. Choose constants $`c_{jbs}`$ independent of the word for $`s\in P_j`$. Include in $`U_j`$ all table slopes on all tested faces of $j$ of each combined residual

```math
 \sum_{s\in P_j} (D_{jb,s}H_s-c_{jbs}y_s) .
```

Only for visible gates **outside** $`P_j`$ include the original changing-face slopes. With this revised $E$ the same inequality (4) holds. To see this, replace the designated contributions to row $j$ by $`\sum_{s\in P_j}c_{jbs}y_s`$. This alters only the affine bypass and first coefficients for that row, and preserves the target slopes modulo the revised $`U_j`$. Now apply §§2–4 with the designated gates invisible to that row. Word differences cancel the modified common bypass in (6). The inserted pair above costs zero in this test by taking the pair together and subtracting $u$. One can minimize over the choices on each row.

Neither observation limit on the first layer nor small gate count has here been shown to force a deficit in this revised $E$. In particular a method using many changes of second signs on intact faces through varying first clips still has to be addressed.

## 7. Verification

[Reference.lean](Reference.lean) proves the common reference lemma of §3 for arbitrary real linear equations with at most $b$ labels each, marking at most $b$ times the dimension many labels. It implements the selection by decreasing the dimension of the homogeneous solution space whenever a new disjoint equation fails. Take $`b=2`$ here, or $`b=1`$ without pair constraints. Lean 4.19 at trust zero with warnings fatal reported only `propext`, `Classical.choice` and `Quot.sound`. Derivation of the equations, projections, probability and the graph applications are by hand.

Run `python3 -B faces.py`. [The exact tests](faces.py) check 324 intact scalar results, 81 examples with $`x+y=1`$, and the cancelling pair on all triples on the eighth grid. They enumerate all row samples through order nine for 128 different size and probability cases in §4.
