# A matching procedure with hidden rungs

Use the [model](prediction.md) and [thresholds](scale.md). We show a maximum cost $`T/m\le K/2+O(1)`$. A parity mismatch can justify buying a whole ladder. When the two row totals look right, a pair of paths with a small **sum** of gaps can still call for extra reads.

## First list

Let $`r=\lceil L\rceil`$, $`g=\lceil4L/c\rceil`$, $`t=\lceil(K+C)/2\rceil`$, with absolute $`C\gt0`$ to be fixed. A strong vote is a majority of $g$ independent replies. On each ladder cut the cycle of $B$ crossings at the first column and then into $`\lfloor B/r\rfloor`$ paths of lengths between $r$ and $`2r`$, putting the remainder into the last. The last path ends at the original first column. End rungs are shared.

Buy a strong vote on the upper left bit and each distinct boundary rung, one vote per internal rung and $t$ replies on every horizontal edge. Obtain the two bits in column one from the upper left bit and first rung decisions. Use the strong boundary rungs in each path. On each path find labels for horizontals and interior rungs minimizing total disagreements with their replies subject to the two end rungs and

```math
r_{i+1}=r_i\oplus a_i\oplus b_i ,
```

where $`r_i`$ is a rung and $`a_i,b_i`$ are the two horizontal parities at crossing $i$. These constraints are feasible, for example by setting top parities and all rungs and computing bottom parities. Use fixed tie rules. The separate fits impose no row closure.

The top displacement of a path is the XOR of its fitted top horizontals. The two row displacements together are determined by this bit and the end rungs. Its **gap** $G$ is the least increase in disagreements on the path when forcing the other top displacement. The alternative always exists by toggling both horizontals at one crossing.

## Choosing what to read again

* If the top displacements have odd XOR around a ladder, request that **whole ladder**. Both row XORs agree by the end constraints.
* Otherwise request every path with $`G\le h`$. Also request both paths of every distinct pair with $`G_i+G_j\le h+z`$ in that ladder.

After the caps and padding below, read every selected horizontal edge with a strong vote once. Replace the horizontal labels of each selected path together. Starting from the strong left data, integrate each row along the first $`B-1`$ crossings. No new fit is needed. The final reconstructed word need not reproduce the unused closing labels.

Presample all possible strong copies. On a given ladder even counting unused votes, any strong error costs at most $`(3B+1)\eta^4=o(\eta)`$ by $`\Pr(S_g\le0)\le3^{-cg}`$ from $`\mathbb E3^{-S_g/2}=3^{-cg}`$. In the analysis first use ideal boundary truths and perfect strong decisions, keeping all the actual weak noise. Paths in this experiment are independent for every fixed word. We charge the probability of any strong error separately where needed.

## Gap tails for one path

Write $H$ for a path with length $`l_H`$ and $`W_H`$ for the event of wrong fitted top displacement. For $`(w,\lambda)=(h,\lambda_x)`$ or $`(z,\lambda_y)`$, uniformly for $`0\le u\le h+z`$,

```math
\begin{aligned}
\Pr(G_H\le u)&\le A_1 l_H \rho^C p_w 3^{\lambda(u-w)},\\[0pt]
\Pr(W_H,\ G_H\ge u)&\le A_1 l_H \rho^C p_w 3^{-w-(1-\lambda)(u-w)} .
\end{aligned}
\qquad (14)
```

