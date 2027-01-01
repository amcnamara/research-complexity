# One table for every mixture

[The Cost of Objective Mixtures](SPRINT.md) · [Program decision](../../CONTROL.md) · [Previous closeout](../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-013431-closeout.md)

**Proposed test for the sprint.** One objective family has a common maximizing target word. The added body may change optimizers anywhere. When two individually inexpensive rows are averaged, the new row can have a different set of zeros. Can one set of nonnegative factors realize all those changes at once?

## What a lower bound would buy

Let $`p(x)`$ list the single bits and all distinct pair products of $`x\in\{0,1\}^n`$. Write $`D=n(n+1)/2`$ and $`C_n=\mathrm{conv}\{p(x)\}`$. For a nonempty polytope $P$, $`h_P(u)=\max_{y\in P}u(y)`$. Write $`\mathrm{xc}(P)`$ for the least number of inequalities in a real polyhedron with affine image $P$. Equations are free. Fibers may be unbounded. The full price is

```math
 V(C_n)=\min_{Q}\big(\mathrm{xc}(Q)+\mathrm{xc}(C_n+Q)\big).
```

Minimize over all nonempty polytopes in the same ambient space, including points. Nothing constrains symmetry, coefficients, encodings, auxiliary dimension or how the two lifts are related. One pair must work for all signed real objectives, including ties.

## A direct realization on the original bits

Use $`r=\lfloor n/12\rfloor\ge 1`$, $`k=3r`$, two bits $s,t$ and labels $`v_1,\ldots,v_k`$. Other bits receive price zero. For each $r$-subset $A$ of $`[k]`$, take the following linear objective on moment coordinates $y$.

```math
 u_A(y)=-y_t+y_{st}+\sum_{i\in A}(y_{t v_i}-y_{s v_i})
             -\sum_{i\lt j,\ i,j\in A}y_{v_i v_j}.
```

For $`V=\{i:v_i=1\}`$, $`j=\lvert A\cap V\rvert`$ and $`g(j)=(j-1)(j-2)/2`$, direct substitution gives

```math
 -u_A(p(x))=t(1-s)+(s-t)j+\binom j2=g(s+1-t+j)\ge 0 .
```

