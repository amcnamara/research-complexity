# A single polynomial for all return times

CLOCK · strengthening of [the count-preserving return](return.md) at `f125b45a3a369dc250bc5ff29f6b328e4be42ece` · candidate

The earlier return uses a polynomially bounded time depending on the bit length. Here is a second clock that makes the **actual accepting time an integer polynomial** in the word length $m$. It works with the same simulation, including the explicit suffix guesses. Each extra one-sided tape visits $`O(\log(m+2))`$ cells. All arithmetic below counts joint machine transitions.

Put $`n=m+2`$. Use a fixed positive nesting depth $r$ and the time

```math
T_r(m)=7n+4+(7n+3)\sum_{i=0}^{r-1}n^i.
```

This is strictly increasing. The input word is recovered from the simulator's choices as before. The length is now guessed by a unique sequence of increments, followed by a stop choice. The only other nondeterministic instructions belong to the simulator.

## Charging every tape action

Cell zero is a home marker. Digits are low bit first at positions one and higher. A canonical positive number has a final high bit one. Zero has no digits. During setup prepare all timer tapes and the simulator input copy synchronously. Each digit has a frozen bit and a working bit equal at initialization. The timer also has a high-bit mark for the current positive working value during countdown.

**Build.** Write the home markers in one stationary transition. Starting from zero, repeatedly increment. Force the first two increments and then allow either another increment or the transition starting a restore scan. Branches incrementing forever never accept. This is exactly one sequence for each $`n\ge2`$.

For the increment from $`i-1`$ to $i$ move right from home. Replace each initial one with zero while moving right. Write one on the first zero or blank and move left. These writes update both fields. Travel back left across all changed lower cells. At home spend one stationary transition recognizing the marker, and two further stationary transitions **unless** the turn was on a blank. The last stationary transition leaves the state ready to choose the next action. There are $`k=\nu_2(i)`$ initial ones. Including the home transition this costs

```math
5+2k-2[\,i\text{ is a power of two}\,].
```

**Restore.** From home move right, cross every digit, pausing two extra steps at each frozen one. On the first blank move left. Return across the digits, restoring working bits from frozen bits and marking only the first digit encountered on return as high. Spend one stationary transition at home. With $h$ digits and $z$ ones in $n$ the scan takes $`2h+2z+3`$ steps. The first rightward step is the end choice of the build, already included. The input tape can use the same representation with its head at home. The simulator converts $n$ to $`m+1`$ deterministically as part of its timed work.

**Drain one digit string.** Keep frozen bits unchanged. For each predecessor step from $i$ to $`i-1`$, move right from home, change the $k$ low zeros to ones while moving right, clear the first one and move left. If this one was marked high, remove that mark and put a new high mark on the first lower digit on return if any. Without a lower digit this case signals zero. A finite flag suffices. Higher positions above the new marked bit are working zeros. They retain their frozen fields. Return across the changed lower digits. Spend one step recognizing home and two more stays unless the turn cleared the high mark. The cost is exactly the increment cost for $i$. A marked turn occurs precisely at a power of two. The final predecessor signals zero without inspecting a long string of high zeros.

## Cancellation and nesting

For any canonical working representation $w$ let $`S(w)`$ be twice its number of active digits plus twice its number of active ones. Ignore frozen cells above the active high mark. An increment flips $k$ ones to zero and writes a new one. It gains one digit exactly on a turn at a blank. Thus

```math
\mathrm{cost}(i)+S(i)-S(i-1)=7 .
```

Summing, the increments cost $`7n-S(n)`$, exactly the cost of draining $n$ to zero. The restore scan costs $`S(n)+3`$ since its length and pauses depend on the frozen value. Setup including the initial marker costs $`7n+4`$ and a complete drain followed by restore costs $`7n+3`$.

For depth one perform this drain and restore. At higher depth call the next smaller loop on its own tape after every predecessor step, **including the last**. Leave the current tape at home during each call. Store the pending zero flags in the fixed control. The final stationary step of a predecessor enters the first state of the child. The final stationary step of a restore enters the parent's next predecessor or restore state. At maximum depth these are transitions directly to the corresponding next state. No extra call or return tick is needed. All lower tapes start restored and finish restored. Thus $`R_0=0`$, $`R_s=7n+3+nR_{s-1}`$ and the total is exactly $`T_r(m)`$. Run one simulator transition per tick after setup, with one forced continuation while waiting. The outermost restore's last stationary step reads the latched answer and enters the corresponding terminal state.

## Budget and uniqueness

Include the input conversion in the effective time bound $`Kn^a`$ and, for the square case, in the per-tape bound $`K L(m)^2`$ for the simulator. Choose $`K\ge4`$ before selecting $r$. The extra tapes visit at most $`h+2\le L(m)+3\le4L(m)^2`$ cells, counting home and the right blank. Their number may depend on the fixed description. The simulator uses disjoint tapes. Take $`r=2e`$ with $`e\ge1`$, $`e^2\ge K`$ and $`2e\ge a+\lceil\log_2(K+1)\rceil`$. Since $`n\ge2`$,

```math
R_r\ge n^r\gt Kn^a,\qquad
2^{L(m)}\le n^2,\qquad
2^{eL(m)}\le n^{2e}\le T_r(m).
```

So the latch is settled in time and $`K L(m)^2\le L(T_r(m))^2`$. No other time can accept. The positive numeral, the high mark and every restore are forced. There is exactly one build ending at $n$, and the simulator in [the return](return.md) uses one sequence per checked word. Inverting the witness maps uses the same simulator labels and this new deterministic clock trace. The number of printed unary symbols, arithmetic on a fixed-degree polynomial and full history generation are polynomial per description.

## Checks

[Literal.lean](Literal.lean) proves the digit-level inverse, cost equality, telescoping identity, time equation, strictness, lower bound on available ticks and unit budget. The inverse requires a proper numeral. For instance a one-digit zero would increment to a one-digit one, whose canonical predecessor has no digits. The proof checks properness starting at the empty numeral. From `lean/` run `~/.elan/bin/lean -t0 -DwarningAsError=true` with the repository path prefixed by `../`. Under Lean 4.19.0 all printed axioms were subsets of `propext`, `Classical.choice` and `Quot.sound`.

Run `python3 -B literal.py` from here. The [move counter](literal.py) checked contents, high marks, stationary steps, exact costs and visited cells at 147 positive operands through 8,193, including powers of two and their neighbors. It checked 48 nested clocks through depth four. At $`m=0`$ and depth two the arithmetic gives 69 ticks. Depth in the actual simulation must satisfy the displayed majorants. The digit routines' correspondence to machine steps, finite products and tape allocation remain hand arguments. No independent review or priority finding is implied.
