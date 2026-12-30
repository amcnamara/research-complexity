# One aggregate for all independent switches

**Claim.** Keep the two-port dictionary and the **single fixed sum** of all third products. The paired correlation faces still occur and can still switch each monomial independently onto any prescribed set of disjoint pairs of external rows, with arbitrary fallback exits. The inverse is affine on all displayed coordinates, including the sum. Restoring the entire original mixed reading list requires care at a nonport fallback.

The [paired paths](../face-transfer/paths.md) are due to FACE at `7f4606352866d56b144770002cdf978e05b5e86b`. The [independent external switches](../../reports/2026-12-30-015116-rows.md) and the use of a root for the singles are the supervisor's at `852994d9c6557baa4041336cc4929bfba6617723`. The related [signed cycle construction](../face-reuse/cycle.md) at `7f24f46ff716df168d93e54bf2dcaf48dfe675cb` independently places the clique readers on old ports. Here the new issue is exact exposure using **one** common coefficient on every hidden product, including those on unused labels. The [cubic sum test](../local-classes/deletion.md) at `4077c1a1d75378371816397348ff9ea2666a2e4e` alone does not address unbound readers or external fallbacks.

## Dictionary and sizes

Take $m$ labels, $4\mid m$, and $s=9m/2$ rows. A configuration chooses binary bits $`x_b`$, a partial matching on the rows, and exactly one exit label in $[m]$ at each unmatched row. Exit labels may repeat. Keep bits, pair indicators $`E_{ab}`$ and exit indicators $`Y_{a\alpha}`$. Each label $b$ has three publicly designated port rows $j(b,t)$, all $3m$ rows distinct. Write $`z_{bt}=x_bY_{j(b,t),b}`$. For $`w\in\{1,2\}`$ keep all $`z_{bt}`$ with $t\le w$ and one scalar

```math
 U=\sum_{b\in T}\ \sum_{w\lt t\le3} z_{bt}.
```

The public subset $T$ of size $k$ and the port injection are fixed before any graph, external pair, fallback or score. The target $P$ is the convex hull of the displayed readings. The requested dictionary has $w=2$ and $T=[m]$. The case $w=1$ keeps the first products and the sum of the last two on $T$. It requires no additional individually priced product.

For $n\ge3$ put $q=\binom{n+1}2$ and $a=2(n+1)(n-1)$. Suppose $k\ge a+2q$. Prescribe any $q$ disjoint pairs of external rows $`(A_e,B_e)`$ and any fallback labels $`(\alpha_e,\beta_e)`$. Index the pairs by the edges $e=ij$, $0\le i\lt j\le n$. Write $`X_0=1`$ and take the $q$ coordinates $`p_{ij}=X_i X_j`$ on binary assignments. Their hull is the correlation polytope $`C_n`$, with the root edges supplying the singles. It has dimension $q$ by the empty, singleton and two-element supports.

There is one exposed copy for **every** word $`\epsilon\in\{0,1\}^q`$. The choices below, other than the final secondary score, stay fixed throughout this cube. If the direction columns of the copy are $`c_e`$ at word zero, the columns at word $\epsilon$ are

```math
 c_e+\epsilon_e v_e,\qquad
 v_e=\mathbf e_{E_{A_eB_e}}-\mathbf e_{Y_{A_e\alpha_e}}-\mathbf e_{Y_{B_e\beta_e}} .
```

In particular this is a change in three original row coordinates, with **no** change in $U$.

## Permissions and scores

Remove from the pool of active labels every label with any port among the external rows. This costs at most $2q$. From the rest of $T$ use $2n-2$ distinct labels per input, including the root. The other labels are inactive. For each input form a path of its copies using port three of each predecessor and port two of its successor. This leaves $2n$ free ports, including all $2n-2$ first ports. A link permits just the pair between its ports or both own exits. Bind both flags of every path link to their respective label bits.

For each $i\lt j$ use two free ports per endpoint as follows.

