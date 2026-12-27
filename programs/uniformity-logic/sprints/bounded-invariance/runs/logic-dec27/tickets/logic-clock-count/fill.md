# A literal polynomial length at unit squared-logarithmic distance

CLOCK · optional strengthening of [the forward bijection](forward.md) at `39600281d57b58ceefed9cbe5cf0cf9af84f30c8` · candidate

The reviewed square schedule has a strictly increasing polynomially bounded length, with jumps governed by bit length. One can also require a **single integer polynomial** in the source time. Keep the exact time and capacity test of the indexed schedule. After the accepting history, force a unique deterministic calculation and a unique tail. All these rows fit at the already certified width. This strengthening trades degree for the polynomial identity.

## Amount to write

Choose a sufficiently large integer $`p\ge4`$ as specified below. Use $`b=p^2`$ bits per block, digit radix $`D=2^p`$ and the same selected and end flags. Reserve distinct types for the original timer, the history, a deterministic work phase, and subtraction rows. Require all spare bits to be zero. The equality $`b=p^2`$ still pays for every attempted growth under exactly the earlier prefix bound. As before, a stop forces $`j=L(t)`$ by the highest bit of $`t+1`$, and the legal history uses $`cj^2`$ cells per tape. Replace **only** the required EOF at that stop with a mandatory continuation into the work phase.

Put $`W=bj^2`$, the current row width in bits. Include exactly $`D^{j+1}`$ work rows of that width in $B$. Define

```math
\begin{aligned}
P_j &= D+b\sum_{i=1}^j i^2D^{i+1},\\[0pt]
B &= P_j + W(t+1)+WD^{j+1},\\[0pt]
G_*(t) &= D^4(t+1)^{p+2},\\[0pt]
G_*(t)-B &= Wq + bu+z,\qquad 0\le u\lt j^2,\quad 0\le z\lt b.
\end{aligned}
```

Here $`q\ge1`$. Indeed $`P_j\le2WD^{j+1}`$ by the geometric sum including the header, and $`t+1\le D^{j+1}`$. Also $`D^{j+1}\le D^2(t+1)^p`$ and $`j\le t+1`$. Hence

```math
B+W\le5WD^{j+1}\le5p^2D^2(t+1)^{p+2}\le G_*(t).
```

The last inequality uses $`5p^2\le D^2`$. The representation by two successive Euclidean divisions is unique. The purpose of the extra rows is to verify these divisions without any arithmetic registers in the automaton.

## Fitting the arithmetic into a fixed table

Take a deterministic multitape program on a finite array laid out across the same $`j^2`$ blocks. Verify its configuration rows locally just as for a joint history. The following choice order avoids a dependence of the table on its own future size.

1. On a read track give each block $p$ slots with first and last slot flags, the selected and final block information and the selected time bit at a prescribed slot. Initialize these tracks **from the paired stop row**, using zero for all unspecified contents. The program can recover $p$ by scanning one block, $j$ by counting selected blocks and $`t+1`$ by reading the time bits in order. A separate blank work area on each of a fixed number of tapes will have $`Cp`$ slots per block. Here $C$ is a constant chosen after bounding the program's space. Start heads at their origins in the designated state.
2. The program evaluates $`P_j`$, $W$, $B$ and $`G_*(t)`$ and performs the two divisions. Use ordinary binary integer operations, taking the sum successively, forming powers by repeated multiplication or shifts, and using long division. The target has at most $`4p+(p+2)j+1\le7pj`$ bits. Every term of the sum and every partial sum fits since $`B\lt G_*(t)`$. Temporary products and divisions take $`O(pj)`$ space. A fixed number of registers and counters suffices. Input and output scans take polynomial time in $`pj`$ since $`pj^2\le(pj)^2`$. No loop iterates $t$, $B$, $q$ or $`G_*(t)`$ times inside this computation.
3. Output $q$ in binary low bit first on a designated initially zero work tape. On a second output track with $p$ slots per block mark just the block of zero-based index $u$ and put the binary offset $z$ in it. The mark is a separate flag at its first slot. All other fields are zero. The program can find this block by scanning flags with a binary counter. Since $`2^p\ge b`$, the offset fits. Enter a deterministic holding state with a single unchanged continuation.
4. Choose $C$ large enough for the scratch and quotient tapes, each bounded by $`Cp j^2`$ cells. The read and offset tapes have their own slot widths. Static end flags and a fixed hold transition allow all unused and terminal cells to be checked. There are effective constants $`A,a`$ for the above procedure taking at most $`A(pj)^a`$ steps. These constants use the fixed program and layouts, independently of the eventual $p$. One may use a model with distinct tape lengths and forbid any move outside each. The corresponding verifier flattens each tape's fixed number of slots in a block separately, checking a mark and a neighbor on that tape. A one-cell delay per tape suffices at block boundaries. This is a finite product since the number of tapes is fixed.
5. Now increase $p$ so that all fields fit and $`A(pj)^a+1\le 2^{pj}`$ for every $`j\ge1`$. The latter is effective by eventual exponential domination, for example search for an initial point where the inequality holds and $`(1+1/p)^a\le2`$, then use induction on the integer $`pj`$. Each block needs only a constant times $p$ bits plus a fixed description cost. This includes all slots with their symbols, boundary flags and head marks, the work program tag and a timer field of $p$ bits. The finite description of the original source and $c$ is fixed too. The quadratic width covers all of it. The arithmetic program operates on the supplied slot flags and digits. It has no need to read a description of the verifier or to compute the constants used to choose $p$.

