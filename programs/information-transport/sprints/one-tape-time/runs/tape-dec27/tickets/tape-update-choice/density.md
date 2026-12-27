# A common sampling law for all possible continuations

Suppose an unmodified interval is entered from a specified end in one of finitely many labels. The law of a first change inside can be diffuse and can depend on new input bits. We need a proposal law independent of those bits. This note bounds the likelihood ratios except on a small tail. Its role is to make the **number of advances spent locally** control the description of a new edit.

Use the [crossing property (1) and the interval partition](intervals.md) at `d6380e3697974b3497ea8bc5fd97c09bb5e8563d`. A step here is a jump to one event, not a unit work move. There are $W$ labels. Start from any fixed distribution on positions, possibly with auxiliary outcomes. At each step allow an arbitrary choice of label given the history, then make the jump with that kernel. Missing mass dies. A process can stop and report the current position at any time through step $t$. It may also decline to report. Write $R$ for the subdistribution of reported positions under any such policy.

**Lemma.** There is one probability distribution $`\pi`$ on the nonempty finite interval, common to all policies and with positive mass on every possible report, such that for $`j=0,1,\ldots`$,

```math
R\{y:b_R(y)\gt C_W(\log_2(t+2)+j)\}\le 2^{-j},
\quad
b_R(y)=\left\lceil\log_2\max\{1,R(y)/\pi(y)\}\right\rceil .
\qquad (1)
```

Set the charge to zero if $`R(y)=0`$. The constant depends only on the label count. The policy cannot select jump outcomes or condition the final law on reporting.

## Suppressing rare jumps

Choose $`0\lt\eta\lt1/4`$. In each interval $I$ of cap $r$, define good within-interval jumps recursively.

* At cap zero allow only a jump to the same position.
* Otherwise use the greedy blocks and their pieces in [the partition proof](intervals.md#proof-by-induction-on-the-count-at-cuts). Require that the destination block be the source block or a neighbor. If both positions are in the same piece, additionally require the recursively defined good condition in that piece.

For any given starting site and label in $I$, the mass of disallowed jumps **ending in** $I$ is at most $`(4r+2)\eta`$. At the base use the two adjacent cuts. Otherwise the remote tails cost at most $`4\eta`$ plus the recursive loss in the source piece. There is at most one such piece for this source. At the top level, cap $`2W`$ suffices and the chance of any disallowed jump in $t$ steps is at most $`t(8W+2)\eta`$, also for adaptive policies.

## Summing the optimal probabilities of visiting individual sites

For $`x,y\in I`$ let $`H_I(x,y)`$ be the supremum probability of visiting $y$ from $x$ in at most $t$ steps, counting step zero, staying in $I$ and using only good jumps until the visit. The maximizing policy can differ for each $y$. For $`b_0=2+\lceil 2/\eta^2\rceil`$ put $`D=(2t+1)b_0(1+2Wt)`$. We claim

```math
\sum_{y\in I} H_I(x,y)\le D^r .
\qquad (2)
```

At cap zero only $x$ is possible. In the induction step, at most $`(2t+1)b_0`$ pieces can be reached by good jumps from $x$. For one such piece $J$, bound a visit to $`y\in J`$ by decomposing at the last entrance into $J$ through the visit. If the walk starts in $J$ and stays there until the visit, use $`H_J(x,y)`$. Otherwise sum over at most $t$ possible entrance steps. For any past just before such a step from outside $J$, the distribution at positions of $J$ is dominated by the sum of the measures from its two endpoints with all $W$ labels. This is first entrance across the adjacent cut, using the crossing property. It still dominates after discarding any disallowed jumps. Subsequent choices may depend on the arriving outcome. The supremum in $`H_J`$ permits them all. Therefore

```math
H_I(x,y)\le
{\bf1}_{x\in J}H_J(x,y)
+t\sum_{v\in\partial J}\sum_{q=1}^W\sum_{z\in J}
\mu_{vq}(z) H_J(z,y).
\qquad (3)
```

Read the first term as zero for outside starts, and $`\mu_{vq}(z)`$ as the mass at $z$ summed over outcomes. This is a union bound over candidate entrance times, with no independence assumption at a last entrance. The right side is independent of the policy. Summing over $y$ in $J$ and using the inductive claim gives at most $`(1+2Wt)D^{r-1}`$ per reachable piece. This proves (2).

## One distribution covering every accuracy scale

At each nonnegative integer scale $j$, take

```math
\eta_j=\frac{2^{-j-1}}{(t+1)(8W+2)} .
```

Let $`F_j(y)`$ be the average of the top-level $`H_{I_0}(x,y)`$ for this scale over the fixed starting distribution of $x$. For every policy, deleting paths using any disallowed jump leaves a report subdistribution dominated pointwise by $`F_j`$, removing mass at most $`2^{-j-1}`$. By (2),

```math
1\le Z_j=\sum_y F_j(y)\le D_j^{2W}
\le (t+2)^{O_W(1)}2^{O_W(j+1)} .
```

The lower bound uses visits at time zero. Mix the normalized envelopes $`F_j/Z_j`$ with weights $`2^{-j-1}`$ to obtain $`\pi`$. If $`R(y)\gt 2^{j+2}Z_j\pi(y)`$, more than half of $`R(y)`$ was deleted at scale $j$. Those sites have combined report mass at most $`2^{-j}`$. This also proves support coverage by letting $j$ grow. Taking logarithms and increasing the constant gives (1).

## Use inside a gap

Kill a walk upon hitting either old endpoint. Condition the first trip from a specified fresh neighbor and label on producing a fresh-region event before hitting an old site. If the success probability is zero, no such trip is used. Otherwise the position and outcome of this first event supply the fixed starting law in the lemma. This conditioning uses one current input letter only. Future jumps run until the next bit consumption, first change, answer or killing. They have the crossing property on the gap. To report a first change after exactly $`l`$ earlier bit consumptions in this trip, use horizon $`t=l`$, since the first event is already sampled. If the first change also consumes a bit, exclude that simultaneous consumption from $l$. Report nothing for a different ending. Thus the proposal law is shared over all unread strings. Conditioning a second time on the trip ending in the desired edit could destroy (1).
