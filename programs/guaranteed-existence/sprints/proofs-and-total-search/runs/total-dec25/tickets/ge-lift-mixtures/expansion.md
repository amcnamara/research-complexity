# An actual column expansion and the cancellation of its gain

LIFT · adverse control for [the absolute obstruction](transfer.md#obstruction-even-with-nonlinear-word-scores)

Here a mixture with small error does translate into a cheap signed ordering identity up to controlled error. The reduction **requires** the receiving component inequality before the ordering argument can even be applied. This locates the circularity quantitatively.

## Matched primal and dual

Use the same five-vertex identity, column norm $N$ and signed test $y$ as [in the linear test](transfer.md). For clarity, the unit-cost columns below implement [Potechin and Zhang, ICALP 2024, Appendix C, Theorem 32](https://doi.org/10.4230/LIPIcs.ICALP.2024.117).

Start with the two oriented triangles on three vertices. At each larger size use two copies of the preceding cycle refinements. The copy omitting the last vertex requires the first to beat the last. The copy omitting the first requires the reverse. Also take each triangle of the two ends and an interior vertex in either cyclic orientation, requiring that interior vertex to beat all other interior vertices. On five vertices this gives $`2(2\cdot2+4)+6=22`$ cycle refinements. Add the five bare stars. The [exact check](controls.py) enumerates all $`2^{10}`$ tournaments and tests exactly one hit per tournament. Every chosen column evaluates to one under $y$.

Thus $`\mathbf1=\sum_{k=1}^{27} W_k`$ and $`N(\mathbf1)=27`$. The dual norm of $y$ for $N$ is exactly one by column feasibility and saturation. In particular a residual along the identity costs exactly $27$ times the absolute scalar residual. The full sup-norm error price $97$ is unnecessary on this line.

## Dropping wordwise separability

In [the calibration (3)](transfer.md#what-restores-a-linear-certificate) put $`G(u)=8\max(0,\Phi(u))`$. This remains subadditive since taking the positive part is increasing and subadditive. It has $`G(P)=1`$ and

```math
 |G(Q)-1|\le16\epsilon,\qquad 0\le G(wq)\le18 b_n^2 . \qquad (14)
```

The second bound is precisely where the receiving proof is used. Taking the positive part **after** summing over the whole word space breaks separability. Place mass $v$ at a word in $C$ and separately at another word outside $C$, with $`0\lt v\le\min(h,1/2)`$. The two values are $`8v`$ and zero, while the value on their disjoint sum is zero. A sum of word functions vanishing at zero would be additive on disjoint supports.

For any feasible $K$-label law put $`u_j=w_jq_j`$. The scalar $`\lambda=G(Q)/\sum_jG(u_j)`$ lies in $`(0,1]`$ by (14) and subadditivity. Use the expansion

```math
 V=\sum_{j=1}^K\sum_{k=1}^{27}\lambda G(u_j)W_k
   =G(Q)\mathbf1 .
```

This uses at most $`27K`$ terms before combining identical columns. Each label costs at most $`486 b_n^2`$ in coefficient mass. The common downward rescaling depends on the given list and increases no charge. No label needs to be individually accurate. The output has $`N(V-\mathbf1)\le27\cdot16\epsilon`$. Consequently

```math
486 b_n^2 K
\ge N(V)\ge|\langle y,V\rangle|
\ge27(1-16\epsilon),\qquad
K\ge\frac{7}{150 b_n^2}. \qquad (15)
```

The nonnegative source test of value $25$ on this same expansion gives only $`25/27`$ of (15) by evaluating $V$ directly. The signed optimum removes that loss. In (15) the factor $27$ cancels exactly with the price of copying the identity. The direct inequality $`1-16\epsilon\le\sum_jG(u_j)\le18 b_n^2K`$ gives the same bound directly.

More generally this copying construction can wrap any subadditive score with positive robust margin and a finite one-sided price, by taking its positive part and normalizing at the target. A matched source primal and dual then cancel. A genuine strengthening would require a cheaper comparison that uses restrictions on the component images beyond this scalar margin. [The ceiling](ceiling.md) rules out a leading improvement by optimizing the initial wordwise score under its stated hypotheses.
