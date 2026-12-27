# Logarithmic start counts in every fixed integer base

**Candidate for symmetry.** Yes for base four. The same equivalence holds for **every fixed integer** $`r\ge2`$. Compare existence of algorithms for the following two questions.

* Given an ordinary two-variable first-order sentence $\theta$ using only equality, adjacency and a first-point singleton $F$, and a unary bound $`1^U`$, is there **one** labelled simple graph $G$ of some size $`1\le n\le U`$ such that
  $`\min(b_G,n-b_G)\ge\lceil\log_r(n+1)\rceil`$?
  Here $`b_G`$ counts the distinct vertices $v$ at which $\theta$ holds with $`F=\{v\}`$.
* Given a least fixed-point sentence $\chi$ over a finite relational vocabulary with an auxiliary linear order and a unary bound $`1^J`$, is its answer independent of that order on **every** structure of size through $J$? The two evaluations in a disagreement use identical relation tables.

Each question requires one deterministic computable algorithm, polynomial in the unary input length for each fixed description. The degree and constants need not be computably bounded in the description. An algorithm for either question gives one for the other. The constructions are effective also with $r$ supplied as part of the fixed description. They leave the existence of such algorithms open.

## The encoding change

The [binary construction](../logic-synth-minority/result.md) at `f38bdbf0abce50027f38075eff4eb6259878de41` cannot simply be used unchanged. Its 511-point one-level example has eight bonus starts without a working selector, enough at base four. The [population proof](levels.md) uses the selector itself and $`\lceil\log_2 r\rceil-1`$ private neighbors to read all bits of a digit at one start. The high-bit test can rebind the first variable inside a unary formula on the neighbor. For each structural place per level we omit one zero word in a separate copy role. This pays for the extra vertices exactly.

With $d$ fixed bonus starts and $m$ passing selectors, qualification forces

```math
 r^{d+m}+\#\{\text{failed selectors}\}\le n+1\le r^{d+m}.
```

The left inequality counts extensions from every earlier passing level even when intermediate levels fail. Equality leaves no failed selectors, missing addresses or extra representatives. Each of the two axes of a computation now has one digit at every second selector. The [grid proof and ordinary compiler](grid.md) give a fixed sentence $`\theta_{r,M}`$ per blank one-sided nondeterministic machine $M$, with the exact equivalence

```math
 \begin{aligned}
 &\text{a qualifying graph exists at size }n\\[0pt]
 &\qquad\iff \exists a\ge1\quad n=r^{d+2a}-1
    \ \land\ M\text{ accepts by time }r^a-1 .
 \end{aligned}
```

Here $a$ is integral and $`d\ge3`$ depends only on $r$ and the finite tile alphabet. No computation on the size bound is required to produce the sentence.

## From a graph detector to full inspection

Fix $r$ and suppose the first algorithm exists. Compile $\chi$ to a blank machine $M$ guessing a positive $j$ in unary, the relation tables on $`\{1,\ldots,j\}`$ and two permutations. Validate the permutations and accept exactly if $\chi$ disagrees on the two orders of the guessed structure. An infinite length guess never accepts. Every finite witness has an accepting branch.

Compute an increasing polynomial $`P_\chi(j)\ge1`$ bounding the number of transitions through the decision on every branch finishing the guess of $j$. The table lengths are sums of fixed powers of $j$. Even permutation matrices with row and column checks cost polynomial time. For the recursive evaluator, charge full table scans for lookups, multiply by the domain size for each first-order quantifier, and for a positive fixed point of arity $s$ allow $`j^s`$ strict increases and a final equality test. Recompute all $`j^s`$ entries at each iteration. Multiply the costs of nested evaluations. Storing tape tracks and sweeping the used interval per step gives a one-sided simulation with at most quadratic overhead up to effective machine constants. These recurrences provide a clock for the **evaluator**. Neither assumed decision algorithm needs to supply its degree.

