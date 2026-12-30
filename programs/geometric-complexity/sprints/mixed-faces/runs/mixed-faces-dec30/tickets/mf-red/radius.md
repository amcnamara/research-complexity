# Cost and perturbation radius along the paired construction

**RED · [Faces](../../../../../../OBLIGATIONS.md) · Author result.** The [paired upper bound](paired.md) at `8d6aef0cda9519b38b63a5a01118a93526c5f044` and the ordinary four-bound construction can be joined at every integer $`0\le k\le m`$. This gives an exact test of what the savings change in the [PAYMENT experiment, §1](../mf-payment/payment.md) at `66e35d07b68f1c78888c3f4d141f599004286e4b`. Here $k$ counts shared entries per line, unrelated to a block length.

For $`m\ge2`$, $`p\ge1`$, the active projected bodies below have the following costs and largest common perturbation radius,

```math
 \begin{aligned}
 C_k&=4pm^2-2pmk, & C_k&\le\mathrm{xc}(A_k)\le C_k+8pm,\\[0pt]
 \rho_k&=\frac1{m+k}, &
 \rho_{\mathrm{full}}&=\frac1{pm^2}.
 \end{aligned}                                                        \qquad (1)
```

The lower cost holds for every replacement of the lift. The upper cost attains the radius with an affine choice of actual nonnegative multipliers and normalized mixed norm at most one. Adding the inactive piece costs $`O((p+m)^2)`$ and preserves every required face for all choices of fixed sides. The paired endpoint $k=m$ has half the leading active cost and half the active radius of $k=0$. The guard sets the full radius in both cases. These statements concern this family of projected bodies, with no optimality claim over all bodies at a prescribed radius.

## 1. Construction and count

