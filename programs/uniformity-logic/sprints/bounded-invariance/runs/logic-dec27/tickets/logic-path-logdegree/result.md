# What logarithmic degree buys in a bounded order test

**Candidate for symmetry, with a comparison to the endpoint.** The double-logarithmic cap has a uniform polynomial algorithm. The logarithmic cap is equivalent to a specific weaker time requirement for full order inspection. **I do not obtain either an unconditional polynomial algorithm at logarithmic degree or the implication back to polynomial full inspection.** There is a recursive oracle obstruction to the latter implication in the equivalent clock formulation.

## Model and findings

The input is a sentence $\theta$ of ordinary two-variable first-order logic with equality, adjacency and a unary singleton for the first point, and a unary horizon $U$. At each positive size $n$ put $`L=\lceil\log_2(n+1)\rceil`$, written $k$ in the proofs. On one labelled simple undirected graph, at least $L$ choices of the singleton must make $\theta$ true and at least $L$ must make it false. Labels are invisible. Ask for some qualifying graph through $U$. Reject zero. Every polynomial guarantee is for **one** deterministic algorithm per problem with a polynomial per fixed description. Construct the description before reading the horizon. Charge all setup, input and output, with no supplied performance exponent.

| Maximum degree | Conclusion | Key evidence |
| --- | --- | --- |
| $`\lceil\log_2(L+1)\rceil`$ | Polynomial, including exact size | [Count every rooted pattern](control.md#first-check-the-cost-of-enumerating-one-ball) |
| Any unary polynomial-time cap $D$ with $`\max(2,D)=L^{o(1)}`$ | Polynomial even with oscillations, including exact size | [Two separated edge components](control.md#two-separate-edge-components-as-a-finite-test) |
| $L$ | Equivalent to the clock $S$ below | [Small live certificates](upper.md), [saturated gate](layout.md), [computation](grid.md) and [two directions](clocks.md) |
| Floor or ceiling of $`L^\alpha`$ for any fixed positive rational $\alpha$ | Same equivalence for inclusive inspection | [Integer roots](roots.md) and [the general rounding argument](rational.md) |
| A cap rising to $L$ at selected lengths and flat between them | Equivalent to the clock on those lengths, with a precise transfer condition at all shared clock oracles | [Endpoint trimming and gaps](steps.md) |
| $`\lfloor\sqrt n\rfloor`$ | Earlier candidate equivalent to full polynomial inspection | [Earlier transfer](../logic-path-cap/transfer.md) at `14d127f69bd5f817337595aed91909a56c2f8d0e` |

The first four lines locate an obstruction at arbitrarily small **fixed** powers of $L$. They give no separation in ordinary deterministic time. Inclusion of one family of admissible graphs in another does not by itself reduce one inspection problem to the other.

## What prevents the direct algorithm?

All isolates have one answer, so there must be at least $L$ live vertices. At rank bound $`q\ge3`$, the old radius test has $`B=\sum_{i=0}^{q+1}D^i`$ points in its pattern bound. Enumerating all its edge tables takes $`2^{O(B^2)}`$ times a polynomial. For the double logarithm $`B^2=o(L)`$ at every fixed rank. The sharper control proof can instead use a fixed finite test once $D$ is sufficiently large and

```math
 L\gt 1+D\sum_{i=0}^{q-2}(D-1)^i .
```

This test checks opposite answers with two separate remote edges. It is necessary above that volume and supplies arbitrarily many copies of the two answers. Below it, a live graph on $L$ points surrounded by isolates can already defeat the test. [Tuple graphs](control.md#where-the-argument-stops) attain the critical exponent in the volume comparison. At degree $L$, when the fixed test fails, only a live part of size polynomial in $L$ needs to be guessed. Its adjacency lists and weighted isolates give an unconditional deterministic bound $`2^{O_\theta(L^q\log(L+1))}`$ at bit length $L$, including the inclusive scan. This procedure alone does not give the required polynomial in $U$.

## What prevents the direct full reduction?

For a fixed nondeterministic blank machine $P$ and positive unary deadline $t$, ask if there is an accepting branch by $t$. Use one deterministic algorithm on machines and deadlines. Constants need not be computable from the descriptions.

* $S$ requires that one algorithm meet $`2^{O_{P,\varepsilon}((t+1)^\varepsilon)}`$ for **every** $`\varepsilon\gt0`$.
* $X$ requires polynomial time in $t$ for each fixed $P$.

For degree $L$ the graph inspector is equivalent to $S$. Full bounded order inspection is equivalent to $X$ and gives the graph inspector also by a [same-horizon translation](clocks.md#full-inspection). The first missing implication is exactly $`S\Rightarrow X`$.

The [older hub fails](upper.md#why-previous-padding-falls-short) both the joint vote test and the polynomial writing budget. The new gate has exactly $`m+3=L`$ neighbors. A qualifying graph forces all of them to vote. The degree bound then forces every prefix to have exactly one child for each of the $m$ letters. For each fixed $a$, this checks a computation through $`m^a-1`$ by a unary query of length $`2^{m+2}`$. Conversely a binary certificate for graphs gives an algorithm at precisely that time scale by filtering a positive query at the first genuine witness. Altering $a$ with the horizon would change the sentence and lose the performance guarantee.

[The direct full comparison](full.md) makes the same issue visible without changing the decision problem to halting. The graph algorithm exists exactly when full inspection has one algorithm meeting all the $S$ time bounds in the **unary horizon**. It would suffice to obtain time $`2^{O_\varphi(U+1)}`$ for detecting disagreement between orders for first-order sentences on one input relation of arbitrary arity. Even powers $`g(d)`$ inside the exponential with $`\liminf g(d)/d=0`$ as arity $d$ grows would suffice. This gives a distinct question about arity following the current result.

[The translation comparison](translation.md) expresses $S$ by existence of a single tautology proof system allowing deterministic translations in $`2^{o(l)}`$ time per competitor on input proof length $l$. The polynomial analogue is the known endpoint. In particular $`\mathrm{EXP}=\mathrm{NEXP}`$ suffices for the logarithmic inspector. A proof of its nonexistence would separate these classes.

[The oracle construction](barrier.md) gives $`S^A`$ and failure of $`X^A`$ together at one recursive charged membership oracle, and failure of $`S^B`$ at another. Thus a general oracle-preserving speedup or universal oracle algorithm cannot supply the missing step. These are barriers for the clock arguments only. Neither the graph nor the order language has an oracle predicate.

## Status, checks and decision

* **Obligation.** The double-logarithmic control is settled by the argument here. Logarithmic degree has the two-way slower-clock comparison. The ordinary polynomial endpoint and the program's primary success condition remain open.
* **Verification.** [Finite tests](checks.md) include every one of 1,024 starts on one graph, neighboring sizes, malformed parsings, digit corruption and a wrong carry between identical tiles. [Lift.lean](Lift.lean), [Gate.lean](Gate.lean), [Slots.lean](Slots.lean) and [Schedule.lean](Schedule.lean) verify selected game, saturation, coverage and time inequalities under their hypotheses using Lean 4.19.0. Printed axiom lists are subsets of `propext`, `Classical.choice` and `Quot.sound`. The general graph semantics, compilation, time arguments, oracle constructions and literature comparisons are hand arguments. Syntax tests use shared terms and measure the ordinary expanded trees without printing them.
* **Review and priority.** The [source record](sources.md) distinguishes the prior fixed-degree review from this result. Independent review and external priority are open. First check the claim for $`D=L`$, especially recovery of the same gate from every successful start and the use of positive-query filtering on the upper side.
* **Next decision.** For a distinct follow-up, test whether detecting order disagreement for first-order sentences on a single $d$-ary relation admits one algorithm in $`2^{O_\varphi((U+1)^{\sqrt d})}`$ time. The [arity argument](full.md) shows precisely what that would settle. Any attempt to upgrade $S$ to $X$ must use a feature lost in [the recursive oracle example](barrier.md).

Run from the checkout root.

```sh
set -e
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-logdegree
for f in lift upper compiler witness cases rootcaps times rational schedule arity
do
  python3 -B "$p/$f.py"
done
for f in Lift Gate Slots Schedule
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$p/$f.lean")
done
node graph/github_math.cjs "$p"/*.md
node --test graph/test_markdown_math.cjs
```