Construct the machine, clock, tiles and ordinary graph sentence independently of $J$. Charge decoding, construction, all copies in the expanded syntax and writing it to the detector input. Their total is a computable constant for fixed $`\chi,r`$, even for the [very large expansions](grid.md#ordinary-syntax-and-cost). There is no advice or shared-subformula input assumption.

If $`J=0`$, return invariance. The empty domain has only one order. Otherwise choose the unique $`a\ge1`$ with

```math
 r^{a-1}\lt P_\chi(J)+1\le r^a,\qquad
 N=r^{d+2a}-1\lt r^{d+2}(P_\chi(J)+1)^2 .
```

Multiply integers until the first sufficient power. Charge all arithmetic and writing $`1^N`$, polynomial in $J$ for this description. Ask the detector once on $`\theta_{r,M},1^N`$. Its running time is polynomial in $N$ for this single fixed sentence, hence polynomial in $J$.

1. A disagreement through $J$ yields acceptance within $`r^a-1`$ transitions. The size $N$ **itself** then works. A negative detector answer proves invariance through $J$.
2. A positive answer gives a disagreement somewhere, possibly later than $J$. In this case deterministically enumerate sizes from one through $J$, checking every structure and order pair at each size, stopping at the first disagreement. Return invariance exactly if the scan finds none.

For example, asking whether the first point belongs to a unary relation allows a first disagreement at size two. The bound one must still return invariance. An evaluator clock with a sufficiently generous constant can fit the size-two accepting branch even into the rounded query at one.

If $\chi$ is globally invariant, step 2 is never entered. Otherwise let $`j_*`$ be its first failing size. The scan stops by $`\min(J,j_*)`$, so apart from polynomial unary handling its cost is at most a fixed finite sum

```math
 \sum_{j=1}^{j_*} 2^{\sum_R j^{\mathrm{arity}(R)}}(j!)^2\,p_\chi(j),
```

where $R$ ranges over the input relations and $`p_\chi`$ includes generation and deterministic evaluation of a pair. The algorithm never needs $`j_*`$ as input. This is a decision procedure using a preliminary query and a guarded scan. The rounded query alone can give the wrong bit.

## From full inspection to the graph detector

Now suppose the inspector exists. Compile any $\theta$ into an ordered least fixed-point sentence over one binary input relation. Guard it by a positive domain, symmetry and irreflexivity. Replace every $`F(t)`$ by $`t=z`$ with a fresh free variable $z$ to obtain an order-independent unary predicate $`B(z)`$. For each of $`X=B`$ and $`X=\neg B`$ perform the following test.

Use zero-based ranks in the auxiliary order. Minimum and immediate successor are first-order definable. Define truncated addition by a positive least fixed point on triples, seeding $`(v,0,v)`$ for every $v$ and advancing the last two coordinates simultaneously by one. This gives $`(v,u,v+u)`$ exactly when the sum is a rank. For each $w$ start an accumulator at $w$. Repeat $`r-1`$ times the operation of adding $w$ and then taking the successor. The resulting fixed formula defines the partial map

```math
 w\longmapsto r(w+1)-1
```

exactly when the image is below $n$, because every intermediate rank is at most the final one. This map is defined before the next fixed point.

Seed a pair relation with the first $X$-point and rank zero, if there is such a point. Close by a positive least fixed point under simultaneous next $X$-point and application of the map. Test whether **some reached pair has no rank image**. This test does not require a further $X$-point. The $i$-th $X$-point, one-based, reaches rank $`r^{i-1}-1`$ while available. A failed image means $`r^i-1\ge n`$. Consequently the test is equivalent to

```math
 n+1\le r^{|X|},
```

including the failure at $`|X|=0`$. It depends only on the count.

Conjoin the guard, both tests and membership of the least point in $B$. On a qualifying graph both signs occur, so one order of each answer exists. Conversely a disagreement implies that the guard and both order-independent tests hold on this very graph. Use the inspector with the **same** unary bound and complement its answer. At bound zero the graph answer is false. Charge all renaming, fixed repetitions, formula copying, input writing and inspection. The compiled description is fixed for $`\theta,r`$, and its inspection cost is polynomial in $U$.

## Comparison and open decisions

The [binary result](../logic-synth-minority/result.md) supplies the earlier extension argument, blank computation grid and scan. The [common guide layout](../logic-symmetry-balance/stars.md#one-partition-on-the-whole-graph) is from `2504539b0fd5839747ceb0fd45f75c076a105dd6`. The changes here are the digit channels, the matching population offsets, the test for a constant digit along any selected axis and the two size calculations for arbitrary integer bases. In particular the threshold can have arbitrarily small **fixed** positive leading coefficients $`1/\log_2 r`$ along this family. Each such threshold is outside the $`o(\log(n+1))`$ hypothesis of the [sublogarithmic inclusive algorithm](../logic-synth-minority/small.md). The property being decided changes with the threshold, so one cannot infer reductions between decision problems just by comparing the functions pointwise.

* [Chen and Flum, Definitions 5(b) and 6, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) ([ICALP](https://doi.org/10.1007/978-3-642-14162-1_27)) give the endpoint. Inspecting first and then evaluating in one order decides their bounded model checking problem. Conversely, model check the sentence and its negation on a structure of the bound size with all relations empty, and take the disjunction. Both operations cost polynomial time for each fixed description. Thus the equivalence reaches existence of a p-optimal proof system for tautologies. Their [Lemma 17](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=9) also exploits finite first failures under a different clock hypothesis. The graph reduction uses no computable exponent.
* [Kopczyński and Tan, v4, Corollary 2.2](https://arxiv.org/pdf/1304.0829v4#page=4) ([journal](https://doi.org/10.1137/130943625)) give semilinear spectra for fixed two-variable sentences with counting. The stationary accepting machine here has all sizes $`r^{d+2a}-1`$ for $`a\ge1`$ and no others. Its unbounded gaps preclude an infinite ultimately periodic spectrum. The growing number of successful evaluations is an **external** requirement on a shared graph.
* [Bednarczyk and Grange, Theorem 3.7](https://lmcs.episciences.org/15442/pdf#page=8) classify ordinary two-variable order invariance, where one disagreeing pair suffices. [Bednarczyk, Orłowska, Pacanowska and Tan, Theorem 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol213-fsttcs2021/LIPIcs.FSTTCS.2021.36/LIPIcs.FSTTCS.2021.36.pdf#page=8) prove undecidability of finite satisfiability with global percentage quantifiers even at exact half. Those formulas can make internal percentage tests. Here each individual evaluation uses only ordinary quantifiers, and the question is bounded.

Search on 27 December 2026 included the program and historical semantic indexes for two-variable first points, logarithmic start thresholds and prefixes, title searches for two-variable quantifiers, and reference and citation checks under available preprint and publication identifiers. The local collections reported arXiv changes through 25 December 2026, S2AG CS dated 10 November 2026 with citing years from 2020, and Crossref-to-arXiv links from July 2026. Some local vectors were stale, the FSTTCS DOI did not resolve locally and the ICALP record lacked outgoing references. The locators above use the linked primary copies. Editions have not all been collated. **Priority and independent review remain open.**

For review, try to share a channel between two passing selectors, or reuse a high-bit witness across incompatible earlier prefixes. Check that the reverse rank test detects overflow even on the very last marked point. A distinct next question is the base $`\sqrt{2}`$, requiring $`\lceil2\log_2(n+1)\rceil`$ starts of each sign. Pairing starts for a single binary digit would require a new population argument when only one of the pair passes. This is outside the integer-base result. An exact-size graph detector would suffice in the first direction by querying $N$ alone. Obtaining such a detector from inclusive inspection remains open here.

## Verification and replay

Run from the repository root.

```sh
set -e
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-radix
for file in syntax language controls timing
do
  python3 -B "$p/$file.py"
done
for file in Levels Carry Horizon
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$p/$file.lean")
done
node graph/github_math.cjs "$p"/*.md
```

* The [graph controls](grid.md#verification-scope) evaluate the generated unary subterms on particular labelled graphs up to 65,535 points. They test valid and faulty layouts and both branches of a moving example. These measurements neither enumerate all graphs nor materialize the enormous flat formulas.
* [timing.py](timing.py) checked bases 2 through 16. It passed 1,178,365 rank comparisons, including adjacent powers, plus all orders and sign subsets through size six. It used grid bounds immediately below, at and above the admissible sizes. For each possible subset of failing sizes from one through ten, a synthetic hit at $j$ costs $`(j+2)^2`$ steps. Across 168,960 queries including horizon zero, the scan corrected 8,260 positive overshoots. Dropping just one point from the rounded query would miss 15,345 tests at a first failure.
* [Levels.lean](Levels.lean) verifies conditional prefix coverage and exact population arithmetic. [Carry.lean](Carry.lean) verifies successor and rank arithmetic. [Horizon.lean](Horizon.lean) proves existence of the rounding exponent, the unary bound, the exact deadline given the spectrum and persistence, and correctness and bounded visits of the triggered scan given its two implications. It refines the [earlier scan argument](../logic-synth-minority/Bounds.lean) by specifying each visited size. Lean 4.19.0 reports `propext` and `Quot.sound` with `Classical.choice` also used in some proofs. The formula and graph interpretations, computation encoding, compiler and runtime analysis are hand proofs.
