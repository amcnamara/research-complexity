# Choosing tasks after seeing a scalar ordering

**Candidate transfer for reuse.** The scalar can have unbounded variation, large discontinuities, unrelated real coefficients on all ports and ties on the successes. A middle third of the tasks suffices for a common dense set of leading words if the scalar approximately orders the actual labels and its maximum changes per task are stable within a constant factor. This includes the case where only positive inputs have this description. No condition on the final bypasses or on negative labels is used to select tasks.

## Experiment

Keep the [fixed comparison](../../../../SPRINT.md#one-fixed-comparison) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Fix the labelled four-regular Lift2 ordered split host, link trees, matching, requests and first-core singleton charge before any decision. Write $P=16v$, $\ell=\log_2 P$ and $L=\log_2\ell$. Require acceptance above every coherent binary edge-address row and rejection below every common two-entry edge-table column, with zero error. Charge physical binary AND, OR and unary NOT gates once, including input complements and all shared gates. Inputs, constants, wires, fan-out and depth are free. Work with deterministic nonuniform circuits.

Fix a full circuit at literal size at most $P^8$, one legal order of its $k$ physical NOTs, and $p$ the integer of their actual inputs in order, first most significant. Take $M=2^k$ and assume $k\le\ell-L+O(1)$. All comparisons of labels in the argument use this same circuit and order.

Use the [common core installation](../../reports/2026-12-29-003129-core.md#a-common-path-to-many-unit-trees) at `570dc500ef509dfb9874f879449eeaba8e9ff428` with [direct tasks](../l3-product/product.md) at `86682b0a0c758623998ecc4f32f4378a58c4789a`. The [hour-seven argument](../../reports/2026-12-29-063129-hour-seven.md#lower-direction-with-the-original-alphabet) at `c68d8b7635d8257066d6dc50971722673a08d8cd` uses induced packing, fixed-alphabet Index lifting at $2^{32784}$ and connected rational Tseitin degree. For large enough fixed $H$ this supplies $m=\Theta(P/\ell)$ disjoint tasks of order $\lceil H\ell\rceil$ each of positive cost greater than $P^8$. Only constants and uncomplemented wires are used. All-success and one-failure trials are in the original residual $X=U\cap Z,Y=V\cap Z$ respectively, with [the original regional disagreement](../l3-review-projections/review.md) $Z$. All tasks have successful top. Freezing arbitrary successful settings on unused tasks is allowed. The proof below works for any such joint installation, including repeated positive wires per task.

Start at top, move a fresh task to a successful setting minimizing $p$ and leave it fixed. Call the minimum $l$ and the maximum over failures $r$. Then $l\lt r$ by the [positive guard](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md#a-guard-for-all-later-branches) at $l$. The clamped decision and one fold per NOT would otherwise solve the fresh task within the same budget. The first differing NOT input increases on increasing raw words, so $r$ is at most the preceding label. Every step strictly decreases $p$ and $(l,r]$ is hard. Indeed a positive separator for $X_{p\ge l}$ versus $Y_{p\le r}$ would solve that task by restriction. Consecutive intervals are disjoint. The increasing chains used below read these points in reverse.

## A sufficient condition on just successes

Let $z$ be a real score on all-success inputs. For some integer $B\ge0$ require

```math
                    z(x)\le z(y)\ \Longrightarrow\ p(x)\le p(y)+B.        \qquad (1)
```

Use task descriptions of the inputs if needed, even before the wire map. For fixed other successes, let a task's capacity be the largest decrease in $z$ when changing this task from top to any success. Suppose that throughout these contexts the capacity of task $i$ lies in $[d_i/A,d_i]$ for fixed $A\ge1$ and nonnegative $d_i$. A move may decrease the score much less. The score is an analytical comparison, with no wire into the circuit.

For an additive score $z=\sum_i z_i$ on tasks this holds with $A=1$, even with arbitrary weights, task functions and extra fixed scores. One may also sum arbitrary functions of disjoint groups, using one fresh task per group and fixing the others. Bounded positive multiplicative distortion of all maximum changes is allowed. No spacing, finite precision, exact description of a NOT producer, or bound on a label jump is assumed.

## Fit light tasks inside a heavy change

Sort $d_i$ in increasing order and set $n=\lfloor m/3\rfloor$. We treat parameters with $B+M/n\lt n$. If $d_n=0$, a minimizing chain on the first $n$ tasks would never decrease $z$. By (1) its label loss could be at most $B$, impossible. Write $d=d_n$ and $D=d_{m-n+1}$. Take

```math
                   q=\min(n,\lfloor D/(Ad)\rfloor).
```

Run any minimizing sequence on the last $n$ tasks, keeping all others at top. Before each step consider a **separate comparison** from its current starting point with $q$ fresh light tasks among the first $n$. Their total score loss is at most $qd$ and their label loss at least $q$. A maximum-score-decrease setting of the single heavy task can lose at least $D/A\ge qd$. Its label is at most that at the light endpoint plus $B$. The actual heavy minimizer therefore loses at least $q-B$ in label. This comparison uses two endpoints from the same all-success product. It never appends the light moves to the actual heavy experiment.

Summing gives $n(q-B)\le M-1$. In particular $q\lt n$ and

```math
                    D/d\lt A(1+B+M/n).                                   \qquad (2)
```

Now **fix every task outside positions $n+1,\ldots,2n$ at top**. The choice is final, before any restoration order on this subinstallation.

## Common bins for all orders and all ties

Let $a=\lceil AD/d\rceil$, $h=(B+2)a$ and $J=h+2B+1$. On any minimizing chain, in any $B+2$ consecutive downward moves the score decreases by at least $d/A$. For the first move compare with an alternative success attaining its capacity. The actual minimizer has no larger label. After another $B+1$ moves the label is lower than the alternative by more than $B$, hence by (1) the score is strictly lower. Thus every $h$-move segment decreases $z$ by at least $D$. Any single move decreases it by at most $D$.

Choose one reference execution whose **terminal** label is largest among all orders and all ties. All start at the same label. Divide the integers into aligned bins of width $W=2^b$ by keeping the first $k-b$ digits. A bin containing at least $J$ reference points is visited by **every** execution.

To see this, discard $B$ points at both ends within the bin, leaving two reference points $x,y$ separated by exactly $h$ moves in descending order. If another execution skips the bin, it makes a single jump from above it to below it by the terminal choice. Write $s,t$ for that jump. Strict integral label descent gives $p(s)\gt p(x)+B$ and $p(y)\gt p(t)+B$. By (1),

```math
              z(s)\gt z(x)\ge z(y)+D\gt z(t)+D.
```

This contradicts the single-move bound. All minimizing choices in this argument are unrestricted, including adversarial choices made after seeing the installation and permutation.

Take $W$ the least power of two at least $2MJ/n$. When $W\le M$, fewer than or equal to $n/2$ reference points are in bins of fewer than $J$ points. At most $W$ points occupy any bin. The common leading words therefore have density at least $n/(2M)$ in their cube. At the endpoint this is bounded below by a positive constant.

Apply [the single-family erasure bound](../l3-common-contacts/orders.md#a-common-ordered-subset) at `cf09cf0062460998e1ae02fb4aa0d9200586b08d` to this **one common set**. Delete $O(M/n)$ leading positions and all $b$ suffix positions. Every ordered pair of remaining gates has a witness in every execution. Use the same two bin labels on each chain. The later bit drops and the specified earlier bit is its only earlier gain. The discarded suffix follows that bit, so these are witnesses on the original full list. The positive paths and essential dependence of those producers follow in the original DAG. The [stable strengthening](../l3-common-contacts/orders.md#robust-witnesses-simultaneous-in-gate-order) on the common set even gives $\Omega(M/W)$ disjoint comparisons per surviving pair at constant density.

## Scale

For fixed endpoint constant, (2) gives $J=O(A^2(1+B)^2)$. Thus at most $2\log_2 A+2\log_2(1+B)+O(1)$ exceptional gates suffice while keeping one third of the original tasks up to rounding. If $W\gt M$ the trivial $k$ deletions obey the same bound. If $B+M/n\ge n$ this also follows directly at the endpoint. In particular bounded $A,B$ suffice for bounded exceptions. This is a transfer to one installation after seeing the circuit. It also gives a necessary failure of every bounded-distortion description (1) on a large available product for any proposed counterexample against **all** installations.

For the additive case a scalar need only order $p$ approximately. For example an arbitrary nondecreasing recoding of one positive weighted sum satisfies (1) at $B=0$ regardless of its jumps. A decision whose word differs from such a recoding by at most $E$ has $B=2E$. This differs from controlling the absolute distance to a specific raw rank in [the preceding result](../l3-common-contacts/limits.md). Large increments of the recoding itself cost nothing in (1). These conclusions concern the observed order. They give no extra unconditional NOT count.

## Checks

[Middle.lean](Middle.lean) checks the light versus heavy comparison, progress relative to an alternative, the two margins, jump contradiction and counting inequality. The last arithmetic bound on score differences is specialized there to natural numbers. [middle.py](middle.py) checks 200 heavy moves, 24,500 minimizing executions with ties, 258,170 forced bin visits and 12,996 order comparisons in finite score models. The hard tasks, scale, extraction and circuit implications are hand arguments.
