# How many first vertices must give each answer?

Independent CHECK of `logic-synth-minority` under [symmetry and endpoint](../../../../../../OBLIGATIONS.md). The [handback](../../results/logic-check-minority.json) records the immutable test, exposure and four file digests at `6c14778e0aa70738424b09380870198b53a5283f`. I read those bytes with `git show`. This review uses the pinned [small model](https://github.com/amcnamara/research-complexity/blob/6c14778e0aa70738424b09380870198b53a5283f/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-minority/small.md), [prefix construction](https://github.com/amcnamara/research-complexity/blob/6c14778e0aa70738424b09380870198b53a5283f/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-minority/prefix.md), [grid and translations](https://github.com/amcnamara/research-complexity/blob/6c14778e0aa70738424b09380870198b53a5283f/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-minority/grid.md) and [prefix lemmas](https://github.com/amcnamara/research-complexity/blob/6c14778e0aa70738424b09380870198b53a5283f/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-minority/Prefixes.lean).

## Decisions

Fix a two-name first-order sentence $`\theta`$ with equality, undirected simple adjacency and a unary predicate for the first point. On a single labelled graph on $`[n]`$, count the **vertices** giving true as $b$. The query asks for some positive $`n\le N`$ and some such graph with $`\min(b,n-b)\ge f(n)`$. The full query asks for a positive size through its horizon and two orders giving opposite values of an LFP sentence on the **same** relational structure. Both queries return false at horizon zero.

| Claim | Verdict | Decisive test |
| --- | --- | --- |
| Every fixed nonnegative integer $`f(n)=o(\log(n+1))`$ computable in polynomial time on unary inputs | **Confirmed** | A finite stopping test works without a rate. A single auxiliary size handles arbitrarily late dips. |
| A logarithmic inspector yields a full inspector | **Confirmed** | Failed selectors cost at least one vertex too many. The rounded query can overshoot, so a bounded scan must filter its positive answers in this construction. |
| A full inspector yields a logarithmic inspector | **Confirmed** | The absence of the next **rank** detects the threshold separately for each sign. An order toggle then preserves each exact size. |

Here logarithmic means exactly $`\lceil\log_2(n+1)\rceil`$. Each inspector is one computable deterministic algorithm on descriptions and unary bounds. Time is polynomial for each fixed description, counting construction, preprocessing, writing and all later work. No computable degree assignment is assumed. Every translated sentence is fixed before the horizon.

**Exposure.** Before the freeze at 12:38:54 UTC on 2026-12-27 I had reviewed related first-point, half, quarter, two-order, history, clock, spectrum, path, syntax and counting work in this sprint. I knew the distance parser, partner groups, truth-bit tests, two-name counting and rank comparisons, and had seen a short minority assignment listing during an earlier index search. I knew standard small-model ideas and program summaries. I had not deliberately read a proof of this minority claim for this assignment. The adverse tests were frozen before opening the parent. They focused on the missing rate, copying with equality, holes in allowable sizes, malformed shorter encodings, overshoot and boundary rounding.

## Sublogarithmic thresholds

Write $`W(n,k)`$ for feasibility at size $n$ with at least $k$ starts of each sign. At zero requirement any nonempty graph works. For positive $k$, sizes below $`2k`$ fail. Give $`2k`$ distinct points disjoint singleton flags. Use the same adjacency for all copies of $`\theta`$, requiring truth on the first half and falsity on the second. Each choice of starts gives these flags and erasing the flags recovers the desired starts. There is no multiplicity for completing a permutation.

### Accounting for all witness tests

Turn universals into negated existential tests. Bound quantified occurrences per copy by $`q\ge1`$. At a vertex store the flag or absence of one, and a bit for each occurrence. Closed tests have their value replicated everywhere. After replacing maximal inner quantifications by bits, a witness test uses two types, equality and one adjacency bit. The remaining free name, if any, determines where to read an inner bit. A closed test ignores its dummy parameter. Thus one may take

```math
 u=2kq,\qquad T=(2k+1)2^u,\qquad B_\theta(k)=(1+4u)T.
```

Flag uniqueness is imposed on populations. Neither the length of flag names nor pairwise exclusions generate additional witness bits. The invariant is that every pair including diagonals has an old realization with the same types, equality and edge, and every asserted existential bit still has a witness. The pair condition blocks new witnesses for false bits. Induction from inner tests to outer Boolean values then validates every copied bit.

* Keep each unique-type point and an old witness for each of its true bits, with induced edges. This costs at most $`(1+u)T`$. Every flagged point is here exactly once.
* For each repeated type create three pools of $u$ points, copying a representative's incidence to every unique-type point. Retained points represent themselves. A nonunique source can satisfy a self test at itself and a test against a unique-type point at that same old point.
* For another distinct witness use the specified type, with the bit index as slot, and copy the old edge **or nonedge**. Retained sources target the first pool. New sources target the next pool cyclically. Slots separate different requests from one source. No target can prescribe back, and no prescribed pair is already fixed. Every other distinct pair can copy an old distinct pair of its types, including two points of a repeated type. Symmetry gives legality in both orientations.

This costs at most $`B_\theta(k)`$ and retains repetition whenever present. To grow by one, take distinct points $`a,a'`$ of the same type. Copy $a$'s incidence to the other old points. For the new point paired with $a$ use the bit on the distinct pair $`(a',a)`$. A self witness for $a$ transfers to the new diagonal. Every new pair has an old realization, including its equality value. Singleton flags survive since the repeated type bears none. Repetition persists, so iteration attains every larger size. [Clone.lean](Clone.lean) checks this argument for an arbitrary local witness test and separately checks the routing constraints.

### A stopping test and a one-size check for dips

I used a looser envelope to check effectiveness independently. With $`c=10q+2`$ one has $`B_\theta(k)\le 2^{ck}`$ by applying $`1+x\le 2^x`$ to both linear factors. Search positive $K$ until

```math
 B=2^{cK},\qquad \max_{1\le v\le B} f(v)\le K .
