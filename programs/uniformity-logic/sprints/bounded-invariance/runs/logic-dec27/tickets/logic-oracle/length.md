# When one extra query symbol changes bounded inspection

The [published oracle comparison](oracle.md) uses an address much longer than the evaluator's queries. Is permission to go beyond them consequential? The following construction gives a sharp example. It defines a **new oracle** $B$. We make no claim about a short-query lower bound for Egidy’s original oracle.

## Statement

Use the deterministic, exact model of [the comparison](oracle.md#contract). A capped evaluator is a clocked program on a labelled digraph with $v$ vertices. It returns zero if it tries to query a word longer than $v$. A checker gets the description and $`1^n`$ and must decide invariance through size $n$. Every query is written out. One checker serves all descriptions, with polynomial time allowed to depend on the fixed description.

There is a single $B$ with infinite $`\mathrm{PH}^B`$ and p-optimal translation for validity of oracle circuits such that the following hold.

* **Length at most $n+1$.** One checker handles all capped evaluators in polynomial time per fixed description. For each description it makes only one query for all sufficiently large bounds.
* **Length at most $n$.** Even the explicit family $`(E_i)_{i\ge 0}`$ below, zero off paths and using at most one query per evaluation, has no such polynomial checker. For every correct deterministic checker on this family there is a **fixed** $i$ such that $`E_i`$ is invariant at every size, yet for every $`n\ge i+4`$ the checker on $`(E_i,1^n)`$ must either ask a longer query than $n$ or ask **more than** $`2^{n-i-4}`$ distinct queries of length $n$. This bound holds even without a running-time assumption.
* On this family the longer-query checker needs at most one query at **every** bound. At the shorter cap, exhaustive inspection of the relevant addresses needs at most $`2^{n-i-3}`$ distinct queries of length $n$, within a factor of two of the lower bound on the selected slice.

There is also a one-query inspector of all ordinary clocked oracle evaluators if polynomially longer addresses are allowed. In particular the shorter cap is an additional restriction. Nothing here derives that restriction from the sprint’s unrestricted inspector.

## Where the information is stored

Fix any $Y$ with infinite $`\mathrm{PH}^Y`$, for instance the oracle of [Egidy, Corollary 38](https://arxiv.org/pdf/2602.02294v1#page=20). Answer $`0x`$ by $Y(x)$. All other yes answers belong to the following two types. Unused addresses answer no.

**Markers at length $n$.** For $`0\le i\le n-4`$ the addresses of column $i$ are

```math
10\,1^i0\,x,\qquad x\in\{0,1\}^{n-i-3}.
```

Choose at most one marker in each column at each length. These choices are made below.

Define $`E_i`$ to return zero unless its input is a directed path on $`v\ge i+4`$ vertices. Read labels in path order. Compare the first two for a flag, one if increasing. On the suffix beginning at the third vertex use the first $`v-i-3`$ consecutive comparisons to form $x$, one for increasing. Make one query at the address of length $v$ in column $i$ with payload $x$. Return one exactly when both the reply and the flag are one. A single fixed polynomial clock per $i$ covers path validation, decoding and the query write.

Every $x$ occurs. Orient each constrained comparison from its required smaller position to its larger position. These edges lie in a path and are acyclic. A topological order assigns labels from $3$ onwards. Use labels $1,2$ on the flag pair in either order. Thus a marker gives disagreement by a single exchange. Without a marker in the column at that size every answer is zero. Invariance through $n$ is precisely absence of a column marker through $n$. This also proves the exhaustive bound by scanning each relevant column through that size.

**Summaries at length $`L+1`$.** For $`L\ge 2`$ use the following disjoint addresses indexed by $`0\le a\le L-2`$.

| Address | Answer |
|---|---|
| $`110\,1^a0^{L-2-a}`$ | Invariance of $`E_a`$ through $L$. |
| $`111\,1^a0^{L-2-a}`$ for $`a\ge 1`$ | Invariance through $L$ of capped evaluator number $a$ in an effective enumeration of finite clocked descriptions. |
| $`111\,0^{L-2}`$ | The universal prefix test in [the fixed-index construction](oracle.md#one-fixed-index-all-descriptions) with $`m=L`$, now directly encoded as one bit. |

There are no summaries before length three or markers before length four. The last entry takes the universal conjunction of the test $`R^B`$ there, with separate mode tags for inspection and proof validity. Decode $L-1$ as the tuple of control values. On malformed data use a fixed answer. Limit all simulated query lengths to $L$, returning failure on overflow. This never truncates a prescribed instance. The simulated time limit $t$ is less than $L$ and well-formed output circuits have at most $t$ bits of wiring to describe each query. Thus all three entries use only answers through $L$. Even arbitrary adaptive queries to earlier summaries cause no circularity.

The family uses canonical descriptions indexed by $i$. For the family, use the first entry with $`L=n`$, answering trivially when $`n\lt i+4`$. For a general capped evaluator, use the second once $`n\ge a+2`$. Before then the checker itself enumerates graphs and permutations with oracle queries of length at most $n$. This is finite overhead for each fixed description. For unrestricted inspection use the last entry at its prescribed packed $m$ in place of the tally address. The same replacement in the proof system of [the translation argument](oracle.md#translation-and-the-choice-of-language) preserves the proof and the query-free translation because the new address has length $m+1$. We derive this property anew for $B$.

The part starting with $1$ has only linearly many yes words per length. Consequently $B$ is a marked join of $Y$ with a sparse set. [Egidy, Theorem 7](https://arxiv.org/pdf/2602.02294v1#page=8) preserves infinitude of the hierarchy for any such join. The prefix convention and the numerical marked join simulate each other with polynomial overhead for this hierarchy statement. All query lengths in the construction use exactly the prefix convention.

## Choosing the markers simultaneously

Enumerate all deterministic oracle machines $`C_i`$ with no time limits. At length $n$ the shorter lengths, the base answers and the summaries of length $n$ are already fixed. Only the marker columns at length $n$ remain. For each $`i\le n-4`$ put

```math
j=n-4-i,\qquad b_j=2^j.
```

Column $i$ has $`2^{j+1}`$ sites. The trial for this column is true exactly when $`C_i(E_i,1^n)`$ returns “invariant” without any query longer than $n$ and with at most $`b_j`$ distinct probes into **all** current marker columns together.

Each trial is an adaptive binary tree of depth at most $`b_j`$ over the current marker sites. Unfold the computation until the next fresh such question. Repeated answers are known along that branch. All shorter replies and all other replies at length $n$ are fixed. Stop with false if a longer question or an over-budget fresh question is requested, before answering it. A branch which runs forever without a fresh question or an answer also gets false. This is a mathematical definition of a finite tree, with no claim that the tree or oracle can be effectively constructed. It works for partial machines and never consults future rows.

Start with all marker columns empty at this length. Process trials in order of **increasing** $j$, so smaller columns come first. Retain all sites probed on each realized branch, even for a false trial. Through trial $j$ the total retained, including that trial, is at most

```math
\sum_{h=0}^{j}2^h=2^{j+1}-1.
```

If the trial is true, mark one site of its own column outside the retained set. If false, leave that column empty. The strict inequality with the column size makes this possible. Every later change avoids all retained sites, so each adaptive path and its truth value survive. Hence in the final oracle

```math
\text{column }i\text{ has a marker at }n
\quad\Longleftrightarrow\quad
\text{the trial for }C_i\text{ at }n\text{ is true}.
```

For example, at $n=5$ the trials have budgets one and two. The first can spend its only probe in the second column. If the second trial then probes two other sites of that column, three of its four sites are protected. Avoiding only the second trial’s probes could invalidate the first. The fourth site is still free.

Now fix any correct checker $`C_i`$. A marker in its column at **any** eligible length would imply a true trial, hence a genuine answer “invariant” at a bound containing that same marker. This contradicts the path test. Therefore its column is always empty, and the correct answer on this fixed description is always “invariant”. The equivalence forces every eligible trial to be false. Totality and correctness now force the longer query or more than $`b_j`$ distinct current probes. This is a simultaneous conclusion about one oracle and one fixed slice per checker. It does not require finding the checker’s polynomial or changing the description with $n$.

## Verification and provenance

[Diagonal.lean](Diagonal.lean) checks the combinatorial argument with Lean 4.19.0 and `Std.Tactic`. At stage $`t=n-4`$ the Lean row uses index $`j=t-i`$, in the reverse order to the machine indices. The declaration `InspectionDiagonal.transcript` obtains a certificate from an adaptive tree. `oneLength` protects all earlier trials, `allLengths` assembles one sequence dependent only on the past, and `adaptive` proves the conclusion for all machine indices assuming sound quick replies. In particular, the proof uses no prospective knowledge of the final table in the choice of an earlier trial. To instantiate the formal family, take a false leaf for indices beyond the current stage. Use the same convention for impossible histories. Column sites are numbered by the binary values of their payloads, including leading zeros. The conversion of machines to trees, path encoding, sparse join and proof systems are hand arguments.

```sh
cd lean
"$HOME/.elan/bin/lean" ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle/Diagonal.lean
```

The axiom report for `transcript` lists `propext`. The other printed declarations list `propext`, `Classical.choice` and `Quot.sound`. There is no independent review in this ticket.

[Baker, Gill and Solovay, Theorem 3](https://doi.org/10.1137/0204037) (1975) use an unqueried word in a sparse oracle diagonal. [Egidy’s 2026 preprint](https://arxiv.org/abs/2602.02294v1) supplies the sparse-join comparison and the precedent for placing a soundness bit beyond its dependencies. The specific deductions here are the simultaneous allocation of geometric budgets, the invariant slice at every length for each correct checker, and the matching next-length summaries. Priority remains open. The one-symbol difference refers to this exact binary oracle representation. An arbitrary recoding can change it.
