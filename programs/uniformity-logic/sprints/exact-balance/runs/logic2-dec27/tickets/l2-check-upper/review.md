# CHECK of existence, expected counts and two failures of realization

**All four answers are yes under the assigned assumptions.** I checked the [parent](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/result.md) at `b291d19f5068e2a5bee202b845d6df31a5ffa0d4` for the [realization obligation](../../../../../../OBLIGATIONS.md). The bound counts centre names requested together. It neither bounds the number of laws nor the running time for deciding the spectrum.

| Claim | Verdict and scope |
| --- | --- |
| Balance implies feasibility with some histogram | Confirmed. Relabel a balanced graph, take point laws and its integer histogram. This works up to the full level. |
| Feasibility implies balance | Confirmed at $`k=\min(n,200(R+W+5)s)`$. Feasibility forces $`n=2cs^2`$ and an accepting history of exactly $`s-1`$ joint steps, including the possibility of zero. |
| Given feasible histogram | Confirmed at the same level. A distribution on balanced graphs on these names with these winners has that **mean** histogram. |
| Failure of exact attainment | Confirmed through $`\lfloor\epsilon n\rfloor`$ centres on every sufficiently large accepted side. The constructed integer histogram violates a parity requirement on its support. |
| Failure of global coupling | Confirmed through the same order of levels with different laws. Each positive tuple extends to a balanced graph with the very same attainable histogram, yet the laws have no joint distribution. |

The last two claims each fix one corner name and its whole answer across the family of observations for that size. This is a choice of a common answer in the construction, with no quantification over arbitrary prescribed corner answers. One may use a common positive $`\epsilon`$ by taking the smaller of the two constants for the fixed compiler. There is no assertion that accepted sides are unbounded for every machine.

## What I reviewed

The universe is $`[n]`$ for even $`n\ge6`$. A centre sees a fully named induced closed ball of radius $`R=10c(W+5)`$ with all internal edges and no exterior degrees. Types forget names and retain the root. Every set of at most $k$ centres has a law consistent under restriction. Every positive tuple must extend jointly as balls to some simple subcubic graph on these names. At queried names only name one is isolated, and exactly names in $`[n/2]`$ win under the fixed guards. For a single fixed nonnegative integer vector $H$ of sum $n$, the conditional expected sum of the indicators of each type equals its entry in $H$ after every positive tuple on up to $`k-1`$ names. Include the empty tuple and all previously queried centres in these sums.

Use $`s=\max(1,\lfloor\sqrt{n/(2c)}\rfloor)`$. The compiler is the [specific one-isolate construction](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md) for the fixed one-sided blank machine with the [square rule](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md). The argument needs the actual port geometry, sign and digit tables, and the ability to vary the latter without altering the history. A theorem specifying only the set of orders would not supply these facts. The positive results require no coordinates as input.

I froze the adverse test and prior exposure at 02:59:50 UTC on 28 December 2026 and pinned at 03:00:22 UTC. I used `git show` and verified the digests for all eight pinned paths, including the result record. This was a reused CHECK session with exposure to the square compiler, assembly, finite balls, contacts, other graph work, CLOCK and census reviews, and related index material. I cannot exclude incidental prior exposure. I tested conflicting origins, shifted seams, adaptively discovered or repeated names, missing components and rounding. For the separations I checked the legal field changes, the full type vector, the effect of fixing a corner, and whether mixing genuine graphs could remove the obstruction.

## Upper implications

[Recount and gluing](recount.md) gives the detailed audit and independent argument. The decisive step is that the prescribed winners can be counted again after **any short observation** leaving two names free. The resulting equation for the conditional corner, uncovered and failed-eligible masses gives $`A+u+2f=1`$. One failed eligible position would already exceed the allowance under its own answer. An uncovered nonisolate forces a second one at its named neighbour. Recounting now gives exactly one corner and $`n/(2c)`$ roots in conditional expectation.

