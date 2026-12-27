# The exact squared-log test characterizes a restricted class

**SYNTH · candidate.** The [band construction](bands.md) gives an exact classification even though it cannot reproduce arbitrary alternating sets by increasing query lengths. This note describes the restriction and the cost of dropping that order requirement.

Use binary strings $x$ to represent unary sizes $m$ by $`\mathrm{bin}(m+1)=1x`$. Let $`\mathcal C`$ consist of languages with a single nondeterministic procedure using time $`2^{O(r+1)}`$ and space $`O((r+1)^2)`$ simultaneously on all branches at input length $r$. Include the input and count every cell visited. Let $`\mathcal U`$ be the subclass in which the yes strings of each length form a final lexicographic segment, allowing the empty segment. The thresholds at different lengths need have no prescribed relation. Write $`\mathrm E`$ and $`\mathrm{NE}`$ for deterministic and nondeterministic time $`2^{O(r+1)}`$ respectively.

| Exact length question at the unit cap | One deterministic algorithm polynomial per description | One nondeterministic recognizer of **absence** with short accepting runs |
|---|---|---|
| Breach | $`\mathcal U\subseteq\mathrm E`$ | $`\mathrm{co}\mathcal U\subseteq\mathrm{NE}`$ |
| Checked acceptance | $`\mathcal C\subseteq\mathrm E`$ | $`\mathrm{co}\mathcal C\subseteq\mathrm{NE}`$ |

