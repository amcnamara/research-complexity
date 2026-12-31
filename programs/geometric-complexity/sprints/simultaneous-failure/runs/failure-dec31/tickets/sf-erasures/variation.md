# How much payment variation survives erasing shared positions?

**REPLACE · actual endpoint test · hand proof.** One set of boundary prices forces cubic total variation measured by (3) below. This holds after erasing any small constant fraction of the display dimension in physical positions and fitting a reference of comparable rank to the remaining data. It works at the **exact endpoints**, with an independent negative translation at every column. A hypothetical subcubic sequence must have quadratically many different physical rows whose individual contributions grow without bound. The contribution of a row is unbounded in the model, so the [cubic decision](../../../../SPRINT.md) stays open.

## 1. The two physical lists

Take the selector root of the [prefix report](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678`, with $`p=t=m=N=\lfloor n/3\rfloor`$. The negative body is the root face of $Q$ and the positive body is its sum with the target root of $`C_n`$. Both lifts are fixed before all prices, with $a,b$ physical inequalities, arbitrary affine outputs, free equations and possibly unbounded fibers. Root restrictions cost only equations. Use the [supervisor's boundary prices](../../reports/2026-12-31-101534-crossing.md) at `a6e611f9e54ef014a7421d09a2ccfb329e09bb63` and the [original mask argument](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-payment/cells.md) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`.

For a tested position $`d=(h,k)`$ choose a binary mask $`\sigma^d`$ on the selectors. At selector $j$ the two losses on target words are
```math
 B_d=(x_h-\sigma^d_j)(y_k-\sigma^d_j),\qquad
 B'_d=(x_h-\sigma^d_j)(1-y_k-\sigma^d_j).
```
Use the displayed linear extensions in [the payment proof](payments.md) at `35df770979da42ef7da28e31433e280bace7e308`. Here take **each price separately** on the two bodies. For every column use a target word $c$, any negative $q$, and fixed preimages for the paired outputs $q$ and $`q+c`$. Each price uses any one optimal multiplier list on each entire restricted lift, by attained support duality. These lists are fixed across all winning and nonwinning translations. The chosen $q$ can vary independently even at repeated words.

Index together the two lists of physical positions, keeping both copies and all multiplicities. At position $i$ write $`s_i`$ for its physical slack and $`\lambda_{di},\lambda'_{di}`$ for its nonnegative multipliers at $`B_d,B'_d`$. Define
```math
 g_i=\sum_d(\lambda_{di}+\lambda'_{di}),\qquad
 D_{di}=\varepsilon_i(\lambda_{di}-\lambda'_{di})/g_i,
```
with zero for a zero denominator, $`\varepsilon_i=1`$ on the positive side and $`-1`$ on the negative. Each column $`D_i`$ has $`\|D_i\|_1\le1`$. Put $`S_i=g_i s_i`$ at each paired column. These are the **actual payments summed over the tested endpoints within each position**. The two marginal identities imply exactly
```math
               (DS)_d=(x_h-\sigma^d_j)(2y_k-1).                      \qquad (1)
```
For each price the positive loss minus its corresponding negative loss is the target loss. Subtracting the two target losses gives (1). Neither their optimizers nor their multipliers need agree. This step would fail for data specified only at the price's own winners.

## 2. One fixed family of mask comparisons

Let $P$ be the largest power of two at most $`N/2`$ and $K$ the largest at most $N$. Assume $`N\ge2`$. Use $P$ controls, $K$ payload positions, $P$ disjoint pairs of selectors $`j^+,j^-`$ and all $`M=PK`$ positions $`(h,k)`$. Take sign matrices $`H^{(k)}`$ of order $P$ with orthogonal rows, and a sign matrix $W$ of order $K$ with orthogonal rows. For example use the Walsh signs $`(-1)^{i\cdot j}`$ on binary index vectors, whose distinct rows cancel in pairs when one differing bit is flipped. One may take the same $H$ for every $k$ so that each control uses a single mask. One may also choose the matrices separately.

Choose complementary mask bits on each selector pair so that
```math
              \sigma^{(h,k)}_{j^-}-\sigma^{(h,k)}_{j^+}=H^{(k)}_{hj}.
```
Other bits are arbitrary. For each pair index $j$ and payload word index $l$ use the two words at these selectors with identical controls and with $`2y_k-1=W_{kl}`$. The controls can depend on $`j,l`$. Subtract the payment column at $`j^-`$ from the one at $`j^+`$ to give column $`(j,l)`$ of $Z$. This is an observable signed change. Its entries can have either sign. From (1),
```math
              DZ=A,\qquad A_{(h,k),(j,l)}=H^{(k)}_{hj}W_{kl},
              \qquad AA^\top=M I_M .                                 \qquad (2)
```
Indeed different $k$ give orthogonal rows by the sum over $l$, and at a common $k$ use the sum over $j$. If $q$ is common within each paired difference, even if different across pairs, the entire negative contribution in (2) vanishes. This follows at the level of the individual support losses, even with unrelated preimages. In that case (2) and the following bounds also hold with only the positive positions.

## 3. Erasures and fitted references

After seeing the whole table take any set $I$ of $s$ physical positions and **any** real matrix $G$ of rank at most $l$ on the remaining rows. Write $`Z_i,G_i`$ for the corresponding row vectors. Then
```math
 \boxed{\displaystyle
 \sum_{i\notin I}\|D_i\|_2\,\|Z_i-G_i\|_2\ \ge\ (M-s-l)\sqrt M.}      \qquad (3)
```
The left side is also bounded above by the total absolute entrywise error on the remaining rows. There is no probability or choice of a generic optimizer in (3). Each summand at zero reference is the Euclidean norm of the physical row's multiplier differences across prices times the Euclidean norm of its slack changes across the word pairs. In particular rescaling an inequality has no effect on it.

To prove (3), let $E$ be the orthogonal projection onto the complement of the span of $`D_i`$ for $`i\in I`$ and the image of $`D_{I^c}G`$, where the subscript restricts columns. Its rank is at least $`M-s-l`$. Pair (2) with $`EA/\sqrt M`$ in the entrywise inner product. The test matrix has operator norm at most one. The left pairing is
```math
 \sum_{i\notin I}\langle D_i(Z_i-G_i),EA/\sqrt M\rangle
           \le \sum_{i\notin I}\|D_i\|_2\,\|Z_i-G_i\|_2
```
by Cauchy–Schwarz, using column times row within the pairing. The right pairing is $`\mathrm{tr}(E)\sqrt M`$ by (2). The same proof permits deleting $f$ tested positions and $g$ contrast columns too, replacing $`M-s-l`$ by $`M-s-l-f-g`$. Add the missing coordinate axes and missing columns of $A$ to the excluded space for $E$, extend the fit by zero and use the corresponding restricted norms. The test matrix then vanishes on all omitted entries.

For example take a fit on all positions with $`l\le M/4`$ and erase the $`\lfloor M/4\rfloor`$ largest summands. Even after that erasure the remaining sum is at least $`M^{3/2}/2`$. Thus at least $`\lfloor M/4\rfloor+1`$ **distinct** physical positions each have
```math
             \|D_i\|_2\,\|Z_i-G_i\|_2\ \ge\ \frac{M^{3/2}}{2(a+b)}.
```
For a common translation within each pair use $b$ alone on the positive list. On a subcubic sequence the threshold diverges since $`M=\Theta(n^2)`$. This tests real sharing even when a reference is fitted after all the multiplier choices and translations. It remains true after ordinary padding costing at most $`a+2b`$ or after arbitrary replacement of either lift, using the actual new counts.

## 4. Sparse probes and scope

A version needs only one-hot payloads. Keep the same paired masks and let $K$ now be the largest power of two at most $`N/2`$. For each $`j,l`$ take the selector difference once at the unit payload $`e_l`$ and once at the unit payload $`e_{K+l}`$, subtracting the second difference. Controls can be unit words as well, equal within each selector pair. The four translations may all be different. For the same prices on $`k\le K`$, the right side of (2) is now $`2 H^{(k)}_{hj}{\bf1}_{k=l}`$. Its row Gram matrix is $`4P I_M`$. The identical proof gives (3) with $`2\sqrt P`$ in place of $`\sqrt M`$. Thus the sparse test retains the erasure conclusion at a smaller total scale. This also applies to the [supervisor's three one-hot banks](../../reports/2026-12-31-103034-coded.md) at `30b7d940e4fe8671704bf25182d850ebc7869a84` with the available anchor bank sizes. Only the tested anchor readings enter.

The orthogonal-sign idea is related to [SHARE's calibrated price bound](../sf-load/boundary.md) at `1552015e1255257964382ed334058d3121de0278` and [MINIMA's three-bank test](../sf-branching/coded.md) at `49c8bd84d93bc68d298a6601066cb36385393b58`. The conclusion here is a physical payment variation bound with both marginal columns and arbitrary numerical rank corrections. It does not require a small negative loss anywhere. The signed differences in (1) also explain why the nonnegative weights in [the individual-product test](erasures.md) at `702acb6e8d440820c25cbbf248e3b0bd88aec5ad` do not give this conclusion.

**First gap.** Nothing here limits the product of the two norms in (3) by one per physical inequality. In particular large negative losses can accompany large positive payments. Even at common translations there is no bound here on how much of a fixed total loss on other columns a single physical term can redistribute. Turning (3) into a physical lower bound needs information controlling those numerical contributions after all permissible shared uses. The result has no implication that the unrestricted physical budget is cubic.
