# CHECK · What is counted when only the first vertex is visible?

I checked [logic-symmetry-simple](https://github.com/amcnamara/research-complexity/blob/b5914b18711a853d4f231497f9ed9d8000cf1228/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/result.md) for [symmetry](../../../../../../OBLIGATIONS.md) at `b5914b18711a853d4f231497f9ed9d8000cf1228`. All ten evidence files and the result record matched the frozen review pin when read with `git show`.

| Assigned claim | Verdict | Reason |
|---|---|---|
| Compute $`D_\theta`$ effectively in polynomial bit time per fixed sentence | **Confirmed** | Choose two singleton predicates on one edge table. A signed sum over fixed types counts these choices exactly. |
| One fixed $`S_\theta`$ is $`\#\mathrm P_1`$-complete by one unary query and polynomial arithmetic | **Confirmed** | The graphs missed inside an explicit class correspond bijectively to a true second order and a permutation of all labels. |
| For that sentence $`S_\theta(n)=0`$ exactly at $`n=1,2`$ | **Confirmed** | A clique and one isolate give disagreement at every larger size. |

Here $`\#\mathrm P_1`$ counts accepting branches of polynomial-time nondeterministic machines on unary inputs. The carrier is $`[n]`$ for unary $`n\ge1`$. The graph is labelled, symmetric and loopless. Two permutations of **that same graph** supply only their respective first vertices. The sentence has equality, adjacency, a unary first-vertex predicate and two reusable names. It has no other access to the permutations, constants, auxiliary relations, arithmetic or counting quantifiers. Outputs are binary.

**Independence.** I froze the tests before seeing this parent. I had previously reviewed the flagged path, head, gap, clock, logarithmic and rate arguments, indexed history counts, two-variable spectra, three-name successor, two orders with a comparison hidden, and one sensed pair. I had also seen program summaries and knew the general two-variable counting method. In particular I had already checked the two-order history interface used below. The new tests challenged pair multiplicities, conflicting reconstructions, twins, changes of orientation and contamination by other sizes. The [review record](../../results/logic-check-simple.json) preserves the original exposure and test.

## Ordered pairs

Let $b$ be the number of true starts in a fixed graph. There are $`(n-1)!`$ permutations per start. The graph contributes $`2b(n-b)((n-1)!)^2`$ triples and $`[0\lt b\lt n]`$ to support. These identities include both constant outputs.

To sum the triples over all graphs, use two copies of the sentence with separate singleton predicates and require exclusive or. With the two singleton totals imposed, this counts ordered starts, already including both orientations. Multiply by $`((n-1)!)^2`$ once. The two singletons may coincide in the enumeration, in which case exclusive or will fail.

Normalize quantifiers to existentials. Give each vertex its two singleton memberships and a truth bit for each quantified occurrence in each copy, including closed occurrences. The argument of a bit is the other name, possibly unused. In an existential body replace maximal inner quantifiers by the respective bits. At fixed endpoint types the body depends only on equality and the one shared edge bit. At equal endpoints the loop bit is zero. Check the outer Boolean result at every vertex.

For a proposed bit $`b_i`$ let $`d_i`$ say the diagonal witnesses it and $`w_{ie}(x)`$ say that pair $e$ with edge value $x$ witnesses it. Take the latter false off the incident pairs. Write $`W_i=d_i\lor\exists e\,w_{ie}(g_e)`$. A false bit forbids all witnesses. For a true bit sum the unmarked choice of weight one and the marked choice of weight $`-1`$ forbidding all witnesses. At fixed edge table $g$ the true-bit factor is $`1-[\neg W_i]`$. Thus the total for that table is

```math
\prod_i [b_i\leftrightarrow W_i].
```

This is one for exactly the semantic table by induction from innermost occurrences, even when there are many witnesses. A closed occurrence is forced to agree across vertices. In the other summation order, at fixed marks the diagonal factors are local. Each unordered pair contributes the number of its two settings allowed by **both** endpoints. [Signed.lean](Signed.lean) proves the equality of these two finite sums for arbitrary such witness functions.

Each decorated type records the singleton memberships, bits and marks of one vertex. Let $T$ be the number of such types and $`k_i`$ the population of type $i$. There are at most $`(n+1)^T`$ population vectors. Filter singleton totals, multiply by the multinomial for labels, the signed local factors and the pair counts raised to $`k_i k_j`$ across types or $`\binom{k_i}{2}`$ within. An empty product contributes one. The expanded absolute sum before the tail factor is at most $`T^n 2^{\binom n2}`$. Factorials add $`O(n\log(n+1))`$ bits. Exact arithmetic therefore needs only $`O_\theta(n^2)`$ bits per integer. Constructing the types and their tables from the sentence gives one effective algorithm.

### Independent moment check

For the test that a start has a neighbor and a distinct nonneighbor, let $a$ count graphs passing at one prescribed vertex and $c$ those passing at two prescribed distinct vertices. For $`n\ge2`$,

```math
\begin{aligned}
a&=(2^{n-1}-2)2^{\binom{n-1}{2}},\\[0pt]
c&=2(2^{n-2}-1)^2 2^{\binom{n-2}{2}},\\[0pt]
D(n)&=2n(n-1)(a-c)((n-1)!)^2.
\end{aligned}
```

Fixing the shared edge leaves each endpoint needing an opposite bit elsewhere. This explains the square and the single factor two in $c$. [moments.py](moments.py) compared with literal ordered permutation pairs on all 1,099 labelled graphs through size five. It also checked membership of the start in a triangle and the hard sentence at these small sizes, plus a rigid graph, a disconnected example and a star at six. At five the hard sentence gives 205 graphs and 944,640 triples.

## Graphs counted once

For membership in $`\#\mathrm P_1`$, guess the $`\binom n2`$ bits once in fixed order. Evaluate at all $n$ starts deterministically and accept iff both truth values occur. Each subformula needs at most two free-name indices. Guessing a pair of starts here would introduce exactly the unwanted multiplicity.

Consider the [guard](https://github.com/amcnamara/research-complexity/blob/b5914b18711a853d4f231497f9ed9d8000cf1228/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/layout.md) requiring one isolate and a nonempty nonisolated part. Isolation is a unary test and uniqueness compares two arguments, each locally tested for isolation. The guarded graph count is $`U(1)=0`$ and, for $`n\ge2`$,

```math
U(n)=n\sum_{k=0}^{n-1}(-1)^k\binom{n-1}{k}2^{\binom{n-1-k}{2}}.
```

Choose the isolate and exclude any further isolates. Return false outside the guard and at the isolate. At every other start return true exactly on a defect. The isolate guarantees a false answer, so $`U-S_\theta`$ counts precisely the guarded graphs passing **every** eligible start. No malformed graph can hide a defect behind an all-true output. A missing or repeated isolate is outside both counts.

### Can different starts choose different labels?

Suppose a layout passes somewhere. The checked singleton positions, partition and complete edge restrictions then give a realization of the prescribed graph. Use the pure source sentence $`\varphi`$ with two orders and their immediate successors. Let $r$ be its number of quantified occurrences after existential normalization, one stored bit per occurrence at each row. Put $`L=6+r`$. From a vertex $c$ issue paths of lengths $`3,\ldots,L+1`$. Only first steps of paths shorter than $L$ can have data attachments. All data lie at distance two from $c$. The two longest paths form a path with coordinates from $0$ to $`2L+1`$, with $c$ at $L$. Every vertex off this path in the nonisolated component attaches through $c$, at distance at most $`L-1`$ from it. This remains true with arbitrary optional data edges.

Project a vertex $p$ to coordinate $`j_p`$ on that path, taking $L$ off the path, and let $`h_p`$ be its distance from the projection. Then

```math
d(p,x)\le h_p+h_x+\lvert j_p-j_x\rvert.
```

This is a route via the path. Equality holds if either coordinate differs from $L$, since the long arms have no other entrances. Only the two tips are at distance $`2L+1`$ from each other. The two middle vertices have the same eccentricity, but just $c$ branches.

The pointed test needs no degree comparison. If $`j_p\le L`$, the unique farthest vertex is the tip at $`2L+1`$. Otherwise it is the tip at zero. Both choices are in range. From the former, layer $`L+1`$ consists only of $c$. From the latter, layer $`L+1`$ contains the next path step past $c$ and a shorter branch step, while layer $L$ is exactly $`\{c\}`$. [Center.lean](Center.lean) proves the farthest and recovery assertions under these geometric bounds. The derivation of the bounds from the graph and the identification of the remaining roles are by hand.

Starting with a singleton unary formula, a ball grows by adjoining neighbors of the previous ball. This uses only the other name locally. Layer differences, singleton checks and the last nonempty layer within the fixed radius therefore use two names. At each depth $`d\ge3`$ up to $`L+1`$ just the path ending there has no next layer neighbor. Follow its unique inward edges to recover the first step $`w_d`$. Even at depth two the path positions have no data neighbors. Attachments to $`w_3,w_4,w_5`$ give three distinct nonempty sets $`A,B,C`$. Edges from $A$ to $`w_6,\ldots,w_{L-1}`$ give the bits. Apart from prescribed edges and these bits, only the two incidence blocks from $A$ to $B$ and $C$ remain free. Thus the same partition and bits are read from every eligible start. Disconnected nonisolated parts fail the radius check.

### Orders, witnesses and labels

For $`Y\in\{B,C\}`$, let $`N(x)`$ be the neighbors of a row $`x\in A`$ within $Y$. With $F$ marking the start, $`P(y)=\exists x\,(F(x)\land E(x,y))`$ reads its neighborhood. At a row start the [comparisons](https://github.com/amcnamara/research-complexity/blob/b5914b18711a853d4f231497f9ed9d8000cf1228/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/incidence.md) to $P$ enforce inclusion in one direction or the other and equality only for that starting row. At a column start, difference from each other column must be witnessed by a row. With all starts checked, rows form a strict chain and columns are distinct. Require nonempty incidence on both sides.

Sort the rows by inclusion. Each column occurs in a nonempty final interval and each row introduces at least one new column, including the first. Two introductions at one row would be identical columns. Hence there is one per row and each side has the same size $m$. In each block, row $i$ sees exactly columns $1$ through $i$ in introduction order. Increasing row degree and decreasing column degree **within that block** recover both lists. In particular reversal changes the incidences when it changes a list. Reversing both and transposing would exchange roles already distinguished by the paths.

At a row start, later rows strictly contain its neighborhood. Their least member has its neighborhood contained in the intersection of all later neighborhoods. Dually the last earlier row contains the union of all earlier neighborhoods. The candidate must belong to the corresponding side, so an empty side gives no answer. In each test the inner condition on a column can rebind the row name, comparing all rows to this one column. Tests against $P$ can shadow the column name in their own scope. No third name or supplied successor occurs.

For the [translation](https://github.com/amcnamara/research-complexity/blob/b5914b18711a853d4f231497f9ed9d8000cf1228/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/transfer.md), read a quantified occurrence $`\exists v\,\psi`$ at the starting row, with the other name fixed there. Require its bit to equal the disjunction of the translated body over candidates for $v$ in $A$. A maximal inner quantified occurrence uses its bit at the candidate when its free name is $v$, and at the start otherwise. This convention repeats closed values. Coincidence of different names tests $F$ on the candidate. Strict and immediate comparisons use the two lists in the indicated direction and fail on equal arguments. The equations are imposed separately for **every occurrence**, even in a Boolean branch irrelevant to the answer. Induction over nesting at all rows forces every bit. In particular different existential witnesses cannot create extra tables. At each row require the outer Boolean value of the source sentence to be true.

List the labels of the isolate, $c$, path positions by length and depth, rows in first order and each column list by its own introduction ranks. This sequence of all labels and the second order on row indices recover the graph for the pure source, since the bits are forced. Conversely each such sequence with a true second order constructs a passing graph. Coincident orders leave the two column sets distinguished. There is no choice of a start, automorphism or ordering of equal cuts left to count. With $`A_\varphi(m)`$ the number of true second orders at natural first order for this source,

```math
s_r=2+\sum_{d=3}^{7+r}d,\qquad
U(n)-S_\theta(n)=
\begin{cases}
n!\,A_\varphi(m)& n=s_r+3m,\ m\ge1,\\[0pt]
0&\text{otherwise}.
\end{cases}
```

### Trying to change the decomposition

[damage.py](damage.py) uses the pinned two-bit example in which the last row in order one must be first in order two. It decodes **without a start** using the unique diameter, the branching midpoint, geodesics to leaves, ranks by degree and an exact edge comparison after reconstruction. This is an independent check of the inverse, with the pinned pointed code as comparator.

| Rows | Rankings on fixed sets | Passing graphs | Per good second order |
|---|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 2 | 16 | 8 | 8 |
| 3 | 1,296 | 432 | 216 |

The enumeration includes reversed and coincident orders. With $m$ rows the fixed sets leave $`(m!)^3`$ choices per good second order. Choosing the outside labels and three unordered sets restores $`n!/(m!)^3`$. On the 53-vertex fixture, none of the 63 nonempty changes to the six bits passed. Of 5,671 deletions, twin insertions and replacements, 918 left the guard and 4,753 exposed a defect. Even preserving size by replacing a different vertex cannot hide twins. Their exchange would be a nonidentity automorphism. Of 32 ways to move a subset of shorter branches to the other midpoint, only keeping all or moving all passed. The two graphs had different edge tables and different recovered centers.

## One fixed sentence and one query

I rechecked the [clock](https://github.com/amcnamara/research-complexity/blob/b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-support/clock.md) and [fixed-description step](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/pairs.md#producing-one-fixed-description) against the [previously checked history bijection](https://github.com/amcnamara/research-complexity/blob/04bc5a11bd82c246c0b99aba36e031b081b86152/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-orders/review.md#where-uniqueness-enters-the-machine-simulation). Only the count with first order fixed is used.

For each tally machine choose one positive exponent $e$ so that $`(j+2)^e`$ bounds every branch at every length $`j\ge1`$. Index the explicit machine table and $e$ together by $i$, using a binary code parsable in polynomial time. Use

```math
u=2^i\big(2(j+2)^e+1\big).
```

The exponent of two in $u$ gives $i$. The odd part has at most one positive input length by strict increase. A fixed interpreter can try lengths through $u$, capping powers at $`u+1`$ by repeated squaring and rejecting bad codes. It simulates at most $u$ steps with explicit tapes and a fixed polynomial overhead. Check halts before further guesses and at the limit. One fixed-width code per transition index, rejecting invalid choices, preserves even duplicate instructions. Thus the interpreter is fixed before the choice of function. If the source convention includes length zero, shift the source length up by one with deterministic preprocessing.

A blank machine writes the two delimiters and $u$ marks in parallel on its data and timer tapes. The return and one tick at the left delimiter give $`2u+3`$ setup steps. One finite guess produces each positive $u$. A timer crosses $`u+1`$ edges and emits on the next signal, with a simultaneous cascade. A fixed number $d$ of timers dominates the interpreter clock. Store early success deterministically and accept only on the first final signal. The relevant sizes are

```math
t=2u+3+(u+2)^d,\qquad
m=2K(t+1)(2t+1),\qquad
n=s_r+3m.
```

All three maps are strictly increasing. The [trace](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md) uses two copies of each cell, including row ends and transition indices. The two boundary markers force width $`2t+1`$ and $`t+1`$ rows. The [fixed blocks](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/blocks.md) of length $K$ prescribe every within-side comparison, then alternate the two lists. Even repeated symbols give one second order per accepting history. Neither another guessed length nor a different rectangle contributes at the selected size.

The interpreter, $d$, $K$, source sentence, $r$ and target sentence are fixed. Only the initial map to $u$ depends on the function. Querying once in unary and computing

```math
f(j)=\frac{U(n)-S_\theta(n)}{n!}
```

costs polynomial time per source function. The $n$ terms for $U$ need $`O(n^2)`$ bits even in absolute sum. Subtraction and exact division stay polynomial. A zero source count gives full guarded support. The guard is empty at sizes one and two. For each $`n\ge3`$, choose one isolate and put a clique on all other vertices. This passes the guard and fails the layout at each clique vertex, so $`S_\theta(n)\ge n`$. The zero set and hardness therefore coexist.

## Coverage and limits

[Malhotra and Serafini, AAAI 2022, Theorem 2](https://cdn.aaai.org/ojs/20525/20525-13-24538-1-2-20220628.pdf#page=5) give signed inclusion-exclusion for two-variable model counts in Scott normal form. Here the pair calculation keeps a shared edge bit and two singleton totals. That calculation weights each graph by its ordered witnesses. [Bednarczyk, Kojelis and Szymański, Observation 4.2](https://arxiv.org/pdf/2610.20937v1#page=9) test invariance by adjacent exchanges. Existence of an exchange does not give a labelled support count.

[Kopczyński and Tan, Theorem 1.1](https://arxiv.org/pdf/1706.08691v5#page=2) transfer spectra to graphs with at least three source variables. Their spectrum identity alone gives no labelled multiplicities. [Kuang et al., Theorem 3.5](https://arxiv.org/pdf/2508.11515v1#page=13) concern weighted counting with two orders. [Kuželka, Theorem 1(ii)](https://arxiv.org/pdf/2609.32959v1#page=2) supplies a universal unary count even under a tighter clock. The graph proof still needs a unique realization per source order and label assignment, and an exact-time selection.

I compared the shared program and historical records, semantic and title results, primary statements, and sampled references and citing papers under preprint and available published identifiers. The local sources were S2AG CS v2 dated 10 November 2026 with citing years from 2020, arXiv 316 updated through 25 December 2026 and July 2026 Crossref links. Some citation lists were empty, historical and DOI vectors were stale and broad abstract searches hit the temporary storage limit. I used targeted title, identifier and external searches. Priority remains open.

### Replay

Run at the published review revision with the pinned parent files. `Signed.lean` uses Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` from the local dependency cache.

```sh
set -e
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
p=$d/logic-symmetry-simple
t=$d/logic-check-simple
git diff --exit-code b5914b18711a853d4f231497f9ed9d8000cf1228 -- "$p" "$d/../results/logic-symmetry-simple.json"
for file in accounting incidence layout transfer
do
  python3 -B "$p/$file.py"
done
python3 -B "$t/moments.py"
python3 -B "$t/damage.py"
(
  cd lean
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../$p/Incidence.lean"
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../$t/Center.lean"
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../$t/Signed.lean"
)
node graph/github_math.cjs "$p"/*.md "$t/review.md"
```

The pinned parent controls also passed, including 74,954 matrices and 4,096 free assignments in its two-row example. Its Lean file handles the cuts and extremum rewrites. Here Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound` for `Start.forced`, `Start.layers`, `Start.recover`, `Signed.cancel` and `Signed.count`. The formula translation, metric hypotheses, label correspondence, clock composition and complexity estimates remain hand proofs. The Python checks are finite.

This verdict is confined to the two exact counts and the zero set in the assignment. It supplies no lower bound on deciding invariance. Recheck the reconstruction if the graph vocabulary, visible permutation information or label convention changes.
