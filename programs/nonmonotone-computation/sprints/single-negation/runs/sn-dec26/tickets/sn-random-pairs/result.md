# Preserving a guard on six pairs at eight ninths

**Yes, with nine equiprobable draws.** For every specified four raw coordinates there is a common positive vector law of maximum joint size at most $`20h+88\le20B+88`$ with success at least $`8/9`$ on each pair at each pivot. In particular the mean satisfies the same bound. A universal improvement by any inverse polynomial, even in mean size, is equivalent to polynomial exact last-NOT deletion.

This is a **candidate for [reuse](../../../../../../OBLIGATIONS.md)**. The endpoint upper bound is unconditional. The equivalence above it leaves unrestricted deletion open.

## The common vector

Fix one increasing bit $`f(x)=H(x,\neg G(x))`$ with positive $H,G$ on the full $n$-cube. Count the joint $B$ binary gates including the guard, plus one shared unary NOT. Write $h$ for the binary size of $H$ treating the complement as a leaf. Every draw is one deterministic positive binary AND/OR DAG with arbitrary redesign, free inputs, constants, wires and fan-out. All gates for all outputs are paid once. The law is independent of the input and tested pair.

At a pivot $`H(x,0)=0,H(x,1)=1`$, the image replaces only the tested pair with the corresponding zero indicators of the vector. The target is equality of the supplied guard at the original and resulting words. All assignments of the remaining bits count.