```

Eventually $`f(v)\le\log_2(v+1)/(2c)`$, so $`2^{cf(v)}\le v`$ for sufficiently large $v$. The finitely many exceptions fit under all sufficiently large $K$. The search tests only finite prefixes. The same reasoning works for the parent's smaller increasing budget.

Exhaust sizes through $`\min(N,B)`$ at their own thresholds. If none works, a success above $B$ with $`f(n)\ge K`$ would weaken to $K$, rebuild through $B$ and pass there, a contradiction. For each $`0\le h\lt K`$ and every $`n\gt B`$ the exact equivalence is

```math
 W(n,h)\quad\Longleftrightarrow\quad W(B+1,h).
```

At positive $h$ either side starts above the type bound, so it rebuilds with repetition through $B$ and grows to the other size. At zero both are true. This is also equivalent to the pinned repeated-type test for positive $h$. Compute this finite table once and scan the remaining unary sizes for their actual thresholds. [Cutoff.lean](Cutoff.lean) proves the envelope, termination under eventual domination and inclusive decision identity given rebuilding and extension. All enumeration up to $`B+1`$ is finite description-dependent work. The scan pays for computing $f$ on each size and costs polynomial time for the stated $f$.

**Adverse example.** Let the first point pass exactly when it is the unique isolate. A single edge and an isolate have both signs. Copying the isolate without edges destroys every true start. Here the maximum possible minority is one at every size at least three, attained by one isolate and a clique. Choose a fixed $`H\gt 2^{2c}+2`$. Set the threshold to two except for an arbitrarily high spike at $`H-1`$, one at $H$ and zero at $`H+1`$. This is a unary polynomial-time sublogarithmic function. The search stops at $`K=2`$. The first success is at $H$ even though rebuilding at requirement one gives a smaller graph. A decision using only the rebuilt graph's own threshold would miss it.

## Using a logarithmic inspector for full disagreement

For positive $n$ put $`\ell(n)=\lceil\log_2(n+1)\rceil`$. Its integer test is $`n+1\le 2^b`$ on the true side. I checked the following steps of the machine construction because **every** positive answer anywhere below the queried horizon must certify some real disagreement.

### One parse for all starts

All role formulas must use just two names. A unary test may bind the other name locally, shadowing an outer value only inside the test. Thus bounded distance, a layer difference, unique membership, and incidence to a unary set are available. The chosen point is always recoverable from the singleton predicate. No order or vertex constants are required.

The [earlier arm layout](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/stars.md) needs room for tags and fixed overhead. Set $`C=2^{d-1}`$. With at most $q$ tags per role, choose $`2^c\ge 2q+4`$ first. Use $`g=1+d+c`$ attachment sites with arm lengths three through $`g+2`$ and two guides of lengths $`L=g+3`$ and $`L+1`$. The skeleton size $`s=1+\sum_{r=3}^{g+4}r`$ is quadratic in $d$, so choose $`d\ge5`$ with $`d\le s\le 2C-1`$. Optional bits give $`2^{d+c}\ge q(C+3)+2C`$ codes. These cover all roles and tags and the $`2C-1-s`$ singleton fillers. This choice precedes the horizon.

One passing parse exhibits all prescribed edges and exclusions. The mandatory attachment puts every data point at depth two. The guides have no shortcuts. From outside the longest guide the unique farthest vertex is its tip, since all other depths are at most $L$. From depth $`i\ge1`$ on that guide the shorter guide tip wins by $`i+L\gt L+1-i`$. In both cases the radius is at most $`2L+1`$. From the longer tip the center is alone at distance $`L+1`$. From the shorter tip that layer has several first steps and the center is alone at distance $L$. At depths at least three, only arm points remain. The unique terminal per length and the inward chains recover every attachment site. Hence all starts recover the same codes. If none parses then $`b=0`$. Otherwise only $d$ fixed bonuses and the passing selectors can count.

### Failed selectors and attempts to share words

Let $m$ selectors pass **all** local tests and let $e$ fail. Only passing selectors are used to measure prefixes. Each has a nonempty column set properly comparable to every other selector's set. Their chain uses at least $m$ columns. A private marker has only its own selector neighbor. Each word at that marker has no other marker. Thus the passing levels cost $m$ different markers and their word sets are disjoint. Relative order uses comparison with the current selector only, by testing column membership against adjacency to the first point. Two unary neighbor tests through a marker read the level comparisons correctly on all passing levels.

At the first passing level both final bits occur in role $B$. A same-level $A$ neighbor preserves that bit. Suppose the previous passing level supplies every prefix at $A$. Each such vertex is below the next passing level, so has a $B$ neighbor there for each new bit. Each **earlier passing** selector checks equality across this edge because the $A$ vertex is at or above it. Copying back from $B$ to a same-level $A$ preserves all bits so far. This proves coverage even with gaps. Two claimed prefixes differing at an earlier bit cannot share the same extension.

All full copies preserve these bits, and every nonzero prefix triggers each of the three special copies by adjacency to a passing selector. At level $j$ the two basic roles and $`C-5`$ full copies therefore need $`2^j`$ points apiece, and the three special roles need $`2^j-1`$ apiece. The separate selector, marker and column counts yield

```math
 n\ge (2C-1)+3m+e+\sum_{j=1}^m(C\,2^j-3)
    =2^{d+m}-1+e .
