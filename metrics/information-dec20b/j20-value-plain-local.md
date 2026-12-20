# Fixed extra TV bounds shared support for a consistent word at every price

**VALUE · j20-value-plain · 20 December 2026 · direct responses.** This closes the low-rate gap in [the high-rate argument](j20-value-plain-direct.md) at `25255a2bc`. With constant observation and baseline, any fixed $k$ and any positive extra TV allowance $`\delta\lt1`$, the number of shared branches needed in [the word formula](j20-value-word.md) at `b15f44e97` is bounded by a function of $`k,\delta`$ alone at the original price. The extra TV is measured after mixing, uniformly over all input words and all sets of $k$ distinct positions. Alice sends one advance message, Bob prepares a single word before seeing positions, and shared and private random bits are unlimited.

Equivalently assume [the direct form (1)](j20-value-plain-direct.md#statement) at every full-support prior with per-branch information bound $R$ and tolerance $e$. We recover that form at cap $R$ and tolerance $`e+\delta`$. This covers a sufficient class of strategies for the announced-pair test. It does not settle the price with arbitrary joint pair decoders when they improve on direct strategies. The [earlier example](../information-dec20/i20-value-consistency.md) at `02e1ef611` separates the two interfaces.

## Preparing the rows

Put $`t=\delta/(20k)`$. Use the high-rate theorem for $`R\ge H`$, where $H$ is its threshold with these smaller parameters. First treat $`t^3\le R\le H`$. We return to smaller rates below. All logs are binary.

Fix any full-support work prior $`\pi`$. Use [the uniform reference step (3)](j20-value-plain-direct.md#one-reference-measure-for-two-different-purposes). This gives branches $b$ with weights $`w_b`$, channels $`P_{b,x}`$ of cost at most $R$ at $`\pi`$, tolerance $`e+kt`$ and reference $r$ such that every mixed row has divergence at most $`(H+1)/t`$ to $r$. Put

```math
m_b=\sum_x\pi(x)P_{b,x},\qquad q=\tfrac12(r+\sum_b w_b m_b).
```

Discard zero-weight branches. For $`D=2^{(H+3)/t^2}`$, call a letter at state $x$ a tail if $`C_x(z)\gt Dq(z)`$ or $`q(z)=0`$. Here $C$ is the specified target. The $q$ mass of these letters is at most $`1/D`$. Binary divergence and $`q\ge r/2`$ give mixed **supply** mass at most $t$ in the tail at every state. For other letters bin $`C_x(z)/q(z)`$ into intervals of length at most $t$. Write $`j_x(z)`$ for the bin, including a separate tail bin, with $`J=1+\lceil D/t\rceil`$ bins total.

We want a finite partition of letters into cells $L$, and of states into groups $G$. Use the slots $`(L,j)`$ at each state for letters in $L$ with $`j_x(z)=j`$. Null letters can be included in any positive cell. Use $`q_L`$ for $q$ conditioned on $L$ and write $`v_{x,L}`$ for its distribution of bins. We need control of the **reference** probabilities of these bins as well as the target probabilities. A large change to the reference can consume the entire small rate budget.

## Partition lemma

For any $`\eta\gt0`$ the following properties hold simultaneously with the two partition sizes bounded in terms of $`J,t,\eta`$ alone.

- Within $G$, target slot laws have TV diameter at most $t$, and for each $L$ the vectors $`v_{x,L}`$ have absolute sum diameter at most $`\eta`$.
- Put $`a_G(z)=\Pr_{X\sim\pi\mid G}(j_X(z)\in\cdot)`$ and $`a_{G,L}=\mathbb E_{q_L}a_G`$. Then

```math
\sum_{G,L}\pi(G)q(L)\mathbb E_{q_L}
   \|a_G(z)-a_{G,L}\|_1\le\eta . \qquad (1)
```

Start with one letter cell. Form the state groups by rounding the indicated probabilities on sufficiently fine grids. For instance with $l$ cells take common mesh $`\min(t,\eta)/(lJ)`$. If (1) fails, refine the letter partition by rounding every $`a_G(z)`$ on mesh $`\eta/(2J)`$. Drop empty and zero-mass cells, retaining all null letters in one positive cell. Consider the energy

```math
\sum_{x,L}\pi(x)q(L)\|v_{x,L}\|_2^2\le1.
```

It increases by the mean squared change of $v$ by conditional averaging. By Jensen over the current state groups this is at least the mean squared Euclidean change from $`a_{G,L}`$ to its refined counterpart. The latter approximates $`a_G(z)`$ within $`\eta/2`$ in absolute sum. Thus the mean absolute sum change exceeds $`\eta/2`$ and the increment exceeds $`\eta^2/(4J)`$. Regrouping states never changes the energy. This bounds the rounds and proves the lemma by finite recursion. This uses the conditional-mean energy method of [Tao v2, Lemma 2.6](https://arxiv.org/pdf/math/0503572v2#page=11) on the slot indicators. The state groups are chosen again at each step.

## Pool the slot laws

For each $`b,G`$ form two slot distributions $`p_{b,G},s_{b,G}`$ by drawing $`x\sim\pi\mid G`$ and taking the slot at that state of a letter drawn respectively from $`P_{b,x}`$ and $`m_b`$. These will be the new supply and its reference. By data processing within groups,

```math
\sum_G\pi(G)D(p_{b,G}\Vert s_{b,G})\le I_\pi(X;Z\mid b)\le R . \qquad (2)
```

The new mixed product test in slots has TV at most $`e+2kt`$ at every tuple. Indeed draw the old state independently inside each group even on repeated groups, use the old test mapped to slots at the drawn states, then change each target slot law by at most $t$. Mixed supplied tail mass at each state stays at most $t$.

The reference $`s_{b,G}`$ has cell law $`m_b(L)`$. Given the cell its bin law is $`d_{b,G,L}=\mathbb E_{m_b\mid L}a_G(z)`$, arbitrary on null cells. Write $`G(x)`$ for the group of $x$. Then

```math
\sum_{b,x,L}w_b\pi(x)m_b(L)
 \|d_{b,G(x),L}-v_{x,L}\|_1\le3\eta . \qquad (3)
```

Indeed comparing to $`a_{G,L}`$ costs at most $`2\eta`$ by (1) and $`\sum_b w_b m_b\le2q`$. The remaining change costs at most $`\eta`$ by the within-group diameter, since $`a_{G,L}`$ is a group average of the $v$ vectors.

## Restoration at arbitrarily small additive cost

Choose $`u\in(0,1)`$ with $`(J+1)u\le t^6/8`$ and $`DJu\le t`$. Given state $x$ and slot $`(L,j)`$, restore the actual letter by the following rule.

- If $`v_{x,L}(j)\ge u`$, draw from $`q_L`$ conditional on that bin.
- Otherwise draw from $`q_L`$.

The rule applies also to the tail bin. It is used at the encoder of a direct response. For ordinary slots below threshold the target mass sums to at most $`DJu\le t`$ at any state. In ordinary slots above threshold, replacing the conditional target by this rule costs at most $t$ total TV when weighted by the target masses, since $`C_x/q`$ varies by at most $t$ per such slot. Therefore the mixed actual answer test after restoration has error at most $`e+5kt`$. To see this, preserve overlap on tuples of ordinary above-threshold slots by the common restoration law, up to the stated change to the target. Charge $kt$ for small ordinary slots by demand and $kt$ for tails by supply.

Write $`\Delta_{b,x,L}=\|d_{b,G(x),L}-v_{x,L}\|_1`$. At fixed $`b,x,L`$ restore the reference conditional bin distribution $d$. The resulting density relative to $`q_L`$ is at most

```math
1+Ju+\Delta_{b,x,L}/u.
```

In fact restoring $v$ itself yields density at most $`1+Ju`$, including the extra mass from small bins. Each individual bin's density is bounded by $`1/u`$, proving the claim by subtraction. Thus after restoration the expected divergence in branch $b$ to the **state-independent** reference $`\sum_L m_b(L)q_L`$ is at most $`R+B_b`$, where

```math
B_b=\sum_{x,L}\pi(x)p_{b,G(x)}(L)
\log(1+Ju+\Delta_{b,x,L}/u). \qquad (4)
```

Indeed first compare restored supply with restored reference by (2), then add the expected log density ratio to this state-independent law. Mutual information is at most this divergence.

Set $`v_*=ut^6/8`$ and $`M=\log(1+Ju+2/u)`$. Take $`\eta`$ small enough that

```math
3\eta/v_*\le 2^{-2(H+1)M/t^6}.
```

By (3) the reference probability of $`\Delta\gt v_*`$ is at most the left side. Replacing $`m_b(L)`$ by $`p_{b,G(x)}(L)`$ in that probability costs divergence at most $H$ by (2) and marginalization. Binary divergence therefore bounds the supply probability by $`t^6/(2M)`$. Elsewhere the log in (4) is at most $`t^6/2`$, using $`\log(1+a)\le2a`$. Hence $`\sum_b w_b B_b\le t^6`$.

Replace branches with $`B_b\gt tR`$ by a constant response. This loses at most $`t^2`$ by $`R\ge t^3`$. Retain the good branches' unnormalized mixed **slot** product table on group tuples by Carathéodory, preserving their total mass. With $g$ groups and $l$ cells this uses at most $`1+(glJ)^k`$ good branches. Since restoration depends only on state and slot, it preserves the resulting mixture exactly. Finally replace answers independently with probability $t$ by a constant. Disclosing the flag bounds the cost by $`(1-t)(1+t)R\le R`$ in every branch. The total error is at most $`e+6kt+t^2\le e+\delta`$.

## Tiny and zero rates

For $`R\lt t^3`$ one can even use zero-cost branches. At each test prior take the original lottery and let $`m_b`$ be its output marginals. Replace every row in branch $b$ by $`m_b`$. Pinsker and Jensen give mean one-site TV cost at most $`\sqrt{R\ln(2)/2}\lt t`$ averaged over states and branches. The minimizing lottery before replacement can be selected on the boundary of the prior simplex too by compactness in [the word formula](j20-value-word.md#price). Take a finite subcover of the prior simplex by these choices with mean cost below $t$, keeping each choice's references fixed within its neighborhood. Finite minimax yields a mixture with at most $t$ mean one-site loss **at every state**. Thus a state-independent mixture $`Q=\sum_b w_b m_b^{\otimes k}`$ has error at most $`e+kt`$ for every target tuple. We still need bounded mixture size.

Here is the finite extension of [the two-axis regularity argument](j20-value-recommendations.md) at `4e8cb61a1`. Write $`r=\sum_b w_b m_b`$, $`a=1/t`$ and $`B=a^k/t`$. Zero the cells of $Q$ above density $B$ relative to $`r^{\otimes k}`$, giving $F$. For any product probability target $T$, this loses at most $`kt+t`$ overlap. Indeed on cells where any target marginal exceeds $a$ times $r$, the corresponding $Q$ mass is at most $t$ per coordinate by its marginal. Elsewhere the target density is at most $`a^k`$ and the discarded region has reference mass at most $`1/B`$.

Average $F$ on products of cells of **one common partition** with $l$ cells, using the product reference, to obtain $`F_0`$. For any prescribed decreasing positive function $`b(l)`$ there are a partition and a refinement with average $`F_1`$ such that

```math
\|F_1-F_0\|_1\le t,\qquad
\max_{E_1,\dots,E_k}|(F-F_1)(E_1\times\cdots\times E_k)|\le b(l).
```

Both sizes are bounded in terms of $`k,B,t,b`$. Start with one cell. For fixed coarse size refine by each violating box's $k$ sides until the box bound holds. Each step multiplies the cell count by at most $`2^k`$ and increases the mean squared density by at least $`b(l)^2`$ by projection and Cauchy. Energy is at most $B$. If the first bound fails, use the refined partition as the new coarse partition. This costs more than $`t^2`$ in energy, giving the asserted recursion. Keep any letters null under $r$ in a positive cell, using zero point masses there.

The event of target excess over $`F_0`$ can be approximated up to $t$ loss in the excess by a disjoint union of at most $`N(l)`$ boxes for a function depending only on $`k,l,t`$. Indeed $`F_0`$ is a sum of at most $`l^k`$ weighted product laws. In each coordinate take the sum of their factor laws and the target marginal as reference, of mass at most $`1+l^k`$. Round the corresponding densities down on mesh $`h=t/(2k(1+l^k)^k)`$. Under the product of these new references each product density changes by at most $`kh`$, so a wrong comparison costs at most $`2kh`$ pointwise. Binning all the one-coordinate densities supplies at most $`N(l)=(2+1/h)^{k(1+l^k)}`$ boxes.

Take $`b(l)=t/N(l)`$. On the approximating event compare $`F_0`$ to $`F_1`$ and then $F$, losing at most $`2t`$. Hence $`F_0`$ loses at most $`3t`$ overlap versus $F$, **uniformly** over product targets. The same averaging of the entire $Q$ dominates $`F_0`$. Implement it by retaining each branch's cell probabilities and restoring labels independently from $r$ conditional on the cell. This is still a mixture of identical-factor products. Preserve its cell table with at most $`1+l^k`$ branches. The error is at most $`e+2kt+4t`$. This finishes all rates.

## Verification and boundary

[Python](j20-value-plain-local.py), run with `python3.13 -B metrics/information-dec20b/j20-value-plain-local.py`, checks 30 positive refinement increments, the conditional drift estimate and 17,280 exact reference restoration inequalities. In particular a fallback on tiny bins adds a term to the density even when the initial bins match exactly. [Lean](j20-value-plain-local.lean) checks the weighted energy identity and the density comparison with that term included, using project Mathlib with `--trust=0 -DwarningAsError=true`. Both print only `propext`, `Classical.choice` and `Quot.sound`. The full derivation including the zero-rate regularity argument remains mathematical, with independent review and priority open.

For the announced-pair question, a direct lottery at the announced price is now sufficient for a uniform support bound. An obstruction would need a strict advantage from seeing **both** records before producing an answer. The restoration above is applied at the encoder given the state. If the chosen label also depends on a partner record, replacing several possible labels at once may raise information by more than (4). No assertion is made about arbitrary joint decoding or about total shared randomness.
