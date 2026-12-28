# Folding at a head whose destination is unknown

**MOTION · candidate for [update](../../../../../../OBLIGATIONS.md).** The [budget transfer](https://github.com/amcnamara/research-complexity/blob/673770eb290987bfbacc62fc8c4970fff38cffc5/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/transfer.md#the-actual-preparation-and-read) charged an unrestricted prefix. Here the new machine actually reaches the prescribed real cut within
```math
O_M\left(Bn+\sum_{i=0}^{n-1}(i+1)U_M(2^i)\right)
\ \subseteq\ O_M\left(Bn+n^2U_M(B)\right).                         \qquad (1)
```
This gives absolute power two in the question. If $`U_M(B)=O(B)`$ for all sufficiently large powers the sharper sum gives $`O_M(Bn)`$. Here and below constants may also depend on the fixed exponent and packing.

## Statement and conventions

Keep [the sprint model](../../../../SPRINT.md#target-and-failure-tests) and the [timing law](https://github.com/amcnamara/research-complexity/blob/8430f286abcce52d07dc53e799b6b7fc7bf006c8/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-timing/direction.md#quantifiers), including the original field seed marginal. Let $`N=2^n`$, $`B=N/2`$, $`F=0^B`$, $`0\lt\mu\lt1/8`$ fixed rational, $`S=\lfloor N^\mu\rfloor`$, $`Z=S\lceil\log_2 S\rceil`$. Read the full truth table in increasing address order. Gates are binary AND and OR, unary NOT, with free inputs, fan-out and output selection, and either convention for constants as in the parent. Use one initially blank two-way work tape and one forward input that can pause, with permanent marker, fixed finite control and alphabet, unit head motions, no length or clock, and one final verdict on the entire domain.

For any fixed exact deterministic decider $M$, normalize an early decision by draining with no further work moves or writes, retaining the verdict in control. Let $`U_M(t)`$ count **steps** from blank through the advance off zero number $t$ on the zero stream. No next input symbol has yet been seen. Each such advance occurs by deterministic agreement with an arbitrarily long valid zero extension and totality. The conventions include the first transition and any stationary holds. In particular $`t\le U_M(t)\le U_M(B)`$ for $`1\le t\le B`$.

The new decider $L$ has (1) through that very advance at $B$. For any fixed positive cap $A$, fix a power of two $p$ with $`6/p\le A`$. Keep the parent's
```math
Q=2^{\lfloor(\log_2 Z)/2\rfloor-8},\quad
k=Q^2,\quad m=k/p,\quad
K=k\,2^{\lceil\log_2 n\rceil}.
```
Use $K=k$ in the separate version for changes supported on at most $`\lceil33Z/Q\rceil`$ chunks of length $Q$. All assertions are for sufficiently large lengths. For $Fw$ write $`P_M(w)`$ for work moves from the real cut through arrival at the marker and $`T_M(w)`$ for moves thereafter through halt.

* For **every nonzero suffix** of length $B$, the read by $L$ takes $`O(B)`$ steps and exactly $`6B/p`$ moves. There are $`B/p`$ differences at marker arrival from the **actual** tape at the cut. Each is edited once after arrival. These are the only edits within distance less than $m$ of that set. Each such edit has zero strictly later crossings of its left edge through halt. Exclude the editing step.
* For every nonzero planting $y$ the whole marker phase on $Fy$ costs $`O(BZ)`$ steps. For a genuine NO $Fz$ within $33Z$ changes, in the indicated coverage,
```math
T_L(z)\le T_M(z)+O_M\big(K(B+P_M(z))\big).                    \qquad (2)
```
For a bound in steps one can use the original marker steps in place of moves up to a constant factor. These are execution bounds through halt with the original rejection bill still present. They do not imply a fast exact decision on all negatives.

## Two executions while holding the same zero

Use physical coordinate zero as the permanent fold, marked on a separate track. All simulated work sites are at nonnegative physical coordinates, and all successive trial arrays are **to the left** of the fold, ending at the same sentinel at $-1$. There is no absolute position signal. Only the marked cell and adjacent sites are used for navigation.

At a trial $`t=2^i`$ hold the actual last zero. Every simulated input letter up to and including advance number $t$ is zero. Each of the following executions starts with a blank simulated tape and the initial state of $M$.

1. Simulate through that advance, folding the work coordinates about the starting site of $M$. If its final virtual position is $d$, the actual simulation head ends at $`\lvert d\rvert`$ with its sign known. Keep a physical flag there. Erase the first simulation except for this flag and the sign. No binary representation of $d$ is needed.
2. Start the second execution **at the flag** with the opposite sign, taking zero to zero. Represent a virtual site $x$ by the physical site and track
```math
\left(\lvert x-d\rvert,\ [x-d\lt0]\right).
```
In particular the initial virtual site zero really does have that representation. A unit step changes the physical offset by one. At the fold choose the outgoing sign from the direction. On landing at the fold use the shared zero track, which can be recognized at the next scan. Stays preserve the representation. Each write changes exactly the appropriate virtual site. The second execution therefore makes the same transitions, with its last head at **physical zero**, and has generated the whole final image about that head. Keep the state there or in finite control. The coordinate shift is invisible to $M$ because the tape was blank, and any marks it made, including a mark at its start, were translated by this very rule.

The induction also works when the last advance moves the head, when the head reverses at the fold and when the verdict was retained early. On the latter event both runs simulate the same drain. The fold used here extends the parent's [unit-movement argument](https://github.com/amcnamara/research-complexity/blob/673770eb290987bfbacc62fc8c4970fff38cffc5/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/Motion.lean) by translating **before** replay. There is no postprocessing permutation of a long tape image.

### Counter, erasure and positioning

For each execution carry the remaining $t$ advances as a little-endian binary word of $`i+1`$ digits with end flags on auxiliary tracks. The word extends to the right from the simulation head. Decrement only on a simulated advance, test for zero, complete the entire virtual transition including its motion and then stop if due. A scan there and back and a one-site shift of the counter, blanking its vacated end, cost $`O(i+1)`$ steps per transition. Keep the simulation state, the operation under way and the result of the zero test in finite control. The sign at zero can be normalized by scanning the origin flag. All these operations leave the actual input fixed. Testing the zero count after an advance requires no read of a simulated next letter.

Mark the furthest site reached on the nonnegative side, including temporary digits. This can be maintained by moving the flag when stepping outward from it, with a pending flag in control until the next scan. To erase, walk to the flag and sweep back to the fold clearing the designated tracks. In the first execution preserve the destination flag even when it coincides with either endpoint. For the second execution carry a fresh counter from the fold to that flag by unit shifts, costing $`O((i+1)(1+\lvert d\rvert))`$. Initialize a new extent mark covering these digits. At the end clear temporary digits locally, leaving the second image and its extent mark. Clear this image only on a later failed prediction. The extent mark is on a separate track ignored during actual replay. No sweep of the far image is needed on a successful prediction.

The first execution reaches at most $`U_M(t)+O(i+1)`$, the second at most $`2U_M(t)+O(i+1)`$, since $`\lvert d\rvert\le U_M(t)`$. Initialization, both executions, travel to the flag, clearing and the eventual disposal of this trial's image together cost $`O_M((i+1)U_M(t))`$. This accounts even for a very long excursion between two advances. Counting only the number of occupied work sites would not justify the bound.

## Laying out every prediction

Follow the [power rule](https://github.com/amcnamara/research-complexity/blob/8430f286abcce52d07dc53e799b6b7fc7bf006c8/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-timing/controls.md#operating-without-a-length-signal). For the first finitely many small cases use finite control. Thereafter a trial for length $2t$ occurs just before advancing off zero number $t$ if only zeros have appeared. The next prediction is triggered on the last bit of the last field with no one seen, **including the current bit**. Retain the exponent near the sentinel on an auxiliary track. A walk from the held last field to the start of the array and then a sweep to the fold can clear the entire previous array in linear time in its size, because all recorded bits were zero. Incrementing the retained exponent gives the next one. Never read the following letter to trigger a prediction.

Use the parent's [array](https://github.com/amcnamara/research-complexity/blob/673770eb290987bfbacc62fc8c4970fff38cffc5/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/transfer.md#the-actual-preparation-and-read), including the initial scratch and guard, the small data, guard, scratch and guard runs and the wide scratch and guard. Generate it from right to left. Compute the parameters once per trial by integer arithmetic on $`O_\mu(i+1)`$ bits in polynomial time in $i+1$. For rational exponent $a/b$, for instance, compare $b$-th powers with $`2^{(i+1)a}`$ by binary search. The constant number of registers and school arithmetic fit by reuse. Superimpose auxiliary tracks for a moving register of this width. Each run length is a power of two. Use nested countdowns for cells, run type, small groups and large groups. Test first and last positions against stored sizes, set the flags for a later rightward read using the already generated neighbor, and shift the register one site. Comparisons, resets from stored values and decrements on aligned tracks take $`O_\mu(i+1)`$ steps per emitted cell. Keep the registers on the unbuilt side, clearing them at the end. With $`O(t)`$ cells the total setup for the layout, the subsequent read on a false prediction and its eventual erasure is $`O_\mu((i+1)t)`$, absorbing any fixed polynomial in $i+1$ as $`t=2^i`$. The work head reaches the first data cell before the held zero advances.

Sum over all predictions up to $B$. The layout contribution is $`O(Bn)`$. Monotonicity of $`U_M`$ gives (1). Under a linear bound at all large powers the geometric sum gives $`O(Bn)`$ for both contributions. No probability or amortization over different real words enters this sum.

## Interface at the cut

At the true cut, the new tape is the parent's initialized tape, up to translation and fixed ignored control tracks. In particular the simulated state and work symbol under the virtual head are accessible at the fold without a distant search. The saved image is untouched from this cut through marker arrival. Every nonzero suffix prevents the next all-zero override, including a one just at the last bit. The packed rightward read, scratch distances and the entire subsequent [retirement and simulation](https://github.com/amcnamara/research-complexity/blob/673770eb290987bfbacc62fc8c4970fff38cffc5/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/transfer.md#moving-the-record-across-unretired-data) apply. The small exact-fit test and wide recovery use the parent's [archive](https://github.com/amcnamara/research-complexity/blob/673770eb290987bfbacc62fc8c4970fff38cffc5/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/archive.md). At virtual arrival the saved image has been updated in the same coordinates as the second execution, so later virtual moves cost exactly one physical move each. This proves the claimed interface and (2), subject to the parent construction.

If the input terminates inside a prediction, all earlier zeros, packed letters and any pending partial group are recoverable from the flags, exponent and control. A marker just after a fresh preparation describes an all-zero prefix. An extra letter after a full nonzero prediction can be held while copying the recorded input and switching to ordinary exact decision. Before the first large trial store the bounded initial part directly. These are the parent's full-domain cases. The new simulations discard no actual input needed in those cases. There is no bound here on malformed words or a promise that a predicted length is correct.
