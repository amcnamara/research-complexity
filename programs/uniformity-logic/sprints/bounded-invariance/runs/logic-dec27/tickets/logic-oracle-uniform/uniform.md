# Can the inspector compute a polynomial bound from the source?

**No in general relative to a recursive oracle.** There are two examples. In the first, even a single linear degree suffices on every fixed source, yet no correct inspector has a computable exponent valid on every pair. In the second, one inspector still runs in polynomial time for each fixed source, yet even the eventual degrees of a correct inspector cannot be bounded computably. Each oracle has **at most one member of each length**.

[Proof translation](translation.md) · [Bounded paths and prior results](scope.md) · [Checks and remaining scope](verification.md)

## The two clocks

Let $`U^A(M,n)`$ mean that some branch of a blank nondeterministic machine $M$ first accepts by time $n$, including time $n$. A deterministic inspector gets the description $M$ and unary $`n\ge 0`$. There are finitely many initially blank one-sided work tapes, one head per tape starting at cell zero, unit moves, a blank query tape with at most one bit written per step and a separate membership step giving the answer and clearing and resetting the tape. The same oracle answers all parties. There is no space test, advice, or free preprocessing.

Put $`b(M,n)=n+2+|M|`$. Require **one** inspector, correct on every pair. Compare three bounds on its running time.

| Bound | Requirement |
| --- | --- |
| Slice polynomial | $`O_M((n+1)^{d_M})`$ for some finite degree on each description |
| Effective eventual degree | $`C_M b(M,n)^{f(M)}`$ for $`n\ge N_M`$ with total computable $f$ and arbitrary finite $`C_M,N_M`$ |
| Effective whole bound | $`b(M,n)^{f(M)}`$ on every pair with total computable $f$ |

A computable multiplicative factor in the last row can be absorbed into $f$ since the base is at least two. A computable bound by source code gives one by description length by taking finite maxima for a decidable encoding. This applies to degrees as well. If a correct inspector had computable eventual degrees **and** computably bounded constants and cutoffs, running it on the finitely many smaller inputs per source with the recursive oracle would give a computable whole bound.

**Theorem.** For each row below the positive and negative results hold at the same oracle. Across rows the oracles can differ.

| Recursive oracle | Slice polynomial | Effective eventual degree | Effective whole bound |
| --- | --- | --- | --- |
| $`A_1`$ | Yes, $`O_M(n+1)`$ | Yes, degree one | No |
| $`A_\infty`$ | Yes | No | No |

In fact, for $`A_1`$ an absolute linear bound holds beyond a source-dependent cutoff. For both oracles the obstruction already applies to certifying absence on sources that never accept. This is a claim about **every** competing uniform inspector. A separate threshold hardwired for each source would be a different model.

## Coarse answers with variable address lengths

Enumerate binary descriptions in length-lexicographic order $`M_0,M_1,\ldots`$ starting with the empty string. Interpret invalid codes as rejecting. Use ordinary explicit transition lists. The enumeration is independent of the oracle.

For each power of two $`B\ge 1`$ and $`0\le i\lt B`$, use the following data.

```math
B\le n+1\lt 2B,\qquad u=2B-2,\qquad
w=B+i,\qquad P=16w+8,\qquad L_j=4(4w+2)^j\quad (j\ge 1).
```

Here $u$ is the largest bound in this bucket. For each $w$, exactly one level $`j=\lambda(w)`$ is active. At that level put exactly one of two addresses in the oracle, according to the truth of $`U^A(M_i,u)`$.

* True selects $`1^{L_j+1}`$.
* False selects $`1^{L_j+3}`$.

Inactive levels give two misses. The base length $`P=L_1`$ is used to schedule levels. Every other member is a raw word starting with zero of length divisible by four. All unspecified words are absent.

There is no collision. The residue modulo four identifies the type of address. After subtracting the suffix length, the valuation at two of $`L_j`$ is $j+2$, recovering $j$. An exact integer root then gives $w$, whose leading power of two recovers $B$, hence $i$. Also $`u\lt P\le L_j`$. Thus for any proposed raw words and levels the answers exist uniquely by induction on word length. Evaluation of a summary explores a finite computation tree, with every query of length at most $u$. This includes nested, adaptive queries. With computable data this completion is recursive given the data.

Use disjoint successive integer intervals $`[m,T]`$ with labels $`(e,d)`$, where $m$ is a multiple of four, $`m\ge 16`$, $`d\ge 1`$, and $`m\le T\le m^{2d}`$. Set

```math
\lambda(w)=
\begin{cases}
4d+2 & \text{if } P\in[m,T]\text{ with label }(e,d)\text{ and }i\ge e,\\[0pt]
1 & \text{otherwise}.
\end{cases}
```

The delayed level has $`L_{4d+2}=4(P/4)^{4d+2}\gt T`$, since $`P/4\ge \sqrt m`$. The rule examines **only the base**. A later interval containing a long address does not move it again. Adding intervals and raw words strictly above $T$ leaves all answers through length $T$ unchanged, by the same induction.

