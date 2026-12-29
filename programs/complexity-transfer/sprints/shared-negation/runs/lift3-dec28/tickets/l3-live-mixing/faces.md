# Shrinking to intervals with a fixed true prefix

The [linear single-cone bound](live.md) uses one actual edge for the setting and a donor cube for counting. Here we examine the different requirement of restricting the inputs for counting to an interval on which the entire earlier prefix is actually constant.

## A large face inside the binary restoration cube

Take $`m=\Theta_a(P/\ell)`$ task switches as in [the order argument](pivots.md#how-to-obtain-actual-changes). For **one** donor choice we can require that in every face obtained by setting any subset of the switches to top, there are at least half as many different word increases on a restoration chain as there are remaining switches. In fact this holds on every such order.

Draw as before. Fix a descending sequence of $s$ distinct tasks, starting with all tasks at top and exposing their donors one at a time. Whatever previous choices were revealed, the bin at the current point is fixed **before** the next draw. The same positive comparison misses a bin change with conditional probability below $`P^{-4}`$. Thus any specified $j$ failures along this sequence have joint probability at most $`P^{-4j}`$, by successive conditioning. There are at most $`m^s`$ sequences and $`2^s`$ possible sets of failures. The probability of some sequence having at least half failures is bounded by
```math
                       \sum_{s=1}^m (2m/P^2)^s=o(1).
                       \qquad (8)
```
The use of all descending sequences allows later choices of faces depending on the implementation and donors. In the [two-test construction](live.md#the-same-settings-on-a-donor-cube-with-good-orders) this estimate is conditional on any fixed common secondary donor, so the extra property can be imposed in the same selection. Keep the good-order and good-center bounds there too. Changes of vector persist under all reorderings. The bin guarantee itself refers to the original order.

For an arbitrary allowed NOT order, consider the following procedure on the private binary cube. Start at the first digit. On the current face earlier inputs are actually constant. Clamp their outputs and propagate constants, contract identities and delete dead paths for this digit alone. If the root is constant move on. Otherwise there is a genuine first difference between two comparable points of this face, even on an edge by following a restoration chain. Let $`b_j`$ be the remaining original mixed gates in this cone. Set all its remaining source tasks to top, affecting at most $`b_j+1`$ tasks by [the connected-cone bound](pivots.md#direct-consequence-on-the-very-restoration-cube). This freezes the digit on the resulting face. For constant roots put $`b_j=0`$ without fixing any task.

After $u$ digits the remaining face has dimension at least $`m-u-\sum_{j=1}^u b_j`$. It has a common prefix of length $u$ and therefore at most $`2^{k-u}`$ words. By (8),
```math
                     m\le u+\sum_{j=1}^u b_j+2^{k-u+1}.
                     \qquad (9)
```
The sum is over these particular steps, with possible reuse. It is used to bound a **maximum**, never a physical union. With $`u=k-\lfloor\log_2 m\rfloor+3`$ for large $P$, we have $`1\le u\le k`$ since $`2^k\ge m+1`$. Equation (9) forces a live single cone with
```math
            b_j=\Omega_a\left(\frac{m}{1+k-\log_2 m}\right)
            \qquad(k=O(\ell)).
            \qquad (10)
```
It can be taken while at least $m/2$ tasks are still free, by stopping the procedure at the first smaller dimension, which must occur by step $u$. In particular the bound is $`\Omega_a(P/\ell)`$ at $`k=\ell-L+O_a(1)`$ and $`\Omega_a(P/(\ell(1+L)))`$ throughout $`k\le\lceil\ell\rceil`$. This is a subcube of the original binary private cube, whose entire prefix agrees before the rising input. The whole raw interval between those extreme settings has that same prefix, by monotonicity of the prefix word. At the clamp, both endpoints are unchanged by allowing the raw ports between them to vary independently. Thus the nonconstant wires and the count survive on this actual raw interval as well. The particular edge here need not lie on one of the orders that are strict at **every** step.

Conversely if every such cone has at most $B$ mixed gates then (9) with $`u=\lfloor m/(2(B+1))\rfloor`$ gives
```math
           k\ge\log_2 m+\lfloor m/(2(B+1))\rfloor-2 .
           \qquad (11)
```
Indeed $`u\ge k`$ is impossible for large $m$ by (9) at $k$. Thus $B=o(m)$ on these restricted faces would force an unbounded lower gain. It would suffice to have $`B+1\le m/L`$ for the midpoint and $`B+1\le m/(2L)`$ for the endpoint. The hypotheses concern the smaller faces. On the entire cube the direct bound in [the pivot argument](pivots.md) is already linear in $m$ throughout this NOT range.

## What a full decision can keep small

There is a full redesign for which in every legal gate order **on every comparable interval of the installation with constant earlier prefix**, the next digit has only $o(P)$ varying raw source ports in its cut cone. This is a limit on lower bounds by sources after shrinking. A large internal circuit can still be fed by few sources.

Use the [reviewed weight decision](https://github.com/amcnamara/research-complexity/blob/b91f575a9a92cafe56fc8489b8dded7c359bb4f5/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-middle/review.md#a-single-selector) at width $`g=\lfloor\ell/128\rfloor`$ on all raw ports. Its target leaf is $`\lfloor |x|/g\rfloor`$. We modify the computation of that leaf, preserving its value everywhere. The following design works for the product above, more generally for any fixed disjoint grouping of the variable raw ports into $`O(P/\ell)`$ tasks of size $`O(\ell)`$, with any other ports pinned in the installation. Outside that installation the latter ports remain unrestricted and must be counted too.

Let $r$ be a slowly increasing integer with $`r^2\log_2 r=o(L)`$, for example $`r=\lfloor L^{1/3}\rfloor`$. Partition the tasks as evenly as possible into $`s=r^2`$ groups. The first part of the selector works within groups. Put $`h=\lceil\ell/r\rceil`$. For each task's raw count $`a_i`$, compute the unary thresholds at multiples of $h$ and retain the flags of the quotient $`\lfloor a_i/h\rfloor`$. Also compute all raw unary counts inside each task. No binary operation inside such a task mixes colors. In each group $j$, sum the quotients to give
```math
                  T_j=\sum_{i\text{ in }j}\lfloor a_i/h\rfloor .
```
These are ordinary counts of at most $`O(P/(\ell r))`$ Boolean flags per group. Compute all thresholds by a Boolean comparator sorting network, replacing each comparison by one AND and one OR. The [Ajtai–Komlós–Szemerédi size theorem](https://doi.org/10.1145/800061.808726), also [the depth form](https://doi.org/10.1007/BF02579338), gives $O(P/r)$ binary operations per group since the total cost on $v$ wires is $`O(v\log_2(2v))`$.

Partition possible values of $`T_j`$ into at most $r$ consecutive bins of equal width $`H_j`$ except for the last bin, using $`H_j=\lceil(V_j+1)/r\rceil`$ for $`V_j`$ the number of quotient flags. Use binary search with one NOT per level to select its bin. Each level ORs the gated upper-half tests under the previous unique node flags, then uses the digit and its complement to split those flags. These are all the early NOTs. Any of their input cones has $O(P/r)$ physical mixed gates even on the whole private cube and uses only its own group's $O(P/s)$ raw sources.

Use the selected indices to compute the **exact** raw sum as follows. With group raw count $`A_j=\sum_{i\text{ in }j}a_i`$ and $`m_j`$ tasks in that group, the selected index $b$ certifies
```math
                h bH_j\le A_j\lt h bH_j+h(H_j+m_j).
                \qquad (12)
```
For the lower part, use $`h H_j`$ copies per unit in the unary index computed by suffix ORs on the selected leaves. Compute the group raw count thresholds by a triangular positive table. For each $`1\le u\le h(H_j+m_j)`$, OR over the possible $b$ its leaf AND the threshold $`[A_j\ge h bH_j+u]`$, putting zero beyond the group length. This gives the remaining units in unary, by (12). It avoids taking any task remainder with a negative sign. Sum both parts over all groups and include **every** ungrouped raw port separately. The unary list has length $O(P)$, since $`\sum_j V_j\le P/h`$, $`\sum_j m_j=O(P/\ell)`$ and $s r h=o(P)$. The leaf-controlled thresholds add at most $`O(P^2)`$ gates. So do all local and final triangular count tables together. The selected flags determine how many whole units and which raw thresholds are used, with no optional output to be reported.

Now select the ordinary target leaf of the confirmed full decision by the usual $`k_0=\lceil\log_2(1+\lfloor P/g\rfloor)\rceil`$ NOTs and use the unchanged downstream wiring. Every input has the same selected leaf as in the original construction. Put all the early NOTs before these last ones in the actual order. There are at most
```math
                 k_0+s\lceil\log_2 r\rceil
                      =\ell-L+o(L)
                      \le\lceil\ell\rceil
```
NOTs for large $P$, and the size is still $`o(P^8)`$. Exact zero error holds on both full closures. The additional work costs $`O(P^2)`$ at any other fixed degree for which the underlying selector has the corresponding slack. Input complements, including in binary search, use the stated NOTs only.

In a comparable interval with constant prefix before any late NOT, each group has the same bin $b$ at both endpoints. Hence the total raw increase in the installation, with ungrouped pins fixed, is at most
```math
             h\sum_j (H_j+m_j)
               \le h\left(P/(hr)+2s+\sum_j m_j\right)
               =O(P/r).
               \qquad (13)
```
Only this many ports vary. For an early digit the stronger support bound within its own group was already proved. These conclusions hold on every product face with common earlier prefix, including after expanding a comparable pair to the full raw interval. All raw points between such endpoints have the same earlier prefix by monotonicity of that prefix as an ordered word. In the given implementation every early NOT is an ancestor of the first late digit. In a nontrivial group its complemented bit is used on the path to leaf zero, used in the first remaining unit of (12). That unit enters the first late count comparison. For this last comparison one can explicitly compute the midpoint threshold by the positive unary recurrence on the whole list, retaining its dependence on each entry. There are enough list entries since it represents weight $P$ on the all-ones input. Omit groups with constant bin. The same node-flag dependencies put each successive late digit after the first one. This verifies the assertion for any allowed reordering, including interleaving the group searches.

In particular (13) precludes proving the linear count on a single such restricted face by demanding linearly many distinct varying source ports there. It also excludes such a conclusion on any subcube obtained by shrinking to one individual restoration step. For a single raw edge or one whole private task step only one color even varies. The example does **not** show a sublinear count of the internal mixed gates on all larger constant-prefix faces. On the full cube the [live lower bound](live.md) applies to the redesign itself.

This loss of sources can be achieved for any diverging additional NOT allowance $J=o(L)$ by letting $`r\to\infty`$ with $`r^2\lceil\log_2 r\rceil\le J`$. It does not claim the loss at bounded excess above the endpoint. The [ordinary weight decision](https://github.com/amcnamara/research-complexity/blob/b91f575a9a92cafe56fc8489b8dded7c359bb4f5/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-middle/review.md) already escapes any universal claim forcing more than $`O(P/\ell)`$ hard intervals, since its **entire** word range has this order at linear width. The comparisons and limitations are different.
