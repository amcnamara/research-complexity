# Quadratically many available recipients for each source

**DESIGN · [recourse](../../../../../../OBLIGATIONS.md) · candidate.** Paid padding and a choice of common terminal columns give $`\Omega(d^2)`$ distinct negative positions **per source**, each receiving an exponential amount in one simultaneous selection. In each of exponentially many disjoint blocks the normalized payment columns available to that source have rank $`\Omega(d^2)`$. The negative positions can recur across sources. The [decision](../../../../SPRINT.md) stays open.

## What changes and what it costs

Let $`C_n`$ be the binary singles and unordered pair products hull in dimension $`D=n(n+1)/2`$. Take any nonempty real polytope $Q$ and real lifts of $`Q,R=Q+C_n`$ at costs $`a,b`$ with $`a+b\le n^3`$. Use affine projection, free equations, all real objectives, arbitrary sharing and possibly unbounded fibers. Set
```math
 \lambda=n^9,\qquad Q^*=Q+\lambda R=(1+\lambda)Q+\lambda C_n,
 \qquad R^*=(1+\lambda)R=Q^*+C_n .
```
A product and a rescaled output give costs $`a_*\le a+b`$ and $`b_*\le b`$. This scales the [ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9`. We allow any redesign of these bodies with $`a_*+b_*\le 2n^3`$. This is the bound used below, since the original cap may be exceeded. A physical bound for every such presentation applies to the product choice, then costs at most a factor of two on transfer. No inference that a given original row survives padding is made.

Take the [register experiment](../../../../SPRINT.md#statement-for-check) at the stated dimensions
```math
 d=2\lfloor n/6\rfloor,\quad m=\lfloor n/3\rfloor,\quad
 r=\lceil\log_2(d+1)\rceil,\quad t=\lfloor n/(3r)\rfloor .
```
Write $A$ for a mask, $x$ for the data, $y$ for payload and $`u_h`$ for unsigned register $h$. At this stage write $`T=A\cdot x-u_h`$ using indicator vectors. Minimize $`F_j=T(T+1)/2-Ty_j`$ successively for $`j=1,\ldots,m`$, then $`G=T^2`$, linearizing bit squares. Use full cumulative prices with unit coefficient on the new reading and sufficient positive weight on the previous price. The elementary gaps are nonnegative and have common zeros at matched register counts. Use the same price and any fixed optimal multipliers per node.

Set
```math
 K=\lfloor 2^{d/64}\rfloor,\qquad p=\lfloor d/1024\rfloor,\qquad
 s=\binom p2,\qquad N_0=1+d+\binom d2.
```
For all sufficiently large $n$ our terminal choice below gives, on paths of probability at least $`1-tb_*2^{-d/64}`$ with independent mask bits of probability $`1/3`$, $`I=tm`$ distinct positive physical sources. **Each** of their sibling lists admits the following.

1. There are $K$ disjoint consecutive blocks. Each offers $s$ legal alternatives with one common end, whose columns in $`\pi^\top`$ are independent. The same holds for the corresponding raw matrix after setting any subset of its entries smaller than one to zero. Thus in each block at least $s$ physical positions can each individually pay a full demand on some alternative.
2. Choose just one switch per block. They can be chosen so the resulting columns have rank at least $s$, and one simultaneous split pays at least
```math
 \frac{\lfloor(K-s)/s\rfloor}{2a_* b_*} \gt  2^{d/128}
 \qquad (1)
```
to each of at least $s$ different recipients per source. These choices coexist on one pair and path. In particular any deletion of $`h\lt s`$ rows leaves rank at least $`s-h`$ for each of these selected source lists.

This gives $`\Omega(n^4/\log n)`$ **ordered pairs** carrying (1). It asserts existence of a favorable split. The [independent historical review](../pr-check/review.md) at `7c46987a9e3a4f13022e5d64c667eac8a838d86f` instead forces $`\Omega(n/\log n)`$ recipients for **every** split of its selected switches. Its verdict applies to the historical questions only. We use its proof in sections 2–3 for marked lists and the dyadic estimate. The new rank and selection arguments have no independent verdict.

## Fix columns before selecting any switches

For every complete mask history $`V=(V_1,\ldots,V_t)`$ take one original terminal optimizer $`q^0_V`$ on $Q$. At every subset $X$ of data indices of size at most two let $`c_V(X)`$ be the target word image with those data bits one, all payload and spares zero, and **all** registers matched to $V$ on that word. Choose arbitrary negative lifts of the $`N_0`$ points
```math
 q_V(X)=(1+\lambda)q^0_V+\lambda c_V(X).
```
All are terminal optimizers on $`Q^*`$ by support additivity. Successive minima on the sum are the sums of successive minima on the summands. Equivalently the cumulative weights can be taken sufficient also for $Q$. Use their uniform average $`q_V`$ and the average of the chosen preimages as the one terminal witness for this leaf. Write $`z_\ell^V(X)`$ for physical slack at each component and $`\bar z_\ell^V`$ for its average. These equalities hold with unbounded fibers because the slacks are affine and we average only finitely many points.

Choose lifted positive columns over $`q_V+c`$ once for all tested target words $c$. Keep all prices on every column, including the extra component columns and all losing crosses. No optimization or lift selection after learning a switch is required. Only $`q_V`$ is used as the end point for switches at $V$. The component readings are applications of the same dual identities at other fixed points. This is a lower-bound test on one unchanged lift, with no copies of inequalities or communication assumption.

Use the marked lists in the CHECK proof. For each of the $`tm`$ payers selected on a good path, at its prefix take the masks with surviving marks. Order by decreasing positive multiplier at the unique paying substep. The mass of marks for this source is at least $`\tau=2^{-d/64}`$ under the uniform law $`\mu`$ on the $`3^d`$ ordered disjoint pairs. Each mark has its actual witnessing descendant leaf and retained end probe. A hit from an earlier mask $A$ means its intersection with the marked data subset $B$ has size one. This subset is disjoint from the end mask $`V_h`$. The marked word has previous counts, register $h$ equal to one, later registers zero and a unit payload at the end substep. It has target gap one at the end and zero at **every** possible starting payload substep for $A$. Its positive-side payment $`p_e`$ and physical negative terms satisfy
```math
 \frac1{2b_*}\le p_e\le 1,\qquad
 p_e\le A_{ee},\qquad A_{ef}=\sum_\ell\beta_{e\ell}\bar z_\ell^{V(f)}
       =d^{Q^*}_{w_e}(q_{V(f)}).
```
Here $e$ uses start price $`w_e`$ and end leaf $`V(e)`$. The start multiplier on the same positive inequality is at least the end multiplier. This proves the demand bound on the actual translated column. No optimizer was replaced to arrange a hit.

## Many starts at a single marked end

Fill $K$ consecutive blocks for this source, accumulating whole masks to marked mass at least $`\tau/(2K)`$ per block. A mask has marginal mass at most $`(2/3)^d\lt \tau/(2K)`$ eventually, so every block uses less than $`\tau/K`$. Ignore any trailing masks.

Within one block the mass of marks having fewer than $K$ earlier hitting masks is at most
```math
 4K(d+1)(2/3)^{d/5}\lt \tau/(2K).
```
Indeed sample each mask independently with probability $`1/(2K)`$, retaining these marks if their mask survives but no earlier hit survives. Each has survival probability at least $`1/(4K)`$. Each outcome obeys the dyadic no-earlier-hit estimate of CHECK section 2. This sampling step is the [ordered predecessor argument](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-114534-ordered-hits.md) at `b250a9b9da4b1ef6af5550e4ae1d74be4728f8e6`. The strict bound follows since $`3/64\lt \log_2(3/2)/5`$.

Fix one such marked end with at least $K$ earlier hits. Use its one witnessing leaf $V$ and one positive preimage for **all** these starts. The distinct earlier hitting masks shatter some set $J$ of $p$ data coordinates by the [Sauer–Shelah bound](https://doi.org/10.1016/0097-3165%2872%2990019-2). Indeed a family shattering no such set has size at most
```math
 \sum_{j=0}^{p-1}\binom dj
 \le 1024^p(1+1/1024)^d \lt  2^{12d/1024} \lt  K .
```
For the binomial bound, splitting on a coordinate gives the union and intersection of the two trace families. They have the original total size and avoid shattering sizes $p$ and $`p-1`$ respectively. Induct by Pascal's identity. The exponential estimate uses $`1+x\le e^x`$ and $`\log_2 e\lt 2`$.

For each two-element $`P\subset J`$ choose one earlier hitting mask $`A(P)`$ whose restriction to $J$ agrees with $`V_h`$ except for flips on $P$. Each has a retained start use, possibly at its own different substep. Its switch ends at the same mark. These are alternatives in the block, not disjoint switches within it.

## Reading a diagonal matrix from actual payments

Let $`e(P)`$ be the switch for $P$. Write $`c_e\ge1`$ for the sum of the cumulative weights on current-stage payload readings up to the start substep. The earlier stages are identical to the prefix of $V$, so every earlier target gap vanishes at $`c_V(X)`$. The old negative loss is independent of $X$. For $`A=A(P)`$ and $`u=(A-V_h)\cdot\mathbf1_X`$ the exact identity is
```math
 \sum_\ell\beta_{e\ell}z_\ell^V(X)
 = (1+\lambda)d^Q_{w_e}(q^0_V)+\lambda c_e\, u(u+1)/2 .            \qquad (2)
```
This permits arbitrary old negative losses. No target gap is subtracted from a nonnegative factorization.

Let $`\Delta_{ij} f=f(\{i,j\})-f(\{i\})-f(\{j\})+f(\varnothing)`$. Form the physical raw payment columns $`Y_{\ell P}=\beta_{e(P)\ell}\bar z_\ell^V`$. The following map is the **same** on all columns in this block, with rows indexed by pairs $`T=\{i,j\}\subset J`$.
```math
 U_{T\ell}=
 \begin{cases}
 \Delta_{ij} z_\ell^V/\bar z_\ell^V&\bar z_\ell^V\gt 0,\\[0pt]
 0&\bar z_\ell^V=0.
 \end{cases}
 \qquad |U_{T\ell}|\le N_0.
```
The four slacks in the difference are distinct components in a sum of $`N_0`$ nonnegative terms. At zero average all vanish. Applying (2),
```math
 (UY)_{T P}
 =\lambda c_{e(P)}(A(P)_i-V_{hi})(A(P)_j-V_{hj}).
```
The result is diagonal with absolute diagonal at least $`\lambda`$. Thus $Y$ has full column rank. The actual $`\pi^\top`$ columns are $Y$ divided columnwise by the positive $`A_{ee}`$, so they too have rank $s$. In this particular change of coordinates the square image has design parameters $`(1,1,0)`$. One can extend these independent rows of $U$ to a basis, then retain those $s$ rows. This says nothing about row sparsity in the original coordinates, or one common choice of $U$ for different ends.

For a matrix $`\widetilde Y`$ obtained by zeroing any entries of $Y$ below one, every entry of $`U(\widetilde Y-Y)`$ has modulus at most $`a_*N_0`$. Eventually $`s a_* N_0\lt \lambda`$. If $`U\widetilde Y`$ killed a nonzero vector, choose a coordinate of maximum modulus. The diagonal part there has modulus at least $`\lambda`$ times that maximum, whereas the error is at most $`s a_* N_0`$ times it. This proves the robust rank assertion. In particular there are at least $s$ distinct rows with some entry at least one, each able to cover the **whole** corresponding demand. The auxiliary truncation certifies availability. Every raw term remains in the original table.

## Make one disjoint choice and compare the cut

For the first $s$ blocks choose a column independent of all previously chosen ones for this source. This succeeds because each block offers rank $s$ before any choice. Pay each demand by any legal split there. Partition the remaining blocks into batches of $s$, ignoring any final incomplete batch for counting. Within a batch choose, one block at a time, a recipient not used yet in this batch and its offered switch with raw payment at least one. Pay the entire demand on that recipient. Any remaining blocks can be used arbitrarily. Blocks are disjoint in the original order, including after restoring skipped masks.

Outside **any** set of $`s-1`$ recipients each full batch pays at least $`1/(2b_*)`$. Excluding the largest $`s-1`$ totals proves (1). There is no coupling of capacities between separate switches. Switches are indexed by source and occurrence as in the sprint graph. The choices do not change any multiplier or preimage. The payments need never be shared proportionally to their normalized mass.

In [CUT's graph](../pr-cut/cut.md) at `844ebd73eb356ae8a7cbff358c1feb0fdb336bdf`, the maximal clipped disjoint sum $`W_{i\ell}`$ is at least the assigned amount from $i$ to $`\ell`$. Hence at threshold $`2^{d/512}`$ each of these sources has degree at least $s$. For **any** proposed recipient set $H$, at least $`(s-|H|)_+`$ of these neighbors are outside it. More directly, if $`|H|\lt s`$ then *every block* offers a whole-demand alternative outside $H$. This is consistent with a different heavy family of switches supported entirely inside $H$. It refutes small universal support on these selectable columns only at the indicated scale.

Use $s$ as source cap in the sprint flow. If a constant fraction of $`Is`$ selected edges can be kept with recipient cap $B$, the original cost is $`\Omega(n^4/(B\log n))`$ using $`a_*\le a+b`$ in the product. The winning regime is $`B=o(n^2/\log^2 n)`$. A common neighborhood of size $s$ would permit only $`sB`$ such edges. The readouts for different blocks act on overlapping physical rows. Their ranks cannot be added. The [basis and deletion calculation](deletion.md) remains applicable.

## Evidence and comparison

The [previous disjoint-column argument](../../../../../recovering-unique-disjointness/runs/udisj-dec31/reports/2026-12-31-002213-disjoint-columns.md) at `0dac76e50a2a787cb96c2c11b95bfb41cb1ebb26` already takes pair differences on shattered coordinates. [The earlier two-hit review](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-check-03/review.md) at `41c6888ce24d4e18cbac95fd4d71fbf91c2cee0a` concerns rank within one payer's changing profile. Here the denominator comes from a fixed average over actual lifts. A bounded readout then acts on physical recipient vectors at **one** common end. The [residual review](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-check-04/review.md) at `aa1f828e18dc9c4b36485966978e1d32f8fda000` uses nested vanishing blocks, which we lack between these siblings. [REGISTER's crossing test](../pr-register/crosses.md) at `0118ce689ba69a5a81c6c5ac2207be2afb92bfd4` leaves large crosses possible. Equation (2) stays valid after such additions followed by our padding, since any negative loss constant across $X$ cancels. At a point before padding the original table vanishes and the positive cost already applies. The construction uses no fixed partner, no intergroup crossed zeros and no smallness of the older payments.

[Lean](Pairs.lean) checks the second difference, the bounded readout including the zero case, and preservation of column rank under entrywise error with a bounded matrix mapping the original columns to a large diagonal. Use $`U/\lambda`$ for that lemma and error one. At trust zero the three statements report only `propext`, `Classical.choice` and `Quot.sound`. [Exact finite checks](pairs.py) use a box and a split simplex on the small words. They check 3,852 matrix entries before and after dropping tiny terms, preservation of normalized rank, and 192 batch assignments. The global geometry, selection and asymptotic inequalities are hand arguments.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-design
python3 -B "$d/pairs.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Pairs.lean")
node graph/github_math.cjs "$d/pairs.md"
```

I compared the indexed programs and semantic search under shattering and pairs. The S2AG snapshot described in [the deletion comparison](deletion.md) has 297 incoming and no outgoing citations for Sauer's DOI. Historical coverage is incomplete. The shattering and diagonal dominance arguments are classical. Priority for this application is open.
