# Share a section for a short change with long coefficients

This is the local gate calculation for a grouped change. We use [the transport operation (28)](../l3-joint-operands/bundle.md#transport-lemma) at `bd2be159b5ffb268ebbd1239cb7f2c99da0397fe`. We need a different implementation of its variable right sides. A change may involve only $`O(s)`$ equations but require vectors on $`O(S)`$ coordinates to correct them. Doing a separate dense lookup per version and pivot would lose the intended saving.

## Setting

Write $n$ for the number of ordinary columns, $`u=\lceil\log_2(n+2)\rceil`$, and take
```math
 s=2^{\lceil(\log_2 n)/3\rceil},\quad S=s^2,\quad
 A_*=2^{64},\quad p=A_*s,\quad H=\log_2 p .
```
In particular $`s^3=\Theta(n)`$ and $`p=\Theta(s)`$. Keep $`1\le g\le\log_2 n`$ and set
```math
 f=2\lceil\sqrt{64u}\rceil,\quad d=2f+6,\quad
 q_0=g+d+2f+6,\quad q=q_0+\lceil\log_2(4q_0)\rceil,\quad t=16u+1 .
```
Write $`\Pi=2^{g+O(\sqrt u)}`$. In adding costs we absorb polynomial factors in $u$ and $`2^{O(\sqrt u)}`$ into $`\Pi`$, **never a second factor $`2^g`$**.

At a fixed physical prefix let $W$ be its actual enabled span, $`\rho=\dim W`$ and $`Z=CY`$ for $`Y\in W`$ in a common space of dimension $`N=\Theta(n)`$. We use a count and a rank $r$ as in [the live slots](../l3-joint-operands/price.md#slots). At the relevant slots
```math
                    \rho-g+1\le r\le\rho+d,\qquad 0\le r\le n .
```
True indices have the actual count and rank. Other slots can be silent. All gates are binary AND and OR. Activation and indices are internal signals. For an active rank there is a one-hot vector. All rank-dependent choices of constants below are made for every rank in advance and selected with positive gates on this vector. Out-of-range indices are ignored. In the analysis $W$ and the reliable inputs are fixed, without giving the circuit any such information.

An equation system $T$ has $r$ independent rows on the common space. Use $t$ auxiliary lists $E$ with $d$ columns and $t$ linear label maps per system, reading specified literal observations of $Z$ and the auxiliary value $z$. For each name $R$, initially zero and all $N$ units, the mathematical fiber is
```math
               Y\in W,\quad z\in\mathbb F_2^d,\qquad
                       T(Z+Ez+R)=0 .                                  \qquad (1)
```
At each label store presence, the two possible-value flags for each common observation and each auxiliary bit, and separate pairs of flags for any traveling linear observations of $Z$. The functions are fixed at the current indices. A map is good if injective on the zero fiber, so a complete common row there identifies a unique pair. Completeness requires presence and at least one value per **common** field. It never tests traveling flags. At good maps require every common flag to be bounded above by its actual flag, with equality at true indices. Each reliable traveling observation has the same two requirements independently. Faults on one of these observations may give any flags. At the true rank require at least one onto list, meaning that $`(Y,z)\mapsto T(CY+Ez)`$ maps onto the $r$ coordinates. At every relevant rank a strict majority of maps in each list must be good.

## A common block of rows

A family of changes at this prefix shares a row matrix $D$ of rank $`r-k`$, $`k=O(s)`$, with independent rows. All its systems are equivalent by row operations to $D$ followed by $k$ rows in the span of one matrix $J$ of $`O(s)`$ local linear observations. The rows of $J$ are supported in a common band of $`O(S)`$ base coordinates at the rank $r$. We allow the whole matrix to depend arbitrarily on the rank subject to that support condition. The initial labels and both endpoint labels of each change can be computed on $`JZ,z`$. The input has the common data $`JZ,z`$ and at most $`l=O(S)`$ additional observations. Assume
* $D$ is onto on $`CW`$ and $J$ separates the vectors of $W$ on which $`DCY=0`$,
* the endpoints have rank at least $`\min(r,\rho)-f`$ on $`CW`$ and the good map and list guarantees,
* $J$ on the ambient $`\ker D`$ has rank at least $k$.

For each local change use the [two halves of a row replacement path](../l3-shared-amplification/change.md#intermediate-equations) at `29430da2b56417c05437786e7d5366bf33cabd8d`. Replace the $k$ free rows one at a time by $k$ independent random combinations of $J$, then by those of the destination. For the ambient rank probability below we will use the stronger margin $`\mathrm{rank}(J|_{\ker D})\ge k+s`$. The choices of auxiliary lists at new stages are **fixed across ranks**, but linear labels and combinations of $J$ may depend on rank. We pad to a common $`O(s)`$ stages. If a choice fails a mathematical condition, any undefined constant is replaced by zero. No verification of the condition is wired.

For a retained block of rows of rank $`l_0`$ on $`CW`$, when $j$ random rows are present, $`l_0\ge\min(r,\rho)-f-j`$. On its supported kernel in $W$ the random rectangle has $j$ rows and $`\rho-l_0`$ columns by separation. The [rectangle estimate](../l3-shared-amplification/codes.md#rank-loss-in-one-block) gives combined rank at least $`\min(r,\rho)-2f`$ except with probability at most $`4\cdot2^{-f^2}`$. In the ambient quotient the $j$ rows sample at least $`s+j`$ dimensions, so failure of ambient rank costs at most $`2^{-s}`$. Given the rank events the list and label failures cost at most $`2^{-6t}`$ and $`t2^{-2t}`$ per system and indices. Indeed the homogeneous dimension is at most $`g-1+d+2f=q_0-7`$, and $`(JZ,z)`$ separates the kernel. The original and new observations may be different functions of $`JZ`$.

## A section charged once

Choose a basis $`v_1,\ldots,v_b`$ for $`J(\ker D)`$ and lift it to names $`U_1,\ldots,U_b\in\ker D`$, with $`JU_i=v_i`$. Here $`b=O(s)`$. In our uses $D$ includes all the early coordinate rows, and the remaining rows of $D$ after eliminating them are supported in the band of $J$. Hence the $`U_i`$ may be supported there, by deleting coordinates outside the band. Use zero padding of this list for different ranks.

At a single replacement write the old rows as $D$, some retained combinations of $J$, and a dropped combination $a$. There exists a correction $U$ in the span of the $`U_i`$ on which all retained rows vanish and $`aU=1`$. Indeed the old rows are independent, so first find a solution in $`\ker D`$. Replacing its $J$ image by the same vector in the chosen basis preserves all the relevant tests. Thus only $`O(s)`$ coefficients are needed **per change per pivot**. These coefficients and the row in terms of $J$ are all fixed at that rank. The basis of lifts is common to every change, even with unrelated random intermediate rows.

Build tables for the $`U_i`$ in each source from the unit tables **once when entering the family of changes**, then carry them as additional names through all its individual replacements. At a new family discard these extra names and form its own. This procedure also works inside a network where only the original names pass between vertices. A new directed edge can form these tables from the common data and the designated bits on its own input. When the old list is onto at true indices every synthesized name is exact on its good maps. For other lists an upper bound suffices at synthesis. Every original name remains available.

## Implement one change

Use [affine addition and mixed digit routing](../l3-shared-amplification/labels.md) of the same pin, with the separate observations of [the joint transport lemma](../l3-joint-operands/bundle.md#transport-lemma). For clarity the following are the operations.

1. Gate every label by complete common data. For each data bit independently add the sets of label-bit pairs by taking the affine hull of their binary sumset. Also use the label-only transform for presence. Empty inputs give empty output. Compute both attainable values for every linear form, add those two-flag sets by parity, and test all forms for each proposed output. Splitting off the last bit recursively in each direction costs $`O((q+1)2^q)`$ per observation. The true projection of a sum fiber is affine or empty. The hull is consequently safe on partial tables. Onto lists are exact by subtracting any chosen preimage of the first summand. Every chain has a leading zero name.
2. With old list $E$, new list $`E'`$, guessed auxiliary $c$ and bit $`\lambda`$, build the shared correction $`E'c+\lambda U`$ and add it to each name $R$. Use one old map throughout each chain. Require old auxiliary zero and test the new row on $`Z+E'c+R`$ by $`JZ`$ and fixed values. Install $c$, retaining all reported observations of $Z$. The retained rows hold because they kill $U$. For any true destination pair choose $`\lambda=a(Z+E'c+R)`$, which puts $`(Y,0)`$ in the requested old sum fiber. An onto old list supplies it in full. An unchanged step uses $`U=0`$ and no new test.
3. Redistribute complete survivors by replacing address bits after independent random invertible mixes of old and new labels. This is done before merging guessed coefficients. The mathematical differences within the branch lie in both kernels and are separated by good endpoint labels. The probability any intermediate address collides is bounded by $`q2^{q_0-7-q}\lt1/64`$. Use $t$ independent routings and vote per flag, then combine branches, vote over old maps per flag, then OR over old lists. A routing majority fails with probability at most $`2^{-2t}`$. The argument concerns the entire space of differences, regardless of earlier flags.
4. Control flow uses only common observations. At a good map a complete common label fixes the pair, so adding, testing, routing and reattaching any other reliable bit at this same system and label is valid. This applies through all steps, including any extra names. A silent traveling bit cannot veto an unrelated one.

All failures are mathematical events. The union over prefixes, ranks, stages, lists and maps for an edge between good endpoints costs at most $`n^{-12}`$ eventually, by the displayed bounds. This remains true for any fixed polynomial in $u$ number of such families and the $`O(s)`$ successive families used below. Choices of interior randomness on different edges are conditionally independent given their endpoints and common data matrices.

## Price

Treat all the families here at a single physical slot, including dependence on the actual rank. We have $p$ fine versions. For $`O(p)`$ directed changes sharing $`D,J`$ and carrying at most $l$ traveling observations per change, the price is
```math
         \Pi\,O\left(n S s+p n s(s+l)\right) .                         \qquad (2)
```
A polynomial in $u$ times as many changes also fits by adjusting $`\Pi`$.

* Select the binary coefficient of each unit in each $`U_i`$ by OR over all ranks where it is one. For either sign, the total price across the absolute coordinates is $`O(n S s)`$, since at most $`O(S)`$ coordinates per rank are in the band. For zeros outside that band use shared prefix and suffix ORs of rank flags, since **in our application** the band is $`(r-L,r+L]`$ clipped to the ambient range for a fixed $`L=O(S)`$. This is one selection shared across all versions and changes. Likewise form $J$ on every absolute unit name for $`O(n S s)`$, and $`JU_i`$ for $`O(ns^2)`$. These selections use only the slot index common to the family, as specified below.
* In one change, the $`O(s)`$ extra names take $`O(ns)`$ table additions from the units. At each of $`O(s)`$ stages the correction and its addition to every name use $`O(n)`$ additions per branch, including the $`O(s)`$ section terms. Each addition costs at most $`u^{O(1)}(s+l)2^q`$. The $`2^{d+1}`$ choices and all lists, maps and votes fit (2).
* Per stage and edge the selected row coefficients on $J$ and the coefficients of $U$ in the common lifts cost $`O(ns)`$. A test on $`JR`$ then costs $`O(s)`$ per name. The values $`JE'`$ on dense new columns are selected as constants at cost $`O(nsd)`$ per stage, or the new row can be applied to them in advance. Digit routing and filtering cost $`u^{O(1)}(s+l)2^q`$ per name and fixed branch. A rank-dependent label matrix needs $`O(nsq)`$ gates per map to select all coefficients. All these charges fit.

The shared selections require a **safe common rank signal**. If a single erroneous rank entered their OR, all versions could fail together. For a family with a reliable true-slot majority and unique numerical indices among reliable active members of each slot, take a strict majority on each count and rank flag across versions, and require both indices present. An asserted index has a reliable contributor. Mask each individual change by equality of both local indices to those voted, at $`O(n)`$ per change. An absent shared index forces silence. On the true slot all reliable members supply both indices. On other slots a contribution may be lost, and no wrong index is used. When a change requires no global index because its own good lane already supplies it, the same gating is harmless. The grouped construction uses this rule separately in each family. In particular it never shares constants selected by an unprotected version.
