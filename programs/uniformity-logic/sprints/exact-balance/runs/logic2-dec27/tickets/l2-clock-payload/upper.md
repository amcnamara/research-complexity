# Recovering a row from its successor

CLOCK · [Construction and notation](capacity.md) · [Local recovery lemma](Guard.lean)

**Converse.** For an address of arbitrary $b$ bits and a fixed first symbol, no rate above $`\lambda`$ in [equation (1)](capacity.md) is attainable. With the external tape unchanged throughout and all three initial symbols required, no rate above $`\lambda/3`$ is attainable. With just the two nonempty cases the bound is $`\lambda/2`$. These bounds permit nondeterminism, including arbitrarily many failed proposal paths. The construction attains each leading constant.

There is a related count for arbitrary valid tables. Say that two descriptions agree if for every word and every inclusive transition deadline they have the same answer on existence of an accepting path. Under [the literal syntax](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) the number of different behaviors through description length $n$ is

```math
 2^{\lambda n-o(n)}\quad\text{and is }o(2^{\lambda n}).
 \qquad (6)
```

This concerns answers, with no preservation of path multiplicities. A larger count applies if raw strings matter. Both upper bounds also apply at a single deadline.

## What information can stay hidden?

An ordinary triple with nonnegative read and write indices and move zero, one or two has generating sum $F$. Redact the write when the move is stay by changing its index to zero. The resulting triples have generating sum $B$. At variable $`0\lt z\lt1`$ these are

```math
 F(z)=\frac{z^3(1+z+z^2)}{(1-z)^2},\qquad
 B(z)=\frac{z^3(1+z)}{(1-z)^2}.
```

For this overcount allow symbol indices of any size, even beyond the actual header. The equations include every unary terminator. A projected row retains its source and all its redacted triples. Charge its source field, **one bit** for the omitted target field, all redacted triple costs, and **one bit** for its contribution to the unary row count. At $z=x$ of (1) the row sum over all projections is

```math
 \sum_{i\ge0} x^{i+3}B(x)^d=A,\qquad A=x^3/(1-x),
 \qquad (7)
```

independently of the tape count $d$. In particular the redacted triples still pay for a zero write field on a stay.

If a row is immediately followed by another, the **source of the successor is the missing target**. Wherever the first row stayed on a tape, the read of the successor there is the missing write. This is true even if the successor itself stayed, since no read is redacted. The [Lean lemma](Guard.lean) `restoreRow` formalizes the local identity. Thus a pointer to a successor, using just its source and reads, replaces both omissions at once. It need not point to the same successor on every use. Any one actually following that instruction suffices to reconstruct the whole row.

Here are the strict inequalities used below:

```math
 e A\lt1,\qquad x^{1/3}F(x)\lt1 .
 \qquad (8)
```

Here $e$ in (8) is the base of natural logarithms. In (1), $`B(527/1000)\lt1\lt B(528/1000)`$. Substitute the upper endpoint in $`(11/4)A`$ and $`xF(x)^3`$ to get less than $0.86$ and $0.90$ respectively. Use $`e\lt11/4`$ by its factorial series. This slack pays for the exceptional final row and the choice of successor pointers.

## Counting loads

Consider a table of length at most $n$ meeting the loading convention. Take one successful path to the designated continuation for a given input. Keep the **set** of distinct rows used on that path. Every row of the set is a genuine row of the description. Erasing other instructions and duplicate copies preserves that path and cannot add paths to the continuation. In particular the kept set, the input and the designated handoff convention specify the output uniquely. An unrecognized dead end cannot count as a handoff.

For a literally unchanged input tape take three representative inputs, the empty string and long strings consisting entirely of zeros or entirely of ones. For a stationary head, length one suffices in both nonempty cases. Even if the head can move on a read-only tape, take both lengths greater than the uniform polynomial bound on load time, for example $`2^{b+1}`$ for all large $b$. Then these paths must use three **disjoint** row sets, because the first-tape reads in them are different. With any $g$ required cases of this form, pick the cheapest of the $g$ sets by sum of full row costs plus one per row. The header outside the row count costs $q+d+r+4$ including the row-count terminator. For $g=1$ this argument simply takes one input and also allows temporary writes. The following charge for the chosen set is at most $n/g$:

```math
 (q+d+r+4)/g+\sum_{\text{kept rows}}(1+\text{full row cost}).
 \qquad (9)
```

No names of discarded rows or count of their multiplicities need be retained.

Suppose the set has $m$ distinct rows with $m\ge1$. Mark the row used on the last step, even if used earlier too. Charge this one at its full cost plus one. Project the others as in (7). Each unmarked row has an occurrence followed by a row of the set. In **any** ordering of the $m$ original rows give its successor by an index in that ordering. From all the projections, the marked row and the indices, one reconstructs the full ordered tuple. Thus the codes for the $m!$ orders are distinct even when several projections coincide. The codes from distinct sets are disjoint. They can be weighted by $x$ raised to the reduced charge, which is independent of the order and no larger as an exponent than (9).

With $q,d,r$ fixed, the sum of these weights over sets with the same conventions is at most

