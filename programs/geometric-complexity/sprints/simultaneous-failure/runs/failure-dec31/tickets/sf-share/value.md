# Packing the actual value of the dual violations

**SHARE · [slack](../../../../../../OBLIGATIONS.md).** Giving credit only for the net value removes the normalization problem of [the first test](packing.md). The resulting fractional packing has an exact description on the original generators. It has a useful alternative. Either a cubic amount packs, or a single set of fewer generators contains whole groups that must account for a high nonnegative rank in **every** panel. The rank is a demand on the groups. Their physical cost remains unresolved.

## 1. What a generator pays

Use the notation and hypotheses of [Sections 1–3](https://github.com/amcnamara/research-complexity/blob/b179050f8da1e80c728835a93041bd8c37473fae/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-share/packing.md). Fix $`0\lt \tau`$ and allow all splits (5) of value $`e\gt \tau`$. The sprint threshold is $`\tau=1-1/D`$. Use one common signed list $`Ub_x=H_x`$ and let $`q_i=-\sum_x g_{xi} b_{xi}`$. Define

```math
 \Phi_\tau=\sup\left\{\sum_t\theta_t e_t:
 \quad\theta_t\ge0,\qquad \sum_t\theta_t[q_{ti}]_+\le1\quad(i=1,\ldots,r)\right\}. \qquad (10)
```

The supremum covers lists, finite families of tests including repetitions, and weights. One unit of **net** value costs at least one unit of capacity. Large cancelling terms can only increase the charge. Always $`\Phi_\tau\le r`$, without a conversion constant.

For a panel $P$ decompose the active set $`I_P`$ into connected components as follows. On this set join two indices if some nonnegative vector in the row space $L$ of $U$ has inclusion-minimal nonempty support contained in $`I_P`$ and containing both. Denote the partition by $`\mathcal C_P`$. It depends only on the full $U$ and on which rows the panel uses. In particular a ray may come from signed weights on prices outside the panel.

For $`C\in\mathcal C_P`$ put $`V_C=L\cap\mathbb R^C`$, embedding by zeros, and let $`\alpha_C`$ denote the restriction of $`\alpha=U^\top\pi`$ extended by zero. Define

```math
 E_{PC}=\max\left\{-\sum_x g_x^\top b_x:
 \quad g_x\in V_C,\quad g_x\ge0,\quad\sum_x g_x=\alpha_C\right\}. \qquad (11)
```

All words here belong to $P$. By minimal support decomposition, restriction to a component preserves membership in $L$ for each nonnegative vector supported on $`I_P`$. This includes $`\alpha`$, each $`g_x`$ and each row $`u(w)`$ of this panel. Conversely component splits sum to a legal split. Therefore the maximum in (11) exists, the representative drops out, and $`E_P=\sum_C E_{PC}`$.

In fact $`E_{PC}\ge0`$. For a row in the panel take a winning $Q$ column there. Its slack and that of its sum with the origin both vanish. Thus $`u(w)_C^\top b_0=0`$ using that column, hence using every representative since $`u(w)_C\in L`$. Average over the panel and allocate all of $`\alpha_C`$ to the origin. More generally

```math
              u(w)_C^\top b_x\ge0 \quad\text{for every word }x,          \qquad (12)
```

by the same winning column argument, since the translated slack is nonnegative.

## 2. Exact description

Use eligible panels $`E_P\gt \tau`$. Associate to each the following polytope of probability vectors $p$ on the physical generators. Write $`p(C)=\sum_{i\in C}p_i`$.

```math
 p_i\ge0,\quad\sum_i p_i=1,\quad
 \mathrm{supp}(p)\subseteq I_P,\quad
 \tau p(C)\le E_{PC}\quad(C\in\mathcal C_P).                           \qquad (13)
```

**Theorem.** If every eligible panel has more than $`2r^2+r`$ nonorigin words, then $`\Phi_\tau`$ equals the maximum total weight of profiles (13) subject to unit capacity on each generator. In particular a single panel with one active component and $`E_P\gt \tau`$ can use its **entire** active size in (10), even if almost all its true loss came from a few special rows. The theorem determines the best possible packing over all the accounting choices in (10). It does not infer that the active size is large.

**Upper direction.** Put $`c_C=\sum_{i\in C} q_i`$. Then $`c_C\le E_{PC}`$ and $`\sum_C c_C=e`$. Keep mass $`[c_C]_+`$ in $C$ drawn from $`[q_i]_+`$ there. Such mass is available since taking positive parts before summing cannot decrease the sum of positive parts over components. Discard further mass to leave total $e$, then divide by $e$. This gives (13), with $`ep_i\le[q_i]_+`$. Use weight $`\theta e`$ for this profile.

**Reverse direction.** The fractional maximum exists since it suffices to use the finitely many vertices of (13) for all eligible panels and total weight is bounded by $r$. One may use at most $r$ profiles. Any linear dependence among more can be used to change the weights, keeping total load fixed and eliminating a positive weight. Total weight is the sum of the loads. If there are no eligible panels both sides are zero.

For each retained profile first realize component values $`\tau p(C)`$ by mixing an optimum in (11) with the zero-value allocation to the origin. If $`E_{PC}=0`$ simply use that allocation. Mix the resulting split by a small positive fraction with the joint optimum, obtaining a strict violation. Each component optimum can be taken on at most $`|C|`$ words by the linear dependence argument in [the first proof](packing.md#simultaneous-concentration). Thus each trial so far uses at most $r$ nonorigin words. Choose the same component optimum in both mixtures.

For that trial take a spanning tree in each component. For each tree edge choose a minimal positive vector $g$ witnessing adjacency and scale it to satisfy $`0\le g\le\alpha`$. Use a different nonorigin word $y$ for each edge of each trial, outside all current supports. At most $`r^2`$ words have already been used and fewer than $`r^2`$ new ones are needed. Even when the panels coincide, the word count permits these choices. For each edge mix in a positive amount of the split giving $g$ to its $y$ and $`\alpha-g`$ to the origin. Take total perturbation sufficiently small to preserve the strict violation. In the limit of both mixtures tending to their initial values, each component total tends to $`\tau p(C)`$.

By (9) of the first proof, changing the signed representative at this $y$ permits any transfer between the endpoints of the edge while preserving every other debit outside those endpoints. No other trial uses $y$ with positive mass. Tree edge differences span the vectors of sum zero on the component, by eliminating leaves. Therefore make the debits equal to $`\tau p_i`$ except for the difference in the component total, placed at one index per component. A singleton also satisfies this prescription. The resulting list is common across all trials. Their values tend to $`\tau`$ and their positive debits tend to $`\tau p_i`$. Use the profile weights divided by $`\tau`$, rescaling all weights down by the maximum of one and the largest resulting load. This divisor tends to one. This proves equality of the suprema. No limiting representative is required.

## 3. A common subset forced by insufficient packing

For $`J\subseteq[r]`$ define the union of whole components inside it and the available value outside those components,

```math
 A_P(J)=\bigcup_{C\in\mathcal C_P:\ C\subseteq J} C,\qquad
 d_P(J)=\sum_{C\in\mathcal C_P:\ C\not\subseteq J} E_{PC}.
```

Let $`h(s)`$ be the smallest size of a single $J$ with $`d_P(J)\le s`$ for every eligible panel. The eligible list stays fixed at $`\tau`$. Then for $`0\le s\lt \tau`$,

```math
             h(\tau)\le\Phi_\tau\le\frac{h(s)}{1-s/\tau}.               \qquad (14)
```

For the first inequality take $J$ to consist of the saturated indices of an optimal packing of (13). Its size is at most the total load. If $`d_P(J)\gt \tau`$, distribute $`\tau`$ among components meeting the complement with each amount at most $`E_{PC}`$. Within each component put that amount on an unsaturated index and divide by $`\tau`$. A small positive multiple of this profile still fits, a contradiction. For the second inequality every profile spends at least $`1-s/\tau`$ of its mass inside any witnessing $J$ for $`h(s)`$. Sum its capacities. All orders of overlap between the panels are allowed.

There is a rank test on the **same** set $J$ given by the first inequality. For a panel put $`A=A_P(J)`$ and form the matrix

```math
                  M_A(w,x)=u(w)_A^\top b_x .                          \qquad (15)
```

It uses the panel rows and words. It is independent of the signed representatives, is nonnegative by (12) and is bounded entrywise by $`H_x(w)`$ because the components sum to the full table.

**Necessary rank.** With the sprint panels, threshold $`\tau=1-1/D`$ and $`r+1\lt D^{3/2}`$, some $J$ of size at most $`\Phi_\tau`$ satisfies, simultaneously on every panel,

```math
            \mathrm{rank}_+(M_A)+|I_P\setminus A|+1\ge D^{3/2}.        \qquad (16)
```

To see this, for each remaining component take the primal of (11) with variables $`d,z_x\in\mathbb R^C`$,

```math
 \min\alpha_C^\top d,\qquad
 z_x\ge0,\qquad z_x-d-b_x|_C\in V_C^\perp\quad\text{for all }x .
```

Orthogonality here is within the coordinates of $C$. A sufficiently large positive $d$ gives feasibility. The dual is (11) by pairing the equality modulo $`V_C^\perp`$ with vectors in $`V_C`$. Duality and attainment apply. Pair the primal equations with $`u(w)_C`$. The resulting nonnegative factors have entries $`u(w)_C^\top b_x+\delta_C(w)`$ with $`\delta_C(w)=u(w)_C^\top d`$. The origin forces $`\delta_C(w)\ge0`$. The mean shift summed over the remaining components is $`d_P(J)\le\tau`$. Including (15) therefore gives factors of width $`\mathrm{rank}_+(M_A)+|I_P\setminus A|`$ for the entire panel with that common nonnegative row shift. The [reviewed mean and shattering argument](https://github.com/amcnamara/research-complexity/blob/b1bf8cbb3f80c021e0587c32aba64319b0f11f85/programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-check/review.md) applies directly to these factors. It spends one extra position and yields (16).

For a numerical test, let $`N_C`$ count the distinct minimal supports used to decompose all $`u(w)_C`$ on this panel. For a minimal vector $g$ used at a row, $`g^\top b_x\ge0`$ by using a winner at that row, just as in (12). All minimal vectors on the same support are proportional. Thus $`\mathrm{rank}_+(M_A)\le\sum_{C\subseteq A}N_C`$, summing over whole components. Each $`N_C\le 2^{|C|}-1`$. This is a count of rays, and the rays in one component may use the same generators many times. Replacing $`N_C`$ by $`|C|`$ without an argument would lose precisely this distinction.

**Boundary of the lower bound.** A hypothetical $`a+b=o(D^{3/2})`$ gives $`r\le a+b`$, so (13)–(16) hold, all panels are eligible and the word count is automatic. The same holds with the actual $`a+2b`$ after one padding, or with separated factor lists. A lower bound $`\Phi_\tau\ge cD^{3/2}`$ would give the requested cost directly, or half that constant after padding. The remaining step is to price the high ranks in (16) on the original lifts. For example $`J=[r]`$ always passes the rank test when all components are retained, since it returns the original hard slack on each panel. Thus (16) alone does not rule out small $r$. Neither the number of failing panels nor the magnitude of a single $`E_{PC}`$ supplies the missing price.

All results concern the additive debits (6). Constraining the accounting to the given nonnegative preimages, prescribing exact dual optimizers alone, or charging other data of the bodies can change (10). The proof of (9) has [Lean coverage](Charges.lean). The component argument, limit with shared words and application of the shifted rank theorem are hand proofs. Independent verification and priority are open.