[Construction (2)](construction.md#implementing-the-table-with-ordinary-positive-gates) uses frozen copies of the continuation to prevent unsafe individual moves. Only double insertions and double deletions can remain. A signed request specifies the tested pair and the relevant subset of the other two designated coordinates. It asks for a blocking one or zero at some endpoint. In [nine directed orders](support.md#nine-equal-draws), each request with nonempty label is absent once. Empty labels are safe in every order. At most one request matters at any given test. All output signals are computed before any pair is selected.

This extends the directed four-tag example suggested in the assignment to arbitrary source circuits and arbitrary pins. In particular it improves on $`5/6`$ from omitting a random pair in [the deterministic comparison](https://github.com/amcnamara/research-complexity/blob/21e4134853ff220859d9bb89e6c5089adfaff0f1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-bipartite/boundary.md). An omitted request may still succeed. Optimality of [assignment coverage alone](weights.md#optimal-retention-within-this-test) gives no lower bound on the cost of arbitrary laws.

## What a change of success would imply

For **any** original source as above, the [four-tag lift (6)](converse.md#same-success-parameter-in-both-directions) uses $`n+4`$ inputs and at most $`2B+14`$ binary gates with one NOT. For $`p=1-\varepsilon\in[8/9,1]`$, put $`q=(1-6\varepsilon)/(1-3\varepsilon)`$. Let $`Q_p`$ be the optimal vector cost at success $p$ on this lift. Let $`P_q`$ be the optimal positive predictor cost at success $q$ on the original pivots. Then

```math
Q_p\le P_q+8,\qquad P_q\le28Q_p+371.
```

Use either mean or maximum consistently. The first inequality uses [the eight-gate rule (20)](errors.md#each-predictor-is-necessary-on-a-lift-at-the-same-parameters). On an arbitrary unmodified source, [nested assignments](construction.md#two-laws) instead cost at most the prediction price plus $`20h+92`$. For the second, [the score (8)–(10)](converse.md#a-score-with-a-sharp-error-budget) works for every competing law. Low pivots require many successful ORs at singleton tag settings. High pivots bound how many opposite entries can both be one, by testing the corresponding tag pair. Seven independent positive trials recover the stated prediction probability. No second guard or simultaneous success premise is used.

| Guarantee | Consequence |
|---|---|
| $`p=8/9`$ | Nine choices at linear maximum cost. Eight or fewer force an exact atom. |
| $`p=8/9+\delta`$, $`\delta\gt0`$ | [Inequality (12)](support.md#inverse-polynomial-excess-with-no-support-restriction) gives $`P_1\le 2J(U+1)+O(J\log^2(2J))`$ from mean cost $U$, with $`J=\lceil(n+2)/\delta^2\rceil`$. |
| Bare strict improvement | [A random minterm](construction.md#a-strict-improvement-for-free-choice-of-a-tiny-gap) suffices at polynomial maximum with unrestricted support. [Ten choices](support.md#arbitrarily-small-excess-on-few-atoms) suffice for polynomial mean by rarely using an exact vector. |
| Strict improvement with polynomial support and polynomial maximum | [Inequality (13)](support.md#arbitrarily-small-excess-on-few-atoms) gives polynomial exact deletion on the original source even for arbitrarily small positive excess. |
| Prescribed weights | [The finite coverage test](weights.md) gives either the construction or a transfer with six pairs and extra isolated markers. [Fair bits](support.md#equal-weights-and-fair-bits) have an additional arithmetic constraint at the endpoint. |

Since $`P_1\le S_0(f)\le P_1+h`$, obtaining inverse polynomial excess on all lifts at polynomial mean cost would settle positive simulation of every increasing one-NOT source. Conversely broadcasting an exact positive answer suffices for perfect agreement. A lower bound ruling out such excess would require accounting for arbitrary laws and redesigned positive circuits. None follows merely from the directed orders.
## Checks

Replay from the repository root with Python 3.10 or later and Lean 4.19.0.

```sh
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-random-pairs
python3 -B "$d/table.py"
python3 -B "$d/replay.py"
(
  cd lean || exit 1
  for file in Partial Score
  do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$file.lean" || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
```

* [table.py](table.py) checks all 96 signed plans including every possible conflict, nesting of the positive assignments, the 72-entry mixture, and selected rational parameters. Each of the 36 requests is omitted eight times in that mixture.
* [replay.py](replay.py) checks the nine entries, positivity, the nesting of the two extreme rows, and the guard image directly on all 7,581 ordered monotone cofactor pairs and all 571,684 compatible four-bit triples. Of 11,246,880 pivot and pair tests, 137,808 miss exactly one entry, half at each guard value. None miss twice. This finite count concerns the constructed law. The arbitrary-pin result follows by the proof. The replay also verifies the two independent switches in (17), 240 conditional tests in (20) over all permutations, all 4,096 arrays in (8), and the majority factorization by integer coefficients.
* [Partial.lean](Partial.lean) adapts [the deterministic proof](https://github.com/amcnamara/research-complexity/blob/21e4134853ff220859d9bb89e6c5089adfaff0f1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-bipartite/Pairs.lean) to partial signed assignments. The theorem `atPivot` needs coverage only on the relevant side at the tested input, and `gatedMono` checks the positive switch between nested choices. The abstract coverage premise asks that each element of the relevant set lie in a winning sublabel of that set at the chosen endpoint. Here the set itself is of size at most two, so a retained request suffices. Empty sets satisfy that premise vacuously.
* [Score.lean](Score.lean) checks the guard implications at each individual tag site, the deterministic score bound, the two threshold inequalities and the integral margin for denominators indivisible by nine. The remaining passage from propositions to indicators, enumeration of the four assignments, distribution arguments, graph and size accounting, duality and amplification are by hand with the indicated finite checks. All printed axiom sets are contained in `propext`, `Classical.choice` and `Quot.sound`. No independent verdict is claimed.

## Predecessors and priority

* The [supervisor note](https://github.com/amcnamara/research-complexity/blob/b879df4c788acf8744e16bc2968c4342a49664b2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/2026-12-26-225846-pair-error.md) already gives both the directed example on (6) and the inverse polynomial implication by counting ordered entries. The assignment disclosed the example. I compared the published proof and reran its finite check. The score inequality (9) follows from its two bounds. The extension here implements a partially covered assignment on **any supplied source**. The other refinements include nine choices, the quantitative predictor conversion even for tiny gaps and [unequal guard errors](errors.md).
* [The three-copy comparison](https://github.com/amcnamara/research-complexity/blob/ab7ec01a3776af3f1bff4f000af7d2adc47abcc5/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/three.md) and [its support analysis](https://github.com/amcnamara/research-complexity/blob/8e3a0df5e49717a8672ba73048debb793f00112d/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/law.md) study randomized **decisions** with one NOT on a disjunction. This ticket charges joint positive outputs whose pair image must preserve one particular guard. The concentration, weighted cuts and rare exact draw techniques are shared. The assumption on target success and the tests producing the cut differ.
* [Hoeffding, Theorem 1](https://userpages.cs.umbc.edu/lomonaco/f08/643/hwk643/Hoeffding.pdf#page=3), [Batcher's sorting networks](https://doi.org/10.1145/1468075.1468121) and [Beimel and Weinreb, §2](https://www.cs.bgu.ac.il/~beimel/Papers/monoCCC.pdf#page=3) supply standard ingredients. The [related journal treatment](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=4) also describes unary carries. [Krajíček, §3](https://arxiv.org/pdf/1611.08680#page=10) allows extra oracle inputs constrained on rectangles. Here the cost includes all signal producers. [Kardeş v1, §5](https://arxiv.org/pdf/2612.00464v1#page=10) fixes savings near the logarithmic NOT budget. [Cslib Frontier's attachment](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.lean#L18-L29) permits a nonmonotone output. Neither is an assumption of this total one-NOT comparison. The external Lean source was read without rebuilding.
* **Priority remains open.** Program and shared semantic searches, academic title and citation searches and public texts covered pointwise excess, randomized monotone circuits, weighted thresholds, sorting and single negation. One broad academic text search was incomplete, so I reran title and identifier queries. The partial S2AG CS v2 snapshot dates to 10 November 2026, with citing years from 2020 and abstracts from 2018. The Crossref to arXiv data extend through July 2026 and arXiv metadata through 25 December 2026. The [conference](https://doi.org/10.1109/CCC.2005.12) and [journal](https://doi.org/10.1016/j.ipl.2005.09.008) threshold identifiers returned one and twelve incoming S2AG edges. The oracle [preprint](https://arxiv.org/abs/1611.08680) and [published DOI](https://doi.org/10.1142/S0219061318500125) resolved together with fourteen incoming S2AG edges. These queries produced no outgoing local edges. The Hoeffding DOI did not resolve locally. Local misses are inconclusive.
