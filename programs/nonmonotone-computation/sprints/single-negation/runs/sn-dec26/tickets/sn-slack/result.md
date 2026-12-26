# The price of a small improvement over two thirds

**RANDOM · saving · candidate.** The proposed linear loss holds for polynomial support at mean cost and under a separate condition on reversed comparisons for unlimited support. For arbitrary supports I obtain a bound depending on how much probability lies outside each chosen set of atoms. A family of small circuits forces the inverse-square loss for extraction even with low-degree recombination and freely chosen restrictions of the observations. The unrestricted linear-loss question remains open.

## Bound for every law

Let $h$ be a total increasing bit on $m$ raw inputs, $`F=\bigvee_{i=1}^3 h(x_i)`$ on three private blocks, $`s=S_1(h)`$, $`M=S_0(h)`$, and $`d=m+1`$. These sizes minimize exact circuit cost at the indicated NOT cap. Charge binary AND, OR and unary NOT gates once each, including input complements. Allow unrestricted redesign, depth and sharing with free wires, inputs, constants and fan-out. Draw one circuit for $F$ independently of the input. It may be nonmonotone, has at most one NOT, has mean gate price $u$ over the law, and must give probability at least $`2/3+\epsilon`$ of correctness on every input, $`0\lt\epsilon\le1/3`$.

Let $`\tau`$ be the probability outside any selected $T$ atoms. [Independent rounding of the multiplicities](rounding.md) gives an absolute $C$ with

```math
\epsilon M\le C(u+d^2)\left(d+\sqrt{dT}+d\tau/\epsilon\right).
```

This applies to any law, including arbitrarily many small draws and rare draws of very large size. A maximum size bound may replace $u$. For total support $t$ we obtain

```math
M\le O\left((u+d^2)
\min\left\{\frac{d+\sqrt{dt}}{\epsilon},\frac{d}{\epsilon^2}\right\}\right).
```

