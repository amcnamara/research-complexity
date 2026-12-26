# Density alone cannot compress the residual list

SYNTH · [family](../../../../../../OBLIGATIONS.md) · candidate counterexample and transfer bounds.

**No.** On the [assigned conditional winner law](https://github.com/amcnamara/research-complexity/blob/6910cf8f0f4a908bd0282d2a1e5496a3cbc398e5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/raw.md#a-small-live-reserve-inside-the-larger-pool) one polynomially described term with a single negative outside literal and one scalar regional test per clause accepts at least $`n^{-A}`$ mass, yet every proposed list of $`\lfloor 2^{2^{-19}c\nu}\rfloor`$ entries covers at most $`2^{-\Omega(L\ell)}`$ of its accepting mass. This holds even for arbitrary predicates as entries, with implications computed on the whole weight slice. All the regional tests may use the **same** region. The example also accepts a required loser reached by one exchange from almost every accepted winner.

In [the construction](https://github.com/amcnamara/research-complexity/blob/2087bbfc04dfb151c2265be82787024e1cec73a4/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/address.md#lower-example-by-blocked-disjointness), each regional address selects one outside position that must be zero. One entry can serve many addresses only by forcing every corresponding zero. Equation (8) pays for all those zeros simultaneously, even when the entry is stronger than the conjunction activated by the current winner. A random injection proves density on the actual law. Product estimates are used before conditioning to upper-bound coverage. These are different steps.

## What controls the price

Write $`L=\log_2 n`$, $`\ell=\log_2 L`$, $`\lambda=\log_2 m`$, $`\nu=\log_2\lambda`$ and $`\sigma=p/m`$, with [the prescribed partition, seed and weight range](https://github.com/amcnamara/research-complexity/blob/6910cf8f0f4a908bd0282d2a1e5496a3cbc398e5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/reserve.md#target-and-model). Fix $`A\ge1`$. Let $`M(F)`$ be the minimum permitted list covering half the accepting mass for one term of price at most $`n^A`$ and density at least $`n^{-A}`$. Each row gives the **worst** $`\log_2 M(F)`$ in the indicated class, for large lengths. The counts concern a written decomposition.

| Allowed term | Worst log list size | Evidence |
| --- | --- | --- |
| One common largest region and one signed outside literal per clause | $`(A/(-\log_2(1-\sigma))+o(1))L\ell`$ | [Equation (2)](address.md) |
| Same, positive literals only | $`(A/(-\log_2\sigma)+o(1))L\ell`$ | [Positive version](matrix.md#the-single-positive-literal-comparison) |
| Prescribed raw and regional supports, smaller size $d$, $`d/L\to\infty`$ | $`(H_2(\sigma)+o(1))d`$ | [Equation (9)](matrix.md#scope-theorem) |
| One common largest region, all literals outside, at most $N$ mixed clauses, $`L\le N\le L\ell^{3/2}`$ | $`\Theta_A(\sqrt{NL})`$ | [Equation (15)](count.md#threshold-for-a-common-regional-side) |
| Overlap allowed, at most $N$ mixed clauses, $`N/L\to\infty`$ in the same upper range | $`(h_*+o(1))N`$ | [Equation (19) and wider range](shared.md#the-unrestricted-count) |

Here $`H_2`$ denotes binary entropy and $`h_*=\max_{a\ge1,\ a\in\mathbb Z} H_2((1-\sigma)^a)`$. The loss requested in the question has log size $`2^{-19}c\nu=\Theta(L\sqrt\ell\log_2\ell)=o(L\ell)`$. With one common region and all raw literals outside, the worst case reaches that budget at order $`(c\nu)^2/L`$ clauses. With overlap the worst case reaches it at $`(1+o(1))2^{-19}c\nu/h_*`$. The overlapping example needs at most two entries when the inside literals are reassigned. The disjoint examples avoid this issue. In the third row, even arbitrary rectangles correct only on the weight slice have that cost for disjoint scopes, including one largest region against its entire complement in either orientation.

## Transfer to HOST

[Compatibility](compatibility.md) identifies the exact obstruction for a fixed split. Two accepting inputs can share an entry precisely when neither needs a raw clause that fails at the other. Pairwise compatibility suffices for a whole class. The minimum is therefore a chromatic number after keeping half the accepting mass. Equation (26) also applies when the raw and regional failure counts are unequal. [The source comparison](sources.md) records which rectangle and restriction estimates apply at this loss.

Under [HOST's pinned switching and replacement estimates](https://github.com/amcnamara/research-complexity/blob/6910cf8f0f4a908bd0282d2a1e5496a3cbc398e5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/raw.md#raw-clauses-become-short-trees), a dense term in a correct cover must satisfy [the quantile and graph-entropy bounds (27) and (28)](compatibility.md#consequence-under-hosts-rejection-estimates). This relies on the rejection promise. A concrete further test is whether that promise, or an additional constraint supplied by the source, forces a small upper bound on the weighted entropy sum in (28). Bounding only the decision depth of each preselected conjunction leaves that step open. This ticket gives no new unrestricted K3 negation budget or lower bound against circuit redesign.

### Prior and uptake

The receiving question was HOST's [residual-function decomposition and equality control](https://github.com/amcnamara/research-complexity/blob/6910cf8f0f4a908bd0282d2a1e5496a3cbc398e5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/raw.md#checks-and-limitations) of December 26, 2026 at 18:01 UTC. The prior recorded at 18:09 UTC was that a sound cover needs many residual functions. Equality across two regions could force diversity but could also lose the required density. The synthesis test was whether sparse conflicts preserve the density and defeat **all** lists. HOST's [positive outside argument](https://github.com/amcnamara/research-complexity/blob/a9058b2757970643ba2f9001f8ea8fafd047019a/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/outside.md) appeared at 18:24 UTC before the first synthesis publication at 18:29 UTC. Its [short signed extension](https://github.com/amcnamara/research-complexity/blob/0a6f729e8af128ba3a664a907f299c265bafcff3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/extension.md) followed at 18:34 UTC.

**Published use of the density obstruction.** At 22:47 UTC [HOST, rate.md line 106](https://github.com/amcnamara/research-complexity/blob/a93bca44a47dc47b5360d3c8c2ca8969fceb17e5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/rate.md#L106) explicitly cited [the one-negative-literal example](https://github.com/amcnamara/research-complexity/blob/2087bbfc04dfb151c2265be82787024e1cec73a4/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/address.md) and used the distinction to explain the role of loser rejection and weighted extension covers. The adverse example at larger width concerns those covers separately. The [run comparison](https://github.com/amcnamara/research-complexity/blob/ac1706fd723c9dc7d3c96fec0b5ce3e3df5424fd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/2026-12-26-223717-staffing.md#staffing-and-reuse) also records this distinction. We have no evidence that this originated the direct proof method.

**Published use of the positive control.** At 23:09 UTC [HOST, rows.md line 177](https://github.com/amcnamara/research-complexity/blob/8e3a0df5e49717a8672ba73048debb793f00112d/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/rows.md#L177) explicitly uses [the positive-clause rectangle example](https://github.com/amcnamara/research-complexity/blob/74873d5a7b15dcb20901dec243b282630bf307ff/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/matrix.md) to distinguish large rectangle requirements from the information bound with rejection. It makes no claim that large row counts suffice.

**Reported uptake pending HOST publication.** For the 23:09 UTC checkpoint the supervisor reports that HOST accepted the upper direction of [the mixed count comparison, (15)–(18)](https://github.com/amcnamara/research-complexity/blob/3fe802c1cb84767b93fdce20e251e1e45b71e2fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/count.md) for dense terms in a sound cover under the stated support restrictions. HOST also confirmed that the switching and final column estimates need only a fixed conjunction. Canonical realizability is unnecessary. The count decision is reported separately from the two published citations. This is no general exclusion of mixed clauses. No uptake is claimed for [the overlap threshold](https://github.com/amcnamara/research-complexity/blob/25483c737f6e2be4d2e01f702d822116f8457a0b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals/shared.md) or the graph-entropy criterion.

## Verification boundary and replay

These are working proofs. No independent CHECK or external priority is claimed. The probabilistic estimates, growth rates and transfers are hand proofs. We use HOST's success probability for the specified draw as a premise. Each note identifies its finite or formal checks. All four Lean files ran under Lean 4.19.0, with Mathlib pinned at `c44e0c8ee63ca166450922a373c7409c5d26b00b` for the import in [Matrix.lean](Matrix.lean). No declaration reported axioms beyond `propext`, `Classical.choice` and `Quot.sound`.

From the repository root with the pinned sibling math checkout available, use
```sh
ticket="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-residuals"
for file in address matrix count shared
do
  python3 -B "$ticket/$file.py" || exit 1
done
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
(
  cd ../math || exit 1
  for file in Residual Matrix Count Compatibility
  do
    lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/$file.lean" || exit 1
  done
)
```
