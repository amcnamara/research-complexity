# Which proof-table bounds survive repeated NOT deletion?

**SYNTH · reuse · candidate under the reviewed HOST premises.** Keep the [one-deletion transfer](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md) as a sufficient criterion. Require a price for **one linked route**, or one jointly priced certificate for the whole suffix, before treating it as a simulation at a growing saving. A polynomial in the current circuit size at each deletion is compatible with the exact superpolynomial gap on the receiving language.

## Decision for the receiving team and HOST

I recorded the prediction before constructing the transfer. The [source ticket](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/result.md) expected compatibility to suffice for a common replacement wire and left the general price open. The [receiving verdict](https://github.com/amcnamara/research-complexity/blob/fc6cb3d241e44843ce4e99409f71c15058569e6d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-082058-hour-04.md#receiving-verdict-on-the-representation-transfer) already adopted that one-step use and tested reassociation. HOST had established the uniform comparison and moved on to adaptive overlap. My prediction was that the logarithms of the relative gate charges must sum to order at least $`K\log N/(p+1)`$, even after changing the languages. A polynomial in the current size could still suffice at each step. Both predictions hold under the reviewed premises. The new recommendation is to use (6) or (4) below for any proposed iteration. Adoption of this further criterion by another owner is unconfirmed.

Use [the reviewed HOST language](https://github.com/amcnamara/research-complexity/blob/e01b75a2b5c729205a7c7b29f0e980a2262d03b3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-uniform/review.md) at every sufficiently large length, with $`p=\lfloor\log_2\log_2 N\rfloor`$, $`K=2^p`$ and $R=K/(p+1)$. This is one total increasing bit in P. It asks whether all components of the selected spanning subgraph of a specified bipartite host have even order. Every edge bit is essential. The [logspace-generated source](https://github.com/amcnamara/research-complexity/blob/0552027316f3ac3e913b41a2ffeab9e3912947dd/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-schedule/schedule.md) has $2p$ NOTs and at most $2N$ gates. Every exact deterministic target with at most $p$ NOTs needs $`N^{\Omega(R)}`$ gates, and a positive circuit attains $`N^{O(R)}`$. The lower bound imports the review's finite torus description, separation and vertex splitting premises. I use its deterministic case only. Inputs, wires and two constants are free here. Charge each binary AND or OR and each unary NOT, even at an input. Depth, sharing and nonuniform redesign are unrestricted.

## Three tests

**1. Price the full route.** At step $i$ let $`S_i`$ be charged size plus $N+2$, $`b_i`$ the positive producer size, $`w_i`$ the table width and $`t_i`$ the number of failed prime parent queries. Charge

```math
P_i=b_i(w_i^2+w_i^3)+C t_i\binom{w_i}{\lfloor w_i/2\rfloor}+E_i
```

using one absolute $C$ from [the repair estimate](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/price.md). Here $`E_i`$ is the positive part of $`S_{i+1}-S_i`$ minus the table allowance, floored at zero, so $`S_{i+1}\le S_i+P_i`$. Each physical gate gets one table across all occurrences. Each producer gets one language, sound on all realizations and covering every pivotal positive. Choices can change at the next step. On every linked route from a fixed polynomial starting bound, [the three telescopes (6)](prices.md#three-necessary-prices) give

```math
\sum P_i\ge N^{\Omega(R)},\qquad
\sum\log_N(1+P_i/S_i)\ge\Omega(R),\qquad
\prod\frac{\log(S_i+P_i)}{\log S_i}\ge\Omega(R).
```

Some actual step grows at least as $`S_i^{2-o(1)}`$. Taking minima first gives one budget $h(N)$ in $(p,2p]$ where this obstruction applies simultaneously to every near-minimal source. Its index may depend on length.

| Promise | Decision |
|---|---|
| One polynomial bill in the original length for all new gates, including shared gates counted once | Would give a forbidden polynomial target. So would bounded total excess in the step exponents as specified in [the thresholds](prices.md#which-upper-hypotheses-are-strong-enough). |
| Producer and width polynomial in $N$ throughout, no failures or polynomial total repair charge, $`E_i=0`$ | Also impossible. Logarithmic width in $N$ suffices even with failures. |
| Producers at most $`S_i N^{O(1)}`$, same width and repair promises | Gives at most $`N^{O(p)}`$, already too small. |
| Good width on the supplied source alone | Even width one and a linear producer work for [the first merger](path.md#two-certificates-for-an-actual-step) with freedom to choose the producer. |
| Polynomial in the current size throughout | [Actual HOST routes](path.md) allow quadratic current producer size at width one, or a linear producer with polynomial width and no failures. Both finish at the reviewed hard size. |

**2. Locate the price threshold.** With linear current producers, zero failures and redesigns within the displayed charge, the smallest possible peak $`\log w_i/\log S_i`$ along a route is $1/3+o(1)$. [Equations (11)–(13)](masks.md) achieve it with all-column tables. Merge neighboring weight intervals. Share the lower recursion across calls and require each proof to avoid just the positions erased above it. The resulting products are rectangles. Real prime columns suffice to cover the full rectangular redesign at the cubic price. A cheaper implementation of those columns exists. Starting each next step from that cheaper output would change the budget, so the matching exponent is specific to the stated redesign rule. With failures, (8) forces nearly logarithmic width at the common hard step for near-linear producers. The general logarithmic **current** width estimate alone gives no polynomial iteration. A matching repair construction is open.

**3. Price one shared description.** [The joint language (2)–(4)](suffix.md) uses the original positive circuit and two extra binary gates per NOT. Freeze all NOT outputs as formal leaves. Require a proof of the answer and, for each NOT, its input or its formal output. Select proofs whose raw support is positive for the original answer. Feed the actual retained signals to their leaves and one to every deleted signal. A proof enabled on the true history supplies coverage. Recovery of the retained history supplies soundness. One charge now suffices for the entire suffix. With polynomial producer size the reviewed lower bound forces $`w\ge N^{\Omega(R)}`$ without failures and $`w=\Omega(R\log N)`$ even with failures, for **every** correct joint language. Separate good tables do not supply this one.

[The rank comparison (14)](ranks.md) bounds the minimum total charge over freely chosen joint producers by the maximum odd cut cost of the **same** retained rank, up to a factor linear in the number of possible records and the prefix cost. The converse bound uses the frozen sweep. On HOST the AND restriction already forces an expensive odd cut for every increasing rank of range $[0,K-1]$. The earlier prescribed-budget near-square bound and the larger power for other witnesses infinitely often are [compared separately](ranks.md#comparing-schedules).

**Where the implication stops.** A theorem supplying a new certificate on every current DAG would allow iteration. The usual polynomial gate estimate for that theorem still compounds. Our construction is existential along one route and supplies no theorem for arbitrary DAGs. No superpolynomial total-size gap for **one** deletion follows. The useful next distinction is whether a particular rule is closed on its own cheaper outputs with a cumulative price below (6). The restricted producer question and independent proof review are outside this comparison.

## Prior work and status

[Fathi, Lemma 7, Theorem 9 and Proposition 11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) account for transcript cuts, addition for private ballots and sharing a rank. [Kardeş v1, §5](https://arxiv.org/pdf/2612.00464v1#page=10) supplies the interval construction. Both PDFs matched the [source ledger](https://github.com/amcnamara/research-complexity/blob/9f5c64745ac45eeb9dc2031bb00307cb5daa2ed9/metrics/2026-12-25-circuits/documents.tsv). [Carme et al., Definition 2 and Theorem 2](https://arxiv.org/pdf/cs/0609015#page=7) supply the prime bottom-up residual construction. Their [Theorems 3–4](https://arxiv.org/pdf/cs/0609015#page=10) distinguish the top-down setting. [Loo, Theorem 3.1](https://arxiv.org/pdf/1511.00170#page=3) treats union-free families. The mixed per-gate rule and missed-product accounting come from [the transfer candidate](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/result.md). Its sharp one-step repair example pays that order already in its supplied guard. The deductions here concern the cost of reaching the next budget on the same bit.

Priority remains open. I searched the shared index for proof tables, successive elimination, composition, missed columns and rank bounds, with program vectors and lexical fallback for stale history vectors. I checked the offline academic graph and current public sources for limited negation, inversion complexity and residual tree automata. The graph uses S2AG CS v2 of 10 November 2026 with citing years from 2020, Crossref to arXiv of July 2026 and arXiv metadata through 25 December 2026. [Carme's published identifier](https://doi.org/10.1007/3-540-45007-6_13) resolves with the preprint. Reference and citation coverage is partial, especially for the December works.

## Replay and limits

From the repository root, with the historical transfer commit available, run

```sh
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-iteration
for m in Suffix Prices Tags Masks; do
  (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$m.lean") || exit 1
done
for f in proofs route masks; do python3 -B "$d/$f.py" || exit 1; done
```

* [Suffix](Suffix.lean) checks recovery and both directions under positive proof semantics. [Prices](Prices.lean) checks exact finite additive, multiplicative and powered comparisons and the existence of a jump. [Tags](Tags.lean) proves level-qualified declarations. [Masks](Masks.lean) proves avoidance decomposition, prime product coverage given the two column covers, and minimality given the threshold witnesses. Lean 4.19.0 passed. Recovery, avoidance decomposition and product coverage print no axioms. The others use only subsets of `propext`, `Classical.choice` and `Quot.sound`.
* [Compiler replay](proofs.py) verifies the digest of [the historical compiler](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/compiler.py). On 10,098 small circuits all 20,097 proper prefixes with the order condition gave exact answers. All 3,663 without it failed. [Route checks](route.py) visited 3,600,240 tagged root proofs on 80 circuits, checked 96,690 nested prefixes and tested four full size envelopes. Dropping the depth test allowed two premature declarations on the short OR branch control.
* [Mask checks](masks.py) verified 741 minimal columns, 629,734 pairs, 41,032 clipped word cases and 25 integer splits. Dropping avoidance changed 1,992 answers. These checks are finite. The mapping to physical circuits, gate counts, choice of split, asymptotics and rank comparisons include hand arguments. I did not rebuild the external hardness inputs. This is a synthesis candidate with no independent verdict.
