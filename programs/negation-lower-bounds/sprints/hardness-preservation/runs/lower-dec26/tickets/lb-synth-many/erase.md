# A single-region test that would remove the loss

SYNTH · conditional reduction for [family](../../../../../../OBLIGATIONS.md). Here the regional data are on just **one** set of independent reference bits. The outside object need only be a random set of labels. The test below includes a change to the information cost in [the conditional-copy lemma](order.md). We prove the reduction, two restricted cases, and a limitation on simply applying that lemma. The full local test is open.

## Proposed local bound

Let $U$ be a finite bit vector with product reference $Z$ of bias in $`[1/64,1/8]`$. There are $j$ labels and arbitrary functions determining predicate failures $`P(U)`$ among them. Let $R$ be a random subset of the labels. Use any joint law $Q$ with $`P(U)\cap R=\varnothing`$ almost surely. A choice must contain $`P(U)`$ and avoid $R$. Write $H$ for the minimum expected negative log success probability of an independent choice as in [equation (27)](finite.md). Let $S$ be a set of visible indices, each included independently with probability $`1-q`$ and independent of the data. Use
```math
 \Delta=\mathbb E_R D_{\mathrm{KL}}(Q_{U\mid R}\Vert Z),
 \qquad
 \Psi_q=\mathbb E_{S,R,U_S}
 D_{\mathrm{KL}}(Q_{U_{\bar S}\mid R,U_S}\Vert Z_{\bar S}).
```
The shorthand for conditional KL always averages over the indicated conditioning values in the true law. Fix $`a\ge2`$ and $`q=1/\log_2(2a)`$. The proposed bound is
```math
 H\le C(j/a+a\Psi_q). \qquad (35)
```

One always has $`q\Delta\le\Psi_q\le\Delta`$. In fact, subtract from $`\Delta`$ the divergence of the visible part given $R$. In the chain rule for the visible part each term increases in expectation if supplied with **all** preceding bits. Each term is included with probability $`1-q`$. This proves the bound. The same chain rule with nested masks shows that $`\Psi_q`$ is nondecreasing in the erased fraction $q$.

## Why the one-vector test suffices

