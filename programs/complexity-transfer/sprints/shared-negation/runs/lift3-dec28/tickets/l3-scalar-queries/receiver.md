# The single receiver at both physical prices

**WINDOW · circuit · transfer.** Freeze [the prescribed Lift2 ordered split graph](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md#one-fixed-comparison), label choices, request order, trees, matching, constants and first-core singleton charge at each sufficiently large order $v$ before the circuit. Write
```math
 P=16v,\quad \ell=\log_2 P,\quad L=\log_2\ell,\quad
 16\le g\le\ell,\quad D=1+\lfloor P/g\rfloor .
```
Take integer $g$. The circuit is deterministic nonuniform with zero error on the two full closures. Count binary AND and OR and unary NOT gates, including input complements and shared producers, once each. Constants, inputs, wires, depth and fan-out are free.

## Raw port decision and one selector

Use [the port matrix](https://github.com/amcnamara/research-complexity/blob/f710864360bdd4f45e268026587e9a4e263757d2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-interfaces/columns.md#the-forced-vector)
```math
                 A_{i,z}=c_i e_*+\sum_{e\ni i}e_{e,z_e},
                   \qquad \tau=e_* .
```
Any coherent global row sums to $\tau$ by cancellation on each edge and total charge one. Every superset is feasible. The two entries of each edge table in a covering word, together with value one at the star, define a linear functional. By the local parity equations it is zero on every enabled column and one on the target. Thus every subset of such a word is infeasible. This decision on port span suffices even on the entire disagreement of the two regional outputs, and needs no gate from them.

On the input of weight $x$ form a mask $S_0$ on $`\mathrm{diag}(A,I_P)`$ with target $`(\tau,0)`$. Enable the given ports and the first $`P-g\lfloor x/g\rfloor`$ identity columns. Every identity coefficient in a solution vanishes. The mask has weight $`y=P+(x\bmod g)`$. Compute all raw thresholds in $`O(P^2)`$ positive gates. Binary search for $`\lfloor x/g\rfloor`$ on a balanced tree padded to a power of two with impossible upper values. At one depth take the OR of the midpoint thresholds gated by their parent activations. Exactly one parent is live. Negate this bit once and use the two choices with the parent activations to route to both children at every node. This takes $`O(D)`$ total gates with $`\lceil\log_2 D\rceil`$ NOTs. Shared prefix ORs of the leaves set the identity permissions at $`O(D+P)`$ further cost.

The [stronger supplier](network.md) has no nullity requirement. Use it directly on $`n=2P`$ columns with start $P$. The single raw output then has
```math
      \text{gates}\le P^{7/2}2^{g+O(\sqrt\ell)}+O(P^2),
      \qquad \text{NOTs}\le\lceil\log_2 D\rceil=\ell-\log_2g+O(1).
```
It computes port span on the whole raw cube. On the full closures the three lower assumptions are unnecessary for this upper bound.

## The specified middle mask and two grids

For [exactly (1) and (2)](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement), take $`M=16P`$, $`h=g`$, $`m=M+2g`$. Take $B$ with $m$ rows and $`2M`$ ordinary columns and a mark $t$. Require full augmented row rank, weight above $`M/32`$ for every nonzero row combination and every nonzero dependence, and rank at least $`\min(m,|J|)-P-3g-\lceil3\sqrt M\rceil`$ for every augmented column subset $J$. With $`n=2M`$ and start $M$, the same positive supplier decides both signs of
```math
  [t\in\mathrm{span}(B_T)]\quad\text{on}\quad
  M\le |T|\lt M+g,\qquad g\le |T|-\mathrm{rank}(B_T)\le7g .
```
It receives only the positive permissions of $T$. For this promised use its physical size $S$ satisfies
```math
             S\le P^{7/2}2^{g+O(\sqrt\ell)}\le P^{9/2+o(1)}
                  =o(P^6g^2).
```
Here $S$ is the price denoted by $s$ in (2), distinct from the number of coordinates decoded together.

Substitute the supplier into the [pinned conversion](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/transfer.md#two-sorts-of-positive-calls), retaining its [reviewed scope](https://github.com/amcnamara/research-complexity/blob/b91f575a9a92cafe56fc8489b8dded7c359bb4f5/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-middle/review.md). Here is why covering the central promise is sufficient even with arbitrary answers elsewhere. With $`r=\mathrm{rank}(A_{*,S_0})`$ for the padded matrix $`A_*`$ and $`R=\mathrm{rank}(A)`$, use dimensions $`d_0=y-r`$ and $`d_1=R+P-r`$. For the $D$ grid indices $`q=0,g,\ldots,\lfloor P/g\rfloor g`$ put $`T_q=R+q+2g`$.

* A feasible word uses $`q=g\lfloor\max(0,P-r)/g\rfloor`$. Then $`d_1\le T_q-g`$, so every required complementary test at or above this index rejects, making its suffix guard pass. The target test with $`l=\max(0,q-g)`$ appended rows preserves feasibility on successful trials and leaves nullity below $`3g`$.
* On an infeasible word with $`d_1\ge T_q+g`$ the suffix has a guaranteed complementary hit, which blocks this guess. Otherwise $`d_0-l\lt5g`$. The expected surviving kernel size $`1+(2^{d_0}-1)2^{-l}`$ bounds the probability of nullity exceeding $`6g`$ by $`2^{1-g}`$. Adding rows preserves infeasibility. This handles even the indeterminate guard range.
* The pinned regularization adds $g$ nullity, fills the weight with enabled units, projects and appends disabled columns, discarding bad global choices before use. The bound including all errors is $`8\cdot 2^{-g}`$ per required trial. The new supplier has no further error at the guaranteed masks. The least odd number at least $`16P/g`$ independent repetitions gives failure at most $`2^{-4P}`$ per required majority. Union over all $`2^P`$ words and $`O(D)`$ required indices fixes the trials. Compute the complementary majorities and suffix ORs by dualizing their whole circuit including constants on $S_0$, so that the guards need no added NOTs. AND each guard with its target majority and OR the guesses.

There are $`O(D^2)`$ physical supplier copies. Quadratic majority tables per index, suffix gates, final combinations and the shared raw selector give
```math
 \begin{aligned}
   \text{NOTs}&\le\lceil\log_2 D\rceil,\\[0pt]
   \text{gates}&=O(D^2(S+1)+D^3+P^2)\\[0pt]
                &\le P^{11/2}2^{g+O(\sqrt\ell)}/g^2+O(P^3)
                 \le P^{13/2+o(1)}=o(P^8).
 \end{aligned}
```
This includes the price of fixing the supplier and, separately, the grid repetitions. The [simpler scalar scan](ahead.md) with affine sums also fits even at $`g=\lfloor\ell\rfloor`$, with $`P^{15/2+o(1)}`$ through (2). The direct pairwise scalar implementation fits (2) at every fixed width fraction below $`5/6`$. Its estimate alone would give $`P^{17/2+o(1)}`$ at full width.

## Fixed caps

At $`g=\lfloor\sqrt\ell\rfloor`$ both routes give $`\ell-L/2+O(1)`$ NOTs, at powers $`7/2+o(1)`$ directly and $`11/2+o(1)`$ through (2). Any slower divergence saves $`\log_2 g-O(1)`$ at the same powers. For the direct receiver take any fixed $`a\gt7/2`$ and fixed $`0\lt c\le1`$ with $`c\lt a-7/2`$. Setting $`g=\lfloor c\ell\rfloor`$ gives size $`o(P^a)`$ and $`\ell-L+O_a(1)`$ NOTs. For example $`a=29/8`$ and $`c=1/32`$ work even with the $`3g`$ scalar estimate. For the stronger estimate and $`7/2\lt a\le9/2`$ one may take
```math
              g=\lfloor (a-7/2)\ell-\ell^{2/3}\rfloor .
```
The subtracted term absorbs the $`O(\sqrt\ell)`$ overhead. This yields at most $`\ell-L-\log_2(a-7/2)+1+o(1)`$ NOTs inside the literal cap. At every fixed $`a\gt9/2`$ the full $`g=\lfloor\ell\rfloor`$ fits directly. Through (2) the endpoint holds for each fixed $`a\gt11/2`$ by the same width calculation with $`11/2`$ in place of $`7/2`$. These are all-order bounds with no new promise restriction.

Under the [original induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree assumptions](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing), keeping $`2^{32784}`$ as the alphabet size, $`2^k\ge c_0v/(a\ell+2)`$ for a constant $`c_0\gt0`$ at every fixed polynomial degree. Hence this candidate gives $`K_a(P)=\ell-L+O_a(1)`$ at every fixed $`a\gt7/2`$. The earlier reviewed endpoint at eight already excludes the unrestricted lower midpoint there. No assertion at the literal degree $`7/2`$ or class separation follows.
