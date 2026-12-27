# Two disjoint copies with a logarithmic proof deficit

**COMPOSITION · [saving](../../../../../../OBLIGATIONS.md) · candidate for review.** The two-copy hypothesis can always be put in a form where each test reads at most one copy, at polynomial cost. A positive circuit for one copy also follows if an ordinary circuit can separate certain sparse patterns. **The unrestricted polynomial bound for one copy remains open.**

## What changes in the hypothesis

Take the [exact circuit and short-support model](statement.md). Write $`N=n+s+m+c+1`$ for the price of an increasing bit $f$ on the full $n$-cube with a source of size $s$ using at most one NOT and a positive proof system of cost $c$ on $m$ labels for $`f(x)\lor f(y)`$. Require $`a+b=m-1-d`$, $`0\le d\le\lceil\log_2 m\rceil`$ and intersection of every two short accepting supports on opposite sides. Pay once for each physical binary gate and unary NOT. Nonuniform redesign, constants, free wires and unrestricted fan-out are allowed.

[The conversion (7)–(9)](normal.md) gives polynomially equivalent hypotheses on the same nonconstant $f$.

* The given system may mix the two independent inputs at every test.
* One positive map on **one** input sends it to an all-ones certificate for truth or to a word of logarithmic weight. Separate ordinary verifiers with witnesses of quadratic logarithmic length prescribe the sparse outputs. Their prescriptions are ordered, can have holes and cover the image.
* For any fixed $`r\ge2`$, the OR of $r$ independent copies has a system with exact logarithmic deficit using the same tests separately on each block. The proof circuits can combine labels across blocks.

There is one polynomial for each conversion, independent of the instance. Its degree may depend on fixed $r$ and the fixed constants in the logarithmic bounds of the sparse presentation. The conversions do not use the supplied one-NOT source. Keep it in all three versions of the **question** about bounding $`S_0(f)`$. Constants already cost zero.

## When a positive answer follows

