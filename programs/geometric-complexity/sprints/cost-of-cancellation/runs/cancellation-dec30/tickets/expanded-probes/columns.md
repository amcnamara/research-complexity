# Column-dependent choices on the prefix rows

**Claim for the exact numerical test.** Assume $`C_n+Q\subseteq R`$ and exact support differences on the chosen prefix centers. Let $`R`$ have a real lift with $`b`$ inequalities, arbitrary auxiliaries and free equations. Select $`4l-1`$ labels, $`l\ge2`$. For every $`l`$-subset $`A`$ of them fix **one** tested center $`w_A`$ whose selector trace is exactly $`A`$. No order condition is needed. Use $`P_A=m_A^2+1`$ for its normalization. In particular all balanced splits suffice when the total numbers of selectors and payload labels allow traces of these sizes.

For each $`l`$-subset $`B`$ on the same labels consider

```math
 j_B=\min_{q\in Q}
 \mathbb E_{A:\,|A\cap B|=1}
 \frac{h_Q(w_A)-w_A\cdot q}{P_A}.
```

Here the mean is uniform and the point can be chosen after seeing $`B`$ and **all** the prices. It must be the same on every row for this column. Then for a uniform column

```math
 \Pr_B[j_B\le1/4]\ \le\ (b+1)2^{-\Omega(l)}.                         \qquad (1)
```

