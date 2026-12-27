# From checked words to accepting branches at one exact time

CLOCK · converse to [the indexed forward maps](forward.md) · 27 December 2026 UTC · candidate

**Yes, including early acceptance.** Guess every internal position exactly once, including any untouched suffix. An accepting branch must finish these guesses before signaling success to the timer. This changes the multiplicity of a partial simulation and leaves existence unchanged.

## Claim

Fix an arbitrary deterministic binary two-head automaton $A$ of the [stated type](forward.md). For the checked convention a requested move right at the right marker stays there. A loop rejects. For length $m$, test distance at **every** configuration of this very run, including both markers and the accepting configuration. Write $`W(m)`$ for the number of words passing both acceptance and this test. Use either of the following checks.

* A fixed root cap $`\lfloor m^{1/d}\rfloor`$, $`d\ge2`$. The construction also handles a fixed positive multiplier and the original [shifted and rounded square root](../../../../../../TWO-HEADS.md). The target counts all accepting histories without a tape restriction.
* A cap $`c_0L(m)^2`$ with $`L(u)=\lceil\log_2(u+2)\rceil`$ and fixed positive integer $`c_0`$. All accepting histories of the constructed blank machine use **at most** $`L(t)^2`$ visited cells per tape at their actual time $t$. Thus even a specified target multiplier one suffices.

There is an effective fixed blank one-sided multitape machine $B$ and one strictly increasing, polynomially bounded unary map $T$, polynomial-time computable including output, such that the count of legal indexed accepting histories of $B$ at time $t$ is $`W(m)`$ if $`t=T(m)`$, and zero if $t$ is outside the image. The word and history determine each other in polynomial time for the fixed description. This also applies on the promise since every accepted word of a promised automaton passes its cap test.

## Supplying exactly the right choices

On binary $`N=m+1`$, use the named-head interval of [SYNTAX](../logic-syntax/windows.md) at `d82e3f1942a550a52b7d4d6df2f439d3c0711b50`. Keep the state, both positions, and the closed interval from the minimum to the maximum, initially just the left marker at position zero. Determine the next state and both moves by the finite table. Check the new gap before allocating extra space, including on a terminal move. If compliant, retain every position in the overlap in the same order. The new minimum and maximum are each unchanged or greater by one. The following rules also apply on a swap of which head leads.

1. A new right endpoint beyond the previous maximum exposes at most one cell. Use the fixed right marker at $`m+1`$. At internal positions branch once into distinct bit choices zero and one. Never guess again for a retained cell. When the interval moves from a singleton to a disjoint singleton there is no retained cell.
2. Test halting with the updated positions. Even a newly reached bit on the last move is included in this choice convention. Also test the initial state before any simulation step. Allow at most $`|Q|(m+2)^2`$ steps for state set $Q$, testing a possible halt at the limit. Reject a violation, rejection or timeout. For any fixed completion, a repeated state and pair of positions cannot lead to a later first halt by determinism.
3. At an accepting halt let $`u=\min(m,\max(x_1,x_2))`$. Branch once per remaining bit, in order from $`u+1`$ through $m$, discarding each after its choice. Use two **indexed** alternatives even when the effect on persistent storage is the same. They can enter two distinct finite states and rejoin deterministically. Signal success only at the end. All other operations have one possible instruction for each actual read tuple.

The exposed internal cells are exactly positions one through $u$. Discarded cells can never be read again. The guessed sequence completed in step 3 is therefore a single word of length $m$. On this word, induction on simulated steps gives exactly the recorded symbols and moves. Conversely a passing word prescribes every guess on its unique run and during completion. There is no guessing of positions, stopping time, moves or unused fields.

The observation here is a **sequence of choices**, even when two simulations reach the same stored configuration. If an accepting transcript records its $u$ prefix bits, it contributes $`2^{m-u}`$ words. The sets of completions are disjoint because a shared completion would follow the same deterministic sequence of requests until halt. Thus

```math
W(m)=\sum_{\text{accepting prefix transcripts }p}2^{m-|p|}.
```

An immediate accept has one empty transcript and $`2^m`$ words, including one at zero. A test of just the first bit with acceptance on one has $`2^{m-1}`$ words for $`m\ge1`$. A machine advancing both heads together to EOF while ignoring every bit may have only one final configuration, yet $`2^m`$ distinct choice sequences before suffix completion. Merging states as for reachability loses this information unless incoming multiplicities are added.

For $`j=L(m)`$, ordinary binary position, step, gap and suffix counters need $`O_A(j)`$ cells. Compute integer roots by bounded arithmetic, or compare the powered gap to the relevant integer threshold. The interval at the squared-logarithmic cap has length at most $`c_0 j^2+1`$. Implement it by shifting on a bounded prefix at the origin, so moving the simulated heads never causes the real storage to march right. Copying may use a second such tape. Charge origins, markers, the binary input and terminal moves. There are effective integers $`K,a\ge1`$ bounding time on every branch by $`K(m+2)^a`$ and, in this case, cells per tape by $`Kj^2`$. For example each simulated step needs only bounded scans, shifts and elementary arithmetic on these prefixes. Bounding their lengths by a fixed multiple of $`(m+2)^2`$, multiplying the resulting polynomial by the configuration bound and including suffix completion gives a computable time bound. The fixed-root case also takes polynomial time, with no square-logarithmic space requirement. None of these constants comes from an inspector.

