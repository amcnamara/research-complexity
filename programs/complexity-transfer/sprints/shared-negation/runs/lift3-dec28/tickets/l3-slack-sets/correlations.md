# Correlations after fixing every supplied count

Use one good block and the actual placement of [the branch comparison](transfer.md#exponentially-many-choices-on-one-range). There are $`k=\Theta_C(u)`$ eligible groups within a single guessed set $T$ of size $j$. Indeed take $k$ to be the smaller of $j$ and the eligible group count, then extend by any further groups if necessary. Place all variables below among those $k$ groups. The others are constant. This is a second placement, with several varying groups.

## One fiber with simultaneous pins

At each of the $k$ groups put one bit $`a_i`$. For each pair $`i\lt j'`$ put an $m$-bit vector $`x_{ij'}`$ in group $i$ and an $m$-bit vector $`x_{j'i}`$ in group $`j'`$. Allow these bits to vary independently. Require acceptance exactly at

```math
 \sum_i a_i+\sum_{i\lt j'} x_{ij'}\cdot x_{j'i}=1\pmod2.           \qquad (18)
```

Take $`m=\lfloor c_3P/(g\ell^2 k^2)\rfloor`$ for a sufficiently small fixed $`c_3\gt0`$. This tends to infinity. Here $k$ counts chosen groups only, unrelated to the NOT count.

Here is a sparse permission representation with **fixed weights in each group**. Use four states $`(z,t)`$ of two bits and start at $`(0,0)`$. Each layer, according to one bit in one group, applies a permutation. For each bit $`a_i`$ toggle $z$ by $`a_i`$. For a product of bits $`x,y`$ from opposite ends of a pair, toggle $t$ by $x$, then $z$ by $`ty`$, then $t$ by $x$. Each product starts and ends with $`t=0`$. The final $z$ is exactly the left side of (18). For each possible bit value and each state use a separate column with ones at the input and output state in the two successive layers. Enable the four columns of the selected value only, using the corresponding group. This is a restriction to pins, including complementary pins, imposed on the **test words**, with no complement gate granted to the circuit. Parallel options may give identical columns. Repeated queries charge their own columns.

Use the sum of the initial unit and the final $`(1,0)`$ unit as target. The enabled undirected edges form four disjoint paths, since each layer is a permutation. A path connecting the target endpoints sums to the target. If they are disconnected, the sum over the initial component is even on each enabled column and odd on the target. This proves the two directions. In (3) there are eight columns with two entries each per layer, for $`O(k+mk^2)`$ columns plus entries. All group permissions can therefore be placed as requested.

Fix $`q_i`$ to four times the number of queries to the group. At the bottom of the good block one gets exactly $`m_i=c_i`$ for the fine vector throughout, and exactly the **same** coarse cap $`c+\delta(T)`$ throughout. The coarse colored branch in (14) sees the true support $T$ and satisfies (11). This fixes the entire vector of real missing counts, every live color with its count choices, both old ranks and the component rank by (4), and the exterior signs. Raw inputs and gates computed from them can still vary. For example, another tight color could compute some missing signs from its counts. Such gates receive no special exemption from a restriction on the final tests.

Each proper projection omitting at least one of the $k$ chosen groups is full for **both** signs, since the free group's bit $`a_i`$ can always change the answer. This remains true if one first pins any values of the other groups. With all products fixed, the remaining relation on the $`a_i`$ is one parity condition, so checking any number of proper projections cannot certify the final mismatch. The construction tests simultaneous correlations at the same weights and supplied data.

## A bound on tests which split the varying groups

Require each rejecting set on this fiber to be covered by rectangles sound against all the positive extensions there. For each rectangle allow **any** nontrivial bipartition of the $k$ whole varying groups, chosen separately. Sets on the sides may be arbitrary. This includes rejecting transcripts specifying such rectangles, and an intersection of tests each meeting this requirement. Count all rectangles across the rejection witnesses. The required count is at least

```math
 2^{m(k-1)-1}.
```

For a split of sizes $`r,k-r`$ fix all bits except the ends of crossing pairs. The remaining $`D=mr(k-r)`$ bits on each side have a rectangular restriction on which their binary inner product is constant. For a nonempty rectangle take linear spans of the differences from one representative on each side. Summing four inner products shows that the two spans are orthogonal. Their dimensions sum to at most $D$, so the rectangle has at most $`2^D`$ points among $`2^{2D}`$. Average over the fixed bits under the **same uniform law** for all rectangles. Each covers at most $`2^{-D}\le2^{-m(k-1)}`$ of the whole law. Exactly half is negative by a toggle bit. This proves the claim even for overlapping rejections. For balanced splits the exponent is $`\Omega(mk^2)`$.

At $`u=\Theta(\ell)`$ even the unrestricted nontrivial group split requires $`2^{\Omega_C(P/\ell^4)}`$ rectangles. For $`u=\Theta(\sqrt\ell)`$ the bound is $`2^{\Omega_C(P/\ell^3)}`$. Thus polynomial-size covers fail at every fixed degree, including after $`2^{O_C(u)}`$ alternatives. This excludes a type of decomposition. A shared AND/OR circuit need not have a small rejecting cover of this form. On these very pins the two alternatives for each bit make ordinary two-rail evaluation of (18) easy. No monotone lower bound on a full short band follows from the fixed layer.

[PRIOR's comparison](../l3-unsound-joins/failures.md#arbitrary-interleaving) at `3d302787100ce7148174f2ae22fbd0f1cb88bb09` permits arbitrary interleaving of balanced raw partitions on its own distribution. Our cuts keep the actual varying groups whole, may isolate a single group and operate after fixing a true live vector, all group weights and the smaller residual. Neither the cut family nor the inputs should be exchanged across these statements.

## How sparsely may the branches reject?

There is a separate use of [the active-set bound](masks.md#positive-disqualification) that does not assume rectangularity. In the direct (6) consider the **actual outputs** $`Q_{\lambda,T}`$ after substituting the count wires. Mark $T$ as disqualified when its output accepts. At fixed record these disqualifications persist on increasing words. If true-set rejection is required for every live color, the remaining guesses at negatives include the exact set. Thus (9) applies directly with $B$ the maximum number of **rejecting** guesses per negative and live color, even if there is no separate selector or explicit list. In particular requiring only polynomially many in $u$ forces $`\ell-O(1)`$ NOTs. At both targeted upper widths and the corresponding savings, some negative and live color must have exponentially many rejecting guesses in $u$. The superset variant has the weaker bound stated after (9). Formula (14) needs truth only on a selected subset of coarse colors and supports. One cannot impose this every-color conclusion on (14) by assumption.