The $`\sqrt t`$ term comes from bounding the variance of the sum of integer rounding errors by $`t/4`$. One count is fixed per circuit for the entire cube. The resulting list beats two thirds strictly. One fixed restricted threshold on its positive cuts computes $h$, and the price includes the binary gates combining them. For any fixed $b$ the requested linear dependence follows if $`T\le d^b`$ and $`\tau\le d^b\epsilon`$. This extends the [four-atom test](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/law.md#three-or-four-atoms-at-arbitrarily-small-excess). No lower bound on nonzero probabilities is necessary.

## Where changing the law matters

| Test | Conclusion |
|---|---|
| Rare exact fourth draw | Give it mass $`3\epsilon`$. Its contribution to mean cost is at most $`3\epsilon(3M+2)`$. The four-atom lower bound has the same dependence up to constants and the baseline cost. |
| Many small draws | [A fixed law](https://github.com/amcnamara/research-complexity/blob/3856f20e0281a7a80806ba7a05d23269f3b347f6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/extraction.md) of maximum size $`O(m)`$ forces $`\Omega(k/\epsilon^2)`$ distinct column indices for the specified extraction when $`m=\Theta(k^3)`$. |
| Rare draws with shared gates | [A second mode](sharing.md) forces cost at least $`\Omega_\beta(\sqrt{t}/(\epsilon k))`$ for that extraction, even with arbitrary joint implementation of the selected observation functions. Here $t$ counts the actual support. |
| All new tests on the raw inputs | Both examples have an $`O(m)`$ positive circuit. They show exactly why preserving the selected observations is a restriction. |

The obstruction allows a final threshold of a real polynomial of degree at most $k$. In the three-block law its decision must be monotone in the exposed positive signals at fixed raw inputs. The decoder may use raw bits, reweight the observations, fix the other blocks differently at each observation and perform arbitrary monotone computations of at most $k$ adaptive queries per term. The [proof](extraction.md#a-moment-bound-for-exact-sign-decisions) transfers the first three moments after a nonnegative change of weights. It includes nonlinear local processing that plain sampling lower bounds do not price. For single-block predictions the polynomial threshold can even be signed without any monotonicity requirement.

## Criterion allowing unrestricted redesign

For every positive test $P$ on the raw block charge $`s+1+S_0(P)`$ per unit of weight. Let $`D_\rho`$ be the minimum total price of nonnegative weights for which, on each winning-losing pair, the weight voting in the correct order exceeds $`\rho`$ times the weight voting in reverse by at least one. Only differing answers vote. For nonconstant targets [the comparison of minima](penalty.md) gives

```math
D_1\asymp\inf_{\mathrm{laws},\,\epsilon}
        \frac{s+u+1}{\epsilon},\qquad
D_2\le M+s+1,\qquad M\le O(d^3D_2).
```

Consequently the proposed unrestricted bound is equivalent to $`D_2\le\mathrm{poly}(m)D_1`$. Both minima can change every test and weight. There is also a sufficient condition on a given law. Use the [earlier positive extraction](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/three.md#extracting-one-positive-law). If on every winning-losing pair its reverse probability is at most $b$ times the net forward probability for some $`b\ge1`$, then $`\epsilon M\le O(d^3 b(s+u+1))`$ by [the exponential moment](penalty.md#why-a-little-extra-penalty-suffices). Support size does not enter this estimate.

## Conditional calibration on the same sparse example

Only this calibration uses the external [degree-three matching premise](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L107). Use the [reviewed interval split](https://github.com/amcnamara/research-complexity/blob/2f90744cff7ffeb096ca9557e533aaa64c9429f3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-dyadic/review.md#one-sequence-fixed-before-the-sampler) and [the earlier padding](https://github.com/amcnamara/research-complexity/blob/f44425c942e7430204e523885aee20354b2731c2/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-strict-success/result.md#quantitative-control-under-the-sparse-matching-premise). For fixed $`a\gt1`$ on infinitely many lengths $N$ one may take $`m=N^{o(1)}`$, $`s=O(N^a)`$, $`M\ge N^{2a-o(1)}`$ with the triple padded by ignored coordinates to length $N$ and $`S_2(F)\le N^a`$. Restrict those spare coordinates back before applying the new bound. The guarantee is still measured at $N$.

At $`\epsilon\ge N^{-c}`$, $`0\lt c\lt a`$, and $`t\le N^{b+o(1)}`$ for fixed $`b\ge0`$, the required mean is

```math
u\ge N^{2a-c-\min(c,b/2)-o(1)} .
```

Indeed (5) costs at most $`N^{c+\min(c,b/2)+o(1)}(u+N^{o(1)})`$. The new lower exponent improves on the earlier $`2a-2c`$ whenever $`b\lt2c`$. It reaches $`2a-c`$ for subpower support. The same latter lower exponent holds under the reversed-pair condition with factor $`N^{o(1)}`$, since the original seed price is then negligible.

More generally if $`u\le N^{a+o(1)}`$ and $`a/2\le c\lt a`$, then outside **every** choice of at most $`N^{2(a-c)-\gamma}`$ atoms, for fixed $`0\lt\gamma\lt2(a-c)`$, there must be mass at least $`N^{a-2c-o(1)}`$. Indeed the first two terms in parentheses in (4) contribute at most $`N^{a-c-\gamma/2+o(1)}+N^{o(1)}`$. The last term must supply a factor $`N^{a-c-o(1)}`$, forcing the stated tail mass. For $`c\lt a/2`$ the unrestricted sampling bound already excludes this mean. All these comparisons permit new receiver circuits. The estimates remain fixed powers.

**Decision.** Keep the support and mass estimate and the restricted obstruction for independent review. The next mathematical test is whether increasing the reverse penalty from one to two can cost a superpolynomial factor in block length when all positive tests are available. [The dual form](penalty.md#pivotal-restrictions-and-a-dual-obstruction) distinguishes the needed single pair of marginals from control of one-sided tests. This ticket leaves [saving](../../../../../../OBLIGATIONS.md), last-NOT removal and the general adjacent comparison open. [Verification and prior work](checks.md) record the boundaries.
