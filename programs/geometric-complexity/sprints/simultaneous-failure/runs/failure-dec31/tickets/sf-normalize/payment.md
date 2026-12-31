# Matching the entire signed total still leaves too little negative payment

**NORMALIZE · structural lower bound · author argument.** At one joint minimum the total in the signed balance can be realized exactly by feasible allocations of prescribed prices. Yet **every** allocation obeying the price and location conditions below falls short of the required payment by at least $1/800$, even allowing fractional regrouping of the physical differences and ignoring individual tightness. A quantitative inequality also covers changes of prices. This uses unreviewed inputs from [BALANCE](../sf-balance/prices.md) and [SYNTH](../sf-synth/result.md).

## 1. A fixed total on one sequence

Use [the forward orbit](orbit.md) at `8199b2db6736c95be912997acd673a3e640b3fd3` with its notation. On the single sequence of records of $`j(n)/n^3`$ tending to zero choose **the joint minimum of (24)** there. Thus $`s=j(n)=o(D^{3/2})`$, $`C=C_n`$, $R=C+Q$, and $U$ is any complete joint left factor of width $s$. All lift choices precede prices. The two physical systems together cost at most $2s$ with the original real coefficients, equations and arbitrary fibers allowed. Include all tested prices, the original facet rows and the rows needed in [the signed balance](normalization.md#3-two-signed-lists-with-exact-price-balance) in $W$. Duplicate labels can be merged.

Put $`\lambda=1+K/c`$ and use $`\ell`$ for the row coefficients of $`J_0=\lambda A-B`$. By (4)–(5) and the joint signs at this minimum there is a list of differences $`d_i=f_i-\gamma_i`$ with

```math
 \begin{aligned}
 &U^\top f_i\ge0,\qquad \gamma_i\ge0,\qquad
 p_i=W^\top f_i=W^\top\gamma_i,\qquad \gamma_i^\top h_C=h_C(p_i),\\[0pt]
 &\sum_i d_i=\ell,\qquad
 \mathcal P(d):=\sum_i[-d_i^\top h_C]_+=J_0(Q)=J_0(R).
 \end{aligned}                                                            \qquad (25)
```

Here $`[z]_+=\max(z,0)`$. The negative payment comes from the terms tight on $R$. The comparison on $C$ holds because the incident rows share their maximizing word. We will test the payment even for lists where individual tightness on $R,Q$ is dropped.

**The payment exceeds the prescribed price gain.** Use [SYNTH, equation (24)](../sf-synth/result.md#2-even-paying-for-the-exceptions-leaves-slack) at `1a093381f7187e9b11b3291ebef9ba0cd80df5cf`. Its scalar estimate requires only the width and slack hypotheses. In particular [the hit argument](../sf-synth/tight.md#4-a-point-cannot-have-small-slack-on-many-hits) at `675437f9ade3204a533ca4629c49e735fe4ccb65` uses the positive lift and all translated words, independently of the minimizing functional. Apply it at each cut orientation $g$. Equivalently apply it to $`g^\top Q`$ and $`g^\top R`$ after translating the latter to absorb the translation of $`g^\top C`$. Slacks and the panel functional are invariant under these translations and joint cost stays fixed. At each orientation the right side of SYNTH (24) is $`\xi=\kappa(1-sD^{-6})/400`$. Averaging and using the width bound in [the orbit proof](orbit.md#2-pay-the-reverse-rows-from-the-forward-orbit) yields

```math
 \begin{aligned}
 (1+\omega s)A(R)-B(R)&\ge \xi,\\[0pt]
 J_0(R)&\ge \xi+(K/c-\omega s)A(R)\\[0pt]
       &\ge K+\xi-\omega sc\ge K+1/800 .
 \end{aligned}                                                            \qquad (26)
```

Indeed $`A(R)\ge c`$, $`K\ge\kappa t`$, $`\omega sc=o(1)`$ and $`\xi`$ tends to $1/400$. This uses the original $s$ orders in the aggregate estimate. No refinement orders are being included at that cost.

## 2. Feasibility at exactly this total

Take the following labeled price amounts $`p_l^*`$ with assigned cuts $`v_l`$. For every orientation $g$, assign the cut $`v_g=o+g(0-o)`$ to all its labels. Give one label to each $B$ and one to the pool at $g$. Add one further label with price zero and any assigned cut.

```math
   p_{g,B}^*=\frac{\kappa}{|G|N}gP_B^*,\qquad
   p_{g,\star}^*=\frac{1-\kappa}{|G|}g\bar w .
```

Write $`H_v(p)=h_C(p)-p\cdot v`$. For any $p$, $`H_{v_g}(gp)=h_C(p)`$ since $`C=v_g+gC`$. Hence

```math
                        \sum_l H_{v_l}(p_l^*)=K .                            \qquad (27)
```

Apply [the forward allocation](orbit.md#2-pay-the-reverse-rows-from-the-forward-orbit) with $S=s$, which includes the full exceptional-price charge of [equation (10)](valuation.md#1-the-extra-input-on-the-reverse-prices) using [BALANCE (7)](../sf-balance/prices.md#1-an-explicit-family-and-a-cost-for-excluding-it) at `8ea99ba25464ee6f14095bccf0e16c163ddc768d`. It uses input weights $`(1+\omega s)\pi(A)/|G|`$ on $`gw_A`$ and attains all stated nonzero price amounts. The leftover weights $`(K/c-\omega s)\pi(A)/|G|`$ are nonnegative. Give them to the extra label. They sum to price zero by the orbit mean. Each signed vector $`f_l`$ pairs nonnegatively with $U$. Every negative entry is on a row $w$ where $`H_{v_l}(w)=0`$, because the only added weights off the original orientation were nonnegative.

Choose $`\gamma_l`$ to be the nonnegative weight of that output price on its corresponding row $`gP_B^*`$ or $`g\bar w`$, and the zero vector for the extra label. These are tight on $C$ at their own prices. The differences $`f_l-\gamma_l`$ sum to **exactly** $`\ell`$ on the whole row set. There is no assertion that these $`f_l`$ are tight on their assigned bodies.

## 3. The obstruction holds for all choices under these constraints

Consider **any** list with the first line of (25), one term per prescribed price, and $`H_{v_l}(w)=0`$ wherever $`f_l(w)\lt0`$. This allows a new split for every factorization, with negative entries anywhere in the entire assigned normal cone. For each term,

```math
         -d_l^\top h_C=H_{v_l}(p_l^*)-f_l^\top H_{v_l}
                          \le H_{v_l}(p_l^*) .
```

The right side is nonnegative, so it also bounds the positive part on the left. Equation (27) gives $`\mathcal P(d)\le K`$. In particular the feasible split in Section 2 matches the total, and therefore all its aggregate support evaluations, yet cannot meet even the second line of (25).

This obstruction is also physical. We have $`h_C=Uz`$ on these rows for a signed vector $z$ by subtracting matched positive columns to span $W$, then using the two support blocks. Equivalently subtract the columns of $q+0$ and $q$ for any $`q\in Q`$. Thus each payment is read from $`U^\top d_l`$ alone. Any partition with nonnegative weights $`\beta_{il}`$ and $`\sum_i\beta_{il}\le1`$ replacing the differences by $`\sum_l\beta_{il}U^\top d_l`$ has payment at most $K$ by subadditivity of the positive part. This includes arbitrary reassignment to the two bodies, adding terms with zero $C$ reading, and convex averaging of lists before partitioning. The bound passes to limits on fixed finite output lists. Overspending one label is a new resource. Repeating its incidence does not establish an inequality count.

## 4. How far must a different list move?

Return to any list with the first line of (25), with arbitrary prices and negative entries. Assign its terms arbitrarily to the labels of Section 2. Splitting a term proportionally before assignment is allowed. Put $`P_l=\sum_{i\mapsto l}p_i`$. Use three nonnegative quantities, with $T$ local to this section.

```math
 \begin{aligned}
 E&=\sum_l\sum_{i\mapsto l}\sum_w [-f_i(w)]_+ H_{v_l}(w),\\[0pt]
 T&=\sum_l\left(\sum_{i\mapsto l}h_C(p_i)-h_C(P_l)\right),\\[0pt]
 M&=\sum_l H_{v_l}(P_l-p_l^*).
 \end{aligned}
```

The first is negative mass weighted by actual target slack. The second measures lost subadditivity equality when one label is split. The last charges the net price mismatch at its assigned cut. In particular several terms sharing a target maximizer have zero loss in the middle expression for their label.

For every assignment,

```math
             \mathcal P(d)\le K+E+T+M,\qquad
             \text{(25) at the minimum}\Longrightarrow E+T+M\ge1/800 .                                     \qquad (28)
```

To prove the upper bound take each positive part in Section 3 at price $`p_i`$ and include the negative mass contribution explicitly. Summing the price terms $`H_{v_l}(p_i)`$ costs $`T+\sum_l H_{v_l}(P_l)`$. Subadditivity bounds the latter sum by $K+M$. Equation (26) proves the lower bound. This argument does not assume the list came from the allocation or even that the individual terms are tight on $Q$ or $R$.

**Repeated padding and replacements.** The original positive tight list retains its signed readings after every $`Q_\tau=Q+\tau R`$, $`R_\tau=(1+\tau)R`$ with inherited $U$. Only the positive tightness is used in that observation. The payment of that sublist alone is $`J_0(R)`$ and so also requires (28). For a fresh joint factor of width $s$ on the padded pair the [removal test (9)](padding.md#3-how-much-of-the-positive-body-can-the-joint-factors-remove) uses only minimality, positivity and vanishing on $C$, so applies with $`J_0`$. Either that factor cannot undo the entire padding, or the gap test recovers an original joint factorization on the same generators. In the latter case (25)–(28) apply afresh. For the former case no signed balance for the new factor has been assumed. No cost from a different minimum or an extra portfolio is folded into $s$.

**What remains open.** [SYNTH, Sections 2–3](../sf-synth/result.md) controls strictness and face payments of selected allocations including adaptive product refinements. Here (26) uses that author's aggregate estimate. The new obstruction matches the entire signed total, ranges over all choices satisfying the stated price and location conditions, and gives a quantitative necessary loss even for other prices. A specially chosen list can pay that loss. No upper bound on $E+T+M$ follows from small joint width here. In particular (28) gives no lower bound on the number of physical inequalities by itself.

[Payment.lean](Payment.lean) checks the margin from the scalar hypotheses, the single-term estimate, monotonicity under fractional partition and the final loss implication. Lean 4.19.0 with [the pinned dependencies](normalization.md) prints only `propext`, `Classical.choice` and `Quot.sound` for those four statements. The cited split and slack inputs, geometric transfers, list existence, regrouping by price and asymptotics are by hand. No independent verdict.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-normalize
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Payment.lean")
node graph/github_math.cjs "$d/payment.md"
```
