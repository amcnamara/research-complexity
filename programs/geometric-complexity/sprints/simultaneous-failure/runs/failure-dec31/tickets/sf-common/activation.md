# One history on the rows with large repeated payments

**SYNTH · structural lower bound · hand proof.** The [portfolio test](portfolio.md) at `aff4fa8556139a68f1046e1dc7d5dd6f8b253cc1` and the [payment test](orders.md) at `af75f881c5ebe3983782bccea817ebe97cb6e00b` can be restricted to the **same physical rows**. In fact discard every row of bounded total payment and every row whose clipped change fails to cover nearly all its own payment. On those remaining the actual differences must still be far in rank from any reference portfolio saving a fixed fraction of the history bits. The proof below allows the retained rows to be selected from the entire realized history. The [physical decision](../../../../SPRINT.md) remains open.

## 1. Statement

Use the real lifts, full binary masks, normalized cumulative prices, common columns and simultaneous negative and positive identities in [orders, section 1](orders.md#1-the-actual-payments). Work at $`p=t=m=\Theta(n)`$ equal, $`P=ptm`$, $`b=o(P)`$ on the positive side. Use one terminal negative vertex for each history. For the off-winner reference choose any one fixed $`q_0\in Q^0`$, with one table of preimages throughout. Put

```math
 \varepsilon=(b/P)^{1/3},\quad L=1+\lceil\log_2(bt+1)\rceil,\qquad
 A=\{i:P_i\ge1/\varepsilon,\ C_i\ge(1-\varepsilon)P_i\}.             \qquad (1)
```

Here $`P_i,C_i`$ are exactly the payment and capped mixed change of [orders (2)](orders.md#2-the-charge-and-the-bound) with reference $`s_i(q_0;\cdot)`$. They refer to the same losing payloads, with any one suffix selected per test, including arbitrary selection after observing the columns. The physical rows in $A$ each pay at **one** calibrated substep. To avoid any ambiguity, a row can also occur in a later dual vector, when its earlier zero prevents it from paying on that later losing probe.

Enlarge the difference table to

```math
 \mathcal F(q)_{i,(j,x,y,y')}=s_i(q;j,x,y)-s_i(q;j,x,y')
```

for all ordered pairs of binary payloads. This includes the original unit probes. The rank conclusion below uses the larger table. For fixed $`0\lt\delta\lt1`$ take a fixed portfolio of at most $`2^{(1-\delta)pt}`$ real matrices of this shape, for example including $`\mathcal F(q_0)`$. With probability at least $`1-\varepsilon-2^{-\delta pt/2}`$ on a uniform history, for sufficiently large sizes,

```math
 \begin{aligned}
 \sum_{i\in A}P_i&\ge(1-97\varepsilon)P,\\[0pt]
 \mathrm{rank}\big((\mathcal F(q_*)-B)[A,*]\big)
     &\gt \delta tm/(8L) \qquad\text{for every portfolio entry }B .    \qquad (2)
 \end{aligned}
```

In particular at the actual reference, this rank is borne by changes of **payload differences**, with zero change of the output difference. On these rows one may also multiply each by its own positive paying multiplier without changing rank. Both sign and magnitude of all other differences are unrestricted.

## 2. Why the row groups may be chosen late

Here is a strengthening of [portfolio (1)](portfolio.md#1-statement-with-a-shared-index). Allow disjoint groups $`J_h`$ chosen after the full history, with the same zeros on all matching columns. The $m$ opposite columns per cell used to test rank may also be chosen then, anywhere inside the wrong child block at that label. Allow total deficiency

```math
 d=\sum_{h,j}\big(m-\mathrm{rank}\,F[J_h,O_{hj}]\big).
```

Use any fixed finite column index extension having the same prefix partitions, including ordered payload pairs. Define $r$ now as the rank of $`F-B`$ restricted to the union of the groups. Then the same conditional entropy estimate holds, with the single added term $`2\mathbb E d/m`$ on its right.

To verify this, retain the basis labels $`D_h`$ of that proof but take $`K_h`$ to be the span **only** of the rows named by $`D_1,\ldots,D_h`$, and take $`K_h^-=K_{h-1}`$ with $`K_0=0`$. The chosen rows at time $h$ complete the earlier span on the matching columns through $h$. This inductive property does not require knowing any group in advance. On every restriction to earlier matches through $h-1$ the old basis already spans all the old rows. The dimension drops telescope as before. Independence of the disclosed rows of $`B-F`$ still gives $`g=\sum_h|D_h|\le r`$. The row operations proving the triangular rank bound use only rows inside the union, so they cost at most this restricted $r$. The pivot shortfall is at most $`p(g+r)+d`$.

Move the basis **names** into the prior before classifying uncertain bits. Concretely, first split off their conditional entropy given the portfolio index, at cost at most $`1+L\mathbb E g`$ using the same prefix code. Condition on them and the index throughout the rest of the proof. This changes no cost because that message was already charged once. All training labels and the row sample are drawn independently after this disclosure. The two old increments are now known before each bit, since $`K_h^-`$ needs no other information about earlier groups. The two answers can be heavily biased. Equation (3) of the portfolio proof still holds by the definition of uncertainty under this new prior.

The training discards are conditional on a fixed history, groups and test columns, so their estimates are unchanged. The test for first success remains monotone because the spaces increase. A sampled row's single flag still asserts membership in its own group at first success. The recipient computes that time from the disclosed spans and training words. They do not need a list of the remaining members of the group. Independence of the corrected pivots on the chosen opposite columns still bounds ambiguity because **all** those columns lie in the wrong block. Thus (4) of the portfolio proof acquires $`\mathbb E d`$, proving the claimed entropy cost. This is the step that permits the postselection in (1).

Consequently the number of histories admitting even one choice with **both** $`d\le\delta P/32`$ and $`r\le\delta tm/(8L)`$ is at most $`2^{(1-\delta/2)pt}`$. Use the uniform law on those histories as in [portfolio, section 5](portfolio.md#5-exponential-exclusion-on-the-full-tree). The extra entropy term is at most $`\delta pt/16`$, leaving room in the same estimate. Each witness includes its actual row groups. No count of the possible groups is needed.

## 3. Finding enough independent losing probes

Set $`J_h=A\cap\bigcup_k J_{hk}`$ using the actual calibrated first-tight groups. If $`i\notin A`$, then

```math
 \varepsilon P_i\le1+(P_i-C_i).
```

The [payment bound (3)](orders.md#2-the-charge-and-the-bound) gives mean discarded payment at most $`97b/\varepsilon=97\varepsilon^2 P`$. Outside probability $`\varepsilon`$ at most $`97\varepsilon P`$ is discarded.

At a label, step and opposite control, call payload substep $k$ missed if no retained row pays at least $`1/(2|J_{hk}|)`$ there. The original group is nonempty by unit payment. A miss costs at least one half on discarded rows. For each $`h,j`$, choose a single opposite control suffix minimizing the number of misses across $k$. Its number of misses is at most the average with uniform suffix, so the sum over all cells is at most twice the total discarded payment.

Use the $m$ pairs $`(y^-_k,y^+_k)`$ of these losing tests at this one control, with the preceding payload bits fixed to the mask value as in [DUAL](../sf-partners/partners.md) at `685f7000f5c69513b38eae2ef209f0b33ed728cd`. For each nonmiss select one retained payer. Its difference on the corresponding column is positive since the companion is on the winning face. The selected rows are distinct. Each earlier selected row is zero on both endpoints of every later selected pair because both still satisfy that earlier test. Thus the selected minor is triangular with nonzero diagonal. This is true even with unrelated continuations of those payloads.

Hence $`d\le194\varepsilon P`$ outside the stated exception, eventually below $`\delta P/32`$. Section 2 proves (2). The Markov bound also allows choices of payments and representatives made to maximize the discarded mass, since [orders (9)](orders.md#4-from-order-to-actual-variation) holds pointwise against the same fixed scores.

## 4. Observing the actual off-winner columns on both lifts

The following simultaneous use of [REPLACE's payment theorem](../sf-erasures/payments.md) at `35df770979da42ef7da28e31433e280bace7e308` needs care. Its generic negative **reference** points need not be vertices. We keep $`q_*`$ a terminal vertex, using a generic point only for $`q_0`$.

At every terminal history $`\tau`$ let $`F_\tau,K_\tau`$ be its target and negative faces. Take a price on the root implementing all its prior exposures and the final generic refinement. In the space orthogonal to $`\mathrm{dir}(F_\tau)`$ there is an open neighborhood of prices exposing these very same faces on all three bodies. Indeed the target and negative directions are contained in $`\mathrm{dir}(F_\tau)`$, and gaps at the finitely many excluded vertices are strict. Choose one price $`w_\tau`$ there avoiding the proper subspaces of prices representable on each lift by a given subset of physical slack differentials, as in REPLACE section 3. This uses the whole orthogonal space containing the span of the penalties. It contains the centered readings $`V-\tau Y`$ of that proof, using controls as rows of the history. Every optimal multiplier support for $`w_\tau`$ therefore recovers those readings on the root. Their constancy on $`K_\tau`$ already follows from the choice of face.

One can additionally ensure that the two lists of multipliers at $`w_\tau`$ include every positive coefficient of the earlier calibrated cumulative prices on their respective lifts. Subtract a sufficiently small positive multiple of the sum of those prices. All are in the same orthogonal space and the remainder stays in the neighborhood. Use any optimal multipliers for the remainder, then add the scaled earlier multipliers. Support values add on each body because the prices have common winners there. This gives optimal multipliers throughout the root and includes the payers in $A$. There is no lower estimate for their new individual weights after this operation.

The rest of REPLACE sections 3–4 uses the recovered readings, the payload projection on terminal directions, and finitely many fixed maps. These hypotheses persist. In particular the [full-cube projection argument](../../reports/2026-12-31-083034-mask-faces.md) at `c926c8e234f3e85a22f31efb1a9298b22f01dcf1` still applies when each terminal is further restricted to one selector. Take REPLACE's jointly generic relative interior points $`q_\sigma\in K_\sigma`$ as possible references and fix their lifted columns over all words once. Fix also one destination vertex in each terminal face with its columns.

Draw independent uniform histories $`\sigma,\tau`$. Use $`q_0=q_\sigma`$ and the destination at $`\tau`$. Conditional on $`\sigma`$, (2) applies to the full draw of $`\tau`$, with a portfolio fixed for that reference. Conversely for each fixed $`\tau`$ use REPLACE (1) at the singleton price $`w_\tau`$. Put $`N=p=t=m`$, $`k=\lfloor16\log_2(b+1)\rfloor+1`$ and $`r_0=N+1-k(k+1)/2`$. For any fixed $`0\lt\gamma\lt1`$, on either physical list a fit of rank at most $`(1-\gamma)Nr_0`$ to the table of actual payments across the reference histories has at least $`\gamma Nr_0/4`$ exceptions on all but a vanishing fraction of those histories. The choices of fit and of one positive word per history may depend on the entire table and price. Fix them before drawing the tested index $`\sigma`$. The zero fit in particular counts actual nonzero payments at the off-winner column, all zero at the destination. The uniform exceptional bound in that proof allows averaging over $`\tau`$.

Thus (2) and both off-winner tests hold with probability tending to one for the **same ordered pair of translations** by a union bound. There is no interchange of a generic point with an extreme point. The raw payment exceptions are measured on the full supporting lists. They need not occur on the subset $A$ and cannot be added to its rank. The common first price and all lifted columns survive. The division into new supporting rows can be completely different under a redesign.

## 5. Checks and remaining limit

The cost of the high-reuse subset in (1) can be much smaller than its payment. Every individual $`P_i`$ is at most $p$. Even charging the whole $P$ at this rate forces only $`tm`$ many rows. The new conclusion locates the hidden changes on these very rows. There is no upper estimate on their common use from the number of physical inequalities.

[Local Lean checks](Activation.lean) at trust zero verify the discard cost, missed payment, suffix averaging, entropy slack and inclusion of previous payers. Their axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. [Exact checks](activation.py) use the same pinned helpers as [portfolio.py](portfolio.py), selecting eight different row groups using later bits. They cover 1,536 held-out cells and 336 unique pivots as well as 2,640 payment discards and 908 triangular minors. The rank, probability and simultaneous geometric transfer are author arguments. No independent verdict or claim of priority. The source and coverage comparisons in [portfolio](portfolio.md) and [orders](orders.md) apply.

```sh
t=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-common
python3 -B "$t/activation.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Activation.lean")
node graph/github_math.cjs "$t/activation.md"
```
