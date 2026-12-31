# Which costs survive the two adverse tests?

**SHARE · Decision open.** The rank condition in [the net packing theorem](value.md#3-a-common-subset-forced-by-insufficient-packing) can hold on every panel with only $`400D`$ participating inequalities in one presentation. Even optimizing the dual splits and all signed representatives together cannot break that bound there. A second obstruction concerns weighting only large violations. For the supplied cone of KERNEL, the extra inequalities can account for almost the entire optimum. A charge to the initial inequalities must either find a violation already on them or count a transfer of credit between the two groups.

Write $`D=n(n+1)/2`$. A *panel* uses the prices with scores $`-(z-\sum_{i\in A} x_i)^2`$ on the binary correlation hull, as in [the setup](packing.md#1-scope-and-fixed-quantities). All results concern structural lower bounds. The two supplied adverse examples below are author results at the pinned revisions. Neither is assumed to have a small total starting cost.

## 1. A high rank on the same few coordinates across every panel

**Comparison with [RED's completed test, (2)–(3)](https://github.com/amcnamara/research-complexity/blob/06deae51ae496df4ba12736d1ac660ee90b1ec79/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-red/result.md).** RED established the saturated-set counterexample (18) using (16) and direct saturation on the active coordinates. I checked the use of the smaller word count and the extension of transfers in the full kernel. The counterexample applies. Below I record how the same active count works for both packing optima. The distinction between support and net credit in Section 2 concerns a different example.

For any fixed factorization on the full price set, let $I$ be the union of the active sets $`I_P=\mathrm{supp}(U^\top\pi_P)`$ over the panels, and put $`l=|I|`$. For every nonnegative split $`g_x=U^\top f_x`$ in (5), $`g_{xi}=0`$ outside $`I_P`$ since $`\sum_xg_x=U^\top\pi_P`$. This holds even with arbitrary signed off-panel entries in $`f_x`$.

More generally suppose a family of tests, possibly using different multipliers each time, has the same containing set $I$ of physical indices. Give test $t$ credit $`e_t`$ at most the sum of its charges $`q_{ti}`$, with zero charge outside $I$. If $`\theta_t\ge0`$ and $`\sum_t\theta_t q_{ti}\le1`$ for each physical index, then

```math
             \sum_t\theta_t e_t\le\sum_{i\in I}\sum_t\theta_t q_{ti}\le l . \qquad (17)
```

This includes signed charges, either positive-part charge, normalized profiles and adaptive repetitions. A rule charging an unused physical coordinate would need a separate justification.

**The active count suffices throughout the packing proof.** Keep the *full* row space $L$, kernel $K$ and word equations on all prices. In [(8)](packing.md#3-the-normalized-packing-theorem) and [(13)](value.md#2-exact-description) one may use $l$ in the word-count hypotheses in place of $r$. Indeed at most $l$ test profiles are needed, all nonzero split vectors lie in the same coordinate space of dimension $l$, and each spanning forest uses fewer than $l$ edges per eligible test. The kernel extensions in (9) still annihilate the original row space. Do not project the word equations away from the other coordinates.

Also $`l+1\lt D^{3/2}`$ suffices for eligibility and [(16)](value.md#3-a-common-subset-forced-by-insufficient-packing). The aligned factors in the [reviewed shattering test](https://github.com/amcnamara/research-complexity/blob/b1bf8cbb3f80c021e0587c32aba64319b0f11f85/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-check/review.md) use only the nonzero coordinates on that panel. Thus any successful offset would give the contradiction $`|I_P|+1\ge D^{3/2}`$. The remaining argument for (16) already uses the active count.

**Application of [RED, Sections 1 and 4–6](https://github.com/amcnamara/research-complexity/blob/e56f70aaa9361bd97f44c40083a4b5fa7a625ded/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-red/localization.md).** For arbitrary starting costs $`a,b`$ of the negative and positive lifts, respectively, the stated comparison costs at most $`619(a+b)`$ including the start. A strictly slack winner on the other coordinates forces a single containing set of size at most $`2a+400D`$ for **every** choice of optimal multipliers in those presentations. Its price-difference identity uses at most $`288D`$ indices. The latter count applies to charges supported on that readout. We use the larger count for arbitrary reallocation among active indices.

At the point start $`a=0`$, for every fixed choice of the optimal multipliers and sufficiently large $n$, the two exact packing calculations and (16) therefore give

```math
 \Phi_{1-1/D}\le400D,\qquad
 \exists J,\ |J|\le\Phi_{1-1/D},\qquad
 \forall P,\quad \mathrm{rank}_+(M_{A_P(J)})\ge D^{3/2}-400D-1 .        \qquad (18)
```

Here $`M_{A_P(J)}`$ consists of the actual panel contributions from the whole components inside $J$, as in (15). Even the necessary rank on the **saturated** coordinates of an optimal profile packing cannot price them at cubic order. The same $J$ works for every panel once the multipliers are fixed. The containing set in (17) works even when those multipliers vary. No incidence sum is involved.

The point start has an expensive positive lift. The alternative presentation of the very same bodies in RED, Section 6, has $`E_P=0`$. Therefore (18) refutes a deduction from the panel rank and split data alone on arbitrary supplied presentations. It does not refute such a deduction under a hypothesis on the **whole** width or after optimizing the entire presentation. Along a hypothetical subcubic sequence the comparison is still subcubic, but $`2a+400D`$ can include a large original negative cost. One cannot drop $`2a`$ from (17) using the smaller price readout alone.

## 2. Separating the original loss from the measured rows

This part uses only the row identities and loss bound of [KERNEL, Sections 1–4](https://github.com/amcnamara/research-complexity/blob/fd2a8c31f284c40e7c842815fd541ad105558565/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-kernel/deficit.md). Keep the factorization supplied there. Its width is at most $`a+b+4n^2`$ including both original lists. Denote the old and added indices by $`O,N`$ with $`|N|\le4n^2`$. Use $`\Lambda`$ for the scale called $L$ in that source. Put $V$ equal to the rows on the measured negative pair axes $`v_e`$ including their positive multiples. The panel law gives $V$ mass zero.

For any feasible split of the full dual, set

```math
 e_O=-\sum_x\sum_{w\notin V} f_x(w)H_x(w),\qquad
 e_N=-\sum_x\sum_{w\in V} f_x(w)H_x(w),\qquad e=e_O+e_N .            \qquad (19)
```

Both summands have intrinsic meanings for this factorization.

The old columns vanish on $V$ and agree with the original factors elsewhere. Setting $`f_x`$ to zero on $V$ therefore gives an actual feasible split on the original rows away from $V$, with the same law and value $`e_O`$. The identity uses the unchanged target $`H_x`$. For any fixed original negative point $q$ with slack $`S_q^0`$, pairing the split with the original nonnegative translated columns gives

```math
                    e_O\le \pi_P^\top S_q^0\le B_0,
          \qquad B_0=\max_P\pi_P^\top S_q^0 .                         \qquad (20)
```

This is finite and independent of $`\Lambda`$. It holds for every optimizer and every nonoptimal split as well.

Let $`m_e`$ be one at $`v_e`$, scale proportionally on its positive multiples and vanish elsewhere. For either block, the supplied pair column less its two matching oriented label columns is $`B m_e`$ for the fixed $`B\gt 0`$ of KERNEL. Thus $`B f_x^\top m_e`$ is the same difference of three entries of $`g_x`$ on $N$. As $`H_x(v_e)=p(x)_e`$, these readings determine $`e_N`$ with no choice of off-support representative.

In particular the two terms of (19) are unchanged if one alters the signed preimages of the $`g_x`$ on the price space. The original term is fixed by the original coordinates and the measured term by the added ones.

### What concentration forces

Fix $`0\lt \eta\le1`$. For all tests with $`e\ge\eta E_P`$ the supplied lower bound $`E_P\ge(\Lambda-1)/2`$ gives, at $`\Lambda\gt 1`$,

```math
          e_N\ge(1-\epsilon)e,\qquad
          \epsilon=\frac{2B_0}{\eta(\Lambda-1)} .                      \qquad (21)
```

Thus whenever $`\epsilon\lt 1`$, a unit-capacity accounting that charges the added group at least $`e_N`$ per test permits total weighted value at most $`4n^2/(1-\epsilon)`$. This holds simultaneously over all panels and all such splits, including **all exact optimizers**. One may take $`\epsilon`$ arbitrarily small by the scale choice in the adverse test.

Here is precisely how allowing arbitrary signed representatives affects that assertion. Let $`b_x^*`$ agree with the original signed representative on the old indices and use the measured identity above for $`H_x`$ on $V$ on the added indices. The old part represents $`H_x`$ off $V$ and zero on $V$. The added part represents the complementary vector. Together these represent $`H_x`$. For this one common list, the raw debits sum separately to $`e_O,e_N`$ on the two groups, by (19). All changes internal to their respective kernels preserve the group totals.

For any other $`b_x`$, let $`c_x=U_O(b_x-b_x^*)_O=-U_N(b_x-b_x^*)_N`$, where subscripts on $U$ select columns. This belongs to the intersection of the two column spaces. It vanishes on $V$. Off $V$ the added functions are the two oriented readings per label and sums of two of them. Thus **all** such $`c_x`$ belong to a common space of dimension at most $`2n`$. For test $t$, the increase in original debit due to the change is $`s_t=-\sum_x f_{tx}^\top c_x`$, with an equal decrease on the added indices. At capacity one and total weighted value $`T=\sum_t\theta_t e_t`$, (21) gives

```math
               \sum_t\theta_t s_t\ge(1-\epsilon)T-4n^2 .               \qquad (22)
```

Indeed the sum of raw debits on $N$ is $`e_N-s_t`$, bounded above by the sum of positive debits there. Thus any cubic accounting on these large violations with vanishing $`\epsilon`$ would have to move almost its whole credit through this intersection. Small dimension alone gives no bound on that transfer. Equation (22) explicitly allows it. It would be invalid to apply (21) directly to all mixed group debits.

### All strict violations and the starting budget

There is also a comparison without the size-of-loss assumption in (21). Use the separate group representatives just specified, allowing any common list with the same two restricted images. For $`\tau\gt 0`$ give credit $`e-\tau`$ only on tests with $`e\gt \tau`$, keeping the positive debit capacities in (10). Let $`\Psi^{\rm orig}_\tau`$ be the corresponding supremum on the original factors away from $V$, allowing all common representatives there. Then

```math
               \sum_t\theta_t(e_t-\tau)
               \le \Psi^{\rm orig}_\tau+4n^2
               \le a+b+4n^2 .                                        \qquad (23)
```

For each test, $`e-\tau\le[e_O-\tau]_++e_N`$. Keep just the tests with $`e_O\gt \tau`$ for the first term. By projection they are legal original tests sharing a single list and still meeting their original capacities. The second term sums to at most $`|N|`$ by its own capacities. The original supremum is bounded by the original width because credit is bounded by positive debit. With the stipulated padding of the **start**, $`a+b`$ becomes at most $`a+2b`$ in this comparison.

Under a subcubic total width, one cannot insist that every strict violation be large. Indeed (5) also has a strict violation using only signed prices **on the panel**. Apply the same mean and shattering contradiction to the restricted row equations if its dual optimum were at most $`\tau=1-1/D`$. The origin supplies the nonnegative shifts and the argument only needs those rows. Extend such a split by zeros to the full list. Its measured value is zero. Therefore the large optimal value can conceal smaller violations that would have to be charged directly on the starting lifts. No ability to reproduce the padded transfers after a replacement is assumed.

## 3. Evidence and remaining question

Equations (17)–(23) test a proposed lower bound. They supply no upper verdict on cancellation. RED and KERNEL use arbitrary starting lifts but particular ensuing presentations. The identities (5)–(16) apply afresh after any redesign, with new active sets and components. No claim transfers the small containing set or the measured row identity to all replacements.

The distinction between charged overlapping motions and physical coordinates already appears in [the joint test](https://github.com/amcnamara/research-complexity/blob/7640c81f7cd1f9186b8feccc37c0f4814f85907b/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/joint.md). The [earlier span comparison](https://github.com/amcnamara/research-complexity/blob/968897eca8ecea8cd54cfdc4bac08eecbab91c51/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/joint-feature/span.md) counts extreme rays with fixed witnesses. Here entire active components determine the profile capacities, and one shared set of physical coordinates must carry (16). The adverse test exhibits the limitation of that rank requirement.

The next missing implication is a cost on the original factors even when most inequalities never have a positive multiplier on a selector. A proposed charge based on these splits alone would have to explain why an affordable choice of presentation escapes (18), or account independently for inequalities needed at the other prices. Merely selecting different optimizers on the same presentation fails the first test. A proof only for bodies chosen by a minimum condition would have to verify that condition before invoking either adverse example.

## 4. Verification and comparison

[Charges.lean](Charges.lean) checks the two linear algebra statements used for redistributing debits. [Banks.lean](Banks.lean) checks vanishing outside the active set, (17), extraction of a measured reading from three entries, the signed capacity sum, the weighted estimate given the concentration fraction and the excess inequality given the two group totals. All eight declarations report only `propext`, `Classical.choice` and `Quot.sound`. The component decomposition, limiting argument, identification of the two examples, rank comparison and asymptotics remain hand arguments. The independent review of MATRIX covers the starting tests only. No independent verdict is claimed for this ticket or for the two adverse examples.

From the repository root, with Lean v4.19.0 and mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, replay with

```sh
set -e
ticket="$PWD/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-share"
node graph/github_math.cjs "$ticket/packing.md" "$ticket/value.md" "$ticket/adverse.md"
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for source in Charges Banks; do
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$ticket/$source.lean"
done
```

**Attribution.** The [minimal support decomposition, v2 of 30 April 2016, Theorem 3 and Proposition 4](https://arxiv.org/pdf/1512.00267v2#page=6) is prior work and has an elementary derivation here. The [shifted nonnegative rank bound, ECCC revision 5 of 23 June 2016, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14) enters through the reviewed implication. The shared representative choices, exact packing descriptions and application to the two controls are deductions for this ticket. Priority remains open.

The program and cumulative searches covered overlapping panels, generator offsets, component decompositions and nonnegative rank, including semantic search. The historical local index reported staleness. The academic snapshots covered arXiv 316 with changes through 29 December 2026, S2AG CS v2 of 10 November 2026 with citing years from 2020 and abstracts from 2018, and July 2026 Crossref links. Citation and reference checks on arXiv `1512.00267` and DOI `10.3389/fgene.2016.00090` resolved no S2AG seed. DOI `10.1007/s00453-016-0132-0` for Braun and Pokutta had eight local S2AG citations and no outgoing S2AG links. The adjacent nested-polyhedra comparison used arXiv `1204.0957` and DOI `10.1287/moor.2014.0694`. The searches do not cover all editions or all recent work.
