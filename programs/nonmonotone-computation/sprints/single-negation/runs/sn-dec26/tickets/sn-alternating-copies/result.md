# A logarithmic proof deficit suffices for alternating copies

**COMPOSITION · [saving](../../../../../../OBLIGATIONS.md) · candidate.** Yes. Under the [specified proof hypothesis](statement.md), for the OR of $r$ rows of $r$ independent copies joined by AND, any $`r\ge2`$ gives

```math
S_0(f)\le 2c+2^d\le 2c+2m
\qquad\text{when } d\le\lceil\log_2 m\rceil .
```

Here $f$ is nonconstant increasing on the full $n$-cube. Two positive test banks of length $m$ and two positive predicates have joint price $c$. The right image on the complementary input lies in the complement of the left image. Every input has a proof on its side, and **all** opposite proofs of distinct-label budgets $`a+b=m-1-d`$ intersect, including off the image. All tests may mix all blocks. Prices count each physical binary gate once in exact nonuniform AND/OR DAGs. Inputs, wires, constants and fan-out are free. The answer uses no NOT, even at the inputs.

This is a fixed linear bound in $`r^2 n+s+m+c+1`$ at the prescribed $`r=1+\lceil\sqrt{d+1}\rceil`$. The circuit for $f$ of price $s$ with at most one NOT is unused.

## Why the two restrictions work together

[The proof (3)–(7)](interval.md) keeps just $`f(x)\lor(f(y)\land f(z))`$. A false positive for the first test fixes a lower label word of weight at least $`a+1`$. After fixing that false input, a false negative of the dual test fixes an upper word of weight at most $`a+d`$. Either test alone suffices if its error does not occur. Otherwise every value of the third input is still possible between those same two raw tuples. Thus every remaining image agrees outside a common set of at most $`d-1`$ labels. A positive table on those positions costs at most $`2^d`$ gates with sharing. Global intersection implies order on its required values. The construction needs no supplied classifier.

With an OR alone, fixing a true input would dispose of the remaining decision. The [earlier estimate](https://github.com/amcnamara/research-complexity/blob/f7eeaf9332d3e5d8b33e5a93c9695b45cca5c482/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-growing-copies/axes.md) controls increments in weight and gives a degree depending on $`d/r`$. The [one-sign example](https://github.com/amcnamara/research-complexity/blob/f7eeaf9332d3e5d8b33e5a93c9695b45cca5c482/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-growing-copies/layer.md) obstructs both kinds of lists with its stated observations. Its limitation is compatible with a small positive circuit. The present [width example](checks.md) attains $`d-1`$ changing positions for every pair in the two restrictions, also for an easy target.

## Wider scope and attribution

* [The grouped proof (8)–(11)](outer.md) covers any increasing outer function except constants and pure AND or OR on a subset. If the two errors never coexist on a pair, a positive test removes at least half the remaining inputs of one sign. This includes three-input majority. The [supervisor's parallel argument](https://github.com/amcnamara/research-complexity/blob/7dad13720eedd71d7d4ab074553834a98587141e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/outer-functions.md) obtains a sharper list price by keeping only the successful side on extremal inputs. **Count the implication once.** [The supplementary integration (12)](supplement.md) verifies that price with explicit gate accounting.
* [Kardeş, Lemma 2.1 and the discussion on pp. 4–5](https://arxiv.org/pdf/2612.00464#page=4) already gives the three admissible ternary patterns. Interchanging the first two arguments in (9) gives exactly the two section conditions there. That argument removes unary negations in a recursive composition. [Cruz, TR26-361, Lemma 1](https://eccc.weizmann.ac.il/report/2026/361/download/#page=2) uses a disjunction of at least $`2^q`$ disjoint copies for a circuit with $q$ NOTs. Here the supplied resource is a deficit in two intersecting proof budgets. Neither the choice of ternary patterns nor the idea of restricting independent copies is claimed as new. Priority for the proof-budget implication remains open.
* I had seen the [SYNTH band comparison](https://github.com/amcnamara/research-complexity/blob/73f69b713fddab51e65a8b6b0d1e73a7f3e99d73/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/band.md) in earlier exchanges. Its exterior flags give a direct [ordered-image corollary (13)–(14)](supplement.md#ordered-images-with-unspecified-middle-answers) with no verifier assumption in the middle. A counting control explains the dependence on width in that more permissive model. It supplies no lower bound with the requested source hypothesis.

**Remaining implication.** A positive circuit for $f$ already supplies a system cheaply. Compute the array output on one label, take its dual on the right and have both predicates require that label. Use constants on the remaining labels. Nonconstant targets force $`a,b\ge1`$ in any feasible instance. The two circuits together then need at most $`2r^2(S_0(f)+1)`$ gates. Conversely the proved inequality extracts a positive circuit. Obtaining such a system of polynomial price for every one-NOT source would itself give polynomial deletion. No such construction or general saving claim follows. A useful next test is to derive the ordered-image conditions (13) for an alternating composition from a restricted class of sources without assuming positive computation of their disputed values.

## Replay and review boundaries

The [statement at the review pin](https://github.com/amcnamara/research-complexity/blob/3b8ac43697bb651373fdc06509e7a8b0f3c77249/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-alternating-copies/statement.md), the [array proof](https://github.com/amcnamara/research-complexity/blob/3b8ac43697bb651373fdc06509e7a8b0f3c77249/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-alternating-copies/interval.md) and the [wider comparison](https://github.com/amcnamara/research-complexity/blob/3b8ac43697bb651373fdc06509e7a8b0f3c77249/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-alternating-copies/outer.md) are at `3b8ac43697bb651373fdc06509e7a8b0f3c77249`. All eight files at that revision are retained byte for byte. The supplement and its runner are later work. This is the producing ticket and conveys no independent verdict.

```sh
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-alternating-copies
python3 -B "$d/check.py"
python3 -B "$d/formal.py"
python3 -B "$d/winner.py"
node graph/github_math.cjs "$d"/*.md
```

[Finite coverage](checks.md#finite-checks) includes 9,289,728 raw input comparisons across the two target shapes. [Interval.lean](Interval.lean) proves the three-copy gate bound using a recursive positive split for the final table. It models growth of a pool of available wires by one binary operation per gate. The three positive components used each have cost at most $c$, and the right image is used only through inclusion and coverage. [Outer.lean](Outer.lean) proves the grouped cost given (9) and an enumeration of at most $`2^n`$ words. [Winner.lean](Winner.lean) uses the supervisor's pinned list lemma. Both runners use Lean 4.19.0 with zero trust and warnings as errors. The axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. Reduction of the full array, selection of groups from minimal true sets, the logarithm estimates, the width example and the band corollary are hand arguments.
