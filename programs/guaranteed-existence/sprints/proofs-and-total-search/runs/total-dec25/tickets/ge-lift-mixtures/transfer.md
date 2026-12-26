# What the signed ordering test can charge

LIFT · [lift](../../../../../../OBLIGATIONS.md) · candidate obstruction · 26 December 2026 UTC

**Finding.** A linear pullback cannot certify more than one mixture label. Even after wordwise nonlinear changes, keeping both the ordering dual's absolute charge and subadditivity gives a constant ceiling for the assigned target. Reaching linear order with a wordwise score requires changing the charge. I give the explicit source map and the loss below.

## Same source, different resource

Use the [ordering witness](../ge-order/five.md) at `94ce9877b6949f6ea80780128499609032b110fd` and the [control](../../../../../../../../metrics/2026-12-25-total-search/ordering.md) at `0973310e48aeda02d2b3d6c5df159930118f523f`. On five vertices a tournament has ten bits. Allowed columns are indicators of outgoing stars or directed triangles, with arbitrary additional edge literals of either polarity. The identity has right side $`\mathbf1`$ pointwise, and a signed expansion pays the sum of absolute coefficients. For a tournament vector $v$ denote the minimum such mass representing $v$ by $`N(v)`$. It is finite since one can isolate each tournament by refining a violation.

The source dual $y$ has $`|\langle y,W\rangle|\le1`$ on every column $W$. Its positive and negative parts have masses $62$ and $35$ respectively, so $`\langle y,\mathbf1\rangle=27`$. By comparison, the optimum nonnegative test gives $25$. The signed gain uses cancellations inside the refined violations. On general residuals the error price is $`\|y\|_1=97`$ for the sup norm, or $`\|y\|_\infty=1/2`$ for the sum norm, both on the unscaled tournament vector. [The exact replay](source.py) checks the column constraints.

