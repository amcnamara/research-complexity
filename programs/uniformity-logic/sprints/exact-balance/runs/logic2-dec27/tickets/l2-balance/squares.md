# Which small shortfalls can occur on the same graph?

BALANCE · [Realization](../../../../../../OBLIGATIONS.md) · candidate hand deduction from the reviewed one-isolate construction

Use the one-isolate sentence of [CLOCK](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) for a fixed blank machine. Write $c$ for its cell parameter and $S$ for the set of positive integers $`(t+1)^2`$ for legal accepting times $t$. Write $`aS`$ for sums of **exactly** $a$ members with repetitions. The input is one positive even size $n$. A witness is one simple undirected graph of maximum degree at most three. Count the $b$ successful singleton markings on these very edges, with no extra colours, orders or counting primitives. Put $`e=n/2-b`$. Complementing the sentence reverses the sign if an excess is desired.

## At multiples of the cell size

For every $`K\ge1`$ at $`n=2cK`$ the following table is exact over **all graphs**.

| Shortfall in votes | Necessary and sufficient condition |
|---|---|
| $`e\lt0`$ | Impossible |
| $e=0$ | $`K\in S`$ |
| $e=1$ | Impossible |
| $`2\le e\le c-2`$ | $`K\in eS\cup(e+1)S`$ |

Consequently for $`2\le D\le c-2`$ the test $`|2b-n|\le2D`$ asks whether $K$ is a sum of one through $D+1$ accepted areas. At tolerance one it still asks for **one** accepted area. The zero case is prior work. The rest uses the structure of this compiler. The exact spectrum by itself would give no information about nearby counts.

## Proof before assuming a valid square

The parser premises are the [altered tail test](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md) and the [one-isolate review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md). We need these premises even on malformed graphs. Here are their precise uses.

Suppose $`0\le D\le c-2`$, $`n\gt 2D+2`$ and $`b\ge n/2-D`$. There must be at least two successes. The common guard therefore passes. Let $`j\ge1`$ be the isolate count. The isolate votes number $`s=[j=1]`$, so some nonisolated start succeeds. Count **all** distinct checked cells, including those with no success. A checked cell parses its own vertices and verifies reciprocal joins to parsed neighbours. A success additionally requires checked neighbours and the local rule.

Two checked cells sharing a position coincide. Indeed the tail leads to its own root first, and an arm at depth $i$ has distance $i$ to its hub versus $2k+1-i$ to the opposite hub for arm length $k$ and $`1\le i\le k`$. The reverse parse and exact neighbourhoods certify those exits. A side leaf adds one to both lengths. Thus the nearest hub, its role from the leaf depths, the inward route to the root and the letter-dependent tail are determined. Only the eligible tails can supply nonisolated successes.

Write $m$ for the number of checked cells, $a$ for how many are corners, $r$ for uncovered **nonisolated vertices**, and $d$ for missing votes among the eligible positions. A noncorner has $2c$ vertices of which $c$ are eligible. A corner has $2c-1$ of which $c-1$ are eligible. Counting disjoint positions in the one graph gives

```math
n=2cm+j+r-a,\qquad b=cm-a-d+s,\qquad 2e=j+r+a+2d-2s. \qquad (1)
```

Since $`j-2s\ge-1`$ and $e$ is integral, $`0\le d\le e\le D`$. In particular no checked cell can lose its whole tail. This is where the bound $`D\lt c-1`$ is used. A surplus is impossible even without the small-shortfall hypothesis by the same count whenever $`b\gt n/2`$ and $n$ is even.

Every checked cell now has a successful start. Every one-step destination is checked, the reverse tips give inverse permutations, and all local tests hold. Exact neighbourhoods leave no edge from this union to the residual graph. That graph has $r$ nonisolated vertices and therefore $`r\ne1`$. The union is an intended graph of the resulting permutation system. Every eligible position sees the prescribed tail and passes the rule, since the guard holds and the tests from the tail stay within the union. Thus $d=0$.

### Why the number of summands is the number of corners