```

Since $`b=d+m`$, the true-side bound forces $`e=0`$ and equality in every count. Nonempty selectors force $`m\ge1`$. At equality $`2^b-1\ge 2b`$ here, so the false side also passes. For realization use nested initial column segments, one marker per level and zeros after each prefix. Join each $B$ to its own $A$ and to all shorter nonempty prefix representatives in $A$. Join copies to their own $A$, omitting precisely the three zero copies per level. This meets even the tests asking for extensions of every shorter word. Relabelling on the physical domain is unrestricted.

### From saturation to an accepting history

Only now use alternation. In the full chain the immediate successor is the later selector whose column set is contained in every later set. While looking at one of its columns, rebind the candidate's name to quantify over all later selectors. First axis $X$, last axis $Y$ and alternation force $`m=2a`$ with $`a\ge1`$. The longest words give exactly one vertex in each of $`A,S,H,V`$ at each address of a square of side $`T=2^a`$. Require the pinned tile agreement on copy edges. Each required copy at that level is then the unique same-address vertex with its source tile.

On edges from $S$ to $H$, each position bit flips exactly if all lower position bits at the source are one. Time bits agree. The carry is unary since all earlier selectors of that axis are definable relative to the selected one. The analogous test from $S$ to $V$ increments time. The last selector knows the top level by its marker. It requires a top neighbor off the relevant boundary, disallows wrap and enforces the tile tests. Lower-level edges cannot replace these pairs. Conversely one can use just the required successor edges in these two blocks.

A horizontal overlap shares both symbols, including any outgoing head instruction. A nondeterministic choice therefore cannot differ between the triples that read it. Vertical compatibility determines the next center letter from the old write, and the next head from the unique arrival or stay, allowing a fresh enabled instruction. With the initial blank row, one head at zero and no moves out of bounds, induction gives exactly one legal head in every row. Requiring its last state to accept suffices. Conversely an accepting branch by time $`T-1`$ never needs more than $T$ cells. Its stationary accepting continuation fills the square, including the case of acceptance at time zero. Triples with the prescribed boundary symbols give all the tiles.

Thus for the compiled blank machine $M$ the sizes that work are exactly $`2^{d+2a}-1`$ with $`a\ge1`$ and acceptance by $`2^a-1`$. This is the interface used in the reduction.

### Why the rounded answer needs a filter

For a given LFP sentence $`\chi`$, guess a positive unary size $j$, one set of labelled relation tables and two permutations on that domain. Validate both and accept on opposite evaluations on those same tables. An infinite size guess never accepts. After a terminating guess, an arity $r$ positive fixed point has at most $`j^r`$ strict increases plus a stability check. Enumerating tuples, charging scans for lookups and multiplying costs through nested evaluations gives an effective increasing polynomial for each sentence. Include guessing, validation and the quadratic overhead of sweeping a one-sided tape. Write $`P_\chi(j)\ge1`$ for the resulting bound through the decision, before any padding loops.

Fix the machine and graph sentence. Only then, for a positive unary horizon $J$, compute by doubling

```math
 p=P_\chi(J),\qquad a=\lfloor\log_2 p\rfloor+1,\qquad
 N=2^{d+2a}-1,\qquad N+1\le 2^{d+2}p^2 .
