# How much must change on the positive rows that actually pay?

**SYNTH · structural lower bound for [slack](../../../../../../OBLIGATIONS.md) · author proof.** A change of the negative optimizer can add an arbitrary amount to every entry of a price row. The test below discards every such shift. On a hypothetical subcubic sequence, almost the whole normalized payment on [DUAL's successive calibrated losses](../sf-partners/partners.md) must be met by changes of **payload differences within the paying positive rows**. This holds against any fixed reference, on the same full tree. Each charge is capped by the actual payment and assigned to just one substep per physical row. That cap can still be as large as the number of labels. The [unrestricted question](../../../../SPRINT.md) stays open.

## 1. The actual payments

Use the [full prefix setup](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678`. Take the convex hull $`C_n`$ of binary words displayed by singles and distinct unordered pair products in $`D=n(n+1)/2`$ dimensions. Fix any nonempty real polytope $Q$, $`R=Q+C_n`$ and real lifts of costs $`a,b`$ respectively, fixed for every price. Count physical inequalities once, equations free, with arbitrary affine outputs, sharing, unbounded fibers and redesign. Use $`p=t=m=\lfloor n/3\rfloor`$ selectors, controls and payloads. The proof works for all positive sizes fitting in the target. In particular it applies after a common exposure and projection retaining a complete smaller binary target.

Expose the root with one selector and zero spares. Its words $`c(j,x,y)`$ have selector $`e_j`$, controls $`x\in\{0,1\}^t`$ and payload $`y\in\{0,1\}^m`$. Use a superscript $0$ for root faces. For $`q\in Q^0`$ fix a preimage for $q$ and a positive preimage over each $`q+c(j,x,y)`$ whenever used. Write $`s_i(q;j,x,y)`$ for its positive slacks and $`v_\ell(q)`$ for the negative slacks. All prices see the same columns.

Choose a complete tree before sampling a history. At step $h$ impose the selector mask $`\sigma_{\cdot h}`$ by the refinement of [DUAL](../sf-partners/partners.md#one-tree-including-every-change-of-optimizer) at `685f7000f5c69513b38eae2ef209f0b33ed728cd`. Use a minimizing convention. Successively for $`k=1,\ldots,m`$ minimize

```math
 B_{hk}=x_h y_k+\sum_l\sigma_{lh}(u_l-u_lx_h-u_ly_k)
        =(x_h-\sigma_{jh})(y_k-\sigma_{jh})
```

where $u$ is the selector bank and the last equality holds on label $j$. Then minimize the indicator $`(x_h-\sigma_{jh})^2`$, affine in the display, and refine generically preserving exactly the matches. At each exposure take the same price on all three current faces. The positive face is their indicated sum by additivity. Every matching control at this step retains **all** payloads. A mismatch survives through substep $k$ exactly when the first $k$ payload bits equal $`\sigma_{jh}`$.

At each substep fix a cumulative price on the **root** implementing all choices so far. This is possible by successively smaller positive coefficients, using the strict gaps on the finitely many excluded vertices of the three bodies. Divide by the last coefficient. For this substep let $H$ be its target loss, $d$ its negative loss. On the root lifts take nonnegative multipliers $`\lambda,\mu`$ for these positive and negative losses. Ordinary support duality on each lifted root gives, for all translated columns,

```math
 \sum_i\lambda_i s_i(q;j,x,y)=H(j,x,y)+d(q),
 \qquad d(q)=\sum_\ell\mu_\ell v_\ell(q).                           \qquad (1)
```

The lifted optima exist even with unbounded fibers and the constant at the optimum is zero. The coefficients are fixed on the whole root, including earlier departures and nonwinning translations. Each displayed coefficient here and below is for the specified substep.

Use one terminal negative vertex $`q_*`$ per completed history. Fix a control at label $j$ matching earlier bits and opposite at $h$. For the losing payload $`y^-`$ set the first $k-1$ bits to $`\sigma_{jh}`$, bit $k$ to $`1-\sigma_{jh}`$ and the rest arbitrarily. Let $`y^+`$ flip just bit $k$. Earlier target losses vanish, so $`H(j,x,y^-)=1`$ and $`H(j,x,y^+)=0`$. Both columns at $`q_*`$ are in the preceding face and $`d(q_*)=0`$. Let $`J_{hk}`$ be the positive rows first identically tight on the full lifted face at this substep. Every payment

```math
 w_i(j,x)=\lambda_i s_i(q_*;j,x,y^-)
```

is nonnegative, vanishes outside $`J_{hk}`$ and their sum is one. Indeed a positive multiplier forces tightness on the new face and an earlier tight row cannot pay on this losing column. All the $`J_{hk}`$ are disjoint on this path. For each $`i\in J_{hk}`$ the slack at $`y^+`$ is zero. At every control matching through $h$ it is zero for every payload, including controls with suffixes that fail later.

## 2. The charge and the bound

Draw all history bits independently and fairly. For a function $f$ of $`(j,x)`$, write $`O_h f`$ and $`M_h f`$ for sums over the $p$ labels of its mean on the controls matching through $h-1$ and respectively taking the opposite or matching bit at $h$. Average uniformly over **all** control suffixes. Choices of losing payload suffix can differ at every test. Define $`P_i=O_h w_i`$ on $`J_{hk}`$ and zero for rows outside the union. Thus $`0\le P_i\le p`$ and $`\sum_i P_i=ptm`$ pathwise.

For each positive physical row fix $`L_i\ge1`$ reference tables $`B_i(j,x,y)`$ before drawing the history. Their values are arbitrary reals. Choose one table per row after seeing the entire history, terminal point and all payments. Let $`\mathrm{osc}_y`$ be maximum minus minimum over the full payload cube at the indicated $`(j,x)`$. For a row at its unique charged substep set

```math
 \begin{aligned}
 T_i(j,x)&=\min\{1,\lambda_i\mathrm{osc}_y
                      (s_i(q_*;j,x,y)-B_i(j,x,y))\},\\[0pt]
 C_i&=\min\{P_i,\ O_h T_i+48M_h T_i\}.
 \end{aligned}                                                       \qquad (2)
```

Set $`C_i=0`$ otherwise. The changes may have either sign before taking the range. The cap discards every charge on a nonpaying row, even a row with unbounded changes.

**Claim.** Uniformly in these choices,

```math
 \boxed{\displaystyle
 ptm\le \mathbb E\sum_i C_i+32\sum_{i=1}^b(1+\ln(5L_i))
      \le \mathbb E\sum_i C_i+96\sum_{i=1}^b(1+\log_2 L_i).}           \qquad (3)
```

The same estimate permits rescaling the selected reference by any nonnegative number per row after the draw. One may add arbitrary functions of $`(j,x)`$ to its entries without effect. In particular for $`b=o(ptm)`$ and a single fixed reference, the expected sum of the **uncovered** payments $`P_i-C_i`$ is $`o(ptm)`$. Markov's inequality gives a vanishing uncovered fraction with probability tending to one. The exceptional histories can depend on the fixed reference list.

**Why the change is physical.** Take $`B_i=s_i(q_0;\cdot)`$ at any common reference translation $`q_0\in Q^0`$, with no rescaling. For each substep the row changes $`\Delta_i=s_i(q_*;\cdot)-s_i(q_0;\cdot)`$ satisfy, on the **entire root**,

```math
 \sum_{i=1}^b \lambda_i\Delta_i(j,x,y)
      =-\sum_{\ell=1}^a\mu_\ell v_\ell(q_0),\qquad
 \sum_{i=1}^b \lambda_i
       \big(\Delta_i(j,x,y)-\Delta_i(j,x,y')\big)=0 .                 \qquad (4)
```

The second identity holds at every pair of payloads, with multiplicities unchanged. The right side in the first equality can be arbitrarily large in magnitude without contributing to the second test. The mixed changes already give zero under the affine output's linear part, since both positive columns change by the same translation. Cancellations in (4) can involve earlier tight rows. Only the new payers are charged in (2). For common summands presented separately with their preimages held constant across payloads, their individual changes vanish from (2). This addresses the [large numerical gaps](calibrated.md) at `74a5b3913114bea09d8010bd6587f53b22536986`. Arbitrary new presentations must pass (3) afresh.

## 3. A uniform test of one ordering

Fix any score $`g(j,x)`$. For its upper sets $A$ take whole levels, allowing ties, the empty set and the full set. Let

```math
 Z(g)=\max_{h,A}\{O_h{\bf1}_A-48M_h{\bf1}_A\}.
```

This controls the same contrast for **every** nondecreasing transformation of $g$ into $`[0,1]`$, even one chosen after the history. Indeed decompose its values into increments times upper-set indicators. These increments are nonnegative and sum to at most one.

For each fixed $A$ put $`N_A=\sum_j{\bf1}_A(j,\sigma_j)`$, its count on the terminal control words. Let $`a_A=\mathbb E N_A`$ and $`H_l(A)=\mathbb E[N_A\mid\text{prefix through }l]`$. Then

```math
 M_h{\bf1}_A=H_h(A),\qquad
 O_h{\bf1}_A=2 H_{h-1}(A)-H_h(A).                                    \qquad (5)
```

By independence across labels, $`\mathbb E e^{N_A}\le e^{2a_A}`$ and $`\mathbb E e^{-N_A}\le e^{-a_A/2}`$. Multiply the Bernoulli moments and use $`2\lt e\lt3`$. For either sign, $`\exp(\pm H_l(A))`$ is bounded by the conditional mean of $`\exp(\pm N_A)`$ by convexity. The probability that this conditional mean ever reaches $`z\gt0`$ is at most its unconditional mean divided by $z$. Sum the mass times $z$ over the disjoint prefix cylinders of first crossing. Thus

```math
 \Pr(\max_l H_l(A)\ge v)\le e^{2a_A-v},\qquad
 \Pr(\min_l H_l(A)\le v)\le e^{v-a_A/2}.                              \qquad (6)
```

Take $`u\gt0`$ and $`s=u/8`$. Among all cuts of mass $`a_A\le s`$ take the largest by inclusion. For any of these cuts to give contrast at least $u$ this largest cut must reach conditional count at least $`4s`$, by (5). Its probability is at most $`e^{-2s}`$.

For each integer $`j\ge1`$ consider cuts with $`js\le a_A\le(j+1)s`$. Skip empty classes. The largest cut has mass at most $`2js`$, so it reaches count $`6js`$ with probability at most $`e^{-2js}`$. The smallest cut has mass at least $`js`$, so it falls to count $`js/4`$ with probability at most $`e^{-js/4}`$. Outside these two events the opposite count for every cut in this class is at most $`12js`$ and the matching count at least $`js/4`$. No positive contrast is possible. These envelopes use the ordering of the whole sets and therefore include all ties.

For $`u\ge32`$, summing these bounds gives $`e^{-2s}+2\sum_{j\ge1} e^{-js/4}\le5 e^{-u/32}`$. At smaller $u$ the same bound is trivial. Hence

```math
 \Pr(Z(g)\ge u)\le5 e^{-u/32},\qquad
 \mathbb E\max_{\ell\le L} Z(g_\ell)\le32(1+\ln(5L)) .                \qquad (7)
```

For the second inequality integrate the union bound truncated at one. No factor depending on the number of steps, number of levels, or number of suffix words enters (7).

## 4. From order to actual variation

For any $i$ in its unique $`J_{hk}`$ take $`g_i=\mathrm{osc}_y B_i`$ and $`f_i=\min(1,\lambda_i g_i)`$. This is a monotone transformation even if the normalization is enormous or zero. On opposite controls we have

```math
 w_i\le \min(1,\lambda_i\mathrm{osc}_y s_i(q_*;\cdot))
       \le f_i+T_i .                                                 \qquad (8)
```

For the first bound use $`y^-,y^+`$ and the cap one. For the second use subadditivity of range and of clipping nonnegative numbers at one. On matching controls $`f_i=T_i`$ because the new slack is zero at every payload. Consequently

```math
 P_i\le O_h f_i+O_h T_i
     \le Z(g_i)+48 M_h T_i+O_h T_i,\qquad P_i-C_i\le Z(g_i).          \qquad (9)
```

The second conclusion uses $`Z(g_i)\ge0`$. With a free rescaling use the original score and include the scale in the monotone transformation. Now take the maximum over the row's fixed list in (7) and sum over physical rows. This proves (3), including mutually dependent choices at all the substeps. The same proof allows any nondecreasing transformation $`f_i`$ into $`[0,1]`$ with respective errors $`(w_i-f_i)_+`$ on opposite controls and $`f_i`$ on matching ones in place of the two occurrences of $`T_i`$ in (2).

The uniform suffix average matters. A single exceptional losing control for every label need not carry appreciable mass. On these faces **every** opposite control presents one unit of loss at every substep, on that substep's own payload witness. Using one fixed marked word per label instead would invalidate (5).

### What happens when the ordering itself is chosen adaptively?

Let $`A_i`$ be the event $`P_i\gt0`$, $`\alpha_i=\Pr(A_i)`$. On that event allow any finite-valued choice $`G_i`$ of a score ordering from the history. Only its weak order matters. Conditional on $`A_i,G_i=g`$ of joint probability $`z\gt0`$, the tail for the chosen order is at most $`\min(1,5 e^{-u/32}/z)`$ by (7). Integration gives conditional mean at most $`32(1+\ln(5/z))`$. Thus if each selected ordering admits a monotone prediction with zero error in (9),

```math
 \begin{aligned}
 ptm&\le32\sum_{i:\alpha_i\gt0}
       \alpha_i\big(1+\ln 5+\ln(1/\alpha_i)+
                          (\ln 2)\,\mathcal H(G_i\mid A_i)\big)\\[0pt]
    &\le96b+32(\ln 2)\sum_{i:\alpha_i\gt0}\alpha_i\,\mathcal H(G_i\mid A_i).
 \end{aligned}                                                        \qquad (10)
```

Here $`\mathcal H`$ is entropy in bits under the law conditioned on the event, and $`1+\ln5+1/e\lt3`$. For errors add the expected capped charge as in (3). No hypothesis limits the information used for thresholds, scale or the time of activation.

In particular fix one preimage table per negative vertex. For the **actual** translation at the terminal vertex, take just the binary score

```math
       G_i(q_*)(j,x)={\bf1}\{\mathrm{osc}_y s_i(q_*;j,x,y)\gt0\}.
```

With identity calibration it dominates every payment and vanishes on matches. This uses the zero-error variant of (9). On every hypothetical cheap sequence the **sum** of the activation-weighted entropies of these binary patterns is therefore $`\Omega(ptm)`$. This is a statement about the distribution of physical responses. Their joint entropy can never support that inference to physical cost by itself. In fact extend the scores to all rows on every draw, even when unused. Together they are a function of the single vertex, so their joint entropy is at most $a$ bits. Each vertex has a distinct set of tight rows on its full preimage, by the face argument in [SHARE §1](../sf-load/selection.md) at `4af13978dd7c5cc9b649a908d6d3cabbdbcc7805`. The root and subsequent faces retain original vertices. After projection, choose an original vertex over every projected vertex.

This identifies the difficulty with a shared mask. Even when the columns and coefficients are fixed, charging the information in one vertex separately for every row that uses it can exceed the cost of its entire lift. A bound on joint entropy alone cannot replace the sum in (10). This conclusion concerns actual positive slack functions and holds for **every** choice of their fixed representatives. It does not presume the existence of a cheap sequence.

### A reference at each parent

One can require the mixed changes to be directions of the **current parent**. At each prefix through $h-1$ choose the entire reference table before seeing the next bits, for instance at a vertex of the current negative face. In (2) use its restriction to the parent controls, with a single reference per row there. The paid slope now compares points inside the same parent, hence the changes vanish on all rows already tight there. For each time, conditional on the past, the score can be extended arbitrarily outside the parent. Use the proof of (7) on the remaining independent words with the revealed prefixes built into each label. In particular the probability bound at this first remaining time holds unconditionally. Union over $t$ times per row costs

```math
                 ptm\le\mathbb E\sum_i C_i+32 b(1+\ln(5t)).            \qquad (11)
```

This union is over times, regardless of the number of parents. Thus even these later choices must incur near-total capped changes if $`b\log(2t)=o(ptm)`$. The mixed identity (4) on this parent can use the same cumulative price restricted to it. This does **not** grant a free new reference at substep $k$ after the current mask has been revealed. That would include the sibling information the estimate charges.

## 5. Relation to other evidence and checks

The [reviewed residual theorem](../sf-check-04/review.md) at `7e63df615b89560225d4c06254c3960198178753` concerns ranks after enforcing double endpoint zeros. The [new reference estimate](../sf-residual/reference.md) at `647679395e3a06f53597b9b57ec2cfb7db8360ec` concerns ordinary rank with no zeros assumed. Neither supplies a bound on the **magnitudes on paid rows** in (2). [NORMALIZE §4](../sf-exchange/exchange.md) at `8fcb9e6eb12f1945536f3ef691aa597b08c5f916` and [SHARE §1](../sf-load/groups.md) at `4af13978dd7c5cc9b649a908d6d3cabbdbcc7805` control cancellation on target zeros. The mixed changes here cancel exactly at each price over the whole root. Equations (2)–(3) require variation even after eliminating every individual row's constant shift across payloads. In contrast to the [facet test](../sf-partners/profiles.md) at `8b3eff507706f62a8f65dbd5a57768b8848daf64`, this argument fixes reference columns for all prices and compares **all** control suffixes on a common path.

**Prior work.** [The earlier weak-order argument, (21)](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/common-certificates/weak.md) at `f0542890059f7167a35f5e8ed9f0a2192ce4b6e3` and [its review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-weak-orders/review.md) at `3ab3b303788e29da3271f0954b3e84a2695383e5` use nested upper sets and weighted entropy for a different finite experiment. Here (5)–(7) simultaneously test every time and every upper set by conditional expectation on the same terminal words. The first-crossing inequality is classical, see [Howard, Ramdas, McAuliffe and Sekhon, section 2.3, Lemma 1](https://arxiv.org/pdf/1808.03204v3#page=15) on Ville's inequality and the [journal record](https://doi.org/10.1214/18-PS321). The finite argument is included above. I searched the program, historical and paper indexes for adaptive thresholds, prefix ranks, slack and maximal inequalities, including semantic results, and checked the offline academic graph for the preprint and DOI in both directions. The local history was flagged stale. Coverage includes S2AG CS v2 of 10 November 2026, arXiv 316 through 29 December and July 2026 Crossref matches. No S2AG key resolved for this seed, and the two mined references and missing reverse links give incomplete coverage. I did not reconcile the journal text line by line. Priority remains open.

[Lean](Orders.lean) at trust zero checks eight local facts, including the disjoint-cylinder sum, scale comparison, monotone mixtures, mixed cancellation, clipping and the capped bill. Only `propext`, `Classical.choice` and `Quot.sound` occur in the axiom reports. [Exact replay](orders.py) checks 839,808 monotone comparisons including ties, 131,072 first-crossing tests on terminal hit sets, 19,773 clipped changes and 6,144 mixed price differences. The general prefix probability argument, entropy, geometric application and asymptotic conclusions are hand proofs without an independent verdict.

```sh
t=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-common
python3 -B "$t/orders.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Orders.lean")
node graph/github_math.cjs "$t/orders.md"
```