Use the [multiple-cut argument](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md#extraction-and-realization). In each orbit the commuting horizontal and vertical permutations preserve the opposite flag. All horizontal cycles in the orbit have a first-column flag or none do, and likewise for first rows. The sign tests force one zero per cut segment and no zero on an uncut cycle. Having just one family of cuts is impossible. With neither, positive horizontal digit sums double or divide by three from cycle to cycle by cancellation of the carries. They cannot return to their initial value. So both flags occur in every orbit.

From any cell go backwards to the nearest first column, then backwards to the nearest first row, allowing zero steps. The resulting corner and distances are unique. Commutation and preservation of opposite flags ensure the forward rectangle up to the next cuts has these same inverse addresses. This partitions the cells even when physical joins link several rectangles. Each row and column has one zero, so each rectangle is a square. Every row uses a common joint instruction. Blank initialization, the unique head updates, legal boundary moves and the final stop give a legal history in each square. The checks across cuts omit only the comparisons between histories. Hence $`a\ge1`$ and $`m\in aS`$. Conversely copies of the accepted modular squares give a system for any such sum.

### Closing the count

For any even $`n\gt 2D+2`$, the preceding proof gives the following more general characterization of $`0\le e\le D`$.

```math
m\in aS,\quad a,j\ge1,\quad r\in\{0,2,3,\ldots\},\quad
n=2cm+j+r-a,\qquad 2e=j+r+a-2[j=1]. \qquad (2)
```

These conditions suffice. Assemble the indicated squares with shortened corner tails, add $j$ isolates and, when $`r\ge2`$, one path on $r$ vertices. The path has no degree-three hubs and cannot vote. The squares ensure nonadjacent nonisolated vertices for the guard. This converse specifies which counts occur somewhere. A prescribed extra profile must still be checked.

Put $`v=n/2-cm`$. Equation (2) gives $`e+v=j+r-s`$ and $`e-v=a-s`$, whence $`|v|\le e`$. At $`n=2cK`$ this forces $m=K$ and $j+r=a$. There are two possibilities.

* With one isolate, $`e=a-1=r`$. A single leftover vertex cannot be nonisolated. For $e=0$ use one square. For $`e\ge2`$ use $e+1$ squares and the residual path.
* With $`j\ge2`$, $`e=a=j+r\ge2`$. For any sum of $e$ squares take $j=e$ and $r=0$.

This proves every row. In contrast, at $`n=2cK+2`$ for $`K\in S`$, append an edge to a balanced graph. It is one vote short. No balanced graph exists there by (2) at $D=0$. The residue restriction on the one-vote assertion is essential.

## When can a replacement keep its global data?

At $`n=2cK`$ with $`0\lt e\le c-2`$ the answer depends on which statistics are capped.

* With just the isolate count capped at three and the nonisolate total fixed or capped, a replacement exists exactly when $j=1$ and $`K\in S`$. Necessity uses the exact case. For sufficiency the single accepted square with one isolate matches both totals.
* With all unmarked rooted ball counts at radius $`R\ge e`$ capped at any common $`T\ge2`$, **no** replacement exists. If $`j\ge2`$, the isolate coordinate differs. Otherwise $r=e$ and some nonisolated component has at most $e$ vertices. A root there sees a ball of order between two and $e$. A balanced graph has just one isolate and one connected nonisolated component of size $`2cK-1\gt e`$. Every nonisolated root there sees at least $e+1$ vertices at this radius. The missing type cannot be restored even by replacing every edge.
* Without any profile constraint the exact criterion is simply $`K\in S`$. If the machine allows sides one, two and three, area nine admits the short graph from $1+4+4$ with a spare edge and the exact graph from $9$. This is a failed witness with an unrestricted replacement. At area three for these same sides, $1+1+1$ admits the short graph but no graph balances. Both finite mixtures already appear in the [pinned replay](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/checks.md#pointed-graph-replay).

For **any** infinite set of accepted sides, $`K=3w^2`$ for an accepted side $w$ gives unbounded failures with minimum deficit two. Three copies, one isolate and a spare edge suffice. A positive square cannot equal three times a square by descent modulo three. To pass even the perfect-square filter, use a fixed machine accepting just sides not divisible by three, counted in finite control with an optional initial stop. At $`K=(3w)^2`$ for $`3\nmid w`$, use $`w^2+(2w)^2+(2w)^2`$. The single side is rejected. Either failure rules out any universal repair preserving the size and caps.

## A different prescribed size recovers the exact answer

For $`0\le D`$ and $`2D\lt c`$, ask at $`n=2cK+2D`$ with tolerance $D$. The bound on $v$ gives $`|c(m-K)-D|\le D`$, so $m=K$ and $v=D$. Then $`e\le D`$ forces $e=D$, $a=s=1$, $j=1$, $r=2D$. Conversely add a path on $2D$ vertices when $`D\gt0`$. In particular

```math
\exists G\text{ at }2cK+2D:\ |2b-n|\le 2D
\quad\Longleftrightarrow\quad K\in S. \qquad (3)
```

The equivalence uses the very same sentence. The query appends $2D$ unary symbols, or uses linear bit cost for fixed $D$ in binary. Starting from an arbitrary size for exact balance, first reject zero and nonmultiples of $2c$. The translated question supplies no graph. It changes the size, so it is a reduction only. At a fixed aligned size with $`2\le D\le c-2`$ a positive approximate answer gives only a short sum.

A separate way to **keep the query size** is available if every accepted area is $1$ modulo a fixed $`L\gt D`$ and $`K\equiv1\pmod L`$. In the table the number of summands must be $1$ modulo $L$ and at most $D+1$, so is one. Every qualifying graph then already balances. This is a sufficient hypothesis on the source. Stretching each transition to $L$ unit steps with acceptance allowed only at block boundaries supplies sides $Lt+1$ in a changed compiler instance, including the original initial stop convention. The new size map has quadratic unary writing cost in $t+1$ for fixed machine and $L$.

The expression as a sum imposes no algorithm for deciding membership in $S$. With the membership bits through $K$ supplied, the table follows by $D+1$ repeated additions of sets truncated at $K$, at most $`O((D+1)K^2)`$ pairs of indices of $`O(\log(K+2))`$ bits each. The input gives none of those bits. No unrestricted decision bound follows.

## Checks

[Deficit.lean](Deficit.lean) checks the nonnegative deficit, interval and the necessary aligned and shifted cases, conditional on the counts, guard and the clean-system implication in `Ledger`. That implication includes geometry, the all-voting conclusion, absence of a lone leftover and the sum of accepted areas. Parsing, that implication, the converse, the profile test and the cost arguments remain hand proofs. Lean 4.19.0 with zero trust and warnings as errors printed subsets of `propext`, `Quot.sound` and `Classical.choice`.

[recount.py](recount.py) pins the one-isolate reader and generator by digest. With the restricted fixture alphabet at $c=195$, it checked 24,770 individual marks on twelve graphs including a join across cuts, both branches, both signs of size shift and the largest shift below half a cell parameter. Another 5,440 checks regrouped small clean systems independently by size and loss. These finite controls do not check the full compiler. Run from the repository root.

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance
python3 -B "$here/recount.py"
node graph/github_math.cjs "$here/squares.md"
(cd lean && ~/.elan/bin/lean -t0 -DwarningAsError=true -j1 "../$here/Deficit.lean")
```
