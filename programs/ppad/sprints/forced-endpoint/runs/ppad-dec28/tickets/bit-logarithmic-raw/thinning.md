# Thinning the lanes without revealing the site

Use [the grid, controls and parameters](result.md#quantitative-construction). For every site we will put a distribution on controls and couple it to one distribution on mixed boards. Two different conditions matter.

* **Marginal law.** The final distribution is independent of the choice of site, after averaging over controls there.
* **Retention.** After fixing any one of those controls, a specified short raw transcript survives with probability at least one half. The chosen transcript may depend on the entire control.

All spaces here are finite. This randomization is used only for counting. The output procedures remain deterministic.

## A common final law

At a site fix the simple path of [the construction](result.md#interior-lanes). In each directed bundle choose a uniform set of the prescribed number of lanes independently of all other directed bundles. Use each selected lane on **both** sides of its wall. Given the walls, use independent uniform injections from the active outputs of each cell into its active inputs. An injection specifies exactly which input is mated to each output. Include the inlet pin among inputs.

Write $`D=d\deg(v)`$ at cell $v$, using its degree in the undirected $L$ by $L$ cell grid inside $X$. This varies by location but is always at least $d$. Here are the four local cases before the switch.

| Cell | Control inputs | Control outputs | Inputs deleted | Outputs deleted | Matches surviving lane deletion |
|---|---|---|---|---|---|
| Outside path | $D$ | $D$ | $0$ | $0$ | $D$ |
| Pin | $`D+1`$ | $`D+1`$ | $0$ | $1$ | $D$ |
| Internal path | $`D+1`$ | $`D+1`$ | $1$ | $1$ | $`D-1`$ or $D$ |
| Site | $`D+1`$ | $D$ | $1$ | $0$ | $`D-1`$ or $D$ |

For each active set of size $`d+1`$ erase one uniform lane at both ends, independently across those bundles. Keep every size-$`d`$ set. Erase any match containing a deleted terminal. The last column follows because losing two endpoints can remove two matches or just one, and the site may lose its unmatched input. In every cell independently keep a uniform subset of exactly $`D-1`$ of the surviving matches. Leave all other active terminals unmatched. In particular no new partner is ever assigned in this procedure.

The resulting wall sets are independent uniform size-$`d`$ subsets. Given **all** original wall sets and their deletions, each cell's final partial matching is uniform among size-$`(D-1)`$ matchings between the remaining inputs and outputs. Indeed permute the surviving input names and output names independently, fixing any removed names. The initial uniform injection law is invariant, erasing matches commutes with these permutations, and uniform selection of the remaining pairs also commutes with them. This action is transitive on the proposed size-$`(D-1)`$ matchings. To see this, take any bijection of the pairs of two such matchings, map the corresponding endpoints on each side, and extend by arbitrary bijections of unused names. Even the pin participates in this **local** symmetry because the choice of initial mates does not distinguish it. This relabeling acts only on assignments of mates at the cell. No shared lane is moved on its wall.

The local random choices were independent conditional on the original walls and their deletions. Their resulting laws depend only on the retained sets, so they remain conditionally independent given just those sets. Thus the final law can be generated from scratch without specifying the site or the path. Draw the reduced wall sets first. Then draw independent partial matchings of size $`D-1`$ on the retained terminals in each cell.

Finally activate an independent uniform lower switch and, with supply, an independent uniform upper red singleton. The extra seam outputs in $X$ and inputs in $Y$ are unmatched. These operations too are independent of the starting site. This proves the common law, including all shared-wall correlations. Use the final **tables** as board indices, even if different tables happen to print identical physical colours.

## Legality and exact charges

Put $`J=L^2`$. Before the switch every cell in $X$ except the pin cell has one unmatched input and one unmatched output. At the pin cell there is one additional unmatched input. Activating the switch adds two unmatched outputs. Therefore the counts of positive and negative faces are

```math
(F_X^+,F_X^-)=(J+1,J+2),\qquad (F_Y^+,F_Y^-)=(2,0).
```

Every unused lower box is blank. The two lower charges are negative one and positive two. The upper charges are negative one and positive one if the upper red singleton is present, otherwise both zero with no supply. The resulting boards are legal, red and actually mixed at $X$. The full-face signs here come from the [terminal fills](routing.md), independently of the paths chosen by crossing tiles.

## Conditional survival

Fix an entire control, including every match. Choose one raw answer on its empty top. Its existence, blue vote and compulsory read are proved [here](result.md#the-compulsory-record). Use all probes up through the raw answer test including setup.

One fixed internal record changes under thinning with probability at most $`3/d`$.

* An absent terminal stays absent. A formerly unmatched terminal changes only if deleted.
* An old matched record is preserved if both endpoints of its pair survive and their pair is kept. Each endpoint is deleted with probability at most $`1/(d+1)`$ even given the whole control. After these deletions, at most one additional pair is removed, uniformly among $D$ when there are $D$ left. Conditional on the pair surviving the first step, the second loss probability is at most $`1/D`$.

This estimate uses fresh randomness **after** fixing the answer. There are at most $`4p`$ recorded positions. The probability any changes is at most $`12p/d=3/16`$. For each original physical query, also forbid contact with the supports of the chosen switch and top singleton. A vertex can lie in at most one support index, as the lower and upper supports are separated. Their total loss probability is at most $`p/M\le1/4`$. In [the exact-report versions](bounds.md#two-separate-global-reports), the corresponding enlarged supports and an extra allocation obey that same quarter bound. Thus

```math
\Pr[\text{retained}\mid\text{control}]
\ \ge\ 1-\frac{3}{16}-\frac14\ \ge\ \frac12 .
```

When retained, induction on successive probes replays the entire setup and raw test. Both the actual labels and the analytical list of underlying records and their values agree. No claim of independence among the probes is required.

## Why a physical name cannot serve two sites

For a final table $b$ let $`A(b)`$ be its set of raw blue answers. For each such name expand its actual setup and raw transcript by the fixed address convention on that table. If its records contain a unique distinct unmatched input in $X$, assign its cell to the name when it is a site. Use a fixed default site otherwise. Write $`T(b)`$ for the image of this assignment. It depends only on the final table, never on the control used to generate it.

A retained answer sees its old unmatched input and **no other unmatched input** in the expanded list, since the control had just that one. Consequently it is assigned the control's site. It is harmless that the algorithm sees only colours or that many other unqueried unmatched records arose on the final board. The expansion and the default assignment need not be computable from the observed colours. They certify a bound on multiplicity.

For each site $i$, averaging the conditional retention estimate and using the common marginal gives $`\Pr[i\in T(b)]\ge 1/2`$. Hence

```math
\frac{(L-2)^2}{2}\le\sum_i\Pr[i\in T(b)]
=\mathbb E\lvert T(b)\rvert
\le\mathbb E\lvert A(b)\rvert\le e .
```

The last step uses all-component correctness on red mixed inputs. No preservation of the old graph's paths is needed. [Thinning.lean](Thinning.lean) proves the loss, common-marginal counting and cap implications over integer weights, with [explicit premises](evidence.md#checks-and-formal-scope).