Each entry is an equivalence. Short means polynomial in the unary input size for each fixed description, on the shortest accepting branch, with no false acceptance. The first row already follows from the corresponding algorithm on just **one** fixed detector constructed below. The second is [CLOCK's comparison](../logic-clock-square/transfer.md#one-fixed-description-for-the-restricted-transfer) at `3352be8b3eb7c38c18ca76192e0b9983cd5e2000`. No separation between the rows is asserted.

## Upper simulation

For a fixed detector and binary $m+1$, simulate on a guessed word by storing the interval between named heads. Guess new bits only on first exposure, retaining the intersection on each move. The left and right interval endpoints never decrease. The choices along a branch thus define one word. Test for strict excess even on entry to a rejecting or accepting halt. Stop immediately at a violation, before storing an overlong interval. Otherwise at most $`h(m)^2+1`$ symbols suffice. The step bound $`|Q|(m+2)^2`$ follows from repetition on the completed word. It covers a first violation even if the run subsequently loops. Positions, cap and steps take $`O(h(m))`$ bits for a fixed machine. Finite scans, shifts and table lookups preserve the claimed class bounds, also **jointly** in an explicit table and $x$ with their combined length as parameter. The fixed detector language is in $`\mathcal U`$ by [extension of records](bands.md#why-bands-arise). The [Lean check](Extension.lean) proves this extension property directly on a common bit stream for both word lengths, with simultaneous clamped updates and a self-loop convention for halts. A concatenation of table and numeral need not be monotone across tables.

## Uniformity through a single complete language

Here is a way to combine all the tables while retaining the final-segment property. Use a common finite work alphabet and one tape. For input length $s=0$ reject. For $`s\gt0`$ write

```math
s=2^e(2r+1)
```

uniquely. Decode $e$ as a program index, for instance by removing the leading one of $`\mathrm{bin}(e+1)`$ and parsing the resulting string as a self-delimited program followed by arbitrary zero padding. Require a syntactically valid nondeterministic one-tape machine $P$. Each fixed program occurs for arbitrarily large $e$.

On input $z$ of length $s$, compare it in numerical order to the strings of length $r$ padded with leading zeroes to length $s$. Accept if some such padded string at most $z$ has its original string of length $r$ accepted by $P$ within $`2^s`$ transitions using only the first $`s^2`$ cells. For $r=0$ use the empty string. This is a final segment at every length, since enlarging $z$ preserves every eligible choice. A universal simulation guesses the string, keeps a fixed-alphabet array of $`s^2`$ cells, and spends polynomial overhead in $s$ per step, including table scans. The index size is bounded by $s$. Hence the universal language $D$ belongs to $`\mathcal U`$.

Any fixed procedure for a language in $`\mathcal U`$ can be converted to this tape model. Interleave a fixed number of tapes and head marks in constant-width codes, recode the input, and collect the symbols and perform the joint update by sweeps of the visited region. The simulated time increases by a polynomial factor in $r+1$ and the space by a constant factor. Take $e$ encoding the resulting program large enough that $s$ pays both bounds for every $r$. Then

```math
x\in L\quad\Longleftrightarrow\quad 0^{s-r}x\in D
```

because $L$ already has the final-segment property at length $r$. This map has linear output length for the fixed source. For a detector the choice of $e$ is effective from the **simulation** bounds, including the fixed tape simulation overhead. A program with a checked explicit clock can be padded in the same way. This does not require computing exponents for unknown decision algorithms.

Apply the [band theorem](bands.md) to $D$ with its explicit resource bounds once. The closure within each band does nothing to $D$. This gives a single fixed detector $`B_*`$ with $`D(z)\iff E_{B_*}(T(m))`$ for $`\mathrm{bin}(m+1)=1z`$. A unary polynomial algorithm on this detector gives an exponential algorithm on $D$ including the cost of writing the query. The same holds for absence via a shortest-acceptance bound and a timeout chosen just for that detector. The linear reductions give the forward implications in the first row of the table. Conversely, applying the respective inclusion to $D$ supplies one procedure. Given a detector, compile its simulation, choose its index with sufficient padding and convert the unary size to the padded binary question. The exponential bound becomes polynomial per fixed detector. Every part of the conversion, including generating the padded string, is charged.

A related interpretation uses the lexicographically least string of each length $r$ accepted by an arbitrary fixed $`\mathcal C`$ procedure, with an empty-set flag. Finding these strings in deterministic time $`2^{O(r+1)}`$ for each such language is equivalent to $`\mathcal U\subseteq\mathrm E`$. Compare to the least string for one direction. For the other, existentially guess a same-length string no greater than the query and run the procedure. The resulting language is in $`\mathcal U`$. Test nonemptiness at the last string, then binary search the threshold. This is a deduction about bounded time and space. [Tantau, TR08-027, sections 1–2](https://eccc.weizmann.ac.il/report/2008/027/) gives context on lengthwise selectivity and optimization. Selectivity alone need not select by numerical order.

## What follows about other translations

* For **inclusive** oracle targets, each fixed description has only a first true size or no true size. The [finite description argument](../logic-synth/queries.md) therefore shows that a polynomial deterministic reduction of exact breach on $`B_*`$ to any fixed finite list of such targets implies $`\mathcal U\subseteq\mathrm E`$. Hardwire the finitely many thresholds or empty cases. Conversely the inclusion permits decision directly.
* For **exact** breach targets, one threshold per bit length is enough. Suppose arbitrary deterministic polynomial work including unary queries to a fixed finite list of detectors decides exact checked acceptance, even just for CLOCK's fixed complete description. Then $`\mathcal C\subseteq\mathrm E/O((r+1)^2)`$ in the sense of deterministic exponential time with that many advice bits per binary input length $r$. Indeed the complete checked instance for any fixed language has unary length $`2^{O(r+1)}`$. This bounds the query lengths too. For each detector store one threshold or an empty flag for each of the $`O(r+1)`$ possible bit lengths, using $`O(r+1)`$ bits apiece. This handles even adaptive queries. The direct numerical threshold argument needs no general theorem on selective sets.
* More precisely, a general fixed-description, one-query, answer-preserving map from exact checked acceptance to exact breach with arbitrary reordering exists iff CLOCK's binary universal language for $`\mathcal C`$ reduces to $D$ by a deterministic exponential-time many-one map of **linear output length**. Forward, encode the complete checked slice in unary, translate it, convert the result back to binary and apply the fixed detector simulation's padding map above. Reverse, a fixed checked simulation has effective class bounds and so reduces by CLOCK's linear padding to its binary universal test. Invoke the assumed map and then the fixed detector for $D$. Going back to unary costs a polynomial per fixed description. This equivalence neither constructs such an unrestricted reordering nor rules it out.

The parity obstruction in [the band proof](bands.md#why-bands-arise) is unconditional for a nondecreasing map to a single exact detector. It concerns alternations, so there is no conflict with the inclusive transfer.
