# What the unary collapse does force

Assume that at a fixed membership oracle $A$ **every** unary $`\mathrm{NE}^A`$ language belongs to $`\mathrm E^A`$. For every binary $`L\in\mathrm{NE}^A`$ there is then a deterministic transducer with the same $A$ returning the lexicographically first $`h`$-bit word in $L$ or absence on $`1^h`$, with total time

```math
 2^{2^{O(\sqrt{h+1})}} .
```

This matches the [relative obstruction](intervals.md) in the order of the inner exponent. The constant can depend on the fixed language and oracle. The construction needs one deterministic decider for a particular unary test and a constant for its clock. It uses neither per-length information nor an effective transformation from the collapse hypothesis.

## What fails in the bit test

Recall the [singleton control](https://github.com/amcnamara/research-complexity/blob/2878c1d025cb794979da6172160b850fbf03ebf7/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-length/short.md#two-controls-at-every-oracle). At unary length $`k=h^2+j`$, take $`h=\lfloor\sqrt k\rfloor`$, $`0\le j\le 2h`$. Ask whether a word at length $h$ exists for $j=0$, or whether there is one whose $`j`$-th bit from the left is one for $`1\le j\le h`$. Reject for larger $j$. Guessing and verifying one word puts this test in unary $`\mathrm{NE}^A`$. Under the hypothesis the $h+1$ calls at lengths through $`h^2+h`$ cost $`2^{O((h+1)^2)}`$ in total. If there is at most one word per length, this returns the complete answer.

At length two the words `01` and `10` alone give positive answers for both positions, yet `11` is absent. Even closing up to a final interval by adding `11` leaves the same answers, still missing the minimum `01`. Unambiguous acceptance of each word does nothing to reconcile these tests. In fact at the constructed oracle the unary last-bit language cannot even belong to $`\mathrm{NE}^A`$, since that would give it deterministic linear-exponent time. Its complement is excluded for the same reason.

The [previous space simulation](https://github.com/amcnamara/research-complexity/blob/eaa4402520b36eeb742822d662dc4bb589f2e7fb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-prescribed/oracle.md#two-recursive-oracles) does reconcile them. A deterministic machine can enumerate the words in order and the clocked branches for each using $`2^{O(h+1)}`$ space including query and result tapes. One can retain the first successful word and answer its true bit at unary length $k$, or return the presence flag. Space $`2^{O(k+1)}`$ suffices even with the decoding. The earlier oracle that speeds up all one-bit unary computations in this space therefore gives quadratic-exponent output. Our last-bit test on $`1^h`$ already separates that stronger space hypothesis from the unary time collapse. The [earlier length comparison](https://github.com/amcnamara/research-complexity/blob/2878c1d025cb794979da6172160b850fbf03ebf7/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-length/controls.md#the-two-earlier-oracles-both-allow-the-quadratic-exponent-output) also explains why neither of those earlier oracles supplies this separation.

## One fixed unary language

Use the [same charging rules](intervals.md#one-charged-interface). Fix a nondeterministic program for $L$ with a clock $`2^{d(h+1)}`$ for some fixed positive integer $d$. Handle $h=0$ separately by finite branch enumeration. For $`h\ge1`$, put $`m=\lceil\sqrt h\rceil`$. Right-pad each $`h`$-bit word with zeros to length $`m^2`$, preserving its order. Read it in $m$ blocks of $m$ bits each, starting at position zero. We want the first feasible block at each step with all **earlier** blocks fixed to their true minima.

Define a single unary test $U$. For an input of length $k$, its ordinary binary length encoding must have the form

```math
  \mathrm{bin}(k)=1\,c(g)\,c(\mathrm{bin}(B))\,c(\mathrm{bin}(h))\,
                  [j]_m\,[z]_m\,0^{Bj}.
```

Here $`c(w)=1^{|w|}0w`$, $g$ is the description of any deterministic unary oracle decider program, $B$ and $h$ are positive integers in canonical binary, $`[v]_m`$ uses exactly $m$ bits, $`0\le j\lt m`$, and $`0\le z\lt 2^m`$. The parser checks syntax alone for $g$. Write $`k(g,B,h,j,z)`$ for this number. Reject length zero and malformed encodings. This is an unambiguous numerical coding even for $j=0$ and $z=0$. Decode by counting the unary length, checking self-delimiting fields and comparing remaining widths and the padding by binary arithmetic. Any purported value of $h$ is at most $k$ on successful parsing. Oversize fields can be rejected before generating any padding.

The following is the definition for **all** codes, fixed before using the unary collapse.

1. For each earlier position $`i\lt j`$ run the program given by $g$ on unary inputs of lengths $`k'=k(g,B,h,i,u)`$ for all $`0\le u\lt 2^m`$. Allow at most $`2^k`$ simulated steps per call, with real access to $A$. Reject the test on timeout or invalid output. For each $i$ collect the least $u$ giving yes. Reject if any earlier position has no yes. Concatenate the collected blocks in order.
2. Guess an $`h`$-bit word. Check that its padded form starts with the collected blocks and that block $j$ has numerical value at most $z$. Verify the original word by the clocked program for $L$.

This is a unary $`\mathrm{NE}^A`$ test. The binary length of each earlier number drops by $`B(j-i)`$, so $`k'\lt k`$. There are at most $`m2^m`$ calls. Constructing their inputs and bounded universal simulation, including every oracle operation, cost polynomial in $`k+2^k`$ per call with a fixed polynomial. For example, keep an explicit description, step counter and bounded tape contents, scanning them as needed and copying every submitted word to a real query tape. The simulated program's description is part of the input. No totality or good time bound for arbitrary $g$ is used. The number of calls, the final test and all setup together still take $`2^{O(k+1)}`$ time because $`h\le k`$. The definition never calls an unclocked copy of $U$.

## Choosing the description after the collapse

By hypothesis $U$ has a deterministic decider $D$ with $A$ taking at most $`2^{C(k+1)}`$ steps everywhere, for an integer $`C\ge1`$. Now choose $g$ to describe $D$ and fix $`B\ge1`$ with $`2^{B-1}\ge C`$. All calls made in the definition on these encodings finish within their clocks. Indeed, if $k$ has binary length $b$, an earlier code has length at most $`b-B`$ in binary, so

```math
 C(k'+1)\le C\,2^{b-B}\le 2^{b-1}\le k .
```

This order of choices matters. No constant for $D$ entered the definition of $U$, and $D$ need never construct its own code.

If the slice is empty, guessing fails for every threshold. Otherwise let $w$ be its least word after right padding. We claim that for each $j$ the decider on the chosen lengths accepts precisely the thresholds $z$ at least as large as block $j$ of $w$. Induct on $j$. At position zero there is no prefix to reconstruct. In general, each earlier simulated call has the correct answer by the time bound and correctness of $D$ for $U$. By induction the least accepted threshold at each earlier position equals that block of $w$. Thus $w$ itself witnesses all thresholds at or above its current block. A smaller threshold would exhibit a word with the same earlier blocks and a smaller current block, contradicting minimality. This proves the claim including the first position.

## Total time

Use $D$ at every threshold in every position, reporting absence if the first position has no yes. Otherwise concatenate the least accepted thresholds as fixed-width blocks and remove the trailing padding by taking exactly the first $h$ bits. There are at most $`m2^m`$ top-level calls. With $g$ and $B$ fixed, the largest binary length of a coded number is bounded by

```math
 O_{g,B}(1+\log_2(h+1))+2m+B(m-1)=O_{g,B}(m).
```

Thus the largest **unary input length** is at most $`2^{O_{g,B}(m)}`$. Writing each input, running $D$ with its own charged oracle access, scanning the replies and producing the exact output fit the claimed total time. This works for every oracle satisfying the premise, including nonrecursive ones. It applies in particular to final intervals by comparison with the minimum.
