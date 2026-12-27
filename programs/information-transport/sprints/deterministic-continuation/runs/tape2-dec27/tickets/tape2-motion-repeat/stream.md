# Motion forced just by not knowing the length

**MOTION · preliminary to the repeated-block transfer.** On the sprint's uniform deterministic machine, every interval of $b$ input advances uses $`\Omega_M(b)-O(1)`$ work moves. This includes the interval on a **prescribed wrong column**. It says nothing about whether those moves visit old cells. The proof prices the length convention. There are separate bounds not using this observation in the repeated-block argument.

## Precise uniform statement

Take a single machine deciding exact MCSP for all sufficiently large $`N=2^n`$, with integer thresholds $`S(n)/n\to\infty`$ and $`S(n)\log S(n)=o(2^n)`$. These include the whole schedule range of [SOURCE](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/crossed.md). The table is read in increasing binary address order. Binary AND and OR and unary NOT cost one, inputs, fan-out and output are free, constants either free or one. The only length information comes from the input stream and its permanent marker. Use one local work head with fixed alphabet of size $g$ on an initially blank two-way tape, fixed finite control of size $Q$, one pausable forward read-only input, no signals, reset or clock, and one verdict through halt. Include the states needed to drain a premature decision without work motion. A *snapshot* just after an input advance, before inspecting the next symbol, consists of the entire work tape, work position and state. Include the initial snapshot. No input cursor or next letter is in the snapshot.

**No two snapshots at different advance counts on a run coincide.** Suppose they did, before and after the nonempty input string $v$, with earlier input $a$. Because the next letter cannot be seen on the transition advancing to it, the run from one snapshot to the other can be replayed on $v$ alone. Holds on any of its letters cause no difficulty. Choose $t$ large enough to extend $av$ to a NO table $`avz`$ of length $`2^t`$. This is possible because log catalogue size is at most

```math
\log_2\big((t+S(t)+2)(3(t+S(t)+2)^2)^{S(t)}\big)=o(2^t)
```

by padded circuit descriptions. There are $`2^{2^t-|av|}`$ completions. Increase $t$ before choosing $z$ if necessary so $`2^t`$ contains the entire power-of-two part of $`|v|`$ as a factor.

Fix this $t$ and $z$. There are arbitrarily large $n$ for which $`|v|\mid 2^n-2^t`$. For the odd part, the powers of two are periodic modulo that part by invertibility. Put $`r=1+(2^n-2^t)/|v|`$. On $`av^r z`$ the machine has the identical snapshot before $z$ and therefore gives the same NO verdict. Both lengths are valid. This uses determinism to turn replay into the required verdict.

Yet the longer word has a circuit of size $`O_{a,v,z}(n)`$. Use the periodic rule everywhere, reading an address modulo $`|v|`$ with the offset of $a$ incorporated in the output lookup. One stage per address bit updates a one-hot finite residue register by the map $`s\mapsto(2s+i)\bmod |v|`$ on bit $i$. Two gated terms per old residue and a shared OR tree per destination cost $`O(|v|)`$ per stage. Override the first $`|a|`$ and last $`|z|`$ addresses by point tests at $`O((|a|+|z|)n)`$ cost. These constants, however large, are fixed before sending $n$ to infinity in the progression. One paid zero and one paid one suffice. The circuit is within $`S(n)`$ eventually, a contradiction.

## Interval accounting

Let $P$ count actual unit work moves in a segment from one snapshot through the next $b$ advances. Partition its $`b+1`$ snapshots by the cumulative work-move count since the start of this segment. Within one part the head is stationary and only its own symbol and finite state can vary. No two snapshots coincide, so

```math
b+1\le Qg(P+1).
```

The argument even works for intervals interrupted by arbitrarily long computations between advances. It never charges a transition twice when applied to consecutive segments. For a segment covering a full valid input, or its final block or half-block, this counts motion while consuming that input, before any additional work on the marker.

In particular, after the actual advance over a first differing bit with $r$ symbols still unread, **each** continuation has at least $`(r+1)/(Qg)-1`$ further work moves. This can be zero for the literal last bit. A stationary rejection on the first mismatch can be a valid promise algorithm. In the uniform full-domain problem an irrevocable early verdict would also have to work on longer valid inputs.

This proof does **not** give the bound for arbitrary initialization depending on length. With the length in advance, the same prefix need not reach the same snapshot at longer lengths. It also gives no contradiction on a guessed rejecting branch of a YES table. The issue is different from counting live prefixes of the same length in the [earlier forcing lemma](https://github.com/amcnamara/research-complexity/blob/5e54b69c36885afff1821865a14394a0f1c3ed76/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-synth/prefix.md). The short NO and the arbitrarily long repeated YES may require very different circuits.
