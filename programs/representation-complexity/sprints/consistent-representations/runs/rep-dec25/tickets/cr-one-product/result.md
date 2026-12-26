# One missing product and the cost of changing the guard

**Candidate for the transfer obligation.** The main result is an equivalence. A polynomial reduction preserving the same total function from arbitrary increasing one-NOT circuits to polynomial-width default proof tables **would already imply polynomial removal of one NOT**, without first learning how to repair the missing product. This remains true with any number of misses allowed at the destination.

For the restricted removal question itself, the exact remaining issue is stability after identifying disjoint pairs of input bits. [Equations (21)–(24)](pairs.md) give both directions and the size accounting. I have neither a universal polynomial repair nor a counterexample to it. No universal reduction is claimed.

## Two different decisions

Fix a deterministic increasing single output on the full Boolean cube. Count all $B$ binary AND/OR gates, including the positive input of the single NOT. Inputs, constants, depth and fan-out are unrestricted. One complemented signal drives every use. Use the frozen high cofactor as producer and accept its proofs exactly when their raw support makes the guard zero. The width $w$ bounds the chosen prime row or column tables across all uses. Count missed prime parent columns on physical gates. The positive minimum $`B_0(f)`$ permits complete redesign. All size claims are nonuniform.

**Restricted removal.** A polynomial bound in $`B+w+1`$ with one missing query is equivalent to the following statement. After identifying disjoint pairs of raw inputs of such a source, its new answer still admits some one-NOT implementation of polynomial full cost with polynomial-width default matrices. For this latter condition even arbitrary all-one rectangle covers and unlimited misses suffice. It is enough to test a specific identification in which each member of a pair is read once.

