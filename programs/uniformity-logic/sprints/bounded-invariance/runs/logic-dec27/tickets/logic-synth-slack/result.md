# Square-root slack preserves full bounded order inspection at degree three

**Candidate for symmetry and the endpoint.** On one labelled simple undirected graph of maximum degree at most three, vary only the singleton $F$ naming the first vertex. The sentence uses equality, adjacency, $F$ and two reusable first-order variable names. At positive size $n$ require at least

```math
 k(n)=\max(1,\lceil n/2\rceil-\lfloor\sqrt n\rfloor)
```

distinct first vertices of each truth value. Existence through an inclusive unary bound and full bounded order inspection reduce to one another with **one complemented query each**. The full question asks for invariance under every pair of auxiliary linear orders on every relational structure through the bound. Both translated descriptions are computed before the bound. A single deterministic algorithm polynomial per fixed description exists for one problem exactly if it exists for the other. The existence question remains open.

## Why the previous argument breaks and how to recover

The [degree-three construction](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md) has a private tail of $c$ possible true starts per $2c$ vertices of a checked cell. Exact half forces all cells to pass. [One wrong read](seam.md) in its single computation grid costs exactly $c$ starts, yet destroys the only apparent acceptance. Even a globally empty source gives connected false positives at arbitrarily large sizes. For a fixed additive allowance below $c$, one can still recover a solution on just the voting cells.

The repair leaves the graph simple, uncolored and of maximum degree three.

1. The [finite window argument](windows.md) adds a self-similar tile field within each computation rectangle. Unless an accepting square of side below $L$ exists, all two-dimensional offsets less than $L$ have different windows of side $`4KL`$ in a sufficiently large correct patch. The proof handles diagonal shifts and finite boundaries.
2. [Packing](packing.md) uses the product of four computation planes. Eight directions fit in eight cyclically joined cells, with one direction per cell. A bundle of these cells costs $2B$ vertices including $B$ tail positions. On any graph passing the vote threshold there are $m$ voting bundles. Missing verified neighbors can be charged to disjoint inactive bundles. Completing the partial maps on the voting bundles gives permutations with few local errors.
3. Put $`L=1+\lceil m^{1/8}\rceil`$. For a fixed vector of eight offsets, check the four plane windows at each step of a path with those offsets. Only $`O(L^3)`$ positions are inspected per root and vector. Along clean paths from one root, the endpoint determines all eight offsets unless there is a short accepting computation. The missing votes cannot spoil enough paths. The integer count forces a collision.

In particular, for any blank nondeterministic machine on finitely many one-sided tapes with unit head moves or stays, simultaneous transitions and an accepting halt without continuation and any positive integer $w$, the compiled graph sentence has a qualifying graph through $`2Bw^8`$ vertices **if and only if** there is an accepting computation of at most $`w-1`$ steps. An actual history of side $v$ yields a connected, exactly balanced graph of size $`2Bv^8`$. Soundness allows arbitrary components and does not assume exact coverage.

## From the full inspector's input to a graph question

Write $`W_\chi(j)`$ for disagreement of the least fixed-point sentence $`\chi`$ on two orders of **one** structure of size $j$. On unary $j$ guess each relational table once and two lists of all vertices. Check both lists are permutations and evaluate on the shared tables, succeeding exactly if the two results differ. Every positive fixed point of arity $a$ admits at most $`j^a`$ strict increases followed by the stability check. Charge all tuple evaluations at every stage and nested evaluation recursively, including sequential scans for table access. The fixed syntax gives an effective polynomial bound on every branch. All initialization is included.

Use the [counted clock](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) on a finite number of one-sided tapes with simultaneous transitions. From blank tapes guess positive $j$. On input and timer tapes write a left delimiter moving right, write $j$ marks moving right, write a right delimiter moving left, return across the marks and stay one step at the left delimiter. This costs $`2j+3`$ steps. No move left of the origin is needed. A guess that never ends never accepts.

Signal the first of $D$ timers at every step during evaluation. On signals each timer moves toward the opposite delimiter until reading it, when it stays, reverses and signals its successor on that very transition. A fixed product control implements simultaneous relays. Each reversal takes $`j+2`$ received signals. Store the evaluation result and enter the accepting halt only on the first final signal with a positive answer. Choose $D$ effectively large enough that $`(j+2)^D`$ strictly exceeds the evaluation cost for every positive $j$. Thus accepting times are precisely

```math
 \tau(j)=2j+3+(j+2)^D \quad\text{for } W_\chi(j) .
```

Compile that machine once. For $`J\ge1`$ ask through

```math
 N_\chi(J)=2B(\tau(J)+1)^8 .
```

