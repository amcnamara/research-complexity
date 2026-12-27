# Rational powers of the number of first points

Independent CHECK of `logic-symmetry-thin` under [symmetry and endpoint](../../../../../../OBLIGATIONS.md). The [handback](../../results/logic-check-powers.json) records the freeze and complete pin at `cc6f9a8e4bf492ee32b51337698e48f5811e8fde`. I read the [statement and reductions](https://github.com/amcnamara/research-complexity/blob/cc6f9a8e4bf492ee32b51337698e48f5811e8fde/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-thin/result.md), [word bound](https://github.com/amcnamara/research-complexity/blob/cc6f9a8e4bf492ee32b51337698e48f5811e8fde/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-thin/words.md), [layout](https://github.com/amcnamara/research-complexity/blob/cc6f9a8e4bf492ee32b51337698e48f5811e8fde/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-thin/layout.md) and [verification record](https://github.com/amcnamara/research-complexity/blob/cc6f9a8e4bf492ee32b51337698e48f5811e8fde/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-thin/evidence.md) with the supporting files and result record at that revision. All ten digests matched.

## Separate decisions

Fix integers $`0\lt a\lt d`$ and $`r=a/d`$. Count the $b$ distinct vertices giving true on **one** labelled simple undirected graph of size $`n\ge1`$. Each choice interprets the first-point predicate by a singleton in the same two-name first-order sentence with equality and adjacency. The power query asks whether some size through the unary horizon admits such a graph with $`\min(b,n-b)\ge\lceil n^r\rceil`$. The full query asks whether a least fixed-point sentence has opposite values for two auxiliary orders of a single relational structure at some positive size through its unary horizon.

| Algorithm assumed | Algorithm obtained | Verdict and decisive check |
| --- | --- | --- |
| Power query | Full disagreement | **Confirmed.** Every qualifying graph yields a real disagreement. The strictly increasing size map excludes spurious answers even in gaps. |
| Full disagreement | Power query | **Confirmed.** Equal ranks in two tuple lists implement each integer comparison. Orders beginning with different signs then disagree on a single qualifying graph. |

Both existential answers at zero are false. Each algorithm is deterministic and computable on descriptions and bounds. Its polynomial time guarantee includes setup and writing for each fixed description. The two target descriptions are constructed independently of the horizons. No computable assignment of inspector degrees is used.

**Prior exposure.** The adverse test and exposure were frozen at 13:01:49 UTC on 2026-12-27. I had substantial exposure from previous path, syntax, clock, order, spectrum, counting and first-point reviews, including balance, quarter and the logarithmic minority result. I knew the distance parser, incidence tests, saturation arguments, prefix grids, fixed-point ranks and rounded-probe filtering. I had seen related summaries and index listings. I had not deliberately opened this rational-powers proof before freezing. My tests targeted rounding, missing positions, duplicate votes, gaps, shared inputs and the unary cost.

## Why rounding cannot absorb a defective graph

For integer counts the exact test is

```math
 n^a\le b^d,\qquad n^a\le(n-b)^d .
```

For each sign, an integer reaches the ceiling precisely when its $`d`$th power reaches $`n^a`$. No multiplicity for completing a permutation enters. For instance, when $`a/d=1/2`$, one edge and two isolates with the test for an isolated start work at four vertices. At five vertices even the best split has only two on its smaller side and needs three.

I checked the integer threshold independently at the three adjacent sizes around **every** perfect power. For $`s\ge2`$ they are

```math
 \begin{aligned}
 n&=s^d-1,\quad s^d,\quad s^d+1,\\[0pt]
 \lceil n^{a/d}\rceil&=s^a,\quad s^a,\quad s^a+1
 \end{aligned}
```

respectively. For $`b\lt s^a`$, factor $`b^d=b^a b^{d-a}`$ and bound it by $`(b s^{d-a})^a`$. Since $`s^{d-a}\ge2`$, this is strictly below $`(s^d-1)^a`$. For $`b=s^a+1`$ the factor comparison reverses, giving enough even at the upper neighbor. [Rounding.lean](Rounding.lean) verifies both boundaries, including nonintegral $`d/a`$ and $`a=d-1`$.

The lower neighbor shows the importance of **two** independent bounds. For the alphabet determined by a parsed graph, the construction must give $`n\ge s^d`$ and $`b\le s^a`$. With the true-side test these imply

```math
 (s^d)^a\le n^a\le b^d\le(s^a)^d .
```

The endpoints are identical. Thus $`n=s^d`$, $`b=s^a`$, and the false side suffices since $`s^{d-a}\ge2`$. The following checks derive the bounds before assuming all tests pass.

## From two orders to one graph

**Common layout.** Fix a source sentence on two linear orders with their immediate successors and unary predicates. Denote by $h$ the number of unary input and quantified-occurrence bits per row. For $M$ fixed letters, the $`M^d`$ constant words pay exactly for the center and arms. For each pattern with a placeholder, the other entries fixed, there is one role. Hence $`R=(M+1)^d-M^d`$ roles require $`j=\lceil\log_2(R+1)\rceil`$ binary sites. Put $`g=j+h`$. Short arms of lengths three through $`g+2`$ cost $`g(g+5)/2`$. Choose $`f=g+3`$ or $`g+4`$ by parity so that the remaining two lengths $L$ and $`L+1`$ satisfy

```math
 1+g(g+5)/2+f+L+(L+1)=M^d .
```

Searching $`M\ge2`$ until $`L\gt g+4`$ and $`dM^{d-1}\ge d+3`$ terminates because $g$ grows at most logarithmically in $M$. There is room for all coordinate slots and three separate rank-one roles for a row and its columns.

Using the [arm argument](https://github.com/amcnamara/research-complexity/blob/250059d3371f9b1e327aae5c62c19cde4bdd7d14/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-quarter/layout.md#structural-recovery-in-two-names), any successful parse exhibits this exact layout. A nonzero code and the exclusion of other attachments put every data point at depth two. The two long arms have no shortcuts. From outside the longest arm its tip is uniquely farthest. At positive depth $i$ on that arm the other guide tip wins since $`i+L\gt L+1-i`$. The longer tip sees only the center at distance $`L+1`$. The shorter sees several points at that distance and only the center at distance $L$. At depths at least three only arm vertices remain, so the terminal and inward-chain checks recover the same sites for every start. With no successful parse there are no votes. All layer tests use bounded unary neighbor iteration and two-name singleton tests.

**Certification and the vertex floor.** A root has one private slot in each other rank-one role. Each slot has only its own root as a root neighbor. For coordinate $i$ the canonical role $`L_i`$ has a placeholder there and zero elsewhere. Its slot at coordinate one is the root itself. Count only the $x$ roots passing the entire certification test, including source equations. These supply $x$ new letters, so $`s=M+x`$. Certification is evaluated on a designated unary singleton. The actual first-point predicate stays in the parser. The common layout ensures that a root designated from different starts always gets the same verdict.

Each rank-zero word is present. A rank-one word uses its certified root's private slot of the indicated pattern. Higher vertices read a letter at placeholder $i$ by incidence to its canonical slot. Ownership excludes every other neighbor in that coordinate role when a certified slot is read. Privacy and ownership make the reading single-valued even though a defective vertex can lack a reading.

Replace the rightmost variable letter by zero. A representative of the resulting word exists by induction. Certification of the removed letter requires an extension of **every** such parent by that letter, and each retained certified letter checks copying on **every** parent edge. Thus the child reads exactly the required word. This works when a letter occurs twice, when a rank-one parent is a noncanonical row or column slot, and when a single edge is both a parent and coordinate edge. In that last case the retained coordinate already designates this very parent. All checks guard both endpoint roles. An incompatible pair of parents cannot share a child. This proves the vertex floor without using any order inferred from failed groups.

**Vote ceiling.** Only words ending in $`d-a`$ fixed zeroes can vote. A qualifying rank-one voter must designate its certified root, whose privacy identifies the exact slot. At higher rank the voter must touch exactly one slot per placeholder and designate a certified root for each. For every coordinate other than one, that root is recovered by the unique root neighbor of its slot. The final uniqueness check excludes any other vertex of that role meeting all those slots. Two copies therefore lose **both** votes. The prefix of length $a$ determines the whole word, hence its role and all its designated slots. True starts inject into the $`s^a`$ prefixes.

[Slots.lean](Slots.lean) formalizes single-valued readings, the prohibition on shared extensions with different retained coordinates, duplicate exclusion and the suffix argument. Its slot function ranges over certified roots only. The proof of the two bounds can therefore feed the hypotheses of the pinned [word proof](https://github.com/amcnamara/research-complexity/blob/cc6f9a8e4bf492ee32b51337698e48f5811e8fde/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-thin/Words.lean) without a circular assumption about which roots pass.

**What equality recovers.** Every vertex must now represent a word and each word has exactly one representative. An uncertified root has no reading in its rank-one role and would consume an extra vertex. Hence every root passes, and the nonempty root requirement gives $`x\ge1`$. Every row and column is in a certified group.

Rows in each of the two column blocks have strictly nested neighborhoods. Each private column is incident with its designated row and exactly the later rows. These comparisons give genuine orders, possibly coincident. For the [relative successor](https://github.com/amcnamara/research-complexity/blob/b5914b18711a853d4f231497f9ed9d8000cf1228/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/incidence.md#relative-successor-with-just-two-names), require a later candidate touching only columns touched by every later row. Inside the column test the candidate name can be rebound. Dually the previous row contains the union of all earlier neighborhoods and must itself be earlier. Empty sides have no such candidate.

In the [truth equations](https://github.com/amcnamara/research-complexity/blob/b5914b18711a853d4f231497f9ed9d8000cf1228/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/transfer.md#the-two-names-in-an-equation) a quantified occurrence has at most one free name. At the designated row compare its stored bit to existence of a candidate row satisfying the Boolean body with maximal inner occurrences read from their corresponding rows. Repeat closed bits everywhere. A unary subtest may bind the other name locally. Induction across all rows now validates the bits and the outer sentence. Conversely, build one vertex per word, insert private and cut edges, the actual bits, coordinate edges and the indicated parent edge, taking a union when edges coincide. Every root passes and all eligible words vote. This proves the needed existence equivalence at size $`(M+x)^d`$ with arbitrary physical labels.

## Obtaining the full algorithm from the power algorithm

Let $`W_\chi(j)`$ mean disagreement at positive size $j$ for the supplied least fixed-point sentence. A blank machine guesses $j$ in unary and then one labelled table per relation and two permutations. It validates both orders and evaluates $`\chi`$ twice on the shared tables. Only disagreement can accept. An infinite initial guess never accepts. For a positive fixed point of arity $k$, charge at most $`j^k`$ strict increases and a stability test. Enumeration of tuples, recursive evaluation including nesting, table scans, guessing and validation give an effective polynomial for every branch completing the size guess.

The [timer and scan](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) use a fixed number $D$ of timer tapes, chosen large enough that $`(j+2)^D`$ exceeds this evaluation cost for every positive $j$. Polynomial coefficients and small input costs can be absorbed by increasing $D$, since $`j+2\ge3`$. Writing a left delimiter, $j$ marks and a right delimiter, moving back across the marks and spending one tick at the left delimiter costs $`2j+3`$ steps in parallel on the tapes. Each timer crosses $`j+1`$ edges and spends the next signal at the opposite end before returning. That turn relays on the same step. The fixed product control can process several simultaneous turns. Retain an early answer and permit acceptance only at the first final relay. Thus the only accepting times are

```math
 t=\tau(j)=2j+3+(j+2)^D \quad\text{with } W_\chi(j).
```

**Adverse history test.** A shortened trace might splice two different histories, particularly if rows repeat. In the [direct unary coding](https://github.com/amcnamara/research-complexity/blob/b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-support/clock.md#history-count-on-two-orders) order one reads an initial front row, groups alternating new front and old rear cells by column, and a final rear row. A unary code at each event names a legal scan transition. Endpoints and consecutive states enforce one scan. A bounded window handles unit head shifts, boundary checks and writes. Each row has one head per tape, a common machine instruction, the required origin and end flags. The initial state and blank contents are enforced. A stop tag is allowed exactly at the accepting bottom.

In order two require **first front, last rear**, strict alternation, and agreement with order one within each side. Each front-to-rear step equates whole cell records including row ends and machine tags, omitting the side and scan control. Therefore the projected lists agree position by position. A repeated symbol gives no freedom to reorder one side. Both orders and both successors are available in this intermediate language. The unary coding needs no block multiplier.

For groups $`(u_i,v_i)`$ of old and new rows, initial row $p$ and final row $z$, equality says

```math
 (p,v_1,\ldots,v_t)=(u_1,\ldots,u_t,z).
```

So each old row is the preceding front row, the width stays constant, and the local transitions compose. Two markers start at the origin, shift outwards by one and hit their respective borders exactly at bottom. The origin column is therefore $t$ and the last column is $`2t`$, including time zero. Conversely all heads of a real history fit this rectangle by the unit move bound. Put the rows in the two prescribed scans. This realizes exactly $`2(t+1)(2t+1)`$ events. [Trace.lean](Trace.lean) checks composition, common width accounting, marker positions and the event total under these stated row hypotheses.

**One query.** Compile the entire sentence and the layout before reading the horizon. At positive $j$ the map is

```math
 L_\chi(j)=\big(M+2(\tau(j)+1)(2\tau(j)+1)\big)^d .
```

A graph at that size exists for every $`W_\chi(j)`$. Conversely a qualifying graph gives a source model, a real accepting trace, and hence this size for a $j$ with $`W_\chi(j)`$. There are no additional successful sizes. Every factor is increasing, with strict increase of the map. In particular a first disagreement at $`J+1`$ cannot enter the query through $`L_\chi(J)`$. For $`J=0`$ return false. Otherwise the power query through that image gives the full answer directly.

Put $`k=(J+2)^D`$. Then $`\tau(J)\le3k`$, so the two factors after the leading two in the event count are at most $`4k`$ and $`7k`$. Thus

```math
 L_\chi(J)\le(M+56)^d(J+2)^{2Dd}.
```

[Horizon.lean](Horizon.lean) proves the relay count, first signal, strict increase, writing bound and inclusive equivalence given both spectrum implications. Binary arithmetic on the lengths is polynomial per description. Writing out the unary string takes linear time in its length by decrementing at the low end of a binary counter. Bit $i$ is traversed only on a borrow through its lower bits, giving a geometric sum even with return moves. Only the evaluation clock must be constructed. Composing the resulting query with a polynomial for the fixed target sentence needs no algorithm for finding that polynomial.

## Obtaining the power algorithm from the full algorithm

For arbitrary $`\theta`$ guard the binary input for irreflexivity, symmetry and a nonempty domain. Replace each first-point atom $`F(v)`$ by $`v=z`$ with fresh $z$, obtaining an order-independent predicate $`T(z)`$. The target least fixed-point logic has enough names. For each of $`U=T`$ and $`U=\neg T`$ compare two lexicographic lists in the auxiliary order.

* The left list consists of all $`a`$-tuples of the domain.
* The right list consists of all $`d`$-tuples with every coordinate in $U$.

Both lists allow repetitions. First, last and immediate successor are definable by absence of an eligible predecessor, follower or intermediate tuple. Start with the first pair and iterate simultaneous successor by a positive fixed point on $`a+d`$ variables. Exactly the equal ranks are reached, starting at rank zero. The last **left** tuple is paired exactly when the nonempty left list is no longer than the right. An empty right list has no seed. Thus both comparisons recover exactly the two integer inequalities in every order, even for counts larger than a single element rank.

Conjoin these checks with $T$ at the first point. Qualification ensures a vertex of either sign can head an order on the very same graph. On failure, including a malformed input relation, all orders return false. [Matching.lean](Matching.lean) proves the rank and disagreement claims assuming the three list sizes, finite rank enumerations and the ability to choose a first point of either present sign. These hypotheses follow from the tuple products and arbitrary permutations. Every size is preserved, so copy the unary bound in linear time and treat zero separately.

## Independent finite challenge

[duplicates.py](duplicates.py) builds its own simple graphs for $`a=2,d=3,M=5`$ and uses the pinned [reader](https://github.com/amcnamara/research-complexity/blob/cc6f9a8e4bf492ee32b51337698e48f5811e8fde/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-thin/graphs.py) for a cross-check from every start. The source demands an immediate successor for every row, impossible on any nonempty finite order. Forge the inner bit true everywhere and the bit for existence of a violating row false everywhere.

Start with the 216 words on five constants and one group. Retain just a second row and its first-order column from a failed group. The added row is later in order one, earlier in order two. The first group now passes its local tests. The two orphan roles have their sole placeholder last, so neither can be a parent for a higher pattern. Copy the entire neighborhood of the word with that certified letter twice followed by zero. This also copies its extension links.

| Graph modification | Size | Required per sign | True starts | If the uniqueness test were omitted |
| --- | ---: | ---: | ---: | ---: |
| No orphans | 216 | 36 | 25 | 25 |
| Orphan row only | 217 | 37 | 25 | 25 |
| Orphan row and column | 218 | 37 | 36 | 36 |
| Both orphans and one duplicate | 219 | 37 | 35 | 37 |
| Complete failed group | 343 | 49 | 36 | 36 |
| Complete failed group and 14 duplicates | 357 | 51 | 35 | 50 |
| Complete failed group and 15 duplicates | 358 | 51 | 35 | 51 |

The last column counts eligible addresses with their physical multiplicities. The false side is ample throughout. Without uniqueness two hostile graphs would pass. The actual test rejects all seven. This finite experiment isolates one necessary check in the construction. It does not implement a general sentence evaluator.

## Scope, comparisons and replay

* [Chen and Flum, Definitions 5–6, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=4) use the full through-bound semantics. The full existential query complements invariance. Testing the sentence and its negation on an empty-relation structure of the horizon size recovers invariance from their model checker. Conversely invariance through the input size followed by one ordered evaluation implements that semantics. The polynomial per fixed description is the relevant convention here.
* [Zeume and Harwath, Theorem 6.1](https://arxiv.org/pdf/1604.05843#page=23) give decidability of ordinary two-variable order-invariance. Their question does not impose an external growing minority. Replacing a singleton predicate by a third free name in general takes the formula beyond the two-name restriction.
* [Kopczyński and Tan, Corollary 2.2](https://arxiv.org/pdf/1304.0829#page=4) give semilinear spectra for two-variable logic with counting. [Kuželka, Theorem 3](https://arxiv.org/pdf/2007.05619#page=14) covers domain-lifted counting for a fixed formula. A list of marked points growing with the size would change the formula. [Bednarczyk et al., Theorem 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol213-fsttcs2021/LIPIcs.FSTTCS.2021.36/LIPIcs.FSTTCS.2021.36.pdf#page=8) permit repeated exact-half tests for finite satisfiability. Their unbounded decision result leaves the common algorithm and unary cost for a single external power comparison open.

I used the program and history indexes, semantic search, the pinned Lean library index, title searches, reference and citation links and primary texts. Local semantic vectors were stale. The partial academic collection included S2AG CS v2 dated 2026-11-10 with citing years from 2020 and abstracts from 2018, arXiv release 316 updated through 2026-12-25 and Crossref links from 2026-07. Some published identifiers and older references were missing. Locators refer to the linked texts.

**Verification boundary.** The pinned [Words.lean](https://github.com/amcnamara/research-complexity/blob/cc6f9a8e4bf492ee32b51337698e48f5811e8fde/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-thin/Words.lean) checks expansion and population arithmetic from explicit local hypotheses and voter injectivity. I replayed it and the relevant graph, edge, rank, integer and horizon controls. These included 28,297 starts on 56 pointed-graph fixtures, 7,260 edge toggles, 69,904 extension matrices, 65,100 order and rank cases and 208,896 horizon checks. These finite totals are separate from the seven hostile graphs above.

Lean 4.19.0 checked the five local files and the pinned one with zero trust and warnings as errors. All reported axiom lists are subsets of `propext`, `Classical.choice` and `Quot.sound`. The hand arguments supply the formula expansions, graph layout and incidence hypotheses, encoding and decoding of rows, machine and timer implementation, tuple populations and time accounting. There is no end-to-end formalization. The verdict covers only the two inclusive algorithms for each fixed rational exponent in the open unit interval. It does not establish existence of either inspector. No verdict on labelled multiplicities, exact-size completeness, fixed-list counting, other threshold families or priority.

Run from the checkout root in Bash. The graph challenge reads the two pinned fixture files by digest.

```sh
set -eo pipefail
root=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
here="$root/logic-check-powers"
pin=cc6f9a8e4bf492ee32b51337698e48f5811e8fde
check_powers_lean() {
  (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 --stdin)
}
git show "$pin:$root/logic-symmetry-thin/Words.lean" | check_powers_lean
for file in Slots Trace Horizon Matching Rounding
do
  check_powers_lean < "$here/$file.lean"
done
python3 -B "$here/duplicates.py"
node graph/github_math.cjs "$here/review.md"
```
