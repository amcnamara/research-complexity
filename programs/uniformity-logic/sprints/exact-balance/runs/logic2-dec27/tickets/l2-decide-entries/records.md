# A counted word can check one piece of a longer run

DECIDE · [Decision](../../../../../../OBLIGATIONS.md) · [Address task and model (1)–(3)](access.md) · candidate for review

**Obstruction at the pooled time.** No fixed routine satisfying the following bounds can guarantee even [the isolated slot property (2)](access.md#a-sufficient-weaker-relation) for all sufficiently large qualifying inputs. This includes [single-valued access (22)](https://github.com/amcnamara/research-complexity/blob/76e00e69ac62c920e52badf9cff96e41f357bd50/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-high/addresses.md#a-paid-positive-transfer-with-changed-questions), with unsorted entries, repetitions and an unrestricted number of paths for the same value. Assume on each such input, uniformly for all slots and branches,

```math
 \text{time }O(N^{3/2}),\qquad
 \text{work cells }O(N^s),\qquad
 \text{binary choices }O(N^b),\qquad
 0\le s\lt 1/40,\qquad 0\le b\lt 2/5 .
 \qquad (4)
```

Work cells count the tape space visited, including scratch and any output storage used during a run. Inputs take $`O(n+1)`$ additional cells. Fixed branching can use a constant number of binary choices per nondeterministic transition. Assume ordinary fixed one-sided multitape routines. It suffices that the bounds and coverage hold eventually for each fixed source, even just when $`|H|\le1`$. The space and choice conditions are extra hypotheses. No simultaneous accuracy premise is needed.

We prove more generally an obstruction for batches of existential questions followed by a cheap computation of a proper cover. This will let us apply the result even to multivalued routines. Only a short address calculation is targeted. The output allowed in (1) can include the entire dense middle.

## Encoding a signed sum

Use a fixed candidate source that can read its own exact printed description $e$. As in [the literal listing argument](https://github.com/amcnamara/research-complexity/blob/76e00e69ac62c920e52badf9cff96e41f357bd50/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-high/addresses.md#obtaining-the-literal-description), form a finite body $d$ with a parameter tape. Prefixing a body $x$ by a chain writing $y$ there and resetting the head is a computable string map $`P(x,y)`$ preserving the input tape. Shift all states, duplicate initialization rows for the possible first symbols and keep the accepting halt unique. Take $`e=P(d,d)`$ where the body computes $`P(x,x)`$ from its parameter $x$. The entry cost for the resulting fixed machine is constant in $N$. All subsequent controllers and simulators are fixed tape routines, independent of this input length. The source eventually fits $`n/32`$.

Here is a way of setting the high labels without running the entire proposed generator through the source deadline. For every $`i\lt N`$ and seed $`u\in\{0,1\}^a`$ suppose a deterministic calculation defines $`z_i(u)\in\{-1,0,1\}`$. A further $h$ bits record its expensive subcomputations. Require $`a+h=o(N)`$ with efficiently determined widths, exactly one correct record per seed and the following two operations.

1. An incorrect record has an independently verifiable defect. Some legal branch can exhibit one exactly when the record is incorrect.
2. With a correct record one can determine $`z_i(u)`$ from the recorded results and the seed. This calculation may use defaults on invalid data.

Both operations, including setup, must fit $`o(N^{9/8})`$ on all branches. The machine at a word of length $`r=N+i`$ computes the block by a length scan. On the first $`2^{a+h+1}`$ words in unsigned order, the low bits give seed, record and one tag bit. Accept if there is a defect **or** if the tag is less than $`1+z_i(u)`$ using the reported data. An invalid record contributes exactly two words even if it has many defects. A correct one contributes $`1+z_i(u)`$. Outside this interval accept precisely below $`F_r+2^a`$, with $`F_r=\lfloor 2^r(2/3)\rfloor`$. The first interval lies below this cutoff eventually. The accepted count is exactly

```math
 F_r+2^a-2^{a+h+1}
  +\sum_{u\in\{0,1\}^a}\big(2(2^h-1)+1+z_i(u)\big)
 =F_r+\sum_u z_i(u) .
 \qquad (5)
```

Use sequential arithmetic, the alternating digits and a carry scan for the cutoff. Leading zeros count. Small failed size checks can reject. The count divided by $`2^r`$ is at distance at most $`(1+2^a)2^{-r}`$ from $`2/3`$. Since $`3\nmid 2^r`$, a label is high exactly for a **strictly positive** signed sum. A zero score is just below high. Eventually every fraction is above $`1/3`$.

## What makes a record checkable

Fix a binary choice string for each expensive call, making it deterministic. With a fixed finite transition table, a step uses either no choice or the next fixed-size group of bits. Unused bits can be ignored or required zero as specified. Totalize **before** reasoning about the self-input. Cap the time, work range and number of choice bits and make any overrun, illegal move, failed choice, malformed return or nonreturn by the cap a failure. Freeze halted states. Use canonical encodings for the initial and terminal data, heads, visited contents of a fixed-size region with blanks elsewhere, the choice cursor, and any counters. Padding and unused fields have prescribed values. There is one actual deterministic trajectory even on nonqualifying descriptions.

Take rational slack above the exponents of (4) still satisfying the strict inequalities, and use $s,b$ below for the enlarged bounds. This absorbs constant factors, including any that depend on the fixed source. Allow $`2^{\lceil (3/2+\epsilon)n\rceil}`$ ticks and cut into pieces of at most $`2^{\lfloor(9/8-\epsilon)n\rfloor}`$ ticks for a small fixed positive rational $\epsilon$. Ceilings, floors and the last partial piece are computed on binary counters. A record for one call contains the configurations after each piece. For $J$ calls the record length is at most

```math
 h=O\big(J N^{3/8+2\epsilon}(N^s+n+1)(n+1)^{O(1)}\big).
 \qquad (6)
```

Each call has $`O(n+1)`$ bits of explicit arguments besides its choice field. Fixed Boolean queries below may simulate two runs and compare their outputs. Only constant factors change. The check guesses one call and one piece. Compare against its predecessor, using the prescribed start on piece one. Check the format of both ends, or witness any noncanonical field directly. Load that configuration on separate simulation tapes and position the choice tape at the stored cursor. Then simulate just the indicated piece and compare the whole new configuration. A first wrong endpoint is always detected by some choice. No valid record permits a false defect.

In particular no random access or free copies of earlier answers are used. The controller forms a sequential list of commands using the proposed transcript. It can mark the chosen record while scanning. Fixed tapes can copy and reset the storage region, find cursor and head positions by scans and update binary counters in polynomial time in $n$ per simulated step. Use boundary marks and fixed tracks for the simulated heads. A legal sequential replay never needs an entire region scan per tick. Head travel for the selected endpoints and choice bits costs at most a constant number of full scans plus counter work. For the controllers below the total branch cost, including the treatment of malformed records, is

```math
 O\big((N+a+h+N^{9/8-\epsilon})(n+1)^{O(1)}\big)
 =o(N^{9/8}).
 \qquad (7)
```

Here we assume $`a+h=o(N)`$ and a controller using at most $`O(N(n+1)^{O(1)})`$ time to prepare the commands and evaluate the final sign from the recorded data. The entire construction fits even $`D_{1/8}(N)\ge(N+1)^{9/8}/2`$ eventually. Record correctness is a condition on counted words. The extra existential choice of a defect is made **inside** a legal source path. Interchanging these two roles would invalidate (5).

## Parallel Boolean answers without path uniqueness

Let $`J=O(N^{3/5}(n+1)^c)`$ for any fixed $c$. Consider a controller preparing $J$ existential yes or no questions about $`N,e`$ with the costs in (4) per question. It needs only to compute one omitted label from the exact answers in the controller time of (7). For example, it could print a list shorter than $N$ containing $H$, then select its first omission. Defaults may always yield a label in $X$. Time caps and defaults cover arbitrary transcripts. The questions may freely use the actual printed source.

For each question use a seed field with an answer bit, $B$ choice bits and $`p=2n+2`$ extra bits, with $`B=2^{\lceil bn\rceil}`$. For a proposed zero require all the other bits zero. For a proposed one require a successful computation using those choices and allow every extra string. For uniform length run the capped computation in either case, ignoring the result for a proposed zero. The recorded computations are deterministic given the seed. Call a seed contributing if all its field requirements hold.

If a question has no successful choice, it has just the default option. Otherwise there is one default and at least $`2^p`$ positive options. The contributing seeds form a nonempty product. Their fraction giving any wrong answer is at most $`J/2^p\lt1/2`$ eventually, by summing the bound for each coordinate. This works with arbitrarily unequal numbers of successes and empty slots.

Every contributing seed proposes the label omitted by its transcript's calculation. For label $i$ give it score one if it proposes $i$, minus one if it proposes a different label. Give noncontributing seeds score zero. If $A$ seeds contribute and $`A_i`$ of these propose $i$, then

```math
 \sum_u z_i(u)=2A_i-A,\qquad \sum_{i\in X} A_i=A .
 \qquad (8)
```

At most one score is positive **regardless of the behavior of the proposed generator**, since the controller uses the same transcript calculation for all $i$. The exact capped answer vector gives a strict majority for its chosen label.

For the seed and records the relevant exponents are

```math
 a=J(1+B+p)=o(N),\qquad
 3/5+3/8+2\epsilon+s=39/40+2\epsilon+s\lt1 .
 \qquad (9)
```

Choose $\epsilon$ small enough. Thus (5)–(7) apply. The printed self-input has at most one high on every sufficiently large block, before invoking the guarantee. It therefore qualifies. Hence the capped answers on it are the actual answers and its omitted label is high, a contradiction. We did not assume correctness on any input outside the promise. If a routine is specified instead by a clocked relation, it suffices that the simulated caps preserve that relation on qualifying inputs, for example by including its specified guard in the computation.

**Application to (2).** Prepare existence, pair and $n$ independent bit questions on all slots. These questions use no external membership word. With exact answers obtain every singleton value and no other value. On malformed transcripts discard invalid names. Sort the resulting at most $L$ labels by stable binary radix passes and scan for the first gap, skipping duplicates. All scans, rewinds and command construction cost $`O(L(n+1)^{O(1)})`$. Even if a slot returns every possible label, the controller never enumerates its outputs. Formula (2) would make the singleton list a cover, giving the contradiction. The same argument covers the fixed refinements in (3) under (4), with no sorting requirement on the original entries.

## Fixed rounds of dependent questions

The argument has a charged extension when the calculation of a missing label proceeds in a fixed number $d$ of rounds. Each round prepares its commands from earlier **answer bits**, with a fixed allotment $`J_j`$ of parallel questions after padding. The controller, including generation of all explicit short arguments and final readout on any proposed transcript, must still obey (7). Truncate expensive calls as above. Only the true transcripts on qualifying inputs need obey the original routine guarantees.

Take a bound $`B_j`$ on choices per call in round $j$. Allocate seed lengths backwards. Put $`A_{d+1}=0`$ and

```math
 p_j=A_{j+1}+2n+2,\qquad
 A_j=J_j(1+B_j+p_j)+A_{j+1}\qquad (1\le j\le d).
 \qquad (10)
```

Use $`a=A_1`$ and (6) summed over rounds with the corresponding space bounds. Require $`a+h=o(N)`$. Compute every command using the proposed earlier bits, so each seed still has one real record. A contributing seed uses only defaults and valid positive answers relative to its own commands.

Fix a contributing prefix consistent with the true bits before round $j$. The wrong choices **at this round** have mass at most $`J_j2^{-p_j}`$ times the mass of all legal round choices, by the product calculation. Each can have at most $`2^{A_{j+1}}`$ contributing continuations. Each legal round choice has at least one continuation, by taking defaults throughout. Thus the fraction of contributing full seeds first wrong here is at most $`J_j2^{-2n-2}`$. Sum over rounds. Again a strict majority agrees with the true transcript and (8) applies.

For example two rounds each with $`O(N^{3/10}(n+1)^c)`$ questions allow $`b\lt2/5`$ and $`s\lt13/40`$ at pooled time, since the largest seed exponent is at most $`3/5+b`$ up to logarithms and the record exponent is $`3/10+3/8+2\epsilon+s`$. Two full $L$ rounds would already exceed the seed limit with this weighting. These are costs of the self-application calculation for finding a missing address. They do not add adaptive calls to the paid recovery procedure in (3).

[Records.lean](Records.lean) checks the singleton bit implication, the false binary name, the chain of deterministic pieces, the count identity and threshold, the union estimate given the coordinate copy bounds, and the strict majority contradiction. To see that copy bound in the parallel case, replace a wrong default at a given question by a fixed successful choice and arbitrary extra bits. This injects its bad seeds times $`2^p`$ into the contributing set. Tapes, asymptotic bounds and the extension (10) are hand arguments.