## Deterministic continuation and final bits

The first work row is the unique input configuration described above, with zero timer. Use precisely the old timer addition check in parallel, with $j$ low-first selected digits of radix $D$ and $D$ laps starting at zero. At every equal-width pair the old end flag fixes the read extent. Enforce unchanged flags and exactly one work step, including every holding step. Require the hold state on the final all-maximal row of the last lap. There are $`D^{j+1}-1`$ available transitions, enough under the bound above. The work phase cannot grow or return to history. All intermediate symbols and elapsed time are forced.

The last work row now contains the integer $q$ and the residual mark and offset. Require a positive quotient. Whenever the validated old value is positive, pair with a subtraction row of the same width holding the value **minus one**, copying the marker and offset. Verify low-first binary subtraction with a single borrow across the slots and reject underflow. Keep one bit recording whether any new value bit was nonzero. Require all other fields of a subtraction row to have their canonical contents. Use exactly the designated quotient and residual slots of the old work output on the first subtraction. Consequently the first zero occurs on subtraction row $q$, and only that row permits tail processing.

Hold the leader at the start of the tail. The trailer rereads the validated zero row one block at a time. After each trailer block let the leader consume $b$ literal zero bits for each block before the mark, $z$ at the marked block and none later. Check the unique mark, the offset range and immediate EOF at the leader on completing the trailer row. The end flag is part of that already validated row. No test for head coincidence is used. A missing bit rejects in place. The schedule also makes sense for the empty tail even when the leader is already on the right marker.

All work and subtraction pairs keep the earlier gap $W$. During tail processing, after $x$ trailer bits and $y$ supplied tail bits, $`0\le y\le x\le W`$ since a block must be read before supplying its quota. The gap $`W+y-x`$ is between zero and $W$ even on a failed attempt. Every earlier malformed prefix is covered by [the forward prefix argument](forward.md). The result has the unit cap throughout on all inputs.

There are $`B+Wq+bu+z=G_*(t)`$ bits. For each valid indexed history the work initialization, deterministic program, timer, subtraction rows and tail have exactly one realization. Conversely the unchanged stop check extracts the legal history before any added part begins. A larger or smaller extra part cannot rescue a wrong stop. This gives the same two inverse witness maps after adjoining or discarding the forced continuation. All lengths and verification steps, including writing unary output, cost polynomial time per fixed description. This option makes no claim to the smaller exponent of [the grouped construction](../logic-clock-degree/degree.md) at `053c524ce28d2013c25f96b7212349033caf8e42`.

## Verification scope

[Fill.lean](Fill.lean) checks the full reserve inequality, existence of the quotient and marker split in range, and the tail gap given the supply rule. From `lean/` run `~/.elan/bin/lean -t0 -DwarningAsError=true` with the repository path prefixed by `../`. Under Lean 4.19.0 the printed axiom sets are subsets of `propext`, `Classical.choice` and `Quot.sound`.

Run `python3 -B fill.py` from here. The [arithmetic and readout checks](fill.py) passed 224 length endpoints through 128 time digits, bitwise subtraction down to zero for two small time-zero cases, and all 3,150 residual lengths for three block widths through four levels, including short, overlong and nonzero tails where applicable. The small widths exercise the calculations only. They need not fit a chosen work program. The tableau implementation, time and space constants and its connection to the word verifier are hand arguments awaiting review.
