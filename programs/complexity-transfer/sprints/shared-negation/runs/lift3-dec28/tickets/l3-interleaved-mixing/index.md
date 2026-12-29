# A single bypass for simultaneous linear constraints

Use the host, closures, sizes and actual NOT order of [the interval test](grid.md). This construction needs no lower-bound premises. It costs $`O(P^6)`$ gates and at most $`\lceil\ell\rceil-17`$ NOTs on all sufficiently large orders. The **entire computation of the NOT inputs** can be built using $`O_\epsilon(P^{1+\epsilon})`$ ordinary gates for any fixed $`\epsilon\gt0`$. When the data are partitioned by whole regions, the union of those ordinary gates mixing across **any** of the partitions has size $`O(P\ell^2)`$ beyond the local work. The same circuit works for every simultaneous choice of the linear constraints allowed below. No tap or answer other than the decision is required.

## What can change

Partition the vertices in the wiring. In each region $i$ take the affine hull of each offered list, require equality on internal edges and project the feasible assignments to the incidence bits on its boundary. Keep an empty set empty. Call the result $`Q_i`$. Define $`\rho_i`$ to be zero on empty, one plus the dimension otherwise. Inclusion implies increasing $`\rho_i`$, strictly on a proper inclusion. The regions may have up to $`C\ell`$ raw ports apiece, for fixed $C$. No restriction on their interaction graph is made.

* Designate some regions with prescribed intervals $`[a_i,b_i]`$ of acceptable values of $`\rho_i`$. Allow any contents, with
```math
                   \sum_i (b_i-a_i+2)=O(P/\ell).
                   \qquad (7)
```
* All remaining vertices may be individual sites with one prescribed value of $`\rho_i`$ each, separately from (7). There can be linearly many. At these sites even the equations, their right sides, and the assignment of variables to incidences can change, provided the dimension condition is met. An exact dimension does not specify a subspace.

Call a word active when all these stipulations on the ranks hold. We require no information on the ranks from outside. At an active word we recover both signs of a full description of every $`Q_i`$ and decide the **joint** equations. This allows dependent choices of the coefficients, dense sharing, arbitrary many constraints per unknown up to the graph size, and inconsistent orders of eliminating or reinstating constraints. The same variable on two sides must take one common value. In particular the calculation makes no assumption that either side alone decides the answer.

## Repeated weight with a local rank increment

Use $`d_i=b_i-a_i+2`$ and
```math
        r_i=\max(0,\min(d_i,\rho_i-a_i+1)).
```
Values $`0,d_i`$ flag the two overflows, even if one is impossible. A value strictly between them specifies the actual rank. Put $`h_i=d_i+1`$, $`t_i`$ equal to raw enabled weight in the region and $`w=\lfloor c\ell\rfloor`$ with sufficiently small fixed $`c\gt0`$. Use only the regions of (7) in
```math
    W=\sum_i h_i t_i,\qquad
    A=\left\lfloor W/w\right\rfloor+\sum_i r_i .
    \qquad (8)
```
By (7), $`\sum_i h_i=O(P/\ell)`$ and $W=O(P)$, so $A$ uses $`O(P/\ell)`$ slots. All its unary cuts will be positive.

