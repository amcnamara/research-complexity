# The unrestricted question as a comparison of two minima

Use [the model of the mean bound](rounding.md), $`s=S_1(h)`$ and $`M=S_0(h)`$. We allow **all** positive circuits on the original $m$ raw bits. For nonconstant $h$, let $Y$ be its winners and $Z$ its losers. Constants are free. Put $`L(h)=\inf (s+u+1)/\epsilon`$ over all eligible one-NOT laws for the three-copy OR and all positive improvements. In particular the infimum may use a new success level.

## Two prices

For each positive test $P$ charge $`c(P)=s+1+S_0(P)`$. Use nonnegative weights $`w_P`$ on these tests. For $`(y,z)\in Y\times Z`$, let $A$ be the total weight with $`P(y)=1,P(z)=0`$ and $B$ the weight with $`P(y)=0,P(z)=1`$. Ties do not matter. For $`\rho\ge1`$ define

```math
D_\rho(h)=\min\left\{\sum_P c(P)w_P:
\quad A-\rho B\ge1\ \text{on every pair}\right\}.
```

There are only finitely many tables and each may use a minimum realization. The test $`P=h`$ with weight one is feasible. Hence the minimum exists. For $`d=m+1`$ and $`0\lt\eta\le1`$ the following bounds hold with absolute constants.

```math
\begin{aligned}
D_1(h)&\le2L(h), & L(h)&\le7000D_1(h),\\[0pt]
D_1(h)&\le D_{1+\eta}(h)\le M+s+1,
& M&\le O(d^3D_{1+\eta}(h)/\eta).
\end{aligned}\qquad (9)
```

Thus the universal linear-loss assertion is **equivalent** to $`D_2(h)\le\mathrm{poly}(m)D_1(h)`$ with one polynomial for every increasing bit. For the forward implication use $`D_1\ge s+1`$ and the upper bound on $L$. For the reverse use $`\eta=1`$ and the upper bound on $M$. The same equivalence holds for any fixed inverse polynomial extra penalty. The extra penalty asks for control of reversed pairs even if the support is arbitrarily large.

## Transfer at unit penalty

The [three-block comparison](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/three.md#extracting-one-positive-law) gives a positive law on $h$ at mean size at most $`u/2`$ and success at least $`1/2+\epsilon/4`$. Its probabilities multiplied by $`2/\epsilon`$ are feasible for $`D_1`$, since the difference of acceptance probabilities on each pair is at least $`\epsilon/2`$. This proves the first inequality.

Conversely, let $W$ denote the total weight in a minimizing solution for $`D_1`$. We have $`1\le W\le D_1/(s+1)`$. Normalize to probabilities. The least acceptance on winners exceeds the greatest acceptance on losers by at least $`1/W`$. Let $a$ be the midpoint. Use this test law with probability one half, constant one with probability $`(1-a)/2`$ and zero with probability $`a/2`$. Success is at least $`1/2+1/(4W)`$ and mean cost at most $`D_1/(2W)`$. By the [finite reverse construction](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/three.md#a-positive-advantage-in-just-one-block-suffices) this gives the three-copy OR law at improvement at least $`1/(78W)`$ and mean cost at most $`6s+86+D_1/(2W)`$. Therefore

```math
L(h)\le78W(7s+87)+39D_1(h)\le7000D_1(h).
```

The additive $`s+1`$ charged per unit weight accounts for the same seed price in the proposed inequality.

## Why a little extra penalty suffices

Let $W$ now denote the total weight for $`D_\rho`$, with $`\rho=1+\eta`$. In one draw with probabilities $`w_P/W`$, let $`X=P(y)-P(z)`$ on a fixed pair. The exponential moment is exact,

```math
\mathbb E \rho^{-X}
=1-\frac{\rho-1}{\rho W}(A-\rho B)
\le1-\frac{\eta}{(1+\eta)W}.
```

Take $`J=\lceil 8d(1+\eta)W/\eta\rceil`$ independent draws. The probability that the sum on a fixed pair is nonpositive is at most $`e^{-8d}`$ by independence and Markov's inequality. All $`2^{2m}`$ possible pairs together cost less than a quarter. The expected sum of test prices is $`J D_\rho/W`$. With positive probability one list strictly separates every pair and costs at most four times this expectation. Since the least winner count exceeds the largest loser count, one common threshold on the list gives the exact answer. Binary sorting adds $`O(J\log^2(2J))`$ gates. For $`J\le 2^m`$ this gives (9). For larger $J$ use the direct $`O(2^m)`$ positive circuit and $`W\le D_\rho`$. This proves (9) with no restriction on support or atom sizes.

For example, start with the positive law furnished by the three-block test. If on every winning-losing pair its reverse probability is at most $`b`$ times the **net** forward probability, where $`b\ge1`$, take $`\eta=1/(2b)`$ and multiply the probabilities by $`4/\epsilon`$. This gives

```math
\epsilon M\le O(d^3 b(s+u+1)). \qquad (10)
```

This is a check on a supplied law. It includes arbitrary mixtures of ties and correct one-sided tests. It does not require any transcript or guard concentration. One can also use other positive tests if their cost is independently bounded. Invoking a cheap exact atom to justify that bound would assume the sought conclusion.

## Pivotal restrictions and a dual obstruction

One may test (9) on the pivotal words of a minimum one-NOT source $`H(x,\neg G(x))`$. These are the words with $`H(x,0)=0,H(x,1)=1`$. If a label is absent there, a frozen circuit is exact and $`M\le s`$. Otherwise each restricted solution extends to the whole cube by replacing each test $P$ by $`H(x,P(x))`$. Its price increases by at most $s$, hence at most doubles. On a nonpivotal winner the new value is one, and on a nonpivotal loser zero. Compare each such pair to one with the same pivotal endpoints and arbitrary pivotal substitutes of the correct labels for nonpivotal endpoints. The contribution to $`A-\rho B`$ can only increase. Restriction in the other direction is immediate. The same extension argument applies directly to (10) when the pair condition is checked only on pivotal pairs, using the extended tests.

For another exact formulation, finite minimax gives

```math
\frac1{D_\rho(h)}
=\min_{\pi\ \mathrm{on}\ Y\times Z}\max_{P}
\frac{\Pr_\pi(P(y)\gt P(z))-\rho\Pr_\pi(P(y)\lt P(z))}{c(P)}.
\qquad (11)
```

Indeed interpret $`c(P)w_P`$ divided by the objective as the test player's probability. Conversely any strategy guaranteeing positive payoff rescales to feasible weights. At unit penalty the numerator depends only on the two marginals. Hence the original question asks whether, whenever $`M\gt0`$, **one** pair of distributions on winners and losers can make

```math
\mathbb E_Y P-\mathbb E_Z P
\le \frac{\mathrm{poly}(m)}{M}\,(s+1+S_0(P))
```

simultaneously for every positive $P$. Here the expectations refer to those two distributions. At penalty two, (9) already gives a coupling bounding the penalized quantity. That conclusion uses the full joint law. Reducing the reverse penalty from two to one while preserving this bound up to polynomial factors is the missing step. In particular the older [common sets for one-sided tests](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/restriction.md) control tests that never err on one side and do not establish the displayed inequality for all tests.

The bivariate weights and distributions in (11) range over full truth tables. No limitation of the degree of a decoder, observation library, or number of new guards enters (9)–(11). The [restricted lower bound](extraction.md) cannot force these two minima apart.
