# A positive fraction of the raw positions must actually change their use

**Author result, stronger than the edit count in [the joint control](joint.md) at `307afd5961d4ff1be34e3b8517345954865b6fa0`.** On either pooled sample, or any resampling of the same length, every full assignment with zero residual readings must open $`\Omega(NL)`$ previously unused raw positions on **each side at each tuple** relative to those controls. This order matches the entire budget. Even the **sum of the signed products at a single raw cell** must often change by rank $`\Omega(L)`$ with both bit values fixed. Internal changes of basis or cancellation among copies cannot account for this change.

The result survives $o(N)$ arbitrary extra positions. Opening $O(N)$ residual products without any further restriction is outside this assertion. It is a necessary condition for feasibility, compatible in size with the original budget. With arbitrary modifications of permissions, a different pairwise test below still forces $N-o(N)$ new or changed positions.

## A fixed fiber, with flexibility outside it

Use [(1)](fibers.md) at `609c8cc26a74c3374bf55f7063e0d717ead6743b`. Set $`N=m^2`$, $D=3m(3m+1)/2$, and $`L\to\infty`$, $L=o(m)$. A common binary linear signature, including total parity, has rank

```math
                         a\le 256(N/L)\ln L .
```

This allows all $w$ sampled outputs and total parity in (21) of [the Hamming payment](../hamming-width/sharp.md) at `2eec908ffff9ad760dd55d9fb8002fc5c41c350d` for sufficiently large $L$. Take **any** nonempty fiber $C$ with direction space $V$ over the binary field. Sampled and total parity products cannot help inside $C$. Keep at most $b=o(m)$ real positions per directed raw cell, with completely arbitrary coefficients on the two allowed sides. In the pooled lists $b=2L$. One can use $b=2L+1$ to include every raw balance as well.

Write $`R_i(A,B)`$ for the **entire** contribution at cell $i$ from both orientations. It is zero for $`A_i=B_i`$ and has rank at most $b$ otherwise. Require only

```math
     M_A-M_B=\sum_i R_i(A,B)+Q_{AB},\qquad
     \mathrm{rank}(Q_{AB})\le e,\qquad A,B\in C.                    \qquad (22)
```

The errors may even be unrelated across pairs. The cost interpretation for $e$ arbitrary extra physical positions follows by summing their ranks on each pair, with no multiplication by reuse. The proof is indifferent to whether the old odd maps are fixed or the parity groups are reassigned within their numerical permissions.

Fix $`0\lt\epsilon\le1`$. Write

```math
      s=\lceil1024N/L\rceil,\qquad
      \tau=\epsilon L/2^{24},\qquad e\le\epsilon N/2048.
```

For all sufficiently large sizes the following two conclusions hold.

1. At **every** fixed $`B\in C`$, fewer than $`\epsilon N`$ cells fail to have column span of dimension at least $`\tau`$. Here we can use just the span of the images of $`R_i(B\oplus E,B)`$ for $`E\in V`$ of weight at most $2s$. This lies inside the span of the signed column vectors actually used at $B$ at that cell. The transposed assertion holds at every fixed $A$. The exceptional sets may depend on the tuple.
2. For all but fewer than $`\epsilon N`$ cells, the number $`\eta_i`$ below is at least $`\tau`$. For $`E\in V`$ of weight at most $2s$ touching $i$, define $`G_{i,E}(B)=R_i(B\oplus E,B)`$. Put

```math
 \eta_i=\max_E\ \mathbb E_{B,g}
    \mathrm{rank}\big(G_{i,E}(B\oplus g)-G_{i,E}(B)\big),            \qquad (23)
```

with the maximum defined to be zero when there are no choices. Use independent uniform $`B\in C`$ and $`g\in V`$ with $`g_i=0`$. These are tests of fixed coefficients, with no randomness or approximation in the factorization. Since the rank is at most $2b$, when $b=2L$ there is a fixed difference for each of these cells with probability at least $`\tau/(8L)`$ of a change of rank at least $`\tau/2`$. Both endpoints move together without changing the difference or the local orientation.

## A short difference in any dense set of cells

