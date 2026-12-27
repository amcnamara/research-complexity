# How much randomness after publishing a list?

**Result.** A public list can work against *every* eligible machine even when the machine is chosen after the list. At the original deadline and error $`1/N`$, fewer than $`2N^3/n`$ entries suffice. Once the deadline allows $`4nN`$ steps, any law with that guarantee needs at least $`N^2/64`$ distinct words. Thus the optimal number of fresh uniform index bits for a fixed public list lies between $`2n-6`$ and $`3n-\log n+1`$ in that regime. The polynomial gap in the support bounds remains open.

## Order and costs

Use the [source](source.md) and the [deadline-sound bound (3)](paths.md). A machine has at most $N$ labeled states, one local transition relation independent of time, and $`F_M(L)\subseteq Y`$. It can be partial and nondeterministic. We charge the entire time up to a final state. A list is sampled **once**, with replacement, before selecting the machine. The list is public to the person selecting the transition relation. The machine receives only the word of length $N$ from a fresh uniformly chosen slot, with no advice tape, list oracle or random index as additional input.

For a good list, after any history, an eligible machine chosen before the next independent slot has the same conditional error bound. Sum these probabilities to bound the risk of any fast acceptance over several draws. If the designer sees the selected entry first, the [singleton scanner](Scanner.lean) defeats the guarantee for $`L\ge N`$.

## Upper bound by sampling

Fix $`D,L`$ satisfying (1) and an integer $`n\le a\le32D`$. Let $k$ be the least power of two with $`Dk\ge N^2`$. Draw $`R=2^a k`$ independent entries uniform in $I$. Except with probability at most $`2^{-20N^2}`$ over this setup, **every** eligible relation accepts by time $L$ on fewer than $k$ slots. This gives error strictly below $`2^{-a}`$ for the next fresh slot, counting repetitions.

To see this, pad and relabel to $N$ states. A local instruction specifies two states, one of three input symbols, old and new work bits, the advance bit and one of three work directions. There are $`72N^2`$ possible tuples. Arbitrary relations, final sets and start labels number at most $`N2^{N+72N^2}\le 2^{74N^2}`$. This count includes all local supports for fresh coins. It would change for a freely time-varying or externally indexed transition table.

A bad setup has a relation and $k$ distinct fast positions. For each fixed eligible relation and each fixed set of positions, independence and (3) bound its probability by $`2^{-128Dk}`$. We union bound over the relations and at most $`R^k`$ position sets. Since $`k\le N^2`$, we have $`R\le2^{34D}`$. Hence

```math
\Pr[\mathrm{bad\ setup}]
\le 2^{74N^2}R^k2^{-128Dk}
\le 2^{74N^2-94Dk}
\le 2^{-20N^2}.
```

The number of slots satisfies $`R\lt 2^{a+1}N^2/D`$. At $`D=a=n`$, $`L=L_0`$ the list size is polynomial in $N$. Generating it from independent coefficients costs $`RnK`$ random bits plus deterministic preparation and evaluation. Storing all tables costs $`RN`$ bits. Choosing a slot later costs exactly $`a+\log k`$ new fair bits and printing the table takes at least $N$ output bits. This upper bound gives no deterministic polynomial-time test of whether setup succeeded. Fixing a good list by existence makes it length-dependent advice.

