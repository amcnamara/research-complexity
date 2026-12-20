# A channel-independent bound on the cost of guessing an input law

TIMING · `j20-timing-inclusion` · 20 December 2026 · after [low-overlap compression](j20-timing-inclusion-small.md) at `610e7599e` and [the growing gap](j20-timing-inclusion-gap.md) at `05513c6e0`

**At small required overlap the reverse wire price converges uniformly to the separate prior price in bits per site.** The forward budget stays fixed without any loss. The result allows arbitrary finite channel sizes and capacities and all interior densities. Convergence in ratio fails even at half density. The normalized receiver price can stay strictly above the limit even on a single fixed channel.

## Statement

Use [the price conventions](j20-timing-inclusion-scales.md#prices-and-quantifiers) of `ad90c5c00`. Bob has any binary request word of prescribed weight fraction tending to $`0\lt\rho\lt1`$, Alice any word of inputs to the finite channel $K$. Bob sends first and Alice replies once with no header before Bob speaks. Independent shared coins are unlimited and private tapes are independent. Bob must report independent outputs on the requested sites with dummies elsewhere. Require limiting inferior overlap at least $`0\lt\beta\le1`$ at the worst input pair, taking one minus TV of the entire report after averaging coins.

At forward rate $f$ write $`w_\beta`$ for the least reverse rate with both lengths capped on every path, charging all framing. Write $`b_\beta`$ for the least $r$ at receiver information budgets $`(\beta r,\beta f)`$ in reverse and forward order. These condition on own fixed input, tape and seed, maximizing over recipient inputs and sender priors separately. Use closed limiting upper rates in bits per site.

Take $`S\sim\mathrm{Bernoulli}(\rho)`$ and let input $X$ have conditional laws $`p=(p_0,p_1)`$ given $S$. For a signal $U$ from $S$, let $`D_U`$ be the potential report channel from $X$ at that signal. Always require $`\mathbb E[D_U\mid S=1]=K`$ on all rows. With $`q=P(S=1\mid U)`$, define

```math
 \begin{aligned}
 A&=I(S;U),\qquad A_p=I(S;U\mid X),\\[0pt]
 F_p&=\mathbb E[(1-q)I_{p_0}(D_U)+q I_{p_1}(D_U)],\\[0pt]
 r_p&=\min_{F_p\le f} A_p,\qquad t=\sup_p r_p,\qquad
 r_0=\sup_v r_{(v,v)},\qquad r_c=\min_{\max_p F_p\le f} A .
 \end{aligned}
```

Here $`I_v`$ denotes channel information at input law $v$. Write $`C=\max_v I_v(K)`$ and restrict to $`f\ge\rho C`$ so all these prices are finite. The [prior and common bounds](j20-timing-inclusion-endpoint.md#statement) give

```math
 r_0\le t\le\min(w_\beta,b_\beta)\le\max(w_\beta,b_\beta)\le w_1\le r_c .
```

For any integer $`m\ge2`$ and binary entropy $h$ put

```math
 N_m=m^{m-1},\qquad \epsilon_m=2/m+4h(1/m).
```

Then

```math
 0\lt\beta\le 1/N_m\quad\Longrightarrow\quad
 t\le w_\beta\le t+\epsilon_m\le b_\beta+\epsilon_m .
 \qquad (1)
```

Consequently $`\sup_{K,\rho,f}(w_\beta-t)\to0`$ as $`\beta\downarrow0`$. The block limit at each fixed instance comes first. There is no uniformity requirement on the necessary block lengths.

In contrast [the half-density construction](j20-timing-inclusion-gap.md#prices-and-result) at `05513c6e0` has $`w_\beta/t\ge\beta L/2304`$ for every positive overlap at each level count $L$. Thus at *each* fixed overlap the ratio is unbounded over channels. And fixing any one $`L\gt2304`$ in that construction yields $`b_\beta\ge L\tau/256\gt9\tau\ge t`$ at **all** positive overlaps, with $`\tau=2^{-6(L+1)}`$ fixed.

## What a single menu entry can cover

Associate to the input experiment $p$ its conditional entropy function $`g_p(q)=H_q(S\mid X)`$, calculated at request probability $q$ with the same conditional input rows. Then

```math
 A_p=g_p(\rho)-\mathbb E g_p(q).
 \qquad (2)
```

The two binary endpoints give zero for every $p$. For $`|q-q'|\le1/m`$, $`|g_p(q)-g_p(q')|\le h(1/m)`$ by [Alhejji and Smith, v1, main result (7)](https://arxiv.org/pdf/1909.00787v1#page=2), since the varied variable has alphabet size two and the joint TV is $`|q-q'|`$. This application places no bound on the conditioning alphabet. There is also a direct proof for this path. The function $`g_p`$ is concave by conditional entropy concavity, zero at both endpoints and bounded by $h$. An increment over a fixed distance is bounded above by the initial increment and below by the final one. The cited bound concerns entropy continuity alone. To cover all the forward tests we still need an argument about mixtures of priors.

Partition the range $`[0,1]`$ into $m$ intervals of length $`1/m`$, allowing closed overlaps at boundaries. Group priors by a containing interval for each $`g_p(j/m)`$ with $`1\le j\lt m`$, giving at most $`N_m`$ closed cells. Within a cell $E$,

```math
 \sup_{p,p'\in E}\|g_p-g_{p'}\|_\infty\le 1/m+2h(1/m),\qquad
 \sup_{p,p'\in E}|A_p-A_{p'}|\le\epsilon_m
 \qquad (3)
```

for **every** candidate signal, by interpolation to the grid and (2). Conditional entropy is only used here for reverse prices. Forward prices can differ arbitrarily in the same cell.

Fix a nonempty cell and consider any finite mixture $`\bar p=\sum_i a_i p^i`$ of members, mixing with the same weights in both rows. At this mixture choose an experiment with $`A_{\bar p}\le t`$, $`F_{\bar p}\le f`$. For each fixed signal rule $`A_p`$ is concave in the pair of input rows. Indeed it is the fixed quantity $`H(U)`$ minus $`H(U\mid S)`$ minus $`I(X;U)`$ for finite signals, with the last term convex in the observation channel for fixed $`P_U`$. Equivalently $`H(U\mid X)-H(U\mid S)`$ is concave by mixing the joint laws. For the chosen rule, (3) now implies

```math
 A_p\le\sum_i a_i A_{p^i}+\epsilon_m\le A_{\bar p}+\epsilon_m
 \le t+\epsilon_m\qquad(p\in E).
 \qquad (4)
```

The mixture itself may be outside the cell. This is why controlling variation solely among its members is sufficient.

Take the compact convex set of signal and report experiments with **all** these reverse caps on $E$. For detail represent a rule by a probability law on pairs $`(q,D)`$ with $`\mathbb E q=\rho`$ and $`\mathbb E qD=\rho K`$. These are compact moment constraints. Prices are affine continuous in that law by (2) and the formula for $`F_p`$. A single prior test may always use a finite law by preserving its prices and the moment constraints by finite convex combination reduction.

For every mixture above, (4) gives a member of this compact set meeting $`F_{\bar p}\le f`$. Thus one member meets $`F_p\le f`$ for all $`p\in E`$. Otherwise some finite subfamily would fail by compactness. Separate the attainable vector of its forward prices from the closed orthant of prices at most $f$. Nonnegative separating coefficients normalized to sum one give a mixture whose weighted average forward price exceeds $f$ for every rule in the compact set. Concavity of $`F_p`$ in $p$ makes this impossible at that mixture.

## From the menu to a wire protocol

For arbitrarily small positive rate slack use finite signal distributions on each cell. To see this, preserve all moments and both prices at each point of a finite prior net by convex combination reduction. Joint continuity on the compact spaces controls errors over the full cell. Recover a signal rule by giving each atom of mass $w$ probabilities $`wq/\rho`$ and $`w(1-q)/(1-\rho)`$ conditional on membership and nonmembership. Atoms with identical posterior values may retain distinct channel labels.

Publicly select one nonempty cell uniformly and use its common rule. For completeness [the shared clock implementation](j20-timing-inclusion-small.md#cover-all-input-types-by-a-fixed-finite-menu) at `610e7599e` encodes the independent signal word with Alice proposing given her inputs, and then the potential report word with Bob proposing given membership and signal. The mean log ratios per site are $`A_p,F_p`$ for the actual empirical pair of input laws under the corresponding proposals at the limiting density. Neither party needs this pair. Smooth the proposals slightly and use a finite mixture of whole-word product proposals at centers covering the cell, with fixed rate slack. The log ratio increases by at most log menu size over an individual proposal. At fixed finite alphabets concentration and the shared race bound give vanishing error uniformly in the cell. The density discrepancy is absorbed by continuity. Outside the cell arbitrary failure is allowed within the same caps. The ideal potential reports on requests have exactly the target law before the race checks. The actual overlap is therefore at least $`1/N_m-o(1)`$ on every word pair. Letting the rate slack vanish proves (1).

## Exact inclusion on families with a positive margin

The uniform bound is additive. We give a condition ensuring the original budgets without the additive allowance, independent of input and output sizes. The only nontrivial case has $`\rho C\lt f\lt C`$ and $`\Delta=r_c-r_0\gt0`$. Otherwise inclusion follows directly from (2)–(5) in [the common comparison](j20-timing-inclusion-posterior.md#claims). Put

```math
 H=h(\rho),\qquad D=f-\rho C,\qquad
 \delta=\Delta^2/(4H),\qquad
 v_0=\delta D/(2H f).
```

Then

```math
 b_\beta\ge t+\eta,\qquad
 \eta=\min\{\delta/2,\ 2\rho(1-\rho) r_0 v_0^2\}.
 \qquad (5)
```

Indeed [the two independent bounds](j20-timing-inclusion-small.md#a-uniform-gap-above-the-prior-wise-price) at `610e7599e`, (3) and (7), give $`b_\beta\ge r_0+\delta`$ and $`b_\beta\ge r_p+2\rho(1-\rho) r_0 v^2`$ for $`v=\mathrm{TV}(p_0,p_1)`$. To handle $`v\le v_0`$, take input law $`\pi_x=\max(p_0(x),p_1(x))/(1+v)`$. At the independent test $`(\pi,\pi)`$ choose a scheme at reverse cost at most $`r_0`$ and forward at most $f$. Concavity and nonnegativity of channel information give $`I_{p_s}(D_U)\le(1+v) I_\pi(D_U)`$ separately for each membership and signal, because $`\pi`$ contains $`p_s`$ with weight $`1/(1+v)`$. So the actual forward charge is at most $`(1+v)f`$, and the reverse charge is at most the unconditional $`r_0`$. Mix in the membership signal with constant potential report off requests, paying at most $`H,\rho C`$, with weight $`vf/(D+vf)`$. This restores the exact forward price while adding at most $`Hv f/D\le\delta/2`$ to the reverse price. Applying the two bounds in their respective ranges proves (5).

Thus $`w_\beta\le b_\beta`$ whenever $`\epsilon_m\le\eta`$ and $`0\lt\beta\le1/N_m`$. In particular a **single positive overlap threshold** suffices on any family where $`r_0,\Delta,D/f`$ are bounded below by positive constants. The density then stays interior since $`h(\rho)\ge r_0`$. This removes alphabet and capacity limits from that exact inclusion. It leaves open exact inclusion without margin or throughout the remaining overlap interval.

## Adverse cases and checks

Take two observations that respectively copy and complement membership exactly. Both profiles vanish identically, yet their equal mixture is independent of membership. For the full membership signal, the two conditional prices are zero and the mixture price is one at half density. Thus treating a cell as convex would fail even at zero diameter in the profile. In the other direction a constant input and a uniform input, both independent of membership, have identical profiles but their identity-report prices differ by the entire log alphabet size. This is why the proof needs the forward separation step.

[Python](j20-timing-inclusion-profiles.py) checks 40,960 entropy increments, 1,280 mixture tests, both adverse examples and 4,624 exact restoration budgets. [Lean](j20-timing-inclusion-profiles.lean) checks the profile and cell averaging bounds and the envelope and restoration inequalities. The four declarations use only `propext`, `Classical.choice` and `Quot.sound` at trust zero. The compactness, separation, entropy and code arguments are handwritten. Independent checking and priority remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-timing-inclusion-profiles"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
