# How many original bits must a repair change?

Fix the [two-NOT prefix (4)](residual.md#the-adverse-pair), and let $t$ be the largest Hamming distance from the given input to the data of **one** actual call, maximized over all inputs in the retained face. Permit polynomially many positive decoder gates and calls. As in [the three-cut argument](cuts.md), demand correctness against any legal response. Lower bounds hold already for one wrapped response, and upper bounds below use only legal queries.

Two restrictions of the fixed K3 output give matching orders of growth. Here $`D=2^{j-1}`$, and independent elimination keeps $`D-1`$ full seed blocks. All pins refer to physical coordinates in the original length $n$.

## One to almost a whole branch of extra blocks

For any $`1\le g\le D-1`$, retain $`r=D-1+g`$ of the $`2D`$ bottom seeds. Set all other bottom seeds to zero. Set every internal Harnik–Raz test to the support of the identity polynomial, a positive of score zero. Use a clique of size $`\lceil w/2\rceil`$ entirely outside the designated HC vertices and no other edges. This root answer is one, also at score zero. Set ignored bits to zero. Majority with a one becomes OR. The resulting function is the OR of $r$ independent seeds, on exactly $`rm`$ free bits. The $Q$ root edges, $`(4D-2-r)m`$ other seed bits and all padding are fixed. It projects to a full seed at every retained position.

**Claim.** The optimal worst-case change bound is $`\Theta(gm)`$, uniformly over this range of $g$.

For the upper bound choose two disjoint groups of $g$ of the retained seeds, possible since $`2g\le r`$. In one call zero the first group, and in another zero the second group. Keep every other bit as given. Each call changes at most $`gm`$ bits and leaves at most $`D-1`$ nonzero scores. Supply $`(z,w)=(1,1)`$ for transcript $`00`$ both times and OR the replies. Each block survives in at least one of the two queries, so the output is exact.

For the lower bound put $`b=\lceil m/4\rceil`$, $`\eta=\lceil3m/8\rceil-b`$ and recall $`\lambda=b-2k`$. Use the [seed separation](seed.md) with no pins, positives of weight at most $`2k`$ and negatives of weight at least $`b+\eta`$. The stronger weight promises follow from that proof. Its successful positives have weight at most $k$ and a fair random subset has weight at least $`3m/8`$ except with probability $`o(1)`$.

Choose one pivotal seed. For the low installation put every other retained seed at zero. For the high installation put them at fixed negatives of weight at least $`b+\eta`$. As functions of the pivotal data the installations are ordered and both compute its answer. On a low positive the initial total score is zero. On a high negative all $r$ retained blocks have score $`\lambda`$ and each has at least $`\eta`$ ones beyond saturation.

Suppose

```math
t\le \min\{D\lambda-1,\ (g-1)\lambda+\eta\}.
\qquad (6)
```

All calls at the low positive stay below the first cut $`D\lambda`$. At the high negative any call going below that cut would have to remove at least $`(g-1)\lambda+1`$ units from the retained blocks alone, since the other scores cannot become negative. For each block falling to score $`u\lt\lambda`$, its new weight is at most $`2k+u`$, so the data changes in that block cost at least $`\eta+\lambda-u`$. Summing over the blocks losing score costs at least $`\eta+(g-1)\lambda+1`$ edits. The extra $`\eta`$ even for just one changed block matters at $`g=1`$.

Thus the first cut alone works under (6). Replacing every call by AND and evaluating at the low installation gives a polynomial monotone separator, a contradiction as in [the crossing proof](residual.md#a-bound-on-actual-changes-to-the-data). Both entries of (6) are $`\Omega(gm)`$ for the stated range of $g$, proving the lower bound.

## Keeping the entire first child

Pin the left subtree high, the graph empty and all ignored bits low. There are $`(2D-1)m`$ free bits in the right subtree and exactly as many pinned seed bits on the left. The target is $`T_{j-1}=\mathrm{Maj}(L,R,h)`$ on two children of $`D-1`$ blocks each and one fresh seed. Its [lower bound on changes](residual.md#a-bound-on-actual-changes-to-the-data) is $`\Omega(n)`$.

Keep the exterior unchanged. Make the following three calls, where a constant in a data position sets every bit of that block or subtree to it.

| Live data | Supplied data in the right subtree | Total score in units of $`\lambda`$ | Bits changed at most |
|---|---|---|---|
| Left child | $`(L,\mathbf0,\mathbf1)`$ | $`[2D,3D-1]`$ | $`Dm`$ |
| Right child | $`(\mathbf0,R,\mathbf1)`$ | $`[2D,3D-1]`$ | $`Dm`$ |
| Fresh seed | $`(\mathbf1,\mathbf0,h)`$ | $`[3D-2,3D-1]`$ | $`2(D-1)m`$ |

Here $`L,R,h`$ in the middle column mean the entire original inputs of those functions. The fixed left subtree contributes $`2D-1`$ units. Because $`D\ge2`$, all three calls have transcript $`10`$. Supply $`(0,1)`$ on every call. Each reply returns the indicated answer. Combine the three replies by majority. This costs $`O(n)`$ changed bits per call and four positive gates outside the calls.

## Gate accounting

These matching upper bounds are for **access to the response**. Given an original circuit with $B$ binary gates and $`q\ge2`$ NOT gates, direct duplication after cutting the first two gives at most $`2B+1`$ binary and $`2(q-2)`$ NOT gates for the OR, or $`3B+4`$ binary and $`3(q-2)`$ NOT gates for the full child. These are conservative counts before possible sharing. The projections use only wires and constants. Each copy permits unrestricted internal sharing. Neither calculation guarantees $`q-2`$ NOTs across the whole combined circuit. A proof that uses multiple calls to improve the lower budget must control this additional cost.
