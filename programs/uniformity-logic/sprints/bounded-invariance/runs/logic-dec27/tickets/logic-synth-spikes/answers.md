# What to do with the answer at a shared length

Fix the [model, eligibility test and map](routing.md), assume condition (1) there, and use one compiler per description. The length of the encoded word at $F(t)$ is polynomial in $N(t)+1$. The compiler and all the following positive arguments work both ordinarily and relative to any single shared charged oracle. They make no probabilistic assumptions.

## Pointwise absence

For guard $G$ the assertion $`\mathcal A_G`$ asks for **one** nondeterministic recognizer for absence of an error on each supplied word. A word outside the guard is always good. On every clean horizon $n$, i.e. no legal accepting run on any admissible word of length at most $n$, require polynomial shortest accepting time in $n+1$ per fixed tester, uniformly for the words through $n$. The polynomial may be uncomputable from the tester. Correctness includes mixed horizons.

Given this assertion for $Y[h]$, answer failed source guards directly. Otherwise compute $F(t)$ for the supplied word, form its tagged code there, and run the given recognizer for the compiled tester **on that word**. The accepted error paths exist on exactly the same side on these two inputs, even if another tag has an error. If the source is globally clean so is its compilation, giving the required uniform polynomial for all such words, including the time to create them. If it ever fails, its clean horizons contain only finitely many words. There is a finite maximum of their shortest accepting times by correctness. This proves $`\mathcal A_{Y[h]}\Rightarrow\mathcal A_D`$. The same argument works for a deterministic decider timed at clean bounds.

In particular the implication does not assert that a clean prefix maps to a clean prefix. The finite maximum explains why that stronger property is unnecessary for the stated clock.

## Joint absence

For $`\mathcal J_G`$ a single nondeterministic recognizer must accept exactly the clean unary horizons, with polynomial shortest accepting time per tester on **every true pair**. This includes the entire clean prefix before a late first failure. For a source horizon $n$ find the greatest $t$ with $`N(t)\le n`$, accepting directly if $t=0$. Run the following two procedures in parallel.

1. Ask for joint absence of the compiled tester through $N(F(t))$. An accepting path suffices. A negative answer alone never decides the source query.
2. In increasing parameter order, enumerate the finite words and bounded branches for the source until the first erroneous parameter $v$ is found. Answer by $`t\lt v`$. The search may go past the requested parameter.

The first procedure can only certify clean source prefixes since $`R(F(t))\ge t`$. If the source is globally clean, the first procedure has a short accepting path at every query. Otherwise the second eventually computes the same fixed $v$ on every query, at a finite cost depending on the description and the fixed oracle. It accepts exactly for $`t\lt v`$. This cost plus a polynomial in $n+1$ is an allowed per-description bound. No bound on $v$ or test for its existence is an input to the algorithm. No branch negates a nondeterministic answer. A total implementation can also decide the supplied finite instance by exhaustive search in parallel. This proves $`\mathcal J_{Y[h]}\Rightarrow\mathcal J_D`$. For deterministic inspection ignore a negative group reply and keep searching. The same timing argument covers both polarities.

Here is a concrete collision. Take $h(T)=T$ at $`T=2^{2^j}`$ for $`j\ge0`$, and zero otherwise. The first eligible length parameter for **both** $t=1$ and $t=2$ under (2) is $65536$. The tester accepting exactly at length $N(2)$ has a clean prefix through $N(1)$. Its compiled joint test fails already at the common query. All the tag-one words still have correct pointwise answers, and the search in step 2 finds $v=2$. This control applies also to a producer printing a fixed false output just at that length.

## Short proofs and deterministic writers

