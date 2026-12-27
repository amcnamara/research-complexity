# More linear checks or narrow scans still fail on a bilinear law

**SUPPORT · circuit · hand obstruction.** At the [same dimensions](exposure.md#experiment) there is a law on which even an arbitrary simultaneous system of binary linear equalities on the enabled word gives exponentially small advantage when combined with short oblivious computations as below. This includes **all** the projections in [the multiple-list test](masks.md#several-lists-for-variable-negative-totals) with a common prefix band, even if one uses far more lists than required there. A separate joint circuit of $`O(P^2)`$ gates using only the union of $`O(\lg P)`$ independent witnesses has advantage one with high probability over those witnesses.

The proof combines a restriction to two words of exactly $H$ ones, an interval argument for oblivious branching programs, and the bilinear comparison bound of [the earlier scalar test](https://github.com/amcnamara/research-complexity/blob/fbb8ebc3faa931178eea409e656ea0255df6c483/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/scores.md). An example of the broader branching program and communication literature is [Borodin, Razborov and Smolensky, On lower bounds for read-k-times branching programs](https://www.cs.toronto.edu/~bor/Papers/lower-bounds-read-k-times-branching.pdf). Here all estimates, including the passage to paired advantage, are proved directly.

## Two restrictions at the same weight

Put $`m=P/2-1`$. Use a binary $`m\times m`$ matrix $C$ chosen below. Before augmentation take distinct unit directions $`u_i,v_j`$ for $`1\le i,j\le m`$, two more $`u_*,u_0`$, then $`\theta`$ and $g$ dummy directions. Put $`t=u_*+\sum_i u_i`$ and designate $`t+\theta`$ and the $g$ dummies as $F$. The variable pairs are

```math
 (u_i,u_i+\textstyle\sum_j C_{ij}v_j),\qquad
 (v_j,v_j+\theta),\qquad
 (u_*,u_*+\theta),\qquad (u_0,u_0).
```

Add a variable copy of each dummy. Let $`a,b`$ be independent uniform $m$-bit strings. The word $W$ chooses the indicated positions in the first two sorts of pairs according to $`a_i,b_j`$ respectively, then the first member of the two fixed pairs. The word $Y$ adds all dummy positions. Put $`z=a^{\mathsf T}Cb`$ over the binary field. The unique combination of the chosen pair positions with the ordinary coordinates of $t$ uses all the $`u_i`$ choices, the $`v_j`$ choices indexed by ones of $`C^{\mathsf T}a`$, and the first anchor $`u_*`$. It sums to $`t+z\theta`$. The chosen positions are independent by their pivots. With $`F,t`$ the full matrix has rank $`P+d`$ and $`F,t`$ are independent. Hence $W$ gives the independent positive endpoint at $`z=0`$ and $Y$ the independent negative endpoint at $`z=1`$.

With the fixed [orthogonal augmentation](exposure.md#an-admissible-law-with-scattered-relevant-positions) write

```math
 L_0(a,b)=E(W),\qquad L_1(a,b)=\overline{E(Y)}.
```

Both words have exactly $H$ enabled positions for **every** $`a,b`$. Use the equal mixture of $`L_0`$ conditional on zero parity and $`L_1`$ conditional on one parity. For every setting the wrong-orientation $H$-word is a subset of the negative paired with the correct-orientation $H$-word. For example at $`z=0`$, $`L_1\subseteq\overline{L_0}`$. Thus for a monotone $T$, writing $`T_i=T(L_i)`$ and $`\mathbb E_j`$ for expectation given $`z=j`$,

```math
 \Delta_\mu(T)\le\tfrac12
 (\mathbb E_0 T_0-\mathbb E_1 T_0+
  \mathbb E_1 T_1-\mathbb E_0 T_1). \qquad (1)
```

All raw positions of either word are constants, individual bits or their opposite signs. Neither monotone test receives any free complement.

## The restricted class

Take the following parameters for sufficiently large $m$.

```math
 h=\lfloor(\lg m)/8\rfloor,\qquad
 s=\lfloor m/(4\cdot 2^h)\rfloor,\qquad
 B=\lceil 128 h^2 4^h\rceil .
```

On each of $`L_0,L_1`$ require that the accepting event be a disjoint union of at most $J$ events, each of which can intersect **all three** of these conditions, in its own way.

1. Any affine system over the binary field in the $`2m`$ bits, with no bound on the number of equations or their rank.
2. An oblivious deterministic branching program of width at most $w$ and total length at most $`mh/2`$. It has an arbitrary fixed list of queries to individual bits, counting repetitions, and arbitrary transitions between at most $w$ states at each step. The order can interleave both sides and the two occurrences of a bit in its physical pair in any way.
3. At most $p$ real comparisons, each comparing an arbitrary function of $a$ against an arbitrary function of $b$. In particular this includes arbitrary weighted sums of the physical positions compared with fixed thresholds.

These descriptions apply only to the two restricted functions. All of the above resources are free for the lower bound. Then

```math
 \Delta_\mu(T)\ \le
 6 J w^{B/2}(s+1)^p\,2^{-s/4}. \qquad (2)
```

This is $`2^{-\Omega(P^{7/8})}`$ for polynomial $w,J$ and $`p=o(P^{7/8}/\lg P)`$. For example a conjunction of all the fixed-target projection tests in [masks.md](masks.md#price-of-the-shared-computation) reduces at weight $H$ to the simultaneous equations on the **whole** word, together with checks of the allowed prefix bands. The selected subset has no other possible value. For a common order, intersect the allowed count sets and scan once, keeping just a running count and a failure state. Even several orders can be concatenated within the stated length bound. Polynomially many different proposed projected totals on one map can be handled as disjoint events. Any one test with a $`O(\lg P)`$-bit projection and arbitrary readout of the final value also fits. Extra choices depending on samples drawn **before** the fresh input can be fixed first.

## Why the bound holds

Choose $C$ with no zero column and rank at least $`s/2`$ on every $`s\times s`$ submatrix. For a uniform binary matrix the chance of a zero column is at most $`m2^{-m}`$. In a fixed square, if rank is at most $`\lfloor s/2\rfloor`$, some $`\lfloor s/2\rfloor`$ rows span the rest. Conditioning on those rows costs no probability, and each remaining row lands in their span with probability at most $`2^{-\lceil s/2\rceil}`$. A union bound of $`2^{2m+s}2^{-\lceil s/2\rceil^2}=o(1)`$ proves existence. Fix such a $C$ for the entire class.

In either half at least $`m/2`$ bits are queried at most $h$ times in the chosen program. Split the query sequence into $B$ intervals of length at most $`\lceil mh/(2B)\rceil`$, allowing empty intervals. Independently color intervals red or blue with equal probability. Count those lightly read row bits all of whose queries are red, and those lightly read column bits all of whose queries are blue. Each count has expectation at least $`m/(2\cdot 2^h)`$. Each indicator is independent of indicators with disjoint query intervals. Each nonconstant indicator can overlap with at most $`h\lceil mh/(2B)\rceil`$ indicators, including itself. Thus each variance is at most $`mh\lceil mh/(2B)\rceil\le m^2h^2/B`$ for large $m$. By Chebyshev the chance either count falls below $s$ is at most $`32 h^2 4^h/B\lt1`$. Fix colors attaining both, retain $s$ row and $s$ column bits of these types and condition on every other bit.

The remaining $`x,y`$ are independent uniform strings of length $s$. Each interval reads at most one side. For any specified sequence of states after the intervals the event of seeing it is a rectangle. Determinism makes the accepted event a disjoint union of at most $`w^B`$ rectangles. Parity is now

```math
 z=\alpha(x)+\beta(y)+x^{\mathsf T}My
```

with binary rank of $M$ at least $`s/2`$. On a rectangle of side probabilities $`u,v`$, the absolute expectation of $`(-1)^z`$ times its indicator is at most $`\sqrt{uv}\,2^{-s/4}`$. Indeed apply Cauchy–Schwarz on the row side, then average the squared column sum over $x$. Only pairs $`y,y'`$ with $`M(y+y')=0`$ survive, of probability at most $`v2^{-s/2}`$ including the column restriction. The same bound holds with the affine system imposed. Its indicator is the average of signs of all binary linear combinations of the equations, including their constants. Each term just changes the two local signs. This handles arbitrary rank without any enumeration cost in the estimate.

Within each program rectangle, a real comparison sorts the rows so the accepted rows at a fixed column form a prefix. Split that prefix into dyadic intervals with at most one per length, padding the order to $`2^s`$. At a given length the resulting rectangles are disjoint on both projections. Intersecting them over comparisons preserves that property for each fixed tuple of lengths. The sum of square roots of their areas is at most $`\sqrt{uv}`$ by Cauchy–Schwarz. Sum over at most $`(s+1)^p`$ tuples. The original disjoint program rectangles have total area at most one, so the sum of square roots of their areas is at most $`w^{B/2}`$. Average out the conditioned bits and sum over the $J$ disjoint events. This gives

```math
 |\mathbb E T_i(-1)^z|\le J w^{B/2}(s+1)^p\,2^{-s/4}.
```

Finally $`\delta=\mathbb E(-1)^z=2^{-\mathrm{rank}(C)}\le 2^{-s/2}`$. For each $T_i$ the conditional expectation difference in absolute value is $`2|\mathbb E T_i(-1)^z-\delta\mathbb E T_i|/(1-\delta^2)`$. Substitution in (1) proves (2).

## Joint computation on the same law

In the first orientation the witness uses all row bits and the first anchor. Every row sign is exposed by a fresh sample with probability at least $`1/8`$, since conditioning on a row assignment gives even parity with probability at least one half. For a specified column $j$, the vector $`C^{\mathsf T}a`$ has bit $j$ set with probability one half, and equals the single unit at $j$ with probability at most $`2^{-\mathrm{rank}(C)}`$. When bit $j$ and some other bit are set, specifying either sign of $`b_j`$ and even parity has probability one quarter over $b$. Hence each column sign is exposed with probability at least $`1/32`$ for large $m$, including the first-orientation mixture weight. The first anchor is exposed in the first orientation, the second in the other. For the latter, the normal of $Y$ has value one on $`\theta`$ and zero on $`u_*`$, so its value at $`u_*+\theta`$ is one. The normal gives the complemented witness by [the same row-space argument](exposure.md#an-admissible-law-with-scattered-relevant-positions). Consequently $`\lceil64\ln(4m+2)\rceil`$ draws expose all required positions except with probability at most $`1/(4m+2)`$ by a union bound.

For each orientation form both indicators of each product $`a_i b_j`$ used by $C$, one AND for truth and one OR of zero indicators for falsity. Interchange the pair wires for the complemented orientation. Accumulate both signs of the parity as in [the address circuit](exposure.md#linear-monotone-size-on-this-same-adverse-law), at six gates per further product. Select even or odd respectively using the anchor positions. The total cost is at most $`16m^2+3`$ binary gates for this one output. This accepts all supported positives and rejects their complements.

The missing implication is any reduction of general shared monotone gates to the stated event descriptions at the two $H$-words. Such a reduction with small parameters would contradict this very computation. In particular a bank of arbitrary gates combining intermediate states of many different projection runs need not be a conjunction of equalities or a computation in the allowed total query length.
