# Independent review of the scalar cut comparison

## Decisions

All three decisions concern one fixed partial permutation $M$ with $m$ ones and one fixed admissible weight matrix $W$ at each $`b\ge2`$. The circuit answers all real support queries exactly. The scenario problem uses arbitrary simultaneous nonnegative terminal data, arbitrary real offsets and one shared nonnegative directed capacity matrix.

| Claim | Verdict | Reason |
|---|---|---|
| (i), lower | **Confirmed** $`A(b)\le J`$ | The primary directional support reads the full scalar maximum. The overlap inequality bounds the fractional contribution of each arc. |
| (i), upper | **Confirmed** $`J\le A(4b)+8b^2`$ | A single admissible polytope uses two disjoint blocks of shared arcs, repeated scenarios and a box below the designated face. The constant is uniform. |
| (ii), every cost $G$ | **Confirmed** $`(b!)^{b-m}((b-1)!)^m\le\sum_{j=0}^{G-A(b)}2^j\binom Gj`$ | Distinct order arrays give distinct directional functions of the same restricted circuit. Each retains the entire scenario problem. The sum is zero if $`G\lt A(b)`$. |

See the [independent argument](proof.md). The charge counts physical binary maxima. The test uses neither output indices nor separate cut answers. There is no multiplication of a one-scenario lower bound by the number of scenarios. The support may be redesigned for the fixed data. No verdict concerns simultaneous performance at multiple primary prices, correction rank, a stronger prescribed control, approximations, or the optimal growth of $`A(n)`$.

## Pin and independence

