# Local erasure determines the price of a small XOR gain

**TIMING · `i20-timing-erasure` · 20 December 2026.** Starting revision `a82bf47af`. The [three-party counterexample](i20-timing-many.md) rules out testing just the loss from deleting whole questions. Allowing one player to erase a local measurement outcome gives a sharp order comparison for every fixed finite game, including games for which the no-message supremum need not be attained.

## The operational quantity

Fix an XOR game with $`m\ge2`$ parties, independent finite classical questions, a deterministic target sign and arbitrary finite prior entanglement independent of the questions. Its score is expected target times product of answer signs. Let $`u<1`$ be the supremum without communication. For ordinary protocols allow any finite fixed schedule on a fixed connected layout, encoding all choices of routing and inactivity on charged wires. Keep all environments. Every transmission, including each hop, costs its actual marginal entropy in bits. There is no free public selector conditioning that price. Write $`S(\delta)`$ for the infimum total entropy at score at least $`u+\delta`$. Similarly $`L_*(\delta)`$ prices each message by one minus its largest marginal eigenvalue.

In a separate **no-message** experiment, designate one party before play. That party may output zero as well as either sign, with all other players answering signs. A zero contributes zero to the score and counts in the erasure probability $r$. Replacing zero by a fair independent sign preserves the score, so the deficit $d$ from $u$ is nonnegative. Define

```math
R(\epsilon)=\sup\{r:\ d\le\epsilon\}.
```

