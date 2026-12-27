# Checking a growing minority at bounded degree

Independent CHECK of `logic-synth-degree` for the [symmetry obligation](../../../../../../OBLIGATIONS.md). The [handback](../../results/logic-check-degree.json) records the frozen test, prior exposure and pin `19d696ed377e8dfcbc99e6f085cee1feb6da1e44`. I read the pinned [claim](https://github.com/amcnamara/research-complexity/blob/19d696ed377e8dfcbc99e6f085cee1feb6da1e44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree/result.md), [comparison](https://github.com/amcnamara/research-complexity/blob/19d696ed377e8dfcbc99e6f085cee1feb6da1e44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree/locality.md) and [size argument](https://github.com/amcnamara/research-complexity/blob/19d696ed377e8dfcbc99e6f085cee1feb6da1e44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree/sizes.md) with `git show` and verified all twelve digests including the parent record.

## Decisions

Fix an integer $`D\ge0`$ and a nonnegative integer function $`f(n)=o(n)`$ computable in deterministic polynomial time on unary input. For a supplied two-variable first-order sentence $`\theta`$, let $`A(n,k)`$ denote existence of **one** labelled simple undirected graph on $n$ vertices of maximum degree at most $D$ giving at least $k$ distinct first points of each sign. The vocabulary is equality, adjacency and the singleton naming the first point. Labels are invisible. No other colors, counting operators or order are available.

| Frozen assertion | Verdict | Reason |
| --- | --- | --- |
| Exact size | **Confirmed** | A finite list of rooted examples and a separate test for small nonisolated parts suffice above a computable size condition. |
| Some positive size through the unary bound | **Confirmed** | Scan the exact answers at their own thresholds. Downward jumps need no prediction. |
| Eventual equality and constancy for the logarithmic and square-root ceilings | **Confirmed** | Both eventually reduce to the same fixed comparison, including at degree one. |

Both queries reject input zero. Each algorithm is a single deterministic computation on the sentence and unary input. The time bound is polynomial per fixed sentence, including construction and writing. No computable choice of degree or supplied rate of convergence is needed.

**Exposure before 13:17:20 UTC on 2026-12-27.** I had reviewed other first-point, half, quarter, logarithmic, sublogarithmic and rational-power results as well as order, clock and counting arguments. I knew the two-name type tests and standard bounded-degree locality ideas. The earlier power evidence explicitly suggested the degree question and pointed out the obstruction to its fixed-diameter parser. I had seen related summaries and search listings. I had not deliberately read this degree proof before freezing. My adverse cases included parity, remote nonneighbors, rare isolates, overlapping copies, late spikes and the possibility that two separately realizable signs cannot coexist on one graph.

## What a single marked point sees

Let $q$ be the quantifier rank. Write $M$ for the number of nonisolated vertices and $I$ for the number of isolates. Set

```math
 B=\sum_{i=0}^{q+1}D^i,\qquad K=B+D+2,\qquad N(k)=2Bk+5 .
```

Here the term of degree zero is one even at $`D=0`$. We have $`D+1\le B`$ and $`3\le K\le 2B+1`$. Every radius-$`q+1`$ ball has at most $B$ points by counting walk endpoints with repetitions.

The key consequence I used is the following. When $`M\ge K`$ in both graphs, matching the induced rooted balls of radius $`q+1`$ and the values $`\min(I,3)`$ suffices to match the answer. Outside the balls the proof can disregard exact positive degrees.

* Remove the marked point from the isolate count if it is isolated. The remaining counts agree up to two. If just one unnamed isolate remains, include its matched copy as an extra center. Otherwise there are none or at least two, so a fresh isolate can always be chosen when required. The extra center uses no nonisolated vertex.
* The marked ball and the closed neighborhood of **one** retained point together contain at most $`B+D+1`$ nonisolated vertices. Thus some nonisolated point remains outside, distinct and nonadjacent. [Reserve.lean](Reserve.lean) proves this using an explicit list of endpoints at successive radii and a list of distinct nonisolated vertices.
* With $i$ quantifiers left, match points by the given correspondence within distance $i$ of the centers. Farther away it suffices to agree on isolation status. Preserve equality and adjacency between the two names. A move from $`i+1`$ to $i$ retains just one point. Equality can be copied. A choice in the smaller ball uses its mate, since a retained point outside the larger ball cannot touch the smaller one. For a neighbor of a retained point inside the larger ball, the correspondence extends through radius $`i+2\le q+1`$. For a retained point outside it, any neighbor of its mate is nonisolated and outside the smaller ball. For a distinct far nonneighbor use the reserve of the appropriate class.

Each move works both ways. The relation weakens when the radius shrinks. Boundary points at positive distance have inward neighbors, and a center's neighbors lie in the ball. This gives the status condition even at the outermost layer. The initial assignment can put both names at the marked center. The pinned [game proof](https://github.com/amcnamara/research-complexity/blob/19d696ed377e8dfcbc99e6f085cee1feb6da1e44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree/TwoNames.lean) covers the move and induction on formula depth under its explicit correspondence and reserve assumptions. In its syntax, swapping arguments before and after binding the right name binds the left. Equality on the diagonal and self-adjacency are constant, and Boolean operations express the remaining connectives and quantifiers.

There is a second useful case. If the nonisolated subgraphs are identical and the isolate totals agree up to three, match all nonisolated vertices as centers. Only isolates can then call for an outside response. This preserves each corresponding answer, including at an isolated root. It does not require $`M\ge K`$.

## Independent test of the size transfer

At $`D=0`$ every permutation is an automorphism, so positive requirements fail. The same holds for a graph consisting only of isolates at any cap. At positive size the requirement zero always succeeds. In the following take $`D,k\ge1`$ and $`n\ge N(k)`$. I checked the transfer by listing possible answers on finite test graphs. This avoids assuming that an arbitrary assignment of local types is realizable.

### The finite list

1. Enumerate all simple graphs $H$ without isolates on fewer than $K$ points, respecting the degree cap. Append three isolates. Record the number $`c(H)`$ of vertices in $H$ answering oppositely to an isolated start.
2. For each $`i\in\{0,1,2,3\}`$ enumerate every connected rooted simple graph with between two and $B$ points, degree at most $D$ and all vertices within radius $`q+1`$ of its root. Adjoin $K$ disjoint edges and $i$ isolates. Let $`P_i`$ be the set of root answers observed over this list. For $`i\gt0`$ let $`z_i`$ be the isolated answer on just those edges and isolates.

All of this is effective. Appending edges puts the examples above the nonisolated cutoff. Every nonisolated root of a large graph contributes a ball in this list. Every listed ball can be copied as its own component. [Ball.lean](Ball.lean) proves preservation of the layers for a disjoint induced copy and shows why no vertex becomes isolated, including a vertex losing edges at the boundary. In particular no new edge is incident to an old center. Copying a leaf onto its old center could violate the degree cap.

### Which entries can be used together?

A positive answer is equivalent to the availability of at least one of these options.

* **Small nonisolated part.** Some $H$ has $`c(H)\ge k`$.
* **Both signs on nonisolated starts.** Some $`P_i`$ contains both signs.
* **Opposite to an isolate.** Some $`i\in\{1,2,3\}`$ has $`(\neg z_i)\in P_i`$. For $`i=3`$ there is no further condition. For $`i\le2`$ require $`k\le i`$, and also $`n\equiv i\pmod2`$ if $`D=1`$.

**Necessity.** If $`M\lt K`$, then $`M\le2B`$ and

```math
 I=n-M\ge 2B(k-1)+5\ge\max(3,k).
```

All isolates have the same answer by symmetry. A witness must therefore have at least $k$ nonisolated points of the other sign. Keeping the whole nonisolated part with three isolates tests exactly that count. For $`M\ge K`$, take $`i=\min(I,3)`$. The one-root comparison gives the corresponding entry for each nonisolated start and the isolated sign if present. If only one sign occurs at nonisolated points, the other needs at least $k$ isolates. At degree one all remaining vertices form a matching, forcing parity when $I$ is fixed.

**Sufficiency.** In the small case append $`n-\lvert H\rvert`$ isolates instead of three. In the second case choose a ball for each sign **at the same isolate count**. Take $k$ separate copies of each ball and add $i$ isolates in total. Their total size is at most $`2Bk+3`$. This case cannot occur at degree one since every nonisolated component is a single edge. In the third case take $k$ copies of one opposite ball. Keep $i$ isolates if $`i\le2`$, otherwise take $`\max(3,k)`$. The total cost is at most $`Bk+\max(3,k)\le 2Bk+3`$.

At degree at least two the remainder is at least two. Fill an even remainder by edges, and an odd one by a three-vertex path and edges. At degree one in the third case use only edges. For $`i=3`$ add one isolate if needed to leave an even remainder. For smaller $i$ the parity test already ensures it. In either large case, with $`I'`$ final isolates,

```math
 n-I'\ge 2Bk+5-\max(3,k)-1\ge\max(K,k).
```

Each designated root still has its original ball and sees the correct capped isolate count. All required votes therefore coexist on **one** graph of size $n$, with arbitrary relabelling. Votes at the other vertices can do no harm.

The list now proves the transfer I need. For $`n\ge N(k)`$ and positive $k$, the answer depends on $`h=\min(k,K)`$ and, only if $`D=1`$ and $`k\le2`$, on the parity of $n$. Indeed $`c(H)\lt K`$ in the first option, the second is independent of $k$, and the last option with a fixed isolate count tests only thresholds up to two. Since $`K\ge3`$, truncation preserves all these tests. At degree zero the same conclusion holds trivially.

## The computation

Reject zero input. At a positive size $n$ compute $`k=f(n)`$. Accept if $`k=0`$ and reject if $`2k\gt n`$. Otherwise evaluate just one instance of $A$.

* If $`n\lt N(k)`$, use $`A(n,k)`$ directly.
* If $`n\ge N(k)`$, take $`m=N(h)`$ with $`h=\min(k,K)`$, adding one to $m$ only if $`D=1`$, $`k\le2`$ and the parities differ. Use $`A(m,h)`$. The threshold here is $h$, even when $`f(m)\ne h`$.

The finite list proves that the substitution is sound in both directions. The algorithm can skip building the list. For the selected size $v$ enumerate the $`2^{\binom{v}{2}}`$ edge tables, checking the degree cap. For each surviving graph evaluate the sentence for every choice of the singleton. Store truth tables per subformula over at most two free names. A quantifier leaves at most one name free and scans at most $v$ choices. Thus $`O(|\theta|v^3)`$ elementary operations suffice per graph for all starts, with polynomial bit overhead for indexing, scanning, recording and comparing the counts.

The representative has size at most $`2BK+6`$. For fixed $`D,\theta,f`$, eventually $`f(n)\le n/(4B)`$, so for all such $`n\ge10`$ one has $`N(f(n))\le n`$. Only finitely many sizes require direct enumeration. Their largest cost is a constant in the bound for this fixed sentence. The machine simply compares sizes at runtime. It needs no list of exceptions, convergence rate or polynomial exponent. Computing the rank, integer bounds, threshold and tests as well as constructing tables and writing the answer are included. The unary threshold program has polynomial cost including output length. This proves the exact assertion even if an exception occurs very late.

For a bound $T$, loop over $`1\le n\le T`$, writing each unary input and running that same procedure with its own threshold. Return the disjunction, which is false on the empty range. Both the total input preparation and the sum of the running times are polynomial in $`T+1`$ per fixed sentence.

### Two stress tests

At degree one, let the sentence say that the chosen vertex is the unique isolate, by requiring $`F(x)\leftrightarrow\neg\exists y\,E(x,y)`$ for every $x$. With $`k=1`$, success occurs precisely at odd sizes from three onward. For $`k=2`$ use the sentence saying the chosen point is isolated and there is exactly one isolated point outside $F$. To test uniqueness, compare two points satisfying that unary condition, rebinding the other name locally inside each isolation test. Exactly two starts pass when there are two isolates, and none otherwise. Success occurs at even sizes from four onward. Thus even the second small threshold can depend on parity.

For the first sentence take any fixed odd $`H\gt N(1)+2`$. Use threshold two except for

```math
 f(H-1)=H,\qquad f(H)=1,\qquad f(H+1)=0.
```

This is a polynomial-time sublinear example. The first success is at $H$. Recomputing the threshold on its representative $`N(1)`$ would give two and reject. At $`H+2`$ the exact answer is no and the inclusive answer is yes. The example separates a late dip, a zero and an impossible threshold without any monotonicity assumption.

### The common bit

For positive $n$, let $`u=\lceil\sqrt n\rceil`$ and $`\ell=\lceil\log_2(n+1)\rceil`$. The former satisfies $`(u-1)^2\lt n\le u^2`$. The latter is the binary digit length of $n$, since it is the least integer with $`2^\ell\gt n`$. Both are computable using integer arithmetic in polynomial time on unary input. Take

```math
 n\ge \max\{(8B+5)^2,2^{K-1}\}.
```

Then $`u\ge8B+5\ge K`$ and $`\ell\ge K`$. Also $`n\le u^2\lt 2^{2u}`$, so $`\ell\le2u`$. Writing $`v=u-1\ge 8B+4`$, we have

```math
 N(2u)=4Bu+5\le (4B+4)v\le v^2\lt n.
```

Consequently both counts reach the cap and both sizes pass the transfer test. Their common exact answer is **$`A(2BK+5,K)`$** throughout this range. The onset is a sufficient bound.

## What was checked

### Independent finite controls

[assignments.py](assignments.py) uses complete assignment matrices. Each entry starts with equality, adjacency and both singleton bits. Refine an entry by the old entry and the sets of entries in its row and column, assigning equal tuples the same number across graphs. A row or column gives precisely the choices for rebinding one name. By induction, agreement after $q$ rounds at the root diagonal implies agreement on sentences through rank $q$. This tests both bindings directly, independently of the parent's implementation.

* At degree one through size 96 there are 2,256 mixed matching types up to isomorphism. The only two orbits are endpoints and isolates. At rank three, for each positive $k$ with $`n\ge N(k)`$ I recorded the set of ordered pairs of orbit signatures achievable with **both** orbit sizes at least $k$. For 378 queries these sets agreed exactly with those at the representatives. There were 368 changes of size and two decreases in count. Comparing $`N(k)`$ with the next size, the sets differed for $`k=1`$ and $`k=2`$ and agreed for $`k=3`$.
* In 175 tests at degree two through rank four and degree three through rank three I compared two roots together before and after disjoint copying and filling. Examples include overlapping balls, paths, stars, cycles, cliques and isolate counts zero, one, two, three and eight. Both designated roots agreed in each comparison, as did the isolated roots when present.
* Negative controls distinguished an unseen remote isolate, and one, two and three isolates from an isolated start. Adding a disjoint edge to a triangle and an isolated root changes the availability of a distinct nonisolated nonneighbor of a triangle vertex. The marked ball alone misses this change. The small nonisolated parts also passed the comparison of three versus 41 isolates, including degree zero.

I reran the pinned [local checks](https://github.com/amcnamara/research-complexity/blob/19d696ed377e8dfcbc99e6f085cee1feb6da1e44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree/local.py) and [size checks](https://github.com/amcnamara/research-complexity/blob/19d696ed377e8dfcbc99e6f085cee1feb6da1e44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree/transfer.py). They included 131,068 graph, flag and depth combinations through five vertices (196 strict reductions), 224 seeded examples (194 strict reductions), seven overlap tests on paths of size 125, adverse cases, nine two-way changes and 81 degree and rank settings. These computations are finite controls. The decisions above rely on the argument for arbitrary graphs.

### Formal coverage and replay

Lean 4.19.0 accepted the two pinned files and the three review files below. The printed dependencies were subsets of `propext`, `Quot.sound` and `Classical.choice`. The pinned [arithmetic](https://github.com/amcnamara/research-complexity/blob/19d696ed377e8dfcbc99e6f085cee1feb6da1e44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree/Sizes.lean) covers padding and a cutoff under compression and monotonicity assumptions. The scan above uses no monotonicity. [Inspector.lean](Inspector.lean) proves correctness of the exact reduction and inclusive scan given the size transfer and zero-count case. It bounds enumerated sizes assuming eventual domination and proves the common answer with the explicit onset under the stated numeric bounds and transfer. The walk bound and disjoint copies have separate proofs above. The assembly of graphs, realization of the comparison hypotheses, finite list equivalence, connection to ordinary syntax and machine cost remain hand arguments. There is no end-to-end formalization.

Run from the repository root.

```sh
set -eo pipefail
root=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
here="$root/logic-check-degree"
pin=19d696ed377e8dfcbc99e6f085cee1feb6da1e44
check_degree_lean() {
  (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 --stdin)
}
for file in TwoNames Sizes
do
  git show "$pin:$root/logic-synth-degree/$file.lean" | check_degree_lean
done
for file in Reserve Ball Inspector
do
  check_degree_lean < "$here/$file.lean"
done
python3 -B "$here/assignments.py"
node graph/github_math.cjs "$here/review.md"
```

## Literature and limits

* In the proof of [Berkholz, Krebs and Verbitsky, Lemma 7.2, v4, pp. 23–24](https://arxiv.org/pdf/1212.2747#page=23), the uncolored normal kernels admit both adjacent and distinct nonadjacent replies. The moving distance boundary and separate isolate counts here handle a distinguished singleton and its surroundings.
* [Dawar and Kopczyński, Theorems 5.1–5.2](https://lmcs.episciences.org/4050/pdf#page=12) record Hanf locality with truncated counts of rooted types and a nondeterministic bound for bounded-degree spectra. The present argument discards most distant types and constructs simultaneous votes deterministically at the required size.
* [Kopczyński and Tan, Theorem 2.1 and Corollary 2.2](https://arxiv.org/pdf/1304.0829#page=4) give effective Presburger descriptions and semilinearity for fixed two-variable sentences with counting. For fixed $k$ one can impose the degree bound there, name $`2k`$ distinct singleton predicates and substitute them separately into copies of the input sentence. Varying $k$ changes that sentence. An additional argument is needed for a bounded family of tests independent of $k$ and for a common constant value.

I compared the program record, shared history, semantic results, primary texts and available references and citing papers across preprint and publication records. The local search covered S2AG computer science v2 of 2026-11-10 with citing records from 2020 and abstracts from 2018, the arXiv 316 snapshot updated 2026-12-25 and July 2026 Crossref links. Stale semantic vectors, sparse references and incomplete edition matching leave priority open.

**Decision for the supervisor.** Treat the three frozen statements as confirmed within the degree cap and vocabulary above. Reopen the transfer if additional predicates can distinguish distant vertices in the same isolation class, or if the unspecified votes must be controlled. I give no verdict on simultaneous use of many flags, exact half, optimal constants, unrestricted graphs or the full order inspector.
