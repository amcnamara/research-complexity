# Changing the support of the hard input distributions

**RANDOM · [saving](../../../../../../OBLIGATIONS.md) · candidate.** The polynomial comparison of $`D_2`$ with $`D_1`$ on total functions remains open. There is a linear bound when the rows of some inexpensive unit-penalty solution admit a low-rank approximation. In the other direction, converting a penalty-two witness by reweighting its input support fails even with access to every redesigned positive test. A new choice of inputs can remove the entire obstruction introduced in this example.

## What the two prices measure

For a nonconstant increasing bit $h$ on $m$ raw bits let $`M=S_0(h)`$ and $`s=S_1(h)`$ be its minimum exact sizes with zero and at most one NOT. Pay once for every binary AND, binary OR and unary NOT including input negations. Inputs, wires, constants and fan-out are free. Allow unrestricted depth, sharing and nonuniform redesign. Each positive test $P$ costs $`s+1+S_0(P)`$ per unit weight. Minimize total price over nonnegative weights, requiring on each winner-loser pair forward weight minus $`\rho`$ times reverse weight at least one. Forward means answers $`(1,0)`$, reverse $`(0,1)`$. This gives $`D_\rho`$.

In [the earlier dual (11)](https://github.com/amcnamara/research-complexity/blob/1d70a8b0726d656fdde2cd303d8e933ce5cfbc5b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/penalty.md#pivotal-restrictions-and-a-dual-obstruction) each pair of marginals gives a unit score $`p-q`$ for each test, where $p$ and $q$ are its two acceptance probabilities. Under independence the penalty-two score is $`p-q-q(1-p)`$. One pair must work for all tests. At penalty two a joint law is allowed. [Equation (4)](product.md#an-independent-pair-suffices-up-to-a-polynomial) shows that independent laws suffice within polynomial factors. This overlaps SYNTH's [simultaneous estimate (2a)](https://github.com/amcnamara/research-complexity/blob/a9706a6a7ae9148864a0b2567e3559b261446993/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-margin-prior/pair.md#removing-the-dependence-between-the-two-inputs).

## A sufficient condition for the full comparison

Take any unit solution of price $D$. Its score $`a(x)=\sum_i w_iP_i(x)`$ separates at some threshold $`\theta`$ with half a unit to spare on either side. Normalize each row of test answers by $`2|a(x)-\theta|`$. Suppose a matrix of rank $r$ approximates these rows with squared error at most $R$ on each row, using the test weights in the squared norm. For $`d=m+1`$, [constrained rounding](https://github.com/amcnamara/research-complexity/blob/31c8def72befbe8d41ca1d55643a317c736f23d1/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse/rank.md) gives

```math
D_2\le M+s+1\le O\left(d(1+\sqrt r+R)
\left(1+\frac{d^2}{s+1}\right)D\right).
```

The hypothesis also suffices when only checked in mean square for each input distribution with its own approximating space. Thus a superpolynomial violation would require large spectral tails for **every** polynomially competitive unit solution along the hard sequence. A [rank-two control](comparisons.md#a-low-rank-law-with-unavoidable-reversals-in-its-own-tests) has exponential support and no weights feasible at penalty two within its original test list. New circuits remove that failure.

For one-NOT draws of mean cost $u$ on three private copies joined by OR, success at least $`2/3+\epsilon`$ at each input gives a unit solution with $`D\le(s+1+u/2)/\epsilon`$. Thus polynomial rank and error suffice for linear dependence on inverse excess at mean price. [Equation (14)](comparisons.md#transfer-to-the-original-three-blocks) uses CHECK's single cofactor and includes the rare exact draw. The law may use arbitrary input-independent randomness and the draws may be nonmonotone.

## How far reweighting can fail

[Add paired tag bits](tags.md) to any base function, retaining the base answer at every valid tag. Use the [published dense matching bound and Fathi's interval split](tags.md#a-sequence-on-which-the-losses-diverge) to choose a sequence with $`M/(s+1)`$ larger than every polynomial in $m$. The new input length is $`O(m)`$, and its two exact sizes differ from the old ones by at most $`O(m)`$ gates.

* On the new **total** target, some independent penalty-two witnesses are within $`1+O(d^{-2})`$ of the best independent value. A unit witness driving every normalized score below $`\mathrm{poly}(m)/M`$ must move at least $`1-o(1)`$ in the **sum** of the two total variation distances. The example survives conditioning on the pivotal region of any one fixed comparable-cost rewrite. It even admits [SYNTH's stronger cost-sensitive scores](comparisons.md#the-same-tag-split-defeats-a-stronger-transfer) on the same tag classes.
* On the **restricted pairs** in (6), the minimum at penalty two is $M$ up to length factors, while the minimum at penalty one is $`\sqrt{(s+1)M}`$ up to length factors. These orders allow all new tests and weights. The square root of rank in the rounding bound is sharp there up to such factors.
* When **new inputs** are allowed, fixing one valid tag on both sides makes the original base distributions available again. In fact [equation (12)](tags.md#what-changes-with-the-freedom-to-choose-new-inputs) preserves the base prices up to $`1+O(d^{-2})`$ on the chosen sequence. Every total increasing completion of the restricted labels has at least the corresponding base prices. Neither a good unit witness for the base nor an unrestricted separation is inferred.

**Decision.** Set aside conversions confined to a supplied witness's projections. A more decisive test is to start with a near-minimum unit solution on the full pivotal region and ask whether cancellation across high-dimensional rows can be removed by changing the tests at controlled price. Any such construction must use the full domain or the source, since a promise on which the same cheap one-NOT source is correct permits (11). The [checks and priority record](checks.md) distinguish published inputs, hand proofs, formal coverage and finite tests. No adjacent-budget separation or class implication is claimed.
