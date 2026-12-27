# Can one total majority call replace any one-NOT source?

**Candidate for independent review · saving.** The universal existence question remains open. There is an unconditional **two-way criterion** that allows changing every port, gate and branch. It reduces the question to the sum of two support budgets for positive circuits. There is also a common set of inputs on which every cheap code must distinguish many patterns of its large-certificate ports. A family with an explicit total code exhibits the latter phenomenon under the earlier price premise.

[Statement for review](statement.md) · [Proof](criterion.md) · [Fixed encoders](closure.md) · [Budget calibration](gap.md) · [Patterns](patterns.md) · [Proof consequences](supports.md)

## The precise remaining decision

Use exact nonuniform binary AND and OR DAGs with unary NOT, all gates counted once, free inputs, constants, wires, depth and fan-out. Keep one increasing output on the full cube. Discard unused inputs before charging the systematic encoder. A source of size $s$ with at most one NOT has $`n\le s+1`$ used inputs. In the question, a positive map $`E(x)=(x,P(x))`$ feeds one increasing bit on **all** independent port words. It uses positive ordered branches, switching from the larger to the smaller at unweighted majority, with ties high. Count all ports and all gates including the threshold. The switch must agree with the source on the code. The two branches need no agreement with the old ones.

Equivalently, for every such one-NOT source, can we supply all of the following within **one fixed polynomial** in $`s+1`$?

1. Choose $m$ positive feature tests. Use their values on the left and their complementary values on the right. The encoder never has to compute the complements.
2. Choose two positive circuits $U,V$ on those $m$ labels and integers $`a,b\ge0`$ with $`a+b=m-1`$. For every true word, some set of at most $a$ present labels makes $U$ accept. For every false word, some set of at most $b$ absent labels makes $V$ accept. Evaluate each circuit with just the selected labels set.
3. Every accepting pair of sets within these bounds intersects, even if neither set is an actual feature vector. Count **distinct** labels in a set and all labels and gates in the price.

That equivalence follows from [(2)–(6)](criterion.md). Two extra labels carrying the branches suffice in the forward direction. For the reverse direction use the dual of the right circuit above the threshold and its OR with the left circuit below it. A fall would exhibit disjoint short supports. A positive decoder implements the threshold with majority while carrying all raw inputs. Totality holds even when the copies disagree. A fixed deficit $`d=m-1-a-b\ge0`$ gives the same polynomial criterion by a bounded number of deletion rounds. The quantitative bound allows arbitrary $d$ but pays a binomial sum through $`\lceil d/2\rceil`$.

To see the consequence for the sprint, write $W(s)$ for the maximum minimum positive size over increasing one-NOT sources of size at most $s$, and $M(s)$ for the corresponding maximum restricted to the raw-majority guard. If a universal code has price at most $`p(s+1)`$, use an optimal positive realization of the **whole independent bit** and then substitute the paid encoder. This gives

```math
M(s)\le W(s)\le p(s+1)+M(p(s+1)).
```

A numerical upper bound by itself supplies no specified encoder. A universal polynomial bound on $W$ would suffice for the construction by using the raw inputs and setting both branches to the positive answer, paying even for the redundant majority. Constants can use a spare constant port. Thus a counterexample to universal polynomial code cost would also disprove polynomial positive deletion. None of the controls here gives that counterexample.

## Three tests of the criterion

**Changing the encoder and both circuits.** [(7)–(9)](patterns.md) and [(19)–(20)](supports.md) give bounds on a common nonempty true set and a common nonempty false set. These sets precede the choice of any code or test bank under a given cap. In particular, let $h$ have positive cost $`S_0(h)\gt0`$ on $n$ bits. Replace its bits by ORs of row ANDs on disjoint arrays of $u$ rows and $v$ columns, $`u,v\ge32`$. This can also be a restriction of the actual target. Retain the ports whose worst zero and one certificates are at most $`u/16,v/16`$ on that restriction. Group the rest by equality as functions there. For any code costing at most $t$, any one pattern of the groups has probability at most

```math
\epsilon=16(t+1)(1+n\ln(2uv))/S_0(h)
```

on each set. The same bound holds for a pattern that still certifies the correct answer after dropping some available groups and holding the retained bits fixed. With $k$ groups, the fraction admitting a certificate omitting at least $j$ available groups is at most $`2^{k-j}\epsilon`$. The statement for all enabled short proofs uses cap (19) and allows both circuits to change. Exceptional inputs can depend on the system.