The [receiving register](https://github.com/amcnamara/research-complexity/blob/f58f52fcf891c10e613f490d27153018a5a28f02/programs/representation-complexity/OBLIGATIONS.md) fixes the comparison at `f58f52fcf891c10e613f490d27153018a5a28f02`, obligation `reuse`. Work on two disjoint blocks of $`n\ge1`$ signs with products $X,Y$. Let $`M=4^n`$ and $`m=M/4`$. Each of the four cells in order $`++,+-,-+,--`$ has $m$ words. Write $C$ for the first cell. Under the assigned density $`(1+X/2)(1+Y/2)`$ relative to uniform, the probability law $P$ has cell masses $`(9,3,3,1)/16`$ and **word probabilities** $`(h,h/3,h/3,h/9)`$ with $`h=9/(4M)`$. Put $`H=P(C)=9/16`$.

A list consists of $K$ prechosen labels. Its law is $`Q=\sum_j w_j q_j`$, with nonnegative weights summing to one. Each $`q_j`$ is a normalized exponential of a real quadratic on all visible signs or a pointwise limit. Fields, strengths, edges and all interactions across blocks may vary by label. No extra sites or free shared random choices. Only the whole law is tested, by $`\mathrm{TV}(Q,P)=\|Q-P\|_1/2\le\epsilon=1/100`$. Every score below uses probabilities, including the weight on an individual label. A continuous inequality for finite components passes to this closure.

## First failed implication

Suppose $A$ is linear on probability vectors extended by linearity to signed inputs. If $`A(P)=\mathbf1`$ and $`N(A(q))\le B`$ for every component, then $`B\ge27`$. In fact, for the coefficients $`c_z=\langle y,A(\delta_z)\rangle`$,

```math
\sup_q |\langle y,A(q)\rangle|=\|c\|_\infty,\qquad
|\langle y,A(Q-P)\rangle|\le \epsilon(\max c-\min c). \qquad (1)
```

A linear field of strength tending to infinity aligned with $z$ realizes $`\delta_z`$ in closure. Every law is a convex combination of these points. The second inequality pairs the positive and negative masses of the difference, each at most $`\epsilon`$. The oscillation is the dual norm on zero-mass perturbations with half-sum norm. Thus any target score is already at most the single-component price. Multiplying that price by the weights gives only $`\sum_j w_j=1`$. Even charging it in full per label gives at most one as a lower certificate for $K$. Affine maps have the same problem by absorbing the offset into total mass.

For example let $`A(u)(T)`$ be $`u(C)/H`$ on positive tournaments of $y$, $`u(C^c)/(1-H)`$ on negative ones, and $`\sum_z u_z`$ on zero ones. This maps $P$ to the pointwise identity. The pulled coefficients are $`62/H=992/9`$ inside and $`-35/(1-H)=-80`$ outside. Even the directional price is at least $`992/9`$ against the objective $27$. Raising the number of ordering vertices cannot repair (1).

## Obstruction even with nonlinear word scores

Allow arbitrary real functions $`f_z:[0,1]\to\mathbb R`$ with $`f_z(0)=0`$ and put $`F(u)=\sum_z f_z(u_z)`$. Such a score includes any fixed signed functional after an arbitrary vector-valued function of each atom and summation. Its dimension, signs, caps and dependence on the word or on $n$ are unrestricted. Suppose each $`f_z`$ is subadditive for sums up to one. This guarantees $`F(Q)\le\sum_j F(w_jq_j)`$. Even if one assumes only this last inequality for all normalized lists in closure, split any one atom into two weighted point masses and put the remaining probability on a different atom. This forces the stated scalar subadditivity.

**Absolute charge theorem.** If $`|F(wq)|\le B`$ for every allowed component and every $`0\le w\le1`$, then

```math
-2B\le F(P)\le \frac{41}{4} B. \qquad (2)
```

To see the lower bound take $`k=\lfloor1/v\rfloor`$ for $`0\lt v\le1`$. The weighted point mass and subadditivity give $`-B\le f_z(kv)\le k f_z(v)`$. Thus $`f_z(v)\ge -2Bv`$. For the upper bound set $`t=1/(4M)`$ and $`r_z=P_z/t\in\{9,3,1\}`$. Repeating exactly $`4M`$ times gives $`f_z(t)\ge-Bt`$. The vector with every coordinate $t$ is uniform with weight $`1/4`$, itself a single weighted label. Consequently

```math
F(P)\le\sum_z r_z f_z(t)
=9F(t\mathbf1)-\sum_z(9-r_z)f_z(t)
\le 9B+(9Mt-1)B=\frac{41}{4}B.
```

More generally the upper bound is $`(D+DMt-1)B`$ for any probability profile with integer multiples of a common reciprocal integer $`t\le1/M`$ and maximum multiplier $D$. No regularity or permutation symmetry was used. A sup over such tests with common $B$ still satisfies (2) at $P$. Any uniform lower guarantee over the TV ball must hold at $P$.

In particular (2) applies when a per-label translation $L$ has $`N(L(wq))\le B`$ and the chosen scalar $`\langle y,L(u)\rangle`$ obeys the wordwise and composition premises above. It suffices that the scalar has the absolute bound, even if the whole vector has no cheap expansion. This conclusion concerns an oriented subadditive score. Subadditivity of its absolute value alone is a different premise.

## What restores a linear certificate

Let $`B_n=\binom n{\lfloor n/2\rfloor}`$ and $`b_n=2^{-n}B_n`$. Form a second tournament vector, now on the positive rows with value $`\sum_{z\in C}\min(u_z,h)/62`$, on the negative rows with value $`u(C^c)/35`$ and zero elsewhere. Applying the actual $y$ gives

```math
\Phi(u)=\sum_{z\in C}\min(u_z,h)-\sum_{z\notin C}u_z.
```

This is a factorization of a scalar score. It discards the column geometry, and its target vector is no longer the ordering identity. The needed **one-sided** estimate comes entirely from [the receiving proof, (11)](https://github.com/amcnamara/research-complexity/blob/df4df2948be8e3da92dc80d242db77afa661c38e/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-two-marks/product.md) and its [independent check](https://github.com/amcnamara/research-complexity/blob/f58f52fcf891c10e613f490d27153018a5a28f02/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-pairing/review.md). There, pairing words at a fixed disagreement set cancels the crossing terms of the quadratic in the **sum of two log weights**. The proof keeps full mass on misses and controls the clipped excess by induction. A positive weight and the normalizer only change the constant term, and zero contributes zero. Thus

```math
\Phi(wq)\le h B_n^2=\frac94 b_n^2,\qquad
\frac18-2\epsilon\le\Phi(Q)\le\sum_j\Phi(w_jq_j)\le K\frac94 b_n^2 . \qquad (3)
```

Indeed each scalar summand is subadditive and one-Lipschitz. The loss is exactly attainable on the TV ball by moving $`\epsilon`$ out of $C$. A uniform central count slice per block, with signs shifted to land in $C$ and total weight $`hB_n^2\le1`$, attains the label price in closure. This yields the known $`K\ge7/(150 b_n^2)`$. A single point outside $C$ scores $-1$, so the absolute price of the translated direction is at least one. The factorization would work with **any** vector having both signs after rescaling its two parts. The improvement from $25$ to $27$ in the source supplies none of (3).

**Adverse controls.** Capping misses as well destroys the required subadditivity. On an outside word two masses $h$ would give $`-h\gt-2h`$ after combination for $`n\ge2`$. Removing the degree restriction permits the single score $`(\log 3)(X+Y)/2`$ in the exponent, which normalizes to $P$ exactly. For $`n\gt2`$ these terms have degree above two. Both tests hold with a normalized list and the same observation rule.
