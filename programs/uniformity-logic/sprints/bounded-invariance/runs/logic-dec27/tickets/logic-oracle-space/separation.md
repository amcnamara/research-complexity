# One oracle separates two bounded acceptance tests

**Yes.** There is a recursive sparse membership oracle $A$ for which imposing the squared-logarithmic space test permits uniform polynomial inspection per description, while dropping it forces a time lower bound of order $`2^{\sqrt n}`$ on a fixed description for each correct inspector. Neither inspector has a query-length restriction beyond paying for its computation.

## Statement and conventions

Machines have finitely many initially blank one-sided tapes, one head per tape, and no external input. Each starts in cell zero and moves by at most one cell per step. A query tape receives at most one bit per step. A query instruction branches on the answer in one further step and clears and resets that tape. All cells ever visited on it still count. The same oracle answers every machine and inspector. Inspectors get the finite description and a unary bound on ordinary input tapes. All time bounds include writing the queries.

Write $`\ell(t)=\lceil\log_2(t+2)\rceil`$. For a nondeterministic machine $M$, integer $`c\ge 1`$ and $`n\ge 0`$, define the following predicates.

* $`S^A(M,c,n)`$ means that some run first accepts at time $`t\le n`$ and visits at most $`c\ell(t)^2`$ cells **on each tape** during this run.
* $`U^A(M,c,n)`$ drops only the cell test. Keep the same input format. The value is independent of $c$.

For the oracle constructed here,

1. One deterministic inspector computes $`S^A`$ with one query in time $`O_{M,c}((n+2)^{\sqrt c})`$.
2. One deterministic inspector computes $`U^A`$ with one query in time $`O_M(2^{\sqrt n})`$ after reading the description. Equivalently the total time is $`O_{M,c}(2^{\sqrt n})`$ on each fixed slice.
3. For **each** deterministic inspector correct for $`U^A`$ on all inputs there is **one** fixed $`(M_i,1)`$ on which its time for **every sufficiently large** $n$ is at least

```math
2^{\lceil\sqrt{n-1}\rceil}.
```

On this description the answer is always no. The quantifier over uniform inspectors is essential. With a separate machine for each description, every bounded acceptance predicate here has a hardwirable first yes threshold or is identically false.

[Sharpness](sharpness.md) also proves that the restricted exponent is attained on a sequence of bounds and gives the matching unary translation cost for a fixed finite family of target descriptions. [Verification](verification.md) records the scope of the Lean proof, finite checks and source comparison.

## Encode the restricted answers

Use an effective explicit transition-list encoding with tape count in unary. Reserve words beginning with zero for a freely chosen raw set $R$. For each $R$ we first define a completion $`A_R`$. Its other yes words are canonical summaries beginning with one. The empty word and malformed words answer no.

Encode a string $x$ by $`1^{|x|}0x`$, and numbers by canonical binary strings under this encoding. The header $h$ starts with the bit one followed by the three encodings of $M,c,n$ in that order. Pad $h$ on the right with zeros to exactly $L$ bits, where

```math
\begin{aligned}
b&=\min\{n+1,\ c\ell(n)^2\},\\[0pt]
K(b)&=\lceil\sqrt b\rceil,\\[0pt]
L&=\max\{n+2,\ c,\ 2^{|M|},\ |h|,\ 2^{K(b)}\}.
\end{aligned}
```

Only this canonical address counts. Store there the bit $`S^{A_R}(M,c,n)`$.

**Well-founded meaning.** For each possible accepting time $`t=0,\ldots,n`$, test runs of exactly that length with per-tape ceiling $`\min\{t+1,c\ell(t)^2\}`$ throughout. An overflow for this final $t$ discards the branch before any oversized query needs an answer. The run may use more than the ceiling of a shorter prefix. Conversely, a run accepting early cannot borrow the larger ceiling at $n$. The extra minimum is harmless since one head sees at most $t+1$ cells. Thus this finite evaluation needs only replies at lengths at most $`b\lt L`$. Induction on length defines the entire completion.

For example, take $c=1$ and a machine that moves onto a fresh work cell on each of its first 26 steps, accepts then and has no other runs. It visits 27 cells. The budget at 26 is 25, so even at bound 31 the correct answer is no, although the budget evaluated at 31 would be 36. If instead it waits at the last cell and first accepts at 31, its run qualifies. Testing the budget at every prefix would wrongly discard this second run.

