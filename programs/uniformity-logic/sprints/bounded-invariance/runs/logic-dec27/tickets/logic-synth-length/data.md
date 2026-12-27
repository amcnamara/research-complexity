# Two exact tests for the missing implications

The [padded language](language.md) lets us compare the three length questions with the **same machine predicate**. Change only the permitted length of a read-only word or the quantifier over that word. This also gives a comparison on $Z$ itself using logarithmic-work generators throughout. The equivalences below are deductions for the indicated models.

## One word versus every word

Use the [blank machine conventions](bounds.md), now with one extra marked two-way read-only binary word $x$. It is fixed throughout a computation. That tape is excluded from visited work. There is no extra input giving $n$ to the tested machine. Let $`B_{M,c}(x,n)`$ mean that there is **no** accepting stop on $x$ at an actual time $`t\le n`$ with at most $`cL(t)^2`$ visited cells per work tape. Let $g$ be nondecreasing, polynomially bounded, and computable from unary $n$ in polynomial time and logarithmic work. Call the bound $n$ clean for the description $`M,c`$ when the following joint predicate holds.

```math
J_{M,c,g}(n)\ \longleftrightarrow
\forall x\in\{0,1\}^{\le g(n)}\ B_{M,c}(x,n).
```

Once a bound fails, all later ones fail. The same word and run still qualify because the cap uses the actual time of that run.

* $`J(g)`$ asks for **one** nondeterministic recognizer of this joint assertion with polynomial shortest accepting time on its true inputs per fixed description.
* $`A(g)`$ asks for **one** nondeterministic recognizer of $`B_{M,c}(x,n)`$ on $`(M,c,x,1^n)`$ with $`|x|\le g(n)`$. It must be correct on **every** such input. Require polynomial shortest accepting time per $`M,c`$ uniformly over all words at **clean bounds**. No time bound is imposed at a bound with a bad word, even for a different word with a true answer.

For $`A(g)`$ it is equivalent to require the polynomial only for descriptions clean at **every** bound. For any other description there are only finitely many clean bounds and finitely many eligible words at each. Take the maximum of their shortest accepting times. This is an existence argument over correct recognizers.

Set $`\ell(n)=L(n)^2`$ and $`g_d(n)=\lfloor n^{1/d}\rfloor`$ for fixed integer $`d\ge2`$. Then

| Word budget | Recognize absence on the supplied word, fast at clean bounds | Recognize absence on all allowed words |
|---|---|---|
| $`\ell`$ | $`A(\ell)\iff N_2`$ | $`J(\ell)\iff N_2`$ |
| $`g_d`$ | $`A(g_d)\iff\mathrm{Opt}(Z)\iff O(R)`$ | $`J(g_d)\iff N_\infty`$ |

Here the abbreviations denote existence, and time always refers to a shortest accepting computation. In particular the two outstanding reversals are precisely

```math
A(\ell)\ \overset{?}{\Longrightarrow}\ A(g_d)
\qquad\text{and}\qquad
A(g_d)\ \overset{?}{\Longrightarrow}\ J(g_d).
```

The first would extend the permitted **supplied word**. The second would replace one supplied word by a **universal quantifier over the words**. Concatenating certificates for all words pays for $`2^{g_d(n)+1}-1`$ cases. That cost only diagnoses the proposed concatenation.

## Proof of the joint column

For either budget, $`J(g)\Rightarrow A(g)`$ by allowing two branches. One uses the joint recognizer, whose acceptance suffices on every word. The other exhaustively checks the finite run tree for the actual word and accepts exactly on pointwise absence. The second branch gives completeness at mixed bounds and is never needed for speed at clean bounds. Conversely $`A(g)\Rightarrow N_2`$ by a machine ignoring its word and a query with the empty word. Every positive blank-absence bound is clean for that machine.

