# The distribution of residual support above one point

Let $`P=C_n`$ be the convex hull of binary singles and all distinct pair products. Let $Q$ be **any** nonempty polytope in the same coordinates and let $R=P+Q$ have a lift with $b$ inequalities. Equations are free and the lift may have unbounded fibers. A face and common projection of a larger pair giving this identity works just as well. We need no lift, network, dimension, integrality or choice of vertices for $Q$.

**Conclusion.** If $b$ is polynomial, every point of $Q$ has defect at least order $`n/\log n`$ on all but exponentially few of the balanced correlation rows of the usual unit-gap test. With larger integer weights the scale can be increased to order $`n^2/\log^2 n`$. No bound at all is required on exceptional errors. The estimates concern a supplied pair. An independently added summand can increase these defects.

## Rows and statement

Choose an integer $1\le h\le n$ before the test. For every $`A\subseteq[n]`$ of size at least $h$, give the singles in $A$ price $2h-1$ and all internal pairs price $-2$, all other prices zero. Denote the resulting vector by $`w_A`$. At generator $`p(x)`$ the score with $`t=|A\cap\mathrm{supp}(x)|`$ is $`2ht-t^2`$. The maximum is $`h^2`$, attained by **all** words with $t=h$. For any fixed $q\in Q$ let

```math
d_A(q)=h_Q(w_A)-w_A\cdot q,\qquad \mathcal F(q,D)=\{A: |A|\ge h,\ d_A(q)\le D\}\qquad(D\ge0).
```

Write $`L=\log_2(b+2)`$. If the good family shatters $s$ labels, meaning it realizes every subset on them by intersection, then

```math
\left\lfloor\frac{s}{h}\right\rfloor \le 8(1+D/h^2)L,\qquad
s\lt h+8(h+D/h)L .\qquad (1)
```

In particular if $`s_0=\min(n,\lfloor h+8(h+D/h)L\rfloor)`$ then for every $q$,

```math
|\mathcal F(q,D)|\le V(n,s_0)=\sum_{i=0}^{s_0}\binom ni .\qquad (2)
```

Equivalently, shattering gives the lower bound $`b+2\ge2^{\lfloor s/h\rfloor/(8(1+D/h^2))}`$. A positive lift of polynomial size precludes even a large subfamily with small errors, regardless of its behavior on the remaining rows.

## Proof

For each column choose one lift of $`p(x)+q`$ to the positive formulation. Use the support inequalities of $R$ on the good rows. Their slacks are

```math
(h-t)^2+d_A(q).
```

By affine Farkas, each row is a nonnegative combination of the $b$ defining inequality slacks on those lifts plus a nonnegative constant. Equations vanish. The matrix has nonnegative rank at most $b+1$. The same lift of each column is used on every row. Add the nonnegative row constant $`D-d_A(q)`$, which costs at most one more rank-one term. We have discarded the other rows **before** this operation. Padding would fail on a discarded row.

Take $`k=\lfloor s/h\rfloor`$ disjoint groups of size $h$ inside the shattered positions. If $k=0$ there is nothing to prove. Index new rows by $`I\subseteq[k]`$, choosing a good row realizing exactly the union of its indicated groups on the shattered positions. Even the empty trace comes from an allowed row of size at least $h$ in the original problem. Index columns by $`J\subseteq[k]`$ using binary words supported on those groups, zero elsewhere. Thus $`t=h|I\cap J|`$. Divide the padded submatrix by $`h^2`$. It has entries

```math
(1-|I\cap J|)^2+D/h^2 .
```

On disjoint and singleton pairs these are respectively $\rho$ and $\rho-1$ with $`\rho=1+D/h^2`$. The [Braun–Pokutta bound, Theorem 4.4, ECCC revision 5](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) gives nonnegative rank at least $`2^{k/(8\rho)}`$. It needs only nonnegativity elsewhere. This proves (1). The Sauer–Shelah bound gives (2). One elementary proof of the latter counts shattered sets. On removing a coordinate, split the family into its two traces. Their union shatters only sets shattered originally, and sets shattered by their intersection can also be extended by the removed coordinate. Induction and the union-plus-intersection size identity bound the original family size by the number of shattered sets.

