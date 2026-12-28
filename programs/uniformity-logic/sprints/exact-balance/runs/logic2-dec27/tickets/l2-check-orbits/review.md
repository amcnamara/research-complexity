# CHECK of the orbit count and fixed-inventory feasibility

**Confirmed for both statements under realization.** I inspected [the parent result](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/result.md) and its supporting evidence at `84c3739a5147a3fcb6eeacae11141b6fa589efd6` with `git show`. All nine SHA-256 digests matched the pin, including the result record.

| Question | Verdict |
| --- | --- |
| How many locally permitted answers survive simultaneous renaming before the probability equations? | $`2^{\Theta(k\log(k+1))}`$ in the worst case. The lower bound holds even at an actual inventory on large accepted schedules. |
| Can one test feasibility at a given inventory while retaining every outcome that could be positive? | Yes, in $`2^{O(k)}\mathrm{poly}(n)`$ bit time. An enumerable list of that size contains the support of every feasible law up to renaming. Deletion closure and extension by zero preserve feasibility in both directions. |

The first count is a cost of displaying the raw list. The second permits extra entries that must eventually be zero. Averaging preserves every orbit meeting a given support and can add named outcomes in those same orbits. It need not reproduce an individual asymmetric probability table. Neither statement implies attainment of the inventory by a single graph or a lower bound for arbitrary decision procedures.

## Scope and exposure

