# Preserving a particular formula can cost more than inspection

**PROOF · candidate bounds.** Use the [two-head definitions](compiler.md#scope-and-answers). An unrestricted common target and a target with a specified proof access restriction pose different questions. Here we require the latter. Every statement concerns exact ordinary formula strings with the pinned common branch. Proof length includes the branch bit.

- One sound two-sweep producer in $`C_2`$ has **no polynomial-length simulation** by any sound squared-gap producer in $B$. Almost all outputs of this family require $`2^{\Omega(\sqrt n)}`$ proof bits for a fixed such target at the indicated lengths $n$. This scale is attainable with a suitable target.
- For each $`d\ge2`$, a fixed-crossing producer can be simulated in $`D_d`$ by a polynomial-time proof map of length $`O((n+1)^d)`$. The exponent is necessary already for that two-sweep family.
- For $`e\gt d\ge2`$, there is a uniform compiler from $`D_d`$ to $`D_e`$ with custom length $`\lceil m^{e/d}\rceil`$ on custom inputs of length $m$. On one fixed sound source this is sharp to leading order, even allowing arbitrary choices of proofs. In the opposite direction no expansion is needed.

These obstructions apply to targets **inside** the stated classes. They leave intact the common-target criteria for [unrestricted targets](compiler.md).

## A formula with a cut in the middle

Take $`n=2^r`$, $`r\ge1`$. For any two $n$-bit strings $x,y$ define a negated CNF $`F_n(x,y)`$. Use the variables $`X_0,\ldots,X_{r-1}`$ as a binary index $I$ and $`X_r`$ as a bit $Z$. For $`0\le i\lt n`$, expand $`I\ne i`$ as the disjunction of the $r$ literal tests that the respective bit differs. Write $`[Z=b]`$ as the one signed literal requiring that bit. Print the following clauses inside the negation, with fixed delimiters.

1. In increasing order of $i$, print $`(I\ne i)\lor[Z=x_i]`$.
2. In decreasing order of $i$, print $`(I\ne i)\lor[Z=1-y_i]`$.
3. Append $n$ tautological clauses $`X_j\lor\neg X_j`$ on the fresh consecutive names $`j=r+1,\ldots,r+n`$ in increasing order.

The cut follows group 1. The prefix depends only on $x$ and the suffix only on $y$. At any assigned index exactly the corresponding pair of clauses still constrains $Z$. Both can hold precisely when $`x_I\ne y_I`$. The last group always holds. Hence

```math
 F_n(x,y)\in\mathrm{TAUT}\quad\Longleftrightarrow\quad x=y.
```

The diagonal formulas are distinct and different from $`\tau`$. **Every** mixed string is legal flat syntax, with the same name sequence at a given $n$. Before the fresh names the retreat is at most $r$. The fresh names increase. All names and total bit lengths are polynomially bounded in $n+1$. The last group ensures at least $n$ distinct variables, so the [pinned truth-table map](../logic-proof/sparse.md#source-and-costs) needs at least $`2^n`$ padding bits to return such a formula. This condition matters. A different common surjection that specially recognizes the family might give it short proofs.

A fixed producer in $`C_2`$ prints $`F_n(x,x)`$ on every custom $x$ of such length $n$, else $`\tau`$. Read $x$ forward for group 1, then backward for group 2, pausing at the current bit while emitting its clause. Print group 3 without moving. All cuts, including marker cuts, are crossed at most twice. Length, indices, signs and formatting require logarithmic work, and a fixed polynomial clock covers all printing. This source is globally sound.

## Counting the strings that a bounded gap can reach

Fix **any** sound target $E$ of the two-head type, with nondecreasing gap cap $g(m)$ and the same work, output and branch rules. Let $`N_E(n,s)`$ count the diagonal strings $x$ above for which $`F_n(x,x)`$ has an $E$-proof of total length at most $s$. For $`1\le s\lt 2^n`$ we claim

```math
 N_E(n,s)\ \le\ 2^{g(s)+c_E L(s)^2}
 \qquad (1)
```

for some fixed constant $`c_E`$. Neither a proof selection algorithm nor a time bound on selection is needed.

For each reachable diagonal choose one short proof. It must be custom by the padding and fallback facts. Cut its actual successful run just after emitting group 1. Record the following data.

- The custom length, control, step count, work tapes including heads and visited extents, length-track position and the two named proof positions. Include the number of bits already emitted and the finite parser with partial tokens, running maximum and all filter counters if implemented incrementally.
- Exactly the common proof symbols in the closed interval from the lesser head position to the greater, with markers supplied by length.

The first part has an encoding in $`O_E(L(s)^2)`$ bits including the proof length, since all clocks are polynomial for this fixed target. The second has at most $g(s)+1$ data bits. Positions give its length, so pad the fields to fixed widths. There is no readable copy of the emitted prefix in the state. The host can buffer it for release, but makes only the specified tests.

Suppose two distinct labels $x,y$ have the same record. Form a proof using the first word through the larger cut position, then the second word thereafter. Length and markers agree. The first run through the cut is unchanged by monotonicity. Starting at that state, the second continuation is unchanged too, since both heads see only positions at or to the right of the smaller cut position, where the new word agrees with the second word. This includes all pauses and any exchange of leaders. Time, visited extents and every gap through the terminal state pass. The output is $`F_n(x,y)`$, whose syntax and names pass too. Even with sign codes of different lengths the clock is respected by the matched elapsed time. No fallback can intervene. Soundness now forces $x=y$, a contradiction. This proves injectivity into the records and (1).

This is the distinguishing-pairs argument of [Glaister and Shallit, Theorem 1](https://cs.uwaterloo.ca/~shallit/Papers/nfa.pdf#page=2) applied at a cut of the **output**. The extra interval in the record pays for the portion of the supplied proof that may be used on both sides.

### Consequences of the count

In $B$ take $`g(s)=L(s)^2`$. Choose $`\epsilon_E\gt0`$ small enough that for $`s=\lfloor 2^{\epsilon_E\sqrt n}\rfloor`$ one has $`(1+c_E)L(s)^2\le n/2`$ for large $n$. At most a $`2^{-n/2}`$ fraction of source labels then have such short proofs. In particular **no** polynomial-time proof map to a sound $B$ competitor can work on all strings of the two-sweep source. This does not depend on how the map might handle malformed inputs.

In $`D_e`$ use $`g(s)=\lfloor s^{1/e}\rfloor`$. For $`1\le s\le n^e`$, $`L(s)\le eL(n)`$. Take a fixed integer $`K\gt c_E e^2+1`$. For large $n$ put $`s=(n-K L(n)^2)^e`$. Then $`s\lt2^n`$, and (1) shows that at most a $`2^{-L(n)^2}`$ fraction of labels have proofs of length at most $s$. Thus almost all the diagonal outputs require at least $`(1-o(1))n^e`$ bits. These fraction statements concern the uniform label $x$, not a distribution on target proofs.

## A short compiler for fixed crossing bounds

Take a fixed $`C_b`$ description $A$ and a fixed $`d\ge2`$. There is a $`D_d`$ description producing only genuine custom outputs of $A$ or $`\tau`$, with a proof map on all strings. On custom length $n$ put

```math
 J=b(n+1),\qquad W=B_0(n+2),\qquad M=W^d,\qquad P=M-(J+1)W.
```

There are $n+1$ marker-inclusive cuts. Every **actual** move crosses a cut, so $J$ bounds the number of moves on any source run surviving the filter. A stay or clipped move is simulated as a stay. Choose a constant block width $`B_0`$ large enough for the fields below and for $`W\ge J+2`$ at all lengths. Then $`P\ge W\ge n+1`$. The final length is $`O_{A,d}((n+1)^d)`$ regardless of the degree of the source's time bound.

Use the same left prefix $`1^n0^{P-n}`$ and the same intrinsic gap schedule as in [the full history](compiler.md#verify-before-releasing-any-bit), with $J$ instead of the time clock. The difference is the meaning of a row. Row zero gives the marked proof $x$ and zero counts. Each of the $n+2$ blocks stores its marker or bit, and except at the last position a count in $`[0,b]`$ for the cut immediately to its right. Use fixed binary codes. A later row represents the proof and the counts **after a move**.

1. Validate the initial row with the leader. Simulate the source with its own length, original time, space and name checks, saving the current proof symbol. Work tape contents are genuinely simulated on the new work tapes. The original clock and parser take only additional counters. A stationary source instruction requires no input progress.
2. On a move from $i$ to $j$, compare the current and next rows in lockstep. Check the same proof everywhere, increment the count only at $`\min(i,j)`$, forbid overflow, and retain the symbol at $j$. The row pointer now advances by one. Process this even on a move into a halt. If no row remains, fail. For a successful halt verify the remaining rows as unchanged copies through the endmarker.
3. Output can be streamed from the simulation. **On any failure discard the entire stream** using the [stationary timeout rule](compiler.md#enforcing-the-cap-and-simulating-a-supplied-proof). The outer clock is chosen to cover all valid work, including every copy comparison and counters. The gap is intrinsic, including during any forced timeout. For the explicitly end-delimited prefix-free formula encoding one can also hold the bit completing the outer formula until all checks pass. If a proper prefix is already printed on failure, halt with that incomplete prefix, and the syntax filter gives $`\tau`$. If no bit is printed, output $`\tau`$ directly. This shorter construction relies on host filtering for late faults. The preceding full-history compiler prints the fallback itself.

For every accepted layout, induction on moves gives one immutable $x$, the exact counts, and a faithful source simulation through the halt. For an original $x$ with a legal run, the map constructs these rows by computing the actual run and counts, copying through the unused rows. If the checked answer is $`\tau`$, the map may instead supply $`1^{M}`$ on the custom track, which fails the prefix test even at $n=0$. Producing this proof, including checking the original answer, takes polynomial time. The empty and common branches are copied unchanged. The procedure is exact whether or not the source is sound. No array of $n$ counters resides on a verifier work tape. The checked adjacent rows carry that array.

In particular a constant number of sweeps admits the claimed upper bound. For $`b\ge2`$ the reverse-order diagonal example supplies the lower bound on the exponent. For $b=1$ a synchronized forward scan suffices.

## Changing the power cap

Take $`e\gt d\ge2`$. A proof in $`D_d`$ with custom part $x$ of length $m$ is mapped into $`D_e`$ by adding a zero prefix to the custom part, making its new length

```math
 M(m)=\min\{u\ge0:u^d\ge m^e\}=\lceil m^{e/d}\rceil.
```

This integer map is strictly increasing. For $m\ge1$,

```math
 (m+1)^{e/d}\ge(m+1)m^{e/d-1}\ge m^{e/d}+1.
```

Also $M(0)=0$ and $M(1)=1$. Invert by bounded integer comparisons on the length track. Reject a missing length or nonzero padding. Advance both heads synchronously over the padding, stopping **on** its last bit as a virtual left marker, or at the physical left marker when no padding is needed. Check each prefix bit on arrival. The right marker is already correct. The virtual positions now differ from the physical ones by a common shift, also through clipping. Provide the original binary length track internally.

Simulate the original description with its own budget checks. Refuse an illegal virtual step before moving. For every legal gap $g$,

```math
 (g^e)^d=(g^d)^e\le m^e\le M(m)^d.
```

Thus even the final gap is intrinsic on every input. The [simulation rule](compiler.md#enforcing-the-cap-and-simulating-a-supplied-proof) supplies exact fallback for a late failure. Valid outputs fit after increasing only description constants and the clock. All translated strings, including an invalid source proof, have the original answer. Every other target proof has a source answer or $`\tau`$. The common and empty branches require no changes. The proof map runs in polynomial time including the padding. From $`D_e`$ to $`D_d`$ the identity proof map works by enforcing the smaller original gap.

### Sharpness for power changes

Use the **increasing** order of indices also in group 2 of $`F_n`$. This preserves (1) because the cut, the mismatch test and the name bounds are unchanged. One fixed sound $`D_d`$ source realizes all these diagonals at custom length $`m=n^d`$ as follows. For the indicated powers of two $n$ check $`m=n^d`$ and the prefix of $m-n$ zeros. Advance together to the first of the last $n$ bits. The leader prints group 1 from these bits, reaching the right marker while the trailer waits. The trailer prints group 2 from the same bits, also in increasing order, while the leader waits. Print group 3. Invalid lengths or padding give $`\tau`$. The maximum gap is $n$ and is respected on all inputs. The new order is important for this particular one-way schedule.

At those lengths the compiler to $`D_e`$ writes exactly $`1+n^e`$ bits including the branch bit. For **every** fixed sound $`D_e`$ target, almost every one of the $`2^n`$ canonical source proofs at this length requires more than $`(n-KL(n)^2)^e`$ bits by (1). This is $`(1-o(1))m^{e/d}`$. Therefore no smaller leading constant works uniformly in the worst case. This lower bound concerns the cost of writing exact proofs in a restricted target. It gives no obstruction to an unrestricted common target.

## Matching costs for translations into the small gap

The lower bound for $B$ has a general counterpart. Even for **every** $R$ candidate there is an exact proof map to a $B$ candidate at the cost of writing a long pad. For every fixed $`D_d`$ source the exponent can be reduced. The following table gives custom lengths at source length $m$.

| Source | New custom length |
|---|---|
| $R$, including a fixed-crossing source by the pinned simulation | $`m+2^{\lceil\sqrt m\rceil}`$ |
| $`D_d`$ | $`m+2^{\lceil m^{1/(2d)}\rceil}`$ |

In each row let $M$ denote the new length. The map places zeros before the original custom word, preserves the other branches, and is computable in time polynomial in its **output plus input** length. Both length functions are strictly increasing, including at zero. Test a proposed length by integer power comparisons for the rounded root, capping trial values at the available length plus one. To test the exponential, first compare its exponent with the available bit length. Thus invalid lengths incur only polynomial time and logarithmic counter space in the supplied target length. Reject an unmatched length or a wrong pad to $`\tau`$.

For $R$, move synchronously and store the remaining $m$ bits on a work tape. Since $`m\le L(M)^2`$, the entire source proof is available for exact simulation, including dry run and replay if desired. The original work and parser fit with increased coefficients. For $`D_d`$ use the shifted virtual marker and the original budget checks just as in the power change. Now

```math
 g^d\le m\quad\Longrightarrow\quad
 g\le m^{1/d}\le \lceil m^{1/(2d)}\rceil^2\le L(M)^2.
```

The target gap is intrinsic in both cases. A synchronized implementation in the second case can also keep just the live interval in work storage.

The two-sweep diagonal source needs $`2^{\Omega(\sqrt m)}`$ bits for almost every label at its displayed lengths. The increasing-order $`D_d`$ source at $`m=n^d`$ similarly requires $`2^{\Omega(m^{1/(2d)})}`$ by (1) for a $B$ target. Hence the two rates in the exponent are tight up to constant factors for worst-case exact simulation into the small gap. **Neither upper bound is a polynomial-time translation in source length.** Conversely $B$ embeds with unchanged proofs in every $`D_d`$ via its one-forward-head simulation and two synchronous heads.

## Formal scope

[Cut.lean](Cut.lean) checks replay of an output trace on an agreeing interval, concatenation at equal states, the selected-index clash equivalence, uniqueness of the label given soundness of the joined trace, and the integer transfer of the gap bound. The moving heads may coincide or exchange order. Lean 4.19.0 reports `propext` and `Quot.sound` for `splice` and `uniqueLabel`, only `Quot.sound` for `guard` and only `propext` for `powerTransfer`. The trace model assumes the state carries all relevant control. Its instantiation, the CNF expansion, record count, asymptotics and concrete compilers remain hand proofs.
