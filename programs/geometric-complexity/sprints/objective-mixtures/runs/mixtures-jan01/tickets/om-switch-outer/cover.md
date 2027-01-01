# Formal checks through termination

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · verification addendum to [the subexponential claim](trace.md) at `d1ce277fa2acc517dd8cf9d358d5faa4d649c3df`. Same outer polytope, zero target, mask simplex and external comparison premise. No change in bound or polynomial status.

[Cover.lean](Cover.lean) now checks both inductions in [section 4](trace.md#4-nested-word-families) on finite label sets. The definition `test` iterates simultaneous removals for exactly $k$ passes at each positive depth. For soundness `passes` handles a removed label in any round and `sound` handles the depth. On rejection `average` counts the incidences in the **final** optional set. The theorem `rejection` gives a failed child with the smaller count on that actual set. Theorem `complete` proves (8) with integer powers, and `root` uses the size of any fixed supporting family. The leaf is allowed to return true on overlapping arguments, which never occur from disjoint inputs. Theorem `terminal` combines coverage with the first nonzero integer sign and the residual recurrence through termination.

[Budgets.lean](Budgets.lean) checks the mass, singleton and pair estimates at the interfaces of those inductions. In `Budget` the last two inequalities of [equation (5)](trace.md#2-a-certificate-for-one-family-of-words) are summed over singletons and unordered pairs of $W$ respectively. This is equivalent by hand to the displayed form. Every $S$ contributes $`|S\cap W|`$ singleton terms and $`\binom{|S\cap W|}2`$ pair terms. Conversely take $W$ of sizes one and two in the respective inequalities. These sums are used only in the proof. No list of all $W$ is paid in the lift.

* `atExposure` derives acceptance from the integer depth estimate for a fixed family with arbitrary nonnegative weights, given admission of a budget on the scaled row. For $`j=|A\cap U|`$ and $`m=|A\cap W|`$ the three contributions per unit weight are $`g_0(j)`$, $m(1-j)$ and $`\binom m2`$. They equal the mass, summed singleton demand and summed pair capacity by the mask identities. `regroup` bins all masks missing $U$ by the actual set $`A\cap D`$. The theorem `fits` checks that these weights satisfy the budget when the intersections have the stated size bound.
* `atContact` allows an independent witness in each accepting leaf. Its hypotheses include the digit readings and the expansion $`b_{U\cup W}^\top y=r(r-1)(c-d(W)+p(W))`$ with $c,d,p$ the three quantities at the leaf. The proof uses `Budget.nonneg` and `perturb`, including cancellation of all earlier digit readings. It derives the nonnegative initial sign for every mode $01$ word from the coordinatewise error, the strict norm bound, nonnegative scale, positive chain multipliers, lower residual bound, terminal zero and acceptance at every live prefix.

The identification with pair coordinates, expansion, supply of these hypotheses by the comparison lift, Farkas existence, witness caps, size estimates, other modes and common dilation remain hand arguments. These author checks make no independent review or priority claim.

Run from the repository root. All sixteen new axiom reports used only `propext`, `Classical.choice` and `Quot.sound`.

```sh
(
  set -eu
  dir="$PWD/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer"
  t=$(mktemp -d "${TMPDIR:-/tmp}/switch-cover.XXXXXXXX")
  trap 'rm -rf "$t"' EXIT
  cd lean
  export LEAN_PATH="$t:$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  leancmd=$("$HOME/.elan/bin/elan" which lean)
  cd "$dir"
  for f in Trace Cone Prefixes Cover Budgets; do
    "$leancmd" -j2 --trust=0 -DwarningAsError=true -o "$t/$f.olean" "$f.lean"
  done
)
```