There is no bound on the size or coordinates of $`Q`$, even on the slacks at **disjoint** pairs. The obstruction is an average negative deficit on singleton intersections. This is a different observation from covering a set of complete rows by a single point in [the split count](switches.md#one-common-point-can-cover-few-splits).

## Removing the height factor

Write $`D,U`$ for the uniform laws on pairs $`(A,B)`$ with intersection size zero and one respectively. We prove for every finite nonnegative matrix $`M`$ on these sets

```math
 \frac78\mathbb E_D\min(1,M)-\mathbb E_U M
 \ \le\ \mathrm{rank}_+(M)\,2^{-\Omega(l)} .                     \qquad (2)
```

All constants are absolute. The expectation subtracted here is **unclipped**. The input is the rectangle case of [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4](https://arxiv.org/pdf/1204.0957v3#page=10), [journal](https://doi.org/10.1287/moor.2014.0694). For each rectangle $`Z`$, at $`\epsilon=1/8`$,

```math
 (7/8)D(Z)-U(Z)\le 2^{-\kappa l}
```

for fixed $`\kappa\gt0`$ and sufficiently large $`l`$. Applying their rank-one version directly to the factors of $`M`$ would charge the largest entry on the two classes. Entrywise clipping of $`M`$ need not respect the given factorization.

**Small rectangles under disjointness.** On $`4l`$ coordinates take independent pairs of bits with probabilities $`1/2,1/4,1/4`$ on $`00,01,10`$. Each side has product marginal $`\nu`$ of bias $`1/4`$. Condition both sides to have weight $`l`$ and the last coordinate to be $`00`$. This gives $`D`$ on deleting that coordinate. The event has probability at least $`1/(2(4l+1)(2l+1))`$. Indeed the union size is a fair binomial with $`4l`$ trials. Given union size $`2l`$, the split is a fair binomial with $`2l`$ trials. Both central probabilities are at least the reciprocal of the number of possible sizes. The last coordinate is outside that union with probability $`1/2`$.

For one coordinate let $`Tf`$ be the conditional mean of a nonnegative function of the second bit given the first. On values $`a,b`$ of $`f`$ it has values $`(2a+b)/3,a`$. Then $`\|Tf\|_4\le\|f\|_2`$, since

```math
 432\left[\left(\frac{3a^2+b^2}{4}\right)^2-
 \frac{3((2a+b)/3)^4+a^4}{4}\right]
 =(a-b)^2(71a^2+14ab+23b^2)\ge0 .
```

This tensorizes. Fix the last output bit, take the fourth norm on previous outputs and apply the triangle inequality to the mixture over the last input bit. Induction bounds this by $`T`$ applied to the second norms of the two input slices. Taking the last fourth norm and using the one-bit inequality gives the full second norm. By Hölder against the indicator of a set $`I`$ and this estimate on the conditional expectation of the indicator of $`J`$, the unconditioned probability of $`I\times J`$ is at most $`\nu(I)^{3/4}\nu(J)^{1/2}`$. Thus, padding our index sets with a final zero,

```math
 D(I\times J)\le 2(4l+1)(2l+1)\,\nu(I)^{3/4}\nu(J)^{1/2}.
```

**Thresholds of one factor.** For $`X=f(A)g(B)`$ with nonnegative factors sort rows in increasing order of $`f`$. For every threshold $`0\lt t\le1`$, the set $`Z_t=\{X\ge t\}`$ in each column is a suffix, possibly empty. Choose $`H=\lfloor 2^{\eta l}\rfloor`$ with $`0\lt\eta\lt\min(1,\kappa)`$. Split the rows consecutively into $`H`$ bins $`I_i`$ of sizes differing by at most one. There are at least $`2^l`$ rows by choosing one label from each of $`l`$ disjoint pairs. On this slice $`\nu`$ is constant, so $`\nu(I_i)\le2/H`$.

Group nonempty columns by the bin containing the first qualifying row, obtaining disjoint groups $`J_i`$. The union of all rows **after** bin $`i`$ times $`J_i`$, over $`i`$, consists of disjoint rectangles inside $`Z_t`$. The omitted part lies in $`\bigcup_i I_i\times J_i`$. Its $`D`$ probability is at most

```math
 2(4l+1)(2l+1)(2/H)^{3/4}\sum_i\sqrt{\nu(J_i)}
 \ \le\ O(l^2 H^{-1/4})
```

by Cauchy–Schwarz. Discarding this part from the negative $`U`$ term is safe. The rectangle bound on the rest gives

```math
 (7/8)D(Z_t)-U(Z_t)\le H2^{-\kappa l}+O(l^2H^{-1/4})=2^{-\Omega(l)}
```

uniformly in $`t`$ and in the factor heights. Integration over $`t`$ gives the corresponding inequality for $`\min(1,X)`$ in **both** expectations. Finally, for a nonnegative factorization $`M=\sum_i X_i`$ use

```math
 \min(1,M)\le\sum_i\min(1,X_i)\le M .
```

This proves (2), including for zero matrices. [Clipped.lean](Clipped.lean) checks the one-bit inequality, the first cap inequality and transfer from individual capped estimates to (2) for monotone additive expectations. The product, binning and integration arguments are human proofs.

## Applying the inequality

Keep only columns with $`j_B\le1/4`$, choosing a minimizing $`q_B`$ in each by compactness. Use one positive preimage of the true word on $`B`$ plus $`q_B`$ across all rows. Take positive support slacks divided by the row's $`P_A`$ and fill discarded columns with zero. The resulting $`M`$ has nonnegative rank at most $`b+1`$ by affine Farkas, including the constant. Its retained entries are the sum of a normalized target slack and the normalized negative deficit in (1).

On disjoint pairs the first term alone is $`1-l^2/P_A\ge21/25`$ since $`m_A\ge3l-1`$ and $`l\ge2`$. On singleton pairs the target slack is largest for payload positions occupying the last $`l-1`$ slots. The sum of those odd costs minus $`(l-1)^2`$ gives the upper bound

```math
 \frac{2(l-1)(m_A-l+1)}{P_A}\le\frac49 ,
```

since $`(l-1)/m_A\le1/3`$. The remaining summand has conditional mean at most $`1/4`$ there. Both laws have the same uniform column marginal. Thus the left side of (2) is at least the retained fraction times

```math
 (7/8)(21/25)-4/9-1/4=73/1800 .
```

This proves (1). It also applies directly to a paired numerical table of nonnegative rank at most $`b+1`$ with the chosen columns, without assuming a positive lift. No randomness is supplied to the pair. The two laws only measure coverage.

## What the deficit measures

With $`z_A=w_A/P_A`$ and expectations conditional on $`B`$ as in (1),

```math
 j_B=\mathbb E h_Q(z_A)-h_Q(\mathbb E z_A).
```

Hence it is nonnegative, translation invariant and **additive** under arbitrary common additions. Each redesigned pair under the same hypotheses obeys (1) anew. A zero value would allow a common optimizer for the column on all those rows, including arbitrary face ties.

For the [matching switches](switches.md) the bound is easy to satisfy. At each $`i\in B`$ the switch must be on with probability $`1/l`$ and off with probability $`1-1/l`$ in the conditional law. Its coefficient has magnitude at least $`4n(n^2+1)`$ before normalization. Every fixed preimage of any $`q_B`$ therefore loses at least $`4n/l`$ in mean normalized score on that coordinate alone. Summing over $`B`$ gives $`j_B\ge4n`$. This pair uses $`2n`$ negative inequalities. Large conditional losses can coexist with a small lift.

The [earlier fixed-defect proof](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/small-defect/defect.md) at `f9b6fcc5152b376414c024ce4ef0616c9196a543` pads rows for a single point. The [matching-section proof](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-193616-matching-sections.md) at `3209fe62638f13a3b5c60df5588f16f8cdaa650b` already applies the numerical corruption inequality to varying bounded entries. The deduction here uses a height-independent estimate on the disjoint side and a conditional mean on the singleton side. It does not prove resistance to a different point for **each entry**, which would destroy the common-column premise. Priority of (2) is open.
