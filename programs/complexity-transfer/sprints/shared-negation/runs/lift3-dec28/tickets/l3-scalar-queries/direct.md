# A second way to keep one width factor

**WINDOW · circuit · separate bound.** Even without any sparse network the scheduled scan can use the earlier equation changes to give
```math
                  n^{18/5}2^{g+O(\sqrt u)}
```
by using the [linear-length code](parity.md). The tensor code instead gives the same bound with $`O(u/\log_2 u)`$ in the exponent in place of $`O(\sqrt u)`$. Neither conclusion needs propagation through intermediate copies of other live versions.

Use scale $`s=\lfloor n^{2/5}\rfloor`$ and prepare $`w=\lceil n^{3/5}\rceil`$ consecutive future coordinates at a time. Here $w$ is a length of time in the scan, independent of its count index. Round $N$ up to a multiple of $`4s`$ at least $`n+\Lambda+w+2s+1`$. In the tensor variant use the previous power of $b$ for $s$. The inclusion $`J(r+e,k-1)\subseteq J(r,k)`$ in [the schedule](ahead.md#induction-including-failed-admission) holds unchanged for $`1\le k\le w`$. Carry the future coordinates as raw bits, still using only $`J(r,0)`$ and the auxiliary part in labels.

At a preparation select $`b_0=1+\lceil w/s\rceil`$ consecutive groups starting with the group of $`r+\Lambda+1`$. Translate from each sender to each receiver directly by one [change of equations](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/change.md). Use [protected routing](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/labels.md) and carry the sender's own $`b_0`$ symbol bits in addition to the common short data. Each is a fixed linear observation for the given rank. Here all symbols can be treated together, including the joint completeness test. A single sender or a single failed path is charged as defective for **all** of them. In the multi-origin construction that last step would be unsound. Take fewer than $`\lceil s/2\rceil`$ bad versions and fewer than $`\lceil s/2\rceil`$ bad paths per good receiver, as in the [original count](https://github.com/amcnamara/research-complexity/blob/29430da2b56417c05437786e7d5366bf33cabd8d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-shared-amplification/change.md#why-most-incoming-paths-work). The probability beyond the common slack error is at most $`(p+1)(p n^{-10})^{\lceil s/2\rceil}`$. Thus the same fixing and all admission and silence arguments apply. Decode the groups separately and align the concatenation by one shift of the known phase, retaining the first $w$ desired positions.

Here $`b_0=O(s)`$, so each translation costs $`ns^2 2^{g+O(\sqrt u)}`$ for all names. The selection of all coded bits can even scan all $`N/s`$ stored slots separately for each of the $`b_0`$ desired groups, once per sender and row. This costs at most $`pn b_0(N/s)2^{g+O(\sqrt u)}`$ per preparation. Rank flags are grouped at cost $`O(b_0 n)`$ per sender slot. The phase shift of the concatenation costs $`O((w+s)\log_2(s+1))`$ per receiving row, and decoding costs $`O(b_0p\log_2(s+1))`$ with the linear-length code. These terms fit the direct translation price $`p^2ns^2 2^{g+O(\sqrt u)}`$ since $`b_0N/s=O(n^{4/5})`$ and $`ps^2=\Omega(n^{6/5})`$. At ordinary positions the $`O(w)`$ raw coordinates are included in the long-table costs and dense constant selections.

For $`p=\Theta(s)`$ the total, including outer repetitions and all votes, is at most
```math
 \begin{aligned}
 &2^{g+O(\sqrt u)}\frac ns
      \left[n\,pn(n/s+s+w)+\frac nw\,p^2ns^2\right]+O(n^2)\\[0pt]
 &\qquad\le 2^{g+O(\sqrt u)}
      (n^4/s+n^3w+n^3s^3/w)+O(n^2).
 \end{aligned}
```
All three main powers are $`18/5`$. The tensor variant absorbs rounding, decoder cost and the ratio $`p/s`$ into the larger remainder. Taking $`w=s`$ and $s$ near $`n^{1/3}`$ also gives the originally targeted $`11/3`$ with one width factor by the first line, without using the longer strips. For either degree substitute it for $`7/2`$ in the [direct receiver](receiver.md#raw-port-decision-and-one-selector). The full endpoint follows at every strictly larger fixed degree. The [two-grid receiver](receiver.md#the-specified-middle-mask-and-two-grids) at the longer-strip balance has power at most $`33/5+o(1)`$ at unscaled logarithmic width.