[Statement (1)](statement.md#claim) and [proof (2)–(6)](extraction.md) restrict the two axes before any conversion of the full OR. Take the largest label count $M$ on either axis at a false input. Outside $`a\lt M\le a+d`$ the positive cost is at most $`2c`$. In the middle fix a false word $R$ attaining $M$ on one axis. On the other axis let $`B_x`$ be the labels present outside $R$, and put $`t=a+d-M`$. For $`t=0`$ the same exterior cost suffices. Otherwise suppose an ordinary circuit of size $g$ accepts the patterns $`B_x`$ of true inputs of outside weight at most $t$ and rejects all subsets of size at most $t$ of false patterns of outside weight less than $d$. Then

```math
S_0(f)\le 2c+1+\lceil \exp(d)(1+d\ln(m+1))\rceil\,2^d(c+2g+m^2+m+5).
```

The multiplier is polynomial. The same family of colorings both discards enough labels on dense false inputs and supplies both polarities to the ordinary circuit on the sparse ones. The [two finite controls](extraction.md#why-both-tests-use-the-actual-available-labels) show what fails if one fills the entire anchor in the support test or drops the sparse decision.

One can check the true promise only on minimal true raw inputs and the false promise only on maximal false raw inputs. Indeed the constructed output is positive everywhere. Correctness on these two antichains extends to the cube by order. For the sensitive version (6), any lower true point of a sensitive true point still has zero lower cofactor. Any higher false point of a sensitive false point still has upper cofactor one. Thus the same check works there, charging the indicated extra $`2s+2`$ gates.

[Candidate inputs (10)–(12)](preimages.md) give a way to pay for $g$ using the source. It suffices to list polynomially many raw inputs at polynomial cost, one realizing each required true pattern when given that pattern. In particular polynomial extraction holds when the outside tests after restriction are ORs of a bounded number of conjunctions, arbitrary ORs, or arbitrary positive functions with only logarithmically many raw variables shared across the selected and unselected tests at each required pattern. Both proof budgets can be large.

## First missing implication

The supplied one-NOT circuit decides $f$ on **raw inputs**. There is no bound here giving a polynomial list or separator on **all supplied patterns**. By [the comparison (13)–(14)](pairs.md), a universal bound even on actual sparse signs in the sensitive layer would imply polynomial ordinary separation of any two disjoint projections of ordinary verifiers, with both data and witnesses of quadratic logarithmic length in their price. The converse holds for the stronger test of all forced sparse extensions. This universal separator assertion suffices for the ticket.

In the reverse test the raw bit already has a cheap positive circuit. Both signs occur at actual extremal inputs with identical unmixed banks, for every maximizing anchor and either orientation. A positive redesign can ignore the data encoding and use the raw selector. Thus an expensive separator for a **given** coding would not prove a lower bound against redesign. A narrower test for the source would bound the number of variables shared across the cut on the minimal sensitive true inputs alone. The saving obligation stays open.

## Receipt and prior comparisons

* At fixed deficit, [the total-code conversion](https://github.com/amcnamara/research-complexity/blob/66995a67ec90014b9763ae37f09b6998597a6203/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/criterion.md) followed by [Cruz, TR26-361, Lemma 1](https://eccc.weizmann.ac.il/report/2026/361/download/#page=2) as in [the disjoint OR restriction](https://github.com/amcnamara/research-complexity/blob/954653de3735552acba24b24df26657d4e188391/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-four-corners/corners.md#what-the-fixed-slices-give) suffices. In (2) the two independent axes give the same answer at both ends of an interval even when mixed tests add positions in its upper endpoint.
* I had seen [SYNTH (1)–(4)](https://github.com/amcnamara/research-complexity/blob/73f69b713fddab51e65a8b6b0d1e73a7f3e99d73/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/band.md) in the preceding exchange. The issue there was removing existential witnesses. Here (1) supplies the deletion lists for additions to $R$. Equations (2)–(4) supply the omission blocks in (9), now with one marker per copy. Neither use removes witnesses in general. The [ordinary comparison](https://github.com/amcnamara/research-complexity/blob/dae211a12f12ebfd2d815c4a3d620a48410d9960/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/decision.md) separates deciding raw inputs from deciding forced extensions.
* The [color coding technique](https://math.haifa.ac.il/raphy/papers/color.pdf) also appears in the comparison with [Artsemyeu, Theorem 1.6(ii)](https://hexagonmath.org/pdf/2612.06086v1#page=4) and [SparseWindow](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.lean#L1024-L1036). There the source computes a total increasing bit and the output is truncated outside a weight band. Here a separator may behave arbitrarily outside its promise and dense false words still matter. [SYNTH (14)](https://github.com/amcnamara/research-complexity/blob/1a121e1a45967a5884b7a5d4bdaffd2b4b9d46dd/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/colors.md) instead gives a total code without an ordinary separator when the smaller proof budget is logarithmic at logarithmic deficit.
* Count the sparse ordinary conversion shared with [SYNTH (17)](https://github.com/amcnamara/research-complexity/blob/1a121e1a45967a5884b7a5d4bdaffd2b4b9d46dd/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/colors.md#with-ordinary-decisions-on-sparse-words) and the short-data equivalence shared with [SYNTH's restricted test](https://github.com/amcnamara/research-complexity/blob/6b82801b1d7f6b2b59a6390c39acd14526276d5e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/restricted.md) once each. The separate-bank construction is used here to test preservation of actual patterns. There is no independent review or priority claim in this return.

## Replay from the repository root

```sh
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-two-copies
for f in extraction normal preimages pairs; do
    python3 -B "$d/$f.py" || exit 1
done
node graph/github_math.cjs "$d"/*.md
(cd lean && for f in Extraction Blocks Candidates; do
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
done)
```

[Extraction](Extraction.lean), [blocks](Blocks.lean) and [candidate inputs](Candidates.lean) check local implications, counts and order arguments. The 24 axiom reports under Lean 4.19.0 use at most `propext`, `Classical.choice` and `Quot.sound`. The existence estimate for the colorings, DAG assembly, general size bounds and full reductions are hand proofs. The finite checks cover [color collisions and mixed inputs](extraction.py), [support pairs and markers](normal.py), [overlapping tests](preimages.py) and [actual signed patterns](pairs.py). They include failures of simplified constructions. They give no asymptotic lower bound.