**Independent route to the order in (1).** For a shifted matrix as above divide by $\rho$ and take entrywise power $`m=\lceil\rho\rceil`$. The two entries become one and $`z=(1-1/\rho)^m\le e^{-1}\lt1/2`$. If original nonnegative rank is $r$, the power has rank at most $`r^m`$ in the same sense by expanding the product of sums. Add $1-2z$ to all entries and divide by $1-z$ to obtain the fixed entries two and one. [Braun, Fiorini, Pokutta and Steurer, Theorem 5(i)](https://arxiv.org/pdf/1204.0957#page=16) gives $`r^m+1\ge2^{\Omega(k)}`$. This route loses the explicit constant and needs no growing-shift version of the theorem.

## Sparse exceptions, many possible points and adaptivity

Let $\nu$ be **any** distribution on the allowed rows, $a$ its maximum atom and $`V=V(n,s_0)`$. For any preselected set $`\mathcal M\subset Q`$ of $J\ge1$ points one has

```math
\Pr_\nu\{\min_{q\in\mathcal M} d_A(q)\le D\}\le JaV .\qquad (3)
```

The list may know the entire pair, distribution and lift, and its index may be chosen after seeing the row. This handles a cover by approximate optimizers. There is no independence requirement between the row errors. Conversely, if an exception set of mass $\eta$ can be discarded and all other rows use the list with defect at most $D$, then $`1-\eta\le JaV`$. A stronger version replaces $JaV$ by the mass of the $JV$ heaviest atoms. This last form makes the loss for spiky distributions explicit.

For any $`1\le h\le n/(256L)`$ put $`D=hn/(256L)`$. The upper bound on $s$ is at most $`17n/256\lt n/8`$. Thus $`V\le2^{nH_2(1/8)}`$, by bounding the binomial sum with Bernoulli parameter $1/8$. Here $`H_2`$ is binary entropy in bits. For uniform rows of size $`\lfloor n/2\rfloor`$, (3) is at most

```math
J(n+1)2^{-n(1-H_2(1/8))}.
```

This includes subexponential lists. For $h=1$ the defect scale is $`\Omega(n/L)`$. For $`h=\lfloor n/(256L)\rfloor`$ with $`n\ge512L`$ it is $`\Omega(n^2/L^2)`$. Uniform middle rows are one option. More generally any fixed positive min-entropy rate suffices by making the numerical constant in $h,D$ smaller so the entropy exponent in (2) falls below that rate.

There is also an information form. Let a finite-valued random choice $Y\in Q$ depend arbitrarily on $A$, including randomization. Write $`\gamma=\Pr\{d_A(Y)\le D\}`$. Conditioning on the success bit and then using (2) gives

```math
H(A\mid Y)\le 1+\gamma\log_2 V+(1-\gamma)n,\qquad
I(A;Y)\ge H(A)-n-1+\gamma(n-\log_2 V).
```

Thus at these scales a constant success probability on uniform middle rows requires linear information in the point choice. An optimizer chosen freely for every row always gives zero defect. Charging that dependence matters.

Finally

```math
\mathbb E_\nu h_Q(w_A)-h_Q(\mathbb E_\nu w_A)
=\min_{q\in Q}\mathbb E_\nu d_A(q)\ge D(1-aV).
```

Even replacing $`d_A(q)`$ in the **minimum of expectations** by $`\min(d_A(q),D)`$ preserves this lower bound. The untruncated left side adds exactly under Minkowski addition. The truncated bound avoids making a large mean from rare outliers the success criterion.

## Scaling, projections and ties

* A row of size $k$ uses $`k+\binom k2`$ nonzeros of magnitude at most $`\max(2,2h-1)`$. Sparse print length is $`O(k^2\log(2n))`$ bits including indices. Row indexing needs $n$ bits. The number of tested rows is exponential and independent of the number of lift inequalities. These are simultaneous inequalities on one lift. No enumeration is charged to a putative network.
* Multiplying prices by $\lambda\gt0$ multiplies both the defect and the slack gap $`h^2`$ by $\lambda$. To compare measurements divide by the actual scale. If a defect estimate on the scaled row has absolute error at most $e$, an upper certificate $T$ gives true defect at most $`(T+e)/\lambda`$. For two separately rounded scores add the error budgets. Integer scaling costs $`O(\log(2+\lambda))`$ more bits per coefficient. The larger $h$ is a change of the test, with different relative weights and ties. Normalizing by the largest coefficient still leaves the order $n/L$ for the growing-$h$ test. A box too small to contain the prices does not give the conclusion.
* For products replaced by XOR readings $`z_{ij}=x_i+x_j-2x_ix_j`$ the equivalent row has coefficient $2h-k$ on each selected single and one on internal XORs. This follows by direct substitution. The entire support and deficit are invariant under the common invertible change with prices pulled back by transpose, and translations cancel in defects. More generally charge the transpose multiplication, coefficient sizes and any clearing of denominators. Rank and inequality counts alone do not bound those bits.
* Under any simultaneous sequence of exposed faces and affine images preserving the sum (split translations between the terms), apply (1) to the **terminal** $`C_n,Q,R`$. Each face costs one equality, and exact projections introduce no inequalities. Discarding $l$ labels from an original $N$ leaves $n=N-l$ in the bounds. A fixed sequence with a coordinate selector in the [mixed transfer](../face-transfer/paths.md) at 7cecdb211e36eaa20dd5b92ace30cbc71a817810 has $`O(N^2)`$ sparse entries in its initial selector and inverse and $`\Theta(N^4)`$ dense mixed coordinates in the clique case. The same normal is used on all terms and all ties are retained since deficits of a sum add. A point of the terminal added polytope may be any mixture of winning points. This conclusion prices exact restricted supports. A finite-error evaluation on original inputs does not automatically approximate an exposed support.

## Attribution and evidence

[CONTROL](../../../../../../CONTROL.md) gives the exact optimizer cover. [FACE, count.md](../face-transfer/count.md) at 31e6f84c55f6f7cfd5fabf987014f16ff606865a already combines shattering, padding and the fixed-error shift for $h=1$. The [supervisor's matching-sections comparison](../../reports/2026-12-29-193616-matching-sections.md) at 3209fe62638f13a3b5c60df5588f16f8cdaa650b applies a corruption bound with entrywise errors and distorted factors. Here padding is possible because the defect is constant across a row of a fixed-point table. Grouping the positions permits growing $h$ and growing absolute tolerance. (3) and the information estimate price good rows without any exceptional-error bound. None of these results infers a small support defect from a small negative lift.

[Defect.lean](Defect.lean) checks the grouping identity and scalar inversion in `grouped` and `price`. The nonnegative rank, shattering and probability steps remain human proofs with the stated external rank theorem. The cost comparison and replay details are in the accompanying controls.
