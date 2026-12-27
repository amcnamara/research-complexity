# Even full recovery on proper subcubes permits linear size

MERGE · Stronger control for [the comparison circuit](limit.md) and the [supervisor's one-way recovery result](https://github.com/amcnamara/research-complexity/blob/a9cd91032731962ef6b95e59ead42905e0f9f3d1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-035444-prefix.md). Candidate hand proof. All statements concern sufficiently large $n$. Use the same $`N=2^n`$, $`s=n^2`$, $`L=s\log_2 s`$, paid gates and exact decision.

**Claim.** A strict subset $`Y_+\subsetneq Y`$ of genuine MCSP positives has all of these properties.

* Its decision circuit has $`O(N)`$ ordinary gates. It contains the entire ball of Hamming radius $`r\sim n\log_2 n`$ about zero.
* For any block contained in a proper coordinate subcube, every extendible pattern has a singleton residual class. Thus every deterministic block summary sufficient for arbitrary completions must recover that pattern, including when the block is a union of many smaller subcubes.
* It retains the [common family](common.md) for **all** pairs of disjoint large coordinate subcubes, with the obstruction to completion taken against the full $Y$. It retains the [balanced-cut entropy bound (8)](limit.md) under the same uniform law on $F$.

This tests what can be inferred from those properties after arbitrary redesign. It does not weaken the supervisor's lower bound on circuits exposing a narrow cover by isolated summaries. A linear bound with a large coefficient is compatible with that conclusion.

## Three kinds of accepted words

Use $`Y_*`$ from [the comparison](limit.md). Put $`\bar x=x\oplus \mathbf 1`$ for the antipodal point. Let
```math
h=\lfloor\log_2 n\rfloor,\qquad G=\lceil n/h\rceil,\qquad
r=\left\lfloor\frac{n^2-5n-4G2^h}{G}\right\rfloor .
```
Then $`r\sim n\log_2 n`$. Define $`Y_+`$ as the union of the following sets of tables.

1. **Middle weights.** Take members of $`Y_*`$ of Hamming weight in $`[N/4,3N/4]`$. They satisfy $`T(x)=T(\bar x)`$ since every address row in that construction has even weight. They include all of $F$ by its weight selection.
2. **Sparse words.** Include every table of weight at most $r$.
3. **Completions.** Include every table with $`T(x)=1-T(\bar x)`$ at every point and at distance at most $`2r`$ from some literal, either a point coordinate or its negation.

To see inclusion in $Y$, the first case uses (2). For the second, split the $n$ coordinates into $G$ chunks of length at most $h$. All equality indicators in one chunk cost at most $`4\cdot2^h`$ gates by sharing negated literals and prefix ANDs. Combining the indicators for up to $r$ specified points and ORing the results costs at most $`rG`$ more gates for a nonempty support. One gate suffices for zero. This is the shared comparison used in the [supervisor's ball estimate](https://github.com/amcnamara/research-complexity/blob/a9cd91032731962ef6b95e59ead42905e0f9f3d1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-035444-prefix.md#a-gate-bound-for-a-cover-of-the-table), with $`5n`$ gates reserved.

In the third case the disagreement set with the chosen literal is a union of at most $r$ antipodal pairs. Each pair has a unique index $`(x_2\oplus x_1,\ldots,x_n\oplus x_1)`$. Computing the indices, an optional negation and the XOR of the error bit into the literal costs at most $`4(n-1)+1+4\le5n`$ gates apart from the preceding sparse test on the indices. Thus all cases fit $s$. The AND of the first two point coordinates witnesses strict inclusion. It is neither constant nor complementary on all antipodal pairs and has weight $`N/4\gt r`$.

## Why live patterns must be recovered

A pattern is live if it occurs in an accepted table. Its residual is the set of complementary assignments completing it to acceptance. Prove singleton live residuals first for an entire half $P$ obtained by fixing coordinate $i$, with other half $Q$.

**Separation of the first kind.** On $Q$ a middle-weight word has weight between $`N/8`$ and $`3N/8`$, by antipodal equality. It differs from either constant there in at least $`N/8`$ positions. It also differs on exactly $`N/4`$ positions there from every literal on any coordinate $`j\ne i`$. Indeed, conditional on the address of its active block and the value of coordinate $i$, coordinate $j$ is fair. The two coordinate forms are independent modulo the row span of the address, since that span has neither a word of weight one nor one of weight two. The same reasoning covers a constant address function. So no sparse word or completion word can share this restriction to $Q$. Within the first kind, $Q$ determines $P$ pointwise by antipodal equality.

**Sparse patterns on the half.** For any pattern on $P$ of weight at most $r$, choose the literal zero on $P$ and one on $Q$. Flip both points in each antipodal pair corresponding to a one in the pattern. This is an admitted completion word. Its weight on $Q$ is at least $`N/2-r`$, excluding both other kinds. All completion words are uniquely determined by their restriction to $Q$ by antipodal complementarity. This outside assignment therefore accepts just the prescribed pattern.

**Remaining live patterns.** A live pattern not covered yet has weight greater than $r$ and has a completion of the third kind. Holding that outside assignment fixed, no word of the first kind can occur by the separation above. Another third-kind word is unique. Any alternative accepted pattern would have to be sparse, and has already been distinguished by its own unique outside assignment. Thus every live residual is a singleton class.

If equivalent replacements were possible on a subset of $P$ with a live starting pattern, fix the remaining positions of $P$ as in a witnessing accepted word. The same replacements would be equivalent on the entire half. Every proper coordinate subcube lies in such a half, proving the claim. The proof uses **equality of residuals**. Different residuals can intersect.

## Ordinary gate count and a remaining distinction

For the first kind combine [the axis test](limit.md#once-per-gate-verification-of-the-comparison-size) with a weight check. For the second use a weight check. For the third test antipodal complementarity and closeness to a literal as follows.

For each point coordinate fix $`4r+1`$ disjoint pairs of addresses differing just in that coordinate, with disjointness needed only within that test. A table within $`2r`$ of a literal has strict majority disagreement exactly in the literal's coordinate. For each candidate coordinate also take a majority of $`4r+1`$ distinct entries on its zero half to determine the sign if selected. Reject this third test unless exactly one coordinate is selected. These probes cost $`\mathrm{poly}(n)=o(N)`$ gates. With the selected coordinate in one-hot form, generate all literal values by extending prefixes. Start at the selected sign, and when appending a one XOR in the selector bit of the new coordinate. Appending a zero reuses the previous value. The prefix tree has fewer than $`2N`$ edges. Finally check the distance exactly. This last comparison prevents false matches outside the promised radius.

Counting $N$ bits takes $`O(N)`$ binary gates by pairwise addition in a balanced tree. Level $i$ uses $`O(iN/2^i)`$ gates, a summable profile. The distance and range tests therefore keep the total linear with paid NOTs and constants. No unbounded majority or counting gate is free.

Choose $`\lceil L\rceil`$ positions in the common kernel from [the construction](limit.md). The first kind is constant there. The last two kinds restrict to words within $`2r`$ of zero or one of at most $`2n`$ literal patterns. The log of the number of possible restrictions is $`O(r\log L+\log n)=o(L)`$. In contrast [equation (4)](common.md) for the full decision set forces $`L-O(s\log_2\log_2 s)`$ bits there. Thus the comparison also identifies a concrete test it fails. This distinguishes this particular set $`Y_+`$ only. It does not show that this test alone forces a superlinear cost.

## Checks for the three kinds

[Recovery.lean](Recovery.lean) verifies the private-column argument, its specialization to three predicates under the stated separation and completion hypotheses, and passage to subsets. It does not establish those hypotheses for the concrete words. From the root run

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge/Recovery.lean)
```

Lean 4.19.0 reported `propext`, `Classical.choice` and `Quot.sound` on the first two lemmas and no axioms on `subblock`.

Run `python3 -B redesign.py` here for [a toy case](redesign.py) at $`n=6`$, $`r=2`$ with two one-bit address blocks. The axis and completion tests agreed with direct generation on 18,700 words, including all 8,433 admitted words. The 76,224 live rows summed across the twelve halves all had distinct residuals within their half. The zero column accepts several rows, so requiring private columns everywhere would be stronger. The sparse ball alone failed recovery. All 1,392 ordered pairs of disjoint subcubes of size at least 16 passed the four-index equality test against these accepted words. These checks cover a supplied comparison set. They do not certify membership in the asymptotic MCSP slice.