The [supervisor's hour-six report](../../reports/2026-12-30-105327-hour-06.md) at `e1f58cc9ded03a8ce97daf3ae693e5c5551f8259` identifies [common-corrections](../common-corrections/result.md). Its revision resolves uniquely to `1a4b4d93628e55a5aeb510da1527ba44b7fa7788`, matching the closed parent. I checked all 26 SHA-256 digests, covering the complete published ticket and [result record](../../results/common-corrections.json). Only the assigned inequalities in [batch.md (3)](../common-corrections/batch.md) and [orders.md (2)](../common-corrections/orders.md#same-price-disjoint-gates) are under review.

The adverse test and prior exposure were frozen on 30 December 2026 at 11:10:28 UTC. This was a reused reviewer with prior exposure to signed circuits, face restrictions, joint counts, cuts, order tests and partial matching. The full freeze lists the earlier checks. Prior familiarity with related summaries cannot be excluded. After freeze, the revision lookup exposed summaries mentioning order tests and surviving ties. Before reading the pinned proofs I recorded the price-coordinate box, independently deletable same-side products, zeroing the forced unary, and separation by the negative of a competing order price. The formal proofs and finite tests were completed after reading the parent.

## Dependency audit

**Primary data.** The price agrees with [permutation-masks, local.md §1](../permutation-masks/local.md#1-a-tractable-binary-reference) at `afd67fedbbd6468ca39437bf49dc89e11bb2c117`. The [overlap condition](../incident-pairs/nested.md#a-linear-strengthening-and-a-counterexample) and [one-cut comparison](../incident-pairs/cuts.md) are at `f31a422817bb69cd07500c71efc079ea02c1b908`. Minimizing over all selector subsets in the former chooses the cheaper endpoint separately for each selector. The direct proof rederives the winner description and uses the question's whole-face bounds.

**Lower direction.** [Batch, lower direction](../common-corrections/batch.md#lower-direction) needs selector masses summing to one, the right marginal boxes, right overlap, and one true word for every selector and right subset. The pair price aggregates both orientations correctly. The height decomposition also works for zero mass. The derivative restriction is valid at a fixed price even with biases, signed reuse, persistent ties and arbitrarily large test inputs.

**Upper direction.** The parent's [full-coordinate construction](../common-corrections/private.md#the-face-in-all-coordinates), [branch expansion](../common-corrections/shared.md#1-a-strict-alternative-to-a-branch) and [cut encoding](../common-corrections/batch.md#upper-direction) use McCormick pairs. For that argument the forced-label bonus uses the lower pair inequality to bound the change of each incident pair by the missing single mass. The two literal copies handle signed interactions. Their directed arcs depend only on the shared pair prices, while the affine terms and offsets vary by selector. The [alternative upper proof](proof.md#part-i-upper-bound) drops the extra lower pair inequality. It uses no literal doubling, no large bonus and no roof-duality premise. This is sufficient for the stated minimum over admissible polytopes.

**Count.** [Orders, equation (2)](../common-corrections/orders.md#same-price-disjoint-gates) additionally needs left overlap and the full-right words for prefixes containing the match. No left marginal box is assumed. The derivative test against the negative of a second price separates the functions directly. This avoids having to infer an active word from a particular choice of continuation, or to assume that a signed execution gradient equals an original word.

## Verification

Replay from the repository root with the pinned Lean 4.19.0 toolchain and sibling mathlib build.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-scenario-cost
sh "$d/replay.sh"
python3 -B "$d/check.py"
```

[The Lean replay](replay.sh) uses trust zero, treats warnings as errors and removes its temporary modules. All 15 printed declarations use only subsets of `propext`, `Classical.choice` and `Quot.sound`.

* [Gates.lean](Gates.lean) proves exposure for finite envelopes, preservation of cost under directional restriction, and the count of distinct derivatives requiring a given residual cost. `Uses` appends one positive part to the entire state and permits arbitrary affine state changes. To model an original maximum, take the positive part of the input difference and add back the second input. Conversely, even if an abstract intermediate state space is large, its state is an affine function of the finite original input and previously appended scalars. Composing down to the next scalar form yields finite affine wiring. This interpretation in the physical circuit model is by hand.
* [Threshold.lean](Threshold.lean) proves the decomposition by height, the simultaneous bound, the directed score identity and the reverse terminal encoding. `force` checks the monotonicity needed after moving the matched unary into the offset.
* [Orders.lean](Orders.lean) checks the factorial count, matched-first ranks, the overlap test and the separating prefix. It sums both orientations of each unordered pair, doubling the order price without changing any maximizer.
* [Bounds.lean](Bounds.lean) proves `lower_and_count`, combining the two lower statements. The hypotheses specify the primary supports and active set, finite label and arc data, a nonempty domain with an attained scalar optimum at every legal input, the minimum-cost predicate on that domain, the two price evaluations, face inequalities and the two families of witnesses. Instantiating these with words, the input substitution and the actual polytope is part of the written proof. The existence and cost of the upper construction are also checked by hand.

[Independent exact tests](check.py) covered all 41 partial matchings for $`b=2,3`$, 123 primary prices, 1,358 arrays of orders and 369 signed prices including both signs and zero on the replaced coordinate. They enumerated all original words and relaxed generators and checked the shared cut encoding after removing isolated nodes. On a quarter grid the tests used 259 and 10,818 right marginal arrays respectively, making the overlap inequalities tight and testing 16 directed inputs per size. The extra point with selector-left entries $`-7`$ and $`100`$ has a nonzero selector-pair coordinate restoring the primary value. All original winning vertices remain on the selector-pair-zero face of the enlarged primary hull. This point ties every allowed order in its example.

Separately, the pinned `Batch.lean` and `Orders.lean` passed with the same standard axiom set. The parent `batch.py` checks reproduced 100 directed restrictions and 40 signed embeddings with 4,096 literal cuts each. The `complete` routine of `orders.py` reproduced 216, 8 and 24 faces, each retaining 36 right projections. These finite checks provide examples, with the general implications supplied by the proofs.

## Prior results and limits

* The fractional calculation is the common-threshold representation in [Bach v2, §6.2](https://arxiv.org/pdf/1111.6453v2#page=56) applied within each selector. For the reverse construction, negating an attractive binary quadratic objective gives pair costs meeting the graph-representability condition of [Kolmogorov and Zabih, Theorem 4.1](https://www.csd.uoc.gr/~hy576/bibliography/EnergyFunctionsGraphCuts.pdf#page=4). The parent also uses the [doubled variables of Kolmogorov v2, (12a)–(12c)](https://arxiv.org/pdf/1005.2305v2#page=7). The identities used here are proved directly.
* [Grigsby, Lindsey and Rolnick, Definition A.1](https://proceedings.mlr.press/v202/grigsby23a/grigsby23a.pdf#page=12) give ternary activation patterns. The additional count here reserves enough ties to compute a specified function with independent terminal inputs. [Hertrich and Loho v2, Theorem 4.1](https://arxiv.org/pdf/2411.03006v2#page=9) compare virtual extension complexity with network size. This check counts comparisons directly.
* [Hertrich and Sering v5, Theorem 2](https://arxiv.org/pdf/2102.06635v5#page=4) give a polynomial-size network for a maximum flow vector on a fixed topology. [Kohli and Torr, p. 1](https://www.microsoft.com/en-us/research/wp-content/uploads/2007/01/pami07.pdf#page=1) reuse a flow as capacities change. Neither of those guarantees charges the minimum cost of the single scalar maximum over the simultaneous inputs here.

I checked program, cumulative and public semantic matches for signed circuits, directional restrictions and cut costs, then searched the academic graph and current primary texts for activation patterns, maximum flow, graph cuts, Lovász extensions and network formulations. I checked citation and reference records under both preprint and published identifiers where available. The local graph includes S2AG CS v2 of 10 November 2026, with CS endpoints, citing years from 2020 and abstracts from 2018, arXiv release 316 through 29 December, July 2026 Crossref links and partial updates. For example the flow paper returned 13 citing and 73 referenced S2AG records. The older pairwise graph-cut DOI was unresolved locally, the roof-duality citation data were sparse and several updates were pending. The locators above are for the versions read. Priority remains open.

For the `signed` obligation these bounds permit transferring a cost obstruction through a single shared-capacity scalar task. A further decision would be whether arbitrary simultaneous terminals force a larger cost than the order count alone. That step remains open. Changed face inequalities or changed access to the terminal data require a new comparison.
