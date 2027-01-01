# No number of independent full-spark blocks suffices

TUPLE · [pin](../../../../../../OBLIGATIONS.md) · 1 January 2027. Author proof for the [direct model](../../../../../objective-mixtures/MODEL.md) and [independent tuple test](../../../../TRANSFER.md#6-coordinated-recovery). The number, sizes and dimensions of the blocks may all vary with the addition and the size.

**Answer.** Take $`D=n(n+1)/2`$ and $`r=\lfloor n/12\rfloor`$. Suppose the chosen addition has a lift with $`a=O(D\log D)`$ inequalities whose invisible slack changes split on disjoint coordinate blocks and have full spark on each. Then for all sufficiently large sizes there is a test on $`m=r`$ bits with

```math
                     (3/2)^{m/t}\ge\exp(\Omega(n^{1/64})).
```

Thus **every fixed** $`n^{2+\delta}`$ is exceeded. There is no bound on block count beyond the number of coordinates. The proof permits arbitrary losses away from the tested contacts as specified by the original table. It uses one common vertex for the recovered subtable. It allows different tests to kill different single hits.

In fact the conclusion holds with **both** deviations below.

* The model subspace $`H_0=\bigoplus_j H_j`$ on disjoint coordinate blocks $`J_j`$ may have projection defects
```math
 \Delta=\max_{j,\ S\subseteq J_j}
 \left(\min(|S|,\dim H_j)-\dim\mathrm{pr}_S H_j\right).
```
* The actual invisible space $`H`$ may differ from $`H_0`$ with
```math
 c=\dim H+\dim H_0-2\dim(H\cap H_0),\qquad
 c+\Delta=o\left(\frac{n^2}{\log^3 n\,(\log\log n)^2}\right).
```

Only the **largest** individual defect enters. The global distance allows changes coupling different blocks. The model need not be contained in the slack direction space. For exact products the cost range can also be raised to $`a=O(n^{8/3-\epsilon})`$ for fixed $`0\lt\epsilon\lt2/3`$, with exponent $`\epsilon/64`$ in place of $`1/64`$.

The main point is to probe only a **small square** of a random partition made on a large set of labels. This retains a large ambient space to test every fixed group of slack coordinates, while only labels actually used by the square must be reserved for later laws. Every stage must force one previously large remaining hidden space down to the defect threshold. The same block can never pay that transition twice.

## 1. Direction spaces and the exact premise

The proof also applies to an arbitrary nonnegative representation of length $`a`$, $`T_\lambda(z)=d_\lambda^\top j(z)`$ of the deficit table with nonnegative rows and columns, fixed on all real mixture prices and all actual vertices $`z`$. Write $`M`$ for the span of changes of its columns. Evaluation at pure masks of size $`r`$ gives a linear map $`P`$ from $`M`$ to the space of quadratic functions on that layer, mapping changes to pure loss differences. Every representative satisfies

```math
              d_\lambda^\top x=\mathbb E_\lambda(Px)(A)\quad (x\in M),
              \qquad H=\ker P .                                            \qquad (1)
```

This follows on column differences by cancellation of the common support value. One can enlarge $`M`$ as long as (1) holds for the allowed representatives. For a lift take $`M`$ to be the direction space of feasible slacks, $`P`$ given by negative readings, and $`j(z)`$ the slacks of fixed preimages. The projection is constant along slack-preserving directions by boundedness of its image. Supporting multipliers exist by linear programming duality even with free equations and unbounded fibers. They satisfy (1). We require just one such representation of the given body and count its actual $`a`$ once.

Use [the tied word lemma](../tp-tuple-budget/dual.md#2-the-tied-word-argument) at `aa5f9a31de9d3c4397b3c632f9425e9c05d9afc4` together with [selection](../tp-tuple-budget/selection.md) and [positive conversion](../tp-tuple-budget/spans.md). Fix $`k=\lfloor n^\kappa\rfloor`$, with $`\kappa`$ as in the claimed exponents. Suppose no one-vertex exact support test on $`k`$ bits exists. Set

```math
                  E=\left(64(1+k+\binom k2)\right)^{32}.
```

A word cube in mode $`01`$ may have up to $`r`$ independent bits, singleton free labels, complementary pairs, fixed ones including two pins, and at least $`r+2`$ fixed zeros. Include at least one complementary pair, spare if necessary. Call masks hitting every word once or twice tight. At **any** law on tight masks, with full winning list $`F`$, let $`M_F`$ be the span of changes of columns from $`F`$. If $`V`$ is the space of layer quadratics vanishing on those tight masks, then

```math
                      \dim V-\dim(V\cap PM_F)\le E .                       \qquad (2)
```

Indeed the tied lemma first refines within the tight laws while preserving strict losers. Then the padded subset evaluations are injective on $`V`$ and give a surviving table. Deficiency at least $`E`$ there gives the forbidden test by selection. In particular (2) holds for any subspace of $`V`$, and the law and $`F`$ stay fixed while applying it to different cubes tight for that law. We will use the mixed differences of word losses on two free variables. They lie in $`V`$ and equal the products of the two signed membership changes on the **entire** layer, since $`g(j)=(j-1)(j-2)/2`$ has second difference one.

## 2. What remains after a certificate

Suppose a preceding law $`\lambda_0`$ has been chosen and $`K`$ is the union of all positive supports of the selected representatives so far. The invariant is
```math
 M_*=\{x\in M:x_K=0\},\qquad
 M_{F_0}\subseteq M_*,\qquad \mathbb E_{\lambda_0}P x=0\quad(x\in M_*).
```
Here $`F_0`$ is its entire winning list. The last identity uses the most recent representative alone. Initially take $`K=\varnothing`$, $`M_*=M`$, no preceding law. Denote vectors supported off $`K`$ in a space $`L`$ by $`L_{\bar K}`$, so the hidden kernel on $`M_*`$ is $`H_*=H_{\bar K}`$.

For a new law $`\nu`$ take $`\lambda=(1-\xi)\lambda_0+\xi\nu`$ at one sufficiently small $`\xi\gt0`$, or $`\lambda=\nu`$, $`\xi=1`$ initially. Strict gaps to any previous winner keep all earlier losers out, uniformly over the finite list of new defining masks and thus over their hull. Any representative $`d`$ at the new law satisfies
```math
                     d^\top x=\xi\,\mathbb E_\nu(Px)(A)\quad(x\in M_*).   \qquad (3)
```
If $`I`$ is its positive support, every winning column there is zero on $`I`$ by nonnegativity. Thus replacing $`K`$ by $`K\cup I`$ preserves the invariant, with **all** winners kept. There is no accumulated approximation in (3).

Fix a size threshold $`h`$. Partition coordinates into parts $`L`$ of size at most $`h`$, keeping every model block of size at most $`h`$ intact, grouping such blocks if convenient and dividing larger ones separately. Call the latter blocks large. For a block $`J_j`$ put
```math
            b_j(K)=\dim (H_j)_{\bar K}
                  =\dim H_j-\dim\mathrm{pr}_{K\cap J_j}H_j .
```
We seek a transition in a large block
```math
                       b_j(K)\gt\Delta\ \ge b_j(K\cup I).                \qquad (4)
```

**If (4) fails in all large blocks**, take any linear space of vectors $`d`$ supported in $`I`$ and annihilating $`H_*`$. For each part $`L`$, the map restricting each $`d`$ to $`L`$ (zero elsewhere) and then evaluating on $`H_*`$ has rank at most $`\Delta+c`$.

To prove this, write $`H'=(H_0)_{\bar K}`$. The common subspace $`H_*\cap H'`$ has codimension at most $`c_1=\dim H-\dim(H\cap H_0)`$ in $`H_*`$ and at most $`c_0=\dim H_0-\dim(H\cap H_0)`$ in $`H'`$, by restriction. Each $`d`$ restricted as a functional to $`H'`$ belongs to a space of dimension at most $`c_0`$.

* For a union of whole blocks, evaluating the part on $`H'`$ just evaluates $`d`$ on the corresponding summands of $`H'`$. This has rank at most $`c_0`$. Passing to $`H_*`$ adds at most $`c_1`$.
* In a large block with $`b_j(K)\le\Delta`$, even arbitrary functionals on its remaining summand cost at most $`\Delta`$ dimensions. Again add at most $`c_1`$.
* Otherwise $`b_j(K\cup I)\gt\Delta`$. Thus $`|(K\cup I)\cap J_j|\lt\dim H_j`$ by the definition of defect. Write $`U=(I\setminus K)\cap J_j`$. Projecting the remaining summand to $`U`$ has rank $`b_j(K)-b_j(K\cup I)\ge |U|-\Delta`$ by subtracting the two projection ranks. Consequently the possible coefficient vectors on $`U`$ have dimension at most $`c_0+\Delta`$, since their evaluations on that summand have rank at most $`c_0`$. Restricting further to a part cannot increase the dimension. Coefficients on $`K`$ have no effect on $`H_*`$.

In the exact case the cost of each part is zero unless a large block is exhausted at this step. In particular two complementary blocks may alternate, but each gets at most one transition.

## 3. One stage on unused labels

Choose $`N`$ positions per bank in two banks. A position has two physical labels marked plus and minus, using $`4N`$ currently unused labels. Let $`v`$ be odd and $`N=vp`$. In each bank choose a partition of positions into $`p`$ groups of size $`v`$, and a sign per position. The chosen label in each position is called active. Write $`X,Y`$ for the $`N\times p`$ incidence matrices, with each nonzero equal to the chosen sign. Define the subspace of matrices
```math
                S=\{X C Y^\top:C\in\mathbb R^{p\times p}\}.
```
Fix $`1\le b\le p`$. The new masks use **only** groups $`1`$ through $`b`$ per bank. For each of the $`b^2`$ pairs take the union of the two sets of active labels, one new marker for this entire stage, and fixed zero padding to size $`r`$. Each earlier stage has a distinct marker. No earlier mask uses a current bank label. At the end of the stage retire only the labels of the $`2b`$ groups used, at most $`4vb`$ labels including their unused signs, and the marker. The other groups can be reallocated completely.

For a matrix $`Z`$ define $`R(Z)`$ at a mask to be the bilinear pairing of $`Z`$ with the two vectors of differences of plus and minus memberships in the banks. This is an injective linear map, by testing a pair with padding. On a new mask the reading is the corresponding entry of $`X^\top ZY`$.

**Before the signs and partition**, choose a linear map $`B`$ of the matrices into $`M_*`$ satisfying $`PBZ=R(Z)`$ whenever $`R(Z)\in PM_*`$. Take a section there and extend by zero on a complement. We have
```math
                         \mathrm{rank}(PB-R)\le E.                         \qquad (5)
```
Indeed take all $`4N`$ bank labels as individually free bits, with two outside pins, a spare complementary pair and all old markers on, leaving all old nonmarkers and padding off. Every old mask hits exactly once. Apply (2) at the preceding law to the mixed products, using $`M_{F_0}\subseteq M_*`$. Initially use a law at a pin with padding to obtain the same bound for $`M`$.

For each part $`L`$ of coordinates set $`U_L=\{B^\top d:d\text{ supported on }L\}`$, using ordinary matrix entry pairings. Then $`\dim U_L\le h`$. Suppose $`h\le N^2/256`$ and there are $`G`$ parts. By [the signed partition estimate](partition.md), one choice gives
```math
 \sum_L\dim(U_L\cap S)\le G(v+1)\eta p^2,\qquad
                  \eta=2^{-v}+2^{-(v+1)/2}.                             \qquad (6)
```

**After this choice**, take the new law as in Section 2 with generic positive weights on the $`b^2`$ masks. Let $`F`$ be the actual winning list there. Then
```math
 W=\{Z\in S^\perp:R(Z)\in PM_F\},\qquad
                    \dim S^\perp-\dim W\le 8v^2 E.                       \qquad (7)
```
It is sufficient to use the complement of the **entire** group product $`S`$, even though most group pairs were never requested.

Here are details of (7), using [the two-bank construction](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense/directions.md#the-common-price-and-the-required-directions). Write $`U,V`$ for ordinary incidence matrices on the $`2N`$ physical labels in each bank, with ones on active labels in their groups. For $`Z\in S^\perp`$, expand $`R(Z)`$ on physical cross products with coefficient matrix $`T`$ by replacing each position by its signed pair. Thus $`U^\top T V=X^\top ZY=0`$. All such $`T`$ are in the sum
```math
       \ker U^\top\otimes\mathbb R^{2N}+\mathbb R^{2N}\otimes\ker V^\top ,
```
by choosing complements to the two kernels. For the first kernel use active differences to a reference within each group, and the individual inactive coordinates. These give $`2v-1`$ slots per group. In parallel in every first group pick the same slot. In every second group pick one of the $`2v`$ physical slots, independently free across groups. Implement a first active difference by a complementary word pair. For an inactive slot keep it free and use a complementary pair on two active labels of the group. Put all unused bank bits off. Each first group of active labels hits once and each second group at most once. Turn on the earlier markers and leave the current one off, with pins and spare outside all masks as before. Every mask in the law is tight. Mixed differences put all the required products for this batch in the space of (2). Interchanging banks gives the other term. Modulo $`PM_F`$ the sum has dimension at most $`2(2v-1)2vE`$, proving (7).

## 4. The same support pays the rank

For genericity, for each possible support $`I`$ consider the linear span in $`\mathbb R^{b^2}`$ of the probability vectors of new mask weights at which some representative has that support. Avoid all the proper spans. A finite union of proper linear subspaces cannot contain the relatively open probability simplex, whose linear span is the whole space. Thus for **any** representative at the chosen law the same $`I`$ occurs at $`b^2`$ linearly independent weight vectors. Choose one representative for each of them. Their other winning lists need not agree with $`F`$. Each representative, and each part of it, annihilates $`M_F`$, because only the common support $`I`$ matters there.

Let $`\mathcal D`$ be the span of those representatives. From (3), (5), the rank of $`d\mapsto B^\top d`$ on $`\mathcal D`$ is at least $`b^2-E`$. Indeed on replacing $`PB`$ by $`R`$ in the evaluations (3) we get all $`b^2`$ independent pair readings in their span, at a common nonzero scale. Restricting to their actual section loses at most the rank in (5).

Suppose no transition (4) occurs. Every $`d\in\mathcal D`$ annihilates $`H_*`$ by (3). For a part $`L`$ write $`d_L`$ for zeroing the other coordinates. If $`d_L`$ kills $`H_*`$, then $`B^\top d_L\in W^\perp`$. Indeed for $`Z\in W`$ choose $`z\in M_F`$ with $`Pz=R(Z)`$. We have $`z\in M_*`$, $`PBZ=R(Z)`$ and $`BZ-z\in H_*`$. Both terms in the decomposition of $`BZ`$ are killed by $`d_L`$.

The rank cost of taking this kernel is at most $`\Delta+c`$ per part by Section 2. By (7) the space $`W^\perp`$ contains $`S`$ with excess dimension at most $`8v^2E`$. Consequently
```math
 b^2-E\le\sum_L\mathrm{rank}(d\mapsto B^\top d_L)
        \le G\big(\Delta+c+8v^2 E+(v+1)\eta p^2\big).                      \qquad (8)
```
All ranks here concern the same physical coordinates. We have added no numerical prices or factor counts from different laws.

## 5. Paying for all the stages

Take $`N=v\lfloor r/(32v)\rfloor`$ and $`h=\lfloor N^2/256\rfloor`$. For large $`n`$ in the choices below, $`N=\Theta(n)`$ and $`h=\Theta(n^2)`$. Use at most
```math
                      g=4+4\lceil a/h\rceil
```
parts. Indeed divide each large block into pieces of size $`h`$ with a possible remainder, using at most twice its size divided by $`h`$ pieces. Pack small whole blocks greedily into size $`h`$, starting a new part only upon overflow. Consecutive parts taken in pairs have total size greater than $`h`$. Hence $`G\le g`$, and there are fewer than $`g`$ large blocks.

Attempt $`g`$ stages, with
```math
                     p=N/v,\qquad b=\lfloor p/(4g)\rfloor .
```
For large $`n`$ we have $`b\ge p/(8g)`$. The **total** number of permanently retired bank labels is at most $`4vbg\le N`$, and there are $`g`$ markers. Reserve a fixed pool of $`r`$ labels for padding, two pins and one spare pair. Since $`5N+g+4\le r`$ for large $`n`$, the $`2r`$ labels outside the padding pool suffice, with at least $`r+2`$ fixed zeros on each word cube. For clarity, the bank labels in use and retired together with all markers, pins and the spare are at most $`r`$ out of $`3r`$. Padding is always zero. Every mask uses $`2v+1\le r`$ prescribed labels and enough padding for size $`r`$. The number of free bits is at most $`4N+1\le r`$. Thus all stages use the original layer.

The right side of (8) together with the extra $`E`$ is $`o(b^2)`$ provided
```math
 g^3(v+1)\eta=o(1),\qquad
             g^3 v^2\big(\Delta+c+v^2E\big)=o(n^2).                         \qquad (9)
```
At counting cost $`g=O(\log n)`$. Take $`v=2\lceil 8\log_2\log_2 n\rceil+1`$ and $`\kappa=1/64`$. Then $`E=O(n)`$, and (9) follows from the stated defect and distance allowance. In the larger exact range take $`v=2\lceil 8\log_2 n\rceil+1`$ and $`\kappa=\epsilon/64`$. Then $`g=O(n^{2/3-\epsilon})`$ and $`E=O(n^\epsilon)`$, giving (9) again.

We must therefore have (4) at each stage. Select one representative at the actual generic law and update the invariant. The sequence $`K`$ only increases, so each large block can undergo (4) at most once. There are too few of them. This contradiction proves existence of the single-vertex $`k`$-bit test. Divide the $`m`$ input bits into $`t=\lceil m/k\rceil`$ groups, with zero padding. On a disjoint input every factor is positive, and a singleton hit kills its own group. The maps in each group use their own row or column input separately. Thus $`(3/2)^{m/t}\ge(3/2)^{k/2}`$. The [rectangle charge](../../../../TRANSFER.md#6-coordinated-recovery) applies to one factorization of the original joint table, including all losers and ties.

## Scope

[The earlier projection obstruction](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense/projection.md) at `0759c7afbe6553784e358db8c451cd68027496e2` tests a single full-spark kernel using the simultaneous positive-support nullity and surviving hidden dimension. Its numerical hypothesis is absent here. [The certificate cut](../tp-tuple-budget/cut.md) at `872fa6bb14539ee15163ba7e15a0af83d62b8591` can have large rank inside partially used blocks. Neither single-split requirement counts how many times a block can supply a new dependency. This proof uses fresh masks to force that event repeatedly. It leaves the unrestricted order of $`B`$ and $`V`$ open. A general dense kernel can have a rank loss and retain many directions on the same block at many steps.
