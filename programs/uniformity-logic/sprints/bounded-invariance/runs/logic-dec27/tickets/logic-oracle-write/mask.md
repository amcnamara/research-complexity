# Removing the unequal pairs distinguishes the writing conventions

The [construction](write.md) gives a second control. There are two recursive oracles whose membership bits can be translated into each other in linear time using one call. On one of them the ordinary-space test permits polynomial inspection with either writing convention. On the other it permits polynomial inspection **only with deterministic writing**. All statements use a single deterministic inspector per problem and permit a separate polynomial for every fixed description.

Let $A$ be the constructed oracle. Let $P$ consist of all well-formed raw words $`w(i,x,y)`$ with $`x\ne y`$. Define $`B=A\mathbin{\triangle}P`$ by toggling membership on $P$. Here $B$ denotes the new set obtained by removing the background, distinct from the earlier charged-storage oracle.

| Source problem | At $A$ | At $B$ |
|---|---|---|
| Restricted, choices during writing | One query in polynomial time per description | No polynomial inspector per description |
| Restricted, deterministic writing | One query in polynomial time per description | One query in polynomial time per description |
| Unrestricted, either writing convention | No polynomial inspector per description | No polynomial inspector per description |

In this table the inspector and all source machines within one column use exactly the indicated oracle. In particular $B$ keeps the coded bits of $A$ unchanged. They are not redefined to encode the corresponding problems for $B$.

The set $B$ is sparse. At length $L$ the headers have length at most $`\lfloor\log_2 L\rfloor`$, giving fewer than $2L$ candidates for $`L\ge1`$. The raw lengths at stage $k$ run from $`2k^2+2`$ to $`2k^2+k+1`$, in disjoint intervals. At each length in an interval there is at most one raw mark. Length zero is empty.

For any oracle $X$ write $`\widehat X=X\mathbin{\triangle}P`$. A deterministic inspector can simulate either membership interface from the other in linear total overhead. Copy the written bits on ordinary tapes, issue the original word once, then flip the reply exactly for $P$. To test $P$ parse the column prefix and check that the remaining suffix is nonempty, even and **not a palindrome**. Compare two copies scanned in opposite directions. Returning the heads and cleaning the buffers costs linear time as well. This uses the inspector's unrestricted ordinary space.

## Why guessing the suffix detects a mark at the sparse oracle

Suppose $J$ correctly inspects restricted mode $F$ relative to $B$. In the enumeration defining $A$, use the target class $F$ and the following deterministic program $I$ relative to $A$. On a description of a column machine $`M_i`$ it obtains the column number from the fixed prefix emitter. Equivalently it enumerates the effective templates until it matches the description. Replace the machine by $`G_i`$, which writes the same prefix, guesses **any nonempty suffix** bit by bit, queries and accepts exactly on yes. Run $J$ on $`(G_i,1,n)`$, simulating $B$ by the one-call conversion above. The program can be partial away from these templates. It does not need to know its own index.

