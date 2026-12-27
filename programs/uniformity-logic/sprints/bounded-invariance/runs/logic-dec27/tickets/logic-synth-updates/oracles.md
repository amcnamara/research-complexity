# A barrier to transferring just the answer

**Candidate relative theorem.** Use the [charged common-oracle convention](https://github.com/amcnamara/research-complexity/blob/0586ba6aa2219ad8ef1d533ebe930dd4ecc35860/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-rereads/barrier.md#common-model) in every role. There are four separate recursive oracles with the following properties. Each **row** uses only one oracle, shared even with the unrestricted target. Write $D$ for unrestricted short matching and $`Y_j`$ for matching with cyclic updates confined to the first $`\min(t,L(t)^j)`$ blocks. Thus $`Y=Y_4`$. $`B_j`$ is the [static repeated-word test](transfer.md#conventions) of width $`L(t)^j`$.

| Oracle | Deterministic joint inspection holds for | Even common polynomial proof length fails for |
|---|---|---|
| I | $`B_3`$ | $Y$ |
| II | $Y$ | Both $`B_4`$ and $`Y_5`$, hence also $D$ |
| III | $`B_4`$ | $`Y_5`$, hence also $D$ |
| IV | $D$ | $`B_4`$ |

In the middle column one deterministic program decides absence of a legal error for every forward tester on all admitted words through unary $u$, with time polynomial per fixed description. In the last column there is no unrestricted polynomial-time proof system for oracle tautologies giving short proofs of the exact output of every globally sound guarded producer on all its proofs.

The negative conclusion implies failure of pointwise recognition fast at clean bounds, hence also joint recognition, **even with shortest nondeterministic accepting time**. In particular at I the raw cubic criteria hold and the cyclic transfer fails. At II the cyclic criteria hold but neither upper comparison can be reversed. III and IV distinguish the two upper comparisons from each other. These are barriers to proofs carrying over to this access convention. They imply no unconditional separations.

## Model and implications used

A query tape is charged to the same cell bound as each ordinary work tape of a bounded machine. Write at most one bit per step. A reply takes a step, returns the head and clears the tape while retaining the visited extent. There are no unit-cost queries on a substring of a proof. An oracle literal takes a word of constant bits and Boolean variable arguments, of arity at most the producer's squared work bound. Each variable argument is charged in order for name retreat. A refuting assignment gives the actual membership query. Keep the empty and complete branches with the full padded truth-table check in the oracle language. All proof writers, recognizers and targets have the same oracle, paying for the entire written query.

The [pointwise-to-length direction](transfer.md#proof-length-writers-and-exact-outputs) still works. For a given producer the forward error tester simulates its host and guesses a consistent satisfying assignment for the inner CNF. Store the producer's pending query in bounded work, and issue actual calls including queries needed for the interpretation of completed literals. All arities and pending words fit within a constant enlargement of squared work. Wait for checked termination before permitting an error. The same external test applies. An unrestricted target with unary fuel can check a claimed accepting branch of the pointwise absence recognizer on the supplied proof and compute the original filtered output. This proves soundness even for untrusted descriptions. On globally sound ones the certificate and fuel can be short. This direction **does not** require reflecting arbitrary oracle calls back into formulas.

Joint inspection also gives joint finite soundness by the same error search and, when deterministic, gives writers by measuring the actual test time. Conversely joint finite soundness with short nondeterministic accepting runs implies common length by a frame checking its affirmative branch through the proposed length. The repeated-word reductions for $`B_j`$ still work with the charged query tape since they preserve actual replies and extents and replay a bounded query bit by bit. To pass failure from $`Y_5`$ to $D$, a $D$ producer can check the added restriction in one scan while simulating the $`Y_5`$ producer. A late failure after printing uses stationary timeout for total discard. The two systems agree on every full proof.

## Summaries granting the positive part

Fix one row of the table and call its positive test $G$. Words beginning with zero hold raw bits specified below. At addresses beginning with one store just the **existence** of a legal accepting error for $G$ through $u$ for a coded tester $E$. Frame $E$ and the canonical binary $u$ by fields $`1^{|x|}0x`$ after the leading one and pad by zeros to total length

```math
 \lambda=2^{\,e(E)L(u)},\qquad
 e(E)=(l+2)^3(c+h+A+2)^2 .
```

Here $l$ is the code length including positive clock and work constants $A,h,c$, with clock $`A(m+2)^h`$ and work $`cL(m)^2`$ at actual custom length $m$. Use explicit finite tables, unary tape count and at most $l+2$ bits per state or symbol. This padding covers the header and strictly exceeds the largest tested clock since its base-two logarithm is at most $`(A+h)L(u)`$. Invalid addresses and the empty word give zero. Dependencies have strictly smaller length, including in queries to other summaries. This completion is well defined by length induction. For each fixed tester writing the address and reading its bit have polynomial cost in $u+1$. A deterministic inspector answers absence by negating that bit.

Take a cutoff $`P=2^r`$ and give each test the provisional replies of all shorter summaries. There are at most $`J=2P^2`$ valid summaries through $P$, since $`l\le r`$ and $`u\lt P`$. With all other raw bits fixed except for one row of graphs, each test is a union of layered programs of depth $`4P=2^d`$, $d=r+2$, as in [the recombination lemma](recombination.md). Guess a typed length through $u$, simulate the bounded tester and pad the program after checking acceptance. A real reply amounts to one edge test, a constant, or the known provisional reply. Other transitions use no probe.

There are **two different accounting options** for the same acceptance predicate.

* Fix the length and all independent input bits in advance. They select one program, not a fresh program at each cut. Given this choice the symbol at the current position is hardwired. For $`B_j`$ one may take $`R=r+r^j`$ and for $Y$ take $`R=r+2r^4`$ by the exact log count. The number of state bits is $`w=O(r^2)`$. Indeed the configurations, all tapes including queries, head marks and visited extents fit $`O((l+2)^2 cL(u)^2+r)`$ bits by the exponent in the padding. Include the scale, lengths, time counters and finite control. The estimate is uniform even over varying codes.
* For $D$ or $Y$, generate the input online. Guess the initial row and replace each bit in place as its new bit is supplied, enforcing the prescribed changes for $Y$. Buffer the current pair over stays. Every partial valid generation extends, so even an early halt is legitimate. The program chooses the length internally and stores one cubic-logarithmic row, giving $R=0$ and $`w=O(r^3)`$.

These are representations for the **analysis** of the summary answer, with unconstrained nonuniform transition tables. They grant the bounded tester no additional tape. One can count the exact states of each finite representation when selecting the cutoff. In particular the asymptotic constants are not a hidden effectiveness premise.

## Graphs and a fixed producer per target

Enumerate all deterministic polynomially clocked oracle transducers $`V_i`$ with total defaults, $`i\ge0`$. Every polynomial-time target on the final oracle has such a representative there. For an integer $`a\ge 8`$ put

```math
s=\lfloor a^2/8\rfloor,\qquad H=3s,\qquad K=2^H.
```

Use separate raw regions for each negative test $F$ scheduled on this oracle, each $i$ and each $a$. In that region there are $K$ rows indexed by $H$-bit strings $z$. On each row place $m$ independent $k$-partite graphs with $K$ labels per part and an arbitrary set of marks indexed by $H$-bit words $y$. The desired property of the row is that **every** graph contains a full clique.

| Negative test $F$ | Graph count $m$ | Parts per graph $k$ | Program choice used to bound a positive summary |
|---|---|---|---|
| $Y$ at I | $a$ | $a$ | Fixed cubic data |
| $`Y_5`$ at II and III | $`a^2`$ | $a$ | Fixed quartic data |
| $`B_4`$ at II and IV | $1$ | $`a^2`$ | Online cubic work |

For example put a zero, a two-bit tag for $F$, unary $`1^i0\,1^a0`$, the row $z$ and a type bit. At type zero append a graph index, two increasing part indices (each index in exactly $a$ bits), and the two $H$-bit labels in order. At type one append $y$. Use zero-based indices in range. Other raw addresses return zero. All these lengths are $`O_i(a^2)`$ and at least $H$. Write $`M(F,i,a,z,y)`$ for the mark bit.

For each fixed $F,i$ build one deterministic guarded producer over **all** $a$. Read a common row name $z$ and a proposed vertex in each part of each graph. Verify every required edge by a charged query. On failure return the fallback. On success print exactly the negation of one unit clause containing the positive oracle atom

```math
 M(F,i,a,z,X_0\ldots X_{H-1}).
```

This denotes the entire mark address, with constant prefix bits and $H$ variable bits. The formula string depends on $F,i,a,z$ alone. It is a tautology exactly when the row has **no** mark. The arity fits a fixed multiple of $`L(\text{custom length})^2`$ and variable names are increasing.

**Cyclic layouts.** Take $`T=2^{64a}-2`$ and custom length $N(T)$. Use a stable sweep of $W=w(T)$ blocks per graph, with a complete replacement sweep in between. In every stable sweep require a constant row encoding $z$, the $a$ proposed labels and zero padding. Remember $z$ across the sweeps. Reserve one pass for each pair of parts, keeping two labels and $z$ for the call. There are more than enough columns and passes since $`(a+1)H\le W`$ and $`a^2\le W`$. In replacement sweeps the fixed guard allows one cyclic column to be set per block. This suffices to write any next row. The $`(2m-1)W`$ blocks fit the active cap since $`W=(64a)^3/8`$ and respectively $`m=a,a^2`$. Continue with equality within each pair through the end. Every desired array has a valid encoding. Every valid successful proof certifies a full clique in each graph.

**Static layout.** For $`B_4`$ take $`t=2^a-2`$, row width $`a^4`$ and custom length $`ta^4`$. The row $z$ and $`a^2`$ labels fit since $`(a^2+1)H\le a^4`$. Require zero spare bits. Use one copy per pair to issue the calls. Require $`t\ge a^4`$, rejecting finitely many smaller scales.

Both layouts check image lengths by counters, use $`O_i(a^2)`$ cells per work and query tape, and finish within effective polynomial clocks. Only print after the checks. The external guard remains in force through the last bit. Off-type inputs give the fallback. There is **no** oracle call to the mark in this producer. Marks affect the truth of its output.

## A stage defeats a length bound, without a writer

Visit each triple $`(F,i,e)`$ with positive integer $e$ in an effective fair order. At one stage test **all** target proofs of length at most $`2^{ea}`$. Choose a fixed integer $`D_0`$ large enough from the explicit clock of $`V_i`$ and $e$ that every such computation for large $a$ takes at most $`P=2^{D_0 a}`$ steps on any oracle. Include all query writes and the output, and set $`r=D_0a`$, $d=r+2$. Select a fresh $a$ large enough that

* the layouts fit, all current raw addresses lie strictly beyond the previous frozen cutoff and at most $P$, and $P$ exceeds that cutoff,
* $`s\ge 2d+5`$, $`msk\gt R+3s+m(w+3s)`$ for the chosen representations of **all** summaries through $P$,
* $`JP\lt K`$ and $`2J+P\lt K`$.

For fixed $`D_0`$ the latter two follow from the quadratic exponent of $K$. In the three negative rows the left side $msk$ has order $`a^4,a^5,a^4`$ respectively. The right side is $`O_{D_0}(a^3),O_{D_0}(a^4),O_{D_0}(a^3)`$. Thus effective trial suffices, without predicting the exponent of any claimed length simulation. All new raw addresses through $P$ outside the current region are zero.

### Reserve witnesses

Start with all completions of the current region in which **every row fails the desired property**, that is, each row has at least one graph without a full clique. Marks are initially arbitrary. Process all valid summaries through $P$ in increasing order of length. Substitute previously recorded answers to shorter summaries and use zero on malformed words.

For each test record one if some still allowed completion admits an accepting path. Reserve every raw answer along one such path, of either sign. This leaves at least one allowed completion. Otherwise record zero. These zero tests continue rejecting every remaining allowed completion with the substituted replies. A yes needs at most $P$ raw probes. Since $`JP\lt K`$, choose a row $z$ untouched by all reservations. Fix the other rows as in one final allowed completion. This is the [reservation rule](https://github.com/amcnamara/research-complexity/blob/8627d01fc3c12ba8393d468b09c9858f52a77487/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-logcross/oracles.md#a-reservation-rule) applied to rows of several graphs.

### Keep both possible completions honest

In the chosen row place a random planted array of labels as in [recombination.md](recombination.md). Independently choose one uniform mark name $y$. Compare the two completions with the same graphs and, on this row, either no marks or exactly the mark $y$.

A recorded one still has its path in both completions with the substituted replies. For a recorded zero, fix either choice of marks, conditioning on $y$ if needed. The corresponding program union rejects **every** graph array on this row lacking the property. Otherwise such an array together with the fixed other rows would have been an allowed accepting completion. Its probability of accepting the planting is less than $1/K$. The same argument works for every recorded zero without independence among tests. Thus the chance of any failed zero in either completion is at most $2J/K$. When none fails, induction on address length proves all provisional summaries are the actual ones through $P$ in both oracles.

**Choose a proof before varying the mark.** With the provisional summaries, the planted labels and the empty mark set, check by finite enumeration whether **any** proof of length at most $`2^{ea}`$ makes $`V_i`$ output the exact formula for this row. If so, choose the first in length-lexicographic order. This choice may depend on the entire planted array and all provisional answers. It is independent of $y$. Only this one computation needs protection. Conditional on the array it probes at most $P$ mark addresses, so the probability it probes the changed bit is at most $P/K$. The enumeration is in the oracle construction, with no time restriction and no assertion that a proof can be efficiently found.

The total excluded probability is at most $`(2J+P)/K\lt1`$. Test finite possibilities and pick a surviving pair. In particular we did not condition the mark on successful preservation of the zero answers before the probe bound.

* If no short proof was found, keep the unmarked completion. A legal custom proof exists from the planted labels, the competitor formula is true, and there is no short target proof for it.
* If a short proof was found, keep the marked completion. The chosen target computation still prints the **identical** formula. Setting its variable suffix to $y$ refutes it. This target is unsound.

Freeze every raw address through $P$. Later choices cannot change summary answers or target computations so protected. To compute a raw answer, run finitely many stages until the cutoff covers its length. For a summary evaluate by recursion on strictly shorter queries, using finite branching and explicit clocks. Random choices above only show that the finite searches terminate.

## Final quantifiers

Fix any target sound on the final oracle, represented by $`V_i`$. At every stage for this $i$ the second case was impossible. In its regions no marked row with all required cliques exists, since other rows always fail the property. Regions for other indices or layouts have disjoint addresses. Hence for each designated $F$ this **one fixed** competitor indexed by $F,i$ is globally sound, including on other scales, malicious custom proofs, and the common branches. Scales outside its stages have no raw edges of its type. Blank regions cannot contain a full clique since $`k\ge2`$.

At its stages the source proof length including the tag is at most $`2^{C a}`$ for an absolute constant $C$ and all sufficiently large $a$. Yet proofs through $`2^{e a}`$ fail in the target for unbounded $e$ at increasing fresh scales. This exceeds every fixed polynomial bound in the actual source length, even allowing an arbitrary description-dependent multiplicative constant. This proves each negative entry. The same quantifier order works for both negative tests in II. No new competitor per exponent, oracle stage or supplied word is allowed or used.

This strengthens the [earlier writer obstruction](https://github.com/amcnamara/research-complexity/blob/8627d01fc3c12ba8393d468b09c9858f52a77487/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-logcross/oracles.md#oracle-a-gives-inspection-without-translation) in the indicated comparison. Protecting one selected computation **after an existential search over proofs** is what makes the conclusion about length possible. It would cost too much to reserve the union of all those paths. The [one-sided comparison](https://github.com/amcnamara/research-complexity/blob/90abfb181bc76e009188dbe6e6b5b4f8da8e0b75/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-onesided/relative.md) likewise concerns writers. None of the oracles above resolves transfer from a common target for the full cubic gap to one for logarithmic crossings.

## Replay scope

[stages.py](stages.py) checked 180 illustrative budget cases and 505 layout sizes. In 120 of the budget cases the inequality charging the entire program choice at every graph would have failed. A toy target asks about a proof's index and the following position. Across 2,077 mark trials the first proof chosen in the unmarked world survived 1,953 times. Always choosing the proof indexed by the future mark gave zero surviving computations. There were also 96 checks of nested replies on changes outside reserved fields. These tests check accounting and quantifier order. They do not implement the infinite diagonal or replace the [combinatorial proof](recombination.md).
