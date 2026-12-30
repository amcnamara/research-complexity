# Invisible changes inside a winner's region

**Author deduction.** This gives geometric sufficient conditions for [the actual and combined readings (13)–(15)](repair.md). The graph of switches below is built **inside** regions where the true output gradient stays fixed. It can have edges even when only one physical comparison changes between two formal words, because an identically tied gate can carry an arbitrary choice. These ties need separate accounting.

## One transition

Use [the signed normalization](advantage.md#slots-and-mixed-changes) with gap matrix $`L_0`$ on raw prices, strictly lower triangular matrix $N$, output coefficients $c$ and free output linear term. For a binary word $`\sigma`$ put $`D_\sigma=\mathop{\mathrm{diag}}\nolimits\sigma`$ and

```math
   P_\sigma=(I-D_\sigma N^\top)^{-1},\qquad
   d_i=L_0^\top P_\sigma e_i,\qquad
   r^\tau=c+N^\top\delta^\tau .
```

Thus $`d_i`$ is the substituted gap gradient at $i$ on the first word. Triangular substitution gives, for any pair of words with the same true gradient,

```math
 \begin{aligned}
 \delta^\sigma-\delta^\tau
   &=\sum_i a_i P_\sigma e_i,\qquad a_i=(\sigma_i-\tau_i)r_i^\tau,\\[0pt]
                 0&=\sum_i a_i d_i .                                       \qquad (17)
 \end{aligned}
```

Indeed subtract the two reverse recurrences, move the term with $`D_\sigma N^\top`$ to the left, then take the raw gradient difference. This uses the same triangular inverse on every column of the change. It sums signed paths before deciding which coordinates can be affected.

Fix a vertex of the support. Its unique-winning prices form an open convex set. Two full-dimensional incident continuations to this vertex can be joined in it by a polygonal path between interior points of their cells. Cut by the finite arrangement of all proper substituted gap hyperplanes. The points and segments can be chosen to avoid intersections of distinct hyperplanes and cross one distinct hyperplane transversely at a time. This follows by perturbing an interior intermediate point outside finitely many null sets. On open cells choose fixed bits for identically zero forms. Include single-bit changes of these choices if necessary to reach the requested endpoint words. Changing a bit on such a tie leaves subsequent actual signals unchanged on the cell, so one can do this one gate at a time.

At a facet crossing each changed gap vanishes on the common facet by continuity. Thus each changed $`d_i`$ is zero or proportional to its normal $`\nu`$. Write $`d_i=\lambda_i\nu`$ in the nonzero case. Discard indices with $`a_i=0`$. The increment in (17) belongs to the span of the following columns.

* Use $`P_\sigma e_i`$ for each remaining index with $`d_i=0`$. This includes the possible single-bit changes on an open tie.
* Among the remaining nonzero gradients choose one index $j$. For every other such index use
  $`\lambda_i^{-1}P_\sigma e_i-\lambda_j^{-1}P_\sigma e_j`$.

Each column is individually in $`\ker L_0^\top`$. The second list suffices because $`\sum_i a_i\lambda_i=0`$ there. A single nonzero term in that list of indices cannot occur. More precisely, evaluating (17) in the first cell makes $`(\sigma_i-\tau_i)d_i^\top w`$ strictly positive at every changed nonzero gap. If any such effective switch occurs, both signs of $`r_i^\tau`$ must occur there. The [fixed-gradient argument](https://github.com/amcnamara/research-complexity/blob/21fa79da8f5ecacbc928bea36af0e276723ac384/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/gradient-fibers/fibers.md) uses this type of sign obstruction to count records. Here the **projected changes** are used for all matched destinations.

In particular, with no open ties and at most one changing comparison per distinct crossed facet on the needed paths, all these adjoint changes vanish. A graph can have many unobserved strict sign changes with zero $`r_i^\tau`$. A count of such changes alone does not measure the obstruction.

## Push the changes to the tested gates

Fix the actual reference, matching, table and $J$ of [the repair proof](repair.md). Let $S$ send a vector of adjoints to the selected slots, using row $i$ of $`N^\top-I`$ or $I$ according as the strict reference sign is positive or negative. If $`W_o`$ is the raw price derivative with respect to the data, then

```math
                          U^\top S=-W_o^\top L_0^\top .                     \qquad (18)
```

This is the two-slot cancellation with an arbitrary vector in place of the backward adjoint. Omitted slots have zero slope, including both slots on persistent ties.

For each destination $p$ and each $`w\in\mathcal T`$, compare the four corners of $`R_p(w)`$ with the corresponding corners for $`R_p(w|p)`$. At each corner compare the two flagged occurrences with each other and the two unflagged occurrences with each other. Each comparison joins the same winning vertex. Take the above paths, telescope the adjoint differences and apply $S$. This gives a list of generators spanning a space containing $`B_p`$ and contained in $`\ker U^\top`$. Either use the projected total increment of each crossing, or split it into the projected columns above. Taking the exact $`R_p(w)-R_p(w|p)`$ instead can reduce the support further. Path selection and cancellations can be optimized independently for these certificates. If a label is absent from all the supports for $p$ it is unmarked for (13).

## A separator theorem for the changes

Choose any spanning certificate as above, or any family in $`\ker U^\top`$ whose span contains $B$. On $J$ join two labels whenever a certificate vector is nonzero on both of them. Do not require different supports to be disjoint. Suppose deleting $`H\subseteq J`$ leaves connected components of at most $s$ labels. Then

```math
        l(e-\mathop{\mathrm{rank}} U_{H,:})\ \le\ 4sG c_* .                 \qquad (19)
```

Indeed if $`U_{H,:}X=0`$, restrict $UX$ separately to every remaining component. Each restriction is in $`B^\perp`$, since a generator off $H$ touches at most one component and $UX$ kills the whole generator. The restrictions sum to $UX$ and have support at most $s$. The matrix $U$ is injective by the single-pair units in (12). Thus $`h_s\ge e-\mathop{\mathrm{rank}} U_{H,:}`$, as required by (15). This proof allows the same separators and the same physical gates to participate in every comparison.

For example let $`\tau+1`$ be the largest bag size in a tree decomposition of the certificate graph. One may take $`|H|\le G(\tau+1)/(s+1)`$ for integer $`s\ge1`$. Root the tree and assign each vertex once to a containing bag. From the bottom cut at a bag whenever more than $s$ as yet uncut assigned vertices accumulate below or at it. Remove its entire bag and pass zero accumulated weight upward. The charged sets of assigned vertices are disjoint. A surviving vertex has a connected set of bags avoiding the cut bags, and the bags of adjacent survivors intersect. Thus each surviving component lies in a remaining tree piece with at most $s$ assigned vertices.

Take $`s=\lceil2G(\tau+1)/e\rceil`$. Since $`G\ge e`$, we have $`s\le3G(\tau+1)/e`$ and $`|H|\le e/2`$. Therefore

```math
                       24G^2(\tau+1)c_*\ \ge\ l e^2.                      \qquad (20)
```

At balanced sizes a graph with $`O(D\log D)`$ maxima and polynomial line counts requires $`\tau+1=\Omega(n/\log^3 n)`$ **in every such certificate**, including the best choice of paths or spanning family. Conversely bounded treewidth here forces $`G=\Omega(n^{5/2}/\sqrt{\log n})`$. This is a statement about the supports needed to explain variation at equal gradients. The [earlier treewidth estimate](https://github.com/amcnamara/research-complexity/blob/5c656217e2a859aea5b65923c7c8701a2c3900ef/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/ordered-residuals/cuts.md) concerns the actual wiring with raw inputs deleted. Neither sparsity nor bounded width of the invisible changes follows just from knowing the gate count.
