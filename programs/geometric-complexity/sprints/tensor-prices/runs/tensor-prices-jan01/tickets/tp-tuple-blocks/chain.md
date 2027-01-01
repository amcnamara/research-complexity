# A rank budget over the entire sequence of certificates

TUPLE · [pin](../../../../../../OBLIGATIONS.md) · 1 January 2027. Author result strengthening [the reused-bank test](reuse.md) at `9bf85a4fc4df80154cd5a14aa5e788b53393670a`. This uses coordinate ranks of the **actual** invisible space $`H`$. A nearby product need not be given.

## 1. Intrinsic criterion

Use the [original lift or deficit representation](blocks.md#1-direction-spaces-and-the-exact-premise) with $`a\le KD\log D`$ for fixed $`K`$. For coordinate sets $`J`$ put
```math
 \rho(J)=\dim\mathrm{pr}_J H,\quad
 \lambda(J)=\rho(J)+\rho(\bar J)-\rho([a]),\quad
 e(J)=\max_{U\subseteq J}\{\min(|U|,\rho(J))-\rho(U)\}.
```
These are respectively projection rank, rank shared with the other side of the cut and full-spark defect in the projection to $`J`$. The last quantity is the maximum on sets of size $`\rho(J)`$ since nullity increases with inclusion and rank cannot decrease.

Take $`v=2\lceil8\log_2\log_2 n\rceil+1`$, $`N=v\lfloor r/(32v)\rfloor`$, $`p=N/v`$ and $`h=\lfloor N^2/256\rfloor`$, with $`r=\lfloor n/12\rfloor`$. Partition the coordinates into parents $`J`$. Each parent is partitioned further into $`l_J`$ parts of size at most $`h`$. Use a total of $`G=O(\log n)`$ parts. This is always possible by packing small parents together if the resulting parent cuts meet the condition below.

**If for some such choice**
```math
 \sum_{J}\ l_J\Big(\lambda(J)+2\,\mathbf1_{l_J>1}\,e(J)\Big)
               =o\left(n^2/(\log\log n)^2\right),                           \qquad (13)
```
**the price is at least $`\exp(\Omega(n^{1/128}))`$** for independent maps on $`m=r`$ bits. In particular the largest cut rank and the largest defect of divided parents may each be $`o(n^2/(\log n\,(\log\log n)^2))`$. Undivided parents may have arbitrary internal structure.

For a direct sum of full-spark blocks, pack entire small blocks together, divide large ones separately and use [the earlier size bound](blocks.md#5-paying-for-all-the-stages). Both charged quantities vanish. More generally let the true $`H`$ be at distance $`c`$ from a product model with individual defects bounded by $`\Delta`$ on large blocks, as in [the original statement](blocks.md). Then for any union of whole blocks, $`\lambda(J)\le c`$. Indeed deleting a single dimension can increase this cut rank by at most one, and adjoining a single dimension can increase it by at most one. Pass through the common intersection. For an individual large block, $`e(J)\le\Delta+c`$ since its full rank can increase by at most the new directions and each subset rank decrease by at most the removed ones. Consequently
```math
                  c+\Delta=o\left(\frac{n^2}{\log n\,(\log\log n)^2}\right)
```
suffices. This improves (10) of the reused-bank proof by amortizing deviations over stages. The [first proof](blocks.md) retains the stronger score for exact products.

## 2. Measuring the cost of a part on one support

In this section $`K_0=\varnothing`$ and $`K_{t+1}=K_t\cup I_t`$ for the positive support $`I_t`$ of the representative chosen in stage $`t`$, indexed starting at zero. Let $`A_t=I_t\setminus K_t`$. For a part $`L`$ write
```math
 \gamma_t(L)=
 \rho(K_t\cup (A_t\cap L))+\rho(K_t\cup(A_t\setminus L))
                  -\rho(K_t)-\rho(K_{t+1}).                              \qquad (14)
```
In the column representation of the coordinate functionals on $`H`$, pass to the quotient by the span of $`K_t`$. The two fresh lists inside and outside $`L`$ span spaces whose intersection has dimension (14). Equivalently this is the ordinary cut rank on the new indices after contracting the old ones and deleting the unused ones.

As $`d`$ ranges over all vectors supported in $`I_t`$ and annihilating $`H_{\bar K_t}`$, the functionals $`d_L`$ on $`H_{\bar K_t}`$ have dimension precisely $`\gamma_t(L)`$. Indeed the dual of this remaining space is the above quotient. The inside sum and the outside sum of coordinate functionals must be negatives of each other there. Every element of the intersection admits both expressions with real coefficients. Only the upper bound is needed, so this argument introduces no signed actual representative.

## 3. What can be paid more than once

For a fixed parent $`J`$ put
```math
 u_t=|K_t\cap J|,\qquad f_t=\rho(K_t\cap J),\qquad
                     z_t=\rho(K_t)-\rho(K_t\setminus J).
```
We have $`0\le f_t-z_t\le\lambda(J)`$ since the relevant intersection of spans is contained in the intersection for the entire cut. For **each** part $`L\subseteq J`$,
```math
   \gamma_t(L)\le f_{t+1}-f_t,\qquad
   \gamma_t(L)\le (u_{t+1}-u_t)-(z_{t+1}-z_t).                             \qquad (15)
```

The first inequality bounds the inside span in the quotient. Adding all fresh $`J`$ indices after all old indices gains at most what those same indices gain after just the old ones inside $`J`$. For the second, put $`A=A_t\cap J`$. In the quotient by $`K_t`$, coefficients on $`A`$ of any dependency must vanish as a functional after also quotienting out the fresh outside indices $`A_t\setminus J`$. Thus these coefficients range in a space of dimension at most
```math
 |A|-\rho(K_{t+1})+\rho(K_t\cup(A_t\setminus J)).
```
They determine the inside functional for $`L`$. The last rank is at most
```math
 \rho(K_t)+\rho(K_{t+1}\setminus J)-\rho(K_t\setminus J)
```
by diminishing rank gains. This proves (15). All rank inequalities here follow by taking spans in a vector space.

If $`L=J`$, improve the second inequality by replacing $`u_{t+1}-u_t`$ by $`f_{t+1}-f_t`$. Indeed the entire fresh inside span in the first quotient has dimension at most that increment, and mapping it to the second quotient has rank $`\rho(K_{t+1})-\rho(K_t\cup(A_t\setminus J))`$. The intersection in (14) is the kernel of this map. Summing the sharper inequality over all stages gives
```math
                  \sum_t\gamma_t(J)\le\lambda(J).                           \qquad (16)
```

For a divided parent omit just the first stage at which $`u_t`$ goes from below $`\rho(J)`$ to at least $`\rho(J)`$, if any. Before that stage the second inequality in (15) telescopes to at most $`e(J)+\lambda(J)`$, since $`u_t-z_t=(u_t-f_t)+(f_t-z_t)`$ at the end of this prefix. After that stage the first inequality telescopes to at most $`e(J)`$, since $`\rho(J)-f_t\le e(J)`$ at the beginning of the suffix. If the threshold is never reached use just the prefix. If the rank is zero all the terms vanish. Thus for every part, after omitting the crossing stage of its parent, the total is at most $`2e(J)+\lambda(J)`$. This is a bound on the whole chain, not an allowance at each step.

## 4. Forcing many costly stages on the original table

Let $`s`$ be twice the number of divided parents plus one. Use [the same legal masks and probes](reuse.md#1-the-actual-masks) with $`b=\lfloor p/(4s)\rfloor`$ left groups, $`p`$ right groups and $`s`$ stages. The label count and older-mask corrections hold for any such $`s=O(\log n)`$. Assume no one-vertex exact support test on $`k=\lfloor n^{1/128}\rfloor`$ bits. Choose the mixture and representative at each stage as in [the common-support argument](blocks.md#4-the-same-support-pays-the-rank), retaining $`K_t`$ and all winners. Use (14) directly in place of the rank estimate that required absence of a transition. Thus the proof of (12) gives **without any product assumption**
```math
 bp-2NE\le
        G(8vNE+(v+1)\eta p^2)+\sum_L\gamma_t(L) .                            \qquad (17)
```
Here $`E=O(n^{1/2})`$, $`\eta=2^{-v}+2^{-(v+1)/2}`$. Since $`bp\ge p^2/(8s)`$, the two errors together are $`o(bp)`$ uniformly. Each stage therefore forces total interaction rank at least $`bp/2`$.

Drop the union of the omitted stages from Section 3. More than half of the stages remain. By nonnegativity and (15)–(16) the left side of (13) is at least
```math
                          s b p/4\ \ge\ p^2/32 .
```
This contradicts (13), proving the $`k`$-bit extraction. [Block repetition and the joint charge](blocks.md#5-paying-for-all-the-stages) give the score. Prices of different mixtures were never added. What adds in (15) is rank on fresh indices of a **single fixed subspace**.

This argument strengthens the [single certificate split](../tp-tuple-budget/cut.md) in a different direction. It works inside the successive residual spaces and limits what can be charged repeatedly to the same cut. It does not contradict a general real lift with large interaction ranks on all the relevant partitions. No higher order for unrestricted $`B`$ or $`V`$ follows.

## 5. Local coupling can accumulate

For a concrete scale comparison use $`q=\lfloor\log n\rfloor`$ disjoint pairs of parents, each parent of size $`h`$. In each pair take the same $`d=\lfloor n^2/(\log n)^{3/2}\rfloor`$ freely varying readings in the first $`d`$ slots on both sides, all other slots zero. Use independent choices across pairs. The actual hidden space in this example is simply the subspace of these duplicated vectors. The cut rank at each parent is $`d`$, so (13) holds since $`2qd=o(n^2/(\log\log n)^2)`$. But taking one parent per pair together gives a cut of rank $`qd`$. Any product model on these prescribed parents has zero rank across that cut, hence distance at least $`qd`$. This exceeds the uniform distance guarantee in Section 1. The example concerns the subspace tests on a specified partition, with no assertion about optimizing over other partitions or the existence of an escaping body.