For the quantitative family use [the earlier price (1)](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/price.md#statement) with its [selected-host premise](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L107). See also the [review of the fixed-budget comparison](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md) and [build record](https://github.com/amcnamara/research-complexity/blob/ffae9cd401d69024dd71ee27d32d163ac8db9d04/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md). Along an unbounded sequence there are $`N=\Theta(s)`$ inputs, an $`O(s)`$ one-NOT source and a genuine $`s^{1+o(1)}`$ total code using different large-certificate functions. For fixed $`1\le\alpha\lt2`$, **every** code of price $`s^{\alpha+o(1)}`$ needs at least $`(2-\alpha-o(1))\log_2 s`$ distinct functions on the near-square restriction with a certificate of size $`N^{1/2-o(1)}`$ somewhere. Repetitions do not increase this count. Near the lower bound on the count almost every tested input needs nearly all its available groups. The actual upper construction need not attain the minimum count.

**Changing branches on a specified code.** [(13)–(18)](closure.md) relate arbitrary completion on the original ports to a positive map fixing a larger code and preserving majority everywhere. Equivalently one can give positive constraints on each side and check order on their admitted words. There is an exact test without size bounds on low unions and high intersections. Adding both branch tags as in (17) makes this semantic test automatic. On the repeated-guard code, pricing the map still controls the cost of a positive rewrite. This isolates the price missing from a purely semantic extension argument.

**Relaxing the budget sum.** [(10)–(12)](gap.md) show that every increasing bit with an ordinary circuit already has the intersection property at deficit $`n-1`$ and linear overhead. Two matching boards on selected degree-three hosts require linear deficit with linear labels and polynomial gate count under the cited lower bound, even with arbitrary tests. Those examples already require expensive one-NOT sources. They test the criterion outside the hypothesis of the universal question.

## Dependencies and priority

* [The repeated-guard control (11)–(12)](https://github.com/amcnamara/research-complexity/blob/8d5ea33795ebe3bda2521db72a8e184f67781e72/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-majority/controls.md) separates agreement on the code from total extension. The decoder in (6) uses the earlier [projection construction](https://github.com/amcnamara/research-complexity/blob/f58f52fcf891c10e613f490d27153018a5a28f02/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-tribes/transfer.md#when-can-the-guard-itself-be-recovered). [The two-map test (9)–(11)](https://github.com/amcnamara/research-complexity/blob/540f51dee3a28e919e3f5892e972c37f94a5cfd5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-unfold/lift.md#what-a-retraction-would-force) explains why demanding recovery of the original variables and guard constrains the projection. Here (5) first constructs a different total bit and uses projection only for its integer threshold.
* [The supervisor's deletion and covering argument](https://github.com/amcnamara/research-complexity/blob/3f87b2fd16da787a58a870a875232ecea4340871/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/majority.md) supplies the bounded-excess idea and the greedy step. [The earlier array comparison (21)–(22)](https://github.com/amcnamara/research-complexity/blob/ab90b056fcf6bedc13bbb690bac801c51a3add12/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-cells/ports.md) supplies the adaptive tree bound. [The earlier exceptional-wire sum (26)](https://github.com/amcnamara/research-complexity/blob/ab90b056fcf6bedc13bbb690bac801c51a3add12/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-cells/history.md#a-few-unrestricted-inputs-to-the-comparison) already gives a cost exponential in the number of unrestricted wires. The additional comparison here tests individual patterns and whole intervals of supports on common sets, charging the logarithm of the number of possible endpoints. The actual total code uses unrestricted ports.
* [The fixed producer example](https://github.com/amcnamara/research-complexity/blob/6580a1b5648c458f2513fa2e3244e467e70046e0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/construction.md) changes the accepted proof language while retaining the producer. This criterion allows two new producers and tests all their short supports, with no rectangle hypothesis. [Jukna and Lingas on negation width](https://www.sciencedirect.com/science/article/pii/S0022000022000411) measure negative literals extending prime implicants in a formal DNF. Here both circuits are positive, the labels are auxiliary tests and the two support bounds are coupled by the size of the common alphabet. [Cruz on disjoint OR](https://eccc.weizmann.ac.il/report/2026/361/download/) supplies the extraction used in the calibration, also proved directly there. No priority claim is made for the criterion or these comparisons. The scoped index and primary-source comparison are leads for a separate novelty review.

## Verification and replay

From the repository root run the following commands.

```sh
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code
for f in checks patterns gap closure supports
do
  python3 -B "$d/$f.py" || exit 1
done
node graph/github_math.cjs "$d"/*.md
(
  cd lean || exit 1
  for f in Cross Patterns Repair
  do
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
```

* [Core checks](checks.py) found 3,554 total and 4,195 falling ordered branch pairs on three and four ports. Checked 56,200 tagged code points, 266,616 intersecting circuit and budget cases with 547,354 splits through four labels, and 200,996 independent port words with 1,527,620 inclusion edges in the small projection tests.
* [Patterns](patterns.py) checked 116,640 fixed settings, with 63,636 unmasked discrepancies, 16,382 sorting inputs through length 13 and 49,152 output checks off and on the code. [Grouped supports](supports.py) checked 46,988 covered grouped words through three labels, including 13,220 with repetitions.
* [Budget checks](gap.py) tested 2,407 increasing and 1,091 falling cases through three inputs, 530 small boards and 262,404 paired inputs. [Completion checks](closure.py) tested 8,039 positive lists, 34,476 promises with an increasing switched answer, 412 failures of the initial union and intersection test, and 14,294 pairs of switches. The two tags repaired semantic compatibility in all these promise tests.
* Lean 4.19.0 accepted [Cross](Cross.lean), [Patterns](Patterns.lean) and [Repair](Repair.lean) under the flags above. The 24 printed axiom lists use at most `propext`, `Classical.choice` and `Quot.sound`. Coverage includes the extra label witnesses and intersection, pruning, totality and correctness of (5), the one-sided masks, finite shrinking for a rational residual bound, endpoint recovery, finite height iteration given progress, branch update and count margins. Use a duplicate-free complete label enumeration in Cross. For shrinking, the largest residual fraction in the finite greedy procedure is rational. Circuit accounting, the connection of the abstract lemmas to concrete DAGs, asymptotic estimates, construction of the arrays, matching inputs and the interval counts are hand arguments. The external dependency was not rebuilt here.

**Next decision.** Review the [statement](statement.md) separately. The open implication is to obtain the coupled support budgets from a one-NOT source, or to exclude every polynomial choice of test bank and both positive circuits for a single suitable family. The existence of a growing-deficit system, the price of a repair on a particular encoding and the common pattern bounds do not decide that implication. The standing of the saving obligation is unchanged.
