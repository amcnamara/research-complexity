# Exact recoding and simultaneous space

CLOCK · [clock](../../../../../../OBLIGATIONS.md) · candidate

**A literal polynomial works for all sources exactly if $`\mathrm{NE}=\mathcal S`$.** Here $`\mathcal S`$ uses one nondeterministic multitape machine per binary language, with time $`2^{O(n+1)}`$ and space $`O((n+1)^2)`$ simultaneously on every branch at input length $n$. Drop the space condition for $`\mathrm{NE}`$, and use deterministic time alone for $`\mathrm E`$. The forward implication needs just one fixed source. The converse gives an effective compiler, including at time zero.

## Interfaces

Index a binary word $x$ by the natural number $`\nu(x)`$ with $`\mathrm{bin}(\nu(x)+1)=1x`$. Write $`\sigma`$ for the inverse and $`L(t)=\lceil\log_2(t+2)\rceil=|\sigma(t)|+1`$. Sets of indices are measured in this binary representation. Standard delimited fields of linear total length suffice for tuples.

Let $`A_M`$ consist of the exact transition counts of legal accepting histories of the unrestricted blank nondeterministic multitape machine $M$. Use finite explicit instruction tables, initially blank tapes with heads at zero, simultaneous unit moves or stays, legal stops including an initial stop and no outgoing instructions at forced halts. A legal stop annotation costs zero. Let $`B_V`$ consist of all raw lengths with some word accepted by $V$. A promised $V$ is deterministic, one-way, binary, finite-state, with two named heads starting on the left marker. It sees only their current symbols, moves each zero or one step without passing the right marker, halts and has distance at most $`L(m)^2`$ at **every** configuration on **every** word of length $m$. Include partial codes, both markers, rejections and the final move.

Call the general assertion $R$. One effective compiler sends $M$ to such a $V$ and a program for a strictly increasing $`F:\mathbb N\to\mathbb N`$ computable in deterministic polynomial time per description on unary input, including unary output, with

```math
 B_V=F(A_M).
```

Thus $`t\le F(t)\le(t+2)^d`$ for some integer $`d\ge1`$. No procedures for finding degrees, inverting witnesses or counting branches are required. Write $`R_{\rm pol}`$ when the function is literally a polynomial in $t$.

## Three interfaces reused from the clock results

The following statements use the [indexed clock](../logic-clock-count/forward.md), [return](../logic-clock-count/return.md), [literal timer](../logic-clock-count/literal.md) and [polynomial fill](../logic-clock-count/fill.md) at `843fa70730832fd2cb083357f68532803c49bb9a`. The [independent check](../logic-check-count/review.md) at `225db9d8d72d2a82ba991570bad24c277bd2b966` covers the underlying correspondences and explicitly excludes the two literal refinements. The literal claims here use those additional construction arguments.

1. **Read a promised spectrum.** $`B_V\in\mathcal S`$. On $`\sigma(m)`$ keep the finite state, positions, step count and closed interval between the heads. Guess fresh bits as the maximum advances, retain the overlap and discard positions below the new minimum. Both extrema are nondecreasing, so the guesses come from one word. Set the markers deterministically and test the gap at the start and after each move before enlarging the interval or accepting. A halt at the limit $`|Q|(m+2)^2`$ counts. Any longer first halt contradicts determinism on the completed word by repetition of a configuration. The interval occupies at most $`L(m)^2+1`$ symbols on a reusable prefix. Ordinary shifts, position arithmetic and table lookup take polynomial time in $`m+2`$. Untouched bits can be filled arbitrarily.
2. **Place a binary decision at an exact blank time.** Given a machine on $`\sigma(t)`$ with effective time bound $`K(t+2)^a`$, including input conversion, the literal timer gives exactly the accepting times $`T_r(t)`$ for its positive indices. For $`u=t+2`$ use

```math
 T_r(t)=7u+4+(7u+3)\sum_{i=0}^{r-1}u^i.
```

   The machine builds $u$ by a stop choice after at least two increments, then clocks one computation tick per timer tick and latches the answer. The drain and restore loops provide more than the specified time with sufficiently large effective $r$. An infinite build never accepts. No bound on the simulation space is needed for this direction. With an effective per-tape bound $`K L(t)^2`$, use one-sided tapes and increase $r$ as in the timer proof. Every accepting history visits at most $`L(T_r(t))^2`$ cells per tape, including origins, input conversion, end blanks and terminal moves. A fixed number of tapes or the two sides of a tape can be stored on separate tracks with constant-factor overhead.
