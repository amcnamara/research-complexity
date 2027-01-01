# What the pruned rank test establishes

The written claim is [almost full rank after optional pruning](pruned-rank.md) together with [incidence and alignment](incidence.md), both pinned at `d7f695bfaaf36aedfb1b67ddd588dcdfdfbe913c`. Use the stronger collision threshold $`h_0=\lceil N^{3/5}\rceil`$ proved in [the wall exceptions argument](pruned-rank.md#most-walls-still-need-a-nonzero-representative). Counting just the fraction of bad **groups** would not bound the fraction of exceptional **walls**.

For $`N=2^k`$ the comparison count is $`g\sim N^{9/5}`$. The physical addition bound is $`O(Nk^2+N^{21/20}k^6+N^{9/5}k)`$. For one simultaneous exposure, projection and pruning giving smaller coverage the surviving value rank is at least $`(1-2^{-\Omega(k)})g`$. This includes taking no further bypasses. The original full rank also needs the two height readings. The one fixed graph has no evaluation randomness or error. Its cost exceeds the independent-segment comparison bound. There is no lower bound on growth for true minima here.

## Lean checks

[Alignment.lean](Alignment.lean) verifies an adaptive counting argument. Fix a specification of the offending row in each of $`d_kd_n+1`$ distinct groups, including one summand outside the target line and one coordinate testing that fact. Condition on the weights other than the one designated weight in each group. The resulting vectors $`B_i+w_i L_i`$ are equations on the common map parameters. Their ambient dimension is checked by `parameter_count`.

Let $S$ be the set of tuples admitting a linear evaluation killing each vector but nonzero on every $`L_i`$. This includes each actual failure of the specification by evaluation at the corresponding map. In `forced` a dependent row gives one position at which every tuple in $S$ agreeing elsewhere must agree there too. The certifying evaluation is allowed to change. For an alphabet of $W$ distinct weights and $r$ selected groups, `forced_count` and `alignment` prove

```math
                              |S|W\le r W^r .
```

Indeed in an element of $S$ replace that coordinate by a free symbol and record its index. This is injective. The index factor corresponds to the choice of dependent row in the written union bound.

[Contacts.lean](Contacts.lean) verifies five implications used after physical pruning.

* `nonzero_summand` isolates a nonzero term of zero value when the sum vector is nonzero and evaluates to zero with all terms nonnegative.
* `two_contacts` forces the common action to keep both inputs given the two opposite strict inequalities and the two terminal ties, allowing other nonnegative penalties.
* `local_patch` takes a surviving finite list. It transfers a zero from the representative contact to the triple given the termwise link. If the forms there are continuous, nonnegative at the triple and the vanishing ones are positive multiples of the stated gap, their lower envelope is a fixed positive multiple on the nonnegative side sufficiently near the triple.
* `disjoint_triple` proves that two disjoint nonempty supports inside the triple would repeat the specified singleton pair under the third-label exclusion.
* `other_group` proves at most one tied ratio and a common neighborhood of the fixed strict choices for any other group satisfying the separation premise.

All nine reports under Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` give only `propext`, `Classical.choice` and `Quot.sound`. These results check implications. The graph realization, identification of the parameter equations, probabilistic incidence bounds and union over hypotheses, exposure, supply of the geometric premises, global rank proof and asymptotics remain written arguments.

## Exact local checks

[fixtures.py](fixtures.py) uses small fixed configurations with four smaller bits, one extra bit and integer arithmetic. A side has a two-label block and one singleton. Three ratio comparisons use the two sides. Prices come from two prescribed contacts or a given triple, with no fitted coefficients. The two centers have gaps zero and $b$, for extra bit $b$. All $`3^9`$ local action masks at the origin and the $`3^3`$ remaining masks after the six strict bypasses at the second center are tested for each applicable map. The two terminal contacts are imposed at their own gap zeros. The tests concern the local incidence group, with no other penalties.

| Projected images for full label $`(x,b)`$ | Centers | Masks tested | Both contacts | Centered differences |
|---|---|---:|---:|---:|
| $`H_x`$ | Both | 19,710 | 65 | 1,170 |
| $`H_x+b\sum_y H_y`$ | Both | 19,710 | 65 | 1,170 |
| $`H_x+b(\lvert x\rvert-1)H_0`$ | Both | 19,710 | 65 | 1,170 |
| $`H_x+bx_1(H_t-H_u+H_v)`$ | Second | 27 | 1 | 18 |
| Total | | 59,157 | 196 | 3,528 |

Here $`u,v,t`$ are the first three singleton words. The joint gaps are $`(x_1+x_2+x_3-1)^2+x_4`$. Small positive singleton perturbations keep the $t$ gap zero. Denominators are $`2^{19}`$ and $`2^{143}`$, cleared before all comparisons. Every mask giving both contacts kept all three ratio comparisons and gave the diagonal second differences at both scales.

Three smaller controls explain the exceptions.

* With a zero image and one pure image the first absolute value can switch on a whole projected wall. At the second center in the last row, lifts of $u,v$ with $`b=1`$ and weights three and one are both slack. The block's first comparison is tied at that center. Its dividing row projects to $`6H_t`$ although neither image lies on that line.
* Suppliers can alternate. Use the admissible origin images $`H_x+bH_t`$. With $`D_0=\min(h_u,h_v)`$, consider the two comparisons on negative quantities giving $`\min(D_0,h_u+h_t)`$ and $`\min(D_0,h_v+h_t)`$. At positive unequal $`h_u,h_v`$ on the $t$ wall just one of the two comparisons switches across the wall. Which one switches reverses as their order reverses. The two patches give jump pairs $`(1,0)`$ and $`(0,1)`$ at both scales. This is a separate local control for why one cannot assume a fixed supplier throughout a projected wall.
* Three grids of $`13^3`$ tuples of plane equations have respectively 11, 1 and 1 simultaneous alignments meeting the coefficient tests. Determinants check the incidences and the forced-coordinate property is checked on each grid.

These tests do not certify a large incidence family, full universal coverage or all real maps. Their role is to test the stated local identities against exact bypasses and degeneracies.

## Comparison and search coverage

The closest program evidence is [direct survival](../ac-charge-rank/survival.md), [folding](../ac-charge-rank/folding.md) and [transfer](../ac-charge-rank/transfer.md) at `c884a727c16f60abc1847e5d6f18caa3695ab425`. In direct survival the optional choice of representatives can avoid the large groups at an ordinary projection. The new result requires the postpruning functions themselves to exhibit the slope changes, using many overlapping groups, sparse shared pairs and a bound on unintended supplier directions. The change concerns this test on presentations. It leaves the stronger minimality question in [signed reuse](../../../../../../OBLIGATIONS.md) open.

The kernel count uses [Sauer, Theorem 1, pp. 145–146](https://www.sciencedirect.com/science/article/pii/0097316572900192). For the absence of large empty rectangles compare [Axenovich, Sereni, Snyder and Weber, v1, proof of Theorem 1.2, part (A), p. 7](https://arxiv.org/pdf/2002.10930v1#page=7) and the [journal record](https://doi.org/10.1137/20M1321760). Their random bipartite graph argument tests two equal-size subsets in equal parts. The hit estimate here uses unequal parts and two exclusive colors per group. It must coexist with bounds on collisions and shared pairs for every small-support pattern. Both counting arguments needed here are given directly.

On January 1, 2027 I compared the published sprint index under pruning, wall rank and contacts, semantic public matches on sparse sets, projections, bipartite incidence and empty rectangles, and the primary sources above. The local academic graph covered arXiv 316 with changes through December 29, 2026, the November 10, 2026 S2AG CS subset with citing years from 2020, and July 2026 Crossref links. The Sauer DOI returned 297 citing records and no references in that subset. I found no preprint identifier for it. Both identifiers for the bipartite paper led to the same record with 12 citing records and 18 references in the CS subset and one Crossref citing record. I did not resolve every edition or inspect every citation. Priority and independent review remain open.

## Replay from the checkout root

```sh
d=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-escape-pruned-rank
python3 -B "$d/fixtures.py"
node graph/github_math.cjs "$d/incidence.md" "$d/pruned-rank.md" "$d/checks.md"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Alignment Contacts
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
```
