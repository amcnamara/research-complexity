# Choosing a cube, a dictionary and a nonlinear policy

**INFORMATION · signed obligation · author handback.** The two unrestricted lower milestones $`\Omega(u^2/\log u)`$ and $`\Omega(u^{3/2})`$ remain **open**. The quadratic question (1) was already refuted. The new unrestricted finding is a sharp tradeoff between how much of the query must be specified and how many matrix directions must be discarded to make the readings affine. Neither quantity is charged in the [original model](../../../../SPRINT.md).

## What holds for every scheme

Choose the dictionary of at most $`u^3`$ real scalar linear measurements before the query and the data. For each $`a\in\{0,\ldots,u^4-1\}^u`$, choose one set whose span contains $`E_a=\{az^\top:z\in\mathbb R^u\}`$, using only the design and query. This means exact recovery of $`W^\top a`$ for every real $W$. Charge the distinct indices in the set across **all** outputs. No entry or additional reading is free. The results allow arbitrary real coefficients, precision, cancellation and entirely nonlinear query processing.

On the uniform grid, give the query a tag $J$ of one's choice. Within a tag, put the selected readings in any order with zero padding. Let $`f_J`$ be the dimension of the smallest common matrix space to discard so every position becomes affine in the query on that tag. For every policy of mean cost $`o(u^2)`$,

```math
                  \frac{H_2(J)}{4u\log_2 u}
                  +\frac{\mathbb E f_J}{u^2}\ge 1-o(1).
```

[Equations (40)–(43)](defects.md) prove this also for arbitrary bounded-cell re-expressions spanning the outputs and polynomial dictionary sizes. Taking two copies of the reviewed signed construction on complementary rows attains leading equality at every division of the terms, still within cubic storage. One can impose full density by paying for one common offset. With no tag, essentially all directions must be discarded. With zero discarded directions, the tag needs essentially every query bit.