Run [the exposure and wide-clause argument](cuts.md#remove-large-width-on-a-product-input). It suffices to handle mixed clauses with raw width at most $`C_1\log_2(2t)`$ for absolute $`C_1`$ and $`t=\lceil\sqrt{N/L}\rceil`$. Work under any law $Q$ on such passers of divergence at most $`D=O_A(L)`$ against the product on the remaining free bits. We want expected log choice cost $`O_A(N/t)`$ for these clauses. For bounded $t$ simply enumerate.

For large $t$, fix $`q_0=2/\log_2(2t)`$. Erase each position in the entire input independently with this probability. Capture a clause if every raw position is visible. Each clause has capture probability at least an absolute constant $`\delta\gt0`$, since $`(1-q_0)^{C_1\log_2(2t)}`$ is bounded below. Group the captured clauses at their predicate regions. A crucial asymmetry holds.

* For the batch at region $B$, the choice of which labels are captured depends only on the mask **outside** $B$. Conditional on that outside mask, use $`U=X_B`$ and $R$ the raw failure set of just this batch. The inside mask remains completely independent. Do not reveal the values of the outside bits when defining this local law.
* For fixed masks everywhere, those raw failures are functions of the visible outside bits. Supplying all visible bits when computing the conditional divergence of the hidden bits in $B$ only increases its average. Summing the resulting bounds over $B$ costs at most the conditional divergence of **all** hidden bits given all visible bits, since the reference on the hidden bits is still product. This in turn costs at most $D$ by the chain rule.

In particular for the random batches,
```math
 \mathbb E\sum_B\Psi_{q_0}(B)\le D. \qquad (36)
```
In the expectation each batch uses its actual outside mask to determine its labels and averages over a fresh inside mask. The common random mask proof above gives exactly these expectations. There is no restriction on how often a raw bit appears. Nor is there a cost in descriptions of the mask, which will be fixed at each step.

If $n_s$ labels remain, a mask capturing at least $`\delta n_s/2`$ has probability at least $`\delta/2`$ by the mean and the trivial maximum. Therefore some such mask has sum in (36) at most $`2D/\delta`$. Fix it and repeat on the rest, always using the same original $Q$. These are disjoint groups of labels. For $`\gamma=1-\delta/2`$ we have $`n_s\le\gamma^sN`$. In round $s$ use $`a_s=t\gamma^{s/2}`$ until this would be less than $`\sqrt t`$. At that point at most $`N/t`$ labels remain. Take uniform choices for them. For the earlier rounds $`1/\log_2(2a_s)\le q_0`$, so (35) and monotonicity bound the total log cost by
```math
 \frac Nt+C\sum_s\left(\frac{\gamma^sN}{a_s}+\frac{2a_sD}{\delta}\right)
 =O_A(N/t). \qquad (37)
```
To add costs take the independent product of the distributions on choices. Expectation in the log cost is always over the same law of inputs. No independence of the label outcomes is needed.

Use this argument for every conditional law of the independent bits on a remaining set of mass at least $`2^{-D}`$, with $D$ as in [equation (9)](cuts.md#one-outside-region-first). As in [the greedy proof of (17)](order.md#when-the-raw-regions-can-all-be-earlier), (37) supplies a choice covering at least a $`2^{-O_A(N/t)}`$ fraction of that remainder. After greedy removal, combine with all wide choices and all transcripts, then transfer the final error by (1). This would prove the requested uniform estimate.

## What is gained and where it fails so far

By (14) the local cost is at most $`2\sqrt{j I_Q(P(U);R)}+I_Q(P(U);R)`$, taking a deterministic choice when the information is zero. In particular if $`I_Q(P(U);R)=O(\Psi_q)`$, (35) follows. The unrestricted estimate $`I_Q(P(U);R)\le\Delta\le\Psi_q/q`$ recovers only a square root of a logarithm in (37) after optimizing (14).

**A concrete failure of the information substitution.** Let $U$ be one reference bit, and on one label take $`P(U)=\{1\}`$ if the bit is one and empty otherwise, with $R$ its complement. Then $`I_Q(P(U);R)=\Delta=H_2(\Pr[U=1])`$ whereas $`\Psi_q=q\Delta`$. The ratio diverges. Yet giving the bit itself solves this local problem at cost $`\Delta`$. That cost easily fits (35).

**A sufficient correction by a short description.** Suppose a discrete variable $W$ determined by $R$ has entropy at most $`C_2(j/a+a\Psi_q)`$ and $`I_Q(P(U);R\mid W)\le C_2\Psi_q`$. Condition the union procedure (14) on $W$ with $`\lceil a\rceil`$ samples. The extra information in using the joint message consisting of $W$ and the choice is at most $`H_Q(W)`$. Drop $W$ from the final choice. The expected negative log success is bounded by the information in this message by [the normalization argument](order.md#a-union-of-conditional-copies). This proves (35) in this case, even with a changed implicit constant. Alternatively, it suffices for $W$ of this entropy to determine one common valid choice for each of its values.

Here is an example of the latter condition covering large amounts of correlation. Assume at most $`ja^{1/4}`$ positions in $U$, partitioned in advance into blocks of at most $`(\log_2 a)/48`$ bits. For each $R$ suppose the support of $`Q_{U\mid R}`$ is a Cartesian product of nonempty sets of words in these blocks, with arbitrary positive weights on its support. A restricted block excludes at least $`64^{-(\log_2 a)/48}=a^{-1/8}`$ reference mass. Let $W$ list the restricted blocks and their allowed word sets. The conditional divergence is at least the negative log probability of this product support under $Z$. Consequently the mean number $r$ of restricted blocks is at most $`a^{1/8}\Delta`$. For each description choose the union of $`P(u)`$ over **all** words in the stated product support. It avoids every $R$ giving that description.

Writing $`b_1`$ for the number of blocks, entropy subadditivity for membership indicators and concavity give
```math
 H_Q(W)\le b_1 H_2(r/b_1)+r a^{1/48}
 \le r\log_2(\mathrm e b_1/r)+r a^{1/48}.
```
The empty case costs zero. The first term on the right is $`O(j/a+r\log_2(2a))`$ because $`b_1\le ja^{1/4}`$ and $`x\log_2(1/x)`$ is bounded above for positive $x$, applied at $`x=ra/j`$. As $`\Delta\le\log_2(2a)\Psi_q`$, this fits (35). This example assumes exact product **support**, not independence of the weights. It does not supply that hypothesis for a general posterior after conditioning on passing, still less after each greedy removal.
