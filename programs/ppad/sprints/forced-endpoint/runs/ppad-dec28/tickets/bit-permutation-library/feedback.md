# How many correction spaces must a linear construction use?

**WIDTH · sharing · candidate necessary condition.** Enlarge [the layered linear construction](routing.md#can-fixed-linear-mixing-shorten-this-construction) to allow arbitrary fixed linear constraints, bypasses, feedback and existential witnesses. A small construction now need not satisfy the layer rank bound. There is still a cost for explaining its action by a low-degree matrix and a correction of small rank. At the target number of blocks, the correction spaces in a specific such explanation must admit at least $`2^{(1-o(1))k\log_2 k}`$ different names, even allowing one name to cover many smaller spaces. This is a distinguishability bound. The spaces are functions of the permutation. No extra message of that length is required in a library certificate.

## Linear witnesses

Work over the binary field. Fix a linear subspace $H$ of tuples $`(x,z,w_1,\ldots,w_t)`$ where $`x,z`$ each have $k$ coordinates and $`w_j`$ has $q$ coordinates. Additional existential variables in the fixed constraints can be projected away to get such an $H$. For every permutation $`\pi`$ pick arbitrary linear subspaces $`W_j(\pi)`$ of the respective word spaces. Require, on **all** binary inputs,

```math
 z=P_\pi x
 \quad\Longleftrightarrow\quad
 \exists w:\ (x,z,w)\in H,\quad w_j\in W_j(\pi)\ \text{for every }j.
 \qquad (1)
```

Here $`(P_\pi)_{\pi(i),i}=1`$ with all other entries zero. This would give a library with at most $`t2^q`$ predicates and $t$ tests per list. An offered list names the words of a witness in $H$, and test $`(j,w_j)`$ checks just membership in $`W_j(\pi)`$. All consistent accepting lists are sound even when there are multiple witnesses. The fixed linear relation is free in this abstract model. Acyclic linear transfer via small blocks fits by taking both sets of ports as the word at a block. The converse for arbitrary libraries is not assumed.

Assume $`t=O(k/\log k)`$ and $`q=O(\log k)`$. Choose a fixed basis of $H$ and use its coefficient vector as unknowns in a system with right hand side $`(x,0,\ldots,0)`$. The rows impose the input coordinates and up to $q$ homogeneous membership equations per block, padded to $q$. For each $`\pi`$ we can choose any bases for those equations. The coefficient matrix is affine in at most $`m=tq^2=O(k\log k)`$ parameters, the entries of the membership matrices. Both dimensions are $`O(k)`$. The system is consistent for every $x$ and its solutions all give the same output $z$ by (1).

Select a square nonsingular minor of full matrix rank $l$, remembering its row and column sets. There are $`2^{O(k)}`$ possible such choices over all settings. The selected columns span the image. Solving on the selected rows with all other unknowns zero therefore solves the full system. For each fixed choice we obtain

```math
 P_\pi=R(I-C)^{-1}E,\qquad l\le 2k+tq ,
 \qquad (2)
```

where $`I-C`$ is the selected minor, $E$ inserts the input in the chosen equations and $R$ reads the output from the chosen unknowns. Only $C$ depends on the parameters, and that dependence is affine. This step makes no uniqueness assumption on the original witness.

## Many copies with one correction

The following shift argument adapts [Wang and Wu, version 1, Lemma 3.2, Section 3.3](https://hexagonmath.org/pdf/2612.02768v1#page=12). They bound block support for sparse systems and take a limit to a block diagonal target. Here we need a bound on polynomial degree for dense systems. Keeping triangular entries gives an exact identity over the original field.

Use $b$ time indices. On this factor let $`J=I+D`$ where $D$ is the lower shift and kills the last basis vector. The columns $`e_1,Je_1,\ldots,J^{b-1}e_1`$ form a basis by triangularity. In that basis replace the last column of $J$ by zero, giving $`J_0`$. Thus $`J_0^b=0`$ and $`J-J_0`$ has rank one. For $`S=J,J_0`$ form

```math
 V_S=(I-S\otimes C)^{-1}(S\otimes E),\qquad
 M_S=(I_b\otimes R)V_S .
```

For $J$ this inverse exists by lower triangularity in time and invertibility in (2). For $`J_0`$ it exists by nilpotence. We have

* $`M_J`$ is block lower triangular with every diagonal block equal to $`P_\pi`$.
* $`N=M_{J_0}`$ is a fixed polynomial matrix of degree at most $b$ in the parameters, since $`V_{J_0}=\sum_{a=0}^{b-1}J_0^{a+1}\otimes C^aE`$.
* $`M_J-N`$ has rank at most $l$. Indeed subtracting the systems gives

```math
 (I-J\otimes C)(V_J-V_{J_0})
 =((J-J_0)\otimes I_l)\big((I_b\otimes C)V_{J_0}+I_b\otimes E\big).
```

The first factor on the right has rank $l$. Left multiplication by the inverse and the readout cannot increase it. In particular increasing $b$ does not increase this absolute rank bound.

## A name may specify two ambient spaces

Fix a family of pairs $`(U,V)`$ of subspaces on the $`bk`$ output and $`bk`$ input coordinates respectively, with $`\dim U+\dim V\le h`$ per pair. Let $s$ be its size. A pair covers an error matrix if that matrix is a sum of one whose columns belong to $U$ and one whose rows belong to $V$. A single pair may therefore cover many different corrections. Taking the exact column space and zero on the other side always works with $`h=l`$. We will even allow $`h=O(k)`$ with a larger constant.

Suppose for each permutation some choice in (2) makes the error $`M_J-N`$ covered by a pair from the family. Then

```math
 k!\ \le\ 2^{O(k)}s\, k^{h/b}\binom{m+kb}{kb}.
 \qquad (3)
```

The family is fixed before the permutation is drawn. No restriction is made on how a covering pair is chosen. To prove (3), group permutations by the minor choice and the pair. Fix such a group.

1. Read the coordinate functionals on $U$ in increasing time order, breaking ties by index. Keep a pivot whenever a functional is independent of the previous ones. Each nonpivot coordinate equals a fixed linear combination of earlier pivots on all vectors in $U$. Do the same for $V$ in **decreasing** time order. There is some time $a$ with at most $`h/b`$ pivot coordinates in the two lists together. Let $`I_*`$ be the row pivots and $`J_*`$ the column pivots within that time.
2. For a nonpivot row at time $a$, subtract its pivot combination to get a row functional annihilating $U$. It uses only rows at times at most $a$. For a nonpivot column at that time subtract its pivot combination to get a column vector annihilating $V$, using only columns at times at least $a$. Applying both to $N$ gives exactly the same scalar as applying both to $`M_J`$.
3. Only the diagonal block at time $a$ can contribute on the triangular side. Its scalar is the entry of $`P_\pi`$ at the two nonpivots plus a fixed combination of entries involving a row of $`I_*`$ or column of $`J_*`$. Subdivide the group by remembering $`\pi^{-1}(i)`$ for $`i\in I_*`$ and $`\pi(j)`$ for $`j\in J_*`$. This costs at most $`k^{h/b}`$ choices and fixes those entries. Consequently every entry of the permutation matrix is given within a subgroup by a fixed polynomial of degree at most $b$, including constant polynomials for the fixed entries.
4. Multiply the $k$ polynomials for the ones of each permutation, one product per permutation in the subgroup. Evaluating at the chosen settings gives the identity matrix. As in [the interpolation count](routing.md#can-fixed-linear-mixing-shorten-this-construction), linear independence bounds the subgroup size by the monomial count in (3).

This argument tolerates arbitrary strictly lower blocks, arbitrary values in the two corrective terms and arbitrary changes of the membership equations between permutations.

Put $`L=\log_2 k`$ and $`b=\lfloor\sqrt{L/\log_2 L}\rfloor`$ for sufficiently large $k$. For $`h=O(k)`$ and $`m=O(kL)`$ the logarithm of the binomial coefficient is at most $`kb\log_2(e(1+m/(kb)))=O(k\sqrt{L\log L})`$. The pivot information has the same upper order. Hence

```math
 \log_2 s\ \ge\ \log_2(k!)-O(k\sqrt{L\log L}).
 \qquad (4)
```

In particular this holds for the exact column spaces, and separately for the exact row spaces. More generally it excludes any predetermined collection of $`2^{o(k\log k)}`$ pairs even if each pair has a generous linear dimension allowance. In the single-copy version the same elimination works for any polynomial approximation of degree $`o(\log k/\log\log k)`$ to the permutation matrices themselves. With that many pairs the dimension allowance must then be at least $`(1-o(1))k`$, by replacing the monomial count in (3) by the one at the given degree.

## What still fails

Knowing the **rank** of an error does not supply the pivots' linear combination coefficients. Even adding an all-ones matrix to a permutation matrix changes every entry in its permutation product to zero over the binary field. At four positions two disjoint transpositions of the row labels with no fixed points give a different permutation product equal to one on that same altered matrix. Thus the uncorrected interpolation argument can reverse its test even at rank one.

The parameters in (2) can already encode order $`k\log k`$ bits of information. The correction spaces might take nearly factorially many values as a consequence of the very same parameters. Counting their names again as paid work would double charge that dependence. A lower bound for (1) would require a further restriction on how the two spaces vary, or a proof robust to unrelated rank errors. A construction for (1) would answer the library question positively, leaving the physical implementation costs separate.
