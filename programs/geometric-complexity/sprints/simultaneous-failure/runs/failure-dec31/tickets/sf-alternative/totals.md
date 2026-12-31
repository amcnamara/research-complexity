# Why a common price total cannot group the orders

**WALL · [faces](../../../../../../OBLIGATIONS.md) · author obstruction.** The [weighted order test](corners.md) at `7aaae282c2e478c20d998702d4d56379bcb2670d` gives a cubic implication for a shared list with sufficiently little information about the order. I tested whether the list could be obtained by passing through one common sum of prices. The obstruction below persists for arbitrary positive decompositions, missing comparisons and approximate agreement. It occurs already on the target and so survives all changes of lifts. It also explains why losing most common optimizers on independent masks does not yield the order claim. **No unrestricted rate improvement.**

## 1. The proposed identification

Use $`p=t=m=\lfloor n/3\rfloor`$, $`D=n(n+1)/2`$, $`P=ptm`$ and the full binary selector words and prices of [§1](corners.md#1-which-prices-and-which-columns). Draw the insertion ranks $r$ independently and uniformly in $`\{0,\ldots,m\}`$ at the $pt$ selector-control pairs. Each edge $`d=(h,k)`$ has mask $`\sigma_d(r)_j={\bf1}\{r_{jh}\ge k\}`$. Write $`L_d(r)`$ for its target loss, equal to one on $`(x_h,y_k)=(\sigma_d(r)_j,1-\sigma_d(r)_j)`$ and zero elsewhere at label $j$.

Why try a total? For a single order and any nonnegative weights, minimizing a weighted sum of negative losses on $Q$ gives a point with total loss no larger than at a proposed common winner. If that winner has zero loss, all positive-weight prices still win at the chosen point. The analogous statement holds for maximizing prices with losses $`S(w,q)=h_Q(w)-w\cdot q`$. Thus, if the same total is shared, one may choose the same negative point for every decomposition with a common winner. At each such point the fixed preimage slacks in [§1, (2)](corners.md#1-which-prices-and-which-columns) are one list for all the relevant prices. This uses ordinary addition and nonnegative loss. It does not say that maximizing a sum forces all its summands to be maximized.

For independent masks the small number of distinct totals is powerful, as in [MINIMA §3](../sf-branching/persistence.md) at `49f00ab2410ec4ae835df61cadaee682dc661c1f`. For orders we would need to group almost all the comparisons with about $`O(pt)`$ bits of information. I allow a common total to be **any nonnegative table** $`T_G`$ on the words chosen by a finite index $G$ that can depend on $r$ with randomness. This includes a common price on the entire closed target wall by taking losses relative to its first endpoint. It includes a sum of several such prices, even if the individual summands depend on the order. Only the total must be determined by $G$.

## 2. A metric obstruction

For each label $j$ use two prefixes at threshold $`l\in[m]`$. Both set $`x_h={\bf1}\{r_{jh}\lt l\}`$. The first has $`y_k={\bf1}\{k\lt l\}`$, the second $`y_k={\bf1}\{k\le l\}`$. These are the prefixes just before and after payload $l$. Write $`Z_r(T)`$ for the sum of a table on these $`2pm`$ probes, with multiplicity. Every $`L_d(r)`$ vanishes on them.

Allow an arbitrary random retained set $U$ of edges after the draw. Put

```math
 H(r,U)=\sum_{d\in U}L_d(r),\qquad
 \delta=1-\mathbb E|U|/(tm).
```

Take a second draw $`(s,V)`$ independently conditional on $G$ with the same conditional law as $`(r,U)`$. Define

```math
 \epsilon=\frac{\mathbb E\big[Z_r(T_G)+Z_r((H(s,V)-T_G)_+)\big]}{ptm^2}.
```

In particular the second term is zero if every retained aggregate is dominated pointwise by the common total. Extra summands can be **arbitrary** nonnegative functions on the words. The bound is

```math
 \boxed{\displaystyle
 \delta+\sqrt{2\epsilon}+\frac1m
 \ \ge\ \frac{m+1}{2\mathrm e\, m}\,2^{-I(r;G)/(pt)} .} \qquad (1)
```

If $`\delta=\epsilon=0`$, then $G$ determines the complete order array.

**Proof.** At one selector-control pair compare $`r_{jh}=u`$ and $`s_{jh}=v`$. If $`u\lt k\le v`$, the second order requires the cell $`(1,0)`$ and the first order's before-payload probes hit it for every $`u\lt l\le k`$. This costs at least $`k-u`$. If $`v\lt k\le u`$, the cell $`(0,1)`$ is hit after payload for every $`k\le l\le u`$, costing at least $`u+1-k`$. All the mismatches are in one direction. The displayed charges of retained mismatches are distinct positive integers. Let $`c_{jh}`$ count those retained in $V$. Consequently

```math
 \frac12\sum_{j,h} c_{jh}^2
 \le Z_r(H(s,V))
 \le Z_r(T_G)+Z_r((H(s,V)-T_G)_+).
```

There are $`|u-v|`$ mismatches before dropping any edges, and at most $p$ are lost per dropped edge over the array. Cauchy–Schwarz gives

```math
 L=\frac{\mathbb E\sum_{j,h}|r_{jh}-s_{jh}|}{pt}
 \le m(\delta+\sqrt{2\epsilon}).
```

The zero case forces equality of the two conditionally independent copies, hence a point mass conditional on every used $G$. In general independence gives $`H(r\mid G)=H(r-s\mid G,s)`$, using $H$ with a conditioning bar for entropy. Encode the sign of each difference in one bit. The absolute values have total entropy at most $`pt\log_2(\mathrm e(1+L))`$. For $`L\gt0`$ compare with independent geometric masses $`(L/(1+L))^k/(1+L)`$ on nonnegative integers. Cross entropy bounds entropy by $`\log z\le(z-1)/\ln2`$ for base-two log, and $`L\ln(1+1/L)\le1`$. At zero the absolute values are fixed. Substituting $`H(r)=pt\log_2(m+1)`$ proves (1).

Thus even with $`o(tm)`$ expected omissions and $`o(ptm^2)`$ expected combined prefix discrepancy the information per selector-control pair diverges. Allowing $`2^{O(D)}`$ different totals cannot suffice. In particular an identity between positive sums on the closed wall, with every ordered edge present at weight at least one and zero remainder loss on its own prefixes, cannot merge two distinct order arrays. A smaller common positive lower weight works after rescaling. The qualitative uniqueness for positive weights in the assignment model is in [the earlier count](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/continuous-walls/counts.md) at `3ac068185f90defc5406b2286409e3178b1d1357`. Equation (1) lets the comparison total be arbitrary and measures missing terms and numerical errors across the two orders.

## 3. Handback

The proposed low-information **list** in [the endpoint test, (7)–(8)](corners.md#5-how-many-actual-orders-can-use-one-list) is more general than a low-information **total**. Even if the same functions of all words serve many orders, their nonnegative coefficients can change with the entire order and edge. Their sum can reveal the order in full. Conversely different totals can choose the same negative point. Equation (1) excludes the identification by a common nearly tight total. It supplies no upper bound on the information in the list. A proof using (8) still needs to charge changes of list against the two actual lifts, regardless of the number of refinements of one order or one wall. There is no legitimate multiplication of their costs by the number of orders.

For the exact pair $`R=C_n+Q`$ with real costs $a,b$, the order test would require $`B\le C_0(a+b)`$, $`I(r;G)\le Kpt`$ and $`\delta_{\rm read}\le\eta_K/12`$ on the same sequence. Here $`\delta_{\rm read}`$ is the mean absolute reading error in the first proof, distinct from the omissions in (1). This would imply $`a+b\ge\eta_K P/(4096 C_0)`$. For ordinary padding at $`a+2b`$ use $`8192 C_0`$ in the denominator. The common wall, probes and (1) depend only on the fixed target. Hence the obstruction still applies on the padded pair and under arbitrary changes of either formulation, with all the original freedoms in [the sprint](../../../../SPRINT.md). It disproves no assertion of existence of a cheap pair. The stronger unrestricted rate, the cubic implication without extra hypotheses and the proposed bridge for the [prefix rank charge](../../reports/2026-12-31-100034-prefix-rank.md) remain open. This handback does not meet the [hour-four gate](../../reports/2026-12-31-103034-hour-04.md) at `5711ac2fc3e7fee6403c263d55c64d3ab7084135`.

**Overlap.** On the full binary selector parent, [SHARE](../sf-load/selection.md) at `4af13978dd7c5cc9b649a908d6d3cabbdbcc7805` addresses independent masks using a weighted fixed-point estimate and gives a tolerance version of the supervisor's complementary test. [MINIMA](../sf-branching/persistence.md) at `49f00ab2410ec4ae835df61cadaee682dc661c1f` proves its independent-mask statement at any tolerance strictly below a half without using the negative budget. It uses the binary parent and totals of partial arrays. At a common convention for the selector score, complementing payload bits and relabeling masks gives the opposing cells used here. These results overlap §4 of the first proof. The independent-mask observation and reversal are not additional breakthroughs. The different issue here is one list over the entire weighted order and its no-go test (1). The full binary projection using digit constraints is already supplied by [GEOMETRY (1)–(3)](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/digits.md) at `0c5da0c71362eec19e213e61e3cb8b878e68005f` with the slack-change application in the hour-four report. No separate one-hot or projection result is claimed.

**Verification.** [Totals.lean](Totals.lean) proves the two tight evaluations, the reversed comparison intervals and their sizes and the triangle bound for any finite set of distinct positive distances. The six axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. [totals.py](totals.py) checks 33,788 rank and erasure tests and 69,984 weighted prefix evaluations. The conditional entropy, averaging, arbitrary table and geometric applications remain hand arguments. I compared the [prior checks and sources](corners.md#6-comparison-and-checks) with the shared index for order totals and prefix distortion. No new external premise, priority claim or independent verdict.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-alternative
python3 -B "$d/totals.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Totals.lean")
node graph/github_math.cjs "$d/totals.md"
```
