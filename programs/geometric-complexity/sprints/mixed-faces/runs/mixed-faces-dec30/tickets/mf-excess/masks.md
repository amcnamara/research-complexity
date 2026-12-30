# Near-minimal use of one family of mask inequalities suffices for subcubic excess

**PAYMENT · [Slack](../../../../../../OBLIGATIONS.md) · Author theorem.** Let $`p=m`$, $`d=m^2`$, $`k\mid m`$. Every count below concerns the fixed [guarded body and actual affine payments](../mf-payment/cells.md#1-experiment-and-conclusions) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`. The conclusion holds already for $`\gamma=1`$.

On the active face $`M_k`$, for each mixed position $`(a,b)`$ and mask $`\nu\in\{0,1\}^p`$ take the visible row

```math
 P_{ab,\nu}=Z_{ab}+\sum_{j:\nu_j=1}(s_j-X_{ja}-Y_{jb}).
```

It sums the $11$ cells on labels with mask zero and $00$ cells on the others. Only this parity enters the hypothesis.

## 1. The comparison

Take any $`b_*`$-inequality lift of $`K_k`$ or $`M_k`$. In the first case restrict by $`H=0`$. Choose one preimage per active vertex. Suppose that **on all these columns** one common list of $n$ of the lifted inequality slacks suffices to express all $`P_{ab,\nu}`$ by nonnegative combinations. The coefficients may vary freely by position and mask. No bound on the norms, number of rows per position, number of labels per row or arrangement of the other $`b_*-n`$ inequalities is needed. The list always exists with $`n\le b_*`$ by LP duality.

Then $`n\ge2pd`$. If $`n\le(2+\epsilon)pd`$,

```math
 c_1(K_k)\le b_*+O\big((\epsilon^{1/4}+m^{-1/2})pd+d\big).                \qquad (1)
```

Thus it suffices to find **one** ordinary minimum, or even a lift within $`o(pd)`$ of the minimum, certifying this family with $`2pd+o(pd)`$ shared inequalities. Conversely an excess of order $pd$ along any sequence would force a constant-factor gap in this ordinary count for every sufficiently close lift, section and choice of certificates there. The premise concerns a sublist of an ordinary extension, which may be supercubic. Computing the nonnegative rank of the mask matrix in isolation gives only $`2pd`$ since the separate two-cell rows attain that number. This leaves the joint minimum question open.

Unlike the [all-masks norm test](exchange.md#3-an-upper-test-for-any-given-minimum) at `e2c927a31959d4b717d06ee3bd118a69e2f1e19b`, (1) allows an exceptional set of heavily fragmented slacks used even on a worst-case choice of masks. The proof changes only a small number of label prescriptions for the purpose of selecting certificates, pays those labels separately on atoms, and handles the change on fractional vertices at quadratic cost.

## 2. Most of the chosen rows have controlled norm

Write $`W=2^p`$, $`N=4^m`$ and $`D_0=WN/8`$. Denote the list of $n$ slacks by $`U_i`$ and the coefficients by $`c_{ab,\nu,i}`$. Use the one-selector atom columns for this count. Each positive coefficient forces the whole positive atom support of its slack into the ones of that row. If the support is nonempty normalize its maximum value there to one by inverse rescaling, so each coefficient is at most one. Zero-on-atoms rows or unused rows have zero contribution to the count.

For one contributing slot, let $t$ be the number of labels with nonempty atom support. Let $u,v$ count the distinct left and right positions across rows using the slot. At a represented label the support fixes all $`u+v`$ bits, since every corresponding cell reading must be one there. Each pair of positions permits at most $`W/2^t`$ masks using the slot since all $t$ bits of the mask are forced. Thus the sum of its contributions over mask rows and atoms is at most

```math
 uv\,\frac W{2^t}\,t\,\frac N{2^{u+v}}\le D_0.                           \qquad (2)
```

This is the [projected rectangle argument](../mf-payment/cells.md#2-exact-rectangle-count-after-projection), counting values. Total demand is $`2pd D_0`$.

Let $`\delta=\max(\epsilon^{1/4},m^{-1/2})`$. Assume $`\delta\le1/32`$, using [the unconditional upper bound](exchange.md#3-an-upper-test-for-any-given-minimum) otherwise. Call a slot good if its contribution is at least $`(1-\delta)D_0`$. There are at most $`\epsilon pd/\delta\le\delta^3 pd`$ exceptions. A good slot has $`t,u,v\in\{1,2\}`$ since any larger integer drops one of the three factors $`2a/2^a`$ to at most $`3/4`$.

At any represented label a good slot contributes at most $`D_0/t`$ and hence at least $`(1/t-\delta)D_0`$ since all other labels have that same upper bound. Demand per label is $`2dD_0`$. Thus **at most $`5d`$ good slots touch any given label**. Moreover writing $`\mu_{ij}`$ for the mean of $`U_i`$ at that label, its actual contribution there is at most $`uv(W/2^t)N\mu_{ij}`$. Comparing with the lower estimate gives

```math
 \mu_{ij}\ge(1-t\delta)2^{-u-v}\ge (1-2\delta)/16,\qquad
 \|U_i(j,\cdot,\cdot)\|_2 \le \frac{4}{\sqrt{1-2\delta}}\,\mu_{ij}.        \qquad (3)
```

The norm bound uses $`0\le U_i\le1`$ on atoms and holds trivially at unrepresented labels. Therefore in **any** selected mask certificate the sum of norm charges from good slots at each label is at most $`1/\sqrt{1-2\delta}`$, since the mask row has mean $`1/4`$ there.

## 3. Suppressing exceptional contributions uniformly over tests

Independently mark each label with probability $\delta$ and there choose one fair bit, fixed across all positions. Consider only masks agreeing at those labels. For each exceptional slot with nonzero contribution and each pair using it, call the pair possible for the slot if some mask using it still agrees. The probability is at most $`(1-\delta/2)^t`$ because the slot forces one value at each represented label.

For each label $j$ let $`B_j`$ sum $`\|U_i(j,\cdot,\cdot)\|_2`$ once per possible pair of every such exceptional slot. The bound on each coefficient makes this an envelope on the exceptional norm charge for **any simultaneous choice** of the remaining mask bits at all positions. This is important because the actual test can be chosen after the lift. By linearity of expectation,

```math
 \mathbb E\sum_j B_j
 \le\sum_{i\ \mathrm{exceptional,\ contributing}}tuv\,2^{-(u+v)/2}(1-\delta/2)^t
 \le 4\delta^2pd .                                                       \qquad (4)
```

Indeed $`u2^{-u/2},v2^{-v/2}\le2`$ and $`t\exp(-\delta t/2)\le2/(\mathrm e\delta)\le1/\delta`$. Add to the marked set all labels with $`B_j\gt\delta d`$, fixing their bit arbitrarily. This can only reduce possibilities. There exists a fixed resulting set $J$ with $`|J|\le5\delta p`$ by (4) and the expected initial count. From now on there is no randomness. Each unmarked label has exceptional charge at most $`\delta d`$.

## 4. Use the old inequalities on almost all labels

Keep the original vertex slack rows and their ordinary factorization of the active facets. Choose a reserve of $`h=\lceil10\delta d\rceil`$ positions, any such positions. Use the following new nonnegative rows on active vertices.

* To read the masks outside the reserve, use copies of the listed slacks set to zero on the atoms of $J$ only. Leave **every non-atom column unchanged**. Only altered rows need new inequalities. There are at most $`5d|J|+\delta^3pd`$ of these by Section 2.
* Outside the reserve add the two diagonal cell indicators on the atoms of each label in $J$, zero elsewhere. In the reserve use the two genuine cells per label, obtained from one choice of tables per vertex. This costs at most $`2d|J|+2ph`$.
* Add all bit mismatch literals at cost $`4pm`$.

Fix a test, and at each position let $\nu$ be its true mask of prescribed bits. Read a row $`P'_{ab}`$ as follows. In the reserve use the true mask in the new genuine cells. Outside, use the old certificate on the possibly altered rows at the mask $`\nu'`$ obtained by replacing the bits on $J$ by the fixed bits. Add the true selected diagonal indicators on the atoms of $J$. Thus $`P'_{ab}=P_{ab,\nu}`$ on all atoms. On every other vertex outside the reserve it equals $`P_{ab,\nu'}`$.

For each label write $`D_j`$ for the mismatch literal of the prescribed bit at this position. Let $`O_{ab}`$ sum the other mismatch cell per label at the **true** test, so $`P_{ab,\nu}+O_{ab}=\sum_j D_j`$. This visible opposite-parity mask is tight and nonnegative, hence expressed by the full original list via LP duality. Its representation needs no norm bound because its multiplier is constant. The provisional slopes and center on vertices are

```math
 \begin{aligned}
 A'_{ab}&=P'_{ab}-\sum_{j:\nu_j=1} D_j,\\[0pt]
 L'&=L/2+\frac{1}{2m}\sum_{a,b}(P'_{ab}+O_{ab}).
 \end{aligned}                                                          \qquad (5)
```

In the center pay the first half by literal rows. Every provisional slope has positive intercept. This is the [paired payment identity](../mf-red/radius.md#2-a-shared-affine-payment-on-every-feasible-point) at `a43f110fe3779b652994747a04c86a705a589c6f` with only its diagonal masks changed.

For every label the total norm in units of $d$ is at most, writing $`\rho=h/d`$,

```math
 \frac{1-\rho}{\sqrt{1-2\delta}}+\delta+\rho/2+\frac{1}{\sqrt{2m}}\le1 .
                                                                        \qquad (6)
```

Indeed (3)–(4) control the unmarked labels, and marked labels use indicators of norm $`1/2`$ per position. Literal charges cost at most $`m\sqrt{m/2}`$ by grouping identical literals. Use $`1/\sqrt{1-2\delta}\le1+2\delta`$, $`1/\sqrt{2m}\le\delta`$ and $`\rho\ge10\delta`$. All estimates allow grouping contributions by the triangle inequality.

## 5. Correct both identities on fractional vertices

The rows $`P'_{ab}-P_{ab,\nu}`$ are zero on atoms. On the other columns they are zero or sums of $`(\nu'_j-\nu_j)(s_j-X_{ja}-Y_{jb})`$ for $`j\in J`$. Therefore **over all tests together**, both $`L'-L`$ and all $`A'_{ab}-A_{ab}`$ lie in a space of dimension at most $`|J|(2m+1)`$. Take the label mass and selector-bank readings for these labels restricted to non-atoms, extended by zero to atoms.

For detail on the center, let $`e_l`$ be a basis of this error space. Use [the common positive row and (3) of the cap repair](caps.md#2-proof-by-extension-of-vertex-slacks) at `44161ca3316874fa38517fa717ad3a02eb9cbac7`. This gives $`L=R^T+\lambda/2`$ with $`R^T`$ a nonnegative combination of $`4pm+2p`$ new rows and $\lambda$ positive exactly on non-atoms. Add $\lambda$ and $`\lambda\pm\alpha e_l`$ as rows, nonnegative for a sufficiently small common $`\alpha\gt0`$. They all have zero norm on the atoms. Pay the exact loss by

```math
 L=\beta L'+(1-\beta)R^T+
 \left((1-\beta)\lambda/2+\beta(L-L')\right).
```

For sufficiently small $`0\lt\beta\lt1`$ the last parenthesis has a representation strictly positive on all the added error rows. Indeed, if $`L-L'=\sum_l c_l e_l`$, distribute weight $`\beta |c_l|/\alpha`$ to the corresponding signs and distribute the remaining positive weight on $\lambda$ and equally within each opposite pair. There are finitely many tests. This retains positive center on all provisional slopes and permits the corrections $`A-A'`$ with no further norm. The construction also works with zero error space.

Apply the affine-hull argument of [Exchange, Section 1](exchange.md#1-an-exact-subtraction-at-the-ordinary-minimum) on all vertex columns. This enforces the identities throughout the new lift and gives a common positive open box. The count beyond $`b_*`$ is at most

```math
 7d|J|+\delta^3pd+2ph+8pm+2p+1+2|J|(2m+1)
```

on the active body. Scaling and adding the guard costs $`O((p+m)^2)`$ more and does not change the atom norms. This proves (1).

## 6. What is and is not needed from the original lift

All original slopes, preimages and even the attainable radius of the original description may change. In particular no assertion that a common maximal radius survives is used. Only the coefficients of the chosen diagonal masks are required to use a small sublist. A concentrated set of labels with many tiny slacks can violate a worst-case norm bound on the original sections. The proof pays explicitly for removing those labels and also suppresses exceptional slacks shared by many labels. Just ignoring rare masks in an expectation would leave an adversarial test uncovered.

A fragmenting presentation can fail the count. For the original block tables the contribution of a table row on atoms is supported on a fraction $`4^{-k}`$ at one label. Every such row contributes at most $`k^2(W/2)N4^{-k}`$ to the demand in (2), forcing at least $`pd4^k/(2k^2)`$ rows just for this parity. The argument uses the fixed pattern supports there. No conclusion about a minimum extension follows from this example.

**Verification.** [Masks.lean](Masks.lean) checks the exception count, one-label mean and norm inequalities, the reserve threshold and cost, the marked-label arithmetic and the final center identity given their displayed hypotheses. Lean 4.19 at trust zero reported `propext`, `Classical.choice` and `Quot.sound`. [masks.py](masks.py) checks 5,184 capacity cases, 55,986 assignments of random marks and forced bits, and 98,304 readings on atoms and frustrated cycles. The four-bit cycles all have half means so the correction vanishes there. The added fixed third bits produce 288 nonzero changes among another 1,152 readings, with the center and slopes corrected exactly. The capacity hypotheses, expectation, affine extension and asymptotic argument are hand proofs. The main mask and payment comparisons and the search limits are recorded in the handback. No independent verdict.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-excess
python3 -B "$d"/masks.py
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Masks.lean")
node graph/github_math.cjs "$d"/masks.md
```