Here is the local calculation. For any monotone Boolean predicate $f$ of $`n\le C\ell`$ bits with ordinary circuit size polynomial in $`1+\ell`$, every unary cut of $t+w f$ for their weight $t$ has a positive implementation in $`O_\epsilon(P^{\epsilon/2})`$ gates with sufficiently small $c$. This is the [shared restriction form](https://github.com/amcnamara/research-complexity/blob/38a241f76b3908bf314ba7fba5c45795e14b4ed2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#physical-circuit-cost) of the [Kardeş interval lemma, v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10). For clarity, at threshold $j$ the positive simulation has value zero below $j-w$, one at or above $j$ and value $f$ in between. In the ordinary two-rail computation of $f$ push the opposite signs to input literals. For each negative literal substitute the simulation with that bit cleared, width one less, lower threshold unchanged and upper threshold one less. At width zero just use the lower threshold. On a true instance in the band, every true negative literal leaves the input unchanged when cleared and the new subtest passes, possibly by overflow. On a false instance in the band, every false negative literal clears a present bit, keeping $f$ false and remaining below the new upper threshold. Thus the two necessary comparisons follow by positivity. Mask by the original lower threshold and add the upper guard. Share states by the cleared set and depth, even allowing repeated clears. The number of states is at most $`(w+1)\sum_{j\le w}\binom{n}{j}`$ per top cut. Choose $c$ with $`c\log_2(e(C+1)/c)\lt\epsilon/4`$ and $`c\lt C/2`$, and absorb polynomial factors in $`\ell`$. For small $n$ one may always use the larger ambient bound $`\lceil C\ell\rceil`$ in this estimate.

The $`d_i`$ cuts of $`r_i`$ are such predicates. Compute the unary cuts of
```math
                    h_i t_i+w r_i
```
by summing $`h_i`$ local lists of shifted weight, one for each cut and one for the identically zero predicate. Counting the resulting bits over all regions and reading every $w$-th cut gives exactly (8). This accounts for the floor **after** summing, without knowing any separate remainder.

In addition let
```math
          E=\bigvee_i [r_i=d_i],\qquad F=\bigwedge_i [r_i\ge1].
```
For the exceptional ranks of (7), $E,F$ need not be cheap ordinary positive gates. We will obtain activity before the solution as follows. Use a second copy of the integer in (8) with every $`r_i`$ replaced by $`r_i+[r_i=d_i]`$, and another with $`r_i+[r_i\ge1]`$. Both are increasing, bounded locally by $`h_i`$ and use the **same** repeated weights. Therefore all cuts of these two integers are positive by the same construction. The differences from $A$ are respectively the number of high overflows and the number of non-low regions. Once the three exact values are available, checking activity only requires testing two constant differences.

For the individual remaining sites take two aggregate bits. Require that all ranks reach their prescribed values and that none exceed them. Use the AND of lower hits and the OR of upper hits. Both are positive with linear gate price. The second bit must be zero for activity.

## Both signs of the joint data

For each $i$ from (7) take any desired bit $e$ of a canonical description of $`Q_i`$. For example use the empty flag, the rows of the reduced affine equations in a fixed coordinate order, and their length, with deterministic padding. Compute this description by local binary elimination and projection. All local predicates used here have signed size polynomial in $`1+\ell`$, since each vertex has constantly many possible equations and all linear systems have $`O(1+\ell)`$ variables and equations. Using a reduced form is important. Arbitrary choices of internal solutions might change while the projection stays fixed.

Set $e$ to zero at **either** overflow. Then $`r_i+e`$ is increasing in the raw mask. If $`r_i`$ increases, even loss of the bit is harmless. At constant $`r_i`$ the projection at an interior value stays fixed under comparable changes, and at overflow the bit stays zero. The same argument works for the opposite bit, also set to zero at overflow. Every unary cut of each such integer is a monotone local predicate of the kind above.

For each desired rail replace just one $`r_i`$ in (8) by $`r_i+e`$. All other summands and all $`h_i`$ stay unchanged. Thus the new positive unary list represents exactly $A+e$. At $A=j$ use its cut at $j+1$. This gives both signs at every active word. No raw complement is supplied. At the remaining sites an exact rank gives both signs of the local description by constant truth tables. For example enumerate all sublists of that rank forcing the desired bit and test their containment. Inclusion at equal rank makes the results exact.

Now use one ordinary elimination with both signs, substituting AND and OR for each gate and its dual. Impose each recovered system on the common boundary edge variables. Reject any empty projection. This is $`O(P^3)`$ binary gates by [the checked insertion count](https://github.com/amcnamara/research-complexity/blob/38a241f76b3908bf314ba7fba5c45795e14b4ed2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md#direct-gate-check-for-the-projection), or the same direct calculation on $O(P)$ equations and unknowns. Feasibility is equivalent to global affine hull consistency since the regions partition the vertices. A coherent row witnesses it. An odd covering table gives incompatible affine equations on those hulls by cancellation at the edges. This proves correctness on both active signs. Outside the rank bounds the output of this network will be ignored.

## The actual NOT word

Use the [reviewed width-seven circuit](https://github.com/amcnamara/research-complexity/blob/38a241f76b3908bf314ba7fba5c45795e14b4ed2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md#application-with-the-graph-fixed). Its nondecreasing index $u$ has $`N\le v/8400+1`$ values starting at zero. Positive cuts of $u$ come from counting bounded-group rank bits. At exact flags of $u$, positive postprocessing gives the required decision in $`O(P^6)`$ gates. Choose $t$ a power of two of order $`\ell`$ with a sufficiently small fixed multiplier. Define an early score $S$ by adding

* the three indices of (8) and its two modifications,
* the two aggregate site bits, and
* $`\lfloor u/t\rfloor`$.

Write $`M=O(P/\ell)`$ for the slot count of the sum before the last summand, including zero. Search $S$ in $`M+\lceil N/t\rceil`$ slots by binary subdivision with empty slots padded above. At a depth OR the selected thresholds gated by the current node flags, use one physical NOT on the answer and form the two child flags. The NOT input is the actual bit of $S$. At the end all score flags are available.

Recover **all input bits to this last sum in both signs** in near-linear size. Sort their concatenated unary lists using comparators with outputs $`l=x\land y,h=x\lor y`$. Given the flags of $S$, prefix ORs supply the complements of every sorted output. Traverse the network backwards. For each comparator use
```math
              \neg x=\neg h\lor(y\land\neg l),\qquad
              \neg y=\neg h\lor(x\land\neg l).
```
These identities use only the signs already supplied. They recover the exact flags of the separate indices by adjacent bits. A fixed difference of two indices can be tested by OR over matching pairs of flags, using linear size. Thus the activity bit and its opposite are available **before** the fine search.

For the last $`\log_2 t`$ NOTs use the same binary search with thresholds at $`1\le i\lt t`$ given by
```math
   [\text{inactive}]\land
       \bigvee_{0\le j\lt\lceil N/t\rceil}
          ([\lfloor u/t\rfloor=j]\land [u\ge jt+i]) .
```
The actual NOT-input word is
```math
                  p=tS+\begin{cases}0&\text{active},\\[0pt]
                                      u\bmod t&\text{otherwise}.
                      \end{cases}                              \qquad (9)
```
Reassemble $u$ on the inactive branch from the selected flags. Use the joint projection decision on activity and the reviewed positive continuation otherwise. No activity or sign outside this computation is needed. As in [the previous full search](https://github.com/amcnamara/research-complexity/blob/38a241f76b3908bf314ba7fba5c45795e14b4ed2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-opposite-cuts/branches.md#one-physical-search-and-a-full-fallback), choose the multiplier for $t$ after all other constants, so eventually
```math
          t(M+\lceil N/t\rceil)\le t(M+1)+N
                   \le v/8192\le2^{\lceil\ell\rceil-17}.
```
This proves the NOT count, including rounding. The active branch alone uses $`\ell-L+O(1)`$ NOTs, with both activity flags retained.

## Price of the common pool

For fixed $`\epsilon`$ take $`\epsilon\le1`$ without loss. Each ordinary positive sorting network can use $`O(n\log^2(2n))`$ gates on $n$ bits. To recall a construction, recursively sort halves in opposite directions then merge a bitonic list. Compare opposite positions in a list of power-of-two length, putting the high bits first. A cyclic run of ones of length at most half leaves the second half zero and projects to a cyclic run in the first. For a longer run the dual statement holds for zeros. Recursing on both halves therefore sorts in logarithmically many comparator layers for a merge. Padding by zeros suffices. Each comparator costs two gates and its reverse uses four more.

The initial local lists for the three scores use $`O_\epsilon(P^{1+\epsilon})`$ gates, by (7), the local bound and its polynomial logarithmic factors. Each score counts just $O(P)$ bits in total since $`\sum_i h_i(t_i+w)=O(P)`$ even at the maximal local weights. Their sorters, the bounded-group rank gates and sorter, the last sum and its reversal, both searches, the activity comparison and the fine gating take $`O(P\ell^2)`$ gates altogether. All claims about variation or mixing of the actual NOT-input computation count **this whole prefix**, through the final NOT. For partitions that do not split the regions of (7), the local lists never mix the sides. Every other prefix gate is included in the one $`O(P\ell^2)`$ bound, even when its status differs across partitions. The outside raw wires and the ordinary continuation can use arbitrary taps.

Only after the last NOT do we need the local changes $A+e$ for the solution. There are $`O(P\ell)`$ bits to recover since the sum of the squares of region sizes is $`O(P\ell)`$. Even recomputing a whole sorter of $O(P)$ inputs and a changed local list per bit, with separate flag selection, fits $`O(P^4)`$ gates. The joint elimination and all routing fit this bound too. This leaves the asserted $`O(P^6)`$ price including the unrestricted fallback. Hence the literal $`P^8`$ comparison is met for all sufficiently large orders.

## Consequence for unrestricted intervals

A coarse block is the set $[tj,tj+t-1]$ of labels with $S=j$. There are $`O(P/\ell)`$ blocks. For the **whole union of active words** every attained label in a block is the same by (9). Even a hard interval with only its positive set restricted to active words, or only its negative set so restricted, must cross a block boundary. To see this, at fixed $S=j$ compute two positive bits $`A_j,B_j`$ using flags of that constant instead of the initial NOTs. On the active branch use the projection answer for both. Otherwise use zero and one respectively. For either bit $`D_j`$ use the raw positive circuit
```math
              [S\ge j+1]\lor([S\ge j]\land D_j).
```
At $S=j$ activity and both rail substitutions are exact. Elsewhere only the guards matter. Thus the lower test accepts the active positive upper tail and rejects the entire negative lower tail for any two endpoints in this block. The upper test accepts the entire positive upper tail and rejects all active negatives in the lower tail. Each costs $`O(P^4)`$.

Consequently disjoint intervals witnessing hardness with at least one such side number $`O(P/\ell)`$ even when the restricted side changes between intervals. More generally delete all active words of **both** signs. If the remaining tails within a block have a positive separator $G$, take its AND with the upper test and OR with the lower test. This solves the original tails at a cost of $`|G|+O(P^4)`$. Hence every packing for the original $X,Y$ at $`P^8`$ gives a packing on the uncovered signs at $`P^8-O(P^4)`$ after losing at most $`O(P/\ell)`$ intervals. This last assertion concerns the actual labels of this decision even on uncovered inputs. It does not bound the size of a packing on the uncovered signs.
