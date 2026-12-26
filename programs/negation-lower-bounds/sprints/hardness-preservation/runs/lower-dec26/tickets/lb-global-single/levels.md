# What a pure list tests on the full orbit space

Use [the game and sizes](support.md#model), with **all** orbits allowed at every position of the appropriate sign. The results apply to native HALF-CLIQUE itself and to any invariant Boolean function $F$. Let $K$ be the integer capacity and $t=2K-1$. Write $f(a)$ for the bit on orbit $a$. In either test class call the directed pair $`a\to b`$ weak if $`d_s(U_a,U_b)\lt\delta`$, for $`0\lt\delta\le1`$.

## One assignment, separate tests

There is **no** single-orbit alternating list of $t$ weak links if and only if there is one assignment of integer scores $`z(a)\in[0,t]`$, with $`z(a)\bmod 2=f(a)`$, such that

```math
 f(a)\ne f(b),\quad z(a)\gt z(b)
 \quad\Longrightarrow\quad
 d_s(U_a,U_b)\ge\delta .
\qquad (18)
```

This is a test for **one common rank** $`\lfloor z/2\rfloor`$ with a **different** distinguishing circuit allowed for each ordered inversion. It is enough to consider scores nondecreasing under input inclusion.

Indeed, (18) forces a strict increase along every weak link between opposite bits. Starting at least at one, the score would end above $t$. Conversely, if no such list exists, set $z(a)$ to the greatest **number of positions** of a weak alternating path starting on yes and ending at $a$. Use zero if unreachable. No path can have more than $t$ positions, since its first $t+1$ would be forbidden. Singleton yes paths are allowed. The parity follows from alternation. Append a weak link of opposite sign to a longest path, or use a singleton yes when the source is unreachable. Thus (18) holds.

If an input of orbit $a$ is contained in one of orbit $b$, coupling by the same relabelling makes the mean of every positive test on $b$ at least its mean on $a$. For opposite signs this gives a weak link. For equal signs any last incoming link to $a$ remains weak when redirected to $b$. Singleton and unreachable cases present no problem. This proves monotonicity. In the invariant-test game the gap of an orbit pair is zero or one. Its zero relation is transitive, so this last redirection even works for any same-sign weak pair in that game.

By [amplification](support.md#from-one-bad-pair-to-a-cut-of-the-relation), at polynomial prices and inverse polynomial margins the local requirement is equivalent, up to polynomial price, to **exact** separation of each inverted pair of orbits. The circuit for a pair may be arbitrary outside those orbits in the unrestricted-test game. In the invariant-test game it stays invariant everywhere. For native families with ordinary polynomial HC available on all sufficiently large orders, [the directed comparison (7)](https://github.com/amcnamara/research-complexity/blob/d68c9ac7a5ce0ba8d709dccd7eebb2311368992a/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-redesign/games.md#comparing-both-games) makes these price regimes equivalent on invariant laws. This last additional premise is unnecessary for (18).

## What changes with mixtures

Consider a fixed assignment $z$ satisfying the parity and range conditions. For each $`p\gt q`$ of opposite parity ask for one positive test accepting **all** words of score $p$ and rejecting **all** words of score $q$. If the price per such test is $B$, one can build two polynomially related families of score cuts at **the same capacity**, one for a score everywhere at most $z$, the other for a score everywhere at least $z$.

For each $`1\le i\le t`$ write

```math
 A_i=\{p\in[i,t]:p\equiv i\pmod2\},\qquad
 B_i=\{q\in[0,i-1]:q\not\equiv i\pmod2\}.
```

Use integer indices. OR over $`p\in A_i`$ the AND over $`q\in B_i`$ of their separating tests. Call the result $`T_i`$ and add $`T_0=1,T_{t+1}=0`$. The price per interior test is at most $`K^2(B+2)`$. On a word of score $z$, the following are forced.

* Every $`T_i`$ with $`i\le z`$ of the same parity as $z$ passes.
* Every $`T_i`$ with $`i\gt z`$ of opposite parity to $z$ fails.

The index just before the first failure is at most $z$ and has the right parity, since $`T_{z+1}=0`$ and an earlier failure also has parity opposite to $z$. The last passing index is at least $z$ and has the right parity since $`T_z=1`$. Their cuts are prefix ANDs and suffix ORs, respectively. Either table has joint price at most $`tK^2(B+2)+t`$. Invariance of the tests carries over whenever imposed. The two resulting ranks can differ from the initial assignment and each other.

Thus **existence** of a cheap rank at polynomial $K$ is equivalent at polynomial prices to some assignment with joint separators for every descending opposite pair of levels. The reverse implication just takes a cut of the cheap score. For comparisons of the **very same** assignment the [earlier all-support criterion](https://github.com/amcnamara/research-complexity/blob/f158767e549a98269cd9ced21f1a7b40a8a73080/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-invariant/game.md#a-test-with-unrestricted-positive-circuits-for-the-redesigned-cuts) still applies. The present existential result only needs opposite levels. Together with the [alternating criterion](https://github.com/amcnamara/research-complexity/blob/01c32161baa7157015daa8db9f5464d6f91a59ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md#proof) it locates the difference between the two games. In the pure game each test need only work on two orbits. In the mixed game a single test must work on two entire levels, with freedom to redesign the assignment.

## A failure localized to two levels on one original link

A quantitative statement retains part of the actual mixed law at both positions. For any assignment $z$ with the required parity and range, let $`P_0,\ldots,P_t`$ be any list of invariant alternating laws. Put

```math
 L=\left\lceil8(2n+1)/\delta^2\right\rceil,\quad B=Ls+2L^2,\quad
 S=K^2(B+2),\qquad \tau=\frac1{4tK^2}.
\qquad (19)
```

Suppose every link has gap at price $S$ **strictly below** $1/(2t)$. Then on some link $i$ there are $`p\in A_i,q\in B_i`$ and invariant probability laws $P,Q$ satisfying

```math
 \begin{aligned}
 &P[z=p]=Q[z=q]=1,\qquad d_s(P,Q)\lt\delta,\\[0pt]
 &\tau P\le P_{i-1},\qquad \tau Q\le P_i .
 \end{aligned}
\qquad (20)
```

Domination is pointwise. Thus a submeasure of absolute mass $`\tau`$ on each side suffices, allowing fractional retention on a boundary orbit. The pair is allowed to be on a no-to-yes link. It does not have to equal the original conditional laws. The statement applies even with position-dependent support restrictions since it uses only submeasures of the original marginals.

**Choose the link.** The sum over links of the drops of the indicator $`[z\ge i]`$ is one. At position $i$, $z$ has parity opposite to $i$, so $`[z\ge i]=[z\ge i+1]`$ there, and the two exterior indicators are one and zero. This uses the **same** interior law twice. No circuit for these indicators is assumed. Choose a link with drop at least $1/t$. On the left the high side consists of levels $`A_i`$, and on the right the low side consists of levels $`B_i`$.

**If (20) fails for a level pair, buy a test with small errors on those levels.** Use the unnormalized restrictions of the left and right marginals to levels $p,q$, respectively. Denote them by $`\lambda,\nu`$. If either has mass below $`\tau`$, the constant rejecting or accepting test respectively has both errors below $`\tau`$. Otherwise take all pairs of probability laws dominated by $`\lambda/\tau,\nu/\tau`$. The assumed failure implies advantage at least $`\delta`$ against every such pair. Indeed one may drop invariance of the pair because averaging its two laws preserves domination and cannot increase the gap.

Finite minimax against this product of polytopes gives a mixture of tests at price $s$ with mean $R$ whose expected drop is at least $`\delta`$ against **every** such pair. Take the bottom $`\tau`$ mass of $R$ under $`\lambda`$ and the top $`\tau`$ mass under $`\nu`$, splitting ties if necessary. Write $u$ for the largest value taken in the bottom part and $w$ for the smallest in the top part. After normalization these are allowed laws, so

```math
 u-w\ge\delta,\qquad
 \lambda[R\lt u]\lt\tau,\qquad \nu[R\gt w]\lt\tau .
```

The first inequality follows by bounding the two tail means by their endpoints. For the strict inequalities take exactly the first and last quantiles reaching the desired mass. By the [same sample bound](support.md#from-one-bad-pair-to-a-cut-of-the-relation), some $L$ tests drawn from the mixture give a count strictly larger on every word with $`R\ge u`$ than on every word with $`R\le w`$. Threshold that count. This test of price $B$ has absolute left and right errors below $`\tau`$ on the selected levels. If invariant tests are required all the sample tests are invariant, hence so is the threshold.

**Combine.** If (20) failed for every such pair on the chosen link, use the same OR of ANDs as above. A missed high word on the left incurs a failure for at least one pair involving its own level. A spurious acceptance on the low right incurs a failure involving that right level. The sum of error masses is at most $`2K^2\tau=1/(2t)`$. Thus at price $S$ the drop is at least $`1/t-1/(2t)=1/(2t)`$, a contradiction.

This use of bounded reweighting is related to [Klivans and Servedio, `4.2, Definitions 11 and 13](https://www1.cs.columbia.edu/~rocco/Public/ml05.pdf#page=10). Here each side has its own arbitrary reference law and the separator must be positive in a specified direction. The proof above uses finite minimax and concentration directly.

## The remaining native implication

Suppose at fixed polynomial $K$ the mixed lists exist eventually at every polynomial price and inverse polynomial gap, yet at some requested polynomial price and margin infinitely many orders admit no pure list. On **those orders** use (18) once, before increasing prices. Take any higher polynomial price $s$ and any inverse polynomial $`\delta`$, then request mixed hardness at (19). Formula (20) yields two opposite score levels of that very assignment where every individual orbit inversion is cheaply separable but two substantial sublaws resist all tests at $s$. The levels and link can depend on the larger price and margin. The assignment can also be chosen afresh from any local witnesses at the original price.

Showing this cannot happen on the full native orbit space would suffice for the proposed implication. The [restricted native construction](labels.md) and [total control](control.md) show why individual separation or invariance alone cannot do so. Equally, a mixed hard pair on two levels at one link does not by itself assemble a whole alternating list.

## Checks

Use `python3 -B levels.py` and the [Lean command](support.md#checks) with `Levels.lean`. [The finite checks](levels.py) compare paths to all bounded scores in 12,288 relation and capacity cases, including 1,270 admitting a score. They check 1,538 prefix and suffix cases including 606 with both bounds strict, and 1,067,220 weighted tail comparisons including 192,376 with positive mean drop. [Four Lean declarations](Levels.lean) cover parity, selection of a last passing index, the path equivalence for an abstract directed relation and the two score bounds given the forced tests. Monotonicity under input inclusion, pricing and the quantitative localization are hand proofs.