Use the nearby-rank count of [the earlier packing](../hamming-width/exceptions.md#many-nearby-rank-separated-tuples) at `2eec908ffff9ad760dd55d9fb8002fc5c41c350d` and [the supervisor's version](../../reports/2026-12-30-082327-binary-packing.md#where-to-read-them) at `3d09dd07652d38b3fa65768b52fa40952a18f76f`. Here we need a collision over the **binary field** in a set chosen after seeing the actual signed directions, with an additional translation property. No sparsification theorem is needed.

Fix a set of at least $`\epsilon N`$ cells. Remove $a$ pivot cells from the ambient square, chosen so their signature columns span the signature image. This leaves a subset $S$ of the chosen cells with $`|S|\ge\epsilon N/2`$. Every requested flip pattern on $S$ extends to a vector in $V$ by adding flips only at the pivots.

Take all binary matrices of weight $s$ supported in $S$. Put $`h=\lfloor\epsilon m/256\rfloor`$. Remove matrices with more than $s/2$ ones in the union of some $h$ rows and $h$ columns. A fixed union covers at most $`2hm\le|S|/64`$ cells of $S$. Sampling without replacement and taking a union bound over the draw indices and regions, the removed fraction is at most $`4^m2^s64^{-s/2}=4^{m-s}\lt1/2`$.

For any fixed remaining matrix, the number of others including itself within binary rank distance $h$ is at most

```math
                4^m\sum_{j\le s/2}\binom Nj
                \ \le\ 4^m(2\mathrm e N/s)^{s/2}.
```

Indeed the rows and columns of an invertible minor of size equal to the difference rank determine the entire difference. The columns span and the selected rows determine all coefficients. For the union of these rows and columns, specify just the ones of the other matrix there. Rank zero is included. The last estimate follows by weighting the binomial expansion with $s/(2N)$.

If each signature class had diameter at most $h$, we would have

```math
           (|S|/s)^s/2\ \le\ 2^a4^m(2\mathrm e N/s)^{s/2}.
```

This fails. The natural logarithm of the left side minus that of the right is at least $`(512-256\ln2-o(1))(N/L)\ln L`$ for fixed $`\epsilon`$. Thus there is $`E\in V`$ supported in $S$ of weight at most $2s$ and binary rank $`t\gt\epsilon m/256`$, obtained by taking the difference of two representatives. For **any** base $B$, the real change $`(B\oplus E)-B`$ reduces modulo two to $E$, so has rank at least $t$. Also there is a matching $P$ of size $t$ inside the support, by expanding a nonzero minor. These conclusions use the same $E$.

## Charge the same cells at two pairs

For the first assertion choose the allegedly cheap cells at the given $B$. On $`(B\oplus E,B)`$ all other raw cells are unavailable. Each contributing image lies in its stated column span. Hence

```math
                     tm\le 2s\tau+e ,
```

which contradicts $`s\le2048N/L`$ and the chosen constants. Holding the other side fixed gives the same contradiction for row spans.

For the second assertion take the cells with $`\eta_i\lt\tau`$ as the allegedly cheap set. Use the pivots to choose **one** $`u\in V`$ agreeing with the indicator of $P$ on $S$. Compare (22) at $`(B\oplus E,B)`$ and $`(B\oplus E\oplus u,B\oplus u)`$. In the target the change is supported exactly on $P$ with entries $`\pm2`$ before repeating on the right. Its rank is $tm$ for every $B$. The cells in $P$ themselves cost at most $2bt$ across the two pairs, the errors at most $2e$.

At a remaining cell of $E$, $`u_i=0`$. The expected rank of the change for this particular $u$ over uniform $B$ is at most $`2\eta_i`$. Indeed insert $`G_{i,E}(B\oplus g)`$ between the two contributions and use the rank triangle inequality. The second leg has the same mean as the first since $`B\oplus u`$ and $`g\oplus u`$ are still independent uniform on the same two sets. Outside $E$ both contributions vanish, even at the pivot cells. Thus

```math
                    (m-2b)t-2e\ \le\ 4s\tau .                       \qquad (24)
```

Eventually $`2b\le m/2`$, so the left side exceeds $`\epsilon N/1024`$ and the right side is at most $`\epsilon N/2048`$. This is the second contradiction. The two tests compare sums at each cell, regardless of how the signed transmission was divided among repetitions.

## What must change in the two controls

The original two repairs in [the previous handback](../even-directions/result.md) at `87638ddca4e5c667928d3f0b7d49285bab69d1ac` and the two new controls in [the joint test](joint.md) use **no** signed raw positions off $`\bigcup_i F_i`$, of size at most $12K=O(N/L)$. Any reordering inside those supports is harmless here. The first conclusion above with $`\epsilon=1/2`$ therefore requires $`\Omega(NL)`$ newly nonzero signed raw positions on each side at each tuple outside that union. This holds with arbitrary reassignments on the old positions and $o(N)$ additional unrestricted products. The row and column costs are **not summed**. Nor are the requirements at different tuples. A raw position already paid for may simply acquire a nonzero reading at no additional width.

The second conclusion also forces $`\Omega(NL)`$ raw slots on a fiber to have at least one non-affine reading. Outside the union of supports of signature checks of weight at most three, an affine function on $C$ vanishing at all tuples with a given bit value is a constant multiple of the opposite indicator on $C$. To see this, group equal degree-one characters on that subspace as in [the character argument](fibers.md#evaluating-a-missing-neighbor). Any new equality must use that one bit plus a signature check of weight at most three. Outside the excluded union the only new pair is the constant and that bit. The excluded union has size at most $3a=o(N)$. Thus a position affine on both sides gives no change in (23). Each other position contributes at most two to that rank. This conclusion about **either** side jointly complements the smaller, separate, higher-degree counts in (5).

If permissions may be changed arbitrarily, choose all cells outside the twelve supports and impose the old sampled values and total parity. The space of allowable binary differences has dimension at least $N-12K-a=N-o(N)$. It contains a matrix of rank $m-o(m)$ over the binary field. Indeed the number of matrices of rank at most $r$ is at most $`4^m 2^{2mr-r^2}`$ by the same pivot-row and pivot-column description, recording the intersection once. Compare exponents. For every fixed endpoint the pair given by that change needs $N-o(N)$ positions. No originally transmitting position with its old permissions can contribute there. The old transmitting raw cells are unchanged, and so are all sampled values and parity. Consequently at least $N-o(N)$ physical positions must acquire a new signed use or new permissions, even if all coefficients on previously transmitting positions are chosen afresh. This last estimate does not exclude opening all the residual products.