3. **Write a promised spectrum.** For such bounded histories at time $s$, the forward construction with the literal fill gives exactly the accepting lengths $`G(s)=2^{4p}(s+1)^{p+2}`$ for a sufficiently large effective integer $p$. There are no accepted lengths off the image. The prefix pays for each attempted growth before the heads separate, even on malformed words. Time digits force the level to be $`L(s)`$. The deterministic fill checks the remaining length at that paid width. This uses no external cap or endpoint oracle.

## One universal source and one universal decider

Use the binary language

```math
 U=\{\,1^{|e|}0e\,\sigma(t): e\text{ describes }M,\ t\in A_M\,\}.
```

Reject malformed descriptions. Exact simulation through $t$ using polynomial overhead in $`t+2+|e|`$ puts $U$ in $`\mathrm{NE}`$. The table is explicit, so even keeping and sweeping the entire visited interval of each tape suffices. For any $`D\in\mathrm{NE}`$, use item 2 at $`t=\nu(x)`$ on a fixed machine for $D$, choosing constants for that machine. Then $`x\in D`$ iff the corresponding fixed prefix followed by $`\sigma(T_r(\nu(x)))`$ belongs to $U$. This map has linear output length and uses linear space and polynomial time on the binary input by fixed-degree arithmetic. In particular, $`U\in\mathcal S`$ implies $`\mathrm{NE}=\mathcal S`$. This is the exact-time comparison of [SYNTH](../logic-synth/queries.md) and [Chen, Müller and Yokoyama, section 3.2, equation (2)](https://arxiv.org/pdf/2211.06121v1#page=11) with the counted calendar above.

Apply item 2 once more to $U$ to get a **single** unrestricted blank machine $J$. Its accepting times are exactly $`T_r(\nu(y))`$ for $`y\in U`$, with this new fixed $r$.

* If $J$ has a literal recoding, compute $`F(T_r(\nu(y)))`$ in binary in linear space and use item 1. Even an integer-valued polynomial specified only by existence has rational coefficients by interpolation on consecutive integers. Its finitely many coefficients can be fixed in this argument. Strictness and the exact image give both directions. Hence $`U\in\mathcal S`$.
* Conversely, suppose $`\mathrm{NE}=\mathcal S`$. Fix **once** a simultaneous machine for $U$ and integers bounding both costs everywhere. Hardwire them into one compiler. Given the description $e$, form a program that on $`\sigma(t)`$ prefixes $`1^{|e|}0e`$ and runs this machine. Since its input length plus one is $`2|e|+1+L(t)`$, time admits an effective bound $`K_e(t+2)^a`$ and visited space a bound $`K_e L(t)^2`$, including copying and all fixed overheads. Items 2 and 3 yield the desired promised verifier and $`F=G\circ T_r`$, strictly increasing from zero onward and polynomial even including unary output. This is effective existence. No search for space bounds of arbitrary equivalent machines or inspection degrees occurs.

In particular $`R_{\rm pol}\Rightarrow R`$. For general $F$ its **binary graph** lies in $`\mathrm E`$ by unary expansion and evaluation. If that graph lies in $`\mathcal S`$ just for the recoding of $J$, guess a binary output of length at most $`O(L(t))`$, certify the graph and run item 1 in sequence. One fixed upper bound for this source suffices. More generally a relation in $`\mathcal S`$ agreeing with the inverse graph **only on accepted outputs**, for the queried inputs $`t=T_r(\nu(y))`$, suffices. The verifier itself discards other outputs. The binary graph could otherwise charge exponential space. The algebraic boundary is

```math
 \mathrm{NE}=\mathcal S
 \quad\Longleftrightarrow\quad
 R_{\rm pol}
 \quad\Longleftrightarrow\quad
 R\ \land\ (\mathrm E\subseteq\mathcal S).
```

No class equality follows here without a premise. This is an argument about existence, independent of witness multiplicity, clock degrees of inspectors and literature priority.
