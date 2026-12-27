# A fixed regular cover cannot prove that the original path has vanishing density

CLOCK · original trigger two · [clock obligation](../../../../../../OBLIGATIONS.md)

For $`n\ge2`$ let $`A_n`$ consist of the physical queues on the [single productive run](cuts.md), starting with the seed and ending at the exit, both included. Use increment digits. Thus $`|A_n|=J_n+1`$. This note proves the following restrictions on possible upper bounds.

* For each fixed $s$, a complete deterministic automaton with at most $s$ states whose language contains $`A_n`$ must accept at least a fixed positive fraction of **all** words of length $n$ once $n$ is large enough. Even choosing the automaton separately for each $n$ does not help.
* If the letter transitions permute its states, such an automaton must accept **every** word of length $n$ for large $n$. The underlying product statement still holds with any fixed prefix and suffix prescribed on the productive queue.

These tests read a queue as a finite word. Their state count is separate from the control that verifies the input. The conclusions concern counting a regular superset. No lower bound of positive density for $`A_n`$ follows.

## Exactly where an active scan is legitimate

On a prefix of length $h$ let $U$ be the forward scan entered active. An incoming bit $c$ adds to the old digit modulo four. Output two activates, zero keeps the old bit and one or three deactivates. For $`h\ge2`$, this map has exactly two cycles, each of length $`P_h=4^h/2`$. The final bit is active at $`a_h=(P_h+1)/3`$ inputs of each cycle.

At length two the first cycle in scan order is

```math
00,\ 10,\ 21,\ 31,\ 02,\ 12,\ 23,\ 33 ,
```

and the other is

```math
01,\ 11,\ 22,\ 32,\ 03,\ 13,\ 20,\ 30 .
```

Both have three active outputs. Passing to $h+1$, the extra digit increases by the previous final bit modulo four. Over one old cycle it advances by $`a_h\equiv3\pmod4`$, so all four extensions of every old point occur in one lifted cycle. Among the four extensions of a point, output two occurs once, with one further activation at output zero exactly when the old final bit was one. Thus $`a_{h+1}=P_h+a_h`$, giving the formulas by induction.

Now start the **physical** run from $`0^{n-1}2`$. For $`0\le r\le n-2`$ the queue at the start of row $r$ has the first $r$ digits possibly changed, followed by zeros through position $n-2$ and the final two (positions start at zero). Indeed the scan enters active and the first untouched zero either stays zero with inactive bit or becomes one and turns activation off. The rest of the zeros are copied. The entire emitted prefix before the final two cannot be zero, since that would require every one of the $n-1$ old prefix digits to be three. So the two is copied and activates the next row. The exit cannot occur inside these rows, since until this last step the original final two is still ahead, and at that step the prefix just emitted is nonzero.

Consequently $`J_n\ge n(n-1)`$. In these rows the first $h$ digits for $`h\le n-1`$ really do evolve by iterating $U$ from zeros. The argument grants only the initial rows. At width nineteen it guarantees eighteen full rows, nowhere near $`4^{18}`$ moves. It gives no right to reset the bit for later rows or to drop [the variable lap term](../logic-clock-sparse/lap.md).

## Arbitrary ends on one path

Take arbitrary words $u,v$ with $`h=|u|+|v|+2`$ and $`n\ge P_h+1`$. There is a queue on the path starting with $u$ and ending with $v$. In fact the first $`P_h`$ row starts include every initial block $`00yu`$ with $`|y|=|v|`$, by the extension property of the first active cycle. Scanning the first two zeros emits $10$ and deactivates. Choose $y$ so its scan entered inactive emits $v$. This is possible uniquely, since at each digit the current bit determines a permutation of outputs and the new bit is then determined. Stop after the first $`2+|v|`$ moves of this row. The old prefix now starts with $u$ and the new suffix ends with $v$. There are enough moves left to read $u$ on this same path.

This gives all fixed blocks, even at fixed offsets from the two ends. The [digit-one argument](pair.md) restricts adjacent pairs in aligned rows. Even within the original aligned rows all blocks after the initial two digits are unrestricted at fixed lengths for sufficiently large widths.

## Any bounded deterministic test

Let $s$ be positive and $`m=s^2+s`$. Suppose $`n\ge P_{s^2+2}+1`$, so in particular $`n\gt m`$. Let a complete $s$-state automaton accept all of $`A_n`$. Every prefix $u$ of length $n-m$ has an accepted completion to length $n$.

From the state after $u$, follow zeros until reaching a state $q$ on a zero cycle of period $`d\le s`$. This costs $`i\lt s`$ letters. There is a word $a$ of length below $`sd\le s^2`$ reaching $q$ from the initial state with length congruent to $`|u|+i`$ modulo $d$. Use a shortest path in the product with the length residue. By the endpoint result with empty suffix there is an accepted continuation after $a$ to length $n$.

From $q$ take a shortest path to acceptance with length congruent to $`n-|a|`$ modulo $d$. Again it has length below $sd$. At $q$ after reading $`u0^i`$ there are $m-i$ letters left, at least $s^2$ with exactly this residue. Traverse the zero cycle enough times and then take that shortest path. Thus there are at least $`4^{n-m}`$ accepted words. In particular this argument allows the whole transition table to vary with $n$.