In [the construction](pairs.md#before-identifying-the-pairs) the input labels to the two banks are initially separate. Every old proof activates exactly its own logical inputs. This preserves the tables and introduces no new miss. After identification, a low proof on a maximal independent orientation must include every marker. Classifying the markers on the inside of a balanced occurrence preserves all markers on crossed proofs. Any low conflict would let the positive high cofactor compute the original function on a subcube. If none exists, the crossed proofs must respect the graph, forcing large width unless the positive low cofactor already works on an independent orientation. The argument uses the **new** guard throughout, so changing it cannot evade the dichotomy.

**Reduction preserving the function.** Start instead with any increasing one-NOT $f$. Construct the identified function directly. With linear nonuniform overhead, any implementation of this lifted answer with binary cost $`B'`$ and width $`w'`$ satisfies $`B_0(f)\le B'`$ or $`B'w'\ge 2^{\Omega(B+1)}`$, with the explicit margin in (23). Thus a polynomial reduction with even subexponential width in the supplied size would transfer its size exponent to positive circuits for arbitrary $f$. Conversely polynomial removal gives the size reduction with zero misses. [The exact-one caveat](onepair.md#exactly-one-versus-at-most-one) handles the literal reading. A compulsory miss is impossible for conjunction. For any nonconstant answer with a true word omitting $17$ inputs, an available positive implementation can be padded to force one miss at width four. This padding is redundant.

[The second proof](lift.md) uses colored pairs and an explicit grid. It projects a copy of $f$ below any sufficiently large conflict, without classifying repeated markers. [The shorter marker construction](pairs.md) also gives a randomized extraction from the actual rewrite. With high probability over construction, the extracted positive circuit is correct simultaneously on the whole cube. The existence of a rewrite and the time to find one remain separate.

**Quantitative consequence with an imported premise.** [The price comparison](price.md) and [its linear version](pairs.md#quantitative-comparison-and-checks) give increasing functions on $l$ bits with one-NOT source size $`S=\Theta(l)`$. Every equivalent one-NOT source with default width $`2^{o(l)}`$ costs at least $`B_0(F)-O(S)`$, where $`B_0(F)\ge S^{2-o(1)}`$. This allows any new guard and all missed joins. It does not produce a superpolynomial gap on an already narrow source. Only this consequence imports the published near-quadratic one-NOT lower bound, through [SHARE (4)–(5)](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/price.md) at `9401024dc145c8eca7328190b2ed31e306896355` and the [separate check](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md) at `05f3ab61e48a1b7f2d13c730c6dfb838bf67d134`. I checked the statement of the [external host theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L82-L94) used there. Its Lean development was not rebuilt here.

## What changed in the prediction

I expected the paid dual to work on the earlier antichain and to fail directly on overlapping supports. I leaned toward reducing unrestricted removal by tagging a single product. The first two tests succeeded. The reduction now faces the full unrestricted positive-size question by (22), even before one asks how to repair a join.

| Test | Result and boundary |
|---|---|
| [Paid guard and unequal supports](masks.md) | On the earlier antichain the dual reads exact complements on the required inputs at cost at most $`(n+3)B+2`$. In general the missing bit is one existential query used everywhere. Fixed masks work exactly under test (4) on the required false inputs. With shared raw labels and unequal supports, ordinary deletion needs $`2k(r-1)+1`$ rounds while logical masks work in one. |
| [Conditioning on prime probes](pools.md) | At width $2k$, a positive combination of masked child calls with a successful proof using at most $k$ distinct demanded positions needs $`\binom{2h}{h-1}`$ different side and mask pairs on the example. With $`k+1`$ positions empty masks suffice. This restricts access to the child, not the positive minimum. |
| [Weight switch and repeated labels](overlap.md) | The threshold repair (7)–(9) permits an unbounded total of guaranteed cross-overlaps with bounded local guarantees and bounded excess to test. On a majority example the supplied proof prices need $`2^r`$ vectors, deletion takes $`r+1`$ rounds and testing one extra common label suffices. |
| [Just one identification](onepair.md) | Starting with one forced miss, tying one pair can force exponential total rectangle count for **every** producer keeping a specified guard. Deleting one guard OR alone preserves the full answer and restores width four with one miss. This rules out proving stability by freezing the guard. |

The pinned starting point is [the previous repair price (14)–(19)](../cr-common-wire/price.md) at `d0df0b59d09178c47b79b656cfde1475f31d56b6`. Its large example already charged an expensive guard to the supplied size. The [receiving report](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-082058-hour-04.md#receiving-verdict-on-the-representation-transfer) at `fc6cb3d241e44843ce4e99409f71c15058569e6d` adopted that previous result as sufficient for reuse. That verdict does not check this extension.

## Attribution and scope of the search

* [Bova, Capelli, Mengel and Slivovsky, Corollary 2 and Theorem 4](https://arxiv.org/pdf/1411.1995#page=9) give the vertex-cover counting bound and the expander obstruction for decomposable negation normal forms. The avoidance factor in the cut proof is the independent-set version of that count. [CHAIN's balanced occurrence and omitted-vertex argument](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-proof/cut.md) at `e84b7f233eb5c8a06067605e922d981b98f71bc9` handles arbitrary overlap for a fixed guard and more general languages with limited overlap. The candidate step here forces the needed property for a **redesigned** guard by embedding another copy of the original function in conflicts. The lift, the identification equivalence and the quantitative implications use this step.
* [Carme et al., Definition 2 and Theorem 2](https://arxiv.org/pdf/cs/0609015#page=7) give the prime bottom-up residual construction. [Jukna, Theorem 2](https://arxiv.org/pdf/2012.10976#page=7) characterizes a positive replacement by erasing negative literals under an implicant condition. [Kardeş, Lemma 5.1](https://arxiv.org/pdf/2612.00464#page=10) gives positive simulation on a clipped interval with a cost depending on the number of layers. The present question permits arbitrary pivotal sets and charges the whole guard.
* The deletion and price tests adapt [SHARE (7)](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/restriction.md) and [SHARE (10)–(11)](../../../../../../../nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/weights.md) at the same SHARE pin. [Jukna on Boolean read parameters](https://arxiv.org/pdf/2207.08701#page=3) supplies relevant occurrence and cost background. The controlled mask comparison and the credit for guaranteed overlaps concern the single missing query.
* Discovery included the shared program and semantic indexes, the offline academic graph and primary sources on negation budgets, residual automata, hazard-free simulation, rectangle covers and expansion. I checked preprint and available publication identifiers, including the residual and hazard-free papers. The local graph has partial November 2026 S2AG computer-science coverage with citing years from 2020, a July 2026 Crossref mapping and arXiv updates through December 25. Some vector indexes were stale. The graph uses different titles for the expander paper, some records lack references and I could not verify the full [Sung and Tanaka paper](https://doi.org/10.1016/S0020-0190%2801%2900264-2) from the returned text. I use no inference from that paper. Priority remains open.

## Reproduction

Run in this directory with the sibling `cr-common-wire` helpers available.

```sh
for source in groups.py pools.py overlap.py lift.py pairs.py onepair.py
do
  python3 -B "$source" || exit 1
done
```

The tests cover the small logical profiles, selected raw words and deletion depths, pool mask counts, majority price incompatibility, small cuts, conflict projections and before-and-after table counts. They do not certify the asymptotic claims. The source files are [groups](groups.py), [pools](pools.py), [overlap](overlap.py), [lift](lift.py), [pairs](pairs.py) and [one pair](onepair.py).

From the repository root use the pinned Lean toolchain.

```sh
cd lean || exit 1
for source in ../programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/*.lean
do
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$source" || exit 1
done
```

Lean 4.19.0 checked [the mask injection](Masks.lean), [five implications of the colored lift](Lift.lean) and [six implications for the paired inputs](Pairs.lean). The low-conflict implication in `Lift` and the necessity, splice and high-edge lemmas in `Pairs` print no axioms. The others use subsets of `propext`, `Classical.choice` and `Quot.sound`. Circuit translations, table counts, graph constructions, probability, costs and asymptotic arguments are hand proofs. Independent review of these new results is outstanding.

**Next decision for transfer.** Test whether the post-identification function (21) always has a cheap implementation with narrow default matrices when the original source has one missed query. Changing the guard is essential to that test. A review can first attack the preservation of the old columns before tying and the claim that every splice used in (22) retains a full bank. Neither local price failures nor the imported near-quadratic lower bound decide the remaining polynomial question.