In particular the short-return proof gets its target mass even after a data-dependent axis reading. Horizontal transport on one fixed multiplier word excludes a shifted vertical return without cuts. Two-row comparisons including a predecessor handle the pure periods. Comparing one inverse word per coordinate against one possible endpoint at a time forces exact saturation. The enlarged row intervals can then be glued on letters. The original named laws need not be jointly realizable for this step.

For the **assigned** convex-hull assertion, condition on any one positive corner answer. Counting each slot against its observed name gives the rebuilt mean histogram by the conditional hypothesis. The independent argument also recovers the unconditional mean by mixing over corner answers, using the recount after each single observation. These upper arguments suffice even if only the winning names, isolate, consistency, graph extension and local votes are enforced, with the vector then defined as the unconditional mean. The relaxed assumption is an additional hand deduction. Both lower examples below meet the full, stronger requirements.

Conversely the compiler forces exactly one winning isolate in every balanced graph. Put it at name one and label the rest by vote, obtaining the required point laws. The full-level argument also shows why the two failures cannot persist to level $n$.

## The support obstruction

I checked the [marker argument](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/markers.md) in the literal digit alphabet. At a division the carry into column $i$ is the floor of three times the fractional part of $`i\beta`$ for output slope $`\beta`$. It is initially nonnegative. A doubling has carry zero or minus one. Thus a division with left carry minus one is a recognizable marker with none present initially.

**Independent spacing test.** The first division outputs $`4/3`$ at row two. Division outputs $x$ belong to $`(1,2]`$. If $`2x\le3`$, the next division follows two doublings and outputs $`4x/3`$ three rows later. Otherwise one doubling suffices and the output is $`2x/3`$ two rows later. Start with a usable output in $`[9/8,4/3]`$. The following table stops at the next usable output. Each listed step is a number of rows.

| Starting output | Steps | Final output |
| --- | --- | --- |
| $`x=9/8`$ | $`3,3,2`$ | $`4/3`$ |
| $`9/8\lt x\lt81/64`$ | $`3,2,3,3,2`$ | $`256x/243`$ |
| $`81/64\le x\le4/3`$ | $`3,2`$ | $`8x/9`$ |

[Markers.lean](Markers.lean) checks each step and exclusion of earlier hits under the stated recurrence. In particular the equality at $`2x=3`$ uses the three-row step. This gives the required maximum gap thirteen directly. It also verifies the threshold used in the parent's logarithmic argument. Each usable output row has a two in every eight successive digit positions because their telescoping sum is at least nine and the digits are one or two.

At such a two the fractional part is at least $`2-\beta\ge2/3`$. Raising the one prefix floor by one changes the two relevant carries from $`2,-1`$ to $`-1,1`$. The digit becomes one, its predecessor rises to at most three and both incident difference identities still hold. Other digits and carries are unchanged. The affected letters occur in two adjacent columns and two rows. Simultaneous changes at distance at least two in the same row are independent. Distinct usable rows do not interfere. Each change makes precisely one marker and leaves every machine field intact.

**Test on arbitrary realizations.** An anchor is a marker with no marker in the preceding sixteen columns. Its bit records whether a marker follows within sixteen. I checked the parent's three local link tests as tests on **every** balanced graph. The exclusion near the cuts makes every east chain finite and every successor row strictly higher in ordinary coordinates. Horizontal and vertical links are reciprocal. From one vertical link the horizontal tests propagate a successor at a common height over the entire source chain. First and last are preserved, and consecutive sources have consecutive targets in order. Hence the whole target chain is covered. Two distinct incoming chains are impossible by reciprocal uniqueness. This also handles a chain of length one. Each stack has a common list of gaps. Its first bits start and end at zero and toggle precisely at gaps of at least fourteen. Every other bit stays fixed throughout the stack. Thus the sum $S$ counting nonfirst bit-one anchors with a long successor is even.

