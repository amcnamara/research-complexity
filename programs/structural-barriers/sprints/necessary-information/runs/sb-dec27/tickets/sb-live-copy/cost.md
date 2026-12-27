# The cost of making each decision at the original request

The [live projection](transfer.md#the-projection) keeps a subsequence of the source word. Can a simulator decide which slots to retain simply by attaching instructions to the work tape and making detours when needed? There is a sharp obstruction if it must identify each retained slot near the head positions of the old execution.

**Result.** There are matched tables, each admitting linear movement, and a linear source implementation such that the following requirement costs $`\Omega(m^2)`$ moves on a single positive. For each row slot in a specified consecutive part of that execution, in order, emit one bit saying whether to take a live input or insert zero. Emit these bits in a work interval of width $`o(m)`$. In particular it is enough to require each decision at the corresponding simulated work position of this source. All other locations and operations are free to change subject to the one-head model and the movement charge.

Here an emission is a designated finite control action, visible for the proof. It can just be the branch taken for a fresh symbol. During the tested part there is one such action per slot. The simulator can pause, make arbitrarily long excursions, compute in advance, and use the **live** one-way input. The starting tape can encode the entire schedule. The interval need not be the same at different lengths. The proof even permits an arbitrary choice of the input permutation. A direct implementation of the instructions at the source positions takes $`O(m^2)`$ moves.

The obstruction concerns a specified simulation. A converter may instead group slots, avoid identifying individual insertions, relocate the simulated computation, replace the source implementation or decide the target directly. Indeed the example has a different linear source meeting the [local test](transfer.md#the-source-test).

## Two tables and the order

Use $`a,m,w,c,k`$ from [the transfer](transfer.md). Use the [parent's matched pair](https://github.com/amcnamara/research-complexity/blob/38a2dc25d62a7f89a242b1139c44d5477467b454/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-correction/replay.md#embedding-in-the-assigned-family). On addresses starting with zero, the first data column is parity of the other digits for $A$ and its opposite for $B$. It vanishes elsewhere. All other data are common and vanish on that first half. The second column has an arbitrary fixed string on the quarter $`10i`$ and two fixed ones in the quarter starting with $`11`$, vanishing elsewhere. Use distinct remaining singletons in that last quarter as padding. Named digits and zero remain present.

This works for all allowed widths eventually. Supports show distinctness up to complement. For a pattern testing the first column through order $`a-1`$, at least one parity digit is free on the changed half. There all other data are fixed. All remaining tests agree directly. This gives the named counts including complements and doubled rows. The [other observations](https://github.com/amcnamara/research-complexity/blob/e4180948485b2484826cf739bcfc5386f9481363/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-closure/closure.md#decision-and-observations) follow from the hidden pivot toggle, signed balancing and the separation of distinct rows and columns. Exactly the first half changes. Direct unchanged-row records would occupy $`mc/2`$ bits.

Write $`N=m/2-1`$. Group row addresses $i$ and $`m/2+i`$ for $`0\le i\le N`$. A row uses four slots, each signed $I$ bit immediately followed by its matching $L$ bit, sign zero first. In group zero place $`m/2`$ first. For $`1\le i\le N`$ fix a string $`H\in\{0,1\}^N`$. Put the unchanged row first if $`H_i=1`$, otherwise put the changed row first. Place the groups in order, then signed column slots in adjacent matched pairs and finally the payload. Thus the first live-or-zero decision of each of the last $N$ groups reveals the corresponding bit of $H$.

## Linear implementations

A reader for either table can scan the groups in order with a work cell per group, including a bit for the order within it. Check both signs, copies and uniqueness and keep a mark at the hit. Keep the leading digit, sign and the selected second-column bit in the control. That bit can be printed for the unchanged row of each group and is always zero for the other. The remaining $`a-1`$ digits encode the group index. Use power-of-two regions and the [local halving procedure](transfer.md#checking-the-same-suffix-on-changed-rows) on group cells to recover them within linear movement. The regional directory for digits, zero, the parity rule, the saved bit and singleton names has polynomial length in $a$. Check the signed column pairs there and obtain the requested bit. Consume two payload slots per group cell on a full sweep. Check parity, both signs and the marker, rejecting all malformed inputs.

This reader takes $`O(m)`$ moves. It can take all eight fresh group slots at their own group cell, all column slots at a separate type of cell and the payload on a separate pass. A track marking the group order, the control's phase and a within-group counter suffice to label every request, including the pivot and marker. The [transfer](transfer.md) therefore also gives linear movement for the target via the live input. In particular this applies to the strings for which the parent's lower bound rules out linear compact replay.

Now modify the source for the case in which the first group selects the unchanged row. Following the eight slots of that group, every remaining row slot must be zero. Check exactly $`8N`$ bits with a binary countdown. A prepared counter, delimiters and a bit for the selected sign suffice. Start each decrement at the low bit and return there. To avoid a full zero test per step keep a mark at the most significant one, lowering it when a power of two is decremented. In that case the new highest one is the next lower bit, or the counter is empty. At a positive value $v$ this costs $`O(1+\nu_2(v))`$ moves, where $`\nu_2`$ counts trailing zeros. Their total is linear since
```math
\sum_{v=1}^{8N}\nu_2(v)=\sum_{j\ge1}\left\lfloor8N/2^j\right\rfloor\le8N .
```
Use a prepared row for this one address to check the column pairs and finish with the same full payload sweep and end test. Other first-group outcomes use the original reader. No run needs more than linear movement. During the countdown all fresh requests are made in an interval of $`O(a)`$ cells, even at the low bit alone if desired.

Use the positive with row $`m/2`$, the zero column, both signs zero and zero payload. Its source word and projected word have four ones and the same respective values for all $H$. The modified source follows the countdown on this word. The simulated slot decisions would report all of $H$ in order interspersed with fixed repetitions and complements.

## Counting what can be emitted locally

The following argument also covers any word with four ones in any order, since specifying it takes $`O(\log n)`$ bits. Fix a deterministic control with $Q$ states and $`g\ge2`$ work symbols. Take binary logarithms and put
```math
b=\left\lfloor\frac{N}{128\log g}\right\rfloor,\qquad
r=\left\lfloor\frac{N}{256\log(2Q)}\right\rfloor .
```
Count strings obtainable from an emission interval of diameter less than $b$, with fewer than $`br`$ moves from just before the first emission until the last. Discard the earlier computation and translate the first emitting cell to zero. Permit any initial state, input position and tape contents there. For each fixed machine any interval of width $`o(m)`$ is eventually covered.

Choose left and right boundaries at distances $`b,\ldots,2b-1`$, minimizing crossings on each side. The sum of crossings over the two sets of candidate boundaries is at most the total movement. The two chosen boundaries therefore have fewer than $r$ crossings combined. Every required emission takes place inside. A crossing step writes at its old cell. Count an emission at that cell, and stop immediately after the last required emission.

Record the following.

* Record the boundaries, starting state, real input and initial input cursor. These take $`O(\log n+\log Q)`$ bits.
* Save the initial interior of at most $`4b+1`$ work cells in $`(4b+1)\log g+O(1)`$ bits.
* For each return from outside, save its side, new state and input cursor. For $`\ell\le r`$ returns, the cursors form a weakly increasing list in $`\{0,\ldots,n\}`$, clamping at the permanent marker. There are $`\binom{n+\ell}{\ell}`$ choices by adding the successive ranks to obtain a strictly increasing list. Thus all return data together have at most
```math
(r+1)(2Q)^r\binom{n+r}{r} \qquad (1)
```
possible values. The [earlier input-progress count](https://github.com/amcnamara/research-complexity/blob/7537ff71260e96a50c3e106df94b4b73373e31ee/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-order/order.md) also uses monotonicity across crossings. Pricing each cursor independently by its full bit length would lose a logarithm.

Simulate the interior deterministically, resuming each exterior visit at the recorded return boundary with its new state and cursor. A return overwrites no interior cell. There is no clock to read the elapsed duration. All intermediate visits outside finish before the last required emission. Invalid records may be ignored. Each valid record determines the $`8N`$ actions and hence at most one string $H$.

For sufficiently large $a$, $`n\le16N`$. The first two terms of the description cost at most $`N/32+o(N)`$ bits. The state and side factor costs at most $`N/256`$. For the binomial term use
```math
\log\binom{n+r}{r}
\le r\log\!\left(\frac{e(n+r)}r\right)
\le \frac{N}{256}\log\!\left(e\cdot4097\right)
\lt \frac{14N}{256}.
```
The middle inequality follows by increasing $r$ to $`N/256`$ in the increasing function on the right of the first inequality. All estimates hold uniformly for $`Q,g\le a`$ at large sizes. Listing any such finite control with distinguished emissions costs $`O(a^2\log a)=o(N)`$ further bits. The union therefore has fewer than $`2^{N/8}`$ possibilities eventually. Choose $H$ outside that union at each size. For every fixed simulator the required movement is eventually at least $`br=\Omega_{Q,g}(m^2)`$. This lower bound allows the preparer to know $H$ and the entire decision in advance.

**Matching cost under the restriction.** Maintain the explicit slot list on a separate track with a cursor, and mark the simulated head at each request. Go to the cursor and back, carrying one instruction. The relative side of the cursor is recorded by distinguishing the preceding cells from those following it. Advance the cursor and maintain these marks. The list ends with a marker check. The list and the source's reachable positions are within $`O(m)`$ of the origin. With $`n+1`$ requests the cost is $`O(m^2)`$, including all returns. It is the insistence on individual decisions at the source positions that incurs this cost.
