# Bounded overlap on missed minima does not bound fixed proof covers

**SYNTH · reuse · refuted for a fixed producer.** Even when $d=0$, a quadratic-size producer on $n=8k$ inputs can force at least $`2^{n/8}`$ accepting rectangles between two physical gates for **every** valid support-only rule. This also refutes the proposed polynomial bound at $`d=\lceil\log_2 n\rceil`$. The same example has a quadratic-size redesign with at most one rectangle per node.

Use $`H=[|x|\ge p]`$, $`L=f\lor H`$, $`U=f\land H`$ with one increasing output on the whole cube. The positive shared producer must compute $L$ exactly. It accepts complete proofs by their raw support alone, with $`U\lor J_K=f`$ required on all inputs. The overlap at a hole counts distinct labels used both inside and outside. Sum arbitrary all-one covers over physical nodes including leaves. The source pays for both children, the threshold and the one-NOT combination. All new gates in the redesigns are charged, with no change to the raw inputs. See [the full conventions](fixed.md#conventions-and-forced-decisions).

## Where the prediction holds

The receiver predicted that exact counts would work on multilinear proofs and could fail on overlaps. The issue is **which proofs** have the guarantee. In [the two-cut construction (1)](fixed.md#why-changing-the-rule-fails), accepting an optional support to save a rectangle at one gate also accepts it at another, where every wrong row gives a false input. Rejecting the optional supports instead leaves the first gate with isolated forced entries.

| Guarantee on this producer | Fixed-producer conclusion |
|---|---|
| Every proof of every missed minimum has zero overlap | [Exponential cost is possible](fixed.md), even for [two adjacent missed weights and multilinearity on every producer minimum](layers.md#two-consecutive-weights-already-suffice-for-failure-at-zero). |
| Only one missed weight, overlap at most $d$ on those minima | [Counting up to that weight](layers.md#a-single-weight-repairs-the-local-test) gives a common rule. The same estimate applies if all low proofs have overlap at most $d$. |
| All proofs have overlap at most $d$ | [Enumeration (2)–(5)](local.md) costs a polynomial times $`\sum_{i=0}^d\binom ni`$. One cut may require $`\binom{n/3}d`$ rectangles, already superpolynomial at logarithmic $d$. |

In the second and third rows the upper bound is polynomial for fixed $d$. The [coloring comparison](local.md#color-before-pruning-versus-covering-entries) explains why pruning by an AND of maps cannot substitute a union of rectangles with the same price. [The disagreement count (12)](layers.md#how-much-inconsistency-would-a-local-completion-need) quantifies the cost of trying to complete the two tables independently. Such disagreement is forbidden here.

## What transfers after redesign

[The reconstruction (7)–(9)](groups.md) needs just **one** suitable proof per missed minimum. Group child records with equal parent set and equal remainder outside that set. Independently combining the two groups preserves an upper bound on the bill, and on the chosen proof the bill is exact. If each node sees at most $w$ distinct crossing sets on these proofs, the replacement producer and its low-support covers cost $`O(np+1+bp^2w^2)`$. A bound of $d$ on crossing size gives polynomial redesign at constant $d$, and a quasipolynomial estimate at logarithmic $d$ for polynomial $b$. A fixed pool of $d$ possible crossing labels per node gives the requested single-exponential dependence after redesign.

[The receiver's finish record](https://github.com/amcnamara/research-complexity/blob/20c8b8c31391c140f11218f76923f470543a7e47/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/checks.md#L17) credits the improvement from a cubic to a quadratic dependence on the maximum set count in the reconstruction estimate, and distinguishes the two-weight example from a lower bound on the joint optimum. The underlying budget recurrence is credited once to [TRANSFER (4)](https://github.com/amcnamara/research-complexity/blob/7146a594a707ffb867b94b755dbe5694b0e57b26/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/controls.md#every-small-producer-needs-many-distinct-overlaps). Under its published price premises, [the comparison (13)–(15)](use.md) gives a large necessary overlap on one family of cheap producers and many distinct crossing sets even inside a single accepting rectangle of a supplied witness.

The fixed examples give **no** lower bound on the optimized price after redesign. A remaining test is whether one can always redesign within $`(n+b+1)^{O(1)}2^{O(d)}`$ at logarithmic $d$ under just the original missed-minimum promise. For that test, the producer giving the width guarantee and its cost must be supplied together. The general one-NOT deletion question and the program's reuse obligation remain open. [Provenance, primary statements and receiving status](sources.md) are separate from mathematical validity. No priority or independent CHECK claim is made.

## Replay and scope

```sh
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-support-overlap
python3 -I -B "$d/check.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[Replay](check.py) passed the four finite checks and all nine local axiom reports using Lean 4.19.0 at trust zero with warnings as errors and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Only `propext`, `Classical.choice` and `Quot.sound` appeared. [Charge](Charge.lean) checks the coupled rectangle count given the entry premises. [Boundary](Boundary.lean) checks the grouped bill inequalities and proof-tree induction. The circuit constructions, gate prices, asymptotic comparisons and imported lower bounds are outside this formal coverage.

[Fixed](fixed.py) checks the entire cube at 8 and 16 inputs and all 4,096 optional table choices at 16. [Local](local.py) checks the rectangle tests, identity construction and coloring collision. [Layers](layers.py) checks the two-weight variant. [Groups](groups.py) checks mixed bills and the record-count separation. These finite checks are structural controls. The proofs for unbounded sizes are in the linked notes.