## Synchronizing without adding choices

Use the [two-stage timer](../logic-clock-square/transfer.md#exact-return-from-checked-lengths) at `3352be8b3eb7c38c18ca76192e0b9983cd5e2000`. Choose a fixed positive integer $e$ with

```math
e\ge a+\lceil\log_2(K+1)\rceil,\qquad
e^2\ge\max(K,3),\qquad
T(m)=2j+3+(2j+2)\big(2^{ej}+m+1\big).
```

* Write the left markers of two blank tapes and move right. In one transition per bit guess the **same** positive numeral $N$ on both tapes, low bit first, advancing right. Tag the first digit. There is one way to end it, allowed only after writing a one. Write the right markers, move left over the digits and spend a stationary step at the left marker. This takes $`2j+3`$ steps. Guessing bits forever never accepts. Since the high bit is one, every $`m\ge0`$ has one and only one such choice sequence, including $`m=0`$ with numeral one.
* One tape is the simulator input. On the other, use $j$ additional zero fields each of $e$ bits, one per digit cell. Each sweep moves right from the left marker, performs one low-to-high pass over the digits, reverses at the right marker and returns across all digits. The first-digit tag ends the sweep on the final leftward step. Cost is $`2j+2`$ even if carry clears early. Increment the fields in radix $`2^e`$ until the first overflow, including its full return. This takes $`2^{ej}`$ sweeps.
* In parallel, one simulator step per timer step on disjoint tapes suffices since $`2^j\ge m+2`$ and $`2^{ej}\gt K(m+2)^a`$. Latch success only after completing the raw word, and idle deterministically on halt. Pair each simulator choice with its **unique** simultaneous timer action. The latch and waiting states are nonaccepting. In the second stage use equal-duration sweeps to subtract one from the original numeral field down to zero. A flag tests whether any new numeral bit is nonzero. This consumes exactly $`m+1`$ sweeps. Only on the final leftward transition accept if the bit was latched, otherwise reject. There is exactly one stop there.

The seed overhead and sweep duration are nondecreasing and the number of sweeps is strictly increasing. Hence $T$ is strictly increasing. Since $`2^j\le2(m+1)`$, integer evaluation and unary writing cost polynomial time. For the square-logarithmic case each extra tape visits at most $`j+2\le3j^2`$ cells, and

```math
T(m)\ge 2^{ej},\qquad
\max(K,3)j^2\le (ej)^2\le L(T(m))^2.
```

This pays for the entire computation, including initial cells and moves onto markers. The clock determines the actual accepting time independently of how early the automaton halted. Every accepting branch is eligible in the claimed model. No branch can accept during setup, simulation, waiting, or a premature countdown.

## Inverse witnesses and verification

Given a passing word, write its unique seed choices, simulate the product transition by transition with fresh requests answered by that word, and output the full indexed history through the forced halt. Conversely validate an accepting history, read the seed and concatenate exactly the branch labels on fresh positions and suffix steps. Ignore deterministic steps and the seed when constructing the raw word. On valid inputs these operations are inverse because signal time, all extra tape symbols and the waiting behavior are deterministic once the word and length have been supplied. There is no spurious time even if a smaller length and an early halt would have left ample budget. Work is polynomial per fixed description in the supplied witness and unary size. In particular $`m\le T(m)`$.

From `lean/` run `~/.elan/bin/lean -t0 -DwarningAsError=true` separately with the repository path of each file prefixed by `../`. Under Lean 4.19.0 all printed axioms were subsets of `propext`, `Classical.choice` and `Quot.sound`.

* [Choices.lean](Choices.lean) models a finite deterministic request tree with binary branches. `multiplicity` proves each raw word occurs in the list of completed branches exactly once if accepted at that length, and zero times otherwise. `suffix` and `transcript_weight` verify the power-of-two and sum rules. The tree is a proof abstraction of the bounded simulation, never a data structure stored by the machine.
* [Return.lean](Return.lean) verifies existence, uniqueness and bit length of the legal seed, strictness and the unit space calculation. The implementation of the sweeps, simulator, time majorant, correspondence to the tree and witness translations are hand arguments.
* From here run `python3 -B returns.py`. The [checks](returns.py) use [the explicit word evaluator](../../../../../../heads.py) at `799d9e9d8cf77f11fb5fb9f94508e085781276d3`, [interval examples](../logic-syntax/windows.py) and [the original sweep simulator](../logic-clock-square/sweeps.py) from the pins above. Counters over completed branch labels and direct enumeration agreed on 1,020 machine, length and cap combinations with 9,665 accepted words counted across cases. The suite checks 63 canonical and 64 invalid seeds, 436 sweep and latch boundaries and 914 timed accepting branches including 254 immediate halts across two caps. The last check uses abstract signal times, with a tick per simulated transition and completion bit plus one. It tests the product interface independently of any particular multitape implementation cost.

The earlier review covered only the forward square construction. The count-preserving return and its space claim need independent review.