Use the same coordinates, penalty $L$ and readings $`A_{ab}=Z_{ab}-\sum_j M^j_{ab}`$ as in [Paired, §1](paired.md#1-two-pieces-with-independent-choices-of-the-fixed-bank). Write $`A_k`$ for the active body, distinguished from the readings by its single index. Mark entries $(a,b)$ with $`0\le (b-a)\bmod m\lt k`$. Each row and column has exactly $k$ marks.

* On marked entries use (2)–(3) of Paired, with the sums over entries restricted to marks, the opposite-bank sums taken over the marked neighbors of the given line, and $m$ in the caps replaced by $k$. Partition labels into pairs and at most one singleton. When $k=0$ omit this part.
* On the other entries keep private $`z_{jab}`$ with the usual four scaled cell bounds and output their sum over labels. Use the selector weights and selector-bank bounds from Paired on all bits.

Every one-selector word lifts by true products. The proof of boundedness and the total argument in Paired apply on the marks alone. Each private unmarked product is forced at zero loss. This gives the same winning mixtures, including fractional selector weights and opposite fixed sides. The active cost is $2pmk+4pm(m-k)$ plus at most $8pm$ for the bank and line bounds. Conversely in [the mask count (3)](masks.md#1-the-test-and-bounds) at `7a727ed4a36aaa6705ef7c572cacb35fd9669ea1` every entry has zero violation for parity zero, and unmarked entries also for parity one. These give $`C_k`$ inequalities under arbitrary lift replacement with real coefficients, free equations and possibly unbounded fibers. The same lower bound follows on the full body by the free section setting the linearized square to zero.

## 2. A shared affine payment on every feasible point

Require the identity $`L+\sum_{a,b}\theta_{ab}A_{ab}=\sum_i (w_i+\langle v_i,\theta\rangle)F_i`$ on the lift, where $`F_i`$ are actual inequality slacks. Multipliers must be nonnegative throughout $`\|\theta\|_\infty\lt\rho`$. Use $`\rho=1/(m+k)`$ on the active piece.

At each label call the line indexed by a specified bit a row for a fixed left bank and a column for a fixed right bank. Denote its scaled prescribed-side variable by $u$, opposite variable at an entry by $v$, prescribed bit by $q$ and label weight by $`\lambda`$. Its mismatch $d$ is $u$ if $q=0$ and $`\lambda-u`$ otherwise. Thus $L$ sums $d$ once per line. In entry sums index these quantities by label with the line understood.

At each unmarked entry and label pay $`\rho d`$ by the two mismatch cells. The corresponding reading is $z$ when $q=0$ and $-(v-z)$ when $q=1$. Add $`\theta_{ab}`$ or $`-\theta_{ab}`$ respectively to the multiplier of this one mismatch cell. All these multipliers are nonnegative. The unmarked entries use $`(m-k)\rho L`$ at the center.

For a marked entry and group $G$ let $`g_{ab}^G`$ be the slack of the subset lower bound choosing exactly the labels with $q=1$ on that entry. Let $c$ denote the sum of the following cap slacks over all lines. When $q=0$ select the cap $ku$, otherwise select the sum of the marked opposite bits. Subtract the corresponding private line sum in each case. On the entire active lift,

```math
 \begin{aligned}
 A_{ab}&=\sum_G g^G_{ab}-\sum_{j:q_j=1} d_j
        &&\text{on marks},\\[0pt]
 \sum_{G,\,(a,b)\ \mathrm{marked}}g^G_{ab}+c&=kL.
 \end{aligned}                                                        \qquad (2)
```

Indeed the term subtracted in each chosen lower bound is $`u+v-\lambda=v-d`$ at a prescribed one. After summing, the private line sums in $c$ cancel the group outputs by the common total equations even for different orientations. This leaves $kd$ per line of either type.

Pay $`\rho`$ on each selected cap and $`\rho+\theta_{ab}`$ on each selected $g$. Additionally, at each marked entry pay its incident mismatch at every label with multiplier $`\rho-q\theta_{ab}`$, using the selector-bank bounds. By (2) the marked center cost is $`2k\rho L`$ and the slopes recover exactly the marked readings. Repeated slacks have their multipliers added. Together the center pays $L$. The same allocations give a positive fraction of the center throughout any smaller closed box, so all prescribed ties survive.

For the [norm convention](../mf-payment/cells.md#1-experiment-and-conclusions) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`, take deterministic true products at every atom across all tests. At one label each entry contributes one indicator of a two-bit cell with slope a signed coordinate unit, costing $1/2$ in norm. On a marked cell it is the selected group slack, equal to the $11$ or $00$ indicator there. The only further slopes occur on prescribed-one mismatches, each with Euclidean length $`\sqrt{k}`$ and slack norm $`1/\sqrt2`$. Thus each label costs at most $`m^2/2+m\sqrt{k/2}\le m^2`$. No auxiliary table invisible to the output was added.

## 3. Sharpness and inactive points

Any valid payment on the open box forces $`L\ge \rho\sum_{a,b}|A_{ab}|`$ by approaching a signed corner. Choose one label with weight one, fix its left bank to the first unit vector, set $`x_1=1-\epsilon`$ for $`0\lt\epsilon\lt1/2`$, all other left bits zero. Take $`y_b=1/2`$ on the $k$ marked neighbors of row one and one elsewhere. All other labels have zero mass.

On unmarked entries of row one set the product to $`1-\epsilon`$ and on other unmarked entries to zero. On marked entries of row one set $`1/2-\epsilon`$ and initially set the other marks to zero. If $`k\gt0`$, move the missing total $`k\epsilon`$ to a single mark of row two, meaning increase its value by that amount. The subset lower bounds hold throughout. Set the private row sum of row one to $k/2$ and all others to zero. Set the private column sums to $1/2$ on the marked neighbors of row one and zero elsewhere. The latter caps allow this because $`k/2\ge1/2`$ when $`k\gt0`$ and the incident left mass there is at least $`1-\epsilon`$. All totals agree. The private arrays bound totals only, so they need not follow the moved entry.

Now $`L=\epsilon`$ and the absolute errors sum to $`m\epsilon+k\epsilon`$, proving sharpness including $k=0$. On adding the unchanged inactive piece the guard calculation in [PAYMENT, §1](../mf-payment/payment.md#1-radius-and-sharp-mean) applies verbatim. Explicitly at mass $t$ each guard reading $z$ has $`pt\pm z`$ equal to sums of guard slacks, by using the bounds $`0\le Z_{ab},X_{ja},Y_{jb}\le t`$ and writing $t$ as the sum of the two bounds for any one guard coordinate. With $`R=1/(pm^2)`$, multipliers $`(R\pm\theta_{ab})/2`$ on $`pt\pm z`$ pay $`t/m^2+\theta_{ab}z`$. The guard square excess and mismatches use their original bounds. Since $`pm^2\ge m+k`$, this combines with the active payment. The guard can realize $L=1$ with all $`A_{ab}=-p`$ for $`p\ge2`$ by setting all selectors and their bank products to one, selector pairs to $1/(p-1)$ and mixed entries to zero, with prescribed ones. For $p=1$ set selectors and their products to zero and mixed entries to one. These points force the full radius in (1).

## 4. Decision and checks

The cheaper bodies retain exact affine payments for a whole neighborhood. Requiring just such payments, even with this norm bound, cannot restore the four-inequality leading constant. The [half-unit test](masks.md) rules out a change of order by retaining one accurate direction on a positive fraction of masks. For a new attempt at a smaller order, test whether a design with sparse nonlinear preimages on both banks can enforce the total identities at ties while permitting almost maximal violations away from them. The inflated example in §4 of that test already permits the violations but still pays for its original lift. Neither a lower bound for every redesign nor a signed computation or cancellation claim follows.

[Replay](radius.py) checks 207 sharp points for $`2\le m\le19`$ and every $k$, plus 768 corner identities at two opposite orientations and unequal positive weights. For positive $k$ it moves an entry while keeping the private caps fixed. Run `python3 -B programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-red/radius.py`. The interpolation, geometry and multiplier identities are hand arguments. Earlier Lean coverage is listed in Paired and Masks. This comparison uses the published PAYMENT calculations above and the [prior aggregation comparison](paired.md#4-comparison-and-replay). No independent review or priority claim.
