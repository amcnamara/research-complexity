# A violation confined to one source time at a root cap

**SYNTH · candidate under [syntax and clock](../../../../../../OBLIGATIONS.md).** Fix integers $`d\ge 2`$ and $`c\ge 1`$. On words of length $m$ consider either rule

```math
f_-(m)=c\lfloor m^{1/d}\rfloor,\qquad
f_+(m)=c\lceil(m+1)^{1/d}\rceil.
```

This includes the original checked square root and the unit floor roots. Use the [binary two-head model](../logic-syntax/rows.md) with named heads starting together on the left marker. Each reads the current symbol and stays or moves right one position simultaneously, clamped at the right marker. No position tests. Count **all** configurations through rejection, acceptance or indefinite execution, including both markers. A breach means strict excess of the absolute gap over the chosen rule at the actual word length.

For a fixed finite-branching nondeterministic blank-input machine $M$ in the [row model](../logic-clock/clock.md#inputs-and-the-row-interface), write $S$ for its accepting transition counts. Respect forced halts and the legality of stopping initially. There is a fixed deterministic **always rejecting** automaton $B$ and a strictly increasing map $N$ of degree $d$ such that

```math
\begin{aligned}
t\in S &\iff B\text{ breaches on some word of length }N(t),\\[0pt]
S\cap[0,t]\ne\varnothing &\iff B\text{ breaches on some word of length at most }N(t).
\end{aligned}
```

Both give equivalences of the negative answers by negation, with exactly the same instance. In fact, every breaching word identifies a legal accepting time $t$ and has length strictly above the preceding target, if any, and at most $N(t)$. This makes it possible to recover the exact answer even when earlier positive times exist.

## The prefix verifier

Use the [SYNTAX local row check](../logic-syntax/rows.md) at `8fbddf57e266da9570d301865d710ef3ff69ec3d` and the [CLOCK counter on copies](../logic-clock/clock.md#a-finite-state-clock-on-copies-of-one-row) at `1adb9660b57cfce23be8cfee0a02012f03d060d9`. Here are the modifications and the interface needed from those hand proofs.

Write $x=t+1$ for a group number starting at one. Its logical row has $r=2x$ blocks including its delimiter. Use $b$ bits per block, including the $d-2$ one-hot counter tracks and the code for the old data. Choose

```math
K=4(c+1),\qquad A=2bK,\qquad H=(2b)^d,\qquad C=2d b^{d-1}K^d .
```

Cross $H$ zero bits together after moving together off the left marker. Require $`Cr^{d-2}`$ copies per group. The first data row checks initialization and the legality of its joint instruction or accepting stop. For growth between groups the leader reads one extra block, then both read through the old delimiter in lockstep, then the leader reads the new delimiter. A one-cell delay suffices to check the new symbols and marks against the old row and its one joint instruction. Origin conventions and boundary cells are part of that check. Old data control the width even when the new row is malformed.

Within a group compare all data blocks for equality in lockstep. The counter starts with each track marked at its first block. Advance as an odometer in base $r, shifting the least unfinished track once, resetting lower tracks and leaving higher tracks alone. The old delimiter mask identifies completed tracks in advance. A carry past all tracks starts the next of $C$ cycles counted in control. With no tracks each copy is a cycle. Thus the rank, counting the cycle as high digit, starts at zero and advances one per copy. Only completion of the last copy permits leaving the group. A continuing tag requires growth and reset. An accepting STOP requires **all** copies too. Validate the last bit, flush local checks and confirm the end, counter and tag before allowing a special final motion. Omit the physical EOF test at that point only. Missing input during validation or a failed check ends the run in place.

On completing group $x$ the number of bits crossed by the leader is

```math
F_x=H+d A^d\sum_{s=1}^{x}s^{d-1}.
```

Indeed $`b(2s)C(2s)^{d-2}=d A^d s^{d-1}`$. The trailer points at the first bit of the final validated copy, the leader just beyond it. The gap there is $Y=2bx$. These properties hold for **any** prefix reaching the special motion. Projecting to the first data row of each group gives an actual accepting run. Conversely its complete canonical copies reach that motion independently of the suffix. This uses the row and counter arguments above with arbitrary positive cycle count. No property of their former choice of header or clock constant is needed.

## No premature breach

We have $`F_x\ge (Ax)^d`$ by summing $`s^d-(s-1)^d\le d s^{d-1}`$. During the header the gap is zero. From the end of the header through group one the gap is at most $2b$. For any attempt at group $x+1$ with $`x\ge 1`$, completion of group $x$ guarantees $`m\ge F_x`$. At most two extra blocks are consumed by the leader during growth. Partial paired reads preserve the gap. Until release it therefore satisfies

```math
g\le 2b(x+1)\le Ax\le\lfloor m^{1/d}\rfloor.
```

A truncation inside a block, on a delimiter or anywhere before the last counter check is covered. The estimate includes arrival at the right marker. It applies even to failed computations. Using a cap evaluated at a larger inspection bound here would invalidate the argument.

## A finite last motion

Set $`U=A(x+1)`$, $`N(t)=U^d-1`$. Target a peak $`J=cU`$ for the floor rule and $`J=cU+1`$ for the ceiling rule. Reread exactly the one validated copy with the trailer. For **each bit**, move the leader $cK$ places, the first move simultaneous with the trailer's single move, and the rest alone. Decode the trailer blocks to recognize the known delimiter. After its last bit finish that bit's quota, then move the leader alone a further $cA$ places for the floor rule or $cA+1$ for the ceiling rule. Halt rejecting immediately, ignoring any unread suffix. If the leader runs out of bits, halt rejecting without trying to complete the motion. All quotas are constants in finite control.

With enough bits, the leader uses exactly $J$ more positions, the trailer $Y$. From initial gap $Y$ the gap never falls and ends at $J$. Shorter tails can only truncate this schedule. The immutable validated delimiter prevents a long or adversarial tail from increasing the quota. No transition examines a guessed future length.

To check the space in the word, for $`s\ge 1`$ use $`(s+1)^d-s^d\ge d s^{d-1}+1`$. Hence

```math
U^d-F_x\ge A^d(x+1)-H\ge A^d x
\ge (2cA+3)x\ge cA(x+1)+3.
```

Here $`A\ge 8(c+1)`$ and $`d\ge 2`$. Thus $`F_x+J\le N(t)`$ even for $x=1$. At length $N(t)$ the caps are respectively $`c(U-1)`$ and $cU$, so this motion breaches. Every longer length has cap at least $J$. Earlier stopping times therefore cannot contaminate this test. Later ones need at least $`F_{x+1}\ge U^d`$ bits to release. For $`x\gt1`$ the current verifier itself cannot release before $`F_x\ge (Ax)^d=N(t-1)+1`$. At time zero only a legal initial stop can release by $N(0)$.

This proves both equivalences, without requiring the breaching lengths to be exactly the image of $N$. A legal prefix with an arbitrary tail of the required length proves completeness. In particular a violation can occur on the **last** move. An unlimited final separation as in the [global logarithmic test](../logic-syntax/comparison.md#the-cap-is-paid-before-a-malformed-row-can-exceed-it) would allow old positives to survive at later test points.

Compilation is effective once the machine, root and multiplier are specified. Writing $`N(t)=(A(t+2))^d-1`$ in unary costs polynomial time per fixed description. No time analysis of an unknown inspector is used. Requiring EOF instead of releasing gives an all-input compliant **acceptance** verifier with exact accepted length set $`\{F_{t+1}:t\in S\}`$. This companion uses a different final action from the detector. Requiring all-input compliance of the detector itself would force every breach answer to be negative.
