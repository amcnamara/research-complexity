# What the first witness buys an inspector

CLOCK · [clock and endpoint](../../../../../../OBLIGATIONS.md) · candidate

**The weak compiler suffices to transfer the ordinary deterministic inspector.** The transfer can perform a search after a positive reply. In the other direction an unrestricted inspector can be used inside a compiler to preserve every inclusive answer. Thus an ordinary counterexample to the compiler implication in this ticket would already rule out the unrestricted inspector.

## Conventions

Use the [recoding interface](../logic-clock-recoding/literal.md#interfaces) at `12dd9ae980e52c73252746e6fb130cfc373ff185`. A finite explicit nondeterministic multitape machine $M$ starts blank with heads at their origins. Each simultaneous step costs one. Respect legal stops and forced halts, allowing acceptance at zero. Write $t$ for its first accepting time, infinite when absent. A verifier $V$ is deterministic and finite-state with two named one-way heads on a binary word between endmarkers. Both start on the left marker and each may stay or advance. No head passes the right marker. The control sees the scanned symbols only. Require halting and the unit distance cap $`L(m)^2`$, $`L(m)=\lceil\log_2(m+2)\rceil`$, on **every** word of length $m$ in every configuration. Include both markers, malformed words, rejections and terminal moves. Write $a$ for the first accepted length, also possibly infinite.

Each compiler is one effective procedure producing $V$ and a deterministic program for $`F:\mathbb N\to\mathbb N`$ from $M$ before seeing the bound. Require strict increase and polynomial time per fixed description from unary input to unary output, including writing. The polynomial need not be computably bounded in the description. Use $W$ for existence of the weak compiler and $B$ for existence of an inclusive compiler.

* $W$ requires $`a=\infty\iff t=\infty`$ and $`a\le F(t)`$ for finite $t$.
* $B$ requires $`a\le F(n)\iff t\le n`$ for all finite $n$.
* For exact spectra require all raw accepted lengths to be precisely the images of all accepting times. Strict increase then gives the inclusive condition.

Every such $F$ dominates the identity. Thus $B$ implies the weak condition, and at a finite first hit it requires exactly $`a\le F(t)`$ together with $`F(t-1)\lt a`$ if $`t\gt0`$. It permits all later hits to disappear. Times $`\{1\}`$ and $`\{1,2\}`$ have the same inclusive answers. The [previous second oracle](../logic-clock-recoding/first.md) grants $B$ while excluding an exact compiler.

## The two directions for inspection

Write $U$ for existence of one deterministic algorithm deciding $`t\le n`$ on $`(M,1^n)`$ in polynomial time per description. Write $P$ for the analogous inspection of $`a\le m`$ on promised verifiers. Do not require recognizing the promise. Write $C$ for the same existence question when checking the gap externally on the accepted word of an arbitrary verifier, rejecting loops. The checked convention may also allow a supplied fixed multiplier, including one.

**Always $`U\Rightarrow C\Rightarrow P`$.** Given the verifier, use the [checked return](../logic-clock-count/return.md) and [literal timer](../logic-clock-count/literal.md) at `843fa70730832fd2cb083357f68532803c49bb9a`. Equivalently, guess the input length by the timer's stop choice and guess newly exposed bits as the head maximum advances. Keep the overlap on the interval between the heads. Discarded bits can never be read again. Check the initial state and each destination including a halt. For $s$ states and word length $m$, a first halt after $`s(m+2)^2`$ steps is impossible by determinism on the completed word. The fixed simulation has an effective polynomial time bound. The timer puts the positive lengths at strictly increasing polynomial blank times and has no spurious hits. Ask $U$ once at the corresponding bound. Restricting the unit check to promised inputs gives $P$.

**Under $W$, $`P\Rightarrow U`$.** For input $`(M,1^n)`$ compile once and ask $P$ through $`F(n)`$. If the reply is negative, then $`t\gt n`$, since $`t\le n`$ would imply $`a\le F(t)\le F(n)`$. If positive, the source eventually accepts. Enumerate its finite histories by increasing time starting at zero until the first accepting time is found, then compare this time to $n$. An equivalent scan stops at $n$ if earlier. This uses the same machine for all inputs. A positive preliminary answer **can** occur too soon.

For each fixed $M$, compilation costs a constant. Computing and writing the bound and running the one inspector at this fixed $V$ cost a polynomial in $`n+2`$ by composition. For empty $M$ the search never starts. Otherwise its work, excluding ordinary input handling, is bounded by one finite cost depending on the actual first hit of $M$. No algorithm has to find that constant or either exponent. Negating the final answer once handles the absence convention of [Chen and Flum, Proposition 6](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=8). Compare [SYNTH's rounded grid](../logic-synth-minority/grid.md#from-a-logarithmic-detector-to-full-bounded-inspection) at `b8d2de8a7880f92fca1fda41fb673d8995b85342`. In both settings it is a **truthful positive reply** that authorizes the potentially enormous search. Searching on every input, or enumerating all words through the translated bound in order to decide whether to search, has no such time justification on an empty source.

## Using an inspector inside the caller

In fact $`U\Rightarrow B`$ even without a supplied weak compiler. For each $M$ build a binary predicate on nonnegative integers $z$ that accepts only $`z=2^i`$ and tests whether $M$ first accepts at time $i$. Use binary $`z+1`$ as in [the literal interfaces](../logic-clock-recoding/literal.md#three-interfaces-reused-from-the-clock-results). Converting the numeral and scanning the power cost polynomial time in $`L(z)`$. Enumerate all instruction-index sequences through $i$ and take the least legal accepting time if any. There are $`2^{O_M(i+1)}`$ sequences, with polynomial simulation and reset time per sequence. One simulation uses at most $`i+1`$ cells per source tape, origin and last move included. Store one sequence and reuse the same prefixes. A copied input, counters, and ordinary shifts fit effective simultaneous time $`2^{O_M(L(z))}`$ and space $`O_M(L(z)^2)`$. Those interfaces give a promised verifier with the single accepted length $`a=D_M(2^t)`$ if finite, for an effective strictly increasing polynomial $`D_M`$ dominating its argument. Otherwise it is empty. The clock construction itself is independent of $n$.

Use $U$ to test $`t\le n`$. Only on yes find the first time by search and use

```math
 F(n)=
 \begin{cases}
 n & t\gt n,\\[0pt]
 D_M(2^t)+n-t & t\le n .
 \end{cases}
```

The map is strictly increasing, including at the change since $`D_M(2^t)\ge t`$. If $`t=0`$, the second branch starts at zero with argument one to $`D_M`$. For each nonempty $M$, both the search and even writing the fixed $`D_M(2^t)`$ symbols cost a finite constant for that $M$, with polynomial overhead for $n$. For empty $M$ only the first branch runs. This uses the same freedom in the polynomial as in the inspection transfer, now available because **the caller has the unrestricted algorithm**. There is no computable clock claim.

The same three deductions hold with the [common charged interface](../logic-clock-recoding/oracle.md#interface) including the verifier's separate unit budget on question cells. For the return one may use the polynomial bound between and across replies there. Simulate every question literally. Clear any unfinished question between simulated runs with a discarded reply, or copy each completed question from a work tape. For the forward construction the $i$ simulated steps visit at most $`i+1`$ question cells. No oracle is present in the ordinary implication.

## Consequences

For ordinary machines $W$ yields $`U\iff C\iff P`$. By [Chen and Flum, Theorem 34](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=31), $U$ is equivalent to a p-optimal proof system for tautologies. Their [Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) and the [bounded-order comparison](../../../../../../STATE.md) give the corresponding invariance inspector. The disjunction on the sentence and its negation tests invariance through the bound, accounting for size zero separately when appropriate.

Since $`U\Rightarrow B\Rightarrow W`$, even $`\neg B`$ would imply $`\neg U`$ and thus $`\mathrm P\ne\mathrm{NP}`$ in the ordinary setting. If $`\mathrm P=\mathrm{NP}`$, polynomial tautology testing gives a p-optimal system by printing its input when valid and a fixed tautology otherwise. Alternatively the joint unary bounded acceptance language is in $`\mathrm{NP}`$ for explicit descriptions. The implications do not supply $U$ from the weak compiler alone. The oracle tests concern machine access only.
