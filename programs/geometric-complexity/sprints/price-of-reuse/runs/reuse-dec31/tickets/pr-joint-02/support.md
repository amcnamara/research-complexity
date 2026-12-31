# What is fixed at an end, and when can a slot pay a unit?

**JOINT · clarification and strengthening of [the scalar result](rate.md) at `434529233716dd18220721fcd5ee7d1753f7f1c2`.** The infimum (11) as written imposes no payment threshold. For the upper bound (15), the slots used in the signed reconstruction can in fact all be required to pay at least one at **one common current payload price** on the chosen terminal average. The same prices work for the entire tree. The conclusion is still about one scalar equation per stage. It supplies no cap for a simultaneous allocation across sources.

## 1. Which data are pinned?

Use [the negative lift and equations (1)–(7)](pin.md) at `04fdef1f5e4159443e8f45184201e1e46ea0b3d8`. Fix the physical averaged preimage of a terminal $V$ and the component outputs. Consider any other component preimages giving this same average. In each block eligible there all seven $`O_w`$ positions have average zero. By nonnegativity each is zero at **each component**. Equations (4) then determine the four $W$ values, the two $U$ values and the full $Z$ value separately at every label, including the pair labels. For a block ineligible there the average of each of these seven internal values is zero, so the values are zero. This proves invariance under changing representatives at the same physical average. It does not require the actual equations to determine the underlying old preimage.

At a segment position the entire old parameter is fixed by the projected leaf objective. The chosen output wins that objective. Each summand in every decomposition must therefore win separately, and the optimal segment endpoints are strict even on repeated copies. Hence $`z_\ell`$ is constant across the components of this leaf. The ordinary residual in (5) has mixed matrix **minus** the mixed matrix of its active split slot. Thus even a direction fixed by special prices may cancel completely in the original segment contribution. The old positive factor in (1) still pays for the word. At general old positions there need not be such constancy. No bound on the scalar dimension of the old residual follows.