1. Give the $i$ endpoint a distinct first port as reader. This is possible since it reads at most $n\le2n-2$ edges. Join the reader to a source port at $j$ by a link. Bind only the source flag. The reader's own flag becomes $`X_j`$, so its individually retained product $`Z_{ij}`$ is $`p_{ij}`$. Allocate all readers before filling the source and gate positions with the remaining ports.
2. The other port at each endpoint is bound. It can pair with its designated external row or take its own exit. That external row, when free, can take its prescribed fallback exit or pair to its mate when both are free. No other choices are permitted.

Every active port is accounted for. Every remaining row must take a single specified exit, say label one. Pin the first root bit to one. Pin inactive bits to zero as follows.

Pay two per permitted pair and one per permitted exit, including fixed exits. This row score is at most $s$, with equality exactly at legal row choices. For every bound port of label $b$ with own flag $y$, subtract $`x_b+y`$. Add twice each bound product that is individually visible and add $2U$ once. Add the first root bit. For inactive labels in $T$ subtract $`(2(3-w)+1)x_b`$, and on the other inactive labels subtract $`x_b`$. Call this score $`u_0`$.

All grouped products of active labels are bound. Their contribution completes the subtraction of the disagreements $`x_b+y-2x_b y`$. The net penalty on an inactive label in $T$ is at least $`x_b`$ since at most $3-w$ grouped products can equal one and each is bounded by $`x_b`$. For example, with $w=2$, giving just one unit for an inactive pin can **fail**. If its third row always exits to its own label, flipping the bit on earns two and pays one. This can happen even on a fixed idle row. The price three protects against every fallback, including an external row whose fallback is its own inactive label. It does not require a weight on an individual hidden product.

The maximum is $s+1$. Every assignment has one legal primary completion using fallbacks wherever free. Every primary violation costs at least one on the generators. In the primary face let $`t_e=E_{A_e B_e}`$. The external row constraints give

```math
 t_e+Y_{A_e\alpha_e}=X_i,\qquad
 t_e+Y_{B_e\beta_e}=X_j,\qquad t_e\le p_{ij}
```

on its generators. The two fallback labels may coincide. Set

```math
 u_\epsilon=(q+1)u_0+\sum_{\epsilon_e=1}(t_e-Z_{ij})
                   -\sum_{\epsilon_e=0}t_e .
```

Here a coordinate in the score denotes its linear evaluation. The secondary sum never exceeds $q$ on any generator and is nonpositive on every primary winner. It attains zero exactly by setting $`t_e=\epsilon_e p_{ij}`$ for every edge. The projected reading $`Z_{ij}`$ is unaffected by this choice. In particular all pairs are forced to zero at the all-zero input, and a zero product creates no extra tie. On an input support of size $h$, the primary face has $`2^{\binom{h+1}{2}}`$ complete configurations above it. The switch score leaves **one**. Its maximum is $H=(q+1)(s+1)$ with unit gap off the final face.

## Inverse and price accounting

Read all $`p_{ij}`$ by selecting the visible readers, denoting the selector by $\pi$. The affine inverse on this face has the following complete table.

| Entries | Values |
|---|---|
| Copies, inactive bits | $`X_i`$ on path $i$, zero otherwise |
| Path link pair and two exits | $`1-X_i,X_i,X_i`$ |
| Reader link pair and two exits | $`1-X_j,X_j,X_j`$ |
| Gate pair and own exit at endpoint $i$ | $`1-X_i,X_i`$ |
| External pair and its two fallback exits | $`\epsilon_e p_{ij}, X_i-\epsilon_e p_{ij}, X_j-\epsilon_e p_{ij}`$ |
| Remaining rows | Prescribed exit one |
| Bound products, even when hidden | Corresponding copy bit |
| Reader products | $`p_{ij}`$ |
| Inactive designated products, even when hidden | Zero |
| Aggregate | $`(3-w)(2n-2)\sum_{i=0}^n X_i`$ |

All omitted row and exit entries vanish. Both composites are identities on the generators and hence on the hulls. The same table recovers every individually deleted designated product even on a fractional point of the face. At nonroot edges the baseline column is just the reader product unit. This proves the column formula. Every binary configuration is identified by the retained base coordinates.

