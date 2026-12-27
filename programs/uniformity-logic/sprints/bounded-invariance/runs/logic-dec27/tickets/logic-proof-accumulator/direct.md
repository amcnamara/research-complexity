# A hierarchy for producing the exact string

Use the [parent register model](../logic-proof-sweeps/joins.md#model-and-result) at `1bc5836b037bba3356a2cc6cb6c19d77accf68bc`. Here is a quantitative reason why flattening the joins cannot by itself settle either writer implication.

## Definitions and result

Set $`L=L(m)=\lceil\log_2(m+2)\rceil`$. A custom proof supplies a checked path at parameter $m$, with typed length $`(m+2)^D`$ large enough for all its choices and zero padding. A nondeterministic path has a fixed polynomial clock, $`O(L^3)`$ work per tape and $O(L)$ initially empty write-only binary strings. It inserts individual bits at either end or appends a different string to a string and empties the donor. It never reads, copies or drops the strings. A final permutation concatenates them all. One deterministic forward decoder reads the resulting raw word with stays, knowing its length and $m$. It has a polynomial clock, $`O(L^2)`$ work per tape and the [original host](../logic-proof-sweeps/direct.md#model). Check the flat negated CNF syntax, indices below the clock bound, squared-logarithmic name retreat and all final moves, counting origins and allowing a last-step halt. Any fault, failed check, invalid path or timeout discards the whole result to $`\tau`$. Keep the empty proof and common truth-table padded branch.

Let $`A_h`$ have $h$ designated accumulators. A join may only append a whole ordinary register to an accumulator, consuming the donor. No accumulator is a donor. Ordinary bit insertions at either end, including in accumulators, remain allowed. Thus $`A_0=B_0`$ has no joins, $`A_1`$ is the ticket class, and $`B_{\ast}`$ permits arbitrary consuming joins.

**Candidate theorem.** Fix any integer $`h\ge0`$. Allow the source $O(r)$ registers and $O(U)$ raw bits with $`1\le r=r(m)\le L`$ and $`m\le U=U(m)\le (m+2)^a`$. Use bounds computable from $m$ in polynomial time and cubic-log space. Define

```math
 H=\left\lceil(rU)^{1/4}\right\rceil.
```

1. Every such $`B_{\ast}`$ producer has exact $`A_0`$ images of full length $`2^{O(H)}`$, writable in time polynomial in the expanded length. All target outputs are original outputs or fallback.
2. One sound $`A_{h+1}`$ source at those budgets has, against **each** fixed sound $`A_h`$ target, a family of distinct strings of which a fraction tending to one require more than $`2^{\epsilon H}`$ proof bits at every sufficiently large $m$. Here $`\epsilon\gt0`$ can depend on the target. Its register and raw length bounds at its own parameter can be the full parent bounds.

In particular both direct polynomial simulations asked about fail, even allowing arbitrary replacement proofs. This includes constant register budgets and the case $r=L$. The lower bound is about a fraction of distinct **outputs** in the displayed family. It makes no sampling assumption on malformed proofs.

## Upper bound by buffering short operands

At the new parameter $`M=2^{DH}+m`$ take a sufficiently large fixed $D$ that $`m\lt 2^{DH}`$ and $H$ dominates the old logarithm up to a constant. The latter estimate follows from $`U\ge m`$. Handle small parameters with larger fixed coefficients. Recover $m$ by removing the high bit, recompute the type and reject all other types, including $M=0$. Compare bit lengths before forming large powers. All such tests fit the new budgets even if the old cubic computation to recover $r,U$ is needed. On typed lengths $`L(M)=\Theta(H)`$.

Store strings up to length $`s=\lceil H^3/r\rceil`$ explicitly, with total space $`O(rs)=O(H^3)`$. When a bit or a join first makes a string long, create a fresh piece of length greater than $s$. A piece uses two write-only streams, for the prepend and append ends. A later short operand can be folded into the appropriate end by individual insertions in the correct order. Represent a long string by a list of pieces and concatenate lists on a long-long join. The latter operation changes just the index lists in work space. Every original bit in a newly created piece stays in it. Thus the sets of bits charged to creations are disjoint, so there are at most

```math
 O(U/s)=O(rU/H^3)=O(H)
```

created pieces altogether. The same argument permits an upper bound on a path to be checked as it runs, rejecting overflows. At halt write any remaining short strings separately, and give the corresponding permutation of all piece streams including empties. No physical join was used. The bookkeeping and clocks fit, and the decoder receives exactly the original word. To identify the old parameter for this decoder one may prefix the word by a dedicated self-delimited binary $m$ register. Check the type or rely on its prior verification by the path, and subtract the header length for the virtual decoder. Simulate all original bounds at $m$ before accepting a result. The prescribed choice history and padding are computable from a supplied proof by simulation, including sending failures to the empty proof and copying the two fixed branches. This extends the [short-buffer argument](../logic-proof-sweeps/joins.md#no-joins-and-a-bounded-number-of-long-joins) to unrestricted joining at the expanded parameter.

## Two orders on a block of labels

Take $K$ the smallest power of two at least $`\max(8192,r)`$. There is a permutation $`\pi`$ of $K$ items such that every subset of size between $K/4$ and $3K/4$ has at least $K/64$ membership changes in the natural order or in order $`\pi`$, counting adjacent changes without wrapping.

Indeed there are at most

```math
 R=2\sum_{j=0}^{K/64}\binom{K-1}{j}
 \le 2\cdot 64^{K/64}(1+1/64)^K
 \le 2^{1+K/8}
```

binary strings with so few changes. The first bound follows by choosing the initial bit and switch locations. The second weights the binomial sum by powers of $1/64$. The last uses $`1+x\le 2^{2x}`$ for $`x\ge0`$. For each fixed balanced subset a random order gives a uniform string of its weight, with at least $`\binom K{K/4}\ge 4^{K/4}`$ possibilities. Thus the union bound over subsets with few changes in the first order is at most $`R^2/2^{K/2}\lt1`$.

Guess a permutation on the path and check the property by looping over $`2^K`$ subsets, polynomial time since $K=O(L)$. The table and counters fit cubic work. A writer for a supplied path need not find a good permutation. For counting, fix one successful permutation per parameter for the entire family.

## A sound producer

Put $p=h+1$. Let $b,n$ be the largest powers of two at most $H/K$ and $`H^3/(32pK)`$ respectively. Ignore finitely many small parameters where these are unavailable or $b$ is too small. Use $b$ blocks, each containing $K$ independently chosen $n$-bit labels. The raw word has $p$ copies of the same sequence of blocks in the same order. In each block print all labels in natural order and then all labels in order $`\pi`$. Each label is printed in increasing bit order. Hence the raw data cost $`2pbKn\le H^4/(16K)\le U`$ for large parameters.

For each copy use an accumulator and $K$ donors. On choosing any bit, append that bit separately to every accumulator and to the corresponding donor of each copy, holding the bit in control. After the block consume the donors in permutation order into their respective accumulators. Reuse the empty donors at the next block. The final permutation puts the accumulators in order. Include a short fixed-format header for the dimensions and permutation at the start of the first accumulator, for $O(U)$ total raw length. This supplies all decoder parameters even for a cubic-space scale computation.

### Why equality is forced across all appearances

A group consists of all printed clauses of one appearance of a label. Use index fields for a block, a label within that block, and a bit index. Write $D$ for the disjunction of their binary mismatch literals at the current triple. Use two additional selector fields $A,B$ each selecting one of the $2p$ appearances of that label, and one bit $Z$. For non-power-of-two counts map extra selector codes to appearance zero. For each bit value $v$ at appearance $q$ print the following inside the negation, expanding the guards into literal disjunctions.

```math
 D\lor (A\ne q)\lor [Z=v],\qquad
 D\lor (B\ne q)\lor [Z=1-v].
```

For aliases of zero print an extra clause of the corresponding kind for each alias code. Finish with $m$ tautological clauses on consecutive fresh variables. A chosen triple and two selector values activate exactly one clause of each kind. Hence identical copies give a tautology, and **any two intact appearances disagreeing on any bit give a refutation**, even if every other sign at $Z$ is arbitrary. The tail enforces at least $`2^m`$ padding bits on the common branch. The decoder uses $`O(L^2)`$ work including the permutation and counters. Choose fixed coefficients for the names, output, syntax and time. Every successful path is sound and every failed one discards. Fixing the permutation gives $`2^{bKn}`$ different strings.

## A cut in generation time

Fix a sound $`A_h`$ target $E$ and a full length cap $`m\le S\lt 2^m`$. Write $`l=L(S)`$. For each displayed output with a short proof choose one. It is a successful custom proof. Attribute each bit printed by the decoder to the raw cell at which that step started, even during long pauses. The bits at a cell form one consecutive interval, possibly empty. Give each such bit the time of the path insertion of that cell. A marker's bits have time zero. One may place both markers on the early side throughout.

After path step $u$ mark those output bits with time at most $u$ **early**. The following features hold simultaneously.

- The early bits are a union of $`O_E(l)`$ intervals, corresponding to registers at that cut and the two markers. Each current nonempty register is a contiguous substring of the final raw word. Subsequent operations cannot split it. After decoding it still gives one interval.
- At most $h$ intervals are from accumulators. Call these compound intervals. Each other current register has seen only single-bit insertions since its last reset. Its contribution is a reverse chronological part and a forward chronological part. Thus outside the compound intervals, the early bits at this cut lie in $`O_E(l)`$ **disjoint monotone pieces**. These pieces are fixed at $u$. At any earlier cut each such piece has at most one internal change of mark. The bits late at $u$ are still late at every earlier cut.

### The information bound

At any cut call a label separated if one whole group of that label is early and another whole group is late. Use labels within a single block. Suppose at least $`d=K/1024`$ labels are separated there. Record the following in $`O_E(l^3)`$ bits.

1. The typed target parameter, the cut step and choice offset, path control, work contents, positions, extents and clocks, and lengths of every register. A path consumes its nondeterministic choices in order. All checks on padding and the path must survive. Include all host counters, raw length and the list of positions of the cut registers in the final raw word.
2. At both ends of each such raw interval give the decoder configuration, including all work, times, positions, extents, output count, parser and name monitor. Include a template monitor checking all syntax, order, indices, guards and tail with arbitrary $Z$ signs. It uses at most $`O(L^2)`$ bits, even storing the fixed permutation. Use boundaries before reading the first cell and after the last departure, treating an already halted decoder as stopped through all later cells. Include separate intervals for the markers. There are $`O_E(l)`$ interfaces of $`O_E(l^2)`$ bits.
3. Name the block, the $d$ selected labels and for each an early and a late group. Include their output offsets. This fits since $K=O(L)$ and clocks are polynomial.

For equal records take the path prefix of one proof and remaining choices of the other. The unreadable registers of the prefix have the specified lengths. The suffix works without changes to control or charges, including the permutation, and places the old register contents of the first proof into exactly the slots recorded in the second. Thus all early raw ranges are from the first proof, all late ranges from the second. Forward decoding with the common boundary configurations gives precisely the corresponding early and late ranges of **output**. This includes any partial tokens, a decoder that halts before the raw end, trailing silence and the last real move. The template monitor and original host accept. No fallback is available. A difference on any selected label now forces a false formula by the two intact groups. Hence the record determines those $d$ labels **jointly**.

A second exception is that the decoder emits a whole group while on a single raw cell or marker. Record which group, its boundaries, the starting decoder configuration and the held symbol including marker status. This costs $`O_E(l^2)`$. Determinism during the pause recovers the group's full label. These counts do not require a fixed proof layout across the family.

Appending all labels except the recovered ones gives injective descriptions in the two cases, choosing a first failure when needed. Thus at most the following fraction of the displayed outputs have a chosen proof with either exception, for a suitable target constant $C$.

```math
 2^{-dn+C l^3}+2^{-n+C l^2}. \qquad (1)
```

## Why every short proof must be exceptional

Suppose neither exception occurs. In each block $j$ separately take the first cut $`u_j`$ at which **some copy** has at least $K/2$ whole early groups in the first order. Since each marker emits at most parts of two groups without containing one, the threshold is not reached at time zero. It is reached by the end. A single new raw cell can meet at most two groups, since otherwise it would contain a whole group. Consequently **every** copy at $`u_j`$ has at most $`K/2+1`$ whole early groups in its first order. In particular every copy has a late bit there.

At this cut each copy of block $j$ must have at least $d$ internal changes of mark. Indeed, fix a copy with fewer. Fewer than $d$ of its groups can straddle the cut. Of the $K/2$ labels wholly early in the witnessing copy, fewer than $d$ can be wholly late in this copy's first order, by the separation test. Thus its own set $T$ of wholly early first-order groups has size between $`K/2-2d`$ and $`K/2+1`$. This is balanced.

Taking the mark of one bit per group gives at most the actual number of changes. In the first order this sample differs from membership in $T$ in fewer than $d$ places. In the second order it differs in fewer than $2d$ places, since only straddling groups in either order and separated labels can make a difference. Changing one entry adds at most two adjacent changes. Both membership strings therefore have fewer than $`5d\lt K/64`$ changes, contrary to the two-order property.

Now freeze the cut $`u=\max_j u_j`$, with a maximizing block $a$. Each copy of $a$ has a late bit at $u$. For any other block $j$ a compound interval at $u$ can meet at most one copy of $j$. Between any two of them lies a whole copy of $a$ because the block order repeats. With $h$ compound intervals and $h+1$ copies at least one copy of each other block avoids all these intervals. These selected output ranges are disjoint.

Look back at time $`u_j\le u`$ **within the selected range of each block**. At least $d$ internal changes are needed there. Partition the full text at the frozen cut into its monotone pieces, compound intervals and intervening late gaps. In a selected range containing $z$ internal partition boundaries, each of the $z+1$ resulting parts supplies at most one internal change even at the earlier cut, by monotonicity or persistent lateness. There are at most $z$ further changes across the boundaries. Thus $`d\le 2z+1`$. This argument allows a single piece to supply changes at different times in different ranges. Each partition boundary is inside at most one selected range. Summing over the disjoint ranges and using the $`O_E(l)`$ partition bound gives

```math
 (b-1)(d-1)\le C' l. \qquad (2)
```

The left side has order $H$. Choose $`S=\lfloor 2^{\epsilon H}\rfloor`$ with $`\epsilon\gt0`$ sufficiently small. For large $m$ this contradicts (2), and (1) tends to zero. Indeed $`dn=\Omega(H^3)`$, while $`n/H^2=\Omega(H/K)`$ tends to infinity. This proves the lower bound, including the case of no compound intervals.

## What the example does not require of an unrestricted system

A fixed unrestricted verifier can reconstruct the decoder template from the parameters, permutation and supplied labels and check every sign before release. It rejects a mismatch and uses the fixed branches for completeness. This verifies the displayed family in polynomial time, also when extra path claims disagree. A single system can do so with unary fuel even for variable template sizes. Neither the cut configuration bound nor the assumption that the mixed word is released is then available. The direct separation concerns targets inside the stated machine classes.

## Even one donor per accumulator suffices at constant width

Here is a smaller witness with the same exponent for $r=1$. In particular the separation of $`A_2`$ from $`A_1`$ needs just **two interleaved donors**. Use $H$ as above, a power-of-two number of blocks of order $H$ and one label per block of power-of-two length of order $`H^3`$. In each of the $p$ copies print that label forward then backward. At each bit append to the $p$ accumulators and prepend to their own $p$ donors, consuming the donors after each block. Use the same appearance selectors, with the bit index counted down in each second group. The raw length is $O(U)$.

Use (1) with $d=1$. Also exclude the event that an entire pair of groups from a copy has nondecreasing or nonincreasing origin times. Here give the left marker time zero and the right marker time one past all insertions. Both are still single monotone pieces, with fixed sides at each cut. Initially the left marker cannot contain a group, and the bound on new groups per cell still holds for the final marker. For disjoint time ranges this is already separation by a cut. A tie at the boundary of the groups has a common origin at one data cell. Either marker would force a whole group on that marker.

Cut immediately after insertion of the shared cell. In addition to the previous record require that its final raw position, symbol and the decoder state and offset at the group boundary agree. The portion of the later-in-generation group at the shared cell now agrees by deterministic decoding from the recorded cell entrance. Its other bits use strictly later insertions. The earlier group is intact on the prefix side. Thus mixing still forces equality of the selected label, at a cost of $`O_E(l^3)`$ bits. This excludes at most another $`2^{-n+O_E(l^3)}`$ fraction.

Just **before** the first time at which every block has at least one complete early group in some copy, at most two blocks can lack one. Use one missing block as the anchor, with a late bit in each copy. For every other block with a complete group, select a copy outside the compound intervals as above. It contains an early bit by nonseparation. Its pair cannot lie wholly in one monotone piece by the extra exception, or wholly in a late gap. Thus each of these disjoint pairs contains an internal partition boundary. This requires $`\Omega(H)`$ boundaries. Taking the constant in the length exponent small gives the same conclusion.