Strict increase and the accepting-side comparison yield a yes answer exactly when some $`1\le j\le J`$ witnesses disagreement. Complement for invariance. The tile table search, evaluation clock, alphabet, port lengths and formula expansion all cost computable setup depending only on the description. Binary arithmetic and writing every unary mark cost $`O_\chi((J+2)^{8D})`$ time, for example by decrementing a binary count from the low end with amortized constant work per mark. The total number of trailing zeroes traversed is bounded by a geometric sum. The reduction uses no bound on the target algorithm's exponent.

## From an arbitrary graph question to the full inspector

Guard the input graph by nonemptiness, irreflexivity, symmetry and absence of four distinct neighbors of any one vertex. Full first-order syntax is available for this guard. In the graph sentence substitute $`x=z`$ for $`F(x)`$ with fresh parameter $z$, renaming bound variables as needed. This defines an order-independent predicate $`T(z)`$. Use the auxiliary order to list $T$ and its complement. Require both nonempty.

For any two ordered definable lists, including tuples with lexicographic order, match equal ranks. First, last and next in each list are first-order definable from its membership and order. The positive least fixed point on pairs of entries starts with the two first entries and closes matched pairs under simultaneous successor. By induction it stops precisely at the end of the shorter list. The construction may use predicates defined by earlier fixed points.

Let $u,v$ be the two lengths. The unmatched entries form one suffix of length $`|u-v|`$, possibly empty. Select its first, third and subsequent odd positions by starting at its first entry and closing under two successor steps. Call this list $Q$. Require that the lexicographic list $`Q\times Q`$ be no longer than the universe. This holds if the list is empty or if its last pair has a match against the universe. The test is order-independent because

```math
 |Q|=\lceil |u-v|/2\rceil=\lceil n/2\rceil-\min(u,v),
 \qquad |Q|^2\le n\ \Longleftrightarrow\ |Q|\le\lfloor\sqrt n\rfloor .
```

Together with nonemptiness this is exactly the required threshold, including odd $n$. Finally conjoin $T$ at the first point of the whole auxiliary order. A qualifying graph gives disagreement by making vertices of opposite signs first. Every other input gives constant false. This direction preserves each size, uses the identical unary horizon at linear copying cost, and complements the full invariance answer. A bound of zero has no positive witness in either comparison. An empty structure has only one order.

## Relation to the small-minority algorithm

The [bounded-degree locality argument](https://github.com/amcnamara/research-complexity/blob/19d696ed377e8dfcbc99e6f085cee1feb6da1e44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree/result.md) retains a fixed neighborhood around each requested start with a small reserve outside the neighborhoods. For the exact-size transfer a sufficient budget at degree three and rank $q$ is $`n\ge2Hk+5`$, where $`H=\sum_{i=0}^{q+1}3^i`$ and $k$ starts of each sign are needed. This eventually holds for every sublinear minority. Here $`k(n)/n\to1/2`$, so the budget fails eventually. The distinction is between a small required number of votes and a small **shortfall from half**. In the present proof a surplus of vertices used only for local support would count against that shortfall.

The [same count](packing.md) extends to other powers. As there, $C$ is the constant in the array side length, $P$ bounds the total walk lengths, $e$ counts adjacent inactive bundles and $f$ counts failing active bundles after completion. For fixed rational $`\alpha=p/q\in[0,1)`$ replace the allowance by $`\lfloor n^\alpha\rfloor`$ and keep the positive lower cutoff. Take an even number $d$ of directions with $`4/d\le1-\alpha`$. Use $`d/2`$ planes and $d$ tags, $`B=dc`$, $`A=d(d/2)C^2`$, and $`L=1+\lceil m^{1/d}\rceil`$. The visit cost remains $`AL^3`$ and the gap is at least $`L^{d-1}`$. Make $B$ large enough that $`4n^\alpha\le n`$ for $`n\ge2B`$. Then $`n\le4Bm`$, $`Be\le n^\alpha`$, $`f\le Pe`$ and

```math
 AL^4 f\le 3^4 AP\,4^\alpha B^{\alpha-1}m^{\alpha+4/d}\lt m
```

by increasing $B$ again with the directions and words fixed. Use the power $d$ in the output size. For the reverse test compare $`q`$-tuples from $Q$ with $`p`$-tuples of the universe, using a singleton list for $`p=0`$. This extension is a hand deduction. It says nothing about a fixed positive fractional shortfall.

## Endpoint and status

Inspection plus ordered evaluation decides bounded-semantics model checking. Conversely evaluate that semantics for a formula and its negation on one empty-relation structure of the bound size and take their disjunction. Building the structure costs polynomial time in the unary horizon for each fixed vocabulary. Thus by [Chen and Flum, Definitions 5–6 and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) existence of the near-half inspector is equivalent to existence of a p-optimal proof system for TAUT. No proof of either existence or failure is obtained.

[Sources, checks and transfer status](evidence.md) separate the original deductions from the borrowed inputs, Lean coverage, finite controls and open independent review.