```math
 x^{(q+d+r+4)/g}
 \frac{m\,m^{m-1}}{m!}
 \frac{x^3}{(1-x)^2}F(x)^d A^{m-1}.
 \qquad (10)
```

In fact there are $m$ choices of marked position, $`m^{m-1}`$ possible pointer lists and two ordinary unary state names on the marked row. Allow all records, even impossible ones. Divide by $m!$ as above. A choice of a marking and pointers for each set is enough. The case $m=0$ needs just the header and handoff conventions.

The factorial estimate $`m!\ge(m/e)^m`$ follows by integrating the logarithm. The sum of (10) over $m,q,d,r$ therefore converges by (8), since $`g\le3`$. It still converges with polynomial factors in the header numbers, for example choosing which state enters the continuation or which work tape carries the address. There are only $g$ choices of representative case. No tape-permutation quotient has been used.

**Turning weights into a bound.** For any countable set of records with nonnegative charges $c$ and $`\sum x^c\lt\infty`$, the number with $`c\le t`$ is $`o(x^{-t})`$ as $`t\to\infty`$. A fixed finite part contributes vanishingly after multiplication by $x^t$, and the remainder contributes at most its tail weight. Apply this to the sets above with one admissible marking each. For fixed $b$ the representative inputs are the same for all candidate payloads, so a kept set with its conventions cannot witness two different outputs. The counting bound is uniform in those inputs. Hence $`2^b`$ distinct addresses at common worst-case size $n$ require

```math
 2^b\le o(2^{\lambda n/g}).
```

In particular the limiting rate is at most $`\lambda/g`$ and a bounded additive overhead over $`gb/\lambda`$ cannot suffice. This last observation is consistent with the sublinear overhead of the construction. The proof needs exact recovery at the interface. If a purported encoding need only behave identically on some chosen downstream tests, different addresses need not yield different outputs.

## Counting deadline predicates

Take a valid table with the ordinary initial state and accepting halt. Preserve the target of a row entering that halt by a special pointer value. Replace all its writes by blank. Legality, including every left exit test, still uses the original reads and moves. Accepting halts have no outgoing instruction. Hence no answer changes at any deadline. Delete duplicates. One may restrict to rows occurring on accepting paths for this counting argument. A purely local alternative, useful for effective coding, is to delete iteratively any nonterminal row with **no** potential successor among remaining rows. Require agreement of its target with the successor source and agreement of its writes on stays with the successor reads. No accepting path loses a row, by induction over deletions. Remaining paths were possible before deletion, up to the irrelevant final writes. All tests include initial and last-tick acceptance.

For $m$ distinct retained rows project **all** of them. The pointer has $m+1$ possibilities including the terminal value. This time there is no exceptional full row. The weight sum at $x$ is bounded by

```math
 \sum_{q,d,r} x^{q+d+r+4}
 \left(1+\sum_{m\ge1}\frac{(m+1)^m}{m!}A^m\right)\lt\infty
 \qquad (11)
```

by (8) and $`(1+1/m)^m\le e`$. Ordering the set in all $m!$ ways still permits full recovery. A pointer to the terminal value restores a blank write on every stay and target $q-1$. No time horizon was encoded. The charge is at most the original length. The weight argument proves the little-oh upper bound in (6).

For the lower bound, use the [known-symbol loader](capacity.md) on words starting with binary zero and reject other words. After loading, compare the next $b$ bits with the address and reject a short word or a mismatch. For each $b$ all addresses give different behaviors, witnessed on words consisting of the prefix and the desired $b$ bits, with a common polynomial deadline. This does not require a correct load on words that start differently. If needed, allow arbitrary trailing padding so that even the single superlinear deadline on the padded length exceeds the comparison and load time. The length can be chosen uniformly polynomial in $b$ from the controller bounds. For any fixed $`\delta\in(0,\lambda)`$ take $`b=\lfloor(\lambda-\delta)n\rfloor`$. The tables fit for all sufficiently large $n$. Letting $`\delta`$ decrease proves the asserted exponential rate.

## Raw descriptions

For comparison let $y$ solve $F(y)=1$ in $(0,1)$, and $`\mu=-\log_2 y\approx0.9657604`$. Without any semantic identification, at $y$ a full row including one row-count bit has sum $`y^3/(1-y)^2=1/(1+y+y^2)\lt1`$. The ordinary header contributes $`y^{q+d+r+4}`$. Summing the geometric series for **ordered** rows and all headers gives finite total weight. Thus there are $`o(2^{\mu n})`$ valid literal descriptions through length $n$. This still applies if every spelling of the same predicate can receive a different reply.

The exponent is sharp for syntax. In [the equal-cost packing](capacity.md#packing-the-payload) allow all triples up to the cap, obtaining rate $`\mu`$ in the bank by the identical power-series argument. Use two states, source zero and target one in every row, $K$ tapes and alphabet size $`\max(3,J+1)`$. No index fields or decoding controller are needed when counting raw ordered descriptions. All strings of the packed blocks give distinct valid tables and the extra unary bits are sublinear. No computation of the blocks by those tables follows. This is why counting all syntactic rows alone does not give the optimal loader rate.
