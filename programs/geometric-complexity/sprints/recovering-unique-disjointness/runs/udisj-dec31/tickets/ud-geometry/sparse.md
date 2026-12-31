# Paying for a weighted sum by the dimension it eliminates

**Selection by dimension, sharpened.** Fix $`M\ge1`$ subspaces of the real symmetric $n$ by $n$ matrices, each of dimension at most $`d\ge1`$. Singles are diagonal and pairs off-diagonal. Prescribe any $k$ retained bits. It suffices that

```math
 n-k\ \ge\ 2400\sqrt d\,\log_2(2M).                                    \qquad (1)
```

There is one exposed face $F$ of $`C_n`$ with a unique completion for each primary word, projecting onto $`C_k`$ by the prescribed principal projection $P$. For every listed space $V$,

```math
 P\big(\mathrm{span}(F-F)\cap V\big)=\{0\}.                            \qquad (2)
```

For $M=1$, $`80\sqrt d`$ spare bits suffice. Thus the order is sharp for one space by the [lower example with arbitrary affine projection](digits.md#why-a-dimension-term-is-necessary) at `0c5da0c71362eec19e213e61e3cb8b878e68005f`. For many spaces the order is sharp for the matrix test used here when sufficiently many primary positions are available. We give that separate lower bound in Section 5. The [earlier grid rule](digits.md#a-rule-in-terms-of-dimension) can still save bits for very long lists.

Under the edge cover of [selection, Section 1](selection.md#1-selection-and-use), choose a generic price exposing $F$. Every edge of the negative face is in $`\mathrm{span}(F-F)`$ and belongs to some listed space, so every such edge projects to zero. Thus the projected negative face is a point, even when the face itself moves. The resulting sum is exactly a translate of $`C_k`$. The same one translation, one lift of cost at most $b$ and one preimage per column give zero residual for all rows as there, and $`b\ge(3/2)^k`$ by C1. No small cost is assumed for a body supplying the cover.

## 1. A rank inequality for short integer vectors

For any space $K$ of real symmetric matrices on the current labels and $`j\ge0`$ define

```math
 R_j(K)=\max\{\dim K v:v\in\mathbb Z_{\ge0}^{\,N},\ \|v\|_1\le4^j\},
 \qquad K v=\{Z v:Z\in K\},
```

where $N$ is the current number of labels. In particular $`R_0`$ is the largest rank of a single column evaluation. Write $`R_j=R_j(K)`$. We claim

```math
 \dim K\ \le\ \sum_{j\ge1}\frac{2R_{j-1}R_j}{2^{j-1}}.                \qquad (3)
```

**One stage.** Fix a subspace $`L\subseteq K`$, an integer $`j\ge1`$ and $`m=2^j`$. We can impose zero on at most $`R_j`$ columns of matrices in $L$ so that every single column evaluation on the remaining space has rank at most $`2R_j/m`$.

To prove it, build $m$ successive additions to a test vector, starting at zero. At each step let $v$ be its current value and $`r=\dim Lv`$. Choose $r$ coordinate positions $T$ that read out $Lv$ injectively. Let $`L_0`$ be the matrices of $L$ with columns $T$ zero. By symmetry these matrices also have rows $T$ zero, so $`L_0v=0`$. Let $i$ maximize $`l=\dim L_0 e_i`$. When the label set is empty the stage is immediate.

We can choose an integer $`1\le t\le m`$ with

```math
 \dim L(v+t e_i)\ge r-r/m+l .                                        \qquad (4)
```

Indeed, choose $r$ matrices in $L$ whose evaluations at $v$ read on $T$ give the identity. After the addition the readings are $I+tB$ for a fixed real square matrix $B$. The sum of the nullities at the $m$ choices is at most $r$, since the kernels are eigenspaces at distinct eigenvalues $`-1/t`$. For completeness, a relation among vectors from these kernels isolates each term upon applying the product of $`B-\lambda I`$ over the other eigenvalues $`\lambda`$. For some $t$ the readings retain rank at least $`r-r/m`$. The entire space $`tL_0e_i`$ also occurs on evaluation at the new vector and reads zero on $T$. This proves (4), including the case $r=0$.

Keep the chosen addition but use the original $L$ again at the next step. All test vectors have mass at most $`m^2=4^j`$, so every rank is at most $`R_j`$. Summing (4) gives $`\sum l\le2R_j`$. At some step $`l\le2R_j/m`$. Use that step's $T$ to obtain the asserted remaining space.

**Successive stages.** Start with $K$. At stage $`j=1,2,\ldots`$ apply the preceding conclusion to the remaining space. Before stage $j$ each column evaluation has rank at most $`2R_{j-1}/2^{j-1}`$, also a valid bound at the first stage. Imposing the zero columns therefore costs at most the corresponding summand of (3) in dimension. Eventually $`2R_j/2^j\lt1`$ since $`R_j\le\dim K`$, so all columns vanish and the remaining space is zero. This proves (3).

A useful consequence, by summing a geometric series, is

```math
 \left(\forall j\ge0,\ R_j\le A\,2^{j/3}\right)
 \quad\Longrightarrow\quad
 \dim K\le\frac{2\cdot2^{1/3}}{1-2^{-1/3}} A^2\le16 A^2 .             \qquad (5)
```

**Comparison.** For a basis $`Z_i`$ of $K$, the homogeneous quadratic map with components $`x^\top Z_i x`$ has Jacobian rows $`2(Z_i x)^\top`$. The generic bound $`\dim K\le r(r+1)/2`$ for its maximum Jacobian rank $r$ already follows from [de Bondt, Theorem 2.1, v1, 2 November 2017](https://arxiv.org/pdf/1711.00904v1#page=2) over the reals. Indeed, invertible changes cannot make any component's gradient vanish because the forms are independent. See also the direct rank descent in [the generic evaluation argument](digits.md#a-generic-evaluation-of-symmetric-matrices). The extra control used here is the **total nonnegative integer weight** needed at each rank. A large generic rank alone gives no digit budget for the test below.

## 2. Equations and the order of completion

Keep all primary bits available. At a step choose $h$ unused auxiliary labels to store digits of one weighted sum of the other current bits. Let $w$ have entries $`1,2,\ldots,2^{h-1}`$ in powers of two on those labels and zero elsewhere. Use a nonnegative integer vector $v$ supported on the other current labels with $`\|v\|_1\lt2^h`$. Impose on words $z$

```math
 (v-w)\cdot z=0 .                                                     \qquad (6)
```

Remove the storage labels from further use. The earlier sums may read later digits. Once all equations have been chosen, pin unused auxiliary labels to zero and fill the storage groups in **reverse** order. Every primary word has exactly one completion. Maximizing minus the sum of squared discrepancies, reducing bit squares to singles, gives precisely this face. The score on the whole cube is zero on the completions and strictly negative everywhere else.

For each listed space, start with $K=V$. At each step update $K$ by

```math
 K\longleftarrow \pi\{Z\in K:Z(v-w)=0\},                             \qquad (7)
```

where $`\pi`$ keeps the principal matrix on the remaining labels. The direction of any two completed words is a difference of matrices $`zz^\top`$, and each satisfies the matrix equation in (7) on the current labels. Thus the projection of any original direction in $`\mathrm{span}(F-F)\cap V`$ remains in $K$ throughout. A zero ending space proves (2). In fact this test suffices for every original matrix in $V$ killing all the equation vectors extended by zero, regardless of membership in the face span.

Both passing to a subspace and principal projection can only decrease each $`R_j`$. For projection extend a test vector by zero and drop output coordinates. We can therefore reason about the remaining ranks before any completion is filled.

## 3. One space

For $`d'=\dim K\gt0`$, define

```math
 A=\max_{v\ne0}\frac{\dim K v}{h(v)},\qquad
 h(v)=\lceil\log_2(1+\|v\|_1)\rceil ,
```

over nonnegative integer vectors. The maximum exists since the numerator is bounded and some unit vector gives positive rank. Now $`R_j\le(2j+1)A`$, so (3) gives

```math
 d'\le 2A^2\sum_{j\ge1}(4j^2-1)/2^{j-1}=92A^2.
```

A maximizing vector of cost $h$ has rank at least $`h\sqrt{d'}/10`$, in particular $`h\le10\sqrt{d'}`$. Reserve two disjoint candidate groups of $h$ spare labels each. Split this vector as the part supported on the first group and its complement in the vector. One part has rank at least half the original by subadditivity. Take it as $v$ and choose the candidate storage group disjoint from it. On $K$ at least one of the evaluations at $v-w$ and $-w$ has rank at least $`\dim K v/2`$ by differencing. Use that equation, allowing an all-zero reading.

Consequently (7) lowers $`d'`$ by at least $`h\sqrt{d'}/40`$. This lowers $`\sqrt{d'}`$ by at least $`h/80`$. Starting with at least $`80\sqrt d`$ spare labels, there are always at least $`80\sqrt{d'}`$ left, enough for the two candidate groups. Each step spends only $h$ of them, and the dimension strictly decreases to zero.

## 4. Many spaces on the same digits

Work in phases. Suppose all current spaces have dimension at most $`D_0\ge1`$, initially $`D_0=d`$. In a phase enforce, in increasing order of $`j\ge0`$, the bounds

```math
 R_j(K)\le u_j=\tfrac18\sqrt{D_0}\,2^{j/3}
 \qquad\text{for every current space}.                                \qquad (8)
```

Skip scales with $`u_j\ge D_0`$ and stop the phase there. By monotonicity all earlier bounds persist. At the end (5) bounds every remaining dimension by $`D_0/4`$.

For scale $j$ use steps of

```math
 h=\lceil\log_2(1+M^2\,4^j)\rceil\le2(j+\log_2(2M))
```

bits each. While the bound fails, designate any $h$ available spare labels for storage and look at the projected spaces $`\pi K`$ **before** choosing the sum. For each violating projected space, indexed by $i$, take a vector $`v_i`$ of mass at most $`4^j`$ giving rank greater than $`u_j`$ there. Extend by zeros on storage. Then $`\dim K_i v_i\gt u_j`$ also holds before projection. Use

```math
 v=\sum_i b_i v_i,\qquad b_i\in\{0,\ldots,M\}.
```

The mass fits the digits. There is a choice for which evaluation at $v-w$ has rank greater than $`u_j/2`$ on **every** such $`K_i`$. With the other coefficients fixed, two bad choices of $`b_i`$ would give by differencing rank at most $`u_j`$ for evaluation at a nonzero multiple of $`v_i`$. Thus at most one value is bad. Under independent uniform choices the failure probability is at most $`M/(M+1)`$. If all projected spaces already satisfy the bound use zero.

After (7), any space still violating (8) must have violated it on the intermediate projection too, hence lost more than $`u_j/2`$ dimensions in this step. If there are $p$ steps, some space violated just before the last and therefore at the end of the first $p-1$ steps by monotonicity. Thus $`p\le1+2D_0/u_j\le3D_0/u_j`$ for the scales in use. This prefix bound applies also to a potential next step, so the storage budget does not depend on guessing when to stop.

The phase spends at most

```math
 48\sqrt{D_0}\sum_{j\ge0}(j+\log_2(2M))\,2^{-j/3}
 \ \le\ 1200\sqrt{D_0}\log_2(2M)
```

bits since $`2^{-1/3}\lt4/5`$. Replacing $`D_0`$ by $`D_0/4`$ until it falls below one proves (1). Existence of the choices is deterministic. Randomness was used only for a counting argument.

## 5. A lower bound for this matrix test

Fix integers $`s,M\ge1`$ and $`k\ge Ms`$. Take $M$ disjoint blocks of $s$ primary positions, with $`V_i`$ all symmetric matrices supported on the corresponding principal block. Each has dimension $`d=s(s+1)/2`$. Suppose linear equations

```math
 Bx+Cy=f
```

on primary and auxiliary bits admit a completion for every primary word. Suppose also that, for each listed space, every matrix in that space annihilating the transposed coefficient matrix has zero primary projection. This is the sufficient test certified by (7) with homogeneous equations. Then the number of auxiliary bits is at least

```math
 s\log_2(M+1).
```

Indeed, in each block the columns of $B$ must be independent. A nonzero dependence vector $a$ supported there would give a surviving matrix $`aa^\top`$ after extending $a$ by zeros.

For any finite sequence of real vectors the number of distinct subset sums is at least the number of linearly independent index subsets, including the empty one. Induct by deleting the last vector. A zero vector makes no difference. A nonzero vector adds at least one new sum per occupied coset of its span, by translating the furthest old sum along that line. Apply induction to the preceding vectors in the quotient to count these cosets. Independent index sets there correspond to independent sets including the last vector.

After choosing $`j\lt s`$ independent columns from the blocks, each block has at least $s-j$ further columns outside their span. Counting ordered extensions and dividing by factorials gives at least $`\binom sj M^j`$ independent sets of each size $`0\le j\le s`$. Thus $Bx$ takes at least $`(M+1)^s`$ values. These must be covered by $f-Cy$, proving the bound.

This proves sharpness for the explicit annihilation test with prescribed primary bits. The actual face span may satisfy additional equations. This many-space lower bound does not rule out other faces, projections or certificates using tightening.

## 6. Verification on the published proof

[Storage.lean](Storage.lean) checks (4) in the proof at `057a4ace9bf1753c65d66c34edbf35c34c681a57`. Use the [rank replay command](rank.md#replay-and-coverage) with `Storage.lean` in place of `Symmetric.lean`. Both `oneSmallKernel` and `rankStep` printed only `propext`, `Classical.choice` and `Quot.sound` with warnings fatal and trust zero.

In `rankStep` take the domain to be the current space $L$ in Section 1. The linear maps $`f,g`$ are the evaluations at $`v,e_i`$. The readout $p$ takes coordinates in $T$ and $s$ is any linear section of $pf$. The theorem's subspace argument is $`L_0`$, on which $f$ and $pg$ vanish by symmetry and the choice of $T$. Use the $m$ nonzero real increments $`1,\ldots,m`$ as the theorem's finite set. The conclusion after multiplying (4) by $m$ holds for one of them. The Lean argument computes the sum of eigenspace dimensions and uses rank-nullity on the restriction of $p$ to the image of $f+tg$. Instantiation, the passage through the scales and the geometry are hand proofs.

Run `python3 -B checks.py` here. In [the storage test](checks.py) the first equation uses three bits to read $`y=\alpha x_1+x_3+z_0`$. The second uses two bits to read $`z=x_2+x_4`$, with $`z_0`$ its low bit. Use the matrix spaces on primary blocks $`\{1,2\}`$ and $`\{3,4\}`$ and a third space obtained from the first by copying its first coordinate onto the low bit of $y$ on both matrix axes. A zero coefficient $`\alpha`$ leaves a one-dimensional projected direction in the first space. At $`\alpha=1`$ the storage term cancels that coefficient in the third space. At $`\alpha=2`$ all three pass. The script computes the two successive projected dimensions by taking the rank increase when appending the retained readings to the constraint rows. It also checks unique completion and 23,040 row and word scores across all three choices, including every losing word. The three repeated pairs of standard basis vectors give exactly 16 subset sums as in Section 5. These tests have no asymptotic force.
