# Verifying the weighted depth by induction on the actual tests

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · formal addendum to [the shorter depth](charges.md) at `59c81672946b11d903fca46c8842c83dd92fe508`, with the same direct model, zero winner and comparison premise. This supplies the weighted acceptance induction and the split budget behind the $`\exp(O(\sqrt r\log(r+2)))`$ estimate. It does not lower the bound.

[Weighted.lean](Weighted.lean) uses the same `test` and stable removal as [Cover.lean](Cover.lean). The permanent charge $`c_A`$ is zero on unhit masks at the start of a step. Define its outstanding part $`l_A=c_A\mathbf1_{j_A\lt3}`$. In addition to the load cap of two on each optional label, maintain

```math
 \begin{aligned}
   c_A T&\le k w_A,\\[0pt]
   2|D|+\sum_A l_A\max(0,s+1-m_A)&\le 2k .
 \end{aligned}                                                       \qquad (1)
```

The second line accounts for all departures without storing their times. Removing one label increases the sum by at most its current load. Assigning new charge costs zero in that sum because every charged mask then has at least $s+1$ optional hits. Requiring a label can only reduce the outstanding part. The first line persists since $T$ decreases weakly.

The score $`\sum_A c_A\min(j_A,3)`$ increases by the load of the required label after any assignment, hence by at least one. At a rejecting leaf the load bound and (1) give $`s\sum_A l_A\le2k`$, while $`T\gt sG`$ and the first line of (1) give $`s\sum_A(c_A-l_A)\lt k`$. Therefore the score times $s$ is strictly less than $7k$. The theorem `Bound.accept` uses the score **plus the remaining depth**. Once this sum times $s$ reaches $7k$, a rejecting ordinary leaf at the final optional set contradicts either the score bound or stability by the induction on a child. `SwitchWeighted.root` starts with zero charge.

[Split.lean](Split.lean) supplies the ordinary leaf implication. It partitions each missed intersection by induction, adding one full block at a time. It checks the resulting support, mass bound, exact aggregate singleton coverage and pair inequality on every optional word. For masks meeting the mandatory labels the zero allocation suffices, including the extra mass on three or more hits. Summing the resulting inequalities checks the budget when $`T\le sG`$. The theorem `SwitchWeighted.atExposure` combines this with the actual root test for $`7k\le sn`$, where $n$ in the Lean statement is the depth. Its only geometric interface is that a budget on the given scaled law yields an ordinary leaf for disjoint inputs. There is no restriction on the number of positive weights.

For the converse use [the contact theorem](cover.md) at this same depth. As before, pair-coordinate identities and admissibility of the scaled law, hypotheses supplied by the comparison lift, exact polyhedral realization, size, other modes and common dilation are hand arguments. These are author checks. The [independent review of the original depth](../om-check-trace/review.md) at `41e5c6223` had different coverage. Parallel [depth](../om-check-depth/Depth.lean) and [leaf](../om-check-depth/Leaf.lean) checks at `b67791ab6` and `58e903226` also use a deficit for missing labels. Their `accepted` theorem takes a normalized law and individual budgets. Here `atExposure` takes the directly scaled weights and the budgets aggregated over every optional word, with the same test definition as the contact theorem.

Run from the repository root. All sixteen new reports at trust zero used only `propext`, `Classical.choice` and `Quot.sound`.

```sh
(
  set -eu
  dir="$PWD/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer"
  t=$(mktemp -d "${TMPDIR:-/tmp}/switch-weighted.XXXXXXXX")
  trap 'rm -rf "$t"' EXIT
  cd lean
  export LEAN_PATH="$t:$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  leancmd=$("$HOME/.elan/bin/elan" which lean)
  cd "$dir"
  for f in Trace Cone Prefixes Cover Budgets Weighted Split; do
    "$leancmd" -j2 --trust=0 -DwarningAsError=true -o "$t/$f.olean" "$f.lean"
  done
)
```
