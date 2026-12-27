# How many independent inputs pay for deleting a negation?

**COMPOSITION · [saving](../../../../../../OBLIGATIONS.md) · candidate.** The positive cost has a bound with exponent proportional to the proof deficit per copy. At the specified square-root number of copies, even optimizing all the false anchors can leave a superpolynomial list. **Whether unrestricted positive redesign always has polynomial cost at this scale remains open.**

## Size and scope

Use the [statement for review](statement.md). For an increasing bit $f$ on the full $n$-cube, suppose the OR of $r$ independent copies has a positive proof system of joint cost $c$ on $m$ labels. Both signs are covered, and short opposite proofs intersect even off the image. Their distinct label budgets satisfy $`a+b=m-1-d`$. Every test may read every block. Costs are for exact nonuniform DAGs, charging each physical binary AND, OR and unary NOT once with free fan-out, wires, constants and depth. For any $`r\ge2`$ set $`h=\lfloor d/r\rfloor`$. Then

```math
S_0(f)\le c+(h+1)(c+2m^2+3)\sum_{i=0}^h\binom mi .
```

This bound needs no circuit for $f$ as an extra hypothesis. The [proof (3)–(7)](axes.md) uses the supervisor's proposed successive false restrictions. Taking a union of separate axis words lets us keep the same proof implications even with mixed gates. The first and last costs pay for pruning at opposite ends. The intervening costs pay for lists of new labels. In the only case requiring a choice, the $r$ costs sum to $d$.

A fixed bound on $`d/r`$ gives a fixed polynomial. For the ticket, take $`d\le\lceil\log_2m\rceil`$, $`r=1+\lceil\sqrt{d+1}\rceil`$ and a separate source of size $s$ for $f$ using at most one NOT. Writing $`D=rn+s+m+c+1`$, this gives at most $`D^{O(1+\sqrt d)}`$.

## What the square-root test decides

* **Limitation of the method.** [Example (8)–(9)](layer.md) forces at least $`m^{h-1-o(1)}`$ terms for an explicit list of either sign, even with signed literals and arbitrary decisions based on the specified label counts and all prunings of depth below $h$. The statement allows all false anchors together and multiple copies of the same free input. The two budgets are both of order $m$. The example already has a polynomial positive circuit. The obstruction concerns the choice of observations and final list.
* **Equivalent hypothesis allowing redesign.** [Construction (10)–(14)](joint.md) replaces arbitrary mixed tests by tests reading a single block each, at polynomial cost and with the same rule tying the new copy count to the new deficit. Equivalently at price $N$ one can use $`q=\lceil\sqrt{\log_2 N}\rceil`$ separate positive maps to words of weight $`O(q)`$ or full certificates of truth. For tuples of sparse words there is a joint pair of ordinary verifiers with at most $`O(q^4)`$ witness bits on each side. These witnesses are for the whole tuple. The polynomial degree is independent of the number of blocks. The one-NOT source remains the same throughout.
* **An additional sufficient condition.** [Comparison (15)–(19)](product.md) identifies the universal price of an ordinary decision on one remaining block after half the greedy restrictions. The required negative data form a product contained in a set with one short joint witness. No tuple in that larger set may have a certified positive coordinate, even at holes. Finding a polynomial ordinary separator on some coordinate under these hypotheses would suffice. Requiring just the actual signs at sensitive extrema in the universal test has the same implication.

The last assertion is open. The supplied source takes raw inputs. It does not supply the decision from a list of label indices. Conversely (18) shows how arbitrary instances of the product test can arise for an easy positive target. An unrestricted positive implementation need not recover the interpretation of those indices. This is the first missing implication for that approach. No change to the standing of the saving obligation is claimed.

## Attribution and review

The [independent check](https://github.com/amcnamara/research-complexity/blob/28a50a29e24240ce4dd96c2b46b7d0f339ade63f/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-code/review.md) concerns the [fixed-deficit equivalence](https://github.com/amcnamara/research-complexity/blob/66995a67ec90014b9763ae37f09b6998597a6203/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/criterion.md) at its pin. The present comparison uses its pruning recurrence. [Cruz's disjoint OR result](https://eccc.weizmann.ac.il/report/2026/361/download/#page=2) starts with a bound on the number of unary NOTs in a circuit for the whole disjunction. The present hypothesis instead specifies two proof budgets and global intersection. The [earlier two-copy conversion](https://github.com/amcnamara/research-complexity/blob/c4e391bcf5346eee13e381044f1a531678558a84/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-two-copies/normal.md) allowed degree depending on the fixed number of copies. Here (10) retains a group of independent sparse maps and (12) charges the number of repetitions of the whole group.

I had seen [SYNTH (1)–(4)](https://github.com/amcnamara/research-complexity/blob/73f69b713fddab51e65a8b6b0d1e73a7f3e99d73/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/band.md) and [the fixed-width switch (9)](https://github.com/amcnamara/research-complexity/blob/dae211a12f12ebfd2d815c4a3d620a48410d9960/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/fixed.md) in preceding exchanges. The omission and deletion witnesses enter (11) and (14), and the right dual gives the last endpoint of (6). The [earlier restricted decision test](https://github.com/amcnamara/research-complexity/blob/6b82801b1d7f6b2b59a6390c39acd14526276d5e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/restricted.md) and [two-copy selector](https://github.com/amcnamara/research-complexity/blob/c4e391bcf5346eee13e381044f1a531678558a84/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-two-copies/pairs.md) motivate the actual-image comparison. The simultaneous condition (15) addresses the growing number of negative inputs. The ordinary-to-positive step uses the [prior sparse color conversion](https://github.com/amcnamara/research-complexity/blob/c4e391bcf5346eee13e381044f1a531678558a84/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-two-copies/extraction.md#one-family-of-colorings-performs-both-tests). The isolated checksum classes in (9) use [Graham and Sloane, Theorem 1](https://fanchunggraham.ucsd.edu/ron/papers/80_05_constant_weight.pdf#page=1). This handback supplies no independent review of the new claims. Priority remains open.

## Replay from the repository root

```sh
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-growing-copies
for check in axes layer joint product; do
    python3 -B "$d/$check.py" || exit 1
done
python3 -B "$d/formal.py"
node graph/github_math.cjs "$d"/*.md
```

The Python experiments cover mixed banks, the two signs of the layer example, simultaneous sparse words, auxiliary label counts and the product condition at holes. Each proof page specifies its checks. [The Lean runner](formal.py) builds [Cross.lean at the fixed pin](https://github.com/amcnamara/research-complexity/blob/66995a67ec90014b9763ae37f09b6998597a6203/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/Cross.lean) in a temporary directory, then compiles the four local files using Lean 4.19.0 with zero trust and warnings as errors. Their 26 axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The formal results cover component implications and arithmetic. The circuit implementations, general asymptotic estimates and full equivalences are hand proofs.
