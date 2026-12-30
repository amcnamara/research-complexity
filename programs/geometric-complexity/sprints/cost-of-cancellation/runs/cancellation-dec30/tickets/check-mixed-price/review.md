# Independent check of the mixed price statements

**Confirmed in the stated models.** [Independent proofs](proof.md) · [Prior work](comparison.md) · [Exact tests](stress.py)

## Decisions and dependencies

1. **(i) Confirmed.** For a fixed finite signed graph computing the assigned function, one common baseline and all the two-entry changes exist simultaneously, arbitrarily near zero. The table gradient differences are the specified positive coordinate rows and $`J=ZS`$. This checks [reuse.md, Sections 1–2, (9)](../paired-chains/reuse.md#1-probes-from-one-base-price) in the given independent coordinates. It uses the zero axes, independent private prices, strict score inequalities, continuity of finitely many translated gaps, open-cell differentiation and a triangular adjoint with the **probe** bits. Bounded absolute error on all real inputs suffices by positive homogeneity and a ray limit. Branches are taken on the graph with biases removed.
2. **(ii), finite claim confirmed.** Given those row identities, [Section 3, (11)](../paired-chains/reuse.md#3-disjoint-intervals-exceptions-and-shared-directions) holds for every choice of probes and every gate subset. The proof uses only dimension of sums and intersections, a common row per physical gate and counting modes with a nonzero contribution. It applies to the row space of the actual aggregate on $H$, including exact internal cancellations.
3. **(ii), asymptotic claim confirmed.** For the stated scales, $`G=O(n^2\log n)`$ and every nonnegative $`r=o(n/\ell^7)`$, [equation (12)](../paired-chains/reuse.md#3-disjoint-intervals-exceptions-and-shared-directions) follows with $`H=\{g:d_g\gt r\}`$. It uses the finite claim, $`k_s=(s-1)m`$ and the individual cap $T$. For total missing dimension $R$ the independent estimate is $`mR(R+T)\le2TGr`$. It handles concentration in the least frequent blocks.
4. **(iii) Confirmed separately.** For $`h=1`$, all offsets zero and local exactness, [Section 5](../paired-chains/reuse.md#5-a-priced-obstruction-to-separated-alternatives) requires at least $`Mp^2`$ alternatives and $`Mp^2-1`$ physical binary maxima in the terminal reduction. This uses a finite product of small inputs, additivity across the three groups, attainment and coverage by the root and input slots. Within-group functions may be arbitrary and shared. No part of (i) or (ii) is needed. [Cartwright and Chan's Proposition 1 also implies the alternative count](comparison.md#direct-application).

The first missing implication for the signed obligation is a charge for excluding inconsistent choices when a gate can contribute to many modes and later signed operations can cancel. The rank constraint allows such reuse. Expanding intermediate maxima into terminal alternatives would need a separate bound on the cost of that expansion. No verdict here on projection or tagged-face realization, supporting geometric constructions, schedules, exterior-rank restrictions, other costs or priority.

## Independence and source

The board freeze preceded source identification and new evidence access. This was a reused reviewer with fifteen earlier checks, including signed circuits, restriction and tie arguments, shared charges, rank, cut and tree sums. Prior exposure to related summaries cannot be excluded. The public result retains the detailed exposure and adverse test.

The frozen test proposed simultaneous translations, a forward derivative comparison, a quotient by the aggregate contributions, concentration at the smallest blocks and exchanges of private markers with sharing. The parent uses related ideas, especially the marker argument. Independent checks here include stabilization by successive open restrictions, evaluation of both executions by one dual residual, an exact finite deficit inequality and the tests below.

I used the final [supervisor citation](../../reports/2026-12-30-112327-alignment-pause.md) of [paired-chains](../paired-chains/result.md) at `b0756cfbadd5e33e413c54979c9e52bd39c4b310`. I verified the full pinned tree of seven ticket files plus [its result](../../results/paired-chains.json) by SHA-256 and read the reviewed text from those Git objects. The price conventions correspond to [control.md, (2)–(3)](../paired-chains/control.md#1-the-price-space-and-the-test). The statement gives independent price variables directly. No earlier geometric result, sorting theorem, empirical output or parent formal certificate is needed as a premise.

## Verification coverage

Run from the repository root.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-mixed-price
python3 -B "$d/stress.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Recession Branches Charge Terminal; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
```

All nine printed declarations passed Lean 4.19.0. Each lists exactly `propext`, `Classical.choice` and `Quot.sound`.

| File | Checked implication | Premises or work left to the written proof |
| --- | --- | --- |
| [Recession](Recession.lean) | Ordered biased and unbiased recurrences and a bounded ray error imply exactness on that direction | Normalize the given graph and use target homogeneity |
| [Branches](Branches.lean) | A finite continuous family stabilizes on a nonempty open subset. The adjoint residual yields the switched equality from the two slope systems | Score margins, translations, continuity, open-cell derivatives and existence of the triangular solutions |
| [Charge](Charge.lean) | Row coverage and aggregate containment imply the weighted block inequality. Bounded deficits imply the quadratic prefix and budget bounds | Identify the given coordinate basis and actual row space, choose the threshold and take the asymptotic limit |
| [Terminal](Terminal.lean) | Marker compatibility, separated values bounded low off the compatible set and a strictly higher attained value there imply both counts with root and slot coverage | Evaluate the actual function on the small grid and restrict to reachable vertices |

The Python check used exact integer slopes and rational ranks. It verified the common perturbation against actual gap signs, including ties persistent only at the baseline, only at probes or on both. Substituting the baseline adjoint failed on all 49 probes. Two gates each serving every mode had rank one separately and zero together. The charge held for all 512 subsets on nine gates and 61 selections on 130 gates. Of 82,194 small deficit vectors, exactly 135 attained the prefix bound. The three-group grid had 1,152 inputs and 24 compatible triples. Of the 276 conflicts, 264 used the first exchange and 12 required the second under the prescribed rule. These are finite stress tests.