## The diagonal experiment

Enumerate pairs $`(I_e,f_e)`$ of partial deterministic oracle inspectors and partial ordinary computable functions from descriptions to natural numbers. The inspectors have direct membership access. A total exponent computable using a recursive final oracle is also ordinary computable and so has a representative in this list.

For each $e$ prepare $e+1$ distinct machines $`C_{e,r}`$, $`0\le r\le e`$. Set $`a=e(e+1)/2+r`$. The machine writes $`0\,1^a0`$ and guesses a nonempty binary payload, choosing on each payload write whether to finish. It queries once and accepts on a positive reply, halting without acceptance on a negative reply. Thus one marker in this column at length $m$ gives acceptance at $m+1$. Empty columns never accept. Choose explicit codes of length at least $e+1$, using spare states if necessary, so their indices are at least $e$. All columns are disjoint and avoid summary words.

At each stage $`s=1,2,\ldots`$, examine all $`e\le s`$ in order. A requirement is ready if all $e+1$ values $`f_e(C_{e,r})`$ have returned within $s$ ordinary simulation steps apiece. This bounded test has no oracle calls. In the first construction give $e$ one round at first readiness. In the second give it one round at **each** ready stage. In a round visit each column in order, skipping any already marked. Only its own visits can mark a column.

At a visit write $`C=C_{e,r}`$, $`d=f_e(C)+1`$. Choose the first multiple of four $m$ strictly beyond $s$ and every previous interval, satisfying

```math
m\ge\max\{16,|C|+3,a+3\},\qquad
2^{m-a-2}\gt T=(m+3+|C|)^d.
```

Such lengths exist because $a,C,d$ are fixed here. In particular $`m\le T\le m^{2d}`$. Install the interval $`[m,T]`$ with label $`(e,d)`$ **before** making the following comparison. Use the completion with earlier markers retained, no new marker and no future intervals or markers as the baseline.

1. Run $`I_e(C,1^{m+1})`$ for at most $T$ steps in the baseline. If it does not return the answer “absent through $m+1$” within the cap, retain the baseline for this visit.
2. Otherwise choose the first payload of length $m-a-2$ giving a word in this column that was never queried directly in that transcript. There are more than $T$ choices and at most $T$ probes. Compare to the completion adding just this marker with the same interval data.
3. If no probed summary differs, retain the marked completion. If some probed summary differs, choose the first such query. Retain the side on which the **source described by that summary accepts through its horizon** $u$. Charge this visit to that source index $i$. For a negative indicator, the accepting side is the side where the indicator is absent.

Each decision fixes the prefix through $T$. Later visits can extend either choice with fresh intervals. Each stage terminates, including simulations of possibly incorrect inspectors and the two finite completion calculations. For a word of length $q$ run just the stages up to $q$ and evaluate it in the resulting completion. All later bases and new markers are above $q$. The bounded tests of partial programs are ordinary finite simulations even for programs that try to compute the construction itself. This proves recursiveness. The raw rule puts at most one member at each length divisible by four, and the address calculation proves the claimed sparsity at all other lengths.

## Why the lower bounds survive adaptive queries

A query made within the cap has length at most $T$. In the two completions of a visit, answers at all lengths strictly below $m$ coincide by induction. The only raw difference is the unqueried marker. If a probed summary differs then its active level and address are common to both completions and its parameters satisfy

```math
m\le u\lt P\le L_j\lt L_j+1\le T.
```

Indeed if $u\lt m$ the entire bounded tree would see identical replies. Since $P$ belongs to the current interval, any $i\ge e$ would force $L_j\gt T$. Hence any charge must go to one of the **first $e$ sources**. The restriction is on the source in the actual query. It holds regardless of what summaries this source itself reads.

Every charge establishes an accepting branch of its source by some $u\lt T$ in the chosen completion. All replies on that branch are frozen. At any future visit, for that same source a horizon below the new $m$ sees identical computations in the two alternatives. A horizon at least the new $m$ already includes the fixed accepting branch in both. Thus **each source index is charged at most once**, including across different rounds, scales and polarities.

Suppose $I_e$ is sound whenever it asserts absence through the supplied bound. For a timely assertion in step 2, the uncharged case of step 3 is impossible. All direct replies along the baseline transcript would be the same in the marked completion, and hence in the final oracle at those addresses. By induction on deterministic steps it would assert absence on the final oracle even though the new marker gives acceptance at $m+1$. This argument does not prescribe any nonadaptive set of queries.

If $f_e$ is total, at most $e$ visits for this requirement can be charged over the **entire** construction. Choose one of its $e+1$ columns whose visits never receive a charge. No such visit can mark it, so it stays empty and is visited in every assigned round. On every one of these visits the baseline receives no timely absence assertion and is retained. The full capped transcript persists. A correct decider must ultimately assert absence on this fixed column, so it uses strictly more than

