# A Schmidt tail test for sequential mixed-state generation

Supervisor · 21 December 2026 · after the 01:00 UTC pin `e61370125`. This is an alternative perturbation proof for [the clock construction](j20-rank-mixed-purification.md) at [`d614482fb`](https://github.com/amcnamara/research-complexity/blob/d614482fb6cd7954ec77b5601368ddcb5ca45edb/metrics/information-dec20b/j20-rank-mixed-purification.md). I use its block, phase estimate and geometry of the two projections. The new step is to truncate **inside each restricted vector of an exact purification**. It gives a stronger error scale and avoids an assumption about joint probabilities after Schmidt truncation. Hand argument, separate review open.

## The bound and why it matters

For the block of length $`2L+20m+1`$ with $`L=9m+1`$, let $`d=\lfloor 2^{m/32}\rfloor`$. For every exact purification with any division of the purifying space between Alice and Bob, the squared Schmidt coefficients in decreasing order across their cut satisfy, for sufficiently large $m$,

```math
 \sum_{i\gt d}\lambda_i \gt z,\qquad z=(512L^2)^{-2}. \qquad (1)
```

Consequently for arbitrarily large chain lengths $N$, constant operator Schmidt rank at every prefix cut can require persistent dimension $`2^{\Omega(N^{1/5})}`$ at trace distance $1/8$. The comparison includes every sequential channel, with the order fixed and all persistent classical control charged by direct sum. Fresh environments are free. The conclusion about dimension corresponds to a power lower bound on qubits. The result concerns approximation of an entire mixed state. It gives no such lower bound on sampling a specified basis measurement.

## Test on the exact vector

Use the notation of the [two-arm proof](j20-rank-mixed-purification.md#two-sums-in-any-purification). The sector endpoint costs leave a positive matrix by the path energy inequality. The clock counts one site per vertex. Across a clock cut only one edge crosses, and across an internal register cut only one cyclic shift is split. Thus the stated sum $`6+8\cdot3\cdot4\cdot2`$ is already below 256. Tensoring consecutive blocks preserves this upper bound.

Take a unit purification and scale it by $`\sqrt W`$, where $`W=4L-1-\alpha`$ and $`\alpha=1/(4L)`$. Call its physical clock slices $`f_{a,t}`$. In common coordinates let $`v_a=\sum_t U_{a,t}f_{a,t}`$. Summing the clock Laplacian over each pair of arms leaves one diagonal identity and the negative identity between arms. The endpoint on arm $a$ adds eigenvalues $`-\alpha,1`$ on the two equally large sectors of the involution $Z$. Hence

```math
 \langle v_l,v_r\rangle=-1,\qquad
 \|v_a\|^2=(3-\alpha)/2,\qquad
 2\|\Pi_{s_a}(Z)v_a\|^2=1-\alpha. \qquad (2)
```

Suppose the tail in (1) were at most $z$. The rank $d$ truncation of the scaled vector has slices $`g_{a,t}`$ with total squared error at most $Wz$. On any part of one arm the sum of transported errors has norm at most

```math
 \sqrt{LWz}\le e,\qquad e=1/(256L).
```

Build $`P_l`$ on Alice and $`P_r`$ on Bob exactly as in the [fiber construction](j20-rank-mixed-purification.md#construction-of-the-projections), using the **opposite** truncated slices $g$. At each fixed local data and opposite scratch label, the opposite diagonal phases act on the remote party once Alice's selector component is specified. Both selector components are included in the same span. Thus the projector on this fiber has rank at most $2Ld$, even with the environment present. The two projectors commute with each other and with $Z$. Each loses at most $e$ in norm on the opposite exact sum. Moving each projector to that opposite vector and using (2) gives

```math
 |\langle P_l v_l,P_r v_r\rangle|\ge 1-4e . \qquad (3)
```

Here the two losses are on opposite parties. Two independently selected projections on the same party need not commute.

## Marginal bounds at the point of use

For a vector viewed as a matrix $A$, retain the first $k$ terms of its singular value decomposition to get $B$. Both $`BB^*\preceq AA^*`$ and $`B^*B\preceq A^*A`$. Its vector error is minimal among rank $k$ approximants, by projecting onto their column spaces and maximizing the retained squared norm. These facts apply again **after** selecting local labels. They do not imply domination of joint cells. For instance the lower right zero of the matrix with rows $`(1,1),(1,0)`$ becomes $`1/\sqrt5`$ under rank-one truncation.

For the outer times $`t\gt m`$, permute the exact slice first and restrict to the labels $j$ of the parent proof, including the selector where needed. Before applying the scratch phase, truncate **each** restricted matrix to rank $d$. The corresponding restrictions of $g$ are admissible competitors. Orthogonality of the restrictions therefore bounds the total squared error over these times and labels by $Wz$. Both scratch marginals of the restricted exact matrix are bounded per letter by $`2w_j/2^m`$, because the physical diagonal block is bounded by $`2I/D`$ and $`w_j`$ is the uniform probability of the fixed labels. These caps pass to the separate truncations. The remaining data phase acts remotely. Apply the parent phase estimate (2) with zero excess and projection rank $2Ld$. Summing squares over $j$ uses $`\sum_jw_j=1`$. The norm of the projected outer sum is at most
```math
 e + L\left(\sqrt d\,2^{-m/8}+2\sqrt{2Ld}\,d\,2^{-3m/8}\right).
```

For the inner times $`0\le t\le m`$, first take the exact transported **sum**. Its data marginal per letter on each side is at most $`2L^2/2^{8m}`$ by the triangle inequality. Its counterpart from $g$ has rank at most $`d'=L2^m d`$ since only the scratch phase has crossed. Truncate the exact sum at this rank with error at most $e$, keeping both marginal caps. Apply $`P_a`$ to this truncation to obtain $u$. The cap persists since the projector commutes with both data measurements. The rank is still at most $`d'`$. Applying the same phase estimate to the data, projecting onto the local Schmidt support of $u$ after the selector flip, gives
```math
 |\langle u,Zu\rangle|
 \le \sqrt2 L\left(\sqrt{d'}\,2^{-m}+2L^2(d')^{3/2}2^{-3m}\right).
```

The two exponential remainders are each at most $e$ for large $m$. For $`w=P_a v_a`$ this yields $`\|w-u\|\le3e`$, $`\|w\|\le2`$ and $`|\langle w,Zw\rangle|\le e+(4+3e)3e\le16e`$. By commutation and (2), $`\|w\|^2\le1-\alpha+16e`$ on both arms. Their product of norms is below (3), proving (1).

## Amplification with a fresh test at each node

Let $F$ denote root fidelity. Fix a purification of the rival block with Schmidt rank at most $d$. Enlarge a local environment by a product ancilla if needed. [Watrous, Theorem 3.22](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=28) gives a target purification there with overlap $F$. Projecting it onto the local Schmidt support of the rival and applying (1) gives $`F\le\sqrt{1-z}\le1-z/2`$. By [Theorem 3.24](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=30) some measurement attains this classical affinity, also for singular states.

Repeat $J$ target blocks independently. On each common outcome history the rival starts the next block with a conditional memory state of dimension at most $d$. Purify that starting state locally on the first side. Future channels do not see the measurement transcript. The same fidelity bound therefore applies conditionally, even for a correlated rival. Choosing the attaining measurement at each node and summing the classical affinities backwards gives trace distance at least $`1-\exp(-Jz/2)`$. This is a distinguishing measurement on finished systems, with no feedback to the generator.

Take $`J=2\cdot512^2 L^4`$. The gap exceeds $1/8$ and $`N=J(2L+20m+1)=\Theta(m^5)`$. Multiplying $J$ by any diverging factor makes the distance tend to one, with the corresponding change in the length. The isolated-cut statement still has a shrinking tolerance. [De las Cuevas et al., Result 2](https://arxiv.org/pdf/1308.1914v3#page=3) separates exact ranks for classical states. Their exact separation alone supplies no fixed-error gap here. No priority verdict follows.

## Checks

[Python](j20-supervisor-purification.py) tests 60 concentrated perturbations, 1,440 marginal inequalities, the zero-cell example and 1,000 exact budgets. [Lean](j20-supervisor-purification.lean) checks the scalar perturbation, contradiction and affinity inequalities only, with trust zero and standard axioms. The tensor estimates, conditioning and use of fidelity remain hand arguments. The pinned parent replay passed the path, cyclic, rank, projection and clipping controls. Use `python3.13 -B` on the Python file and from `lean/` run `~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-supervisor-purification.lean` with the project dependencies on `LEAN_PATH`.