```

The last inequality follows from $`p\lt 2^a\le2p`$. Writing the entire query and running the assumed inspector cost polynomial time per fixed sentence. A disagreement through $J$ supplies a successful graph at $N$. A positive query through $N$ certifies a disagreement somewhere, with no guarantee on its guessed size.

For example, take the sentence testing a unary relation on the order minimum. It first disagrees at size two. Using a valid clock enlarged from $`P(j)`$ to $`P(j+1)`$ allows that branch at $`J=1`$, where the required answer is false. Return false immediately on a negative query. On a positive one exhaust structures and order pairs at successive sizes through $J$, stopping at the first disagreement. With no disagreement the scan is never entered. Otherwise any one witness size bounds the sizes visited for **all** horizons, since the scan stops no later than that witness. The resulting finite cost per description needs no computable bound on a first disagreement. [Probe.lean](Probe.lean) checks rounding, writing, filtering and the scan limit from the two query implications.

## Using a full inspector for the logarithmic query

Guard the binary relation for a simple undirected graph. Substitute equality to a fresh $z$ for the first-point predicate, avoiding capture. This gives the order-independent unary predicate $`U(z)`$ for successful starts. For either $`X=U`$ or $`X=\neg U`$, let $u$ count its points. On the auxiliary order use zero-based ranks.

1. Seed addition by $`(v,0,v)`$ and advance the last two coordinates together. The positive closure gives exactly addition with result below $n$. Doubling and then taking a successor gives the partial map $`r\mapsto 2r+1`$ when its target exists.
2. Pair the first selected point with rank zero. Iterate simultaneous next selected point and application of this map. In zero-based selected index $i$, rank $r$ is reached exactly when $`i\lt u`$, $`r\lt n`$ and $`r+1=2^i`$.
3. Require a reached rank with no map image. The map is defined independently, so this last negative test preserves positivity of both closures. Testing exhaustion of selected points instead would admit even a singleton on a large domain.

For $`n\gt0`$ the first such index is $`\lfloor\log_2 n\rfloor`$ if present. Thus the test is equivalent to $`n\lt 2^u`$. It fails for an empty sign. It takes exactly $a$ points at $`n=2^a-1`$ and $`a+1`$ at both $`n=2^a`$ and $`n=2^a+1`$ for $`a\ge1`$. In particular no size one through five can supply both signs, since twice the threshold exceeds the size. [Ranks.lean](Ranks.lean) proves the rank semantics and conjunction for both populations.

The resulting conjunction depends only on the graph. Conjoin it with $U$ at the first point. On qualification both signs occur and can be put first in two orders on this very graph. On failure or an invalid graph the output is constantly false. This proves the converse at the identical unary horizon. No enumeration of orders is part of this translation.

## Prior work and limits

* [Grädel, Kolaitis and Vardi, Theorem 4.3 and proof](https://www.academia.edu/2663226/On_the_decision_problem_for_two_variable_first_order_logic) already use unique types, retained witnesses and three cyclic groups for the Scott class. [Ma and Tan, pp. 1–4](https://arxiv.org/pdf/1908.07239) give a related color and profile treatment. [Kopczyński and Tan, p. 17:3](https://www.csie.ntu.edu.tw/~tonytan/research/2015-tocl-spec-hierarchy.pdf#page=3) explicitly note the finite or cofinite spectrum for a fixed two-variable sentence. The moving threshold needs a quantitative bound in the number of simultaneous marks, preservation of a repeated type and a stopping test despite dips.
* [Tobies, Lemmas 3.4–3.6](https://arxiv.org/pdf/1106.0239#page=6) uses binary coordinate increments and cardinality restrictions to enforce an exponential torus. Here one fixed two-name graph sentence must work over varying dimensions. The external count of passing starts pays for the address space and forbids even one wasted selector. The history has boundaries.
* [Chen and Flum, Definitions 5–6, (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=4) supply the endpoint comparison. Bounded invariance is the complement of the full question. Equation (4) tests that property via the two satisfaction queries on an empty-relation structure of the horizon size. Conversely, after checking invariance through the input size, one ordered evaluation suffices for satisfaction when invariant. The clock used here matches their polynomial-per-sentence convention. The logarithmic comparison transfers the endpoint question to first-point graphs. It does not settle existence of either endpoint inspector.

After freezing I compared the shared history and semantic index, searched titles and citation links in both directions, and checked primary texts. Coverage was partial. The local S2AG CS snapshot was dated 2026-11-10 with citing years from 2020 and abstracts from 2018, arXiv release 316 had updates through 2026-12-25, and Crossref-to-arXiv links were dated 2026-07. Semantic vectors were stale, older references sparse, and editions incompletely linked. The locators above refer to the linked versions. No priority decision.

**Scope boundary.** These are structural, deterministic, inclusive results. The forward rounded probe alone can fail at the requested horizon. No claim here about an effective inspector degree, a lower bound, exact-size algorithms, the signed count, unbounded decision problems or intermediate threshold variants. The hand proofs rely on the single graph, the two reusable names and the exact threshold specified above. Changed thresholds would require checking the size inequality again.

## Verification and replay

[fixtures.py](fixtures.py) builds simple graphs at $`d=7`$ with two and four selectors and recovers the common roles from adjacency at all 511 and 2047 starts respectively. With fixed layouts it deletes private marker incidences for every subset, checking exactly which selectors survive and coverage of projected prefixes in every role. All four and sixteen subsets passed those checks. Merging branches, sharing a word across markers, removing a required nonzero copy, wrapping a horizontal edge, breaking a carry and adding an unused column each failed qualification. The unused column raises the size to 2048 while all selectors still pass. These are finite checks of the role and address rules without machine tiles.

Lean 4.19.0 checked the four linked local files and the pinned prefix lemmas. The parent's `covers` assumes the extension and return conditions. Its `population` and `saturation` verify arithmetic given the count bounds. The local files abstract over types, feasibility, query implications or rank coordinates as specified above. The reported axiom lists are subsets of `propext`, `Classical.choice` and `Quot.sound`. Full formula expansion, model rebuilding, the little-o implication, graph parsing and count premises, tile semantics, evaluator compilation, implementation in LFP and overall time analysis remain hand arguments.

Run from the checkout root with Bash.

```sh
set -eo pipefail
root=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
here="$root/logic-check-minority"
pin=6c14778e0aa70738424b09380870198b53a5283f
check_minority_lean() {
  (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 --stdin)
}
git show "$pin:$root/logic-synth-minority/Prefixes.lean" | check_minority_lean
for name in Clone Cutoff Ranks Probe
do
  check_minority_lean < "$here/$name.lean"
done
python3 -B "$here/fixtures.py"
node graph/github_math.cjs "$here/review.md"
```