```math
T=b(C,m+1)^{f_e(C)+1}
```

steps. One visit refutes the proposed all-input bound. Infinitely many visits at increasing lengths on this **same** $C$ refute even $`K_C b(C,n)^{f_e(C)}`$ with an arbitrary finite multiplier and starting point. The argument needs only soundness of absence assertions on all pairs and a bound for producing them on globally empty sources.

## The one inspector for the upper bounds

The following algorithm works unchanged for either final oracle.

1. Compute the index $i$ and the bucket $B$ from the input. If $`i\ge B`$, exhaust the finite tree through $n$ and answer directly.
2. Otherwise calculate $w$ and try levels $j=1,2,\ldots$ in order. Ask the two addresses at each level until one hits. The negative indicator proves absence through $n$ since $n\le u$.
3. On a positive indicator, search the tree in increasing time up to its **first** acceptance and compare that time with $n$. The hit guarantees termination. The tree before first acceptance depends only on the source and oracle. Its cost can be an arbitrarily large constant on this slice. No enumeration limit is supplied to the inspector.

Fix $i$. Step 1 takes the exhaustive option only finitely often. Delays only come from $`e\le i`$, and for each such $e$ there are at most $e+1$ different values of $d$ even over infinitely many rounds. Thus all levels needed for this $i$ are bounded by a finite $`J_i`$. There is no procedure in the inspector computing that bound. For $`i\lt B`$ we have $`w\lt 2B\le 2(n+1)`$. The work through the last address is $`O_{J_i}((n+1)^{J_i})`$ plus source-dependent setup and search. Indeed binary arithmetic on $`O_{J_i}(\log(n+2))`$ bits suffices before printing each address. Reading unary into a binary counter and printing unary by counting down cost linear time in the respective lengths, including head returns, by summing the geometric carry and borrow counts from the low end. Tape delimiters or a tracked highest bit handle zero. Query writes and clearing replies are included.

In the one-round construction there are only finitely many intervals from $`e\le i`$. Eventually level one always works. Its address length is bounded by an absolute multiple of $n+1$. The fixed first-witness search can use separate work tapes, with decoding of the fixed description absorbed in the source-dependent constant. Thus the time on the tail is bounded by $`K(n+1)+K_M`$ with absolute $K$. This proves the table. In particular, dropping finitely many exceptions per source would erase the first separation and leave the second one intact.

## Which part of the approximation argument is effective?

Chen and Flum, [*A Parameterized Halting Problem*](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=6), pp. 6–9, use **absence** through $n$ for the yes polarity of p-Halt. Their uniform classes permit an arbitrary dependence on description length. Their strongly uniform classes require a computable dependence. The two rows put the common-oracle version in $`\mathrm{FPT}_{\mathrm{uni}}\setminus\mathrm{XP}`$ and in $`\mathrm{XP}_{\mathrm{uni}}\setminus\mathrm{FPT}_{\mathrm{uni}}`$, respectively. The second also excludes the intermediate effective eventual degree condition. The size convention $b$ avoids exceptional bases zero and one.

For Proposition 6, take positive times and bounds, treating immediate acceptance separately. The indicator of absence through $u$ is a valid coarse answer with constant slack three, since $`n\le u\lt 3n`$. The finite fallback can compute the same indicator through $u$. Searching for the first witness accounts for one source-dependent cost, but **even obtaining adequate negative information** need not have an effective clock.

Indeed, any approximation as in that proposition with nondecreasing polynomial-time unary slack $`\rho\ge 1`$ can be run at $`n\rho(n)`$. Its yes gives a sound absence assertion through $n$, since $`t\le n`$ would force rejection by $`t\rho(t)\le n\rho(n)`$. It gives such an assertion on every globally empty machine. The rescaling and simulation preserve both types of effective exponent bounds, with computable changes of degree. The preceding lower bound for assertions alone therefore applies even to such approximations. This does **not** separate strong approximation from strong exact inspection.

Conversely, for any fixed oracle, a sound procedure asserting absence through $n$ on all globally empty sources within the proposed slice polynomial or effective eventual bound suffices for exact inspection with the corresponding type of bound. Run it in parallel with a search through the bound in increasing time, stopping at first acceptance or exhaustion. On a nonempty source the latter explores at most the fixed tree up to first acceptance and can compare with the input in linear time. On an empty source the former suffices throughout its promised range. Finite exceptions are covered by the bounded search. Separate simulated tapes and a query buffer for each process allow polynomial overhead with an absolute degree for sharing a clearing oracle tape. This is the clock distinction behind Lemma 5 and Proposition 6. A bound for the finite search as a computable function of the source does not follow from this argument.

[Theorem 34](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=31) concerns the ordinary uniform condition, including its equivalence to existence of a polynomially optimal propositional proof system. The construction rules out a general inference of either effective clock from the per-description condition that works at every recursive oracle. It gives no unrelativized separation and makes no assertion that the other equivalences all relativize.
