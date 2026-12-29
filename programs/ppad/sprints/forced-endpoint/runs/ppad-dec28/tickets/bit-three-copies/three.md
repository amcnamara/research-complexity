# Three occurrences suffice at linear printed length

**Candidate for lift.** In the ordered pair format there is a uniform positive projection to locality two with **exactly three occurrences of every argument-name bit and one occurrence of every truth bit**. The target label has $m=O(s)$ bits for $s$ source wires. The total printed length is $`\Theta(L)`$ for source length $L$. This works on all source-valid pairs and preserves the nonzero endpoints bijectively, with their direction and physical colour. In particular it works on the requested promised single paths of one to three edges. Its construction never needs to classify the promise.

Together with [the two-copy obstruction](../bit-promised-copies/promise.md) at `191f8a425603db48e66d077b27dc1308cface816`, this places the least worst-case multiplicity at linear length at **three**, subject to review of both proofs. The lower bound applies even with arbitrary behaviour on mixed inputs. I give a [separate fixed-length control](eight.md) for the use count under uniqueness.

## 1. Problem and cost

Use [the joint array](../bit-map-cost/transfer.md#model-and-result) at `ac81f0bd320c741d73f37078f42ad467de25d822` and [the exact convention](../../../../../../CONTROL.md). There are $`n\ge1`$ input wires and $s-n$ ordered binary gates with $`s=2^k\ge3n`$. Each gate has two $k$-bit earlier wire names, possibly equal, and four truth bits. The last $2n$ wires are $F,G$. Assume $G(0)=0$, $`F(0)\ne0`$, $G(F(0))=0$. Only pairs $F(x)=y,G(y)=x$ are edges. An answer is a nonzero label with exactly one incident direction. Loops are internal. Colour is the first bit.

The two target lists $S,P$ have $m$ records each, with two $w$-bit names and four truth bits per record. Count **all** positions, including padding. The costs are

```math
 L=(s-n)(2k+4),\qquad w=\lceil\log_2 m\rceil,\qquad N=2m(2w+4).
```

The layout for each size is fixed. The only permitted variable target bits in the construction are literal copies. No trace values, equality results, validity bits, computed advice or decoder are provided to the printer.

### Why a third copy helps

An endpoint at $x$ needs information from evaluations at $G(x),x,F(x)$. A naive implementation of the [earlier transfer](../bit-map-cost/transfer.md) would reprint the names at many stages while checking these evaluations. Instead, maintain three banks of wire values. Each bank has one physical read per argument, shared by all the stages. Near a change, the old value is zero or is available from an explicitly checked duplicate. Two bits indicating zero and one separately allow the reverse map to restore the old value while the forward map reads a new one.

The two parts to verify are that the three banks suffice, and that their shared reads can be attached to a two-input graph without introducing any endpoints on corrupt data.

* [banks.md](banks.md) gives the intermediate graph. It uses fixed gates with separate external inputs for the masked reads and the truth bits. These inputs still have to be supplied.
* [channel.md](channel.md) gives the single-name read and the inverse check for a changing value. It needs a small set of correctly timed signals.
* The rest of this proof connects them. In particular it derives the timing and the consistency of the signals on **arbitrary mutual pairs**, before using path connectivity.

## 2. Fixed circuit with external values

Write $X$ for the intermediate word, $O$ for its all-zero origin and $f,g$ for its proposals. Let $`D^+,D^-`$ be their enabling flags. As proved in [the bank construction](banks.md#4-principal-words-flags-and-the-origin), enabled moves on legal words have enabled inverses. At $O$ only the forward move is enabled, and no enabled move enters $O$. There is one initial blank step with unchanged all-zero bank data. The primary bit $p$ is one on legal words other than $O$. The main input bits at a principal word $Z(x)$ are the input of bank $B$.

Let $J$ be the fixed binary circuit of [the read audit](banks.md#5-read-and-cost-audit), with primary inputs $X$, external truth parameters $D$ and external masked reads $r$. Its outputs include the two proposals and flags, all failure bits, use bits and the indicated control and indicator bits. It has $O(s)$ wires and constant depth. Its only gates accessing the external parameters have the forms

```math
 p\land D_j,\qquad v_i\land r_j.
```

Here $`v_i`$ is the primary use bit for the corresponding bank and gate. Each such gate has the one ordinary parent shown and one external bit. No other ordinary wire reads a source-dependent address. The truth parameters are the same for the whole instance. The masked reads may depend on the word. Write $R(X)$ for the vector of actual masked reads of its banks.

The trace at $O$ is independent of both kinds of parameters. Shift each ordinary wire by XOR with its value there, so all gates give zero on zero ordinary inputs for any external bits. In detail if a wire with parents $l,t$ has gate $h$ and the fixed shifts are $`\gamma`$, use

```math
 (a,b)\longmapsto h(a\oplus\gamma_l,b\oplus\gamma_t)\oplus\gamma_{\mathrm{out}}.
```

Primary bits are unchanged. The displayed parameter gates need no shift because their ordinary parent and output are zero at $O$. Flags and gate outputs in rules can be interpreted with a fixed inversion folded into their reader. Use levels increasing strictly along ordinary dependencies, with primary level zero. Pad the last level $d$ at least **six levels past the last actual gate**. Write $W(X;r)$ for the shifted trace with true $D$ and reads $r$, and $W(X)$ for $W(X;R(X))$. The prefix through level $j$ is $`W_j`$, with $`W_{-1}`$ empty. Empty added levels do not change the data.

For a legal step $`X\to Y`$, a changed mask disables the affected use on **both** words. An unchanged mask gives equal actual reads, even when a bank value has just changed. Hence [the guard property](banks.md#5-read-and-cost-audit) gives

```math
 W(X;R(Y))=W(X),\qquad W(Y;R(X))=W(Y). \qquad (1)
```

We will also need a converse for putative edges, proved in Section 6.

## 3. The ordinary slots

Use the slot rules from [the bounded transfer](../bit-map-cost/transfer.md#3-two-input-records), with the parameter gates just described. I specify the rules so the exceptional transitions and the read costs are explicit. The letter $C$ used for a slot here is separate from bank $C$.

Reserve a bit of activity per slot and separate storage for each of the following. In an intended vertex only the indicated slot is active, with data elsewhere zero. Reserve a variable tag $b$ in the principal slot.

| Slot | Ordinary contents |
|---|---|
| $U$ | No data |
| $C(X)$ | $W(X)$ and $b=[X=O]$ |
| $`L_j`$ | $W(X)$ and $`W_j(Y)`$ |
| $`M_j`$ | $`W_j(X)`$ and $W(Y)$ |

For every enabled $`X\to Y`$ the intended order between principal slots is

```math
 C(X)\to L_{-1}\to\cdots\to L_d\to M_d\to\cdots\to M_{-1}\to C(Y).
```

In addition use $`U\to C(O)`$. Write $`a_T`$ for the activity of slot $T$. Include a bit $`\beta_j`$ with each $`L_j`$ indicating $X=O$, specified below.

**Re-evaluation.** To refresh a trace at the receiving end, copy the primary word unless instructed otherwise. Compute each receiving nonprimary bit by its shifted gate on the corresponding sending trace, using the **sending** external registers. When adding one level the needed ordinary parents are already present. For a primary word taken from a proposal on the other trace, AND its interpreted output bit with the sending activity. This keeps inactive data zero even after a fixed inversion.

The following are simultaneous assignments to destination fields, using only the old vertex.

1. In $S$ set $`a'_U=0`$, $`a'_C=a_U\lor a_{M_{-1}}`$, $`b'=a_U`$ and refresh the trace of $C$ from the full trace of $`M_{-1}`$. In $P$ set $`a'_U=a_U\lor b`$, $`a'_C=a_{L_{-1}}`$, $`b'=a_{L_{-1}}\land\neg p(L_{-1})`$ and refresh $C$ from the full left trace of $`L_{-1}`$.
2. For $S$ into $`L_{-1}`$ use $`a_C\land D^+(C)`$ for activity and AND every trace bit of $C$ with $`D^+(C)`$ for the data. For $P$ into $`M_{-1}`$ use the same rule with $`D^-(C)`$. The tag is separate. No three-input AND is used.
3. Between consecutive slots of the same letter copy activity and refresh the retained traces. In the $L$ list, primary bits of the right trace, when present at the receiver, come from $f$ of the sender's full left trace. In the $M$ list use $g$ of the full right trace for the left primary bits. Empty traces have no fields.
4. Between $`L_d,M_d`$ copy activity and refresh both traces. Forward, copy the left primary bits and use $f$ of the left for the right primary bits. Backward, copy the right primary bits and use $g$ of the right for the left primary bits.
5. For each destination $`L_j`$ set $`\beta_j`$ in either direction to the sending slot's activity AND the negation of its left primary bit $p$. For the forward arrival from $C$ use $`a_C\land\neg p(C)`$. At $O$ this launch is enabled. At the reverse arrival from $`M_d`$ the left primary bit is present.

For each forbidden event use the three-bit veto in [the channel proof](channel.md#1-three-data-bits-and-two-consistency-checks). Forbid two activities, a stored one with its slot inactive (including tags), a failure bit in the full trace of $C$, the full left of an $L$ or the full right of an $M$, and an active $L$ or $M$ without its respective enabled flag there. Require $`\beta_j`$ to equal the negation of the left $p$ when active by the update rule and the proof below. This last statement is not an extra three-input event. All failure bits are unshifted since $O$ is legal.

## 4. Supplying parameters with one or three occurrences

### Truth bits

Use [the parameter register](../bit-single-copy/upper.md#3-printing-each-bit-at-one-place) at `6070259f2c0cbedb3c290b356ac634733b23a7e6`. Keep two pad bits set to zero by both proposals. For each source truth bit $`D_i`$ use a register $`T_i`$. Its forward table on the two pads is $`(D_i,0,0,0)`$ in order starting with row zero. Its backward rule is $`T_i\land\neg b`$, with $b$ the principal tag at the sender. On a mutual pair the receiving register is $D$. Since $`b'=a_U`$ in the forward move, the sending register is $D$ except at $U$, where it is blank. Thus the issued truth bits are used only once, even though many fixed gates can name $`T_i`$. No forward computation from the empty slot $U$ needs $D$.

### Banks and masks

Outside the slots reserve three aligned copies of $s$ wire positions each, and one mask bit per gate per bank. These are the physical banks and masks used by the channels. Each bank's two argument reads per gate have separate channels. Use orientation $S$ for both $B,C$ and $P$ for $A$. In read order let position zero be the slot just before the central crossing and position one the slot just after it. Thus for $S$ these slots are $`L_d,M_d`$, and for $P$ they are $`M_d,L_d`$. Count adjacent slots in that order with signed indices near the crossing. For each orientation call the two intermediate words in read order old and new.

Prescribe the physical bank and mask of the old word through position $-1$ and of the new word from position $0$ on. In graph order this means the following.

* At $C(X)$ use $X$ for all three. Use zeros at $U$.
* In $L$ use $X$, except for the forward banks in $`L_d`$, which already use $Y$.
* In $M$ use $Y$, except for the backward bank in $`M_d`$, which still uses $X$.

The proposal for each such bit is its own value XOR a difference wire at slot $-1$ for the read direction, and at slot $0$ in the other direction. This wire is zero when that specific slot is inactive. It is the XOR of the corresponding bits of $Y$ and $g(Y)$, available in the trace of $Y$ at both slots. These positions contain the entire computation because of the six empty levels. All other steps therefore copy, and the one required change is made in both directions.

Enforce agreement with the prescription by two-bit vetoes. For an active slot the ordinary trace has indicator wires $`(p\land\neg b_0,p\land b_0)`$ for a required bit $`b_0`$ of its bank or mask. Each forbids the wrong physical value when the indicator is one. At $`L_d`$ for the forward banks use the indicators of $Y$ from its full trace. At $`M_d`$ for the backward bank use the indicators of $g(Y)$ from the trace of $Y$. Everywhere else use the full word in that slot. The indicators are zero on inactive slots. At the zero word where $p=0$, forbid a physical one together with the principal origin tag $b$ or the corresponding left-origin tag $`\beta_j`$ for a slot selecting $X$. Forbid physical ones with $`a_U`$ as well. There is no legal $Y=O$ with incoming enable. Even before proving legality, the phase tests and definition of $`D^-`$ exclude that case on an enabled full right trace. The use of these conditions after trace reconstruction is detailed below.

### The actual reads

For each printed source argument use [one channel](channel.md) per bank. Its raw read in its assigned direction is the AND of the bank mask and the bit at the source name in the physical bank. Reserve the read bit and both indicators of Section 1 there. Only the read bit enters $J$, via the displayed use gate. The channel's reverse map has no variable address. The channel reads stay those of the old word through position $0$ and those of the new word from position $1$ on. Thus in graph order all $L$ slots have $R(X)$ and all $M$ slots have $R(Y)$.

For clarity write $u$ for the XOR of the old and new masks of this gate. From the ordinary circuit on $Y$ use $u$ and

```math
 c_* = u\land a_{\mathrm{old}}\land\mathrm{operand}_{\mathrm{old}}.
```

Here the old word in read order is $g(Y)$ for $S$ reads, and $Y$ for $P$ reads. These are fixed-position data outputs, gated by $p(Y)$ as specified in [banks.md](banks.md#5-read-and-cost-audit). On a legal step $`c_*`$ is $u$ times the old read. Indeed a retiring active mask comes from a duplicate. An activation has old mask zero.

Use three physical control bits per channel with the following values. Names in this table are local to the channel and independent of the principal tag.

| Control | At positions in read order | Value there | Elsewhere |
|---|---|---|---|
| Predicted mark of next slot | $-1,0$ | $u$ | zero |
| Predicted mark of previous slot | $1,2$ | $u$ | zero |
| Correction | $0,1$ | $`c_*`$ | zero |

Implement both directions of each control by the two-slot OR rule of [the channel interface](channel.md#3-charging-the-controls). It uses the $Y$ data wires at positions $-2$ through $3$ only. Require zero at any other active slot outside the specified support by pairwise vetoes on the activity and control. Within the support require the prescribed value by vetoes from the corresponding two indicators of $Y$. Use both consistency vetoes of the channel.

Finally, at the specific slot $0$ in read order, forbid its predicted next mark together with the use bit for this read in **either** of the two ordinary traces at that slot. Do this at slot $1$ with the predicted previous mark as well. These tests are two-input. They refer to the use bit stored in a specific slot, which vanishes when that slot is inactive. In a valid transfer both uses vanish when $u=1$. These tests ensure that even a corrupted read changing at the crossing cannot alter a gate which validates the change.

## 5. Existence of all intended paths

Use the indicated primary words and traces from the bank graph, with all inactive slot data and all veto registers zero. The ordinary rules hold by evaluation of the fixed circuit. Away from the start and the central step, the external parameter vector is the one for the full word there. Equation (1) allows the other trace and all its prefixes to be evaluated with this same vector. At the central step (1) permits both traces to be refreshed with either vector. A step copying full data at a principal slot has the required flag and the opposite step refreshes the same trace.

Physical bank changes and controls are implemented by the individual XORs and ORs above. At a mask change the read indicators vanish at positions $0,1$. At other positions they encode the read. The timing result in [channel.md](channel.md#2-timing-the-change) now gives both proposal equalities for each channel, including the one step where its physical bank has already changed and its read has yet to change. At the start all physical banks and masks are zero and the reads have their unmarked zero codes. All checks pass. Thus each enabled edge has the full indicated path, and $U$ reaches $C(O)$ with a valid reverse move.

## 6. Excluding every additional endpoint

Take an arbitrary mutual pair. No stored computation or control value is assumed correct.

### Slot order and parameter agreement

The vetoes force at most one activity per end, zero inactive data and clean channels. Activity rules give only the specified adjacent slots, or two ends with no activity. In particular a disabled launch into an empty set of activities cannot return, since the empty end has zero tag. An active $U$ has zero banks and masks by the vetoes and its ordinary outgoing data in $C$ are the zero trace with tag one. All controls there have empty support. The channel equalities, pad rules and truth register rule force the stated start pair. The reverse launch at $C(O)$ is disabled.

With no activities both ends have zero ordinary data. The ORs force zero controls, the XORs copy all banks and masks, and the channel equalities force identical unmarked codes on the two ends, including their read bits. The register $T$ is $D$ at both ends. All other fields coincide too, so only loops are possible. These loops can have arbitrary bank contents and supply no answers.

On all remaining pairs the truth registers are both $D$. For each read, [the arbitrary-pair implication](channel.md#1-three-data-bits-and-two-consistency-checks) makes its values equal unless **both** mark predictions on that oriented edge are one. By support alone this can occur only between $`L_d`$ and $`M_d`$. There the extra use vetoes force both ordinary words on both sides to ignore any differing read. This inference uses slot positions and the vetoes alone. No calculation of the correct $u$ or of a correct proposal has yet been used.

For an ordinary full trace whose primary words are identified at the two ends, refresh in both directions forces identical ordinary data equal to the shifted trace on those inputs with the available parameters. Induct on the gate level. For a parameter gate the truth bits agree, and the read bits agree or are multiplied by zero at both ends. For an ordinary gate all parents have already been forced. When one direction copies and the other refreshes, the copy gives equality and the same induction applies. This proof also works for partial traces of adjacent levels once their primary inputs are determined.

### Steps away from the crossing

Within $L$ the left primary words agree, so the left trace is forced. Within $M$ the analogous conclusion holds for the right trace. Between a principal slot and $`L_{-1}`$ or $`M_{-1}`$ the corresponding launch must be enabled by activity, so the copy and refresh argument forces the full trace. The full word in all these cases passes the syntax tests. In particular a legal phase with $p=0$ must have the form $O$. The tag $`\beta_j`$ on an $L$ is computed from the same primary $p$ at the other end, using that end's activity. The principal tag on an edge into $`L_{-1}`$ is likewise forced by the reverse move. On an edge out of $`M_{-1}`$ the principal tag is zero and the full word has incoming enable, excluding $O$. These statements use only the primary word, the fixed phase tests and the enabled rules.

In read order the **sender** of each of these noncentral steps has the physical bank and mask of this common full word. Indeed on the $L$ side the sender uses $X$ for a forward read since it cannot be $`L_d`$ in the forward direction on such a step. It also uses $X$ for a backward read throughout $L$. The $M$ side is symmetric, and a principal slot always uses its own word. The indicator vetoes on the forced full trace certify these copies when $p=1$. The forced origin tags certify the zero case. Hence the addressed value on the step gives the true read vector of the full word. Agreement gives it at both ends.

The full trace therefore passes **all** bank checks with correct parameters. Its enabled move determines the unique legal other word across the simulated intermediate edge. In $L$ the right primary bits where present are exactly $f(X)$, and in $M$ the left ones are $g(Y)$. The partial traces follow by level induction, using (1). This also accounts for the step between an empty prefix and primary level zero. All indicators and controls near the crossing are now forced by their correct $Y$ trace, including any receiver using an advanced bank copy. Outside the control window the support tests force zeros. The channel equations fix both indicator bits at each end. Thus these pairs lie on the intended paths with exactly the prescribed data.

### Central crossing

The forward copy identifies the left primary words and the backward copy identifies the right primary words. By the agreement argument both traces are exact for the supplied parameters on both sides. The remaining primary equations are $Y=f(X)$ and $X=g(Y)$ with these parameters. Both full words pass the syntax tests, and the flags are enabled. In particular the right word has $p=1$.

Now both sets of bank indicators used for the raw reads come from this right trace. In the forward read direction the bank at $`L_d`$ is that of $Y$. In the backward read direction the bank at $`M_d`$ is that of $g(Y)=X$. Thus each raw read supplies exactly the actual value on the new side in read order. We still have to justify the old side.

* For an unchanged mask, the actual masked values agree by the [syntactic update audit](banks.md#5-read-and-cost-audit). This uses only the prescribed move and its wire positions, including the earlier-name restriction. The indicator vetoes from $Y$ force $u=0$ in the mark controls for that read. Hence the physical reads agree and both are correct.
* For a changed mask, the same audit forces the use bits at both words to be zero. Both traces are independent of that read.

It follows that **all used parameters** are correct. Replacing every unused read by its actual value preserves both complete traces, all tests and both proposals. Thus we have a genuine legal move of the bank graph. In particular its duplicate operand bits are correct. Only now use the correction for changed masks. The controls give both marks and $`c_*`$ is the actual old value. The channel's reverse equation forces the remaining old read even though the ordinary trace did not need it. The indicator bits, controls, bank copies and origin tags are now unique on both ends. This proves exhaustiveness at the crossing without inferring correct read values from a computation that was itself using unverified changing reads.

## 7. Source, width and printed positions

Before final normalization, the vertex $U$ has its single activity, zero bank data, masks, reads, controls, pads and truth register, and the unmarked zero codes $(0,1,0)$ for all channels. Its other data are zero. This fixed vector is independent of the instance. The predecessor map fixes it by direct substitution, including the indicator in each channel. Conjugate both proposals by XOR with this vector. Only the $U$ activity and the zero indicators are flipped. The source is now physical zero and its nonzero successor returns. Put the input bits of the centre bank in the principal slot first, in the original order. Conjugation leaves them untouched.

By Sections 5 and 6 the ordinary graph subdivides each enabled bank move, adds the edge into $C(O)$ and otherwise has only additional isolated labels or loops. The word $C(O)$ is internal. By the bank proof every nonzero answer is exactly the normalized $C(Z(x))$ for an original nonzero answer $x$. The direction and all $n$ label bits are preserved there. This concerns the mathematical correspondence. The projection does not have to compute an embedded vertex.

There are constantly many slots, each holding $O(s)$ bits. Additional registers, per-coordinate tests and the veto triples cost $O(s)$ too. Pairwise exclusions between activities cost a constant. One per data bit per slot or per control per slot is still linear. Reserve three aligned intervals of length $s$ for the external banks, one per bank, with the wire values in circuit order. Place all other fields outside these intervals. Use fixed padding for any unused arguments or data, setting spare data bits to zero in both directions. Choose a fixed sufficiently large power of two $`C_0`$ and pad the total width to $`m=C_0s`$. The factor can be chosen by summing the constant template sizes. Equivalently lay out the first block of nonbank fields, round its length to a multiple of $s$, append the three intervals and pad to the next power of two. All field counts depend only on $s,n$.

| Source position | Variable target fields | Number of copies |
|---|---|---|
| Bit in one argument name | Low part of the aligned raw-read name, once in $P$ for $A$ and once in $S$ for each of $B,C$ | 3 |
| One truth bit | Row zero of its $S$ register on the two pads | 1 |

The high parts of the names are fixed. Even two equal arguments are printed through separate channels. The variable truth row and raw-read records touch none of the normalized bits. All other target bits are fixed by the layout, including the references to the physical parameter registers. Counting before any promise restriction gives $(s-n)(6k+4)$ literal slots, with the rest of the $N$ bits constant. Hence $m=O(s)$, $w=k+O(1)$ and $`N=\Theta(L)`$. The number of target records allowed to read a particular vertex coordinate is unrestricted. It is a different count from repeated use of a position in the input description.

For uniformity use fixed templates over banks, gate positions, bit positions, levels and phase codes. The phase list and depths have constant size. Unary clocks, boundary tests, comparison checks and additional outputs are indexed by counters. No template is chosen according to the address or table data. The fixed shifts at $O$ can be found by expanding constant-depth gates with zero external values. Field offsets and padding can be recomputed by enumeration. A log-space printer therefore lists constants or source positions for every output bit. Even repeated scans of the input to retrieve each literal cost polynomial time. The same is true if the printer is given only length initially, since the ranges for successive powers of two are disjoint with $`n\le s/3`$. Extra work or storage of a separator on the explicit output is charged separately.

## 8. What transfers under uniqueness

The image has exactly one answer whenever the source does. The target path may be much longer, and the proof permits extra loops. Neither path length nor the absence of other components is an output requirement. The original three-bit examples force target width at least $(3/2-o(1))s$ under the [earlier bound](../bit-promised-copies/promise.md#width-labels-and-occurrences-under-uniqueness), even if only the colour is required. The [eight-edge comparison](eight.md) gives the same lower bound from four-bit labels with one fixed path length. The construction achieves order $s$ without using either small label width as a promise. It leaves open the optimum constant in the width and in the expansion $N/L$.

For any separator of the explicit target descriptions, substitute the printed constants and literals in its input. On promised ordered pairs the answer is exact. With free constants and input fan-out a Boolean circuit retains its ordinary gate bound. Each source name bit feeds three input positions, and each truth bit feeds one. If positions instead have a limit on uses, account for the sum of the uses of their copies. For example a bound of $b$ observations per target position gives at most $3b$ per source position without caching. No target observation, including one of the helpers or wiring names, requires more than a single source probe. These are upper bounds for a particular transfer.

An arbitrary separator can inspect the description directly, share intermediate computations and choose its mixed answers freely. Neither the old lower bound nor this construction forces such a separator to build an image graph or to repeat data. In particular, optimality of the three-copy budget for exact projections does not settle the unrestricted decision obligation. A further decision within this model is whether the leading cost $N=(3+o(1))L$ is attainable. That would leave only $o(L)$ slots for constants after charging the near-total three uses on the hard lengths.

## 9. Reproduction and verification boundary

Run `python3 -B replay.py` here. [The script](replay.py) runs three Python checks and builds the Lean 4.19.0 modules in a temporary directory. All are author checks.

* [Channel.lean](Channel.lean) and [channel_check.py](channel_check.py) verify the one-read rule, including forged data and a necessary consistency test. See [the single-name proof](channel.md#4-verification-and-comparison) for the axioms and the finite adverse cases.
* [Banks.lean](Banks.lean) and [banks_check.py](banks_check.py) check the transfer stages, gate-order condition and intended paths. The [bank checks](banks.md#6-checks) report the scope and axioms, including the loops and changes that require a nonzero correction.
* [Crossing.lean](Crossing.lean) proves `refresh` for a topologically ordered sequence with adjacent prefix cuts or one full copy direction, given common effective gates. The level type is arbitrary, so a level can hold all its bit positions together. Theorems `support` and `combine` check the overlap of the two mark predictions and the two-slot OR rule in both directions. Theorem `precheck` derives agreement of the two guarded inputs from the channel equations and use vetoes before assuming syntax. Theorems `effective` and `restore_all` verify the logical order in Section 6 for any index set with a separate direction per read. They assume the derived syntax conditions and the raw read on the new side. The correction premise is explicitly conditional on actual legality. The reported axioms are `propext` and `Quot.sound` for `refresh`, `support` and `combine`, `propext` for `precheck`, and `propext`, `Classical.choice` and `Quot.sound` for the last two.
* [overlay.py](overlay.py) instantiates the actual two-input records of the channels, physical bank and mask updates, correction and timing controls, and truth registers at an eight-wire test size. It flips each of the 60 source bits separately **before** imposing any source restriction. There are 36 positions with three copies and 24 with one, using 132 distinct literal slots. The script checks 3,411,072 individual record outputs in 6,048 paired steps, with repeated arguments, changes in both directions and transfers of equal as well as different records. It supplies the appropriate ordinary slot signals at the interface. It does not construct the entire fixed circuit or verify the veto layer.
* [Eight.lean](Eight.lean) checks the [separate lower-bound control](eight.md), including isolation outside the four displayed paths. This lower bound is not needed for the upper construction.

The full compilation, correspondence of every valid pair to a legal edge, uniform layout and asymptotic counts are handwritten. A useful independent check is to try a forged pair at the physical bank change **one step before** the read changes, and a central pair with an incorrect old operand, checking whether any gate can see that operand before the duplicate was certified.

## 10. Attribution and search limits

This continues my earlier work on [bounded repetition](../bit-map-cost/transfer.md), [printing parameters once](../bit-single-copy/upper.md), [the two-copy incidence obstruction](../bit-two-copies/two.md) at `5ec85498ff1129683dca7d371d44de50a50c6653` and [the promise obstruction](../bit-promised-copies/promise.md). My initial prediction here was that three evaluations with one guarded check each could suffice. The failure of a plain copy back at a changed read is why the construction needs both the duplicate stages and the timing controls.

[Rubinstein, v2, Definition 5.1 and Theorem 5.2](https://arxiv.org/pdf/1606.04550v2#page=22) gives a linear-time reduction to a local problem with validity tests. [Liao, Sotiraki and Zampetakis, v1, Section 3.2 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11) give constant-locality exact search completeness. [Lee, 16 December 2026, Lemmas 3.1, 3.3, 3.4 and Theorem 4.1(1b)](https://zenodo.org/records/25293698/files/Main.pdf#page=9) gives locality two, a quadratic width guarantee and an exact correspondence. The vetoes, shift, re-evaluation and idea of building and erasing partial records are prior methods. [Bollig and Wegener, TR95-042, Definition 4 and Theorem 1](https://eccc.weizmann.ac.il/report/1995/042/download/#page=5) study the effect of projection multiplicity for decision diagrams. These comparisons do not supply the simultaneous printed occurrence and width bounds proved here. The proposed new step is to share exactly three physical name fields across all stages, using the one-directional reads and restoring the departing value without querying the address again. No external completeness theorem is a premise.

On 29 December 2026 UTC I searched the program, historical and semantic indexes and academic graph for exact end of line, low locality, bounded projection multiplicity, partial traces and reversible computation. I checked primary statements, using the cached text for Lee and the ECCC text from the earlier comparison. The history index was stale and external access intermittent. The local S2AG CS slice is dated 10 November 2026, the arXiv metadata includes updates through 25 December, and the Crossref-to-arXiv slice dates to July 2026. The Rubinstein preprint and [SIGecom DOI](https://doi.org/10.1145/3055589.3055596) resolve together, with 104 incoming matches in S2AG and one in Crossref, possibly overlapping. The [FOCS DOI](https://doi.org/10.1109/FOCS.2016.35) did not resolve separately. The December records had no resolved citation neighbourhoods. Neither the [conference](https://doi.org/10.1007/3-540-60922-9_40) nor [journal](https://doi.org/10.1006/inco.1998.2710) record for Bollig and Wegener had local citation neighbours. No outgoing matches appeared on these checks. Priority remains open.
