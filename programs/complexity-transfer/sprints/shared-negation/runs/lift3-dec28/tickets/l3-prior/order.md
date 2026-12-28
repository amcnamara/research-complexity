# How much of the old order must a redesign reverse?

**PRIOR · candidate deduction.** The [ordered signs calculation](https://github.com/amcnamara/research-complexity/blob/d040a7b5cfc0b7d33665d81a8adef5eccad821ce/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-28-ordered-signs.md) fixes an order of the required answers using an existing circuit. Its $`\lceil\log_2 B\rceil`$ NOTs are optimal among **all** implementations whose new records preserve this order, even without the contiguous search architecture. A weighted inequality measures the departures needed by any cheaper redesign. It is exact for assigning words to a list. Realizing those words by one circuit on the original inputs imposes further constraints.

## Where Markov applies

Take any nonempty finite list of required bits $`y_1,\ldots,y_n`$, with $B$ one plus the number of adjacent transitions from one to zero. In the application, sort the distinct old integers $`R=2t+C`$ on promised inputs, where $t$ records the inputs of the old NOTs in a fixed topological order and $C$ is the old answer. Pick **any one** promised representative per integer. These choices need not form an increasing input chain.

On a genuine increasing chain of input vectors the new record, consisting of the NOT inputs followed by the output, never decreases lexicographically. Up to the first disagreement all preceding negated supplies coincide, so the bit at that disagreement is computed monotonically from the original inputs with those supplies fixed. [Fischer, revised lectures, Theorem 4.1](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=16) gives the system inversion count in terms of maximum falls on such chains. If the list were presented exclusively by its unary threshold indicators, it would be a chain. On the actual port cube, disjoint up and down closures forbid even one required positive below a required negative. The sorted list may still have many falls. The chain premise is the first obstacle.

## Weighted reversals

Fix any new correct circuit and any topological order of its $j$ NOTs. Put $M=2^j$. At position $r$ write $`u_r\in[0,M-1]`$ for its incoming NOT word as an integer, most significant bit first. Count each adjacent strict **decrease** in $`2u_r+y_r`$ once, at the first digit where the records differ. Let $`d_i`$ be the counts for positions $`1\le i\le j+1`$, including the output last. Then

```math
 B+u_1 \le M+\sum_{i=1}^{j+1}2^{j+1-i}d_i. \qquad (1)
```

To prove this, put $`f_r=[y_r\gt y_{r+1}]`$. At a nondecrease, $`f_r+u_r\le u_{r+1}`$. At a decrease add $`u_r-u_{r+1}+f_r`$ to the right. If the first change is in position $i\le j$, both transcript integers lie in the same interval of length $`2^{j+1-i}`$. Thus the addition is at most this length. At an output-only decrease it is exactly one. Sum and use $`u_n\le M-1`$. The proof also works for $j=0$.

In particular there must be at least $`\lceil B/M\rceil-1`$ reversed adjacencies. If the first $p$ NOT inputs never decrease as a prefix in lexicographic order along the list, then at least $`\max(0,\lceil(B-M)/2^{j-p}\rceil)`$ are needed. These conclusions hold for **every** choice of representatives, even if the choices are made after seeing the new circuit.

## Exact test on abstract lists

Given nonnegative integer allowances $`a_i`$ for positions $i$, it is possible to assign arbitrary $j$-bit integers to the list with $`d_i\le a_i`$ simultaneously if and only if

```math
 B\le M+\sum_{i=1}^{j+1}2^{j+1-i}a_i.
```

Necessity is (1). Start at zero. At a nonfall keep the current integer. At a fall advance by one whenever possible. If already at $M-1$, spend any unused allowance at position $i$ and change to $`M-2^{j+1-i}`$. This resets the last $`j+1-i`$ transcript bits to zero after a common prefix of ones. For $i=j+1$ the integer stays put. The first decrease is exactly where charged. Each such use handles the present fall and allows $`2^{j+1-i}-1`$ further ordinary advances. The initial $M-1$ advances and these increments suffice by the displayed inequality. This proves sharpness, including the unweighted minimum by allowing reversals at the first position only. A proposed assignment can still conflict with port comparability or cost too many gates.

## Same host and cap

Use the [assigned closures and physical model](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md) with $P=16v$, $H=\lceil\log_2 P\rceil$. In the absence of any reversals we need $`j\ge h=\lceil\log_2 B\rceil`$. The supervisor's [binary search and last comparison](https://github.com/amcnamara/research-complexity/blob/d040a7b5cfc0b7d33665d81a8adef5eccad821ce/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-28-ordered-signs.md) attain it. The new NOT inputs are the successive digits of the selected leaf index. This index is weakly increasing in $R$, including with repeated final starts. Within one leaf the output is nondecreasing. Thus the new **whole record** preserves the old order. For old size $s$ and $k$ NOTs the price in that report, including the output, is

```math
 (h+1)(s+3k+4)+h+(k+1)(2^{h+1}-1)+2(2^h-1).
```

Use this actual inequality at $P^8$. For $`s=O(P^6)`$ and $k\le H$ it fits eventually since $h\le k$. At $s=P^8$ the display alone gives no such guarantee. The count without size follows already by inverting the $B-1$ internal segment thresholds and combining the selected segment with its positive threshold. Building all those tests separately can duplicate the old circuit $`O(B)`$ times. The variable-threshold implementation pays for one traversal per search depth plus the final traversal.

For the [reviewed split groups](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/independent.md) use width four and the padded balanced selector with increasing leaf indices. The [supervisor's rank examples](https://github.com/amcnamara/research-complexity/blob/d040a7b5cfc0b7d33665d81a8adef5eccad821ce/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-28-ordered-signs.md#a-limit-on-the-reviewed-construction) give

```math
 \lfloor(D-2)/4\rfloor+1\le B\le \lfloor D/4\rfloor+1
```

for $D$ crossing incidences. Positives realize every rank, and fixing contradictory endpoint bits on one crossing edge gives negatives through rank $D-2$. A connected graph partitioned into bounded groups has $`D=\Theta(P)`$ since the quotient is connected and has linearly many vertices. Thus a redesign using $j\le H-g$ must reverse at least $`\Omega(2^g)-1`$ adjacent pairs. If reversals are confined after prefix length $p$ and $g$ grows, the requirement is $`\Omega(2^{p+g})`$. This charges changes of order. A single port can vary many times on an incomparable list. There is no resulting bound on the number of physical gates to cause those changes.

## Verification and scope

[Order.lean](Order.lean) proves the single-step and telescoping inequalities and the price for ranks in an interval, assuming the interval endpoints for a given prefix. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports `[propext, Classical.choice, Quot.sound]` for `step` and `budget`, and `[propext, Quot.sound]` for `prefix_bound`. Prefix interpretation, the greedy converse and the circuit application are hand deductions. [reversals.py](reversals.py) exhausts $305178$ rank assignments and $23190$ allowance vectors over $378$ list and width choices through length six and $j=2$, plus eleven longer mixed tests. This is a comparison to the ordered signs proposal, with no independent verdict on that proposal or priority claim.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-prior
python3 -B "$d/reversals.py"
(
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean && "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$d/Order.lean"
)
```