I froze an adverse test and prior exposure before disclosure. I had checked the numerical axis, joint order and inventory-free arguments, including the earlier [coarse orbit count and extension qualification](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/review.md#levels-and-costs). This was substantial exposure. I could not exclude incidental exposure to the present question. I did not recall verifying either the raw lower bound or the finer feasibility bound. My tests targeted disconnected components with interleaved ranks, paths winding across a cut, full observations with no spare query, and extension counts with named stabilizers.

Use [the original order test](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/result.md#exact-test) with the fixed [physical scans](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans), [port geometry](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md), [one-isolate corner modification](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md) and [sign and digit fields](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md). With fixed positive integer $C$ and the specified exponent $`d\ge7`$, put

```math
 j\ge1,\quad s=2j+4+(j+2)^d,\quad n=2cs^2,\quad
 k=\min(n,C(j+1)),\quad R=10c(W+5),\quad B=3\cdot2^R-2 .
```

The input size is unary $n$, with one nonnegative integral vector $h$ of sum $n$ over the fixed finite set of unannotated unlabelled rooted ball types. Constants in the bit costs can depend on the fixed implementation and $C$. The orbit count is asymptotic. The feasibility statement also covers the effective finite exceptions.

Each answer concerns a **set** of at most $k$ centres. It gives all names and induced edges of the closed balls, including boundary edges. One simple subcubic extension realizes the displayed balls simultaneously. The extension may depend on the tuple. Apply the agreed guards and votes at queried centres, with name one the sole isolate and the first half exactly the winners. The total preorder is on **queried checked roots**. First-row roots tie and precede the others. Horizontal steps tie. Vertical steps are immediate strict increases unless entering the first row from a maximum. Include tie preservation, strict preservation on two nonwrapping steps and the inverse tests. Restrict the whole answer, including comparisons. Condition on these same observations for the type totals through $`k-1`$ names, starting with the empty answer.

I used the [prescribed radius](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/graphs.md#a-graph-marginal-question-without-grid-coordinates) and [slot incidence properties](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/returns.md#local-accounting-by-names) as compiler inputs. There is no assumption that every possible named reading belongs to a single ordered square. The realization theorem that extracts a computation from the laws is unnecessary for the two estimates.

## Raw list

**Upper bound.** One ball has at most $B$ vertices. At most $`Bk`$ occurrences can be identified by recording a partition, at a cost of $`O_R(k\log(k+1))`$ bits. Add ball shapes, three name classes and the preorder ranks, then test consistency, capacities and extension. A temporary indexing of the centres fits in this estimate. Every visible class bijection extends arbitrarily to the unused names of that class.

The union of displayed edges suffices for testing extension as balls. Its degree and induced balls must agree because all displayed paths and edges are mandatory. Adding unused names with no edges then works. For a sole isolate in the extension itself, reserve name one, forbid edges at it and check positive degree at visible ordinary vertices. At least two unseen ordinary names can form a separate path. Just one needs an edge to a visible ordinary vertex of degree below three outside **every** strict ball interior. Such an edge is necessary and suffices as a leaf. No missing vote or inventory equation is checked on the extension graph itself.

**Lower bound.** I verified both ways the parent distinguishes raw answers.

* In [the rim construction](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/quotient.md#a-matching-that-survives-the-quotient), the vertical ray from an interior root has a unique shortest prefix at radius $R$. Each connection costs $`2p+1`$ for arm length $p$. Reaching the vertical hub $i$ rows up needs an internal connection and $i$ vertical moves. At a positive height its own root needs another connection. The rim point on the ray therefore has just its predecessor inside the ball, including when it is itself a hub. Matching two such losing vertices preserves the induced balls. The order of the distant roots fixes their indices, so the matching remains observable.
* With [genuine balls but only local comparisons](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/comparisons.md#when-only-the-balls-are-genuine), the second horizontal successor is readable inside the ball by the oriented ports. At alternate columns in a noninitial row those successor arrows recover a directed path. There is no observed one-step pair, so every strict order passes locally. The $`k!`$ orders remain distinct. Adjoining a missing middle root forces two ties. This separates the raw domain from positive support.

My [independent lower bound](rims.md) gets at least $`a!-(a-1)!`$ orbits for $`a=\lfloor k/2\rfloor`$ even with **no queried checked roots**. Three distinct directions at horizontal hubs encode a path and a matching through shared boundary vertices. All centre types and their capacities stay fixed. The [accepting frame](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/controls.md#an-accepting-frame-and-genuine-uncertainty-in-the-rank) supplies arbitrarily large accepted schedules under the specified compiler. Since $`Rk=o(s)`$, the initial disjoint balls fit on a single square. The mergers need only meet the local extension test.

## What positive support forces

For every feasible family I checked the following uses of [the path argument](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/paths.md).

**Conditional counts.** Let $`M,A,u,f`$ be the masses of checked roots, corners, uncovered nonisolates and missed eligible votes. The inventory fixes these as integers. A cell lists $c$ off-tail vertices and $c$ tail vertices less one at a corner. A position and its claimed owner agree in their joint reading by disjointness and simultaneous extension. Summing the incidences in both orders and using the isolate's vote gives

```math
 n=1+2cM-A+u,\qquad n/2=1+cM-A-f,\qquad A+u+2f=1 .
```

The case $`u=1`$ forces $`2c`$ to divide two, impossible. Thus $`M=s^2`$, $`A=1`$ and $`u=f=0`$. Nonnegative terms exclude uncovered positions and missed votes from all positive readings. A checked root can be tested with one eligible tail, so its neighbours are checked and its letter rule holds. Local consequences on small restrictions persist at full level.

For a conditioning with slack, sum over roots and reindex by each move using the joint source and destination readings and the inverse port. The [two sign differences](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#the-two-transports) equate the conditional totals of first-column flags $X$, first-row flags $Y$ and zero signs. Call this common inventory total $w$. In a reading retaining root $a$, with vertical move $V$, use

```math
 {\bf1}_{Vx\preceq a}-{\bf1}_{x\preceq a}
 =Y(Vx)-{\bf1}_{x\sim a}.
```

This holds also when the step wraps from a maximum to a minimum. Sum unweighted and weighted by the invariant $X$. The total mass tied to $a$ is $w$ and its first-column mass is one. A pair of tied roots with the second in the first column has mass $`s^2`$ summing first at a fixed first root and $`w^2`$ summing first at a fixed second root. This counts the diagonal and gives $`w=s`$. These calculations use a retained anchor and two endpoints, with constant spare room for the local tests. All the path conditionings below fit through $`k/2`$ for sufficiently large schedules.

**Short returns.** A positive vertical path returning to a tie in $`t\le k/10`$ nonzero steps advances cyclically through all classes even after adjoining another root. Thus every possible root ties some member of the retained list, giving $`s^2\le ts`$, impossible for $`s\gt k`$. A horizontal circuit of length $`1\le p\le k/1000`$ can be moved vertically one circuit at a time. Commutation forces the next circuit. Retain the current and next lists and the first entry of each previous list. The $`12p+3`$ representatives form one vertical path of length $`12p+2\le k/10`$. The bound $`2p+12p+3+100`$ fits. After dropping an older row, its recorded letters are still valid for checking that pair of consecutive rows because the common row was retained. This reasoning never requires restoring names dropped earlier.

At most one row has $Y$. Hence there is an uncut interval of at least $`6p+1`$ rows. If a slot has $X$, every row has a zero sign by the horizontal sign sum, while a column can have at most one zero on this interval. Otherwise the carry sum telescopes along each whole row, so its digit sum doubles or divides by three on each step. A positive sum cannot repeat under these changes and only $`6p`$ values are possible. Both contradictions hold even for lists with repetitions.

One can sort a short path by adding a corner for each perpendicular swap, checking a forward diamond with inverse joins at the appropriate lower left, then projecting. This works with negative steps since the reverse port is unique. Cancellation leaves a horizontal and a vertical portion. A closed path would have a vertical return to a tie, then a horizontal circuit, unless both net displacements vanished. Conversely zero net displacement forces equal endpoints by sorting. All operations keep endpoints. They concern positive extensions of a single restriction at a time.

## Checking the smaller list

I checked [the parent encoding](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/support.md) and independently recovered the bound by [short walks](walks.md).

1. With $`m=\lfloor k/(10^5 B)\rfloor`$, a connected restriction to $`t\le 2m`$ centres can add its visible vertices and owners using at most $`t+2Bt`$ names. A pair of tree paths and an extra edge use at most $`2Bt+1`$ owner steps, so the short-path test applies. Tree increments recover offsets. The offset and slot determine the vertex. Recording each nontree edge by a displacement and target slot therefore costs constant bits. These coordinates are local to the chosen restriction.
2. For a displayed path of length $`l\le k/1000`$, cyclic rank distance between queried roots is at most $l$ in the **original** order. If larger, each open arc contains $l$ witnesses. Retain them, the endpoints and one observer per edge, then add vertices and owners. This costs at most $`5l+4`$ names. Owner steps change cyclic rank by at most one and cannot span either arc. This argument survives changing other ranks after restriction. In a tree tour, unary signed differences between first visits to queried roots thus cost at most a constant times the tour length plus the number of visits. Sorting small components by the initial rank, with a symbol for no ranked root, allows unary counts for the starting ranks. No permutation of the former component indices has to be recovered.
3. The intersection graph on centres has degree at most $`B^2`$ by simultaneous extension. With $`\Delta=B^2`$ and $`b=\lfloor m/(\Delta+1)\rfloor`$, the deepest remaining subtree of size at least $b$ has size at most $`1+\Delta(b-1)`$. Each large component contributes at most one small remainder. The total number of pieces from large components is at most $`k/b+k/m=O_R(1)`$ at the stated threshold. An intersecting pair needs just one connected code on at most $`2m`$ centres. Its two projections use the unions of **their respective balls**. Retaining other edges just because both endpoints survived would be unsafe.
4. For an alignment of connected observed graphs on $u$ vertices, the image of one start and a permutation of at most three neighbours per vertex give at most $`u6^u`$ trials. Use just the observed graph, name colours and centre labels for each alignment. The original names give some simultaneous choice of the pair alignments. The decoder takes the equivalence closure of the indicated identifications and tests every pair against it. No auxiliary slot or origin has to agree across different pair codes. The bounded number of alignments, each with a linear-bit index, leaves linear total length.

The independent construction records each directed edge once. A bit for each possible signed horizontal return, together with slots and vertical offsets, recovers coincidences without the horizontal circuit exclusion. Separate two-walk records recover the full identifications from occurrence indices. This checks the point most vulnerable to a lack of spare queries at level $k$.

For fixed parameters both enumerations cover the large schedules. For example $`j^{d-1}\gt 2C`$ and $`C(j+1)\ge 10^6 B^3`$ ensure $`s\gt k`$ and the parent's size threshold. Use the raw test for the effectively bounded initial range.

## Fixed-inventory feasibility and bit costs

**Exact linear constraints.** I checked [the quotient equations](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/quotient.md#fixed-inventory-and-orbit-equations) by double counting extensions with a distinguished centre. Fix one inventory throughout. Permute all names simultaneously within the three classes consisting of the isolate, other winners and losers. Write $`p_{[E]}`$ for the mass of one **named** event in an invariant law. Given a centre set $A$ and answer $E$, write $`m_T(E)`$ for the number of queried centres of type $T$. With $F$ ranging over named answers on $`A\cup\{x\}`$ restricting to the full answer $E$, impose

```math
 \begin{aligned}
 p_{[\varnothing]}&=1,\qquad p_{[E]}\ge0,\\[0pt]
 p_{[E]}&=\sum_{F\mid E,x}p_{[F]}\quad (x\notin A),\\[0pt]
 (h_T-m_T(E))p_{[E]}&=\sum_{x\notin A}
     \sum_{\substack{F\mid E,x\\T_x(F)=T}}p_{[F]} .
 \end{aligned}
```

The last two equations apply below $k$. The last one is exactly the conditional total on division by positive mass. At zero mass restriction already forces all children to have zero mass. A count exceeding $`h_T`$ is impossible even at the top level. Delete one of its occurrences. The retained count exhausts or exceeds the allowed total and no further occurrence can have positive mass.

For a separate coefficient check let $`o(E,x)`$ count the orbit of the ordered data consisting of a named answer and a distinguished extra name, and $`o(F)`$ the orbit of the child. Let $d$ count those choices of a centre in the representative child whose deletion gives the indicated parent orbit **with that deleted name distinguished** and whose type is $T$. The multiplicity $m$ of the child orbit and type in the fixed named extension sum satisfies

```math
 o(E,x)\,m=o(F)\,d .
```

Both sides count a named child with a choice of centre to delete. In particular a name already visible in another ball and a completely new name can have different extension sums. [fibres.py](fibres.py) checks this equality, the restriction equations and the inventory totals in a finite coloured example with two different orders and the same counts. Among 570 named events there were 68 event orbits and 134 orbits with a distinguished next centre. Of 1,566 nonzero multiplicities, 206 exceeded one. There were 630 visible and 578 unseen next-name cases, and 1,416 conditional totals. The example tests the orbit accounting only.

**Both directions.** Average any feasible law over simultaneous renamings. Every originally positive event remains positive by the identity summand. Events can only be added within its support orbits. Each reduced equation follows by linearity with $h$ fixed. Conversely assign the probability of an orbit to every one of its named members. Equivariance transports the representative equations to all parent events. Close the generated list under deletion before using it. An omitted parent has no listed child, so filling out the missing entries with zero satisfies every omitted equation. Repeated deletions give all marginal laws. Prior to averaging the deletion alone even preserves the named feasible set by zero extension.

One can also ask for exactly the union of possible positive orbits at this $h$. For each listed variable maximize that coordinate in the same rational polytope. A positive optimum is equivalent to possible positive mass because the averaging preserves positivity. If feasible, averaging one attaining point per positive optimum yields a law positive on the entire possible support. This optional distinction takes only polynomially many additional operations in the explicit reduced system size. Individual asymmetric probabilities cannot generally be recovered from orbit masses.

**Construction cost.** A connected coloured union has a canonical code by minimizing over its starts and local neighbour orders. Include query flags, name classes and consecutive ranks for queried checked roots. Isomorphisms carry the whole set of such traversal codes bijectively to the other set. Equality of codes supplies an isomorphism, and recomputing balls recovers the entire answer. Sort disconnected component codes. This costs $`2^{O_R(k)}\mathrm{poly}(n)`$ per answer. Enumerate all subsets for deletion closure at an additional factor at most $`2^k`$.

For $N$ retained orbit codes, one representative per orbit and all missing names give at most $`1+N(1+n+|\mathcal T|)`$ rows including nonnegativity, where $`\mathcal T`$ is the fixed type set. A specified next centre has $`O_R(n^{B-1})`$ named ball choices. Enumerate each subset and induced edge set once. Its rank may tie a class or occupy a gap in at most $`2k+1`$ ways. Retest and canonicalize. The largest absolute coefficient is at most $`O_R(n^B(2k+1)+n)`$, hence uses $`O_R(\log(n+2))`$ bits. The construction can use dense arrays and linear lookups. Polynomial bit complexity of [rational linear programming, slide 6.52](https://www2.isye.gatech.edu/~nemirovs/OPTITR2024.pdf#page=464) gives cost $`2^{O_R(k)}\mathrm{poly}(N,n)`$ after generating the list. Probabilities are bounded by one, and expanding determinants bounds vertex coordinates by $`O_R(N(\log(N+1)+\log(n+2)))`$ bits each. No small-denominator assumption is needed. With $`N\le 2^{O_R(k)}`$ this gives the claimed bound **at the supplied inventory**.

## Comparison and verification limits

[Bödi, Herr and Joswig, v2, Proposition 13 and Theorem 15](https://arxiv.org/pdf/1012.4941v2#page=5) give feasibility under orbit averaging and reduction to the fixed space. [Grohe, Kersting, Mladenov and Selman, v2, Lemma 7.1](https://arxiv.org/pdf/1307.5697v2#page=17) give a related reduction using equitable partitions. [Raghavendra and Tan, v1, section 3](https://arxiv.org/pdf/1110.1064v1#page=10) impose conditional totals in a hierarchy that also includes vector constraints. These facts leave the cost of generating this restricted support list to be proved.

[Becker and Mosheiff, v1, Lemma 4.20](https://arxiv.org/pdf/1811.00578v1#page=33) sort words when relations hold throughout a box in a given action. [Benjamini and Ellis, v9, Theorem 1](https://arxiv.org/pdf/1409.7587v9#page=3) obtain a lattice covering under a local hypothesis on a whole connected graph. Here the moves are available on retained observations with a query budget. The comparisons do not supply a global action or allow assembling arbitrary positive extensions.

I searched the program, historical, paper and Lean indexes and checked primary statements and samples of references and citations under preprint and published identifiers. The academic graph included the November 10, 2026 CS snapshot with citations from 2020 and abstracts from 2018, July 2026 Crossref and arXiv release 316 through December 25. Local historical and DOI vectors were stale. The [lattice paper](https://doi.org/10.1017/fms.2016.30) and [cardinality paper](https://doi.org/10.1137/1.9781611973099.33) lacked local matches at those publication identifiers. Some records had no indexed references or no resolved citing corpus. Priority and edition coverage remain open.

[The pinned geometry and equation checks](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/local.py) reproduced the 5,040 matching codes and 2,591 test equations. [The pinned reconstruction](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/blocks.py) reproduced 112 trials, 755 intersecting pairs and 1,510 alignments. [Ranks.lean](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/Ranks.lean) checks five finite rank facts. The printed Lean command in the pinned result has stray backticks around parts of the shell variables. I ran the pinned bytes with the corrected invocation below. The [independent walk proof](walks.md) includes four additional Lean declarations. Under Lean 4.19.0 with trust zero and warnings as errors these nine declarations reported only subsets of `propext`, `Classical.choice` and `Quot.sound`. The path and support hypotheses, feasibility reduction and asymptotic bounds remain hand proofs. All Python controls are finite.

```sh
set -eo pipefail
rev=84c3739a5147a3fcb6eeacae11141b6fa589efd6
src=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-orbits
for name in local.py blocks.py; do
  git show "$rev:$src/$name" | cmp - "$src/$name"
  python3 -B "$src/$name"
done
for name in tours.py rims.py fibres.py; do python3 -B "$here/$name"; done
git show "$rev:$src/Ranks.lean" | (
  cd lean
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin
)
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin) < "$here/Walk.lean"
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```
