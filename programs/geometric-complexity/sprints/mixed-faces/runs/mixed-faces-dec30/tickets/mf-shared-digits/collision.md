# Why a common pair of digit arrays loses mixed faces

**Author obstruction for [faces](../../../../../../OBLIGATIONS.md).** Use the [sprint experiment](../../../../SPRINT.md) with $p=m$. The two copies in [the private digit construction, `2–3](../mf-cubic-norm/proof.md) at `40e73dee793a93a8fa85f95a9e379fd02d7c3821` can be pooled at a formal cost of $`o(pm^2)`$. The resulting polytope contains all atoms and has the right minimum at every prescribed price. It fails to preserve the **entire** face. With two positive selectors of unequal weights, almost every mixed entry can move independently. With many positive selectors even arbitrary linear measurements of the mixed matrix through the same residuals require exponentially many bounds in the group size.

## 1. The common array and all its costs

Use $`k,r\ge2`$, $`\mathcal U=\{0,1\}^k`$, $`N=2^k`$ and $`m=k^{rN}`$ with $r$ dividing $p$. Group the labels into sets $G$ of size $r$. Partition each bank into $m/k$ blocks of $k$ positions. Use the full coordinates of the sprint. Write

```math
                 D_0=p+2m+\binom p2+2pm+m^2 .
```

Use nonnegative masses $g$ for the guard and $`s_j`$ for the labels, of total one. As in [Two banks, §6](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-181502-two-banks.md) at `8e7b3be30e7f21f022d82383f89a891b633d44c5`, put all guard coordinates in $[0,g]$, bound each guard selector-bank coordinate by its selector and require

```math
         g-\sum_j a_j+2\sum_{j\lt l}a_{jl}\ge g
```

for the guard selectors and pairs. This includes every binary point with selector count different from one at $g=1$. Its scaled loss is at least $g$.

At each label and each block on each bank use a nonnegative table $`(\lambda^j_u)_{u\in\mathcal U}`$ summing to $`s_j`$. Its first moments give the scaled singles. Output these singles also at that label's selector-bank positions, and the masses as selector singles. All active selector pairs are zero. Use **one** matrix $`Z^G`$ of mixed products per group. Sum the respective contributions, including the guard, to get the displayed point. At zero loss the guard vanishes and the prescribed blocks at every positive label have deterministic patterns. The other bank at each such label is free.

For a left block $I$, allow its own bijection from opposite positions to addresses

```math
       w\in\{0,\ldots,k-1\}^{G\times\mathcal U}.
```

The same opposite position has a **different digit for each label and pattern**. Let $M$ have the $r$ scaled right-bank singles as its leading rows, one per label in $G$, and the $k$ rows of $`Z^G`$ in $I$ underneath. Order its columns by that bijection. Use $`v_{ju}=(e_j,u)`$, with the unit vector in the group. Write $`w[ju\leftarrow c]`$ for changing just digit $`(j,u)`$. For each $c=0,1$ separately impose

```math
 \begin{aligned}
 D_z&=(rN+1)\sum_{j,u:z_{ju}=c}\lambda^j_u ,\\[0pt]
 -D_z &\le A_{z,a}\le D_z\quad (1\le a\le r+k),\\[0pt]
 -D_z &\le T_{z,h}\le D_z\quad (h\ne c),\\[0pt]
 M_{:,w}&=A_w+\sum_{j,u:w_{ju}\ne c}
                 v_{ju}\,T_{w[ju\leftarrow c],w_{ju}} .
 \end{aligned}                                                         \qquad (1)
```

Use these equations for every left block, and symmetrically for every right block with the **same** group matrix transposed, new variables and its own bijections. There are no bounds on $`Z^G`$ besides the consequences of these rules. All variables are bounded by the mass constraints and (1).

At each address the vector has $r+k$ entries and there are $k-1$ scalars. Both signs are charged on every entry. The count, including both copies and both orientations, is

```math
 \begin{aligned}
 b={}&(p+1)+(2D_0+2pm+1)+2pmN/k\\[0pt]
    &+\frac pr\cdot\frac{2m}{k}\cdot 2\cdot m\cdot 2(r+2k-1).
 \end{aligned}                                                         \qquad (2)
```

In particular $r=k$ gives a last term of $`(24/k-8/k^2)pm^2`$ and total $`o(pm^2)`$ as $`k\to\infty`$.

## 2. Atomic correctness and a false fractional winner

At a one-selector atom with label $j$, let $q$ be its actual block pattern and $y$ the opposite binary word. On its group take the true product and set

```math
 T_{z,h}=1_{z_{jq}=c}\,y_{z[jq\leftarrow h]} .
```

Define the residual $A$ by (1). Outside $`w_{jq}=c`$ only the term indexed by $`(j,q)`$ can survive. It supplies exactly $`v_{jq}y_w`$, so the residual is zero. On that slice each residual coordinate lies between $-rN$ and one. Thus **both signs** of each scalar and residual bound have slack at least one there. Use zero throughout inactive groups. This works in both orientations, so containment follows. Moreover, when the label alone is active and its block is prescribed, the same isolation and its own leading row force the whole column outside the slice, even for fractional opposite singles. The two copies cover all columns in this case.

Now put $`s_1=1/3,\ s_2=2/3`$ within one group, all other selectors zero, and prescribe $`X=0^m`$ at label one and $`Y=1^m`$ at label two. Prescribe anything elsewhere. Average the atom preimages just given with these weights and uniform free banks. The whole correct face satisfies

```math
 X_aY_b=\sum_{j:B_j=X} q_{ja}(s_jY_b)
                +\sum_{j:B_j=Y} q_{jb}(s_jX_a).                       \qquad (3)
```

Here products denote displayed coordinates. At this average the right side is $1/3$ at every entry.

For an explicit collision use the same bijection throughout. At a position $l$ choose the address having all label-one digits zero and all label-two digits one. Other digits are arbitrary. In **each** orientation at entry $`(l,l)`$ copy zero has both residual slacks at least $1/3$ and copy one has them at least $2/3$. Increase the group entry and its four corresponding bottom residual coordinates by $1/12$. Equations, bounds, leading rows, all inactive selectors and the penalty are unchanged in validity. The displayed entry is $5/12$, contradicting (3). This already works with $k=r=2$, $p=m=256$ and a third, zero selector.

### Permuting addresses cannot fix the collision

Let $`\rho=(1-1/k)^N`$. For each left block and copy, the second label's left pattern is uniform. Unless **all** $N$ of its digits at the address avoid $c$, some positive mass supplies strict slack for both signs of **every** residual there. The excluded fraction is exactly $`\rho`$ by counting addresses. For right blocks use the first label instead. The four counts cover the same physical matrix, regardless of block or copy permutations. The union bound leaves at least

```math
                         (1-4\rho)m^2                                  \qquad (4)
```

entries with all four residuals strictly interior. The number is positive for $`k\ge2`$ since $`\rho\le\exp(-2^k/k)\le e^{-2}`$. All these entries can move independently, for instance by any amounts of absolute value at most $`1/(6N)`$. Each affected residual has slack at least $`1/(3N)`$. A different entry changes a different scalar in each copy. The loss still vanishes while every nonzero such change violates (3).

## 3. Redundant measurements through the same residual bounds

Even replacing the physical rows by arbitrary linear measurements has a cost. Keep a group matrix with all $`m^2`$ directions free before (1). Allow any number of arrays. In each array one bank supplies the block tables for **all** labels of the group and there is a complete address set as in (1). Across addresses use the same number of scalar residuals per address. Allow arbitrary real linear maps of the matrix into the left sides of their equations. The residuals enter independently with coefficient one, and neither these residuals nor the matrix participate in other constraints except their indicated bounds and output. Extra variables and constraints on other data are allowed. Assume a simultaneous section on the group's binary atoms with both residual slacks strict on the indicated digit slice, as verified in §2. Only this interior condition and the one-bank direction per array are used.

Give all $r$ labels positive weights. Prescribe left words at $`\lfloor r/2\rfloor`$ of them and right words at the rest. Average over every free word at each label. In either orientation at least $`\lfloor r/2\rfloor`$ labels have uniform free patterns. A residual can fail to be interior only where all the corresponding digits avoid $c$. By disjointness of these digit sets, the fraction in each array is at most $`\rho^{\lfloor r/2\rfloor}`$.

If the group pays $W$ scalar residual **inequalities**, the equations at noninterior residuals impose at most $`(W/2)\rho^{\lfloor r/2\rfloor}`$ homogeneous conditions on matrix changes. A nonzero vector in their kernel, scaled sufficiently small, is absorbed everywhere else by the interior residuals. It violates (3) with all other displayed coordinates held fixed. Exactness therefore requires

```math
                    W\ge 2m^2\,\rho^{-\lfloor r/2\rfloor} .             \qquad (5)
```

For disjoint groups this cost adds over the $p/r$ groups. The test can be chosen separately for each group since the same lift must pass every test. Distinct digit addresses are crucial in (5). Removing the residual freedom or mixing the two orientations in the same equation changes this test. The bound is specific to the stated arrays and gives no unrestricted outer lower bound.
