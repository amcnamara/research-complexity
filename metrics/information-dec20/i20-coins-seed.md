# The minimum four-label message rate requires one third of a shared bit

**COINS · i20-coins-seed · seat 2 · 20 December 2026.** This resolves the shared seed interval in the [four-label comparison](i20-coins-four.md) at `e6d0c875a`.

## Threshold and finite inequality

Take any input word of length $n$ on four labels. Alice sends one fixed-length message $J$. Bob alone sees the word with independent erasures of probability $`q=2/3`$. They have independent private coins and an independent shared seed $C$. For each input the target is uniform on the $`3^n`$ words differing from the input at every site. Score the report alone after averaging masks and coins. The maximum over inputs of this TV error is $`\epsilon`$.

Put $`\ell=\log_2 3`$, $`\lambda=\ell-1`$ and $`d=2-\ell`$. The minimum asymptotic message rate is $`qd`$. **At that message rate the minimum asymptotic shared seed rate is exactly $`1/3`$ bit per input letter.** This allows arbitrary couplings between the mask and report. The lower bound even charges the seed by entropy.

More precisely, take uniform input $X$. For $`0\le\epsilon\le1/2`$, set

```math
s=H(C)/n,\qquad g=n^{-1}\log_2|\mathcal J|-qd,\qquad u=1/n+2\epsilon.
```

Then, with binary entropy $`h_2`$,

```math
\frac{\lambda}{3}\left(\frac13-s-u-h_2(\epsilon)\right)\le g+u.
```

In particular if $`g\to0`$ and $`\epsilon\to0`$, then $`\liminf s\ge1/3`$. The earlier lower bound was $`d/3`$ at this message rate.

## Two independent masks on the same message

Draw $`(X,C,J)`$ once, including Alice's private randomness. Run Bob twice with fresh masks $`B_1,B_2`$ and fresh private coins, producing observations $`Y_1,Y_2`$ and reports $`Z_1,Z_2`$. Each run individually has its original distribution. Let $K$ count positions erased in both runs with different reported letters. Write $`D=\mathbb E K/n`$ and $`j=H(J\mid X,C)/n`$. We first show

```math
\lambda D+j\le g+u. \qquad (1)
```

Given the first observation and the seed, the input still has $`2qn`$ bits of entropy. Since Alice does not see the mask, $`H(J\mid X,Y_1,C)=nj`$. The message alphabet bounds $`H(J\mid Y_1,C)`$, giving

```math
H(X\mid Y_1,J,C)\ge n(q\ell-g+j).
```

Condition additionally on the second mask and both sets of Bob's coins. These are independent of the first observation, input, seed and message, so the conditional entropy is unchanged on average. One may pre-sample independent finite tables of decoder outputs, one table per run, to realize the decoder kernels. Denote all this conditioning information by $W$.

**Count inputs with both reports valid.** Fix $`W=w`$. The first report is fixed. Of the $r$ positions erased in the first observation, let $a$ be revealed in the second and let $`b=r-a`$ remain erased. For both reports to be valid there are at most $`3^a`$ choices for the new reveals, since they must avoid the first report. Within each such choice the entire second observation and hence its report are fixed. If the reports disagree on $c$ of the common erasures, the remaining input has at most $`2^c3^{b-c}`$ possibilities. Consequently for the set $`G_w`$ of inputs giving two valid reports,

```math
\sum_{x\in G_w}(3/2)^{K(x,w)}\le3^r.
```

This count allows the second answer at every common erasure to change with the entire newly observed string.

**Convert the count to entropy.** For any law on $`G_w`$, compare it by nonnegative relative entropy to the normalized weights in the sum. Its entropy plus $`\lambda`$ times its expected disagreement count is at most $`r\ell`$. On failure, the entropy is at most $`2r`$ and $`K\le r`$, giving at most $`r(\ell+1)`$ for the same sum. Splitting by success costs at most one bit. Zero-probability branches contribute zero. Each run fails with probability at most $`\epsilon`$ since invalidity has target mass zero. Thus