Take the supremum over the choice of party and all finite strategies. Erasures can depend on a local question and a local measurement outcome. They are not postselection. Compare [Laplante, Lerays and Roland v2, Definition 5](https://arxiv.org/pdf/1203.4155v2#page=9), where one party can abort but the non-abort probabilities must reproduce a prescribed whole output distribution at a common efficiency for every input pair. Here only the unconditional XOR score and the erasing party's average mass matter.

**Theorem.** For the fixed game as $`\delta\downarrow0`$,

```math
L_*(\delta)\asymp\frac{\delta^2}{R(\delta)},\qquad
S(\delta)\asymp\frac{\delta^2}{R(\delta)}\log_2(1/\delta).\qquad (1)
```

The constants may depend on the game and layout, with no bound on the number of rounds or prior dimension. Thus the remaining parameter is measurable in a game with no wires. The result makes no assumption on power-law behavior.

## Two useful comparisons

First $`\delta/2\le R(\delta)\le1`$ for small positive $`\delta`$. Take an ordinary strategy within $`\delta/2`$ of optimal and erase at one party independently with probability $`\delta/2`$. More generally a ternary strategy with deficit $d$ and mass $r$ gives

```math
\delta r\le2(d+\delta) R(\delta).\qquad (2)
```

Use it with probability $`\delta/(2(d+\delta))`$ and use an ordinary strategy within $`\delta/2`$ otherwise. Prior entanglement can supply the switch. Both components designate the same erasing party. Positive slack in this argument avoids any assumption of a maximizing strategy.

Second, a Hermitian contraction $A$ giving the signed response of one player has a score-preserving ternary measurement with effects

```math
\frac{|A|+A}{2},\quad \frac{|A|-A}{2},\quad I-|A|.
```

In particular $`I-A^2\le2(I-|A|)`$. Conversely for arbitrary ternary effects $`E_+,E_-,E_0`$, put $`A=E_+-E_-`$. Then $`E_0\le I-A^2`$. Indeed the isometry with components $`\sqrt{E_j}`$ compresses the diagonal sign-and-zero observable to $A$, and compression of its square dominates the square of the compression. Consequently squared response deficits and local erasure masses control each other to constant factors after optimizing at the given score.

## Converse from the projected answers

For a protocol at score $`b\ge u+\delta`$ write $L$ for the sum of leading eigenvalue losses. On the purified input $`\psi`$ let $W$ be the true isometry, $O$ the product of output observables with the target sign on the reference, and $T$ the contraction with a projection onto a leading eigenket at every send. Put

```math
a=\langle T\psi,O T\psi\rangle,\qquad d=u-a,\qquad
B=1-\|T^*O T\psi\|^2.
```

The [forward and backward estimates](i20-timing-excess.md#charging-the-interference-term) give

```math
d+\delta\le b-a\le L+2\sqrt{LB}.\qquad (3)
```

For clarity, the squared distance between true and projected outputs is at most $L$ by orthogonality at each projection. In the interference term telescope $`W-T`$ with a true prefix and projected suffix at each send. The forward discarded vectors have sum of squared norms $L$. The backward discarded vectors start from $`OT\psi`$ and lose at most $B$ in squared norm through the adjoint contractions and projections. Apply Cauchy–Schwarz. This uses the projections on the true marginals for pricing and no physical inverse communication.

The projected map factors by party because each wire becomes a fixed bra and ket. Take diagonal local input blocks of its pulled-back answer observables, giving contractions $`A_{i,x_i}`$ on the initial work vector $`\xi`$. These responses realize the unnormalized score $a$ in a no-message strategy. Orthogonal labels in the reference allow separate projection of the returned physical input onto each corresponding input ket. As in [the two-party argument](i20-timing-bipartite.md#a-uniform-bound-over-interactive-protocols),

```math
\begin{aligned}
B&\le1-\mathbb E_x\left\|\prod_i A_{i,x_i}\xi\right\|^2\\[0pt]
 &\le\sum_i\mathbb E_{x_i}\langle\xi,(I-A_{i,x_i}^2)\xi\rangle .
\end{aligned}
```

The last inequality uses positivity and commutation across distinct parties. For each summand separately apply the ternary measurement above at just that party. It has deficit $d$. By (2),

```math
\delta B\le4m(d+\delta)R(\delta).
```

Write $`z=d+\delta`$. If $`L\ge z/2`$, then $`\delta^2\le4LR(\delta)`$. Otherwise (3) gives $`z^2\le16LB`$. In both cases

```math
L\ge\frac{\delta^2}{64mR(\delta)}.\qquad (4)
```

If $`L\ge1/2`$, entropy costs at least one bit by the min-entropy bound on a large loss or by summing twice the losses when each is small. Below that threshold entropy costs at least $`H_2(L)`$ by binary entropy and concavity. Since $`\delta^2/R(\delta)`$ lies between $`\delta^2`$ and $`2\delta`$, (4) gives both lower bounds in (1).

## Attaining the order

If $`R(\delta)\ge 4\delta`$, choose a finite ternary strategy with deficit at most $`\delta`$ and mass $`r>R(\delta)/2`$. Record every local question and measurement outcome. On erasure only, the designated player uses the [coherent phase protocol](i20-timing-many.md#what-the-free-answer-buys). A vacuum branch and an active branch with probabilities $`1-t,t`$ travel on the same finite tour. On the active branch collect the other records, apply the target times their sign product as a phase, and return in reverse order to erase the copies. The local control is measured in the Pauli $X$ basis. With no erasure send only vacuum and keep the original answers.

Every erased record gives signed conditional bias $`2\sqrt{t(1-t)}`$. Choose $`0\le t\le1/2`$ with $`r\sqrt{t(1-t)}=\delta`$. This adds $`2\delta`$ to the score. The unconditional active mass on each wire obeys

```math
rt\le2\delta^2/r\le4\delta^2/R(\delta).
```

Thus its leading loss is at most this mass and its entropy at most $`H_2(rt)+rt\log_2 D`$, where $D$ bounds the finite active alphabet. Only the local questions and outputs need to travel, so $D$ and the number of charged hops are independent of the chosen prior dimension. These estimates include the cost of conditioning on the rare local event.

If $`R(\delta)<4\delta`$, start within $`\delta`$ of $u$ and use a shared switch of probability $`2\delta/(1-u)`$ for perfect full-question collection. The schedule is the same on both branches, with pure vacuum on inactivity. The gain over the starting strategy is at least $`2\delta`$. The resulting $`O(\delta)`$ loss and $`O(\delta\log(1/\delta))`$ entropy suffice here. This proves (1) without attainment or a positive lower bound on useful event probabilities.

## Certifying intermediate rates

For $`t>0`$ let $`F(t)=\sup(tr-d)`$ in the no-message ternary experiment. This is the gain from assigning a bonus $t$ to each zero. The ordinary unnormalized score still includes all trials. For any $`k>1`$,

```math
F(t)\asymp t^k
\quad\Longleftrightarrow\quad
R(d)\asymp d^{1-1/k}
\quad\Longleftrightarrow\quad
S(\delta)\asymp\delta^{1+1/k}\log_2(1/\delta).\qquad (5)
```

Indeed $`F(t)=\sup_{d\ge0}(tR(d)-d)`$ by the definitions, using approximating strategies. Since $`R\le1`$, only $`d\le t`$ can improve on zero. The middle estimate gives the first by optimizing a power minus a line. Conversely, if $`ct^k\le F(t)\le Ct^k`$ locally, then $`R(d)\le(F(t)+d)/t`$ gives the upper estimate by taking $`t=d^{1/k}`$. A strategy with $`tr-d'\ge ct^k/2`$ has $`r\ge ct^{k-1}/2`$ and $`d'\le2tr-d'\le F(2t)\le C(2t)^k`$. This gives the lower estimate for all small $d$ by scaling $t$. The final equivalence follows from (1).

For example, a two-sided quadratic bound on the bonus would certify a $`\delta^{3/2}\log_2(1/\delta)`$ price. Showing just that every whole-setting deletion is costly cannot supply such a certificate. Existence of a fixed finite XOR game realizing a strictly intermediate power is open in this record. What is missing for such an example is a two-sided bound on the **no-message** bonus curve, including an upper bound over all dimensions.

## Controls, verification and scope

- The [binary path](i20-synth-timing.md) has $`R(\delta)\ge1/2`$ at every positive tolerance. The [three-party GHZ example](i20-timing-many.md) has $`R(\delta)\ge1/12`$ even with positive whole-setting gaps. Both have the quadratic rate with the logarithm.
- The [two-party diagonal dual](i20-timing-bipartite.md#dual-prices-at-every-question) and [binary positive deletion bound](i20-synth-timing.md) force $`R(\delta)=O(\delta)`$ by the converse ternary comparison. In general this linear behavior is equivalent to $`F(t)=0`$ throughout a neighborhood of zero. A positive right slope of $F$ at zero is equivalent to $`\lim_{\delta\downarrow0}R(\delta)>0`$, since $`F(t)/t\le R(t)`$ and one can use strategies with arbitrarily small deficit at any fixed $t$.

Run `python3.13 -B metrics/information-dec20/i20-timing-erasure.py`. The [exact replay](i20-timing-erasure.py) checks 35,937 response triples, 32 signal and erasure pairs, 1,600 approximate mixtures and 50 abstract power scalings. The last test uses synthetic curves and asserts no game realization.

[TimingErasure.converse and probe](i20-timing-erasure.lean) check (4) from the mixing and interference inequalities and the active mass comparison. Lean 4.19.0 at trust zero reports `propext`, `Classical.choice` and `Quot.sound` only.

```sh
p="$PWD/metrics/information-dec20/i20-timing-erasure.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```

The operator estimates, protocol and limits are handwritten. Author checks only. Independent review and priority remain open. No historical class obligation changes.
