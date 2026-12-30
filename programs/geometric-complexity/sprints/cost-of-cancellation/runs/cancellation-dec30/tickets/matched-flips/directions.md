# Groups of input directions and branch-width

**Signed · author theorem.** Use the same hypothesis, strict slots $J$, forward matrix $U$ and actual costs $`c_g`$ as in [the repair test](repair.md). The following bounds require no consistency of incident words at a fixed winner. They use the original allocation of both banks and the affine covers modulo single-bank terms. There is no bound on path gains.

## One set of labels must carry a binary cube

Let $`\mathcal X`$ be an $r$-dimensional subspace of $m$ by $m$ data directions, and define $`J_{\mathcal X}`$ by taking the union of the supports of $UX$ for all $`X\in\mathcal X`$. With $`l=\min(t,q)`$,

```math
                4\sum_{g\in J_{\mathcal X}}c_g\ \ge\ l\sqrt{r/2}.           \qquad (21)
```

This is a weighted lower bound on every subspace support of the real linear code $`\mathop{\mathrm{im}} U`$. The associated minimum at fixed dimension is the generalized weight statistic of [Wei](https://doi.org/10.1109/18.133259), compare [Johnsen and Verdure, Theorem 1](https://arxiv.org/pdf/1601.01504v2#page=7) for almost affine codes. We prove (21) directly over the reals with binary bank substitutions.

Take $`r\gt0`$ and a row echelon basis of $`\mathcal X`$ with entries ordered first by data row, then by column. Let $a$ be the number of different leading rows of basis matrices and $b$ the largest number of pivots in a single row. Then $`ab\ge r`$.

* In the row with $b$ pivots, the corresponding $b$ restrictions are independent length-$m$ rows by triangularity. For each matched destination flip exactly that left bit. Varying $b$ suitable bits on its right row tests a $b$-dimensional binary cube, up to an invertible linear map. Indeed the reference signs just multiply rows and columns of an invertible minor by signs.
* Alternatively take one matrix from each different leading row. For each matched right row independently, consider the vector of its changes formed by flipping a uniform random subset of its $m$ bits. For every chosen matrix the dot product of its leading row with this vector is nonzero with probability at least $`1/2`$, by conditioning on all except one nonzero coefficient. Some choice retains at least $`a/2`$ such leading rows. The corresponding matrix-vector products are independent by their distinct leading positions. Flip suitable left bits to obtain a cube of dimension at least $`a/2`$. Choices can differ across matched destinations.

Use the better alternative. The cube dimension per destination is at least $`\max(b,a/2)\ge\sqrt{r/2}`$. The free choices are independent across matched destinations. Evaluate the same anchored mixed output on a basis of $`\mathcal X`$ all at once. Read the indicated minors separately at each destination. This produces a linearly transformed cube of dimension at least $`l\sqrt{r/2}`$ in the joint table. For each physical gate the actual vector $`\Delta v_g`$ is multiplied by one **fixed** list of coefficients, its forward row evaluated on that basis. This linear embedding leaves its cover cost unchanged or smaller. The sum has a cover with counts multiplied and dimensions added. The four-corner cube bound of [the repair proof](repair.md#the-actual-assignments) gives (21). A gate serving many basis directions was charged only once.

## Partition by basis leaves

Write $`E_H`$ for the span of forward rows in $`H\subseteq J`$. Let a tree have the labels $J$ as leaves and internal degree at most three. For each edge with sides $`H,\bar H`$ take the dimension of $`E_H\cap E_{\bar H}`$ and denote the maximum by $`\tau`$. This is the usual connectivity function of a represented matroid, compare [Kapadia, Section 4](https://arxiv.org/pdf/1503.07954v2#page=7). We use no additive one in the width of an edge. Set $`\tau=0`$ on a single leaf. For **every** tree at **every** reference,

```math
          \boxed{\displaystyle
             32\sqrt{\tau+1}\sum_{g\in J}c_g\ \ge\ le .}                   \qquad (22)
```

Fix a basis of the $e$ input directions among the rows of $U$. The existence of this basis follows from [the calibration identity (12)](repair.md). For a leaf set $H$ write $`n_H`$ for the number of **basis** leaves in it. Define

```math
 \mathcal X_H=E_{\bar H}^{\perp},\qquad
 r_H=\dim\mathcal X_H
     =\dim E_H-\dim(E_H\cap E_{\bar H})\le n_H .
```

The equality uses $`E_H+E_{\bar H}=\mathbb R^e`$. The inequality uses the $`e-n_H`$ independent rows on the other side. The support of $`U\mathcal X_H`$ lies in $H$.

Cut edges to form pieces with at most $`s=8(\tau+1)`$ basis leaves each. Root at a subdivision of an edge and accumulate basis leaves from below. Whenever the remaining mass at a nonroot subtree reaches $`s/2`$, cut it off. Its two children each had less than $`s/2`$ surviving mass. At the end retain the root piece, possibly empty of labels. At most $`2e/s`$ edges were cut, since each cut removes at least $`s/2`$ new basis leaves from the accumulation. The single-leaf case needs no cut.

For each connected piece with leaf set $H$, its complementary leaves are partitioned by the branches leaving that piece in the original tree. If $`z\in E_H\cap E_{\bar H}`$, write it as a sum of vectors from those exterior branches. Each summand is itself in the intersection across its boundary edge, by subtracting the other summands from $z$. Therefore the overlap dimension of this piece is at most $`\tau`$ times the number of incident cut edges. Summing over pieces counts each cut edge twice. We get

```math
           \sum_H r_H\ \ge\ e-4\tau e/s\ \ge\ e/2 .
```

Apply (21) separately on the pieces with $`r_H\gt0`$. The supporting gate sets are disjoint. Since $`r_H\le s`$, the result is

```math
       4\sum_{g\in J} c_g\ge \frac{l}{\sqrt{2s}}\sum_H r_H
                                 \ge\frac{le}{2\sqrt{2s}},
```

which is (22). Counting the total number of labels in a piece in place of its basis leaves would lose strength when many forward rows are redundant.

## Consequence and distinction

At balanced sizes with polynomially many response lines per gate,

```math
       G=\Omega\left(\frac{n^3}{\sqrt{\tau+1}\log n}\right).
```

In particular the gain exceeds counting if $`\tau=o(n^2/\log^4 n)`$. At counting cost, **every** reference requires $`\tau+1=\Omega(n^2/\log^4 n)`$ even for the best grouping tree. The observable is overlap of already substituted input row spans. [BRIDGE's crossing ranks](https://github.com/amcnamara/research-complexity/blob/5c656217e2a859aea5b65923c7c8701a2c3900ef/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/ordered-residuals/cuts.md) measure interactions of formal hinge outputs. [The equal-gradient separator bound](walls.md) instead measures the support needed to change adjoints without changing a winner. None of the three bounds can be added as disjoint gate counts.

The raw matrix in a signed graph may be dense even without edges between maxima. The proof gives no small-width tree for arbitrary redesigns. The [product control](product.md) has a direct sum by data positions in its principal computations, yet the many local correcting gates have substantial total cost. The reading loss by itself implies no economical implementation.