The sampling method is classical. Compare [Newman, 1991](https://doi.org/10.1016/0020-0190(91)90157-D) and [Lalonde, Mande and de Wolf, Theorem 1.6 and Section 3](https://arxiv.org/pdf/2107.11806#page=7) on reducing the support of public randomness in communication protocols. Here the challenges are finite machine descriptions, the bad event is existential acceptance by a deadline, and (3) provides a much smaller initial probability than the requested final error.

## Lower bound by encoding a short list in a relation

Suppose the law is supported on YES words and bounds the fast probability by $`2^{-a}`$ for every eligible machine. Then each single atom has mass at most $`2^{-a}`$ when $`L\ge N`$, by the singleton scanner. There is a stronger constraint when $`L\ge4nN`$. We show that **one** allowed relation can recognize any list of $`N/64`$ literal words of length $N$ at this cost. For any shorter nonempty list, repeat an entry to fill it. We need only length-specific soundness. When the entries are YES, no accepting word at this length can be NO.

Set $`u=n-6`$ and $`v=n-3`$, so $`2v=u+n`$. Work cells $`0,\ldots,2v-1`$ hold an immutable $u$-bit list index followed by an $n$-bit address in big-endian order. A path first guesses the index by writing one bit per step and returns left to zero, in $`2u`$ steps. The address starts blank. Each round does the following.

1. Pause the input and read $v$ work bits moving right. The binary tree of prefixes ends with the list index and the high three address bits in the state. The work head is now on the first low address bit.
2. Use one transition to a state labeled by a proposed low $v$-bit address. Allow the edge exactly for the input symbol specified in that entry at the combined address. Preserve the work bit, stay on that cell and advance the input. The transition relation itself contains these choices.
3. Check the proposed address against the next $v$ work bits while moving right. States remember the as-yet unchecked suffix. A mismatch has no transition. This entire phase ignores the input, including any end marker.
4. Take one step left and make a $`2v`$-step return sweep. Increment the address using a carry from the right. Across the index, preserve all bits and retain the overflow flag. Stay at zero in the final step. Accept on overflow, otherwise start the next round.

Every surviving path has checked the correct column at the actual address. Each entry gives a path on its own word, and the address overflows exactly after $N$ rounds. No other input can reach a final state at this length. The nondeterministic guesses do not supply a clock or a random-access lookup. They use a finite relation fixed for the chosen list.

The initialization uses $`2u`$ states. The prefix tree including leaves uses $`2^{v+1}-1`$. Nonempty suffix labels use $`2^{v+1}-2`$. One turn state, $`4v`$ return states and one final state suffice. Thus

```math
q=2^{v+2}+2u+4v-1=N/2+6n-25\le N,\qquad
t=2u+(4v+2)N\le4nN .
```

The first inequality holds at $`n=8`$ and the excess capacity increases thereafter. The input advance precedes the low-address check, so the last round really does pay for work after reading the final bit.

Now take **any** probability law on $Y$ with support size $H$. A list of the $`N/64`$ heaviest atoms captures mass at least $`\min(1,N/(64H))`$. Apply the machine above. Thus a fast-mass guarantee $`\le 2^{-a}`$ with $`a\gt0`$ implies $`H\ge 2^a N/64`$. The conclusion is about support, or a bound on worst-case fair bits for a fixed sampler. The argument leaves setup randomness and the cost of complete deterministic recognition open.

For $`L_0`$ the condition $`4nN\le L_0`$ holds eventually throughout the threshold window, since $`L_0\ge\lfloor Nn\lfloor\log S\rfloor/128\rfloor`$. For a finite example take $`n=64`$ and $`S=2^{44}`$. Then $`L_0=704N`$, and at error $`1/N`$ the bounds give at least 122 and at most 186 fresh index bits for a suitable fixed list. The public preparation can be prohibitively large.

## Checks and limitations

[PublicList.lean](PublicList.lean) imports [Deadline.lean](Deadline.lean). After the [same replay](paths.md#formal-coverage) run `lean -t0 -j2 -DwarningAsError=true PublicList.lean`. `Transport.fixedSlots` splits lists into marked and remaining positions. `listCount` and `publicList` prove the union bound, `codeCount` bounds all labeled relations, and `deadlineList` applies the count to the image witness from `deadlineSource` for any length and hit count satisfying the two numerical tests. All five report only `propext`, `Classical.choice` and `Quot.sound`. Relabeling, slot selection, the support lower bound and its machine construction are hand arguments.

Run `python3 -B checks.py` in this directory. [The replay](checks.py) explores every branch with arbitrary input symbols at the only consuming step for two $`n=8`$ lists. Both have 151 allocated states, 150 reached, four accepting paths and 5,636 steps on each accepting path. The lists give four and two distinct words respectively. The toy row maps for $`n=3,4`$ have 32 and 256 outputs with constant multiplicities two and one. The small cases check the construction and counters outside the asymptotic threshold hypotheses. The program also checks 3,764 admissible deadline and sampling parameter choices, including the finite example above. These tests do not enumerate the universe of machines.