The dense length is $D=(1+w)m+1+\binom s2+sm$. One normal uses $O(m)$ nonzeros of magnitude at most $7(q+1)+1$, including all fixed exits and pins. One selector and inverse have $O(m)$ nonzeros and coefficients of size $O(m)$. Sparse descriptions including the injection, labels and wires need $O(m\log(2m))$ bits. A dense normal needs $O(D\log(2m))$ bits. Deterministic placement can use the input index order. All masks and maps have polynomial printing cost. The whole list of faces is quantified over, with no assertion of polynomial listing length.

For an integer score $v$ on the copy, use $`(1+\sum_e |v_e|)u_\epsilon+\pi^\top v`$. The support shifts by $`(1+\sum_e |v_e|)H`$. The same shift applies to an integer threshold. All tied configurations survive exactly. For a secondary score on the displayed coordinates weight the normal by one plus the sum of absolute coefficients times their coordinate ranges, including range at most $(3-w)k$ for $U$. Within the face take the transpose of the affine inverse and add its constant. For $b$-bit prices these operations use $O(b+\log(2m))$ bits per coefficient, plus any longer threshold. Computing the aggregate from products uses $O(k)$ additions. With the singles, $2xy=x+y-(x\oplus y)$ implements the same directions after doubling denominators. The family is fixed before any price. No single finite multiplier has to serve unbounded secondary scores.

## The full host and an actual obstruction

The [original mixed face](../local-classes/fibers.md#exact-dictionary) has additional bit-bit and nonport cross products. All bit-bit products recover as constants, singles, zeros or one of the $`p_{ij}`$. A nonport cross product at a fixed row exit is linear in the exit label's bit. Own exits are already covered. The subtle case is a fallback to an **active** label for some unrelated input $`X_l`$. Its additional reading can be

```math
 X_l(X_i-\epsilon_{ij}X_i X_j).
```

For an enabled switch and distinct nonroot $i,j,l$, the cubic coefficient is $-1$. No affine function of $`C_n`$ has that third difference. Thus an unqualified full-host inverse for a given placement is false, even though every binary completion remains unique. This issue is absent for the three designated products per bit.

For full recovery, exclude all fallback labels from the active pool as well. The bound $k\ge a+4q$ suffices for all prescribed external pairs and fallback labels. Their cross products then vanish, and the complete row table above together with the [prefix formulas](../local-classes/fibers.md#exact-dictionary) gives the full affine inverse. The mixed host has $m+s$ original rows, unchanged short loops and quadratic physical size under the [contour candidate](../local-classes/geometry.md). The two extra exclusions consume labels of the same host, without new rows or readings. Affine expansions including all prefixes have at most $`O(m^3)`$ literal nonzeros by the row formulas. A staged transpose uses the suffix-sum circuit in that note followed by the table here. The designated and compressed claims are combinatorial and independent of the geometric premise.

## Smaller unswitched copy

For the original clique on $n\ge4$ inputs without external switches or the root, the same aggregate rule needs only $n(n-3)$ active labels at $w=2$. Take $n-3$ copies per input. There are $n-1$ free ports per group. Use a balanced orientation, reading the next $\lfloor(n-1)/2\rfloor$ cyclic neighbors and resolving antipodal pairs by index. For $n\ge5$ the number of readers at a group is at most $\lceil(n-1)/2\rceil\le n-3$. First ports suffice, so $w=1$ works too. For $n=4$ at most two readers use the first two available ports. Fill the other slots as sources. Use the same path, link and idle permissions, omitting all gates and the root bonus. The upper score is now $s$, every input has one completion and the $n$ singles are read from path copies. All missing original mixed coordinates recover in this case. The graph and integer cost estimates apply unchanged.

## Adverse tests

Run `python3 -B programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports/paired.py`. The [script](paired.py) checks all eight gate and switch cases and the inactive penalties. At $n=3$ it uses all $64$ words with three different external and fallback layouts for each of two widths. Across $n=3,4,5,6$ it checks $5088$ complete records, interpolates every displayed, designated and full mixed coordinate from input weights at most two, verifies the switched columns and reproduces the failure with an active third input.

[Paired.lean](Paired.lean) verifies the inactive penalty, primary margin and switch semantics conditional on the two row equations. The three declarations use `propext`, `Classical.choice` and `Quot.sound` in Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Placement, global affine recovery and complexity are hand proofs. Run from the repository root.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "../$d/Paired.lean")
```
