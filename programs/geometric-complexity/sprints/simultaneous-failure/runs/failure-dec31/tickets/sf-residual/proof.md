# One residual rank budget per translation

**Claim for independent review · [faces](../../../../../../OBLIGATIONS.md).** This is a structural lower bound on a decomposition of slack differences. The [unrestricted cubic bound](../../../../SPRINT.md) remains open. The [supervisor's prefix argument](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678` supplies the menu estimate and builds on [the selector pivots](../sf-partition/flag.md) at `d4c9a3ce842877664036ec14304cceef430820ff`. The additional step here is to charge **one residual at a single translation** across the whole flag. We give the complete argument.

## Statement

Let $`n,p,t,m`$ be positive integers with $`p+t+m\le n`$. Let $`v(w)`$ list the singles and distinct unordered pair products of a binary word $w$ of length $n$, and put $`C_n=\mathrm{conv}\{v(w)\}`$ in dimension $`D=n(n+1)/2`$. Take any nonempty real polytope $Q$ in this space and any real polyhedron $P$ with $b$ inequalities, arbitrary equations and an affine map $`\pi`$ onto $`R=C_n+Q`$. Fibers may be unbounded. Write $`s_i`$ for the affine slack of inequality $i$, nonnegative on $P$.

For every vertex $q$ of $Q$ and every $`(j,x,y)`$ with $`1\le j\le p`$, $`x\in\{0,1\}^t`$ and $`y\in\{0,e_1,\ldots,e_m\}`$, fix any one point of $P$ over $`q+v(e_j,x,y,0)`$. The four banks consist of selector, control, payload and spare bits. Each $e$ denotes the indicated unit vector in its bank. Write $`s_i(q,j,x,y)`$ for the slack there. Define a matrix with $b$ rows and columns $`(j,x,k)`$ for $`1\le k\le m`$ by
```math
 F(q)_{i,(j,x,k)}=s_i(q,j,x,e_k)-s_i(q,j,x,0).
```

For each physical row $i$ fix $`L_i\ge1`$ real linear spaces of functions on those columns, each of dimension at most $`d_i`$. Suppose matrices $`G(q)`$ satisfy the following.

* Each row $i$ belongs to one of its spaces, chosen separately for each $`i,q`$.
* Its entry is zero if **both** endpoint slacks defining the corresponding entry of $`F(q)`$ are zero. All other signs and magnitudes are unrestricted.
* For every vertex $q$, the real rank of $`H(q)=F(q)-G(q)`$ is at most $r$. The row and column spaces of $`H(q)`$ may vary without restriction with $q$.

Then
```math
 \boxed{ptm\le pr+\sum_{i=1}^b\min\{p,25d_i+12\log_2 L_i\}.}           \qquad (1)
```

## The common faces and the parent equations

Fix a binary array $`\sigma`$ with $p$ rows and $t$ columns. At step zero restrict the target to one selector and zero spares. With selector bits $`u_l`$ this minimizes $`(\sum_l u_l-1)^2`$ plus the sum of the spare bits. At time $`h=1,\ldots,t`$ minimize on the preceding target face
```math
               \sum_l u_l\big(\sigma_{lh}+(1-2\sigma_{lh})x_h\big).
```
Both scores are affine on the displayed coordinates since binary squares equal singles. The second is the mismatch indicator at the selected label. At every step zero is attained. Thus the resulting target face $`C^h`$ is the convex hull of the words at all labels $j$ with $`x_{\le h}=\sigma_{j,\le h}`$, arbitrary suffix and arbitrary payload, with the step-zero restrictions understood. This follows since a convex combination is minimizing precisely when all terms of positive weight minimize.

Write $`\mathrm{dir}(X)=\mathrm{span}(X-X)`$. At each step, including zero, choose a linear price maximizing on just the indicated target subface within its parent. Use the same price on the preceding faces of $Q$ and $R$, starting with the full bodies. Call the resulting faces $`Q^h,R^h`$. We can ensure
```math
       R^h=C^h+Q^h,\qquad \mathrm{dir}(Q^h)\subseteq\mathrm{dir}(C^h).  \qquad (2)
```
Indeed the maximum on a sum is the sum of the maxima, with equality exactly when both terms maximize, giving the first assertion inductively. Prices constant on $`C^h`$ form the orthogonal complement of its direction space. Within this complement strict comparisons with the other target parent vertices hold on a nonempty relatively open set, by the scores above with reversed sign. For each pair of negative parent vertices whose difference lies outside $`\mathrm{dir}(C^h)`$, equality of their readings defines a proper hyperplane there. A finite union of proper hyperplanes has empty interior, since each complement is open dense and their finite intersection is dense. Avoid them all. The maximizing negative vertices now differ only in target directions and span the negative face affinely. This proves (2), also for lower-dimensional parents. These choices can be made once per prefix for the full tree, before choosing later bits.

Let $`P^h=P\cap\pi^{-1}(R^h)`$ and let $`J_h`$ consist of inequalities vanishing throughout $`P^h`$ but not throughout $`P^{h-1}`$ for $`1\le h\le t`$. These sets are disjoint along a history. For $`1\le k\le m`$ use the linear readings on the output
```math
             B_{hk}=x_h y_k-\sum_l \sigma_{lh}u_l y_k .                \qquad (3)
```
Products here denote output coordinates. Each reading is zero on $`C^h`$, so (2) makes it constant on $`R^h`$.

On $`\mathrm{dir}(P^{h-1})`$, the linear parts of the slacks in $`J_h`$ determine the linear parts of all $`B_{hk}\circ\pi`$. To prove this, take any direction annihilated by these slack differentials. It respects the equations and all zeros throughout the parent. Choose a point of $`P^h`$ strict on every row not identically tight there, by averaging one strict witness per such row, or any point if there are none. At this point both sufficiently short steps along the direction are feasible in $P$, since all tight slacks are preserved. Earlier exposing prices are constant on the parent, so both steps remain in it. The new price cannot improve in either sign and is linear on differences, hence both steps remain in $`P^h`$. Equation (3) is constant there. This proves the kernel inclusion. Sending the vector of slack changes to the vector of reading changes is therefore a well-defined linear map on its image. Extending by a basis gives a single matrix $`A_h`$ with columns indexed by $`J_h`$ that works on **the entire lifted parent**, independent of all subsequent choices.

Choose one vertex $q$ of $`Q^t`$. Each maximizing face is the hull of its maximizing parent vertices, so this is also an original vertex. Let $`I_h`$ denote all columns $`(j,x,k)`$ with $`x_{\le h}=\sigma_{j,\le h}`$, including all payload indices. In particular $`I_0`$ is the full column set. For any $`q'`$ a vertex of $Q$ in $`Q^{h-1}`$ and any column in $`I_{h-1}`$, both fixed preimages belong to $`P^{h-1}`$ by (2). Their output difference in (3) gives
```math
 A_h F(q')[J_h,(j,x,k)]=(x_h-\sigma_{jh})e_k .                        \qquad (4)
```
Here brackets restrict rows and columns. In particular for $q$ and each $j$, take a word matching through $`h-1`$ and taking the opposite bit at $h$, with any fixed suffix. On the $m$ columns for that word the right side is the identity up to a common sign. The corresponding submatrix of $`F(q)`$ on $`J_h`$ has rank $m$.

## Summing the residual ranks only once

For every column in $`I_h`$ the two points at $q$ lie in $`P^h`$. Both endpoint slacks are zero on $`J_h`$, whence
```math
               F(q)[J_h,I_h]=G(q)[J_h,I_h]=H(q)[J_h,I_h]=0 .
```
Set $`r_h=\mathrm{rank}\,H(q)[J_h,I_{h-1}]`$. Removing the zero columns in $`I_h`$ leaves this rank unchanged. Choose a nonsingular minor of order $`r_h`$ in the block on $`J_h`$ and $`I_{h-1}\setminus I_h`$, ignoring empty choices. Such a minor exists by taking independent columns and then independent rows on those columns. The chosen row sets are disjoint and so are the chosen column sets. Every later column belongs to $`I_h`$ and is zero on $`J_h`$. In increasing time order the combined matrix is block lower triangular with nonsingular diagonal blocks. Successive diagonal blocks force any vector in its kernel to vanish, so
```math
                       \sum_h r_h\le\mathrm{rank}\,H(q)\le r .          \qquad (5)
```
This is a single minor at a single translation. No summation of ranks across translations or across labels was used.

For each label and time the opposite-word submatrix in (4) now has rank at least $`m-r_h`$ in $`G(q)`$, since the columns of a sum lie in the sum of the two column spaces. Charge that label to each row of $`J_h`$ nonzero on at least one of these columns of $`G(q)`$. There are at least $`m-r_h`$ such rows, even if this lower bound is negative. Each physical row is charged at most once per label, at a single time. If $`N_i`$ counts the charges to row $i$, then on every history
```math
                    \sum_i N_i\ge ptm-p\sum_h r_h\ge ptm-pr .          \qquad (6)
```

## The probability estimate

We prove the estimate needed to count the labels a row can serve after the whole history is known. Sample $`\sigma`$ with independent fair entries. Consider $`L\ge1`$ fixed systems. In one system, for each $`j,x`$ let $`U_{j,x}`$ be a fixed subspace of a common vector space of dimension at most the integer $d$. Different systems may use different ambient spaces of this size. Write
```math
 \begin{aligned}
 B_j(h)&=\sum_{x:\ x_{\le h}=\sigma_{j,\le h}} U_{j,x},&
 W_S(h)&=\sum_{j\in S} B_j(h),\\[0pt]
 C_S(h)&=\#\{j\in S:B_j(h-1)\not\subseteq W_S(h)\}
 \qquad (1\le h\le t).
 \end{aligned}
```
The sums are subspace sums, with the empty sum zero. The spaces decrease with time. Let $M$ be the largest $`C_{[p]}(h)`$ over all times and all systems, where $`[p]=\{1,\ldots,p\}`$. We claim
```math
                       \mathbb E M\le 25d+12\log_2 L .                 \qquad (7)
```

First fix a system, $S$ and $h$. Given the earlier prefixes in $S$, reveal their next bits one label at a time in fixed order. Keep the span $W$ of the revealed children, initially zero. Count a trial if the upcoming label's parent $`B_j(h-1)`$ is not contained in the current $W$. This decision precedes its next bit. Since the parent is the sum of its two possible children, on a trial at least one of the equiprobable children increases $`\dim W`$ by at least one. With $Z$ trials so far and $`\lambda=4/3`$, the conditional mean of the multiplier of $`\lambda^Z 2^{-\dim W}`$ is at most $`\lambda(1+1/2)/2=1`$ at a trial and at most one otherwise. Iterating the conditional means from initial value one gives a final expectation at most one. Every label counted in $`C_S(h)`$ incurred a trial because the partial span lies in the final one. Since $`\dim W\le d`$, we get
```math
                       \mathbb E\lambda^{C_S(h)}\le 2^d .              \qquad (8)
```

Independently put each label in a training set $T$ with probability one half, leaving $`S=[p]\setminus T`$. Within each system use just the times at which $`\dim W_T(h)`$ decreases strictly from $`\dim W_T(h-1)`$. There are at most $d$ such times. Let $`Z_T`$ be the largest held-out count $`C_S(h)`$ over all systems at their respective selected times, with zero included. Condition on $T$ and all its words. The times are then fixed and the held-out words remain independent and uniform. Bound the exponential of the maximum by one plus the sum of the exponentials over the selected pairs of system and time. By (8),
```math
                      \mathbb E\lambda^{Z_T}\le 1+Ld2^d.               \qquad (9)
```

Conversely fix the full history and select one maximizing system and time for $M$ before splitting. When $`M\ge2`$, for each counted label designate another counted label. With probability $`1/4`$ the first is held out and the designated one is in training. The latter's parent contains a vector outside the new full sum, so the training sum decreases strictly at this time. The former's parent likewise escapes the new held-out sum. The number of these events occurring together is therefore bounded by $`Z_T`$, since they count distinct held-out labels at one selected time. Taking expectations over the split gives $`M\le4\mathbb E_T Z_T`$ in this case. Including $`M\le1`$ gives $`M\le1+4\mathbb E_T Z_T`$ in all cases.

Convexity of the exponential gives $`\lambda^{\mathbb E Z_T}\le\mathbb E\lambda^{Z_T}`$ by averaging its tangent inequality at the mean. Hence
```math
 \mathbb E M\le1+4\log_{4/3}(1+Ld2^d)
       \le 1+12\log_2 L+24d .
```
Indeed $`(4/3)^3\ge2`$ and $`1+Ld2^d\le L2^{2d}`$ because $`2^d\ge d+1`$ for integral $`d\ge0`$ by induction. For $`d\ge1`$ absorb the one into $`25d`$. At $`d=0`$ all counts vanish. This proves (7).

## Applying the estimate to the physical rows

Fix $i$. Each allowed function space $E$ gives one system in its dual $`E^*`$ by taking $`U_{j,x}`$ to be the span of evaluation functionals at $`(j,x,k)`$ for all $k$. These systems are fixed before sampling the history. Take $d$ to be their largest dimension, at most $`d_i`$.

When the row is charged at time $h$, choose the space housing row $i$ of $`G(q)`$. Denote this row function by $g$. Every functional of $`W_{[p]}(h)`$ kills $g$ since the row vanishes on **all** columns in $`I_h`$. For each charged label $j$ some evaluation on its opposite word does not kill $g$. This evaluation belongs to $`B_j(h-1)`$, so $j$ is counted by $`C_{[p]}(h)`$ for this one system. Thus $`N_i\le M`$ for this menu on every history, even though $q$, the space and all charges can depend on the entire history. Also $`N_i\le p`$. By (7),
```math
                    \mathbb E N_i\le\min\{p,25d_i+12\log_2 L_i\}.
```
Taking expectations in (6) and summing these upper bounds proves (1). This uses no independence across physical rows.

**Scope.** The proof is a hand derivation. For $`p=t=m=\lfloor n/3\rfloor`$, if $a$ counts a lift of $Q$, a bound $`r\le tm/2`$ together with $`\sum_i(d_i+\log_2 L_i)\le C(a+b)`$ at fixed $`C\gt0`$ would imply $`a+b\ge ptm/(50C)`$. Neither premise follows here. The statement uses no common residual span and no representation of the negative body. Independent review and priority are separate questions.