The zero word wins at every price. In particular $`(s,t)=(0,1)`$ gives exactly $`g(j)`$. This realizes the subset losses from the [two-part face](../cost-of-convolution/runs/convolution-dec31/tickets/cv-target-rows/rows.md#a-single-face-with-two-families-of-tests) without needing the adjoining order array or an extension to a facet. The objective is specified on **every** ambient direction. Claims depending on the old extension, extra labels or the geometry of its particular negative examples need their own comparison.

Let $`\lambda`$ range over the entire probability simplex on these subsets and set $`u_\lambda=\sum_A\lambda_Au_A`$. The target support is zero throughout. For one fixed $Q$ define a matrix with rows indexed by mixtures and columns indexed by all binary words paired with all vertices $q$ of $Q$.

```math
 \begin{aligned}
 T_\lambda(q)&=h_Q(u_\lambda)-u_\lambda(q),\\[0pt]
 S_Q(\lambda,x,q)&=-u_\lambda(p(x))+T_\lambda(q),\\[0pt]
 B(n)&=\min_Q\left(\mathrm{xc}(Q)+\mathrm{rank}_+(S_Q)\right).
 \end{aligned}                                                       \qquad (1)
```

Width $b$ means $`S_Q(\lambda,x,q)=c_\lambda^\top f(x,q)`$ with both vectors in $`\mathbb R^b_{\ge 0}`$. Choose the column vectors once. The row vector is free to vary with the entire mixture. Different columns can use different vectors even at coincident sums. Every losing column stays in the table. Vertices suffice since convex interpolation with fixed coefficients for each $q$ supplies the other points.

**Transfer to check.** $`B(n)\le V(C_n)`$. From a lift of $`C_n+Q`$ choose one preimage of each $`p(x)+q`$ and use its inequality slacks as $`f(x,q)`$. An optimal dual certificate for $`u_\lambda`$ gives $`c_\lambda`$ by linear programming duality, since the support is attained and finite and the equation residuals vanish. The same $Q$ is charged on both sides. A lower bound for (1) therefore survives complete redesign. A cheap (1) only rules out a stronger lower bound from this table alone.

The columns with $`(s,t)=(0,1)`$ and the zero word suffice up to additive $`k+\binom k2`$ width. For the other words reuse the zero word's factors at the same $q$ to pay $`T_\lambda(q)`$. Their remaining losses are $`\binom j2`$ or $`j+\binom j2`$ before averaging. Use the individual and pair inclusion probabilities as additional row entries and the corresponding membership products as column entries, switched off where unnecessary.

## Comparing the two layouts

Here is a proposed check that the compact notation preserves the old **fixed-order** question. Take the [specified ambient extensions](../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-paired-stars.md#padded-prices) $`\tilde u_A`$ at one order array, normalized to loss $`g(s+1-t+j)`$ on the second part. Use every mixture and the displayed words of both parts. Define $`\widetilde B(n)`$ by (1) with these rows and columns. Check the comparison

```math
                   B(n)\le\widetilde B(n)\le B(n)+1 .
```

For either family, as $y$ ranges over ambient directions the vectors $`(u_A(y))_A`$ or $`(\tilde u_A(y))_A`$ span exactly the restrictions of quadratic polynomials in the mask bits. For the direct family use the $t$, $`t v_i`$ and $`v_i v_j`$ coordinates. For the older family quadratic dependence is part of the specified extension. Differences of second-part words from the common zero-loss word give the direct price evaluations on every binary moment vertex. Those vertices span the moment space by using words of weights one and two.

Thus a fixed linear map in either direction can reproduce all price readings on the other side, by lifting a basis of the common image. Map $Q$ with it. This cannot increase its lift cost. All negative deficits, also at mixtures, are preserved on the mapped points. Choose one preimage per image vertex, using convex interpolation if needed. The second-part table gives the direct one by duplicating columns. In the reverse direction the first part uses the common zero-loss word for its negative deficits and one extra factor for its fixed target losses. This comparison does not transfer a particular body unchanged or give a simultaneous bound across order arrays.

## The exact subtraction problem

Write $`S_A`$ and $`T_A`$ for the rows at the pure objective $`u_A`$. Define

```math
 \Delta_\lambda=\sum_A\lambda_A h_Q(u_A)-h_Q(u_\lambda)
                =\min_q\sum_A\lambda_A T_A(q)\ge 0 .
```

Every entry loses exactly this much relative to the average of the pure rows. The common target winner shows that it is the smallest entry of that average.

```math
 S_\lambda=\sum_A\lambda_A S_A-\Delta_\lambda\mathbf 1.                \qquad (2)
```

Fix a nonnegative matrix $F$ whose columns are $`f(x,q)`$ and nonnegative pure coefficients $`c_A`$ with $`F^\top c_A=S_A`$, writing rows as column vectors. Put $`\bar c_\lambda=\sum_A\lambda_A c_A`$. For every $`\Delta_\lambda\gt0`$, the **same** $F$ works at that mixture exactly when

```math
 \exists v_\lambda\in\mathbb R^b,\qquad
 F^\top v_\lambda=\mathbf 1,\qquad
 \Delta_\lambda v_\lambda\le\bar c_\lambda .                            \qquad (3)
```

Indeed $`c_\lambda=\bar c_\lambda-\Delta_\lambda v_\lambda`$ works, and solving this equality for $`v_\lambda`$ proves necessity. At zero loss use $`\bar c_\lambda`$. The correction may have either sign and vary freely in the kernel of $`F^\top`$. Requiring a common correction or a fixed optimizer would change the problem.

**Dual attack.** To defeat a proposed $F$ it suffices and is necessary to find one mixture and a signed vector $z$ on the columns with $`Fz\ge0`$ and $`S_\lambda^\top z\lt0`$. This is separation from the finitely generated cone of rows of $F$. If the pure rows work, such a witness must have $`\mathbf1^\top z\gt0`$ by (2), so normalize that sum to one. A lower bound must defeat *every* affordable choice of $Q$ and $F$. An obstruction to one set of pure coefficients alone is insufficient.

**Finite attack.** After $Q$ is fixed, each vertex $q$ is optimal on a closed polytope of mixtures, possibly empty. On it $`S_\lambda`$ is affine. A single factorization valid at the vertices of every such cell extends by interpolation, including ties. The list depends on $Q$. Sampling a fixed grid first has no such guarantee. The proof charges the same $b$ factors throughout, even if the list is enormous.

## Cheap checks before investing

* **A segment forces real subtraction.** Take $`Q=[0,e_{t v_1}-e_{t v_2}]`$ where $e$ denotes a coordinate unit vector. Mix equally two masks, one containing only the first of these two labels and the other only the second. Their supports on $Q$ are one and zero, and the mixture is zero on the segment. Hence $`\Delta=1/2`$. Both zero-word columns at the endpoints change from average loss $`1/2`$ to zero. A convex interpolation of the pure factors alone fails.
* **A common point gives a hard test.** If one $q$ wins at all pure prices, keep $r$ free labels, pad every subset of them to an $r$-set with fillers outside the word, and take $`(s,t)=(0,1)`$. Disjoint entries have loss one and single hits have loss zero. The [reviewed rectangle argument](../cost-of-convolution/runs/convolution-dec31/tickets/cv-check-target/review.md) gives $`b\ge(3/2)^r`$. The hard case permits optimizer changes at every scale.
* **Scope of the historical test.** The [old pure table](../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-complete-columns.md) and [mixture comparison](../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-price-mixtures.md) concern two supplied bodies and the old ambient prices. A [later partition test](../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-cuts.md) permits arbitrary quadratic readings. Treat these as supervisor arguments pending scoped review. The full counting lower bound is a statement about $`V(C_n)`$. Prove any claimed floor for the smaller table separately.
