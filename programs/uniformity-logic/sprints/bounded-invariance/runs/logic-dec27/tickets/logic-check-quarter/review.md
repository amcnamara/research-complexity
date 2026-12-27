# CHECK · A quarter of independent traversal pairs

I checked [logic-symmetry-quarter](https://github.com/amcnamara/research-complexity/blob/250059d3371f9b1e327aae5c62c19cde4bdd7d14/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-quarter/result.md) under [symmetry and endpoint](../../../../../../OBLIGATIONS.md) at `250059d3371f9b1e327aae5c62c19cde4bdd7d14`. All ten evidence files and the result record matched the full pin via `git show`.

| Assigned statement | Verdict | Decisive check |
|---|---|---|
| From ordered least fixed-point disagreement to graph qualification | **Confirmed** | Precisely the stated positive image sizes. The probability inequality forces both graph bounds to be tight. |
| From arbitrary graph sentences in the stated fragment to disagreement | **Confirmed** | Preserves each positive size. Compare two lists on one graph and vary only the first point. |
| Uniform inspection through unary bounds | **Confirmed** | Descriptions are fixed first. Strict growth preserves every positive inclusive bound, and both answers at zero are false. |

**Exposure and test.** I froze the [test and prior exposure](../../results/logic-check-quarter.json) at 12:19:23 UTC on 27 December 2026 before opening the parent for this assignment. I had substantial exposure, including my [exact-half check](https://github.com/amcnamara/research-complexity/blob/651ce79259ccf27811277e491d95b28a2e394075/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-balance/review.md), the two-order trace and earlier graph and clock reviews. I had seen descriptions and some arithmetic of the broader threshold work around balance. I had not deliberately opened a proof of this quarter statement for this assignment before freezing. I tried to exploit rounding at both sides of a midpoint, lost votes, changes in the number of vertices and overlapping witnesses. My test below permits even a one-vote error.

## An integer test for the two ways a graph could fail

Fix one labelled simple undirected graph of size $`n\ge1`$. A sentence $`\theta`$ has equality, adjacency, two reusable names and only the first-point singleton $F$ from the permutation. Each point begins $`(n-1)!`$ permutations. If $b$ points give truth, independent draws have opposite outcomes with probability $`2b(n-b)/n^2`$. Both directions count and the denominator includes coincident starts. The integer margin for the weak quarter test is

```math
 \Delta=8b(n-b)-n^2=8b^2-(n-4b)^2.
```

The test is unchanged by replacing $b$ by $`n-b`$. For the forward sentence the following two bounds suffice, with positive integer $`X,Y`$ and $`w=n-4b`$.

```math
 0\le b\le p=4XY,\qquad w\ge a=4(X^2+2Y^2)-1.
```

In particular $`n\gt4b`$. Set $`d=2Y^2-X^2`$. Independently of the [parent's numerical derivation](https://github.com/amcnamara/research-complexity/blob/250059d3371f9b1e327aae5c62c19cde4bdd7d14/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-quarter/arithmetic.md#exact-numerical-test), expand the margin at the corner $`(p,a)`$ and subtract both losses.

```math
\begin{aligned}
 I&=8p^2-a^2=16X^2-(4d-1)^2=32Y^2-(4d+1)^2,\\[0pt]
 \Delta&=I-8(p-b)(p+b)-(w-a)(w+a).
\end{aligned}
```

* If $`b\lt p`$, the first loss is at least $`8(2p-1)`$. The two forms of $I$ give $`I\le32XY=8p`$ by splitting at $`X=Y`$. Since $`p\ge4`$, the loss is too large even with $`w=a`$.
* If $`w\ge a+1`$, even $`b=p`$ gives at most $`8p^2-(a+1)^2=-16d^2\lt0`$. The last inequality uses irrationality of $`\sqrt2`$ and positivity of $Y$.
* At the corner, $`I\ge0`$ means $`|4d-1|\le4X`$. Integrality gives $`X^2-X\lt2Y^2\le X^2+X`$. Squaring the positive half-integer endpoints gives exactly $`|X-\sqrt2Y|\lt1/2`$. There is no tie.

Thus only the nearest $X$ with **both** bounds tight can pass. This argument in [Margin.lean](Margin.lean) assumes no divisibility of $b$. It handles a smaller number of true starts even if four vertices disappear for each lost vote.

## Why arbitrary graphs satisfy the bounds

I used the [pinned layout](https://github.com/amcnamara/research-complexity/blob/250059d3371f9b1e327aae5c62c19cde4bdd7d14/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-quarter/layout.md) at quarter only. Let $M$ be its positive shift. A star has one root at index zero and one partner at each other index. The three families and their numbers of vertices and true starts per certified star are as follows.

| Family | Vertices | True starts | Purpose |
|---|---:|---:|---|
| $X$ | $24M$ | $4M$ | Auxiliary order |
| $Y$ | $32M$ | $4M$ | Two orders and source truth |
| $Z$ | $16$ | $4$ | Cross pairs |

**One common reading.** There are $`R=56M+28`$ roles, including four square roles for the first family and eight for the second. For $r$ source bits including any truth bits, take the least $k$ with $`2^k-1\ge R`$, and put $`g=k+r`$. The center and arms of lengths $`3,\ldots,g+2,f,L,L+1`$ use

```math
 1+g(g+5)/2+f+2L+1=s=28M^2-1.
```

Exactly one choice of $`f\in\{g+3,g+4\}`$ gives integral $L$. Search for the first $M$ with $`L\gt g+4`$ and $`4M^2\le s`$. Quadratic growth of $s$ dominates the squared logarithmic role-code length for fixed $r$, so the search terminates before the horizon is given.

A passing parse enforces all listed and forbidden edge blocks, nonempty first and second root roles, and a nonzero binary role code by edges to the first steps of the first $k$ arms. Bit edges to the next $r$ markers are allowed only on second-family rows. Thus all data have depth two, including vertices with multiple marker edges. The last three arms have no data attachments. The two guide tips give the same [center recovery](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/stars.md#one-partition-on-the-whole-graph) from every start. Outside the guides the longest tip uniquely wins by distance via the center. On the longest arm at depth $`i\ge1`$ the other tip wins since $`i+L\gt L+1-i`$. From the shorter guide the longest tip wins. The full graph lies in radius $`2L+1`$. The longest tip sees the center alone at distance $`L+1`$. The shorter tip sees multiple points there and the center alone at distance $L$. At each prescribed depth at least three, the tip alone has no outward neighbor. Unique inward steps recover the arms. Consequently a single passing parse fixes all slots, roles and bits for every start. If none passes, $`b=0`$ and the graph fails.

**Local ownership.** Use the actual $F$ for the layout throughout. Balls are fixed iterations of unary neighbor tests, layers are differences and the last layer is a finite case split. A designated singleton $S$ gives a unary neighbor test $`\exists v\,(S(v)\land E(v,u))`$. Require singletonhood by existence and equality of any two members. Local quantifiers inside unary tests can rebind the other name. In particular each role or singleton test has only one free name, even inside the two-endpoint edge checks.

At a root start use that root, and at a partner start require a unique root neighbor in its family. A certified root has a unique neighbor of every partner index, each seeing only that root among roots of the family. The resulting stars are disjoint. Every designated slot of a certified star therefore reads back its own root. The additional tests use just that designation and the common layout, so certification is independent of which slot supplied it. Accept the initial segment of indices of the length in the table. [Slots.lean](Slots.lean) proves the exact voter count, the lower bound on vertices and coverage at equality from these local ownership conditions with arbitrary additional root tests.

**Two product tests.** Write $`x,y,z`$ for the actual certified root counts. No validity of the intended computation or other roots is assumed yet.

1. In each square role a certified root checks its own endpoints at slots zero and one. On each side every product vertex incident to this endpoint must have no other neighbor of the same role. Every opposite endpoint must share a product vertex with the designated endpoint. These are a universal ownership test and a universal-existential test using the unary neighborhood of the designation. For ordered certified roots $`u,v`$, coverage from slot zero of $u$ supplies a witness against slot one of $v$. The ownership clauses at **both** roots identify the pair uniquely from that witness. Diagonal pairs also use distinct roles. Thus each of the four and eight roles costs at least $`x^2`$ and $`y^2`$ vertices respectively.
2. A certified cross root sees exactly one certified root in each family. No other cross root can meet both. To test this, quantify a rival and test membership in each of the two designated neighborhoods separately. Certification of the two singleton endpoints is a finite substitution since their tests never invoke cross certification. This gives $`z\le xy`$ even with other malformed cross roots.

All square vertices give false. Among structural slots a fixed disjunction accepts the first $`4M^2`$ in center, length and depth order. Reserve the structural positions, certified stars and one witness per required pair in each square role. Let $`e\ge0`$ count all unreserved vertices. For $`X=x+M,Y=y+M`$ the actual counts give

```math
\begin{aligned}
 n&=28M^2-1+24Mx+32My+16z+4x^2+8y^2+e,\\[0pt]
 b&=4M^2+4M(x+y)+4z,\\[0pt]
 p-b&=4(xy-z),\qquad w-a=e.
\end{aligned}
```

This proves the two bounds even after failed tests change the populations. Qualification forces $`e=0`$ and $`z=xy`$. Every root and partner is now covered, each product has its full set of distinct witnesses, and $`x,y\ge1`$ by the parse. In particular a failed row cannot hide in an untested part of a qualifying graph.

## Exact forward sizes

**Recovering the order source.** At full coverage each star in the first two families designates a row at index two and its own column at index three. The second family has a second column at index four. Compare every other row's incident column set to the designated row's by strict inclusion in either direction in each block. This is a chain with no ties. Require the designated column to meet exactly its row and all later rows. Each column is paired to its own row, hence these are precisely the rank cuts of a linear order. The two orders on the second family may agree.

The [relative successor test](https://github.com/amcnamara/research-complexity/blob/b5914b18711a853d4f231497f9ed9d8000cf1228/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/incidence.md#relative-successor-with-just-two-names) selects a later candidate whose columns occur at every later row. Its universal test inside the column quantifier can rebind the candidate name because it only needs that column and the designation. For predecessor use an earlier candidate containing every column met by any earlier row. Both guards exclude an empty side. For the [truth equations](https://github.com/amcnamara/research-complexity/blob/b5914b18711a853d4f231497f9ed9d8000cf1228/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/transfer.md#the-two-names-in-an-equation), each existential occurrence has at most one remaining free name. Read its bit at the designated row and check it by ranging over candidate rows for the bound name. Read inner bits at the corresponding argument, replicate closed bits, and use the actual diagonal values for repetitions. Induction over occurrences simultaneously on all rows forces the true bits and the required outer sentence. None of these substitutions replaces the actual singleton in the layout formulas.

Conversely, any source model on $`y\ge1`$ rows determines the needed cuts and bits. Choose the nearest integer $X$ to $`\sqrt2Y`$ for $`Y=y+M`$. It satisfies $`Y\le X\le2Y`$, so $`x=X-M\ge1`$. Order the auxiliary stars arbitrarily. Install one private star per required root, one cross star per pair, one square point per ordered pair in each square role and all structural positions. On arbitrary labels this graph satisfies the local tests and the tight bounds. Therefore, in both directions, the graph size is precisely

```math
 n=4(X^2+4XY+2Y^2)-1.
```

**Computing the source size.** For $`\chi`$ on positive size $j$, guess a single input table for each relation and two permutations on that carrier. Validate the permutations and test exclusive or of the two ordered evaluations on the unchanged tables. Table work is polynomial per fixed signature. Each positive fixed point of arity $a$ needs at most $`j^a`$ strict increases and a stability test. Charge tuple enumeration and each nested body evaluation by structural recursion. This yields an effective polynomial for the evaluator.

The [parallel timer](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) guesses a positive tally, writing two delimiters and $j$ marks, then returning over the marks and staying one step at the left delimiter. This takes $`2j+3`$ simultaneous steps. Each timer travels $`j+1`$ cells and uses one incoming signal to turn, stay and propagate a signal on the same step. Choose $`D\ge1`$ effectively so $`(j+2)^D`$ exceeds all setup and evaluator costs on all positive inputs. For a bound $`C(j+2)^k`$ it suffices to add a positive $h$ to $k$ with $`3^h\gt C`$. Store early success and halt at the first final signal. Infinite guessing never accepts. The only accepting times are $`t=2j+3+(j+2)^D`$ for the disagreement sizes $j$.

I checked the [paired scan](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#a-regular-check-before-imposing-equality) with [direct transition letters](https://github.com/amcnamara/research-complexity/blob/b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-support/clock.md#history-count-on-two-orders). Order one reads a front top row, then groups interleaving new front and old rear cells, then a rear bottom row. Unary transition letters enforce initial and final states and compatibility on successive events. A finite scan checks aligned row ends, one common tag per row, blank initialization, machine reads and writes, copying, shifted heads and final acceptance. A window of three columns suffices for unit moves with end checks. Order two preserves comparisons on each side, alternates from front to rear and ends rear. On each front-to-rear step the complete cells agree, including boundary flags and tags, omitting side and scan state.

This interleaving matches the projected lists by rank, forcing each old row to be the preceding front row even when symbols repeat. Markers traveling outwards from one origin must first arrive at their respective borders on the bottom row. With $t$ groups the origin therefore has distance $t$ to each end, forcing width $`2t+1`$. Conversely every accepting history fits the rectangle by the unit move restriction. There are two events per cell and one source point per event, with bits stored through the fixed markers. Thus $`y=2(t+1)(2t+1)`$ exactly, with no letter block, input index or minimum-size exception. This proves the claimed image and excludes other sizes.

## Reverse translation and cost

Given any allowed $`\theta`$, guard a single binary input for symmetry, irreflexivity and at least two vertices. A singleton graph never qualifies. Interpret each $`F(u)`$ by $`u=z`$ for a fresh $z$, avoiding capture. This yields an order-independent unary test $`T(z)`$ in the larger logic.

Under the auxiliary order, list all ordered vertex pairs including the diagonal. Separately list all five-tuples whose first point passes $T$, second fails $T$, and last three coordinates each range independently over the first two vertices. Repetitions are allowed. Both lists have first-order lexicographic comparison and definable restricted first, last and next tuples by excluding earlier, later or intermediate eligible tuples. Their sizes are $`u=n^2`$ and $`v=8b(n-b)`$.

A positive least fixed point of arity seven starts at the first pair of tuples and advances by one successor in each list. At zero-based ranks it generates precisely $`(i,i)`$ for $`0\le i\lt\min(u,v)`$ by induction on the generation steps. Require the last left tuple to have **some** matching right tuple. This tests $`0\lt u\le v`$, including rejection when the right list is empty. Although the tags change with the order, the comparison is invariant. Conjoin it with $T$ at the global first point. On success both truth values of $T$ exist, so place a vertex of each kind first in turn on the same graph. On failure every order gives false. This proves exact size preservation. [Reverse.lean](Reverse.lean) checks the rank relation, tuple cardinality and variation over choices of first vertex.

Both compilers finish before seeing a bound. For positive unary $J$ use the forward size formula at $`j=J`$ as $H$. Increasing $j$ increases $t$ and $Y$ strictly. The integer midpoint rule is monotone, hence $n$ increases strictly. It can be implemented by scanning up to $`2Y`$ with integer comparisons. Since $`n\le56Y^2`$, even writing the unary query costs $`O_\chi((J+2)^{4D})`$. The [horizon proof](Horizon.lean) checks this quadratic bound in $Y$ and preservation of the inclusive query given the midpoint specification and the exact positive image. In reverse keep the bound. Return false directly at zero on both sides. Compilation, constants, evaluation and all input and output costs are charged. Composition calls the one deterministic inspector on the compiled description and bound. No degree of that inspector needs to be computed.

## Comparison and limits

[Chen and Flum, Definitions 5–6 and equation (4)](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=4) distinguish the common polynomial-per-description algorithm from an effective assignment of polynomials. Their bounded invariance condition is the complement of the disagreement question here. Their semantics also evaluate the supplied ordered structure when invariance holds. Conversely, model checking the sentence and its negation on one empty-table structure of the bound size gives the invariance test by disjunction. This matches the program's [endpoint](../../../../../../STATE.md#full-target).

[Bednarczyk, Orłowska, Pacanowska and Tan, FSTTCS 2021, Theorem 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol213-fsttcs2021/LIPIcs.FSTTCS.2021.36/LIPIcs.FSTTCS.2021.36.pdf#page=8) study finite satisfiability with global exact-half quantifiers. Their construction uses several tests, including under ordinary quantifiers, with auxiliary relations. Here the one comparison is external to the sentence and is made on each graph separately. [Kopczyński and Tan, v4, Theorem 2.1 and Corollary 2.2](https://arxiv.org/pdf/1304.0829v4#page=4) and [Benedikt, Lu and Tan, CSL 2026, Theorem 25](https://drops.dagstuhl.de/storage/00lipics/lipics-vol363-csl2026/LIPIcs.CSL.2026.27/LIPIcs.CSL.2026.27.pdf) treat spectra for ordinary two-variable logic with counting. Applying such a result directly would require accounting for a fixed parameter alongside both reusable names.

For a concrete check, let the sentence ask for two adjacent vertices each adjacent to the named point. Each test of adjacency to the point can shadow the other name. On an eight-cycle no start passes. On the disjoint union of a triangle and a five-cycle exactly three pass, giving $`30/64`$ disagreement. An unpointed two-variable counting formula cannot distinguish these graphs. By induction its truth on assignments depends only on equality, adjacency or distinct nonadjacency. With one point retained the three multiplicities are always one, two and five, so even counting quantifiers preserve this property. This tests the proposed direct substitution on a supplied graph. It gives no lower bound on an arbitrary inspector.

I compared shared semantic and lexical searches for first points, quarter probability and percentage quantification with the original proofs and the library's [irrationality lemma](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/Data/Real/Irrational.lean#L133). I checked academic titles and reference and citing records under preprint and proceedings or journal identifiers. Sources include S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv release 316 through 25 December 2026 and July 2026 Crossref links. Some vectors were stale, some lists empty and the two Dagstuhl identifiers lacked resolved corpus entries. I inspected the cited primary statements. Edition coverage and priority remain open.

**Scope.** The translations establish the shared inspection requirement for the weak quarter threshold. Existence or nonexistence of the inspector remains open. I give no verdict on other thresholds, labelled multiplicities, unbounded satisfiability, priority or complexity class separations. Changes to the common parse, product tests or event costs would require another check.

## Verification and replay

[Adverse controls](adverse.py) compare independent predictions with the four digest-checked parent modules. The finite results were as follows.

* 1,802,880 small integer cases included every vote count up to the cap, including its reflection in the probability check. The 3,000 near-midpoint cases straddled odd $`q/2`$ with $`q^2-8Y^2`$ equal to $1$ or $-7$. I iterated $`(q,Y)\mapsto(3q+8Y,q+3Y)`$, preserving that difference, so the distance from the midpoint tends to zero on either side. The 257 structural budgets covered zero through 256 bits.
* The single-bit graph fixture gave 11,937 pointed readings over 15 graphs. For $`X=7,Y=5`$ the valid graph had $`n=955,b=140,\Delta=775`$. A duplicate square witness preserved $b$ but changed the margin to $`-16`$. Merging two witnesses after a deletion would have passed at the old vote count. It lost both endpoint certifications, reducing $b$ to 100. Deleting a whole cross star, colliding two pairs, swapping their endpoints back into a bijection, disconnecting components and repairing an oversized family gave the predicted outcomes.
* On 77 graphs and 7,349 permutations I tested whether the first vertex was isolated. With one isolate beside a clique the probability is $`10/36`$ on six points and $`12/49`$ on seven. Forcing distinct starts would give $`12/42`$ on seven and flip the answer.
* The pinned quarter arithmetic, product, matched incidence, pointed graph, reverse and horizon controls passed. I also replayed the earlier trace and timer fixtures, including 17 indexed examples and 48 timer settings.

Lean 4.19.0 with Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b` checked the review files. The printed declarations in `Margin`, `Slots`, `Reverse` and `Horizon` use `propext`, `Classical.choice` and `Quot.sound`, with the following smaller sets. The three margin identities and `lengthBound`, `increasing` and `strictImage` omit choice. `separate` uses choice alone. The two pinned Lean files also replayed. The interpretation of local predicates in two names, the parser, order and bit extraction, timed scan and uniform algorithm costs remain hand proofs. The controls use specialized fixtures and do not compile arbitrary input sentences.

Run from the repository root with the specified Mathlib build under `~/Workspace/math` and the pinned inputs unchanged.

```sh
set -eo pipefail
t=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
q="$t/logic-check-quarter"
p="$t/logic-symmetry-quarter"
git diff --exit-code 250059d3371f9b1e327aae5c62c19cde4bdd7d14 -- "$p" "$t/../results/logic-symmetry-quarter.json"
git diff --exit-code 1c40eff9c4cafd828760b547b0fee358d5b69715 -- "$t/logic-synth-orders/rows.py"
git diff --exit-code b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6 -- "$t/logic-symmetry-support/timing.py"
python3 -B "$q/adverse.py"
python3 -B - "$p" <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
from arithmetic import check
print("quarter scenarios", check(1, 4, 2, False, 30))
from products import squares, crosses, orders
squares()
crosses()
orders()
import graphs, inspection
graphs.run()
inspection.reverse()
inspection.forward()
PY
python3 -B "$t/logic-synth-orders/rows.py"
python3 -B "$t/logic-symmetry-support/timing.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for src in "$p/Quarter" "$p/Products" "$q/Margin" "$q/Slots" "$q/Reverse" "$q/Horizon"
  do
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../$src.lean"
  done
)
node graph/github_math.cjs "$q/review.md" "$p"/*.md
```
