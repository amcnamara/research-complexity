# Adding the seed and graph contributions with pointwise error

**Hour two · candidate for [family and compare](../../../../../OBLIGATIONS.md).** One list of input distributions forces rank increases inside every seed and also in the graph ballot. The argument works for arbitrary redesigned circuits, including a finite external distribution with pointwise success. For the two constant-root controls this increases the lower NOT budget beyond the tree depth. For full K3 the graph contribution still has larger order.

## The claim

Use [the fixed K3 parameters](https://github.com/amcnamara/research-complexity/blob/e7cc664c152609d341016cf34676791d04f94b6a/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md), all logarithms binary. Let $`L=\log n`$, $`\ell=\log L`$, $`v=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom v2`$, $m$ the least prime at least $`L^2\ell^3`$, $`j=\lfloor\log(Q/m)\rfloor`$ and $`t=2(2^j-1)`$. There are $t$ independent seed ballots and one HALF-CLIQUE ballot with threshold $`\lceil v/2\rceil`$. Keep every ignored coordinate. In the controls replace the graph answer by zero or one, retaining the same ambient length.

The seed $h$ accepts a support containing the image of $`1,\ldots,k`$ under a polynomial of degree below $c$ over the prime field, with image size at least $`k/2`$. Fix $`k=\Theta(\sqrt m)`$ and $`c=\Theta(k/\log m)`$ with $`k/2-c\log m\ge\gamma k`$ for fixed $`\gamma\gt0`$. Use one nonuniform full-cube answer, binary AND and OR and unary NOT including input NOTs, one gate each, free constants, wires and fan-out, unrestricted depth and sharing. Fix $`A\ge1`$. Put

```math
d=\lceil(A+3)L\rceil,\qquad \theta=k/m,\qquad
a=\left\lfloor\frac{1}{2^{17}d\theta}\right\rfloor,\qquad D=ta+g .
```

Set $`g=0`$ for either control. For full K3 we may also take $`g=0`$ by restriction, or use the explicit graph count below under the sparse matching premise. For all sufficiently large $n$, at size at most $`n^A`$ and at most $q$ NOTs we obtain

```math
2^q-1\ \ge\begin{cases}
D & \text{exact},\\[0pt]
\lceil D/3\rceil & \text{pointwise two-thirds success}.
\end{cases}\qquad (1)
```

The second case permits a finite input-independent law with the two caps **on each draw**. No ordinary circuit upper bound is assumed. In particular $`a=\Theta_A(\ell^{3/2})`$. For any diverging integer loss $`z(n)`$, both controls exclude every fixed polynomial eventually at the nonnegative budgets

```math
q\ \le\ j+\lfloor(3/2)\log\ell\rfloor-z(n). \qquad (2)
```

Indeed the ratio of $`2^q`$ to $ta$ then tends to zero for each fixed $A$. A single fixed loss in (2) is a different quantifier.

## Getting a directed comparison without total acceptance

For laws $`P,Q'`$ on one cube write their directed gap at price $s$ for the maximum of $`\mathbb E_P H-\mathbb E_{Q'}H`$ over positive circuits of size at most $s$. We use the directed test of [Sheshadri v2, §10](https://arxiv.org/pdf/2608.07611v2#page=30) and the shared intermediate laws of [SYNTH](https://github.com/amcnamara/research-complexity/blob/e7cc664c152609d341016cf34676791d04f94b6a/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md). In particular an interior law cannot be changed between its two incident links.

Take $Y$ to be the image of a uniform random polynomial as above, **conditioned** on validity. Let $U$ be the union of two independent product sets, each of density $`p=2^{15}d\theta`$. With $`R=\lfloor1/(8\theta)\rfloor`$ and $`\eta=2^{-6d}`$, we have $`pR\ge 2^{11}d\ge256\log(4d/\eta)`$ eventually. Also $`2d\le c`$ and $`p=o(1)`$. Thus [Sheshadri v2, Theorem 7](https://arxiv.org/pdf/2608.07611v2#page=11) applies to every weighted family of width at most $2d$ whose probability of containing each specified set $J$ is at most $`R^{-|J|}`$. A product set of density $p$ contains a member with probability exceeding $`1-\eta`$.

Use [HOST's local estimates (4) and (5)](https://github.com/amcnamara/research-complexity/blob/a403ae5232a097f1a4327bcba91d4dcaafeba519/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/rise.md#a-one-sided-estimate-at-small-density) at each gate of any positive $H$ of size at most $`2^d`$. They yield an increasing DNF $C$ with terms of size at most $d$ satisfying

```math
\Pr[H(Y)=1,C(Y)=0]\le 2\cdot 2^{-2d},
\qquad
\Pr[C(U)=1,H(U)=0]\le 2^{-4d}. \qquad (3)
```

For precision, HOST proves the loss per gate below $`8^{-d}`$ on unconditioned images. Conditioning costs at most two, by the collision estimate. The gain per gate is at most $`2^d\eta`$ on the two-mask law. In each direction the first error incurs a local error of that direction by monotonicity. Neither local bound assumes high acceptance of the original circuit. The additional step needed here concerns its **output** at arbitrary acceptance probability.

Write $`\alpha=\Pr[C(Y)=1]`$. If positive, select one matched term on that event by a fixed rule. Put this selected term in a uniformly chosen one of

```math
b=\left\lceil 1/(4\alpha)\right\rceil
```

disjoint copies of the coordinate set. This duplication is only in a probability estimate. For a nonempty $J$ of size at most $d$ within a copy, [interpolation](https://github.com/amcnamara/research-complexity/blob/a403ae5232a097f1a4327bcba91d4dcaafeba519/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/restriction.md#two-tests-for-a-leaf) bounds its containment probability by

```math
\frac{2\theta^{|J|}}{b\alpha}\le 8\theta^{|J|}\le R^{-|J|}.
```

A set meeting several copies or of larger size has zero probability. The hitting estimate and a union bound over copies give $`b\Pr[C(U)=1]\ge1-\eta`$, using just the first mask in each copy. If $`\alpha\ge1/4`$, then $`b=1`$. If $`0\lt\alpha\lt1/4`$, then $`b\le1/(2\alpha)`$, so the hit probability is at least $`\alpha`$. The zero case is immediate. By (3), **every** such $H$ satisfies

```math
\mathbb E H(Y)-\mathbb E H(U)\le 2\cdot2^{-2d}+\eta+2^{-4d}. \qquad (4)
```

The estimate for circuits accepting every valid image alone would not justify applying (4) to arbitrary inner cuts.

## Many links on the same coordinates

Take $`X_0=\varnothing`$ and $`X_{i+1}=X_i\cup U_i`$ for independent copies of $U$. For $`i\le a`$, the density is at most $`2ip\le1/2`$. The probability of a yes answer is at most $`\rho=m^c2^{-k/2}\le2^{-\gamma k}`$. For $`i=0,\ldots,a-1`$ use the following successive laws

```math
P_i=\mathcal L(X_i\cup Y),\qquad
Z_i=\mathcal L(X_{i+1}\mid h(X_{i+1})=0)
```

with $Y$ independent. At each forward link $`P_i`$ to $`Z_i`$, fix $`X_i`$ and apply (4) to $`H(X_i\cup\cdot)`$. Substituting constants is free. Removing the conditioning costs at most $`\rho`$ in expectation. For each bridge $`Z_i`$ to $`P_{i+1}`$, the unconditioned background only grows, so the directed gap is at most $`\rho`$. Every link has gap at most $`\delta=n^{-3}`$ for large $n$, since $`k/L\to\infty`$ and $`d\ge4L`$. This gives $a$ yes-to-no pairs on **one** seed with no new physical inputs.

## Joining the lists

For a threshold of $u$ out of $`b'`$ independent nonconstant monotone ballots, let each child have its own alternating list starting at yes and ending at no. Scan children in order from index one. In phase $i$ use that child's list. For the other children take independent contexts as follows.

* Each earlier child with index below $u$ is fixed at all ones. Other earlier children use their final no law.
* Each later child with index at most $u$ uses its first yes law. Other later children are fixed at zero.

Exactly $`u-1`$ other ballots pass. Inside the phase any positive test restricts at the same price on fixing the context. The last law of phase $i$ couples below the first of phase $`i+1`$. The old active child retains its last no word or rises to all ones, and the new active child retains its first yes word or rises from zero. All other inputs can stay fixed. The bridge costs zero. Induction covers each majority and the root, including the OR and AND obtained with a constant graph answer. The number of pairs adds.

For full K3, assume the [three-slot matching hardness premise](https://github.com/amcnamara/research-complexity/blob/e7cc664c152609d341016cf34676791d04f94b6a/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-tradeoff/selector.md#why-sharing-a-selector-works), in the form of positive size at least $`2^{c_0 h'}`$ for a fixed graph at each sufficiently large shore size $`h'`$, with $`c_0\gt0`$. Take

```math
h'=\left\lceil (A+20)L/c_0\right\rceil,\quad
m'=3h',\quad g=\left\lceil v/(8m')\right\rceil\left\lceil v/8\right\rceil.
```

One such test has a pair of input laws of the two signs with gap at most $`\delta`$ at price $`n^A`$. Otherwise finite minimax, on rows consisting of a yes and a no word and columns of positive tests, gives a mixture with expected difference above $`\delta`$ on every row. Sampling $`J=\lceil 8(m'+1)/\delta^2\rceil`$ tests and using Hoeffding on the differences in $`[-1,1]`$ leaves positive probability that every row has positive sum. A single positive threshold then separates the signs, at size at most $`Jn^A+2J^2\lt2^{c_0 h'}`$, a contradiction. This is the one-pair argument of [the alternating test](https://github.com/amcnamara/research-complexity/blob/e7cc664c152609d341016cf34676791d04f94b6a/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md).

The [selector projection](https://github.com/amcnamara/research-complexity/blob/e7cc664c152609d341016cf34676791d04f94b6a/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-tradeoff/selector.md#why-sharing-a-selector-works) puts the OR of $g$ independent such tests on the graph ballot, since $`m'\le v/8`$ eventually. Every input is a positive wire or a constant. Thus the graph gives $`g=\Theta_A(Q/L)`$ pairs. The root joins these to the $ta$ seed pairs. For either constant-root control no graph lemma is needed.

## Price of the drops

Use $`K=2^q`$. If $`K\gt n`$, (1) is immediate as $`D=o(n)`$. Otherwise fix a draw, write $`R'`$ for its integer NOT-input rank and $f$ for its actual output. Pad leading zeros as needed. The thresholds of both $`R'`$ and $`R'+f`$ are positive at size at most the draw size. They are the even and odd score cuts. Freeze every NOT output at the complement of the address digit, then fold the corresponding inputs backwards by OR at zero and AND at one. The first disagreement decides the comparison. Each fold uses one released gate. See [the prior two-sum argument](https://github.com/amcnamara/research-complexity/blob/e7cc664c152609d341016cf34676791d04f94b6a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-coins/proof.md#two-positive-sums-per-answer).

On each forward link sum the $K$ thresholds of $`R'+f`$. On each bridge sum the $`K-1`$ thresholds of $`R'`$. Average over draws. If pointwise error is at most $`\epsilon`$, the mean output drops by at least $`1-2\epsilon`$ on every forward link. The intermediate mean ranks telescope, giving

```math
D(1-2\epsilon)\le K-1+2DK\delta . \qquad (5)
```

The last bridge may repeat the last law. Because $`D=o(n)`$ and $`K\le n`$, the error term is below $`1/3`$ eventually. For $`\epsilon=0`$ or $`1/3`$ the left side is a multiple of $`1/3`$, so rounding gives (1). All comparisons use one fixed list independent of the draw. This is also why per-input success is important.

## Verification and limits

[BallotLinks.lean](BallotLinks.lean) checks the small-probability copy calculation after clearing denominators, the telescope from link inequalities, and the integer rounding. For exact real means the telescope is the same finite addition. Alternatively, in the finite circuit simplex all success constraints at these two errors are rational, and feasible weights may be chosen rational. [ballot_links.py](ballot_links.py) checks 131,328 hit fractions, 640,136 quota phases, 318,744 possible score words and 1,000,998 rounding cases. The distributional bounds, graph embedding, circuit interpretation and asymptotics are hand arguments with the stated inputs.

```sh
python3 -B programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/ballot_links.py
(cd lean && "$HOME"/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/BallotLinks.lean)
```

The additive count changes the comparison for constant roots. For full K3 it supplies a separate seed contribution of smaller order than the graph term, with no increase of the all-polynomial exclusion scale. The directed-gap approach and threshold assembly have the antecedents linked above. No independent review of this combination or claim of priority.
