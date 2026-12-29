# Two positive counts suffice at logarithmic internal cut size

**PRIOR · compare · candidate.** Improve [the large-cell guard](fibers.md) from enumerating subspaces on the cuts to storing one bit per cut assignment and one unary integer per subtree. Keep exactly that model, including external links joining different sites of a single cell. For $t$ internal cut size and $s$ rank allowance, the size of the whole positive test is

```math
 O\left(P^2+P4^t+P^2 2^{s+3t/2}\right).                       \qquad (1)
```

Thus $`w\le\ell`$, $`s=w-1`$ and $`t\le\ell`$ cost $`O(P^{9/2})`$. Even $`t\le3\ell`$ at the same allowance fits $`O(P^{15/2})`$. The constants do not depend on $s$ or $t$. The cap comparison still requires coverage. This improves the degree and the permitted growth of the cuts for [the simultaneous test](fibers.md#linear-correlated-deficiencies-alongside-the-obstruction).

## A rank as a sum of monotone counts

In one cell with $m$ internal edges take the product $W$ of the socket directions $`D_i`$. Use the original binary tuples before imposing agreement. Write $`d_i=\dim D_i`$. Assume nonempty socket lists and check internal affine feasibility separately by the ordinary tree table. The internal disagreement map $`\Delta:W\to\mathbb F_2^m`$ adds the two bits at each internal edge. Let $q$ be the dimension of the annihilator of its image. Let $h$ be the dimension of the directions satisfying agreement and zero on **every** external incidence. The external direction dimension $d$ then satisfies

```math
 \begin{aligned}
 d &= \sum_i d_i-(m-q)-h,\\[0pt]
 |x_{\rm cell}|-d
   &=\sum_i (|x_i|-d_i)+(m-q)+h .                            \qquad (2)
 \end{aligned}
```

Here the raw bits counted inside the cell are partitioned by socket. Unassigned raw bits are counted separately as before. The first identity is rank-nullity first on $`\Delta`$, then on the external projection of its kernel. Internal affine feasibility guarantees that this homogeneous calculation gives the actual projected rank. The second identity has three **positive** terms in unary representation.

1. Use the [local count tables](states.md#guard-implementation) for each socket. A missing list rejects irrespective of the remaining output.
2. Assign one bit per internal edge and zero at every external incidence. To count $h$, require the incident vector at each site to lie in $`D_i`$. These are positive membership tests using possible differences.
3. To count $q$, instead require the incident vector to be orthogonal to $`D_i`$. This says exactly that the bits annihilate $`\Delta W`$, by varying one site at a time. A local vector is legal when either all tuples of dot product one or all tuples of dot product zero are absent. Compute the unary cuts of $q$ on the temporary absence bits. Dualize the gates and reverse the threshold indices to give those of $`m-q`$ on the physical presence bits. The cut at $j$ is the complement of $`[q\ge m-j+1]`$. This operation introduces no NOT gates.

Both homogeneous systems are linear, and all-zero is always allowed on the nonempty domain. No signed rank computation on the whole input was used.

## Exact counts from presence tables

Consider either homogeneous system in its own positive variables. At subtree $S$ record all feasible assignments of its internal cut. Also record in unary the base-two logarithm $`a_S`$ of the number of internal assignments at the zero cut. At every other feasible cut the number is identical by translation. Count only assignments on the internal wires within $S$. At leaves the exponent is zero.

At a join let $p$ count parent cut bits and $j$ count edges between the two children. OR over their $`2^j`$ values for each parent assignment, requiring the two child flags simultaneously. At zero parent cut, the feasible values of those $j$ bits form a subspace. Count its size $N$ by unary addition of the $`2^j`$ joint flags. Use the thresholds at powers of two to get $`\log_2 N`$ in unary. The output exponent is

```math
 a_S=a_{\rm left}+a_{\rm right}+\log_2 N .
```

Indeed there are $N$ disjoint choices each with exactly the product of the two child fiber sizes. This is why arbitrary large integer multiplication and exact flags for the counts can both be avoided. At the root the exponent is the requested dimension. [Count.lean](Count.lean) checks the score identity from rank-nullity, the product of powers and the cut cost inequality.

Filling a join costs $`O(2^{p+j})`$ gates for assignment pairs and $`O(4^j)`$ for the unary count of the joint flags. Since $`p+2j`$ is the sum of the child cut sizes and $`p\le t`$, one has $`p+j\le3t/2`$. The exponents have ranges bounded by the counts of internal wires, with $j$ new slots at each join. The total gates for adding all exponent ranges are $`O(P^2)`$ by charging pairs of slots at their first meeting in a binary tree of sums. Include $`O(P^2)`$ for all final counts and thresholds. Ordinary affine feasibility uses the same presence tables with the original local affine points. For a fixed slope, the flags for contribution parity add only a constant factor to the pair enumeration. This gives (1) after $`O(P2^s)`$ fixed samples as in [the global calculation](kernel.md). These parity passes need no counting.

## Charging a projection of the external values

One need not always pay even the full dimension $d$. Let $`K_i`$ be the projection of the fixed sample space to the external incidences of the large cell, duplicating a slope for each end of a repeated edge. Let $`\rho`$ read the functionals on $`K_i`$ induced by an external vector. Formula (2) holds for $`e=\dim\rho(D_{\rm ext})`$ in place of $d$ if $h$ counts agreement directions with $`\rho=0`$ in place of zero external bits. This is exactly the charge in [the fixed kernel guard](kernel.md).

For the same price suppose the fixed space $`\ker\rho`$ has a realization by homogeneous constraints with a bounded number of binary incidences per site, $`O(P)`$ total added sites over all large cells and internal cut bound $t$ for the **augmented** counting trees. Wire each external incidence separately to its terminal in this fixed realization for the $h$ count. Count all assignments in the joined system. For each admissible boundary value the realization has a common power-of-two number of extensions by linearity. Subtract its fixed logarithm from the count exponent by shifting unary thresholds. The remaining assignments are exactly the socket directions being counted. The $q$ calculation and the actual parity tests use the original cells and cuts. A fixed parity of many external bits, for instance, has a linear chain realization, with a bounded extra cut when arranged along a compatible chain. This premise is on the joint cuts. Small width of the separate parts need not imply it.

[The finite test](count.py) uses four socket directions on a cycle, each with one external bit. It checks both count corrections, all fibers and the version reading only the total exterior parity. The inputs to the circuit throughout are the raw bits. The layouts and any realization of a fixed projection are nonuniform choices charged by their resulting gate counts. There is no general construction here of such layouts from arbitrary unknown correlations.