Four queries suffice to test for a failure of affinity. [Equal-sum resampling (45)–(48)](four.md) uses two independent queries and an independent redraw conditional on their ordinary sum. For any fixed ordered policy with mean cost $s$ and any space chosen before this draw, a failure of affinity outside that space occurs with constant probability if its codimension is larger than $`O(s)`$ on the integer grid, or $`O(s\log u)`$ on the binary cube. The constants in (48) give a sufficient strict inequality. This uses [Bogdanov and Prakriya, ICALP 2021, Theorem 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol198-icalp2021/LIPIcs.ICALP.2021.33/LIPIcs.ICALP.2021.33.pdf#page=3) for abelian-group direct sums and a further interval argument for growing integer alphabets. The proof counts failure in **some** position of the list jointly. It gives no upper bound on the dimension accumulated by different failures.

The integer-grid codimension test is sharp up to constants at the recorded rate. Put $`r=\lfloor u/\log_2 u\rfloor`$. Read all $ru$ coordinates on the first $r$ rows on every query and the signed construction restricted to the other rows. This costs $`\Theta(u^2/\log u)`$ with cubic space. The first positions are constant. All four-point defects lie in the remaining rows, a space of codimension $`ru=\Theta(s)`$. A charged common offset again preserves the defects. Thus merely finding a few fixed informative directions is insufficient.

## What translated lists can and cannot buy

| Question | Answer |
|---|---|
| Does the older parity obstruction survive choosing a face and basis? | [No](cost.md#the-parity-example-under-new-choices). Fixing the selector restores affine sections at the old minimum on $`u-o(u)`$ bits. A larger list also works. |
| Can the answers alone supply the sections? | [Equation (23)](cost.md) needs order $`u/\log^d u`$ calls at degree $d$. Summing the lengths then loses a factor $`\sqrt u`$ against the smaller milestone's budget. Actual list overlap can matter. |
| What if all internal readings of translated calls are available? | [Equation (25)](mixing.md) prices additional rank after granting those spans. A constant-factor recoding of any sufficiently cheap input scheme works in polynomial intermediate storage. It obstructs simultaneous extraction on **all** large affine cubes for those policies, even across common basis changes and with arbitrary new readings priced only by their additional rank. |
| What if the pair of translations is itself selected nonlinearly? | [Equations (35)–(39)](selector.md) give one actual cubic example at $`O(u^2/\log u)`$. Even granting order $`\log u`$ fixed calls leaves the obstruction. Selecting one pair among order $`\log u`$ alternatives at each query restores affine choices that actually decode, using two cells per section value. The necessary selector entropy is $`\log_2\log_2 u-O(1)`$ bits with no other readings, matching the construction up to constants in bits. |

These selector bits choose calls. They are different from the tag specifying affine templates on the whole grid. In particular it would be incorrect to apply (25) to an arbitrary selection among many calls after seeing the policy.

## Loss budget and first missing operation

By [the calibration (22)](cost.md), for the pure dimension premise of [INFORMATION (17)](../slq-information/sections.md) at `6d6c5111c788ef75d30b127954a869a76b61ddce`, a universal polynomial-storage redesign with mean rank $`O(A s)+o(u^2/\log^d u)`$, fixed degree $d$, bounded cell cost and $`\Omega(u^2)`$ joint dimension is equivalent in order to the corresponding lower bound. Indeed a redesign at the threshold can simply append monomial tables. The allowed multiplier is $`A=\sqrt u/\log^d u`$ for the smaller target or $`A=1`$ at degree one for the sharper target. This equivalence does not produce the conversion below threshold.

For sections supplying the actual output directions, [the subset estimate (30)](entropy.md) and [the defect extension (44)](defects.md#the-remaining-step-on-a-boolean-cube) give a weaker demand. Start with **any** hypothetical cheap full scheme and choose a binary cube with $u$ independent generating directions and a subset $F$. Reorganize the lists on $F$ at constant overhead in mean rank, allowing polynomial storage and a bounded number of cells per exhibited value. It suffices to force

```math
         \log_2|F|-f_F/u
         \ge
         \begin{cases}
              c\sqrt u\,\log^2 u &\text{for }u^{3/2},\\[0pt]
              c u &\text{for }u^2/\log u,
         \end{cases}
```

for some absolute $`c\gt0`$. Here $`f_F`$ is calculated from ordinary affine relations of the actual forms, including an arbitrary change of representation. This would contradict the hypothesized cheap cost. The elementary positive construction in that note gives only order $`\min(u,s\log u/u)`$ saved bits. No argument here forces the required saving or concentration of four-point defects for an arbitrary nonlinear decoder. This is the blocking step. A further test should use freedom to **reassign** the labels and control the *common* span of the failures on a large set. The rank cap on any one four-list union cannot do so.

## Controls, prior inputs and consequences

* A single coordinate output with the raw dictionary can cost $u$. Up to $`u^2`$ specified queries fit by tabulating all outputs. The hard family required in (44) is far larger. Counting lists independently already fails since $`\binom{u^3}{3u}\ge(u^2/3)^{3u}\gt(u^4)^u`$ eventually. The bound $`\Omega(u^2/q)`$ for readings supported in at most $q$ columns permits $`q=u`$ under the dense offset construction. No result adds the costs of individual output lists.
* [CONSTRUCT](../slq-construct/construction.md) at `25edad1cd6c1e951330dc872b752f1312f198a32` and [TENSOR](../slq-tensor/proof.md) at `e45cfb1a888ab3eb8c60c6a2328d052900ef5d57` supplied parallel radix and fast multiplication constructions. [RECURSE's sign control after (19)](../../../../../irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md) is used at `2bd7508b0fec6dd454d9c441a1be88bca1313bd2`. The [supervisor's fixed-count extension](../../reports/2026-12-31-rectangular.md) at `6ae900fadaeeff9eb475295df56eeabbefd17285` and [Keewoo Lee, v2, Lemmas 5.1–5.2 and Section 5.3](https://arxiv.org/pdf/2612.07975v2#page=7) underlie [CONSTRUCT's rectangular refinement](../slq-construct/rectangular.md) at `3c37c6027079c26f98b873eb820c34210e9ec46d`. Lee gives the counts, pruning and binary extraction. The $`O(u^2\log\log u/\log u)`$ query bound was [confirmed separately](../slq-check-query/review.md) at `599a7aa90d2d174f714a2add102191ac778323e7`.
* The stronger [signed address schedule](../slq-address/proof.md) at `52d3832efddadcbab801a26b948cb0cea38712a3` was [confirmed](../slq-check-address/review.md) at `abd149c26812e2b05651285c69e6307c2260ebcd` during this investigation. We use the updated review status also for notes citing its author proof. The [formal scopes](../slq-construct/evidence.md) cover a separate square refutation and selected tensor identities, deletion and coefficient mass. [Address.lean](../slq-address/Address.lean) checks stage composition and the final bundle assuming its input identities and bounds. The full asymptotic schedule remains a hand argument.
* [TENSOR's additive comparison](defects.md#comparison-with-additive-splitting) distinguishes carry-free defects from (41). Earlier [systematic and finite-bit comparisons](../slq-information/result.md#prior-comparisons-and-overlap) still apply. For example [Chakraborty, Kamma and Larsen, Theorem 1.2](https://arxiv.org/pdf/1711.04467#page=4) charges raw probes to a Boolean matrix with a systematic redundancy of $r$ bits up to $`u^2/4`$, with product lower bound $`\Omega(u^3)`$ for $`r\ge u`$. Arbitrary cubic real storage has neither that observation rule nor that bit cap.
* The [earlier unrestricted estimate](../slq-information/result.md) remains linear in $u$. Under the [two reviewed transfers](../slq-check/review.md) at `bdbe4b7ebf9e985aafd91182e8954164729638d0` this alone yields only $`\Omega(N^2/\log N)`$ in the original label count $N$. The signed schedule bounds the transferred **right side** by $`O(N^3/\log^2 N)`$. It gives no upper bound on either physical cost, and no class conclusion follows.

## Checks and priority

[Escape.lean](Escape.lean) verifies the incremental weighted mean charge. [Mix.lean](Mix.lean) verifies the conjugation rank and conditional extension inequalities. All reported axiom sets are `propext`, `Classical.choice` and `Quot.sound`. [Replay instructions](mixing.md#formal-scope) apply to both. Run [checks.py](checks.py), [pairs.py](pairs.py) and [equal_sums.py](equal_sums.py) with Python 3, no packages. They check the small dense identities and shift conditioning, odd and even pair construction, and exact four-query comparisons. The other conclusions here are hand proofs and have no independent verdict.

The comparison in [the subset proof](entropy.md#comparison-and-verification) covers coordinate density restoration. The [rotation proof](mixing.md) identifies the bounded differences and zero-pattern inputs. [The four-query proof](four.md) separates its abelian direct sum input from testing degree over arbitrary finite subsets of a field. I searched the local semantic and academic indexes on linear data structures, affine density, polynomial zero patterns, direct sums and grid testing, then checked primary statements. The academic index reported arXiv 316 through 29 December 2026, S2AG CS v2 of 10 November 2026 with citing years from 2020 and abstracts from 2018, and Crossref to arXiv through July 2026. I sampled both link directions under available preprint and publication identifiers. The local semantic shard reported staleness. The journal lifting DOI, zero-pattern DOI and RANDOM grid-testing DOI lacked local citation matches, and Lee's preprint lacked an S2AG identifier. Search coverage and intervening editions limit priority claims. Priority remains open.
