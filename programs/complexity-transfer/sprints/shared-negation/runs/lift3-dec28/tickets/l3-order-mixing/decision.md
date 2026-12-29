# Test on the full weight decision

## The original selector

Use the [confirmed four prices](https://github.com/amcnamara/research-complexity/blob/b91f575a9a92cafe56fc8489b8dded7c359bb4f5/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-middle/review.md) on the seven files of the [historical construction](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/transfer.md) at `adc74c64a55af2b82e0eced3c945867b1d66b938`. The review covers [joint repetitions](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/packing.md#one-amplification-after-composition). No later `Rows.lean` suffix is needed here.

Keep $D$ for the **hard interval packing**, and use $`H_g=1+\lfloor P/g\rfloor`$ for the number of real leaves in that construction. With the indicated [single selector](https://github.com/amcnamara/research-complexity/blob/b91f575a9a92cafe56fc8489b8dded7c359bb4f5/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-middle/review.md#a-single-selector) the actual word on every raw input $x$ is
```math
        p(x)=\lfloor |x|/g\rfloor,\qquad k=\lceil\log_2 H_g\rceil .
        \qquad (21)
```
In a binary tree padded on the right, at each level OR the upper-half count thresholds conjoined with their parent flags. The level's unique live flag makes this the correct digit. The one NOT at the level supplies the opposite sign for routing the next flags. Dualization of the other positive work costs no NOT. With $`E(P)=2^{37g+O(\sqrt\ell)}`$ the two confirmed full prices are
```math
            P^7 E(P)/g^2+O(P^3),\qquad
            P^5 E(P)/g^2+O(P^3)
            \quad(16\le g\le\ell).
```
For $`g=\lfloor\ell/128\rfloor`$ both are $`o(P^8)`$. At **every fixed** $`a\gt5`$ the second is $`o(P^a)`$ for $`g=\lfloor c\ell\rfloor`$ with $`0\lt c\le1`$ and $`37c\lt a-5`$. Take such a linear width below. This leaves room for any $`O(P^3)`$ selector substitutions made here.

On the full original residual the [bin bound](orders.md#one-cube-before-the-orders) gives $`D\ge m`$ with the three premises. Also $`D\le 2^k-1=O_a(m)`$ on (21), indeed $`D\le H_g-1`$ since for $`l\ge H_g-1`$ the tails are empty on the positive side or separable by the last singleton test. Each hard interval must therefore contain a different integer in $`[1,H_g-1]`$ in a disjoint packing. Thus this decision has $`D=\Theta_a(P/\ell)`$ even on the **unrestricted** disagreement. There is no smaller unbounded lower gain there. This is also why an unconditional prediction of a small enough description cost in [equation (5)](orders.md#a-direct-tradeoff-with-the-actual-hard-intervals) must fail.

The selector already pays for many **physical** gates. In the original implementation with all the raw upper-half thresholds supplied positively before selection, use a common name description for that subcircuit. Every real boundary $`r=g,2g,\ldots,\lfloor P/g\rfloor g`$ is used at a node with a live parent for some input. On the [first placement](placement.md) each private task has at least $g$ absent permissions for every coherent donor, since the number of sockets is a sufficiently large multiple of $`\ell`$. Thus on **every** order the index strictly increases with each restoration. Its two endpoints are fixed, and the $m$ threshold names at the newly attained indices give the order. Writing $`b_+`$ for the physical mixed gates in this positive supply to the NOT cones gives
```math
       m!\le \binom{H_g-2}{m-1}2^{b_+},\qquad
       b_+\ge m\log_2 m-O_a(m).
       \qquad (22)
```
This only needs the size of the raw increments, without any hardness assumption on the private comparisons.

The more specific **entry count** $`b_0`$ in [equation (9)](physical.md#what-to-count) can be of exact order $P$. In a redesign of the quadratic raw count table, first pair every physical occurrence of a left listed permission with its corresponding right occurrence. This is possible since each appears twice, and the two occurrences can be paired separately. Replace the pair by its AND and OR. This preserves the sum even on inputs violating all copy agreements. Run the quadratic count on these outputs and the untouched bits, leaving everything downstream unchanged. The extra price is $O(P)$, with no extra NOT. For the retained source set of (9), a pair has either both colors or neither. No pure retained wire reaches a later gate without passing such a mixed operation. So $`b_0=O(P)`$ in this one implementation, matching (8)–(13) for that charge. This gives no linear upper bound on **all** the mixed gates.

## A full decision with opposite choices at one shared gate

We now strengthen [the producer example](skew.md#one-paid-gate-can-make-many-unrelated-choices). There is a redesign of (21) at the **same** NOT count and within the stated caps with the following property, on the [second placement](folding.md). A positive fraction of all orders are good and need many independent choices in the sense below. Even given the entire sequence of weight increments, a description of the vector of selected children at **one physical gate** needs $`\Omega_a(m)`$ bits in the worst case. In fact any $o(m)$-bit description fails on a fraction bounded away from zero. All choices tested are at the actual first differences in [equation (1)](orders.md#attained-words-and-branching-positions). The designated gate itself produces an actual NOT input.

### The fixed task data

Use the primary laws with the listed permissions absent, and the coherent secondary rows of [the selection argument](folding.md#pick-the-primary-donors). On their support the number of enabled raw ports of each task at the donor is **fixed before picking donors**. Each primary socket uses one enabled tuple, with no extra listed copy enabled. Each secondary socket also uses one, and these permissions have no copies. Let $`n_i`$ be the number of raw variable ports of task $i$, counting actual copies, and $`e_i`$ this fixed enabled number. At top all $`n_i`$ are one. The increments
```math
                \Delta_i=n_i-e_i=\Theta_a(\ell)
```
are at least $g$ by the primary size, including for designated tasks. The other raw inputs have fixed weight. These statements apply to the experiment only. The redesigned circuit must still work on **all** raw inputs.

Choose a group $G$ of $`\Omega_a(m)`$ tasks and an integer $d$ with $`d\le\Delta_i\lt 2d`$ throughout $G$. Use a most populated dyadic range, since the ratio of the extreme increments is bounded. Within each exact increment class of $G$, mark a fixed half of its tasks red, rounding down. The other tasks of the whole product are unmarked. These choices use no information about the restoration order.

### Split a threshold into two positive tests

For positive certificate size $r$ consider witnesses consisting of exactly $r$ enabled raw ports on the **entire** input. Color each witness by the parity of the number of red tasks for which it takes more than $`e_i`$ ports in that task. Let $`A_r,B_r`$ ask for a witness of even, respectively odd, color. They compute
```math
                  [|x|\ge r]= A_r(x)\lor B_r(x).
                  \qquad (23)
```
They are positive. For the other direction take exactly $P-r+1$ **zero** ports, coloring by parity of the number of red tasks contributing at least one of those ports. Dualize each of the two existence tests on zero-port masks, exchanging AND with OR and constants, and use the ordinary raw input. Calling these functions $`C_r,D_r`$ gives
```math
                  [|x|\ge r]= C_r(x)\land D_r(x).
                  \qquad (24)
```
Use $`1\le r\le P`$ and implement larger thresholds as constants.

Both splits can be implemented for **all** sizes together in $`O(P^2)`$ binary gates. At a task compute every unary count threshold by a triangular table. At size $j$, enter this bit in the appropriate color and put zero in the other. Include the empty selection and treat ports outside the tasks as an unmarked block. At each merge, OR over pairs of sizes adding to the desired size and pairs of colors adding to the desired parity, ANDing the two entries for every such choice. This tests existence, so collisions cause no problem. A merge of nonempty block sizes $v,w$ consumes $O(vw)$ gates over both colors and all sizes. The sum of these products is at most $`\binom P2`$, counting pairs at their first common merge. The same table on formal zero indicators, then dualized **throughout**, pays for (24). All arguments are Boolean identities on the raw cube. In particular no external parity bits or actual zero indicators are supplied.

### Which child is forced

Consider a restoration of a task of $G$ taking raw weight from $u$ to $`u+\Delta_i`$. Take the threshold $r$ at its actual first differing digit. The previous digits agree, so the same unique parent is live on both endpoints under the common prefix clamp, and
```math
                         u\lt r\le u+\Delta_i.
```
At least one of the following conditions must hold. Their two surpluses add to $`\Delta_i-1\lt 2d`$.

* If $`u+\Delta_i-r\lt d`$, use (23). At the new endpoint each witness of size $r$ omits fewer than $d$ ones. Every restored red task contributes more than $`e_j`$ of its ports, since $`\Delta_j\ge d`$. No unrestored red task can do so. Exactly one child is true there, named by the parity of restored red tasks **after** this step. Both were false at the old endpoint.
* If $`r-1-u\lt d`$, use (24). At the old endpoint each zero witness omits fewer than $d$ zeros. It takes a zero from every unrestored red task and none from any restored red task. Exactly one of the two dualized children is false there, named by the parity of unrestored red tasks **before** this step. Both are true at the new endpoint.

Assign a step satisfying both tests to the first. These assignments are for analysis. The circuit will use **one fixed direction at one fixed depth**, determined next.

### Fix the gate once

Call the sequence of increments in a permutation its sequence of sizes. It specifies all raw weights, attained words, first differences, membership of each step in $G$ and applicable directions. Different first differences are at distinct tree nodes. With $`2^k=O_a(m)`$, some fixed number of last levels contains all but at most $`|G|/2`$ of the selected nodes on **every** order. Indeed there are at most $`2^{k-s}-1`$ earlier nodes for the last $s$ levels. Group the steps of $G$ in these last levels by their depth and assigned direction. By averaging over a uniform order, some one depth and direction has expected group size $`\Omega_a(m)`$. Since the maximum is $m$, for some fixed $`\gamma\gt0`$ a fraction at least $`\gamma`$ of the orders have at least $`\gamma m`$ members in that group. Both choices can be made from the known increments alone. Call such sequences of sizes frequent here.

At that depth replace the digit computation as follows. For (23), OR the even entries gated by their respective parent flags, and separately OR the corresponding odd entries. Use one physical OR of the two results as the digit. For (24) do the same with the two dual entries and take one AND of the results. The unique parent rule and (23)–(24) preserve the exact digit on every raw input. At a chosen transition, clamping to the earlier actual prefix preserves the old and new flag values, so the indicated child at this one final gate is **uniquely** forced. Under the clamp the other child cannot have the transition's name. The two aggregations have mixed raw cones, as can also be seen by retaining all terms of the size tables before simplification. Each aggregation and their join are physically shared. The new digit, leaf flags, actual words and full decision values agree everywhere with the old ones. Extra positive cost is $`O(P^2)`$.

### Number of genuinely different choices

Condition a uniform random permutation on any one frequent sequence of sizes. Within an exact increment class the task identities are uniformly permuted. Thus the red indicators on the positions of $G$ are uniform over binary words with prescribed central weight in each class, independently across classes. If the class sizes are $`v_1,\ldots,v_b`$, there are
```math
          \prod_{j=1}^b\binom{v_j}{\lfloor v_j/2\rfloor}
            \ \ge\ \frac{2^{|G|}}{(m+1)^b},
                  \qquad b=O_a(\ell)
```
such words. Each has the same number of completions by task names.

On the selected steps the forced choices specify prefix parities of these red indicators in their order within $G$. In the second direction subtract the known total parity to convert a suffix to a prefix. They have distinct prefix lengths, at most one of which is zero. Fixing $s'$ nonempty such parities allows at most $`2^{|G|-s'}`$ binary words even before imposing class weights. The last indicator of each new prefix is forced by the others. Consequently for each frequent sequence the conditional probability of **any prescribed vector** is at most
```math
                    (m+1)^b\,2^{1-\gamma m}
                       =2^{-\Omega_a(m)} .
                    \qquad (25)
```
This also bounds any vector completing those choices with data at other settings. The complete sequence of sizes, stronger side information than the attained words, may be given for free. A list of $`2^{o(m)}`$ vectors for each sequence still covers only an exponentially small fraction of these orders.

Finally fix donors by [the joint selection](folding.md#make-absence-positively-testable) applied to this very circuit. No data used to build it depended on their identities. The exceptional fraction $`2mP^{-4}`$ of bad orders is negligible against $`\gamma`$. Thus any such lists fail on a positive fraction of **good** orders. In particular there is a fixed sequence with exponentially many vectors on good orders with **identical** attained words. This witnesses the failure of an independent constant-bit allowance for a gate's entire vector even on the full decision. It does not require that much extra information after sending other gates' choices. The positive tables themselves may convey those choices. The approach to the [physical lower bound](physical.md) avoids adding choice-vector costs across the gates.
