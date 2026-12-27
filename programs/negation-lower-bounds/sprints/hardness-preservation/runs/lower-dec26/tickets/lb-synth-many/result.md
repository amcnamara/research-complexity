# How far does the common-region list bound extend?

SYNTH · [family](../../../../../../OBLIGATIONS.md) · candidate partial answer.

**The square-root bound survives changing regions if each raw part reads one other region.** More generally let $u$ be the maximum number of other regions used by one raw part, counted after removing repetitions and tautologies. For $`u\ge1`$, on the [fixed planted law](https://github.com/amcnamara/research-complexity/blob/6910cf8f0f4a908bd0282d2a1e5496a3cbc398e5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/raw.md#a-small-live-reserve-inside-the-larger-pool) we obtain
```math
 \Omega(\sqrt{NL})\ \le\ \max_F\log_2 M(F)\space
 \le\ O_A\!\left(\sqrt{NL\min\{u,1+\log_2(N/L)\}}\right).
```
Here $`A\ge1`$ is fixed, $`L=\log_2 n`$, $`\ell=\log_2 L`$, $`L\le N\le L\ell^{3/2}`$. The maximum is over terms of price at most $`n^A`$, accepting at least $`n^{-A}`$ mass, with at most $N$ mixed clauses. In each, one predicate reads one region and the signed raw disjunction avoids that region. The same region can serve other clauses in either role. [The original half-mass minimum](https://github.com/amcnamara/research-complexity/blob/df2b4199dee33efc11151886f36abde753041394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/address.md) uses conjunctions of the given raw parts with implications on the **entire** weight slice. All upper bounds use such conjunctions. The lower tests also work against arbitrary predicates as list entries. The list is chosen before drawing the winner.

**Open for unrestricted incidence.** Write $`\lambda=\log_2 m`$, $`\nu=\log_2\lambda`$, $`N_*=(c\nu)^2/L`$ with [the assigned seed parameters](https://github.com/amcnamara/research-complexity/blob/6910cf8f0f4a908bd0282d2a1e5496a3cbc398e5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/reserve.md#target-and-model). In this range the extra logarithm inside the square root is $`O(\nu)`$. Uniformly we get $`\log_2 M(F)=o(c\nu)`$ for $`N=o(c^2\nu/L)`$. I did not establish whether $`N=o(N_*)`$ suffices in full generality or whether there is any loss in the optimum. A fixed multiple sufficiently small in terms of $A$ of the respective sufficient orders gives coverage by $`\lfloor2^{2^{-19}c\nu}\rfloor`$ entries. Sufficiently large multiples of $`N_*`$ already admit density counterexamples with one outside region. The [overlapping example](https://github.com/amcnamara/research-complexity/blob/df2b4199dee33efc11151886f36abde753041394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/shared.md) reads raw bits in the predicate's own region and is ineligible.

## Which hypotheses remove the loss?

| Scope | Log list cost | Mechanism |
| --- | --- | --- |
| At most $u$ outside regions per clause | $`O_A(\sqrt{(1+u)NL})`$ | [Geometric cut removal, (9)–(11)](cuts.md#one-outside-region-first) |
| Arbitrary outside regions, signs, widths and repetitions | $`O_A(\sqrt{NL(1+\log_2(N/L))})`$ | [Expose high-use positions, then list rare wide failures, (12)–(13)](cuts.md#remove-large-width-on-a-product-input) |
| Labels partitioned among $d$ orders, each raw part entirely earlier than its predicate in its order | $`O_A(\sqrt{dNL})`$ | [Conditional copies and the chain rule, (14)–(19)](order.md) |
| In one order, each later bit read by at most $s$ earlier predicate regions | $`O_A(\sqrt{(1+s)NL})`$ | [Charge conditional divergence to actual queries, (20)–(24)](reads.md) |

In the cut argument the group lists multiply. Missed masses add under the same product law, with no renewed independence assumption given earlier passage. A cut can meet the whole ambient support. [The comparison of simultaneous regional reports (1)](law.md) pays for moving the **final** missed event to the plant. For any event on fixed reports of $`L\ell^{O(1)}`$ bits per region it bounds actual mass by $`2^{-\omega(L)}`$ plus $`2^{o(L)}`$ times the square root of its independent probability. It uses the last thinning left random by the specified pool selection and stops the moment argument within the interpolation order. Two bits per clause per region suffice here.

[The cyclic example (25)–(26)](reads.md#an-obstruction-to-making-the-query-bound-uniform) uses $`\Theta(\log(N/L))`$ regions when $`N/L\to\infty`$. Every raw position is used by every other predicate region in its row. Even after a branching transcript at the target cost, the maximum number of earlier regions querying one bit in the specified procedure still grows at that order. Yet the actual worst-case scale $`\Theta(\sqrt{NL})`$ of the constant-incidence problem is attained by this example. It separates the cost of this proof strategy from necessity.

## What would decide the open case?

[The finite equivalence (27)–(32)](finite.md) removes the planted distribution from the uniform conjecture, with the separate pure raw conjuncts of the count model permitted. On finite independent bits of any strip bias let $Q$ be any law on passers of $j$ mixed clauses as above. Let $D$ be its divergence from the independent law and $H$ its graph entropy for compatibility of choices. The missing uniform estimate is equivalent to
```math
 H^2=O(jD)
```
with an absolute constant over these templates. The reverse direction uses finite blocks with pure guards fully charged and simultaneous estimates on the same injections. An unbounded family of ratios would defeat the uniform assertion. The smaller-count implication also has a scale constraint explained after (32).

[The erasure test (35)](erase.md) is another sufficient route. It concerns only one region and an arbitrary outside failure set. The conditional divergence on randomly hidden bits sums to at most the original deficit across captured batches. Ordinary mutual information can exceed that charge by a logarithmic factor on just one copied bit. The remaining question is whether a cheaper distribution of choices always compensates for this. Equations (35)–(37) separate the proposed inequality from the proved averaging and reductions.

## Transfer to HOST

Under [HOST's noncanonical binary list bound](https://github.com/amcnamara/research-complexity/blob/a5b46b2af28859caf067c463a686fe3bd2bff08f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/choices.md#which-lists-are-covered), each sufficient short-list regime excludes a dense term rejecting all required losers. This premise can accommodate separate raw conjuncts in the original model. Density alone proves only coverage.

There is also a different test. With $J$ clauses needing a **specified supplying region**, [the shared scan (33)](supply.md) gives log list size $`O_A(J+L)`$. If every clause needing such a choice is counted and [HOST (4)](https://github.com/amcnamara/research-complexity/blob/a5b46b2af28859caf067c463a686fe3bd2bff08f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/choices.md#choosing-one-supplying-region-in-unrestricted-mixed-clauses) applies, rejection requires $`J=\Omega(k)`$. Thus for terms consisting only of the stated mixed clauses and local conjuncts there is already a conditional exclusion throughout $`N=O(N_*)`$, since $`N_*=o(k)`$. A [pure raw parity control](supply.md#why-the-unmarked-raw-clauses-matter) forces $`\Omega(L\ell^2)`$ bits of region choices while one binary entry suffices. One cannot omit arbitrary additional pure raw clauses in counting $J$. There is no new unrestricted negation lower bound or claim about circuit redesign.

**Timing and recipient.** The starting prediction recorded on December 26 at 23:28 UTC was that preselected conjunctions suffice under HOST's rejection estimates, and the earlier product proof handles a common outside split on limited support. The first transfer test was the directed cut with one other raw region. [HOST's published decision at 23:32 UTC](https://github.com/amcnamara/research-complexity/blob/a5b46b2af28859caf067c463a686fe3bd2bff08f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/choices.md#which-synth-comparisons-change-the-test) adopts the [earlier count result](https://github.com/amcnamara/research-complexity/blob/df2b4199dee33efc11151886f36abde753041394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/count.md) for the stated support only, while permitting noncanonical identifiers with different predicates per clause. [HOST's handback](https://github.com/amcnamara/research-complexity/blob/b0d6c991f088a62f03dbc905e6a73a78a16bcc36/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/result.md) retains the direct rejection tests. The [supervisor cutoff comparison](https://github.com/amcnamara/research-complexity/blob/b1786a612b789a86e3379ca4a4e7f5d513af8fc5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/2026-12-26-235217-cutoff.md#L48) records the present simultaneous report transfer for missed mass. I found no published HOST decision on this ticket's further deductions through revision `39835309c`. The recipient tests above remain proposed uses.

## Verification

[Source comparison and coverage](sources.md) distinguishes the cited theorems, formal leads and the hand proofs here. These are candidate results without independent CHECK or a priority claim.

* [Many.lean](Many.lean) checks the order-prefix crossing, the overwrite expansion with integer values and its absolute envelope, and assembling group choices with full-slice implications. Under Lean 4.19.0 with trust zero, `orderPrefix`, `expand` and `envelope` report `propext` and `Quot.sound`. `compose` uses `Classical.choice`. The analytic estimates, entropy inequalities and asymptotic applications are hand proofs.
* [test.py](test.py) checks 6,858 score identities, 2,032 overwrite envelopes and 120 joint events, including adversarial choices made before the last thinning. It checks 400 conditional unions, 120 cut systems with 1,759 passing words and 1,389 strict implication enlargements, 840 query charges and 480 compulsory reads. The probability identities use rational arithmetic. Entropies and square roots use floating point.
* [erasure.py](erasure.py) checks the hidden-bit averaging step on 16 laws, 1,024 masks and 1,458 nonempty local comparisons. It does not verify the proposed bound (35).

From the repository root with the pinned sibling checkout,
```sh
ticket="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-many"
python3 -B "$ticket/test.py" &&
python3 -B "$ticket/erasure.py" &&
node graph/github_math.cjs "$ticket"/*.md &&
node --test graph/test_markdown_math.cjs &&
(
  cd ../math || exit 1
  lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Many.lean"
)
```