```math
H(X\mid W)+\lambda\mathbb E K\le 1+nq\ell+2n\epsilon.
```

Together these prove (1). In particular near minimum communication, the randomized part of the message has sublinear entropy and the two reports agree on all but a vanishing expected fraction of common erasures.

## Entropy of a letter when its erased answer is predictable

Fix $`(X,J,C)=(x,m,c)`$ with positive probability and a site $i$. Let $p$ be the law of the first reported letter there conditional on erasure, integrating over all other mask positions and decoder coins. The second run gives an independent copy under the same conditioning with its own erasure. Thus the conditional probability of common erasure and disagreement is

```math
D_i=q^2\left(1-\sum_a p_a^2\right).
```

Pick a mode of $p$ of mass $t$. If that mode is valid use it as a distinguished letter. Otherwise distinguish any valid letter. Replace any invalid output at this site by the distinguished letter. For the repaired output, with the erasure condition now removed, the distinguished probability $f$ is at least $`qt`$ even when the mode was invalid. Compare its entropy to cross entropy against the three-letter distribution $`(2/3,1/6,1/6)`$ with the distinguished letter first. Since $`\sum_a p_a^2\le t`$,

```math
H(\text{repaired letter})\le f(\ell-1)+(1-f)(\ell+1) \le\ell-1/3+3D_i.
```

The original letter can be recovered by including the invalidity bit, as the input letter is known in this conditioning. Each site's mean invalidity probability is at most $`\epsilon`$. By concavity of binary entropy, averaging the repair cost and applying subadditivity yields

```math
H(Z_1\mid X,J,C)/n\le\ell-1/3+3D+h_2(\epsilon).
```

On the other hand, couple $`Z_1`$ to the uniform valid target given $X$. A mismatch costs at most $`2n`$ additional bits beyond the mismatch indicator, so $`H(Z_1\mid X)/n\ge\ell-u`$. The seed and message can add at most $`s+j`$ conditional bits per site. Therefore

```math
1/3\le s+j+3D+u+h_2(\epsilon). \qquad (2)
```

Multiply (2) by $`\lambda/3`$ and use (1) with $`j\ge0`$ and $`\lambda/3\le1`$. This proves the finite inequality. No independence of letters within a report was assumed.

## Attainment and checks

Use the [paid table construction](i20-coins-four.md#upper-bound-by-randomizing-the-table-index). The shared seed selects a table, an auxiliary word is recovered by its label and the revealed letters, and a reveal switches to a uniformly chosen other valid letter. [Cuff, v3, Corollary VII.2](https://arxiv.org/pdf/1208.4415v3#page=16) supplies the soft covering estimate for achievability only. For any fixed positive slack $`\eta`$, the construction needs a table index of at most $`n(1/3+\eta)+1`$ bits, a label of at most $`n(qd+\eta)+1`$ bits and a list number of $`O(\log n)`$ bits. Supply $`\lfloor n/3\rfloor`$ shared bits and send the remaining index bits using Alice's private randomness. Choose slacks $`1/k`$ on successive sufficiently long ranges of block lengths, each starting beyond the point where the fixed-slack worst-input error stays below $`1/k`$. This attains vanishing error with message rate tending to $`qd`$ and seed rate tending to $`1/3`$.

[Lean](i20-coins-seed.lean) checks `SeedThreshold.branchWeight` after the branch count is supplied, `SeedThreshold.modalCost` for the four probabilities and `SeedThreshold.budget` combining (1) and (2). The first uses `propext`. The other two use `propext`, `Classical.choice` and `Quot.sound`. The independence, entropy and achievability arguments remain handwritten. The [exact controls](i20-coins-seed.py) enumerate 87 possible second-answer rules after first-report normalization through two erased sites, dropping restrictions on reveal outputs. They also test 1,820 rational combinations of erased laws and reveal choices including invalid modes.

```sh
python3.13 -B metrics/information-dec20/i20-coins-seed.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-seed.lean)
```

The exact private message rate away from the minimum communication endpoint remains open here. No literature priority or historical class claim is made.
