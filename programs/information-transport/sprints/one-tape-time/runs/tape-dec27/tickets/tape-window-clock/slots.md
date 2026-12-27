# Physical slots and a single marked visit chain

Use [the record model](records.md), including the cap $r$ on distinct reference histories and no bound on the number of supporting donors. A single finite table independent of all parameters suffices. The preparation has $O(s)$ contiguous bits. With no clock the time and extent bounds are

```math
T=O(Ns^4J),\qquad H=O(s^3J). \qquad (1)
```

With donor steps labeled by bins of length $L$, and reference cuts still selected by port or cursor, we can instead achieve

```math
T=O(Ns^4 F),\qquad H=O(s^3 F),\qquad F=\min\{J,\sqrt{ML}\}. \qquad (2)
```

These are universal bounds on exact closure of the supplied positive histories. They hold for control alone, cell alone, and both together. Only choosing a common initial string is free. The input length, catalogue, reference cap and, in (2), bin width are fixed before making that choice. All subsequent operations are deterministic and charged.

## One plateau per bit

Let $`b=16(1+\lceil h\rceil+\lceil\log_2(N+1)\rceil)`$, $`W=b+1`$. Call a prefix live if some catalogue word extends it. Use the small nondivisor lemma [WindowSwitch.small](../tape-window-switch/Switch.lean) at `b662246dc2d4147d957cd72e06741aca34567fe9`. A positive integer at most $`2^K`$ has a nondivisor between two and $`4(K+1)`$. Multiply the positive binary-value differences of all distinct live prefixes at equal lengths. The empty product is one. The product has at most $`NM^2`$ factors below or equal to $`2^N`$. A nondivisor $`m\le4(N^2M^2+1)`$ therefore separates all live prefixes at every common length by their residues. Keep $m$ in the preparation.

Test length with a prepared counter for $N$. Read one real bit $u$ and advance the input once, then hold it fixed throughout all tests and the update. In batch $i$, $`1\le i\le N`$, the cursor is $i$, counted from zero. Protect the $W$-bit string representing $`x=2a+u`$, where $a$ is the $b$-bit residue of the previous prefix, initially zero. The pair remains unchanged. After all tests return to the origin and update $a$ to $`x\bmod m`$. After the last batch accept exactly if the end marker is exposed. Reject an early marker as well. This accepts all length-$N$ inputs.

Every legal accepting replay is the actual run of this machine on its own word, by determinism. During batch $i$ every reference and donor with that cursor has the same batch index when carrying out protected tests. No other batch uses that cursor during its tests. A reference cut may lie before or after the tests anywhere on that plateau. All protected marks are zero there outside their designated intervals. In particular the last cursor, on the persistent end marker, has just one batch, even through the final answer. There are no resets of the reference budget inside a plateau.

## The rows to be tested

A row consists of a trial function $f$ and a value $v$. It is active if $`f(x)=v`$. For each batch we need that if a candidate pair differs from all the reference pairs, some row is active for it and inactive on the whole pool. We use two previously established families.

1. **Small cap.** Put $`D=4(Wr+1)`$. For each $`2\le q\le D`$ test the residue modulo $q$ against every $`0\le v\lt q`$. For a pool of at most $r$ pairs $y$ distinct from the target, apply the same nondivisor lemma to the product of the positive differences in absolute value. It is at most $`2^{Wr}`$. Some $q$ avoids all equalities and the target's value gives the separating row. This gives $`O(s^2r^2)`$ rows. See also [WindowSwitch.separate](../tape-window-switch/Switch.lean).
2. **Whole catalogue.** Use the [prepared walk](../tape-window-switch/saturation.md) at the same revision with pair length $W$ and at most $N$ batches. There are $O(s)$ trials and $`V=2^{\lceil h\rceil+6}=O(M)`$ values per trial. For each batch and **every** possible pair $x$, one trial distinguishes it from every different supplied pair at once. This stronger statement will be used in the binned construction.