To deduce $`J(\ell)`$ from $`N_2`$, compile a single blank error machine. Guess a scale $j$ by increments, then a length at most $`\ell(j)`$ and a single word of that length. Store it and simulate $M$ with that word for up to $j$ transitions. Check the actual visited extents against $`cL(t)^2`$ only when the run accepts at time $t$. The tested run starts with blank work tapes. Keeping prefixes of length $`cL(j)^2`$ suffices for the simulation since a run exceeding that bound cannot qualify through $j$. Charge also the stored word, head counters and clock. The [increasing timer](bounds.md#a-single-error-search) makes the sole possible accepting time for that scale $`F(j)\ge j`$ with work at most $`c' L(F(j))^2`$ per tape. Query blank absence through $`F(n)`$. A witness at $`j\le n`$ still witnesses failure at $n$, and any failure at $n$ can use $`j=n`$. This proves the first row. The identical simulation storing up to $`g_d(j)`$ bits gives $`N_\infty\Rightarrow J(g_d)`$ when the compiled blank machine has no work restriction.

To see $`J(g_d)\Rightarrow N_\infty`$, it suffices by [the two-output histories](language.md#why-finite-soundness-reaches-unrestricted-absence) to recognize finite soundness for $R$. On the **supplied** word $x$ compute its length $m$ by a scan and return, maintaining the binary length and the increasing prefix schedule on separate tapes. Simulate the original rereader on that same tape. Detect an actual false output with the parser and assignment window from [the error search](bounds.md#a-single-error-search). The refuting test uses $`O_D(L(m)^2)`$ visited cells per work tape and has an effective polynomial clock because the input bits are externally available. If a host check fails, reject the refuting branch because the producer returns $`\tau`$.

For timing, scan once for the length with one increment per data cell and return to the left marker. The scan, increments, return and initialization have a strictly increasing duration depending only on $m$. Use that duration as the prefix for the parallel timer. Increase its exponent so the resulting actual acceptance time $`F_D(m)`$ is at least $`(m+2)^d`$. This also covers the refuting test and implies $`g_d(F_D(n))\ge n`$. The query $`J_{M_D,c_D,g_d}(F_D(n))`$ therefore includes every word of length through $n$. Any longer supplied word can only cause acceptance at a strictly later time. This gives the exact through-bound reduction with the same $D$ at every size and establishes the joint column.

## A common language and a common generator model

Define $`U(g)`$ as follows. A generator is a deterministic transducer given a scale $m$ in binary and a marked two-way word $x$ with $`|x|\le g(m)`$. It has a syntactic polynomial clock in $`m+2`$, at most $`k L(m)`$ visited cells per work tape, and a sequential write-only output. Its constants are fixed in its description. On a fault or timeout substitute one fixed member $`z_0`$ of $Z$, discarding any prefix. An in-budget malformed string counts as outside $Z$ here. This is an auxiliary generator definition, separate from the TAUT competitor filter.

$`U(g)`$ asks for one polynomial-time surjection $U$ onto $Z$ such that every generator $f$ with **all** its permitted values in $Z$ satisfies

```math
\exists p_f\text{ polynomial}\quad \forall m,\ |x|\le g(m)\quad
\exists y\quad |y|\le p_f(m+1),\qquad U(y)=f(m,x).
```

The scale is charged in unary for the length comparison. Generators need not be onto. We prove $`U(g)\iff A(g)`$ for the stated budgets and, more generally, for any $g$ as specified above.

### From pointwise absence to short proofs

For each generator $f$ compile one nondeterministic machine $`M_f`$ using its read-only word $x$. Guess the scale $m$ by increments. Scan at most $`g(m)+1`$ data positions to check $`|x|\le g(m)`$, rejecting that choice on excess. Return and simulate $`f(m,x)`$ with its actual clock and work bound. A fault or timeout yields no error. Otherwise seek an output outside $Z$. Check shape as the bits arrive and, for a well-formed string, guess a consistent refutation by the [name window](language.md#simultaneous-bounds-for-other-languages). The initial unary padding field determines the allowed name range and retreat before any formula bit. Its length is at most the producer clock. A missing terminator, extra suffix or oversized number can be flagged without unbounded storage. Delay any final error decision until the in-budget halt. Thus the test uses polynomial time and $`O_f(L(m)^2)`$ work cells per tape. For example, a bad partial output followed by timeout must never give an accepting error.

Apply the increasing timer at the guessed scale. On each fixed $x$ there is a qualifying stop at $`F_f(m)`$ precisely when $`|x|\le g(m)`$ and the actual value at this scale is outside $Z$. In particular that error would exclude absence on the same $x$ through $`F_f(m)`$. A generator whose whole range is in $Z$ gives a machine clean at every bound.

Build a common $Z$ system with its baseline complete branch. The other branch checks one bounded computation using the [frame with choice bits](bounds.md#a-deterministic-target-checking-a-branch). It takes the generator description, $`1^m`$ and $x$ with self-delimiting fields, checks admissibility, runs the fixed recognizer from $`A(g)`$ on $`(M_f,c_f,x,1^{F_f(m)})`$, and only after acceptance returns the actual generated value. Monotonicity and $`F_f(m)\ge m`$ make the query legal. Fuel covers compilation, query writing, recognition and evaluation. Return $`z_0`$ on any incomplete or invalid frame. A false value at that scale rules out acceptance even for an untrusted description. A wholly valid generator has polynomially short successful frames for every permitted pair, because the queries are clean. This proves $`U(g)`$.

### From short proofs to pointwise absence

Fix $`M,c`$ with external word. For $`|x|\le g(n)`$ and $`0\le t\le n`$ produce a string $`z_{n,x,t}\in Z_0`$ with

```math
z_{n,x,t}\in Z\ \longleftrightarrow
\text{no eligible accepting stop on }x\text{ at exactly }t.
```

Use the [stationary reflection](bounds.md#from-short-proofs-to-absence), allocating only $`cL(t)^2`$ usable work positions per tape. Add a binary input address and literal input lookups as in the [supplied-input reduction](https://github.com/amcnamara/research-complexity/blob/0586ba6aa2219ad8ef1d533ebe930dd4ecc35860/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-rereads/rereads.md#from-r-to-all-eligible-languages). The address has $`O_g(L(n))`$ bits, including both endmarkers. Require one joint selector, forbid illegal reads and moves, and prescribe the next address under each selector and current code. The input is reread by the generator to print the required tests. No input table is replicated in the row variables. Do **not** continue a halt to time $n$. There are $`t+1`$ rows.

The work positions depend on $t$, while the row stride for numbering can be $`b L(n)^2`$ for a fixed sufficient $b$. All names in one block lie in two consecutive row intervals, so retreat is strictly less than $`2b L(n)^2`$. Flat clauses of arbitrary length are allowed. Nested counters and offsets need $`O_{M,c,g}(L(n))`$ work cells and the total printing time is polynomial in $`n+1`$. Choose a single sufficiently large integer $e$ so padding $`N=(n+2)^e`$ dominates bit length and all subscripts and $`L(N)^2\ge 2b L(n)^2`$ even at zero. Print the padding as well.

One generator can do this for all triples. Use scale $`m=(n+1)^2+t`$. The intervals for different $n$ are disjoint. Recover $`n,t`$ by counter loops on binary $m$ in logarithmic work and polynomial time in $`m+1`$. Return $`z_0`$ on unused scales or when $`|x|\gt g(n)`$. All required words fit since $`m\ge n`$. On a globally clean description this generator has every value in $Z$.

Guess and check one exact $U$ proof for each $`z_{n,x,t}`$ through $n$. Soundness and surjectivity of $U$ give pointwise correctness on every word, including at mixed bounds. If every bound is clean, $`U(g)`$ gives a single polynomial in $`m+1`$, hence in $`n+1`$, for each of the $`n+1`$ guesses. Every other description has finitely many clean inputs. This proves $`A(g)`$.

## What changes at a fixed power

$`\mathrm{Opt}(Z)\Rightarrow U(g)`$ by turning any wholly valid generator into a proof system with the existing complete branch and a custom frame carrying $`1^m,x`$. Check the input range, charge the time spent computing $g$ and $f$, and use $`z_0`$ off legal frames. The proof length of this frame is polynomial in $`m+1`$.

For the converse with $`g_d`$, let $Q$ be **any** polynomial-time proof system for $Z$. Choose a polynomial clock covering it. One generator can validate a supplied canonical computation history $`x=H_Q(p)`$ as in [the reread compiler](language.md#why-a-fixed-power-suffices). It may reread all of $x$ with address counters to check initialization, all transitions, final state and the printed output. Use a self-delimited input and canonical row lengths. Cap length arithmetic at $`|x|+1`$ on malformed words. Only after full validation copy the exact output by another scan, otherwise return $`z_0`$. This takes $`O_Q(L(m))`$ visited cells per work tape and polynomial time on every allowed word since $`|x|\le g_d(m)\le m`$ for $`m\ge1`$. An empty history is invalid and gives the fixed member. All generated values lie in $Z$.

Given $p$, take $`m=|H_Q(p)|^d`$. The history now fits exactly and $m$ is polynomial in $`|p|+1`$. The single $U$ supplies a short proof of $`Q(p)`$, giving $`\mathrm{Opt}(Z)`$. This proves the table. In particular, the missing extension $`A(\ell)\Rightarrow A(g_d)`$ is equivalently $`U(\ell)\Rightarrow U(g_d)`$ with the **same** language and logarithmic generator work in both statements.

## Why a time bound at mixed inputs matters

If at a fixed power the pointwise recognizer must be fast on **every true query**, including those at mixed bounds, that strengthened assertion is equivalent to $`Z\in\mathrm{NP}`$.

* If $`Z\in\mathrm{NP}`$, the preceding $`n+1`$ reflected strings all have polynomial NP certificates on a true query, without a global hypothesis on the description.
* Conversely fix a machine recognizing the complement of $Z$ on its supplied word by the simultaneous test. First scan the word and return so any acceptance takes at least $`|x|`$ transitions. Its work therefore fits $`cL(t)^2`$ for one fixed $c$ at any actual acceptance time $t$. Choose a polynomial $p$ covering its time and at least $`(|x|+2)^d`$. Then $`x\in Z`$ iff the pointwise absence answer at $`n=p(|x|)`$ is true. The strengthened shortest-time guarantee for this **fixed** machine gives an NP verifier by bounding the guessed accepting computation by the existing fixed polynomial. No algorithm for extracting that polynomial is necessary.

The ordinary length criterion concerns one bound **per competitor**. A uniform polynomial proof bound in the length of every member of $Z$ would instead give the NP condition. No separation between these assertions is assumed.
