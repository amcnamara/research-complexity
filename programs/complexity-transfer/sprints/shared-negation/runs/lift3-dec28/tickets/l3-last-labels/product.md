# Two adverse laws on the product and an endpoint decision there

Use the [full experiment](charge.md), the [actual installation](comparisons.md#the-laws-and-the-analytic-test) and the three stated lower inputs. Here the large task $Q$ is arbitrary unless restricted explicitly. Use $`h=\Theta(P/\ell)`$ disjoint small tasks $`D_j`$ on $`\lceil C\ell\rceil`$ owners each and the same three large tasks. Choose $C$ sufficiently large in terms of a fixed gate exponent $`a\ge8`$. Set both control filters to defer on the **whole** data and padding cube as before. In particular the original sequential deletions leave every required word used in the lower arguments. Fix a success of $Q$, a failure of $`C_R`$ and a success of $`C_L`$. The large permissions and the compensating prefix of exterior ports have a fixed combined weight. The independent additional prefix may be held fixed. No padding needs to track the small tasks.

Each small task has common success and failure laws for which

```math
                 \mathbb E_{\rm row}T-\mathbb E_{\rm fail}T
                       \le \epsilon=P^{-a-5}                          \qquad (14)
```

for **every** positive test $T$ of price at most $`P^a`$. This is the [single-piece minimax calculation](https://github.com/amcnamara/research-complexity/blob/286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-014629-two-laws.md#hard-laws-on-a-single-piece) at a smaller tolerance. If not, a mixture has every row mean more than $`\epsilon`$ above every failure mean. Threshold $`O(P/\epsilon^2)`$ samples by a positive count. The Bernoulli tail and a union bound over the at most $`2^P`$ inputs fix an exact separator. Its polynomial price, including the quadratic counter, contradicts the [direct price](https://github.com/amcnamara/research-complexity/blob/86682b0a0c758623998ecc4f32f4378a58c4789a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-product/product.md#the-map-and-constants) at sufficiently large fixed $C$. Constants need not vary with the desired saving.

## One law for all positive labels, at the inherited scale

Use the small-task sweep starting from every task at top, replacing them by independent row draws. Let $`X_j`$ be the positive word just after step $j$. Write $`Y_j`$ for the negative at that step with the new row replaced by a failure from (14). Both are below the pre-step word. For an arbitrary trial of [the all-laws test](margin.md#which-errors-count) abbreviate $A=b+f$. Each of the $r+1$ odd cuts of $A$ individually has price at most $`P^a`$ whenever the proposed full price fits. Applying (14) conditional on the past and summing gives

```math
 \begin{aligned}
 \sum_{j=1}^h\mathbb E(f(X_j)-f(Y_j))
 &\le h(r+1)\epsilon+
        \sum_{j=1}^h\mathbb E(b(Y_j)-b(X_j))\\[0pt]
 &\le h(r+1)\epsilon+\mathbb E(b(Y_1)-b(X_h)).                       \qquad (15)
 \end{aligned}
```

The second line uses $`Y_{j+1}\le X_j`$ and increasing even cuts. For $`M\le h`$ take $(x,y)$ uniformly at a step, $`(u,v)=(X_h,Y_1)`$ and $t$ an independent bit of mean $M/h$. Equation (15) cancels the entire second-pair charge, giving $`\mathbb E U_i\le(r_i+1)\epsilon`$. By $`1-\exp(-z)\le z`$ this defeats (10) at once, since its left side is at most $`J h_i(r_i+1)\epsilon/P^2`$, below the repetition charge. The law is fixed before selecting a trial. Any trial too expensive for (14) already fails (10). There is no constraint on raw dependence, the number of malformed earlier hits or movement between weight levels.

For a correct single trial, (15) also gives $`r\ge h-h(r+1)\epsilon`$. In particular $`r\ge h`$ for large $P$ by integrality, splitting off the trivial case $`r\gt h`$ first. This recovers the inherited $`\ell-L-O(1)`$ scale. It does not exclude $`O(P/\ell)`$ with a larger constant.

## A stronger law if hits must reveal absences

Keep one fresh task, now $`D_1`$. Put a coherent logical row in every other small task. There are $`n=\Theta(P)`$ other permission ports in those tasks, since there are linearly many sockets with alternatives and each permission is one genuine raw port. Let $`\mathcal E`$ consist of these ports. They may be enabled arbitrarily. These are data ports of the small tasks, not exterior padding. At every setting a fresh row gives a positive $X$ and a fresh failure gives a negative $Y$. Use one row draw independent of a uniform permutation of $`\mathcal E`$, and let $`X_j`$ now mean the word after its first $j$ ports are on, for $`0\le j\le n`$. Let $`Y_n`$ be the top setting with an independent fresh failure.

For a hit $`f(X_j)=1`$, consider those remaining ports $e$ for which adding just $e$ must increase $b$. Write $`\rho_j`$ for their fraction, setting it to zero on a miss. This includes the following substantive class. At the true rank, an increasing wire on the raw input certifies that $e$ is absent. Require soundness **only at positive hits at that rank**, for this fixed wire and port. If it certifies on $`X_j`$, it must persist upon adding $e$ with the rank unchanged. In fact $2b+f$ cannot decrease, so at unchanged rank this new positive must also be a hit. That contradicts soundness. The same applies to an arbitrary union of such certificates, including a choice of which to exhibit made after seeing the input. A use of a wire whose meaning changes with an uncharged finer label must justify soundness across those labels.

At a uniform random $`j\lt n`$ let $`p=\Pr[f(X_j)=1]`$. Suppose the conditional average of the fraction on hits is at least $`\rho\gt 0`$, vacuously if $p=0$. The next port is uniform over the remaining ports conditional on the current prefix and row. Thus

```math
 n\rho p\le \sum_{j\lt n}\mathbb E\rho_j
 \le \mathbb E(b(X_n)-b(X_0))
 \le \mathbb E(b(Y_n)-b(X_0))+r\epsilon.                               \qquad (16)
```

The final step uses (14) on the even cuts at the top setting. For every $`M\le n\rho`$ use $`(x,y)=(X_j,Y_n)`$, $`(u,v)=(X_0,Y_n)`$ and an independent $t$ of mean $`M/(n\rho)`$. Then $`\mathbb E U_i\le r_i\epsilon/(n\rho)`$ for every such trial by dropping its nonnegative negative-side vote. Again (10) fails for **all these trials simultaneously**, including adaptive choices on the law. More generally set $`\rho=M/n`$ in the law. A trial that passes it must have positive $p$ and expose strictly less than $M/n$ of remaining directions on average conditional on its own hits. Cheap trials with tiny hit probabilities have no automatic exemption.

For a single exact list this argument through the middle of (16) forces $`H+C\ge 1+n\rho`$. The analogous statement for a signed circuit uses the integer $b$ of actual NOT inputs in topological order and its final bit. At a first differing NOT input on increasing words all earlier complements agree, so this integer cannot decrease. Within a tie every gate is increasing between those words. This includes intermediate signed wires serving as absence certificates. Consequently

```math
                   2^k\ge1+n\rho .                                  \qquad (17)
```

Constant mean fraction gives $`\ell-O(1)`$, excluding **any growing saving**. Fraction $`\Omega(1/\sqrt\ell)`$ gives the lower midpoint. Any attempted gain $`\log_2 g-O(1)`$ needs fraction $O(1/g)$. The same statements hold if only the first $`\lfloor n/2\rfloor`$ steps are averaged, with that length replacing $n$ and a failure at the matching terminal prefix in (16). This allows testing the exposure of linearly many ports throughout. The test makes no ordered-window or communication assumption. It applies only to actual informative changes in the decision or to the stated within-rank certificates. An arbitrary circuit may have no need to signal these absences.

## An overlapping family that can pay for its actual exposures

Here is a direct use of selective absence information on the raw decision. Fix $T$ pairs $`(S_j,w_j)`$ of subsets of ports and integer counts between zero and their sizes. They may overlap arbitrarily, with unrelated target values. Count the positive bits

```math
       e_j=[|x_{S_j}|\gt w_j],\qquad b=\min\left(B+1,\sum_j e_j\right)
```

for an integer $B=O(P)$. At a proposed $`d\le B`$ supply the following missing-literal input for each port $i$.

```math
 N_{i,d}=\bigvee_{j:\ i\in S_j}
       \left(\left[\sum_{l\ne j}e_l\ge d\right]\land
       [|x_{S_j\setminus\{i\}}|\ge w_j]\right).                     \qquad (18)
```

At the actual $`b=d\le B`$ the first bracket says that $`e_j=0`$. Thus (18) is one exactly when $i$ is absent and belongs to at least one set meeting its count exactly. The receiving circuit can use these bits individually with arbitrary monotone postprocessing. In particular take both rails of the [ordinary cubic feasibility circuit](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#physical-circuit-cost) for the physical local affine hulls. A coherent row gives feasibility. Common binary tables sum to an odd affine contradiction on those hulls. Substitute (18) for its negative input literals, and set the overflow answer to zero. The substituted output never falsely accepts a negative at its actual count. It accepts every positive with $`b\le B`$ for which some accepting computation uses only supplied negative literals. Indeed missing negative inputs have only been changed from one to zero, and the dual-rail computation is increasing in all inputs. A sufficient computation uses both antecedents of an AND and any one passing antecedent of an OR, sharing allowed.

At each proposed count form this positive answer and use the score gates from [the last-label construction](margin.md#which-errors-count). This gives one score, $B+2$ cells, no internal falls and no supplied identity of a set meeting its target. Prefix and suffix counts for a support of size $s$ cost $`O(s^2)`$ including all its single omissions at one threshold, by trying all splits. For all $T$ excess bits use prefix and suffix counts truncated at $B+1$ and $O(B+1)$ splits per omitted bit and threshold. Thus all comparisons, output gates and copies of the feasibility calculation cost

```math
              O(TP^2+T(B+1)^2+TP(B+1)+(B+1)P^3).
```

For $`T=o(P^6)`$ this fits the literal cap with [fusion](margin.md#exact-compression-and-fusion) at $O(P/g)$ actual budget $B+1$. The same calculation works at any fixed degree $`a\gt 4`$ with $`T=o(P^{a-2})`$. The order of the subsets does not matter. The test is deterministic even if which set supplies each negative input changes across words. Compare [the earlier weighted controller](https://github.com/amcnamara/research-complexity/blob/6cbfe08c3dcf101e28241dd102d534c6184c0579/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dependent-clipping/control.md#select-signed-information-once) and [pooling by actual vetoes](https://github.com/amcnamara/research-complexity/blob/316488dc01033a6cb3dc5b011f2754de21bc34ff/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-weak-guards/computed.md#pool-placements-while-paying-the-actual-vetoes). Here evidence from many equalities can be used together in a **single** successful computation. No individual equality needs to solve the word or even supply all literals in one local equation.

Equation (16) excludes covering the full residual with $B=o(P)$ by insisting on all absent raw literals or even on a constant mean fraction of the remaining $`\mathcal E`$ on hits. It does **not** exclude arranging a sparse accepting computation, or treating the small tasks in another way. This is the first failed premise of a transfer through complete availability of complementary inputs.

## The same product admits a different answer

Take $I$ to consist of all large permissions and the compensating exterior set, and fix their required total $R$ on the product as in [the installation](comparisons.md#the-laws-and-the-analytic-test). More generally choose at most $`O(P/\ell)`$ totals in advance including $R$. Use (18) with one copy of $I$ for each selected total, and $B$ equal to their number. At a true selected total this supplies all missing large permissions. Also require a selected total. This guard at proposed count $d$ uses the OR over selected $`w_j`$ of $`[|x_I|\ge w_j]`$ AND the first bracket of (18). Compute the large direct predicates $`C_R,C_L,Q`$ at the true total by positive simulation with both rails, at $`O(P^3)`$ per count by binary linear feasibility. Only the large permissions are needed by that calculation.

For small permissions use a **different** method, ignoring every requested raw complement there. Put $`W_s`$ equal to their total and $`w=\lfloor c\ell\rfloor`$ at small fixed $`c\gt 0`$. Each small predicate is increasing on $`O(\ell)`$ ports with an ordinary cubic calculation in this local size. Use [the cleared-set shift](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#physical-circuit-cost) to compute all positive cuts of $`W_s+wD_j`$. The number of cleared sets is at most $`P^{1/2}`$ per local cut by the choice of $c$. Append other small ports to the local unary bits and count. At $`s=\lfloor W_s/w\rfloor`$ the threshold $(s+1)w$ gives exactly $`D_j`$. All tasks together cost $`O(P^3)`$ including a separate quadratic counter per task. Use their conjunction. As in [the prior match](https://github.com/amcnamara/research-complexity/blob/94143a0ad0f82e54083bf673324c23503ee436b6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-active-fraction/bypasses.md#what-the-matching-decisions-have-to-do), these cuts can bypass a more expensive recoding entirely.

Include the positive conjunction of all required fixed one ports of this installation, taking all variable permissions and permitted padding free. On the actual scores require this conjunction, a selected total and

```math
                      C_R\lor(C_L\land Q\land\bigwedge_j D_j).
```

Each passing input contains a successful installation, so this rejects **all** $V$ even with arbitrary additional ports. It covers all successful settings on the small tasks and all three large pieces satisfying the display, fixed ones and selected total, including arbitrary masks of $Q$ at the compensating total. Unselected totals may miss positives. Both adverse experiments are covered at their fixed total.

Combine the two ranks by addition at the unary cuts as in (13), applying AND and OR by min and max with the same added even offsets. Equivalently, for each proposed sum OR over its splits the conjunction of the two proposed lower rank thresholds and the answer evaluated at that split. At the true sum exactly one split is possible. This gives a single score of $`O(P/\ell)`$ values and no internal falls. Its positive cost is $`O(P^4)`$, including the split gates and all repetitions, and the fused cost is $`\ell-L+O(1)`$ NOTs within $`P^8`$. Thus even the arbitrary-positive obstruction (15) has the right order on this restriction. Neither obstruction implies a stronger unrestricted lower bound.

[Exposure.lean](Exposure.lean) checks the rank increase, final comparison in (16) and the abstract missing-input implication. [Margin.lean](Margin.lean) checks the telescope in (15) and its cancellation. [exposure.py](exposure.py) checks finite equalities, variable overlap, charges, hit-only certificates and the changed comparison on the product.
