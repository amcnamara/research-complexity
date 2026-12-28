# How much imperfect sharing preserves the saving?

This is a robustness check after the [frozen comparison](prediction.md). Keep the exact marginal crossover $`\epsilon=\eta^{1/10}/2`$, all read and report rules, known pairs, and independence across pairs and from all coins and paid read noise. At each fixed slack allow any joint law for the two flips, identical for every pair and every even $n$. The entire joint law is specified by the chance $`\delta`$ of different flips.

```math
\delta=\Pr(E_1\ne E_2),\qquad 0\le\delta\le2\epsilon,
\qquad
\begin{array}{c|cc}
  &E_2=0&E_2=1\\[0pt]
\hline
E_1=0&1-\epsilon-\delta/2&\delta/2\\[0pt]
E_1=1&\delta/2&\epsilon-\delta/2
\end{array}
\qquad (23)
```

Define $`w=\min(y,\log_3(1/\delta)/L)`$, taking $`w=y`$ at zero disagreement. Then $`1/10\le w\le y`$. With the [same score function](scale.md#two-score-levels), uniformly over these laws,

```math
\lim_{n\to\infty}\frac{T}{m}=\frac{a(w)}2 L+O(\log L)
\qquad(\eta\downarrow0). \qquad (24)
```

## Sufficiency

Use the XOR of the hints as the single observation on the pair. Its crossover is now $`\delta\le\eta^w`$. In [the construction](construction.md) use units of size two, $`x=3/2-w`$ and $`a=a(w)`$. Monotonicity in (3) and the brackets (4) give $`F(a,w)\ge1`$, $`x\gt1.35`$ and $`8.19\lt a\lt8.35`$ throughout the interval. The Chernoff estimates are uniform. The whole-unit request rate stays $`o(1/L)`$, since $`\delta\le\eta^{1/10}`$. In (10) use $`e=\delta`$. This proves the upper bound including both floors and the maximum path cap.

## Necessity even if the two hints are used separately

When $`w=y`$, grant both true top parities early and simulate the joint flips. The [perfect lower bound](converse.md) applies.

When $`w\lt y`$ use (15)–(18) for this $a$ and $x$. They depend only on independent first **paid** noise magnitudes and the list entropy. No part of that calculation uses independence of the two hints. The uniform ladder has the two separated groups on a set of probability at least of order $`L^{-6}`$. As in the independent case, there is no need to reserve an outside crossing.

Call this ladder the target and the other one its companion. Give the test estimator the companion's true top parity in addition to the previous revelations. This is a revelation to the estimator after the actual list choice, never to the selector. Discard records where the companion hint was incorrect. Their **unconditional** probability for the uniform target is $`\epsilon=o(L^{-6})`$. Thus the surviving set still has probability of order at least $`L^{-6}`$. This subtraction remains valid even if the list used both hints.

Conditional on the companion parity and its correct hint, before using the target hint, the effective target channel has crossover

```math
e'=\Pr(E_1=1\mid E_2=0)=\frac{\delta}{2(1-\epsilon)}
\ge\frac{\eta^w}{2}. \qquad (25)
```

Here $`\delta=\eta^w`$, and $`e'\le1/2`$ for sufficiently large $L$. To check the conditioning, fix the paid first record, tapes, rungs, anchors, companion truth parity and both hints. Conditional on the companion parity, its paid data have no dependence on the target truths. The joint likelihood of these two hints at any candidate target parity is $`1-\epsilon`$ times the likelihood of the target hint at crossover $`e'`$. The first factor cancels in normalization. Removing the second factor gives precisely the product law on the target in [equation (14)](converse.md#conditional-risk-with-the-actual-second-list). Keep the original second list fixed. Neither averaging over possible lists nor treating $`e'`$ as the posterior flip probability after seeing the target hint would give this calculation.

Use (25) in (19). The group estimate (20) and contradiction (21) are uniform since the same bounds on $a$ and $x$ apply. This proves (24).

## A distinction at fixed marginals

For a concrete comparison choose the same flip with probability $`\mu`$ and otherwise sample two independent flips, keeping this choice hidden. This is the classical bit-flip specialization of the conditional error law following [equation (9) in Macchiavello and Palma, v1](https://arxiv.org/pdf/quant-ph/0107052v1#page=2), applied independently to disjoint pairs. The pricing statement is our deduction. Here

```math
\delta=2(1-\mu)\epsilon(1-\epsilon).
```

* Every fixed $`0\le\mu\lt1`$ gives the independent leading coefficient. There can still be a lower-order difference.
* For $`1-\mu=\eta^\gamma`$ with fixed $`\gamma\ge0`$ the coefficient is $`a(\min(y,1/10+\gamma))/2`$. The drop is strict for every positive $`\gamma`$, with full saving at $`\gamma\ge y-1/10\simeq0.049549613`$.
* The assigned law has $`\mu=1`$ and $`\delta=0`$. Its cost already follows from (2)–(5). The interpolation was derived afterward and carries no separate prediction credit.

## Conditional probability check

Run `python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/coupling.py`. The [program](coupling.py) uses two target groups of one sign each, one outside sign and one companion parity. After one paid vote on each sign, consider all sixteen first product laws, both values of each hint, $`\epsilon=1/4,1/16`$ and $`\delta=0,\epsilon,2\epsilon(1-\epsilon),2\epsilon`$. The second list takes one more vote on a group chosen by the XOR of both hints and the first vote on the first group. Enumerate the actual joint mass and the decision error when the revealed companion parity agrees with its hint, the outside truth supplied and the exact late parity observed. The normalization and total risk agree exactly with the product calculation at (25) on all $512$ records. The smaller mass agrees separately in each of $4096$ cells indexed within a record by the outside sign, exact target parity and fresh reply. The check is finite. The asymptotic comparison is a hand proof.