Here is the [open pairing argument](https://github.com/amcnamara/research-complexity/blob/a9d740bec439c4fb971e64123040d2c3f85c67df/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-ladder-menu/construction.md#pairing-the-fitted-errors) for these path fits. For any two feasible labelings with common end rungs, list differing horizontals in order of crossing. Their number is even. Pair consecutive entries. Each pair toggles its two horizontals and the rungs after the first crossing through the second. Each move is feasible and these supports are disjoint. Indeed each intervening rung differs exactly when the preceding number of differing horizontals is odd. The moves split the full disagreement change additively. A pair with one edge in each row changes the top displacement. A pair confined to one row preserves it.

For a fixed pair at span $j$, the sum $S$ of true correctness signs on its support has law $`S_{2t+j}`$. For a pair of fitted errors the cost of undoing it equals $`-S\ge0`$ by optimality. Thus any fitted error on the path has probability at most

```math
4 l_H\sum_{j\ge0} 3^{-c(2t+j)}=O(l_H 3^{-2ct}) . \qquad (15)
```

There is one pair per crossing at span zero and at most $`4l_H`$ at each positive span. If the displacement is wrong, one error pair has one edge in each row, so $`G_H\le-S`$ for that pair. This and (5) give the second bound of (14) by summing the geometric series over spans.

If the fit is entirely right, compare it with a best fit of opposite displacement. One of their pairs crosses rows. Every pair has a nonnegative cost, so that pair has $`S\le G_H`$. If the fit has any error, some error pair has $`S\le0`$ already. This proves the first bound of (14) by (5). The unions use fixed candidate pairs and never assume independence within a path.

## Cost of requests and of surviving errors

For an ideal ladder the probability of an odd XOR is at most $`O(B3^{-2ct})=o(1/L)`$ by (15) and $`ac\gt1.07`$. The expected number of individually requested paths per ladder from the threshold $h$ is at most $`A_1 B\rho^C p_h`$. Consider an extra path $H$ with gap above $h$. It needs a distinct partner $J$ of gap below $z$. Split according to $`d=\lfloor z-G_J\rfloor\ge0`$. Then $`G_J\le z-d`$ and $`G_H\le h+d+1`$. By independence across these two paths and (14), the expected number of these extra requests is bounded by

```math
O\left(\rho^{2C}B^2p_hp_z
\sum_{d\ge0}3^{-(\lambda_y-\lambda_x)d}\right)
=O(\rho^{2C}B p_h) . \qquad (16)
```

Use $`\sum_{H\ne J}l_H l_J\le B^2`$, and cap a threshold at $`h+z`$ when the pair rule already imposes it. The same bound holds if many requests involve one partner.

If a path $H$ still has wrong displacement with perfect strong decisions and no abort, it was wrong in the original fit. Its ladder had even XOR and there was a **distinct** wrong displacement $J$ then. This witness may have been fixed since. We must have $`G_H\gt h`$ and $`G_H+G_J\gt h+z`$. For $`G_J\ge z`$ use the second bounds of (14) at $h,z$. For $`G_J\lt z`$ use the same bins $d$ as before. Now $`G_H\gt h+d`$ and $`G_J\gt z-d-1`$. Truncate the latter lower threshold at zero. The exponents again sum geometrically because $`(1-\lambda_x)-(1-\lambda_y)\gt0`$. Thus on any given ladder the probability of any surviving wrong displacement on these paths is at most

```math
O\left(\rho^{2C}B^2p_hp_z3^{-h-z}
\left(1+\sum_{d\ge0}3^{-(\lambda_y-\lambda_x)d}\right)\right)
=O(\rho^{2C}\eta). \qquad (17)
```

Even when no displacement is wrong a site inside a path could be wrong. Because substitutions cover entire paths, this requires an original error in the site's own path. Equation (15) costs only $`O(L3^{-2ct})=o(\eta)`$ there. Correct displacements on earlier paths suffice for the correct starting bits, since end rungs are fixed. This pointwise charge avoids paying for all local mistakes in the word.

## A fixed menu including stops

Fix the path order across ladders. Put

```math
u=\left\lfloor\frac{\ln L}{R L^2}\right\rfloor,\qquad
N=\left\lceil n\lfloor B/r\rfloor/u\right\rceil,\qquad
H_0=\left\lfloor\frac{mR}{32\ln L}\right\rfloor,\qquad
J_0=\lfloor n/L\rfloor .
```

Group paths in sets of size at most $u$ using the public order. Buy all paths in each group hit by a path request. Requests for whole ladders are handled separately. If more than $`H_0`$ hit groups or $`J_0`$ whole ladders are needed, abort with the empty list and a fixed report. Include all combinations within both caps and merge duplicates, using one strong vote per distinct selected horizontal.

For large $L$ and then large $n$, $`H_0\le N/2`$ and $`N/H_0=O(L)`$, directly by these definitions. The menu size, including the empty list, has natural logarithm at most

```math
n\ln2+H_0\ln(eN/H_0)\le\lfloor mR\rfloor\ln2 . \qquad (18)
```

Here all subsets of ladders would cost only $n$ bits and $`n/(mR)\to0`$ as $`\eta\downarrow0`$. The group factor uses $`\sum_{i\le H_0}\binom Ni\le(eN/H_0)^{H_0}`$ by weighting the binomial sum with $`(H_0/N)^i`$. On every path

```math
\frac Tm\ \le\ t+\frac{B+g(1+\lfloor B/r\rfloor)}{2B}
+\frac{g(2BJ_0+4ruH_0)}m
\le K/2+O(1) . \qquad (19)
```

This counts both rows even for a padded group. The group and whole-ladder caps apply before taking the union.

Choose $C$ large enough in (16)–(17) that the displacement error bound is below $`\eta/64`$ and the mean number of individual path requests before grouping is below $`mR/(128\ln L)`$ across all ladders. This is possible since the constants are independent of $C$. For the actual lists a strong failure on one ladder costs at most $B$ extra path requests there in the expectation estimate, adding $`O(nB^2\eta^4)=o(mR/\ln L)`$. The expected number of whole requests is $`o(n/L)`$. For each fixed word the respective raw counts are sums of independent bounded ladder counts before grouping. At fixed slack, Chebyshev and the strict margins give abort probability at most $`\eta/32`$ uniformly for large $n$. A hit group requires at least one request. At each fixed site, the intersection of no abort and an acquisition error has probability at most $`\eta/32`$ by (15), (17) and the strong error charge.

## Report and limits

For completeness, use the [open report](https://github.com/amcnamara/research-complexity/blob/a9d740bec439c4fb971e64123040d2c3f85c67df/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-ladder-menu/construction.md#delivering-one-report) with $`p=1/3-\eta/4`$ and $`j=\lfloor mp\rfloor`$. A Hamming cover of radius $j$ takes at most $`\lceil(m+1)2^m/\binom mj\rceil`$ centers by sampling that many uniformly and union bounding the probability of a missed word. A fixed padded index costs at most $`m(1-H_2(p))+O(\log m)`$ bits by Stirling. The entropy derivative on this interval is at most two, so the budget with its floor fits for large $n$.

Independently shift the estimate cyclically by a uniform public shift and XOR it with a public uniform word. Send only an index of a covering center, undoing both transformations for the queried site. The shifted site is uniform independently of the masked word even conditional on the estimate. Hence the pointwise compression error is at most $p$. The same fixed length on abort carries no flag or list information. Total error is at most $`p+2\eta/32\lt1/3`$.

For each fixed allowed slack, feasibility for all large $n$ follows also by reading a spanning tree and the anchor sufficiently often and applying this cover. Concatenate protocols on disjoint ladders by joining their first lists and then their chosen second lists. The menu sizes multiply and report lengths add within the respective floors. Thus worst costs are subadditive on feasible sizes. Tile by any feasible size leaving a bounded remainder among sufficiently large feasible sizes. This proves the inner limit equals the infimum of feasible costs per site. Equations (11) and (19) give $`K/2+O(1)`$ for that limit as the slack decreases.
