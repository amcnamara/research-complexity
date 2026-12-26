# Repeated checks at a formula cut

**Decision on the middle obligation.** A formula's internal tree helps under a local sign condition. A universal conversion by keeping only consistent signed proofs fails even on one central layer. For several layers there is a separate, quantitative obstruction to keeping the two sides of a balanced proof mostly disjoint. The unrestricted question for polynomial De Morgan formulas remains open.

These results concern total monotone Boolean targets, deterministic binary monotone simulators, arbitrary depth and fan-out, nonuniform design and exact agreement throughout one specified band. A proof chooses one child at each OR and both at each AND, unfolding occurrences of shared gates. A cut separates one occurrence's subtree from the rest of the proof.

## Findings

**How many partial negative choices survive?** On $N$ inputs start at weight $N/2$ and take $`D=\lfloor\log_2\log_2\log_2 N\rfloor`$ layers, $`d=\lfloor(D-1)/3\rfloor`$ and $`q=\Theta(N/d)`$ a power of two as in the [construction](splice.md). A formula smaller than $`N^5`$ has a conjunction where $`q^d`$ different sets of $d$ negative requirements are forced on designated positives. Each half checks $4d$ of the $8d$ labels. Every negative occurrence can individually matter.

Even after arbitrary rewriting, suppose each designated positive has some simulator proof with a cut using between $3d$ and $6d$ label positions below it and at most $k$ repeated across it. Public bits can be shared freely. For $`0\le k\le 2d`$ the minimum number of distinct gates needed for the chosen cuts lies between

```math
2^{-8d}q^{\min(d,2d-k)}\quad\text{and}\quad q^{\min(d,2d-k)}.
```

It is exactly $`q^d`$ through $`k=d`$. A polynomial cost requires $`k\ge 2d-O(1)`$. A [local interpolation test](control.md) achieves the upper bound with polynomial work per gate choice, using just one choice at $`k=2d`$. Thus even the full target has a small monotone formula. For $H+1$ layers and **zero** overlap, including the filled inputs in the test, the price is exactly $`q^{\min(d,H)}`$. One layer at a time takes polynomial size. This is a cost of using one circuit throughout the interval.

**A sufficient condition.** [Local sign choices](orientation.md) enforce agreement of opposite literals across ANDs. Pay the rounded negative logarithm of the chance that a fixed local choice agrees with a given proof. If every tested positive has a proof with logarithmic total charge on each path, polynomial simulation follows for polynomial formulas of logarithmic AND depth. Fixed allowances with logarithmic path sums remove the depth condition. Global sign lists can be exponentially larger even in that regime.

**What every small simulator must do on another family.** The [active-variable counting table](repetition.md) uses a full-cube lower bound for odd factor and directed separation by minimax. After padding to formula size at most $N$, there are a weight and a common law on minterms such that, for each fixed padding at the center and each polynomial monotone simulator, almost every sampled minterm has the following property. **Every** accepting proof repeats more than $`2^{\Omega(\sqrt{\log N})}`$ distinct active variables across some cut, even with unlimited reuse of padding bits. The exceptional mass and quantifiers are given in (5)–(7). Even splitting the occurrences into extra groups at the rate allowed by the band cannot keep all cuts cheap. This cut need not be balanced. The effect already holds on one layer and cannot by itself exclude a growing band.

[Comparison and scope](comparison.md) separate the cited inputs, prior methods and the implication for general DAG sources. A useful next test is a composition allowing extensive overlap and accepting some off-band negatives. It must control false positives **within** the interval. Neither the signed-call model nor a globally sound extraction can decide whether that is possible.

## Replay and limits

From the repository root run the following.

```sh
T=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-formula
python3 -B "$T/check.py"
python3 -B "$T/groups.py"
(cd lean && ~/.elan/bin/lean "../$T/Splice.lean" && ~/.elan/bin/lean "../$T/Counting.lean")
node graph/github_math.cjs "$T"/*.md
node --test graph/test_markdown_math.cjs
python3 -B -m unittest research.test_portfolio
```

* [Splice.lean](Splice.lean) proves injectivity from the split conditions, the interpolation property and a soundness condition on mixed supports. It also proves the agreement count for the narrow-interval construction. [Counting.lean](Counting.lean) proves that charged trees bound the number of distinct unmarked inputs from above and that small actual intersections admit tight charges. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for the four printed theorems.
* [Finite controls](check.py) over the field of order 32 compare 900 two-row cases, check 773,612 oriented pairs of low-overlap cuts for distinct constant words and test every nonzero message difference for one through three rows over 117 parameter pairs. The check with three shared labels instead of four fails as predicted for two rows. All 64 individual negative deletions in that test have a falsifier. The code tests the row and interpolation semantics, without constructing binary gates. [Group tests](groups.py) compare all partitions against the table on 2,187 proof trees at four capacities.
* The circuit interpretation, the field construction, the grouping argument, size and probability estimates, and use of published hardness are hand arguments. There is no independent review in this ticket. Priority is open.