For the [group comparison](../../reports/2026-12-31-140500-ray-payments.md) one fixes just the averaged group payments and mixed equations. The unpacking argument in [Section 4 of the construction](pin.md#4-what-the-mixed-equations-force) uses the given physical allocation of those averages to show that a singleton $Z$ used at an ordinary row still has the forced direction, up to normalization. In fact in the last payload its mixed value also follows by (4) with the actual mixed right sides, without setting the last difference to zero. This comparison does not impose (5) as a separate linear constraint on the auxiliary arrays. The preceding residual identity concerns true component preimages. If one changes the averaged payments, for example by taking all the off-list residuals equal to the actual losses and setting all internal values to zero, the pins can disappear.

## 2. A common unit row at the very same ends

At every parent and child use the price of step $`m-2`$. Strengthen (11) by restricting the surviving slots to those with raw payment at least one at that step on the chosen terminal average. Use the same $`\lambda=n^9`$, the same bodies and width (10). Choose the allowed weights and constants **before** the path as follows.

**First fix the available positive margins.** The successive faces, all chosen preimages before splitting, all masks including those in the private histories and the length $M$ can be fixed before the cumulative ratios. On every eligible block the quantities $`C_1,C_2,C_4`$ in (3) are then fixed too. Their constants come from the minimum of the new elementary reading on the preceding face, independently of any sufficiently large ratio. Choose $`\gamma`$ small enough that $`\gamma C_2\le z_\ell`$ on each eligible label. After choosing prices, take $`\epsilon`$ as in (3) and $`\delta`$ small enough that $`\delta J\le C_2/2`$. Thus every eligible value of the split slot satisfies

```math
                       Z\ge\gamma C_2/2\gt0.                         \qquad (17)
```

The minimum of these lower bounds over all nonempty blocks and their distinguished columns is strictly positive. Call it $z_0$. It need not have a polynomial numerical bound. The order of choices is valid since $`\epsilon,\delta`$ can shrink without changing this floor. Formula (7) allows arbitrarily small nonzero scales.

**Then amplify the inherited duals.** Let $`f_i`$ run through all elementary readings on a history, including closes. Fix reference prices $`p_i=f_i+\Theta p_{i-1}`$ with a common sufficiently large $`\Theta`$ and zero initial price. Choose product duals for the original negative product $`Q_0+(1+2\lambda)R_0`$ at every reference node. Let $`\beta_0`$ be the least strictly positive multiplier used on any of the $`b_0`$ positions over this finite tree. These multipliers include ordinary segment contributions. Take $`R'>0`$ so $`R'\beta_0 z_0\ge1`$.

In [the four prescribed histories per block](pin.md#2-four-histories-and-seven-private-rows) and everywhere else use every successive ratio at least $`\Theta+R'+1`$. This is possible even with the increments in (7), by choosing the common decreasing weights with enough room, as in that construction. For the actual cumulative price written through step $u$ with $`\alpha_u=1`$,

```math
       \sum_{i=1}^u\alpha_i f_i
          =p_u+\sum_{i\lt u}(\alpha_i-\Theta\alpha_{i+1})p_i .         \qquad (18)
```

Each coefficient for $`i\lt u`$ is at least $`R'`$. The reference faces are nested with a common minimizer, so the same linear combination of reference duals is optimal. Use these duals on ordinary rows with the split rule (5). Keep (4) on the seven designated rows of each block. All nodes with a shared prefix use its one chosen sequence of prices. An identity such as (18) is an identity of prices and optimal losses even when the actual dual at an ancestor is supplied by (4).

Count $s$ using the first $`m-3`$ steps in place of $`m-2`$ in [Section 1 of the rate proof](rate.md#1-one-precise-comparison). An old position used there has a positive reference multiplier at a step strictly before $`m-2`$. Consequently on that step $`m-2`$ its eligible slot has payment at least $`R'\beta_0 z_0\ge1`$ on **every** component and on the same physical average. This is a singleton group too. For $`H\gt0`$ the rank and mismatch arguments give $`s\ge\max\{m-3,LH\}`$. After the allowed erasures $`s'\ge\max\{s/3,m/3\}`$ still holds for large $n$. None of these steps is a private row, even at a prefix used in the construction. Thus (13)–(16) apply unchanged, for all histories and all matched sibling ends. For $`H=0`$ the zero solution still works. The general lower direction permits the larger set of positions and so remains valid for this restriction.

## 3. A stronger payment fact for the segment slots only

In (9) take the segment parameter in $`[0,1]`$. Its width vector has length parameter $`M/L`$. On any eligible leaf for its orientation the old slack is one. Write $`G_0=(1+\lambda)M`$. At the special final reading, the contribution of all stage $t$ segments together to $`C_2`$ is $`G_0`$ times the last mask distance, from one to $d$ on this block. The remaining elementary contribution has absolute value at most $`M/2`$ by the choice of length. Thus $`G_0/2\le C_2\le(d+1)G_0`$. In Section 2 we can choose $`\gamma=1/(2(d+1)G_0)`$ for such slots. It gives $`1/(8(d+1))\le Z\le1/2`$.

For any mismatching bit at the current stage and **every ordinary payload step there**, the old paying orientation has multiplier at least $`(1+2\lambda)M/(2L)`$. Indeed the current elementary price is one half in absolute value and all earlier payloads in this stage have the same sign. The scaled contribution to this segment parameter in the product dual is exactly the absolute price times $`(1+2\lambda)M/L`$ when the price is evaluated on the unscaled direction. Its slot's payment at that same end is therefore at least

```math
                     \frac{(1+2\lambda)M}{16L(d+1)}\gt1              \qquad (19)
```

eventually by the allowed polynomial budget in (9), $`M\ge1`$ and $`\lambda=n^9`$. All $LH$ such slots work at once. At the private rows of (4) the ordinary dual is absent. The chance of a path starting with any of the special first masks is at most $`8b_0(2/3)^d`$ under the biased law. No exception is needed for Section 2.

The opposite calibration is possible on another presentation with exactly the same inequality count. Fix all prices. Shrink each $`\gamma`$ enough that every ordinary raw payment on its split slot is below one across the finite leaf list. This still meets (3) and (5), rescales (7) and preserves (11)'s upper estimate using the split slots without a threshold. It changes the special coefficient $`1/\gamma`$, the chosen averaged preimage and the split payments. It is **not** a variation holding the same physical average fixed.

## 4. Boundary with other tests

The unit row in Section 2 is a numerical condition on a matched leaf. It does not imply a switch to it for any specified source, exponential amounts or a load bound. In [CUT (34)](../pr-cut/paired.md) and its [advance-list extension](../pr-cut/groups.md), each step needs a reconstruction on its own incidence set and the sum of charged lengths **across steps** is squared at each recipient. Here the norm at a slot in (11) may use many different payload columns to solve a single vector equation. No bound on the number of listed vectors per incidence or their pooled cost is assumed. [CHECK-04](../pr-check-04/review.md) at `ad238ed3b417` confirms the specified cap implication and allocation. This result does not supply its missing cost estimate. In particular the $`2n^3`$ cap for that specific application must be checked separately from (10).

The [response-space calculation](../../reports/2026-12-31-143400-response-spaces.md) at `473a023e0ac7` allows preannounced scalar spaces and common coefficient combinations over all ends, even after invertible changes on payloads. The [DESIGN example](../pr-design-02/masks.md) at `3a10b90e19c3` distinguishes that test from the number of appearances needed to make functions affine. Our signed coefficients depend on the end, the split directions are gated and (5) retains all the old responses through their residuals. This proof on the negative side gives no inexpensive decomposition of the positive response functions in either sense.

[Support.lean](Support.lean) checks the telescoping substitution, the unit inequality from its local hypotheses, the component zero and residual identities and the guard estimate. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](support.py) checks 3,048 reference expansions and 72,576 guard bounds. The choice of faces, simultaneous calibration, connection to the scalar proof and distinction from allocation are hand arguments. No independent verdict.

```sh
p="$PWD/programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-joint-02"
python3 -B "$p/support.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$p/Support.lean")
node graph/github_math.cjs "$p/support.md"
```
