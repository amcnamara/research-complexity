# What the outward pass alone can certify

28 December 2026 · Supervisor · [Realization](../../../../../OBLIGATIONS.md) · Conditional candidate

**Retain [WIDTH's signed window calculation](https://github.com/amcnamara/research-complexity/blob/2adac5246197e1f180e33fe370b62f8585076bda/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/windows.md) under its two label checks.** The path test changes one factor at a time. At separation at most $`6P`$ there can be at most five intermediate starts. Inserting the actual successor pairs terms of opposite sign unless the designated end is that successor. At the boundary the single variable payload costs one extra reading above the two retained records. No conditioning on a product of signed factors is justified.

With the additional [positive list experiment and window moments](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/blocks.md#moments-for-actual-payload-words), the return labels can be left entirely free. The outward pass can even have repeated labels. The cost below adds the number of possible occurrences to the window length. A separate bound for unlabelled data uses probabilities of coincident outward windows.

## Interface and claim

Use the [joint ordered laws and pass assumptions](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/result.md) on the one-isolate square with fixed winners, hidden columns and no inventory. Fix the common positive setup. The schedule writes $N$ symbols, moves to the guard and returns through them in reverse. Holds are allowed. At index $i$, from zero, $`A_i`$ is the symbol left on outward departure and $`B_i`$ is the first read on return. A symbol is from a fixed finite alphabet. It may include data, flags and address digits.

Require the specified [scans, phase test, live slot and movement verification](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/passes.md), including at a putative first error, and the recognizable aligned switches of the list experiment. All identities must hold under the additional permitted observations. Take $F$ to pay for setup, the pass tests, a constant number of measured switch endpoints, indexed records and disputed comparisons. Let $P$ be physical slot spacing and $W$ bound all relevant buffer positions as in the cited proof. Levels are capped at graph order $n$.

For $`1\le u\le q\le N`$ let $`U_i(u),V_i(u)`$ denote the positive list readings of the outward and return windows **ending** at $i$ in outward order. Index them by $`I_u=\{u-1,\ldots,N-1\}`$. A reading has conditional mass one when summed over its terms. In a common observation the entries agree with their respective indexed records, tested one dispute at a time.

Suppose each index $j$ is covered by some interval of length $u$ ending at $t$ with the following property. For every word $v$ possible at $`U_t(u)`$, there are at most $m$ indices $`i\in I_u`$ at which $`U_i(u)=v`$ can have positive probability. No restriction is placed on the possible return words. Then every pair $`A_j,B_j`$ agrees in joint support at level
```math
 O_e\big(F+P+(q+m)(1+\log(W+2))\big).
 \qquad (1)
```

It suffices to bound the possible positions of the **label part** of $v$, since the whole word implies that label word. The set of positions may also be taken after fixing a positive outward reading at $t$ and the disputed pair. Thus a bound on the number of compatible positions after this conditioning suffices. A bound on repetitions in each of many separate full words need not bound that union of positions.

## Proof

For a permitted external observation $E$, use
```math
 a_i=\Pr(U_i(u)=v\mid E),\qquad b_i=\Pr(V_i(u)=v\mid E).
```
I use the following part of [WIDTH's identity (2)](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/blocks.md#moments-for-actual-payload-words).
```math
 \sum_{i\in I_u} R(i)a_i=\sum_{i\in I_u}R(i)b_i
 \quad\text{for }\deg R\le 2m.
 \qquad (2)
```
Indeed for degree $l$ add $l$ ordered counters with replacement strictly before the last slot of the moving window. Old terms transfer. At an append with last index $i$, the counters sum successively to $`i^l`$ by conditional length, even with a signed adjacency term retained. Only then evaluate that boundary with its positive list. Take the two recurrences from their respective empty ends to the same turn. Matching a fixed alphabet letter uses the same bounded local read as matching a bit, since the table is fixed. Taking linear combinations gives (2). The argument uses the counter count at the largest conditioning level, with all lists and factors present. It requires no simultaneous evaluation of every window. A second copy of the list already in $E$ costs only another constant multiple of $q$ short readings and two measured endpoints. The $`2m`$ counters each need short comparisons. This gives (1).

Assume a mismatched pair at $j$. Retain one positive term for its two full timed readings and insert a positive outward list term on the covering interval. This is $E$. Write $v$ for the resulting full word. Since the backing measurements agree under every allowed further reading, $`a_t=1`$ and $`b_t=0`$. Choose the set $S$ of possible outward endpoints of $v$ under $E$. For a set $T$ write
```math
 R_T(z)=\prod_{i\in T}(z-i)^2 .
```
Use $`R_S`$ in (2). The left side vanishes. Nonnegativity of **actual window probabilities** on the right gives $`b_i=0`$ outside $S$. Next take $`R_{S\setminus\{t\}}`$. Only $t$ can contribute on either side and its multiplier is positive. Thus $`a_t=b_t`$, a contradiction. In fact, for a fixed $E$ and $v$ the whole probability vector transfers when its outward support has size at most $m$.

**Degree test.** For any positive odd $m$, on indices $`0,\ldots,2m`$ set the outward mass to $`\binom{2m}{i}/\binom{2m}{m}`$ on odd indices and zero elsewhere. Set the return mass to the same ratio on even indices and zero elsewhere. The outward support has size $m$ and the centre values are one and zero. Every entry belongs to $`[0,1]`$. The moments agree through degree $`2m-1`$, since the alternating binomial sum is a difference of order $`2m`$. Hence dropping one degree can fail in the numerical step alone. This comparison imposes no additional conditional identities and gives no lower bound on named laws.

## A stream with no short unique address

Modify the [grouped stream](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/streams.md#arbitrary-payloads-with-a-counter-bit-alongside). Keep $r$ low-to-high counter positions, $`2^r`$ groups and $`N=r2^r`$ independent data bits. Put $`h=\lfloor\log_2 r\rfloor`$ and $`m=2^h`$. At each outward sweep write the low-end flag and only the low $`r-h`$ counter digits, filling the remaining label positions with zero. Keep the actual counter intact. On return allow every label and data value at each slot. The counter and phase alone control movements, including the turn and stopping. A parity bit can still compare the data bits across both passes with a chosen final mode.

The low-end flag forces alignment of each entire group word. Its visible digits fix the group index modulo $`2^{r-h}`$. Thus every such word has exactly $m$ possible group positions from the labels, and at most $m$ using the full symbols. The label stream repeats a period of length $`r2^{r-h}`$ exactly $m$ times. For large $r$, each label interval of length at most $r$ has another occurrence by shifting one period forward or backward within the stream. This also holds for any fixed multiple of $r$ eventually. There is no short unique label cover. Even if each masked digit can be chosen freely when written, equality of a full group still forces those same low digits.

The change uses a fixed number of extra tracks on the existing short counter. Initialize one live mark per counter position. On each full sweep retain alternate live marks starting with the second, so their count becomes its floor half. Whenever the result is nonempty, mark the highest remaining unmasked position on the reverse sweep. Stop at an empty result. This marks exactly the top $h$ positions and costs $`O(r^2)`$ transitions. The sweep bits, extra tracks and delimiter are fixed-alphabet. The [ordered counter test](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/passes.md#short-counter-and-the-absence-of-earlier-exits) still reads all $`r+2`$ nonblanks. Each adjacent update of this list and the finite state forces the alternating flag, nonemptiness bit and next mask, independently of the data. No extra slot is needed. The stream head can stay at the initial blank until this preparation ends. The enlarged fixed program permits all return labels on the prescribed sweeps, so a premature exit cannot be justified by a label failure.

Use the same padding of $`r^2`$ unused zeros and horizon $`H=2^{r+\lceil\log_2(r+1)\rceil+c_0}`$ with a sufficiently large fixed $`c_0`$. The changed frame still has length $`b=\Theta(r^2)`$. On the same [phase criterion](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/streams.md#phase-and-decision-costs) use the new frame indices, since their numerical values can change. For index $j$ their binary length is $`\Theta(r^2)`$ with successive lengths in ratio tending to one. Thus $`H^6=o(j)`$, and choosing the greatest $r$ with $`j^3`$ no larger than each successive record denominator gives denominators $`j^{3+o(1)}`$ along an unbounded sequence. The cited sufficient test with time $`O(j^2)`$ and side at least $`j^7`$ holds there. The level with $`q=r`$, $`m\le r`$, $`P=O_e(b+1)`$, $`\log(W+2)=O_e(r)`$ and the cited pass budget is $`O_e(1+\log n)`$. Apply the [three-record argument](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/streams.md#how-many-records-are-charged) after the deterministic input and counter reads are verified. This gives existence of an accepting history from the laws, hence one balanced graph at that order under the compiler premise. These remain easy sizes. Either final parity mode can be decided directly because a genuine return reads exactly the outward data.

## Unlabelled windows with few collisions

Here is another consequence of the same interface, at (1) with just **two** moment counters. Use arbitrary binary payloads with no labels. Choose a length $q$ window ending at $t$ covering index $j$. Then
```math
 \Pr(A_j\ne B_j)
 \le\sum_{i\in I_q\setminus\{t\}}(i-t)^2
       \Pr(U_i(q)=U_t(q)).
 \qquad (3)
```

To prove this, condition on a positive disagreement term with the outward list at $t$ as above. For its word $v$ use (2) at degrees zero and two, meaning the constant and the square centred at $t$. Then
```math
 1\le \sum_i a_i=\sum_i b_i
 \le \sum_i(i-t)^2b_i=\sum_i(i-t)^2a_i
```
because $`b_t=0`$. Multiply by the term's mass and sum over the disagreeing terms. The right side only increases on including agreeing terms as well. For each $i$, sum away the two timed records with both outward lists present. By the common restriction rule, the result is exactly the right side of (3). The products here are ordinary simultaneous probabilities of two short lists, including their common entries when they overlap.

Suppose in the unlabelled stream with the reduced three-record bags that every distinct pair of such outward windows has collision probability at most $`2^{-q}`$. Then the sum of all $N$ mismatch probabilities is at most $`N^4 2^{-q}`$. It suffices to take $`q=\lceil 4\log_2 N\rceil+1`$ when this fits. Indeed sample the tree of record bags using the conditional law of each child given its overlap with the parent. The common marginals imply by induction that each sampled bag has its given law. Every required pair has this law in a bag. The union bound therefore gives positive probability of no mismatch anywhere. Other constraints hold in support, yielding one accepted history. This is an existence conclusion, weaker than exclusion of every individual mismatch.

The collision hypothesis holds if the outward bits in the union of each two windows are independent and fair. For a shift $`d\gt0`$, the $q$ equality edges join positions at offset $d$ and form disjoint paths, so each edge costs one independent equality even for overlapping windows. No such uniformity follows merely from the availability of arbitrary writes. For instance, a true all-zero stream has collision probability one. This estimate concerns the given law and leaves the unrestricted logarithmic question open.

## Verification

[ReturnSupports.lean](ReturnSupports.lean) checks the degree and zeros of the squared product, positivity off the specified set, transport of every individual mass from the polynomial identities and the conditional inequality for (3). Five declarations passed Lean 4.19.0 at trust zero with warnings treated as errors. The identities, list interface, scan and graph arguments remain hand proofs.

Run `python3 -B return_supports.py` here. [The controls](return_supports.py) tested 5,533 isolated entries with integer masses, 16 odd multiplicities for the lower-degree failure, 2,044 group labels, 339,083 nonunique windows and 495 collision probabilities. The original [WIDTH controls](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/controls.py) for windows and holds were replayed on 2,400 prefix totals and 256 stream pairs. These are component tests. Independent review and priority remain open. First check that the outward list can be retained as part of $E$ while the two other lists or the degree counters are being summed, and that the conditional time reserve covers the actual modified counter sweeps.