For this test an east displacement is at most forty, a vertical search uses at most $`26+7`$ steps and reading an anchor or its bit uses sixteen. Compute the east neighbour of a vertical target and the vertical target of an east neighbour separately. Both searches cost at most $`40+26+7+16=89`$ from the source. A horizontal reverse candidate lies within fourteen of that source. A vertical reverse search costs at most $`2(26+7)+16`$. The tests of distance to either cut are shorter. The [root and orientation codes](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md#intended-graph) are invariant under rooted isomorphism. With arm length $P$ and $`L=2P+1`$, each cell step costs $`3L`$ and hub and leaf recognition has $`2L`$ extra room. Indeed

```math
 89\cdot3L+2L=269L\lt70c\le R,\qquad c=4L+7,\quad W\ge2 .
```

Consequently both violating roots and the summands of $S$ are unions of rooted types at the assigned radius. This uses the compulsory commuting walks in $W$. There is no extra observable colour or name.

## Verifying all histogram entries together

For the [four-word construction](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/separation.md) take any genuine history of the large accepted side. The following checks concern the fixed auxiliary fields, with no requirement to change that history.

* Horizontal bases are spaced by 33. Offsets zero to seven and nine to sixteen give one anchor and an optional second marker at distance two through sixteen. There is a gap of at least seventeen to the next anchor. The east displacement for consecutive bases is between 26 and 40, and nonconsecutive bases differ by at least 59. Across rows the correct base moves by at most seven and all other bases differ by at least 26.
* Within a band of height $`8J`$ for $`J=10(R+100)`$, use the three windows starting near heights $`2J,4J,6J`$ above its base. The first usable row after each intended start is at most twelve rows late, counting the start if usable. From there the first usable row at distance at least fourteen is at distance at most 26. Omitting the intermediate usable rows creates exactly one long gap. Otherwise every gap is at most thirteen. Separate bands have no vertical links between them.
* Choose the even words $`000,011,101,110`$ for these three omissions. The first bits can therefore be propagated from zero back to zero. An active nonfirst base in the band contributes the word's weight to $S$. Nothing else contributes when all such bases are off. Use the middle halves in both directions to keep the named corner ball fixed.

A site is a band and a possible active nonfirst base. Choose the horizontally sparse sublist with separations exceeding $`4R+100`$ from each other and the first base. There are order $`s^2`$ sites, since all dimensions except $s$ are fixed. All slots have fixed names, even the leaf whose attachment changes. For one site the support of changed letters lies in a rectangle of width at most eighteen and height at most $`8J+2`$. A centre's entire named induced ball is determined by its fixed radius-$`R`$ patch of cells. This includes the case when the centre itself is the reattached leaf. A path of length $R$ makes at most $R$ grid moves, and the patch specifies every edge between its selected vertices. The possible affected centres for distinct sites are disjoint.

The data for any affected centre lie within $`2R`$ of the rectangle. They do not include the first base, other bands, or another site. Only the three separated deletion windows, including one extra row for the changed floors, can give dependence on the word. Their separation exceeds $`2R`$. For **each fixed centre**, before looking at the word, its full type indicator difference for activation can depend on at most one word coordinate. The controlling coordinate may differ between centres. On the four words each coordinate takes each value twice. Thus the sum of the four responses is even in **every** type, including the types of changed leaves, tails and boundary centres. This gives the required integrality directly, without any assumption of translation symmetry of the accepting run.

For clarity about the quantifiers, the number of possibly affected names per site has a compiler-dependent upper bound, for example
$`2c(18+2R)(8J+2+2R)`$. The rooted alphabet is finite at fixed $R$. Hence there is a uniform finite bound on the number of tables of four signed integer responses. For each side and history choose a most frequent table **before** assigning any band word. Its frequency $N$ is at least a fixed positive multiple of $`s^2`$. Each band accounts for at most order $s$ entries. Assign whole unused bands to each of three words until it has at least $`N/5`$ entries, overshooting at most one band each time. The fourth word has at least $`2N/5-O(s)`$. Thus each word receives the same odd number $`M=2r+1`$ of chosen sites of order $`s^2`$, dropping excess sites. Only the table, positions and chosen bits may change with the history. The density bound is uniform.

### Why conditioning still works

Use four independent groups, each with $M$ bits. Set $`w=M/2`$. Give an individual pattern on $`a+b\le r`$ distinct bits with $a$ ones and $b$ zeros probability

```math
 \frac{\prod_{i=0}^{a-1}(w-i)\prod_{j=0}^{b-1}(w-j)}
 {\prod_{\ell=0}^{a+b-1}(M-\ell)} .
```

All factors are positive. The two extension ratios sum to one. At fewer than $r$ bits the conditional sum over all bits is
$`a+(M-a-b)(w-a)/(M-a-b)=w`$. This includes revealed bits. Each requested centre uses at most one site bit, and the choice of which bit can be made before reading any. Taking unions proves restriction consistency. Every positive pattern can be filled out arbitrarily to give a genuine balanced graph with the required names.

A ball observation may reveal less than its determining bits. Refine each positive conditioning event on at most $`r-1`$ centres by their union of determining bits. For a single additional name the same refining weights apply by restriction. Each type indicator at that name is constant or affine in one bit. Summing these individual conditional expectations by site and using the common table gives

```math
 H=H^0+\frac M2\sum_{\tau}\Delta_\tau,
 \qquad S(H)=\frac M2(0+2+2+2)=3M .
```

The same expression holds on every refinement and survives averaging. The vector is nonnegative with total $n$ by its empty expectation and is integral by the even responses. Any realizing graph has one isolate and the right number of winners because the guards are fixed and votes now depend only on rooted type. Thus it is a balanced square. It has no root failing an anchor test because all those coordinates have zero mass. Its statistic must then be even, contradicting the odd $`3M`$. Changing the geometry, the accepting history or the labelling cannot fix this discrepancy.

## Attainable counts without a global coupling

Choose an actual balanced square with its fixed winning names and select $`M=2r+1`$ disjoint pairs of noncorner tails far from the corner. Use order $`s^2`$ pairs. Each bit swaps the names of the two free ends of one pair. Both are winners. Only names move, so the histogram, winner set and corner answer are fixed.

A queried name has at most two possible positions. In a subcubic graph the union of their radius-$`R`$ balls uses at most $`B=2(3\cdot2^R-2)`$ positions. Each position carries at most one swap, including the swap controlling the centre itself. Thus level $`\lfloor r/B\rfloor`$ fits the one-group fractional law. The same union argument gives restriction consistency and actual extensions. The type contributions from the two names in a pair sum to a fixed vector whatever the swap. Under the same conditioning they use the same one-bit marginal since $`B(k-1)+1\le r`$ at this level. The other type indicators are fixed, giving the required conditional histogram.

Read one unmoved penultimate tail centre per pair. Its final neighbour's name determines the bit. For large sides all singleton and pair laws are therefore observed. In any joint distribution of answers let $Y$ count the bits equal to one. Those marginals force $`\mathbb E Y=w`$ and $`\mathbb E[Y(Y-1)]=w(w-1)`$. An independent integer witness is

```math
 \mathbb E[(Y-r)(Y-r-1)]
 = w(w-1)-2rw+r(r+1)=-1/4.
```

The integrand is nonnegative at every integer, so even an arbitrary coupling of answers is impossible. This checks the obstruction without assuming a coupling has the form of a mixture of the proposed renamings. Since $`n=2cs^2`$ and $B$ is fixed, both examples reach the stated levels despite the potentially small constant.

## Verification and limits

All thirteen printed declarations in the pinned [Names.lean](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/Names.lean) and [Sites.lean](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/Sites.lean) replayed. They check implications from the mass, sign, recurrence, spacing, parity and finite probability hypotheses. In particular `shortRelation` assumes the target bounds and `evenStack` assumes the toggle list. They do not supply the graph interpretations.

The independent [Experiments.lean](Experiments.lean) and [Glue.lean](Glue.lean) results and their hypotheses are detailed in [the recount](recount.md#replay-and-limits). [Markers.lean](Markers.lean) checks the first usable return in the division recurrence, the moment identity and the integer inequality. I used Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors. Of the 23 declarations, `integralResponse` uses `propext` alone. The declarations `signBalance`, `cancelCarries`, `evenStack`, `mass`, `projection` and `recount` add `Quot.sound`. All others also use `Classical.choice`.

[Finite checks](controls.py) use exact integers and rationals.

* I reconstructed markers from modified floor sequences and carries, recovered the links in both directions and checked 2,996 anchors across eight settings. The off and on scores were $`(0,0),(0,2),(0,2),(0,2)`$. Of 15,236 patches, 14,706 were independent of the word and the other three groups had 170, 160 and 200 members respectively. Every response sum was even. These checks use a small patch radius of four and reduced band spacing. The proof above supplies the dependency bounds for the actual $R$.
* I checked 248 profiles of conditioned bit counts and 16 coarsened answer events. I also checked all 32 exchanges of five pairs on a separate 86-vertex subcubic graph with unequal tail lengths. Its radius-two balls include an edge between boundary vertices on a five-cycle. The 121 singleton conditioning atoms preserved the histogram under the pair laws. This tests the moving-name projection on a small graph. It does not encode a compiler history.

The local graph interpretations, the movement of names and paths, support tests, geometric cost bounds and positive uniform site density are hand proofs. The check does not cover a general sentence, separately specified machine layouts or a sharper level for existence.

## Comparison and next decision

The [earlier assignment with conditional inventories](https://github.com/amcnamara/research-complexity/blob/56de23728fc9b6a6741b4c11c5933472864c59c4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-inventory/result.md) uses rejected sizes. Here the two separations use only positive tuples with balanced extensions on accepted sizes. The following sources are comparisons. No result in this review requires an external theorem as a premise beyond the assigned compiler facts.

* [Aldous and Lyons, v6, Definition 2.1](https://arxiv.org/pdf/math/0603062v6#page=10) state transport for a network law. Here there is initially only a family of bounded observations. [Siefken, v2, Proposition 3](https://arxiv.org/pdf/1410.1572v2#page=5) derives the multiplier relation for row means under its hypotheses. In the shifted-return test finite root weights replace row limits.
* [Wainwright and Jordan, Technical Report 671, Lemma 1 and Theorem 1](https://people.eecs.berkeley.edu/~jordan/papers/671.pdf#page=9) give the consistency step on a hypertree and a treewidth bound for their relaxations. This applies as a comparison after the row coordinates have been recovered. [Raghavendra and Tan, v1, PDF page 10](https://arxiv.org/pdf/1110.1064v1#page=10) impose cardinality constraints under local conditioning within an SDP. Here the upper proof can regenerate the two needed counts using only ordinary probabilities and the prescribed winner set.
* The [knapsack lecture, equation (3)](https://www.sumofsquares.org/public/lec-lowerbound-knapsack.pdf#page=2) gives the symmetric monomial moments. The bit laws above follow directly from their extension ratios. The work specific to the histogram is to keep every type count integral and make an odd statistic on a support where every realization has even statistic.

I checked the program index, the semantic search for consistent marginals and junction trees, and the offline academic index for global cardinality and the multiplier comparison. Searches of references and citations used both arXiv records and the publication identifiers for [Raghavendra and Tan](https://doi.org/10.1137/1.9781611973099.33) and [Siefken](https://doi.org/10.1017/etds.2015.118). S2AG CS v2 was dated 10 November 2026 with citing years from 2020, arXiv 316 through 25 December and Crossref links from July 2026. Local history and DOI vectors were stale. The published identifier lookups missed in the offline index, and outgoing references were incomplete. I checked primary PDFs separately. Priority is open.

**Decision.** Retain the existential test and separate the two stronger realization demands from it. A distinct test for a later review is to audit the recount with no histogram premise, retaining fixed winners and the two spare names. The issue for the size decision remains the cost of obtaining or replacing the many required laws.

## Replay

```sh
set -eo pipefail
rev=b291d19f5068e2a5bee202b845d6df31a5ffa0d4
src=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-upper
python3 -B "$here/controls.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for part in Names Sites; do
    git show "$rev:$src/$part.lean" | "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin
  done
  for part in Experiments Glue Markers; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin < "../$here/$part.lean"
  done
)
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```