**No shortcut through nested summaries.** If two raw sets agree at all lengths below $m$, their completions agree on **every** summary at length less than $`2^{K(m)}`$. In fact such a summary satisfies

```math
2^{K(b)}\le L\lt 2^{K(m)}
\quad\Longrightarrow\quad b\lt m.
```

All answers below $m$ already agree by the preceding length induction. This includes every intermediate summary a simulated run can read, regardless of adaptivity. The statement is uniform over the machine and $c$ encoded in a query. A short binary spelling of a large $c$ cannot undo the padding.

**Inspector costs.** For fixed $M,c$ the address is polynomial in $n+2$ since $`K(b)\le\sqrt c\,\ell(n)+1`$. Count the unary input in binary, form the header, compute the integer bounds and write the padding. Little-endian increment and decrement with a return to the low end cost linear total time over a counter traversal, by summing the carries. Binary arithmetic on numbers with $`O_{M,c}(\log(n+2))`$ bits before printing the padding fits the claimed bound. This proves part 1.

For part 2 issue the **same type of query** with coefficient $`n+1`$ in the address. This now allows every run through $n$ since $`\ell(t)\ge 1`$ and $`t+1\le n+1`$. Here $`b=n+1`$, so $`L=O_M(2^{\sqrt n})`$. For comparison, padding only to the maximum of the other four fields would let this same choice of coefficient reveal unrestricted acceptance in linear query length for every fixed machine. The exponential term in the address prevents that shortcut. A per-description polynomial bound alone would give no performance guarantee on this sequence of queries.

## Force the lower bound at all large sizes

Enumerate all deterministic oracle programs $`I_0,I_1,\ldots`$ with no clocks, including partial ones. Fix the following machines independently of $R$. The blank nondeterministic $`M_i`$ writes $`0\,1^i0`$, guesses a nonempty binary payload $x$ one bit per step and chooses on each payload write whether it is the last. It then queries once and halts accepting exactly on yes. A query word of length $m$ gives accepting time $`m+1`$ if present. Across the machines the available raw words at length $m$ form disjoint columns

```math
W_{m,i}=\{0\,1^i0\,x : x\in\{0,1\}^{m-i-2}\},
\qquad m\ge i+3.
```

All its possible accepting queries belong to these columns for the same $i$. No time bound or time degree is encoded in $`M_i`$.

Choose $R$ by increasing lengths $`m\ge 37`$, with all earlier lengths empty initially. At each length let $`k=K(m)`$, so $`k\ge 7`$. Run the following finite stage.

1. Use the provisional completion of the raw set already chosen, with all raw lengths from $m$ onward empty. For every $`0\le i\lt k`$ run $`I_i`$ on $`(M_i,1,1^{m+1})`$ for up to $`2^k-1`$ steps with that same provisional oracle. Here the last component denotes the unary bound.
2. Retain every direct raw query from these trials **and all earlier stages**, even questions about future lengths. Include trials that time out. Summary queries need no reservation, since the charged writes and the no-shortcut property fix them permanently.
3. Whenever a trial returns no within budget, put one word of $`W_{m,i}`$ outside the retained set into $R$, taking the lexicographically first available word. Leave all other raw words of length $m$ empty. Commit this length permanently.

**Room for the marks.** The number of trials through this stage is at most $`mk\le k^3`$. Each can reserve fewer than $`2^k`$ words. Since $`k\le 2^k`$, there are strictly fewer than $`2^{4k}`$ reservations. For the smallest active column we still have

```math
m-i-2\ \ge\ (k-1)^2-k
= k^2-3k+1\ \ge\ 4k.
```

Thus every active column has a free word simultaneously. Different columns do not compete for the same mark.

**Stability.** A trial at length $m$ cannot write a query of length $`2^k`$ in its allotted time. Every summary it reads is fixed by the raw prefix strictly below $m$. Its direct raw probes at or above $m$ remain negative because their addresses are retained when the relevant length is settled. Smaller raw words never change. Induction on the deterministic computation now gives the same transcript through the stopping point in the final $`A=A_R`$. This argument protects future probes without imposing a length cap on an inspector.