The same restriction holds for fixed nondeterministic finite automata by tracking subsets. A finite list of fixed regular upper tests, used in union or intersection, is covered by their product automaton. No claim is made for arbitrary tests comparing positions with growing memory.

## Products of permutations

Let the four digits map to elements $`g_i`$ of a finite group $G$ they generate. Write $`[u]`$ for the product in reading order. For any fixed $u,v$, all sufficiently large $n$, and **every** word $w$ of length $n$, there is a queue $z$ on this path with prefix $u$, suffix $v$ and $`[z]=[w]`$. In particular arbitrary permutation automata on a bounded number of states can distinguish no excluded product at these widths. There are finitely many such automata for fixed size, so one threshold suffices.

### The group of input and output pairs

Consider paths of the active-bit control, with arbitrary old digits and the prescribed emissions. Let $H$ consist of the pairs of old and new products along loops from bit zero to bit zero. This is a subgroup of $`G\times G`$ by concatenation, since a finite submonoid of a group contains inverses. Both projections are onto. Digits zero, one and three copy in single-step loops. The old word $20$ emits $21$ in a loop, supplying the missing generator in both projections.

Let $`N=\{x:(x,1)\in H\}`$ and $`K=\{y:(1,y)\in H\}`$. They are normal in $G$ by conjugating with lifts under the two projections. In $`G/K`$ let $B$ be the quotient map and define $A(x)=B(y)$ whenever $`(x,y)\in H`$. The second kernel makes this well defined. It is a surjective homomorphism with kernel $N$. Write $`A_i=A(g_i)`$ and similarly for $B$.

Every path from zero to one with products $a,b$ satisfies $`A(a)h=B(b)`$ for the **same** element $h$. Append the fixed return on old digit zero, which emits one, to see that $`h=A_0 B_1^{-1}`$. Considering single edges from either bit gives

```math
\begin{aligned}
A_0&=B_0,\quad A_1=B_1,\quad A_3=B_3,\quad A_2 h=B_2,\\[0pt]
A_0&=hB_1,\quad A_1 h=hB_2,\quad A_2=hB_3,\quad A_3 h=hB_0 .
\end{aligned}
```

For an edge from bit one, precede it by a fixed path to that bit and cancel. In particular $`A_2=A_0 A_1^{-1} A_3`$. Hence $`g_2(g_0g_1^{-1}g_3)^{-1}\in N`$. Project further to $`G/(NK)`$. There $`B_2=B_0 B_1^{-1} B_3=A_2`$. The relation $`A_2 h=B_2`$ forces $h=1$ in this quotient, and the second line forces all four generator images to coincide.

Consequently any two products of length $n$ $x,x'$ agree modulo $NK$. More generally, for any $x,x'$ agreeing there write $`x^{-1}x'=d k`$ with $`d\in N`$ and $`k\in K`$. Then

```math
(a,b)=(x d^{-1}x^{-1},k)\in H,\qquad a^{-1}x b=x'.
```

This avoids assuming independence of old and new products. Indeed for addition in $`(\mathbb Z/3)^2`$ with digit images $`(1,1),(0,0),(2,0),(1,1)`$ the first coordinate of an old product equals the second coordinate of the new one on every loop. The single-edge identities hold for the two coordinate projections with $h=1$ in additive notation. Here $H$ has 27 of the 81 possible pairs.

### Force the observation on the real tape

Prepare one finite old word beginning in control bit zero. Enumerate $H$ in any order. For each pair, append a loop so that the cumulative products from the beginning are exactly that pair. This is possible by taking the inverse of the cumulative pair so far and multiplying by the target. Then append a fixed old word which, starting at zero, emits $v$. Write $`a_*,b_*`$ for its old and new products. Mark the observation time here. Append $u$ and a zero to return the control to zero. The last digit resets to zero from either bit. Repeat for the next pair.

By the two-end property there is one productive queue beginning with that entire finite word and ending in digit one, for all large enough widths. Its actual control is zero. The word is consumed within the productive run. Let $x$ be the initial queue product there. At the observation associated with $`(a,b)\in H`$ the queue begins with $u$, ends with $v$ and has product

```math
a_*^{-1}a^{-1}x b b_* .
```

For the desired $`[w]`$ use the pair which takes $x$ to $`a_*[w]b_*^{-1}`$. These two elements agree modulo $NK$ because all digits have the same image there, and the old and new words for the starred products have equal lengths. This proves the assertion. The large finite word serves only as an existence witness on the path. The machine uses the unchanged physical rule.

## Checks and scope

Run `python3 -B prefix.py` here. [The check](prefix.py) traces both active cycles through width eight, then uses a circular array without resets to test the endpoint claim at $`h=2,3,4,5`$, hence physical widths $9,33,129,513$. It also checks the two kernels and the common quotient conclusion for all 1,296 assignments of the four digits to permutations on three points and for the displayed two-coordinate example.

[Active.lean](Active.lean) verifies the four-extension count, the additive action on the extra digit, the orbit-lifting arithmetic and the final cancellation in the common quotient, conditional on the displayed edge identities and identification at digit two. From `lean/` run `~/.elan/bin/lean -t0 -DwarningAsError=true` on its relative path. Lean 4.19.0 printed subsets of `propext`, `Classical.choice` and `Quot.sound`. The inductions on widths and physical rows, automaton argument, quotient construction and forcing step are hand proofs.