For clarity, the walk uses a seed of $`W+\log_2 V-1`$ bits for successive inner products modulo two against overlapping windows of length $W$ of that seed. For a fixed nonzero difference the last differing coordinate supplies a fresh independent seed bit at each successive output. At most $`M/V\le1/64`$ of the seeds collide with some different supplied pair for a given target and batch. Pad the seed to even length and use the eight moves, including inverses, specified in the linked proof. For the normalized walk the needed upper eigenvalue bound on the complement of constants is $`5\sqrt{2}/8`$, by [Hoory, Linial and Wigderson, Theorem 8.2](https://www.ias.edu/sites/default/files/math/csdm/05-06/shoory_expander_graphs_and_their_applications.pdf#page=69). This external spectral result is used for the whole-catalogue family only.

The transition matrix restricted to any such bad set has norm at most $`1/64+5\sqrt{2}/8\lt15/16`$. Indeed the squared constant component of a unit vector supported there is at most the density. Nonnegative entries let one bound the absolute quadratic form by using the absolute values of the coordinates. Thus a uniform start followed by $t$ random moves stays bad with probability at most $`(15/16)^t`$. Choose $`t=16(W+\lceil\log_2(N+1)\rceil+1)`$ and take the union bound over $`N2^W`$ demands. One walk works simultaneously. Its initial vertex and three bits per move cost $O(s)$ bits, even though explicitly listing the seeds could cost more. Use the same walk at every cursor. This argument needs no random choices in execution.

For (1) use the first family if $`r^2\le M`$ and the second otherwise. Enumerating *all* values gives a publicly fixed list of $`C=O(s^2J)`$ rows.

## Put each row in its own place

Use an interval of $`B=\Theta(s)`$ logical cells on a constant number of movable tracks. It contains the copied pair, parameters, all loop counters, scratch and the current trial data. Keep the original update data at the origin on other tracks. One physical bit per logical cell on a separate stationary track is reserved for marks. Number the rows from zero. Set the interval's left edge for row $j$ to

```math
p_j=(B+2)j .
```

Move there by successive single-cell shifts from the preceding row. Each measurement fits entirely within that row's disjoint interval, including its binary simulation. The marks do not move with the interval.

At each row compare the output to its value. In the active case write a one at the physical mark bit of the first logical cell, exactly once. Make a list of $W$ measured full scans. In scan $l$ retain the active flag and digit $l$ of the pair in disjoint finite control states, with a separate measured phase including all internal microsteps. Each such scan reads every copied pair bit and visits the mark bit. Use fixed fetch, return and index passes. All visits preserve the mark. After the list write zero back exactly once. Inactive rows run the same passes at the same speed with disjoint inactive states and the mark always zero. No step elsewhere uses the active measured states. Every visit to a mark bit during movement, updates and other work writes it back identically. Thus at each physical position there can be at most one run of ones per cursor.

## Why an untimed donor cannot change the pair

If a reference already carries the candidate pair it witnesses the batch. Otherwise take a separating row as above.

**Control rule alone.** At every internal cut of one full active measured scan no reference can match the port. At this cursor active measured states at this position require this very row. Those states are absent on the entire reference pool there. Hence consecutive supporting steps within the scan must be consecutive actual steps of one history, even if an occurrence could have been used earlier. Use a dedicated start phase at the first step of each measured scan, and include the whole scan in this argument. That start phase and location force the supporting segment to start at a measured scan in this row. The donor may use a different scan number, which is harmless because **every** such scan reads the full pair in the same order. Equality of the step reads gives the entire donor pair.

**Cell rule alone.** Consider the actual physical visits to the designated mark bit from the write changing zero to one through the write changing one to zero, including both. Every intervening transfer has value one. The closed cursor interval is the singleton containing the batch cursor. No reference has one in this cell at any cut with this cursor. Hence the supporting visits must be consecutive visits to this cell on one path in order, through the entire chain. Include every extra visit from turns, fetching and binary simulation. The opening zero-to-one step occurs at this bit only once on that donor at this cursor. It anchors the first visit. All active lists have the same relative visits, so the sequence cannot start later or slide to an unrelated scan. At the designated visit of scan $l$ the donor state contains digit $l$, and matches the replay state. This yields the whole pair despite unrestricted control changes in between. Sparse visits, even with arbitrarily many intervening steps, do not provide a permissible cut. End the chain at the clearing write, before any subsequent reuse of the bit.

Both arguments are internal to the protected part of one plateau. They permit different supporting occurrences everywhere that is not used by the argument. The conjunction follows immediately. No absolute timing has been invoked.
## How to spend the step bins

Additional bin constraints can only remove assemblies, so (1) remains available. For the improvement when $`ML\le J^2`$, use just the whole-catalogue walk. Here $`L\le M`$, so its encoding fits within $O(s)$ bits. There is no need to store an arbitrarily large $L$ in the other branch. Let $R$ be the least power of two at least $`\sqrt{VL}`$. Then $`1\le R\le V`$. For a trial with output $f(x)$ write

```math
f(x)=u'R+v',\qquad 0\le v'\lt R,\qquad 0\le u'\lt V/R .
```

From the origin move the interval to displacement $v'$ in exactly $R$ shift iterations, using stationary iterations after arrival. Run $`V/R`$ slots there. Each slot starts with a guard lasting at least $L$ physical steps, using a fixed number of complete sweeps per countdown tick. Only slot $u'$ is active. Use a dedicated active step at the first bit of the interval at one fixed relative point in that slot. No other phase uses this step's state. Run identical loops and turns on inactive slots with disjoint inactive states. Return to the origin in exactly $R$ shift iterations before the next trial. No knowledge of the bin boundaries is needed.

All paths, including a legal replay on an unknown word, start the trials and slots simultaneously. Any two different slots, even of different trials, have their dedicated steps at least $L$ physical steps apart. Their bins are therefore different. Matching the before port of the replay's dedicated active step forces the supporting occurrence to belong to this same trial and slot and to have exactly the same displacement. It must be active. Thus its trial output equals $f(x)$. Against a pair absent from all supplied paths in this batch, there is a walk trial separating it from **every** supplied pair. Its dedicated step could have no supporting occurrence. Hence every legal replay has a supplied witness for the pair. Neither link restriction is needed in this branch.

The two uses of time differ. In the serial schedule a whole scan or one chain of visits must keep its donor. Here a single step has incompatible donors when the pair is missing. Replacing the whole-catalogue trial by a test that only separates from the reference pool would leave all other step donors available.

## Prefix argument and iteration

Induct from the empty prefix. The previous replay prefix is live. Its residue in the witnessed pair equals that of the donor prefix of the same length, also live. The prefixes must agree. The incoming bit agrees by the other component of the pair, so the extended prefix is live. At the last cursor, the replay word belongs to the supply. If a subsupply is used, carry out the same induction for liveness within it. The modulus and trial properties restrict to any such subsupply. Since the start and table are deterministic, the entire run including every stall and write is the supplied one. Adding earlier assemblies as donors or references therefore changes nothing in any finite iteration.

## Uniform local implementation

The layouts above are logical descriptions of one fixed binary table. The following details price all control work.

1. Store delimiters, flags, loop fields and prepared parameters on constantly many tracks of length $`B=\Theta(s)`$. The fixed table reads only the current symbols and state. Copy the counters, pair and needed parameters onto movable tracks, keeping stationary originals at the origin. Unused cells beyond the initial interval are zero. The row number, product of sizes, return distance and total extent each have $O(s)$ **bits**, even when the extent itself is exponential. Use full sweeps for a binary increment, comparison, copy or decrement. To fetch or place individual digits use one-hot position flags, allowing $`O(B^2)`$ for an entire register transfer.
2. For a prefix or row residue, feed binary digits in order by sweeps. A double plus bit, trial subtraction and return selection by the borrow implement each modular step. An extra high bit suffices. A complete residue costs $`O(B^2)`$. For the walk, copy the seed to a shift register, sweep to accumulate one inner product in finite control, then shift by one. All output bits together cost $`O(B^2)`$. The walk moves are modular shifted adds or subtracts on two fixed-width fields, also within that bound. Iterating over seeds uses a copy of the prepared move list. All loops are padded to data-independent lengths.
3. With the interval's left endpoint as home, a right shift streams the movable tracks one cell right with a one-symbol buffer, leaves zero at the old first cell, deposits the final symbol and comes back to the new first cell. A left shift goes to the last cell first and reverses the operation. Shift left only at positive displacement. A stationary iteration goes out and back, with extra stays equalizing durations. Counter operations take full traversals before each shift. Each iteration costs $O(B)$ steps including these traversals. A distance register moves with the data. Increment it on the outward serial passes and decrement it to zero on return. In the binned variant use a separate loop counter for the public $R$ iterations. Only movable tracks shift and no marker is ever copied. The [earlier implementation](../tape-window-switch/motion.py) gives single-cell transitions for the equal-duration branches.
4. The row comparison, calls to the $W$ full scans and the fetching and return passes cost $`O(B^2)`$ per row. Use one fixed block of physical bits per logical cell. Hold a block in finite control, rewrite in place and move to the next block start, padding every direction to equal time. Retain the measured state components throughout all internal microsteps. Rewrite the mark bit unchanged at all intermediate visits, with one designated physical transition for setting and one for clearing. The first scan step, measured states, active slot step and all other phases have separate control states as needed. Input advance occurs only at the designated final microstep of collection. Clear the returning movable tracks at the origin. Test the length and update with the same bounded sweeps on every length-$N$ word.
5. The serial enumeration pays $`2(C-1)(B+2)`$ actual one-cell shifts per batch, counting the trip home. It uses $`O(BC)`$ cells and $`O(B^2 C)`$ steps per batch, giving (1). In the binned variant each trial pays $`2R`$ shift iterations, $`V/R`$ slots, and $L$ guard ticks per slot. Even allowing $`O(B^2)`$ steps per tick, time for $N$ batches of $O(s)$ trials is

```math
O\left(Ns^3\left(R+\frac{VL}{R}\right)\right)
=O(Ns^3\sqrt{ML}).
```

Extent for this branch is $`O(s+R)`$. Choosing the branch by a prepared mode bit proves (2). More generally any dyadic $`1\le R\le V`$ gives the displayed tradeoff before optimization when $L$ fits. This construction supplies one Boolean decision on completion. Its step and cursor records contain no test for unsupplied words.
