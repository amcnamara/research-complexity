# Which settings need choice bits?

Use the [same cube, gate identities, conventions and good orders](orders.md). This part only uses the restoration experiment. It applies even without the additional permission tests.

## Delete arbitrarily many one-sided comparisons from the price

Fix the requests of [equation (1) or (2)](orders.md#attained-words-and-branching-positions). A signal in the requested positive computations may be replaced by its **name** on the chain as soon as this name is known to the decoder. A constant or pure signal is always available. Additional names can be supplied by a common description of at most $A$ bits, for example the child choices in a positive subcircuit independent of the clamps. The decoder must know which signals this supplies. Make these replacements at all occurrences.

A remaining operation is **branching** if neither child is already supplied. Count by physical gate and restriction as in the order argument. Let $Q$ bound the number of distinct branching operations so counted. Status must be the same for equal restrictions at the same gate, or one can simply charge a restriction once if any of its occurrences branches.

At each such operation send one bit choosing the child with the parent name, breaking ties consistently. Even a parent with an AND in one child and an OR in the other always inherits one entire child signal **on the chain**, by nesting of the step functions. Replace the parent by this child in all those occurrences. Afterward each requested root is a nested expression of supplied names. Indeed whenever two unsupplied children occur one simply takes the recorded edge. Otherwise there is at most one unsupplied child to follow, appending the supplied child with the gate operation. A final known name can be written as that name AND one. A shared suffix can be traversed several times for decoding.

Apply [the two-set reconstruction](orders.md#two-sets-suffice-for-a-list-of-choices) to the resulting $m$ lists. The lists need only agree with their roots on the restoration order being encoded. For each fixed record they are specified without already knowing that order. This proves
```math
       \delta\,m!\le
       \min\left\{\binom{w_m-w_0-1}{m-1},\binom{R}{m}\right\}
       \binom{2m}{m}\,2^{A+Q}.
       \qquad (18)
```
Use common worst-case bounds over the permitted requests. Adaptive descriptions can substitute their maximum total depth with a fixed decoding tree for the requests. The argument counts no choices for one-sided operations, **even if the same gate chooses opposite children at different settings**. For example, if every operation outside a supplied subcircuit is one-sided, all the paths above it together cost only the two sets, regardless of their lengths or their control sets. If a common positive subcircuit alone is supplied, $A$ is at most its physical mixed size.

At $`k\le\lceil\ell\rceil`$, (18) forces
```math
                 A+Q\ge m(\log_2 m-L-O_a(1)).
                 \qquad (19)
```
Thus even allowing unrestricted one-sided repetition, a bound $`A+Q\le c b`$ for a fixed $c$ gives a physical lower bound $`\Omega_a(P)`$ on **any** product meeting the price and sign assumptions. Boundedly many restrictions at the branching gates outside a shared positive computation suffice. The exact cost can be smaller. If the ordered pairs of child signals of a branching gate are identical up to swapping as functions on the donor cube in several restrictions, reuse a single bit across them, with a known swap. This uses only the circuit and the requests to identify the classes. Equality of the **parent** signals alone does not specify that bit.

There is a separate compression in a bottom-up computation of all names for (1), (2) or (5). Record only comparisons of unequal nonconstant names whose order is still unknown. All uses of the same unordered pair, even at different physical gates, then share the answer. The decoder can close comparisons transitively before asking the next one. This procedure requires the child names to be recovered first. One cannot automatically use it at the branching positions in (18) after omitting the choice bits on their children.

For a direct bin tradeoff use (18) on the **folded** bin comparisons in [equation (5)](orders.md#a-direct-tradeoff-with-the-actual-hard-intervals), replacing its exponent $`C_{\rm bin}`$ by the corresponding $A+Q$ and retaining its one factor $`\binom{2m}{m}`$. This includes branching at the added folds. Alternatively send the trigger digit in each fold using at most $`k^m`$ records. The designated producers then change on the required steps. Apply (18)'s list reconstruction just to them. This works with $`A+Q+m\log_2 k`$ in the exponent, without pricing branchings at the fold. At logarithmically many NOTs even that extra term is $`o(m\log m)`$.

## One paid gate can make many unrelated choices

The [two-setting example](https://github.com/amcnamara/research-complexity/blob/bebf12892817f067257e45f041841657aaf0d03c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-scalar-decoder/price.md#scope-for-a-growing-saving) already gives opposite child choices. Here both children themselves mix tasks and all choices vary independently with the attained set fixed.

Let $`t\ge1`$, $`q=2^t`$, and use $m=3q-1$ independent restoration bits. They are clock bits $`a_1,\ldots,a_{q-1}`$ and pairs $`b_r,c_r`$ for $`0\le r\lt q`$. Use the orders that restore pair zero in either order, then $`a_1`$, then pair one in either order, then $`a_2`$, and so on. Use $t$ NOT inputs for a binary search on the ordered clock bits, most significant first. All these orders keep the clock bits a prefix of ones. In the tree for $[0,q-1]$ each node selects its upper half exactly at the clock bit indexed by the least member of that half. At each depth OR the conjunctions of node flags and those bits, obtaining one search digit. Its NOT and the digit itself split each node flag into its two child flags. The initial flag is one. Thus all flags and digits cost $O(q)$ binary gates and $t$ NOTs.

At leaf flags $`F_r`$ form
```math
             B=\bigvee_r(F_r\land b_r),\qquad
             C=\bigvee_r(F_r\land c_r).
```
Use the same physical OR of $B,C$ and the same physical AND of $B,C$ as the final two NOT inputs, in that order. These are mixed gates with mixed children. The total is $O(q)$ binary gates and $`k=t+2=\log_2 m+O(1)`$ NOTs. During the restorations of pair $r$ the actual clock value is $r$. The words are successively
```math
                         4r,\quad 4r+2,\quad 4r+3 .
                         \qquad (20)
```
The next clock step gives $4(r+1)$. Every transition is strict. In the clamp to the clock prefix for pair $r$, both leaf computations agree with their true values throughout those two restorations. Hence the names of $B,C$ in that specialization are respectively $`b_r,c_r`$. The OR must select the earlier one and the AND the later one. At the **one physical OR** the vector of selected children takes $`2^q`$ values over the stated orders, all with the very same attained words. Recording the full choice vector even with knowledge of the words costs at least $q$ bits in the worst case.

This rules out a universal constant charge per gate for its own complete vector of choices. It does not rule out joint compression over gates. Indeed the AND choices here follow from the OR choices. The family of $`2^q`$ orders is far too small for (19), and this example is only a producer circuit. The [physical bound](physical.md) concerns full decisions and needs no such choice-vector assertion.
