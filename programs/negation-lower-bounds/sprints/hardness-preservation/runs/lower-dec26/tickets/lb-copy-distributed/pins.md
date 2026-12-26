# How much of a discarded copy needs to be high?

The ticket fixes **every** flag of a discarded copy high. The [distributed bound (10)](tradeoff.md) resolves that test. Here are a limitation of that map and a way to remove the need to set the discarded site bits high. The latter gives a second fixed map and preserves the same gate budget.

## Changing one discarded input per group

Choose a retained half leaving a discarded copy in each group of [the pooled construction](pool.md). Such a choice exists since $`p=o(t)`$. In one discarded copy per group set all sites low and every other flag high. The other discarded copies stay high. All these are accepting assignments. Indeed the [original designated sites](https://github.com/amcnamara/research-complexity/blob/4e4a2f6b42367488ee1443b35d454acc5f42b394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md#sites-with-fixed-names) use nonloop arcs. Keeping one copy of every loop, the internal split paths and padding gives a perfect matching by the [port construction](https://github.com/amcnamara/research-complexity/blob/4e4a2f6b42367488ee1443b35d454acc5f42b394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots).

All site pools in (3) are now zero, including every bypass and start guard. Consequently every $`Z_i`$ vanishes. The only site dependence inside the $`H_l`$ of (11) is through at most $t$ data selector bits, one per original copy. Cut the aggregates $`H_l`$ including row zero. For any experiment, pin every pair that contains a data selector to the orientation with both endpoints high. Every other selector is already fixed as a nonendpoint, so this freezes all cut values. This costs at most $`t=o(m)`$ since $`D_0/(bJ^3)\to0`$. With arbitrary independent cut bits, remaining sections are only constants and individual tag wires, with at most one alternative per output. Thus $`q_E=e_E=0`$ and $`r_E=o(m)`$. One choice of retained half suffices for this failure when the discarded assignments may change.

## A stronger adverse construction

For each original copy $i$, prescribe a binary positive predicate $`A_i(u_i)`$ on its ordinary control flags. Assume

```math
A_i(\mathbf 1)=1,\qquad
A_i(u_i)=1\ \Longrightarrow\ F_b(0,u_i)=1,
\qquad \sum_i\mathrm{size}(A_i)=O(h).
\qquad (14)
```

The zero argument sets all its sites low. For example, take the conjunction of the flags of the one perfect matching avoiding the site edges above. This allows arbitrary changes to every other flag. A second map, fixed given these predicates, satisfies (10) on **every** restriction (1) for which each discarded word satisfies its own predicate. The discarded site values are completely arbitrary. There are no new promises on retained controls, including the controls chosen for the test.

### Wiring

Use the same $p,c,d,a,\tau$ and disperser wiring. Reserve 17 site positions per copy for selectors, for a data source and 16 helper sources. For each index $f$ in (3), replace its selector in the pooled formulas by

```math
s_{i,f}\lor A_i(u_i).
\qquad (15)
```

This change forces all discarded inputs to be neutral regardless of their site values. Use the remaining sites of a data source just as before. In each helper source designate $`\lfloor n/4\rfloor`$ of its unreserved sites as a set $W$ separate from the guard payload. The other helper positions give $`16(n-17-\lfloor n/4\rfloor)\ge 10n+c`$ guards. Use exactly the previous moves, start blocks and bypasses.

For each group and each of its 16 helper fields, take the OR of the pooled values at its positions in $W$. Include **all** these extra disjunctions as additional factors of $`H_0`$ only. No control array column needs to be added. Inactive groups contribute ones from the pooled disjunctions. All added pooling and predicate gates cost $`O(h)`$, and the extra disjunctions and the longer conjunction cost $`O(pn)`$. Tags still fit by (6), using the 17-site reservation. A tag in a retained copy chosen for no index can still be varied without changing any pool.

### Forcing the helper selectors to work on every realization

For a given $R,E$, call a retained copy suitable if it admits an allowed nontrivial path with both endpoints in $W$ and length at most $L$. We can prescribe the same set of site indices $W$ for this test in each copy. There are $`o(t/J)`$ unsuitable retained copies. To see this, run the [same lazy walk](layout.md#paths-with-allowed-endpoints) on just one copy. Its chance of starting and ending in $W$ is at least

```math
(|W|/n)^2-D_0^{-8}
```

by centering the indicator and using the mean-zero estimate. Coincidence costs at most $`1/n+D_0^{-8}`$. An unsuitable copy would need at least a fixed positive probability of a forbidden endpoint pair, since a distinct permitted pair on this walk gives a path by loop erasure. Thus its internal forbidden edge count $`e_i`$ satisfies

```math
\frac{2e_i}{n}\left(\frac1n+D_0^{-8}\right)\ge1/32,
\qquad
e_i=\Omega(n D_0^8).
```

Consequently there are at most $`O_\delta(h/(nD_0^2))=O_\delta(t/D_0^2)=o(t/J)`$ unsuitable copies. Only endpoints have to be in $W$ since the logical representative works on the whole site cube.

Use groups with at least 17 suitable retained copies. There are still at least $`p/(4J)`$ such groups by (5), subtracting $`o(t/J)+16p`$ from $`|R|`$ before dividing by $`2t/p`$. Let their number be $g$. Pick distinct data and helper sources in each. In **every** chosen helper copy include one fixed permitted path with endpoints in $W$. These $`16g`$ paths are disjoint and separate from the data copies. In the data copies perform the layout step with 17 reserved indices, retaining

```math
m'=m-16g=m-o(m/J)
```

complete cells. This estimate uses $`p/m=O(J^6/n)=o(1/J)`$. Choose one path in each of the $`m'`$ cells, in addition to all the fixed helper paths, making systems of exactly $m$ paths.

For **every** representative of any such system, each helper's predicate must be zero. With all other sites high, lowering the sites of this helper makes the logical product reject. The other copies accept as witnessed at the all-high site word. Condition (14) therefore forces the predicate low. The same argument applies to every data copy with at least one used cell. This proves that (15) passes through the designated sources on the copies needed for the experiment. It works independently of the actual endpoint assignment. A data copy with no used cell may instead contribute ones to pooled controls. Its cells are bypassed and its values are unnecessary to distinguish the choices. No reasoning about the selected controls assumes the correctness of the physical map.

### Reusing the cut proof

All helper guard payloads are free to take the layout settings, since their path endpoints are in $W$. In those sets keep every unchosen site low. Each additional disjunction in $`H_0`$ from a used group reads exactly its designated helper pair. Every retained copy with no role keeps its physical selectors high. At least $`\tau(|R|-17p)\ge2m`$ tags remain available per row.

The $`2^{m'}`$ choices give distinct pooled control vectors by the [essential-site argument](tradeoff.md#distinct-ordinary-words-despite-discarded-copies) on the data copies with used cells. If $`r_E\le m'-k`$, at least $k$ data groups remain unpinned, regardless of the distribution of pins between helper and data groups. For (12) use the same common probes on data sites and set both endpoints of all helper paths high. This dominates every compatible helper orientation and preserves all guard payloads. Raising helper endpoints cannot change a selector or guard. The extra factors occur only in row zero. Hence the counting inequality becomes

```math
2^{m'}\le
\left(\prod_{l\in S} A_l^{\mathrm{sec}}\right)
\binom{m'}{k}2^{\lceil m/4\rceil},
```

where $`A_l^{\mathrm{sec}}`$ denotes the minimum section count as in (13), separate from the predicates of (14). Since $`m'/m\to1`$, the same conclusion $`e_E\ge2m`$ and $`q_E\ge2^{\Omega_\delta(m^2J/h)}`$ follows. Otherwise $`r_E\gt m'-k`$. In fact $`16p=o(m^2J^{13}/h)`$ since $`p=O(mJ^6/n)`$ and $`D_0/(nJ^{10})\to0`$. This gives (10) again.

On the active cube the physical answer includes precisely the helper disjunctions and the cell disjunctions through row zero. Raising the unused endpoint in a data cell gives the same false positive as [before](tradeoff.md#first-failed-physical-requirement), with all helper pairs satisfied.

The scope of (14) matters. No test here shows that a linear-size predicate on the ordinary flags recognizes all accepting discarded words. A discarded copy may even require a site for acceptance, in which case its controls cannot satisfy (14).