Now take $i$ to be the index of this program and target class. The description $`G_i`$ uses finite control and no ordinary head movements. A mark at stage $k$ in its column gives a qualifying acceptance in $`2k^2+i+3`$ steps, hence by every bound tested there. The time inequality follows just from the writes and reply of the original $`M_i`$. A preserved timely negative from $I$ would therefore create a mark contradicting correctness of $J$. This uses the [same replay argument](write.md#why-a-fixed-machine-suffices) for the actual trials defining $A$. No second construction is needed.

There are consequently no marks in this column. At $B$ the unequal words are absent too, so $`G_i`$ never accepts. The wrapper must answer no and cannot do so within budget on any tested input. Its time on this fixed description is $`O_i(n+1+T_J(G_i,1,n))`$. The all-large-sizes argument for mode $F$ gives

```math
T_J(G_i,1,n)=\Omega_i(2^{\sqrt{n/2}}).
```

The guessed suffix has no equality check. The oracle itself supplies the filter once the unequal pairs have been removed.

## Why deterministic writing survives the same change

For **every** $X$ there is a uniform reduction of the restricted mode $D$ problem at $`\widehat X`$ to the restricted mode $D$ problem at $X$, with one fixed output description and polynomial unary expansion per input description. We give the clock details since a branch-dependent polynomial simulation alone would not prove the bounded equivalence.

### Regenerate the word

Compile the source $M$ into a blank simulator. Keep the original ordinary tapes, head positions and rightmost visited positions. Save a copy of the ordinary configuration at the start of each deterministic writing phase. The simulator appends precisely the original bits on its own query tape and issues that word once to $X$. After receiving the bit, it determines whether to flip it **before** continuing the simulated run.

To read any requested bit of the just-issued word, work on a fresh copy of the saved configuration. Replay the deterministic phase, counting simulated writes and suppressing all actual appends. Stop before its reply. No earlier oracle calls occur in the phase. Thus the bit can be recovered without storing the whole word or querying again. One scan finds the prefix and suffix lengths. Further replays compare opposite positions of the suffix. Empty questions and malformed prefixes need no correction. If the first emitted symbol can be chosen at entry, save that bit and the configuration immediately after it. This still leaves deterministic replay. The actual writing phase of the simulator uses only deterministic operations.

With $s$ simulated steps completed, there are at most $s$ emitted bits since the previous reply. Each replay takes at most $s$ source transitions. The implementation uses binary counters and a fixed number of reusable copies of the **visited** regions. Copying a tape does not scan out to position $s$ unless the simulated machine reached that position. Keep counters and copies on separate tapes, restoring them from their left ends.

If the source first accepts at $t$, check its original maximum visited lengths against $`c\ell(t)^2`$ at that time, rejecting on overflow. Never enforce the ceiling at a shorter prefix. On a qualifying run all copies, saved configurations and scratch tapes through time $t$ use at most $`O_{M,c}(c\ell(t)^2+\ell(t))`$ cells per tape. Earlier replayed paths have exactly the same ordinary visits as the corresponding original phase. Time for the work associated with any step $s$ is bounded by a computable polynomial in $s+2$, even for invalid runs, since each original head has seen at most $s+1$ cells.

### Compute one clock for every branch

Use a separate deterministic timer. Give the initial check its own block at $s=0$. For $`s\ge1`$ a block simulates one source transition with all its housekeeping, including any correction and the test for acceptance. The timer has no access to branch data. The following implementation makes the time of each block exact.

1. Compute a fixed polynomial upper bound $`H(s)`$ on the number of work transitions in the block, with positive integer coefficients chosen at compilation. For example, at most linearly many bit requests use linearly many simulated transitions each. Copying a configuration and the counter operations per transition can each be budgeted quadratically in $s+2$ for fixed $M,c$. Fixed loops and the finite transition tables give effective constants. This bound concerns only the simulator.
2. Maintain $s$ in binary and prepare a binary countdown for $`H(s)`$ on timer tapes. Each decrement supplies one work slot. Use exactly one transition per slot, including a separate slot for an oracle reply, and idle after the work is finished. The deterministic transitions used to service the countdown are also charged. They need no access to the pending word and leave the ordinary simulation unchanged. If an actual query state must be entered immediately before the reply, use the last timer transition preceding its slot to enter it.
3. Only at block end announce any saved halt or advance to the next block. Timing is independent of the choices, lengths of questions, and replies. Even between appends, all inserted transitions are deterministic. The timer uses $`O_{M,c}(\ell(s))`$ cells and polynomial time through block $s$.

Let $`F_{M,c}(s)`$ be the total time through the announcement in block $s$. It is strictly increasing and at least $s$. Running the timer with dummy slots for blocks zero through $n$ prints the exact unary output bound in polynomial time per fixed description. A sufficiently large effective integer $`c'`$ absorbs the fixed tape bounds and the binary counters, since $`\ell(F_{M,c}(t))\ge\ell(t)`$. For the compiled machine $N$ this proves

```math
S_D^{\widehat X}(M,c,n)
\quad\Longleftrightarrow\quad
S_D^X(N,c',F_{M,c}(n)).
```

Soundness uses the explicit check on the original visits and strict increase. Completeness uses the space bound on the simulation of each qualifying run. The description contains neither $n$ nor an inspector exponent.

The same timing argument transfers unrestricted acceptance in either mode. There the simulator may buffer the entire emitted word on an ordinary tape and compute the correction directly. Deterministic phases remain deterministic. In all three cases translating the deterministic inspector's own membership calls costs linear overhead by the initial observation. The operation is an involution, so polynomial inspectability is equivalent in both directions.

Taking $X=A$ gives restricted deterministic inspection at $B$. The sole address of the inspector for the translated question begins with one and therefore needs no flip. For unrestricted acceptance the converse transfer rules out a polynomial inspector at $B$ in either mode. The failed case is exactly the one where the source can guess the pending word but is not guaranteed enough ordinary space to retain it or replay those guesses. The lower bound above rules out any general preservation theorem for that case.