**One fixed machine.** Suppose $`I_i`$ is correct on all inputs. A mark in its column would have been placed after a preserved negative reply at bound $m+1$. The mark itself supplies an accepting computation at that very bound, a contradiction. So there are no marks anywhere for $`M_i`$ and its correct answer is always no. For every $`m\ge 37`$ with $`m\gt i^2`$, this program was tested. Returning no within the trial budget would have caused a mark. Correctness and transcript stability therefore require at least $`2^{K(m)}`$ steps. Substituting $`m=n-1`$ gives part 3 and beats every polynomial on this one description.

## Size and scope

This is a recursive construction. To decide a raw bit, replay finitely many stages using finite simulations and the decreasing summary definition. To decide a summary, only shorter words are needed. At any length $L$ there are at most $`K(L)`$ marks and polynomially many possible summaries. Indeed $`n+2,c,2^{|M|}`$ are all at most $L$, so there are at most $`2L`$ candidate machine strings and at most $`L^2`$ choices for the two integers. Thus $A$ is sparse.

The separation uses actual **query storage**. A model granting a free unbounded tape for issuing long queries would invalidate the bound on $b$. The construction contains no claim about ordinary bounded acceptance, relative hierarchy infinitude, or ordinary two-head automata. Applying it to another model requires a simulation that charges the same oracle storage on the same runs.

## Precedents

The closest published construction I found is in [Baker, Gill and Solovay (1975)](https://doi.org/10.1137/0204037). Three parts are relevant.

* [Lemma 1 and Theorem 1](https://cse.ucdenver.edu/~cscialtman/complexity/Relativizations%20of%20the%20P%3DNP%20Question%20%28Original%29.pdf#page=4) code unrestricted nondeterministic acceptance in fewer than a unary number of steps back into the oracle by induction on length. Here the code uses an inclusive bound and tests the cells at the accepting time. Without the additional padding, varying the coefficient would recover the unrestricted test too cheaply.
* [Theorem 3](https://cse.ucdenver.edu/~cscialtman/complexity/Relativizations%20of%20the%20P%3DNP%20Question%20%28Original%29.pdf#page=6) places an unseen word to change a length-existence answer. Their staged polynomial clocks motivate the raw columns. Here the failure must persist across every time degree on a *single* description.
* [Theorem 5, pp. 437–438](https://cse.ucdenver.edu/~cscialtman/complexity/Relativizations%20of%20the%20P%3DNP%20Question%20%28Original%29.pdf#page=7) combines bounded computation coding with reservations against changes at future lengths. The paper credits the result to Meyer with Fischer and independently to Ladner. Even lengths give existential prefix witnesses for complementary answers. Odd lengths diagonalize against individually clocked machines. Here a restricted answer has one deterministic address. Its dependency bound protects the whole summary, leaving only raw probes to reserve while testing many programs at every large length.

The following comparisons concern the coding and the space convention.

* [Egidy, Definition 17 and Observations 18–19](https://arxiv.org/pdf/2602.02294v1#page=13) and [V2](https://arxiv.org/pdf/2602.02294v1#page=14) separate padded soundness bits from the computations they certify. This is the February 2026 preprint. The summary here stores a different predicate. It needs a uniform restriction on the length of **all** queries underneath a reachable summary. Its quantitative inverse also gives the matching upper bound.
* [Chen, Müller and Yokoyama, section 3](https://doi.org/10.1017/jsl.2024.44) distinguish bounded and exact halting. Their [space variant](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B945A5DF3DBA483FD9B34FF600A593F6/S0022481224000446a.pdf/a-parameterized-halting-problem-dollar-delta-0dollar-truth-and-the-mrdp-theorem.pdf#page=15) uses two unary numbers, exact time and a total logarithmic work-tape budget. Here the budget applies separately on every tape and depends on the actual accepting time.
* The earlier [query-length comparison](../logic-oracle/length.md) at revision `30ac8bea3cc542906c8df498449c5f2fb1647bf4` has a length cap on the checker and may use noncomputable trials. Here the time test is finite, the inspectors are unrestricted and the reservation list persists across lengths. These are different oracles.

The argument is self-contained. The references give context, with no external mathematical premise needed for the construction. Priority and independent review are open.
