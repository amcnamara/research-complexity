# Can every positive guard be replaced by raw majority?

**COMPOSITION · [saving](../../../../../../OBLIGATIONS.md) · candidate.** A common reduction with access to the two branches by evaluation fails, even allowing a succession of total majority calls with arbitrary positive encodings. The unrestricted size comparison remains open.

Use exact single increasing outputs on the full cube. Charge binary AND, binary OR and unary NOT once per gate including input complements and the computation of every threshold. Allow nonuniform redesign, unrestricted depth, sharing and fan-out, with constants and wires free. Write $`S_j`$ for minimum size at NOT allowance $j$. Over all input lengths, let $`W(s)`$ maximize $`S_0`$ subject to $`S_1\le s`$. Define $`M(s)`$ similarly with the only permitted NOT on unweighted majority of all raw bits, accepting ties.

## What changed

* **Common construction ruled out.** Read the [statement without the proof](statement.md) for the exact interface. The [proof](proof.md) gives positive guards on $`n=2^{15}d^7`$ bits and targets of size $`O(n^2)`$. Any common construction needs more than $`2^{d/32}`$ units for large $d$. The units are evaluations of the two frozen branches, calls and their input arities, combined. Inside each call even an arbitrary fixed affine threshold can be complemented. Positive maps are free and can reuse every earlier output. Each call must be increasing on all independent arguments for each target. The lower bound still holds at any fixed pointwise advantage over guessing. No graph lower bound is used.
* **Why off-code freedom does not repair this strategy.** The output on a point between two codes is forced from below in one run and from above in the other. To compare arbitrary port maps, including ones that change with the target, interpolate each port by a narrow DNF between sparse lower and dense upper endpoints. Whole groups of comparable intermediate points then force a threshold to classify parity after a random restriction. The proof uses one global exceptional set so the number of successive calls can grow.
* **Choosing a construction from the source.** The first example needs just one bit from the description. The [larger family](advice.md) uses $`N=n+2b`$ inputs with $`b=\lfloor d/256\rfloor`$ independent row types, one guard and still one increasing answer. With the same cost cap per construction, selecting a fixed menu entry for each source before any random draw needs exactly $b$ bits, even for any fixed pointwise advantage. If the public draw supplies the menu and selection follows the draw but precedes the input, the optimal log menu size at fixed pointwise error $`0\lt e\lt 1/2`$ is $`b(1-H_2(e))+O_e(\log(b+1))`$, where $`H_2`$ is binary entropy. First differences isolate one pair of rows. A prediction from the true prefix gives the lower bound and a randomly masked and permuted covering code gives the upper bound.
* **Unrestricted completions of a particular code.** [Equations (11)–(12)](controls.md#one-promised-call-suffices) show that repeating the guard on new wires solves the promised version. For **any** total increasing completion of majority-source size $t$ on those ports, even one chosen after inspecting every gate of the original source of size $s$, there is already a positive rewrite of size at most $`s+2t+1`$. Small covers of the low or high images give analogous bounds. This part allows target-dependent wiring.
* **Positive transfer.** On the region where the branches disagree, cover the true points by positive tests and the false points by failures of positive tests. If every resulting cell admits a small integer threshold for the guard, [equation (13)](controls.md#a-positive-result-for-different-thresholds-on-different-parts-of-the-input) gives a bound linear in $M$ at a larger size. It pays for all the tests, projections, copies and gates. The paired-selector example has no single affine threshold even on this region and preserves any given expensive majority example by restriction.
* **First missing step.** A construction depending on the branch **descriptions** could evade the lower bound. Indeed the two target types used here are small ANDs or ORs when their defining sets are known. No bound on the costs of the required cells for arbitrary shared guards is proved. The conclusion leaves undecided whether for some polynomial $p$ and absolute constant $c$,

```math
W(s)\le p(s)(1+M(p(s)))^c .
```

If this held then $`M\le W`$ would give equivalence of polynomial bounds. By [the earlier reduction](https://github.com/amcnamara/research-complexity/blob/14cb91265d4d4f988b0780453199bda4ee8e4cff/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-first-crossing/reduction.md#linear-sources-suffice-for-the-universal-question) and [its independent check](https://github.com/amcnamara/research-complexity/blob/27f7d4366325376f7429d0f3d2cd3034474b99c3/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-adjacent/review.md), a positive polynomial answer for raw majority would then suffice uniformly for every adjacent deletion. The earlier equivalence is counted once. This ticket proves no universal simulation, separation in unrestricted size or growing saving.

## Using the new comparison on each cell

The [two correction lists](https://github.com/amcnamara/research-complexity/blob/4509bf5d9d83b249ee5598e3735b54f6e7abb2dd/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-prior/cover.md#a-sufficient-condition) from SYNTH weaken the agreement condition of (13). The following consequence combines them with the grid. Keep the masks and bounds from (13), and allow up to $k$ words in total **per cell**, with their choices depending on both branches. In the part of $S$ passing $`P_i`$ and failing $`Q_j`$, require the following.

* At each point with $`G=1,T_{ij}=0`$, some listed high word $z$ with $`G(z)=1`$ is contained in the point.
* At each point with $`G=0,T_{ij}=1`$, some listed low word $w$ with $`G(w)=0`$ contains the point.

Write $T$ for this cell's threshold. Correct the **original** frozen branches for this cell before applying its masks. With unions and intersections on supports, take

```math
L_{ij}(x)=A(x)\lor\bigvee_w B(x\cap w),\qquad
U_{ij}(x)=B(x)\land\bigwedge_z A(x\cup z).
```

For a deletion the added term equals $`f(x\cap w)`$, and for an insertion the test equals $`f(x\cup z)`$. Thus
$`A\le L_{ij}\le f\le U_{ij}\le B`$.
A low word covering a point makes the deletion exact there. A high word contained in a point makes the insertion exact. At a true point missed by $`L_{ij}`$ on the cell, $G$ must be low and $T$ must still be low. At a false point passing $`U_{ij}`$ on the cell, $G$ must be high and $T$ must still be high. Off $S$ the bounds agree. Hence on the entire cube

```math
Q_j\lor(P_i\land f)=
Q_j\lor\Big(P_i\land\big(L_{ij}\lor(U_{ij}\land\neg T)\big)\Big).
```

Use the decoder and recovery of (13) unchanged. Intersections and unions with fixed words cost only wire substitutions. There are at most $`k+2`$ frozen copies of size at most $`s-1`$, at most $k$ extra binary gates to combine them, and one copy of the masks at cost at most $v$ per target. Thus (13) holds with

```math
u=2r^2+4r+(k+2)s+v+5 .
\qquad (17)
```

The constants here assume a source using a NOT, as in (13). A positive source already costs at most $s$. This argument never asks that one threshold or one pair of lists work across cells. The remaining question is whether all sources admit polynomial bounds on the mask counts, their cost, the total threshold weights and the list lengths per cell.

## Verification

From this ticket directory run

```sh
python3 -B checks.py
python3 -B codes.py
python3 -B menus.py
d="$PWD"
(cd "$(git rev-parse --show-toplevel)/lean" && \
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$d/Cores.lean" && \
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$d/Calls.lean" && \
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$d/Scale.lean" && \
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$d/Address.lean" && \
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$d/Extensions.lean")
```

**Lean 4.19.0 with Std.** [Cores.lean](Cores.lean) proves `core`, `survives` and `interpolate` for finite lists. For the application take the input list to be the retained lower ones of the port, one entry per endpoint. With $N$ the original lower population size, use $`U=\lceil\eta N\rceil`$, $`V=\lceil\lambda N\rceil`$ and $`w=\lceil d/48\rceil`$. [Scale.lean](Scale.lean) proves the numerical implication for the `Bound` hypothesis by exact integer powers (`charge`, `port`). The inputs follow by sampling and rounding from $`c/N\le(\ell/m)^j`$ for a family with $j$ specified ones and $`(4k)^jc\ge U`$. Indeed for $`j\gt0`$ the construction uses a strict increment. Even at equality, $`j\le d/(16\log_2(8d))\lt d/48`$ for $`d\gt1`$, and $`c/N\ge\lambda`$. The conclusion bounds discarded endpoints and counts the original retained witnesses avoiding the upper holes.

[Calls.lean](Calls.lean) proves `site` and `first` for ordered queries and adaptive positive histories. The `Body` hypotheses express the order consequences of positive processing. The theorem `interpolate` turns a misclassified intermediate word and reversed answers into a site event on the indicated pair of runs. Theorems `witness` and `successive` check the exception count comparison and the induction using different witnesses per port. The live set at a stage consists of incident lower endpoints still retained and outside the bad events for the fixed upper endpoint. The local step assumes the exclusion of (6) and the lower port bounds.

[Address.lean](Address.lean) proves `isolate` for the first differing row in (15) with arbitrary ordered selectors and addresses, and `recover` for injectivity of the prediction errors in (16).

[Extensions.lean](Extensions.lean) verifies the low-cover identity behind (12) with `completion`. For the projection in (13), `monotoneRead`, `inverse` and `guard` verify an increasing decoder, recovery and exact guard agreement even on inconsistent copies and incorrect constant ports. They assume an increasing port test with the specified behavior on the projection, nonconstant endpoint values for the old threshold and a port for each variable. The lemmas `substitute` and `combine` prove the masked cell and recovery identities. The lemma `correction` checks the corrected cell identity of (17) given the sandwich bounds and exactness on covered errors.

Printed axioms across these nineteen declarations were only `propext`, `Classical.choice` and `Quot.sound`. The probability laws, restriction encoding, sign degree, padding counts, gate accounting, advice bounds and asymptotic conclusions are hand proofs.

**Replays.** [checks.py](checks.py) verified 14,580 ordered site comparisons with 2,014 drops, 912 port filters with 98,460 hole checks, 300 atoms of a small conditional block distribution, 57,555 decoded path prefixes from 82,944 DNF restrictions including 3,376 partial final groups, 5,460 selection inputs, 120 signed cancellations and the parameter arithmetic for $`3\le d\le1024`$. [codes.py](codes.py) found 1,888 falls in 2,288 valid three-bit sources after naive repetition, tested 184,965 point cases of (12) over all total increasing five-bit tables, 446,528 full decoder inputs, 62 projected inputs and the 256-word selector example. [menus.py](menus.py) checked 4,960,116 ordered comparisons across 28 pairs of types, including 1,548 drops, and confined all 3,584 errors in 131,072 guessed answers to a single wrongly estimated selected bit. It tested 138 prefix prediction trees and 6,144 mask and permutation cases. These finite tests check the ingredients, without estimating minimum sizes or sampling the asymptotic claim.

## Comparisons and decision

* The [projection criterion](https://github.com/amcnamara/research-complexity/blob/f58f52fcf891c10e613f490d27153018a5a28f02/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-tribes/transfer.md) requires full recovery of the guard and input. The [pair-call bound](https://github.com/amcnamara/research-complexity/blob/544c9f0d8f6b05f3f2542536c04be9aace81605b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-pairs/calls.md) rules out common lifting **from** weight thresholds **to** a guard on independent pairs by first eliminating the latter cheaply. Compare also the [interval criterion](https://github.com/amcnamara/research-complexity/blob/17cac06ff97aba77a604f7fa3440ae7288cfc9a1/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-guard/interval.md). Here the allowed destination is raw majority, with no known cheap general elimination used. The proof permits arbitrary total extensions through the sites, without a decoder or guard identity.
* Before examining new transfer evidence I predicted that threshold padding settled only special guards and that a repeated guard would still require an off-code extension. The [earlier majority lower control](https://github.com/amcnamara/research-complexity/blob/2e4fc47244c31a63beb00f4dede938c26308bf22/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/price.md#moving-the-not-to-majority-and-calibrating-the-size) clips to one fixed padding weight and uses its sparse matching premise for the near-square lower bound. That input is used only to compare the positive subclass with a known lower benchmark. The [supervisor's coverage test](https://github.com/amcnamara/research-complexity/blob/3f87b2fd16da787a58a870a875232ecea4340871/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/majority.md) also extracts cheap positive circuits when forcing the old guard low helps on enough false words. Repetition is a special case of the underlying forcing idea. Count that overlap once.
* I accept [SYNTH's comparison](https://github.com/amcnamara/research-complexity/blob/0fa86fdaab1d5067e8a0ecdc7d477771bcf048cc/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-prior/ports.md) with the earlier density increment and menu results. Its one-call example uses a small positive formula for the guard. The [receiving verdict](advice.md#prior-comparison-and-receiving-verdict) records the overlap and timing. Count the shared switching and parity argument once. Here the same exceptional set works for successive calls, and the public menu calculation determines the leading advice rate. The latter was motivated by the comparison. I have not independently reviewed the SYNTH estimates.
* After submitting the advice calculation for publication, I received SYNTH's [extension to successive calls](https://github.com/amcnamara/research-complexity/blob/4509bf5d9d83b249ee5598e3735b54f6e7abb2dd/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-prior/successive.md) and [finite single-query test](https://github.com/amcnamara/research-complexity/blob/4509bf5d9d83b249ee5598e3735b54f6e7abb2dd/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-prior/queries.md). The former uses this ticket's successive-call proof on a product of addresses and obtains $`\Omega(n^{1/8})`$ bits of selection at success $`2/3`$. Count the common obstruction once. Here the first differing address suffices, giving $`\Theta(N^{1/7})`$ bits and (16) on a different family. The finite test restricts encoding and the number of queries, so it cannot replace the successive-call proof. I use the separate correction result in (17). These comparisons are receiving decisions, without an independent verdict on their proofs.
* The probabilistic ingredient is the [Håstad switching lemma in the Razborov encoding proof](https://users.cs.duke.edu/~reif/courses/complectures/Beame/SwitchingLemmaPrimer.pdf#page=4). Compare the [Cslib Frontier fixed-count formalization](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/DecisionTree/Switching.html), especially `DNF.decode_encode`. I used independent stars in (5) and included the counting proof. The [Kardeş fixed-band bound, v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) gives fixed savings using ordinary circuits. It does not provide this common change of guard.
* **Priority open.** I searched the program and historical indexes, public and formal sources, semantic matches and the academic graph for single and limited negations, majority and threshold guards, positive queries and switching lemmas. Its S2AG CS snapshot is dated November 10, 2026 with citing years from 2020. Crossref to arXiv runs through July and arXiv metadata through December 25. Some vectors were stale. References and citations were incomplete, especially for Kardeş and Fathi. I checked public results and primary statements including the Cslib switching declaration. Beame's primer was available through indexed passages, with direct retrieval incomplete. This is a candidate pending independent mathematical review.

**Decision.** Park common branch-only majority reductions in this model. Test a construction that exploits internal wires of the supplied DAGs, or a bound for the cell cover in (13) using those wires and the local corrections in (17). Any such construction must still pay for the positive interfaces outside its chosen cells.