Use [the exact proof host](https://github.com/amcnamara/research-complexity/blob/0680d819f24d71937e4f461a48c2f61a5ae88648/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-cubic/compiler.md#precise-costs). The empty proof gives the fixed tautology $`\tau`$ and $0x$ uses the common padded truth-table surjection. Only $1u$ runs a custom producer. Use $`F[G]`$ for this class with forward access and guard $G$. The map $F(t)$ above concerns length parameters.

For each deterministic $D$ producer $P$ construct a single $Y[h]$ producer $P'$ using the tagged decoder. Simulate the original host in addition to the machine. Retain the source step bound $`q=a(N(t)+2)^b`$ and window $`kL(N(t))^2`$, including every final move, marker and the last step. Parse the appended bits as they arrive. Check the negated flat CNF, nonempty clauses, canonical names below $q$ and the running maximum strictly below the present name plus the original window. Check arity, ordered variable occurrences and charged oracle calls when present. Counters may saturate one beyond their permitted ranges. A streaming parser and these counters fit the work budget.

Append the very same output bits in the same order, at most one per step. Wait for successful host and entire-input validation, even on a saved early halt. On a failure after any output, use a stationary loop until the actual outer timeout discards everything. The outer host also applies the full $Y[h]$ guard. On success the larger clock, retreat, work and arity bounds cover every old valid output. Thus every full proof of $P'$ gives a genuine old output or $`\tau`$, regardless of tag, formatting, padding or declarations of success. In particular if $P$ is globally sound so is $P'$.

Define $f$ on **every** full proof by copying the empty and common branches, mapping a failed custom source guard to the empty proof, and using $1$ followed by the tagged code at $F(t)$ for a legal custom input. This is a deterministic polynomial-time map. Every original host failure still produces $`\tau`$ under this map. We have the exact string identity

```math
 P'(f(z))=P(z).
```

* For common short proofs $O$, fix one unrestricted deterministic polynomial-time surjection $V$ onto TAUT working for all globally sound $Y[h]$ competitors, or the corresponding oracle language throughout. For each globally sound $P$ the polynomial for its **one** $P'$ bounds the length of some $y$ with $`V(y)=P'(f(z))`$ by a polynomial in $`|f(z)|+1`$. Composition bounds it by a polynomial in $`|z|+1`$. The target is unchanged. No algorithm for selecting $y$ was used.
* For writers $P$ in the [earlier notation](https://github.com/amcnamara/research-complexity/blob/059e13679a7c665d92981544080eea34e317d7cb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-cubic/comparison.md#deterministic-writers-are-a-separate-assertion), use the promised deterministic writer for $P'$ on $f(z)$. This gives the proof itself in polynomial time per fixed competitor. The translation is defined on all proof inputs, including discarded ones. There is no need for a uniform procedure selecting writers from competitor descriptions.

The same direct proof map preserves joint finite **soundness** by the joint argument, with the one-bit custom tag added when computing horizons. In the first-error search enumerate full proofs and check the finite outputs, with actual oracle replies for every assignment. The empty and common branches never give an error. This gives both shortest affirmative times and deterministic inspection under their respective hypotheses.

Finally the opposite implications always hold. A $D$ tester or producer can verify the extra cyclic restriction while scanning one matched input, using the given cap algorithm and a column counter. Continue through the end and enforce discard as above. This reproduces $Y[h]$ on every word at the identical length, with no hypothesis on the growth of $h$.

## Checks

[Prefixes.lean](Prefixes.lean) proves the record-maximum identity under its explicit coverage hypothesis, first failure, the collision and the recovery disjunction. Use zero capacity at zero and no bad parameter zero. [route.py](route.py) enumerated 81,920 toy logs, finding precisely 172 canonical words, and rejected 172 broken matches and 172 late deviations after a valid prefix. Toy widths vary to include a tag with insufficient room. On the actual double-exponential support it checked the first eligible parameters for 65,536 source parameters. Of 250,500 comparisons with a first failure or global cleanliness, 58,882 clean prefixes would have been lost by copying the grouped answer alone. All recovered, and 64 Boolean cases checked the discard rule. These finite controls do not implement the full proof host. See the [precedent and scope](sources.md) for the first-error search.
