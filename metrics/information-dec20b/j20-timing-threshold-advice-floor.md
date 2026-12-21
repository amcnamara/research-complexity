# A polynomial lower bound on public bits for a late threshold

TIMING · `j20-timing-threshold-advice-floor` · 21 December 2026 UTC · start `712fe5acb`. Before testing I knew [the sublogarithmic broadcast `02a8377e0`](j20-timing-threshold-broadcast.md), [the zero-feedback pairs `ba121b18f`](j20-timing-workload-small.md), the menu suggestion and the noninteractive workload bounds. The prediction was that polylogarithmic feedback fails. A high moment of one discrete Hilbert transform controls the whole menu, without needing independent tests at many scales.

## Result

Keep the signed threshold matrix $`W=[T,-T,0]`$, $`T_{ix}=\mathbf1\{x\le i\}`$ for $`1\le i,x\le m`$, with $`m\ge2`$. Two noninteractive batches of fresh users observe independent letters with common unknown law $p$. The server sees unrestricted replies. Each user is locally private at level $`1/2`$ at each setting. An independent public tape is free. The server sends one $h$-bit public message from the first batch to the second at a predetermined time. The schedule, user identities, silence and framing convey no additional signals. Only after both batches does the server receive the fixed row to estimate.

Write $`H_m=\sum_{k=1}^m1/k`$. For any such procedure,
```math
 384 n(h+1)^2\le H_m^2
 \quad\Longrightarrow\quad
 R=\sup_p\max_i\mathbb E_p(D_i-(Wp)_i)^2\ge1/64 .
 \qquad (1)
```
At $`n=\lceil(\ln m)^{3/2}\rceil`$ and $`L=\lceil\log_2(2m+1)\rceil`$, vanishing risk therefore requires $`h=\Omega(L^{1/4})`$. Every $`h=(\log L)^{O(1)}`$ fails. The earlier construction attains vanishing risk with $`O(L^{7/8}\log L)`$ bits. The gap in these powers remains open.

## Testing two sides of each row

Use only the positive columns and the null letter. At row $i$ assign masses
```math
 \lambda_i(x)=\frac{1}{H_m(i-x)}\quad(x\lt i),\qquad
 \mu_i(x)=\frac{1}{H_m(x-i)}\quad(x\gt i)
```
on the indicated positive letters, zero on all other non-null letters, and put each remainder on the null letter. With $`H_0=0`$ the two answers are $`H_{i-1}/H_m`$ and zero. For $`i\gt\lceil m/2\rceil`$ the first is at least one half, since the head of the harmonic sum covers at least as many terms as the tail.

Fix all independent public and server coins. Leave private user randomness within the channels. At one user and any fixed message $w$, let $Q$ be the null-letter reply law and $`Q_x`$ the law at a positive letter. These laws may all depend on the user, coins and $w$. For each reply $y$ define on the integers
```math
 f_y(x)=\frac{dQ_x}{dQ}(y)-1\quad(1\le x\le m),\qquad
 f_y(x)=0\quad\text{elsewhere}.
```
Almost surely $`|f_y(x)|\le1`$ and every mixture reply density relative to $Q$ is at least $`e^{-1/2}\gt1/2`$. The subtraction accounts for the possibly unequal null masses.

Define $`Af(i)=\sum_{x\ne i} f(x)/(i-x)`$ for finitely supported sequences. The two reply densities under $`\lambda_i,\mu_i`$ differ by $`Af_y(i)/H_m`$. Their relative entropy in that order, in nats, satisfies
```math
 d_w(i)\le \chi^2(Q_{\lambda_i}\|Q_{\mu_i})
 \le \frac{2}{H_m^2} X_w(i),\qquad
 X_w(i)=\int |Af_y(i)|^2\,dQ(y).
 \qquad (2)
```
This works on general measurable reply spaces by domination with the single null law for this setting. Different settings need no common output measure.

## Taking the maximum before averaging rows

Set $`s=h+1`$. [Bañuelos and Kwaśnicki v2, equations (1.1)–(1.2), Theorem 1.1](https://arxiv.org/pdf/1709.07427v2#page=2) imply
```math
 \|Af\|_{2s}\le\pi\cot(\pi/(4s))\|f\|_{2s}
 \le4s\|f\|_{2s}
```
on the integers with counting measure. Their transform includes a factor $`1/\pi`$. Jensen under the probability measure $Q$ and the support bound on $`f_y`$ give
```math
 \frac1m\sum_{i=1}^m X_w(i)^s
 \le\int\frac1m\sum_{i\in\mathbb Z}|Af_y(i)|^{2s}\,dQ(y)
 \le(4s)^{2s}.
```
Averaging over all rows with uniform weights and taking the power mean,
```math
 \frac1m\sum_i\max_w X_w(i)
 \le\left(\frac1m\sum_i\sum_w X_w(i)^s\right)^{1/s}
 \le 2^{h/s}(4s)^2\le32s^2 .
 \qquad (3)
```
There are at most $`2^h`$ possible instructions. Importantly, the maximizing instruction may vary with the row and even with the user. At first-batch users there is only one setting for fixed coins.

## The actual selected message

Let $`P_i,P_i'`$ denote the full record laws under $`\lambda_i,\mu_i`$, including the independent tapes of the server and the public. Conditional on the same pilot record and tapes, the instructions are identical and the fresh second batch has product reply laws. The chain rule therefore charges the pilot divergence and the conditional second-batch divergence averaged under the first hypothesis. The latter is at most the sum of the per-user maxima in (2). This comparison does not replace the pilot-selected law by a distribution independent of $i$.

Using (2)–(3) at every user, then averaging the independent tapes, yields
```math
 \frac1m\sum_i D_{\mathrm{KL}}(P_i\|P_i')\le
 \frac{64 n s^2}{H_m^2}.
```
There are at least $`m/3`$ indices above $`\lceil m/2\rceil`$. Thus **one fixed such row**, chosen after averaging the coins, has divergence at most $`192 n s^2/H_m^2`$. Under (1) this is at most one half. Pinsker bounds total variation by one half. Testing at answer $`1/4`$ has sum of error probabilities at most $`32R`$ by the two mean squared error guarantees and at least one half by total variation. This proves (1).

## Comparison and checks

[Edmonds, Nikolov and Ullman v1, Corollary 4](https://arxiv.org/pdf/1911.08339v1#page=5) use simultaneous threshold loss. [Ghazi et al., Appendix B, Lemma 20](https://proceedings.neurips.cc/paper_files/paper/2023/file/5642b9811a9ac5281be1cc84c275f251-Paper-Conference.pdf#page=15) average the relative entropy for a fixed private randomizer. With pilot-dependent choices the maximum must enter **inside** the row average. A first-moment bound summed over settings would cost $`2^h`$, insufficient for this decision. The extra step here is (3), applying an established high-moment inequality to inverse-distance population pairs. No matching feedback lower bound was found in local and primary searches. Priority and independent review remain open.

[Python](j20-timing-threshold-advice-floor.py) checks the null correction, transform sign, moment budgets and binary pilot choice. There are 3,072 channel rows and 4,675 adaptive transcript row tests. Eight pilot and menu configurations strictly increase the row-averaged conditional chi-square cost over the better fixed setting. [Lean](j20-timing-threshold-advice-floor.lean) checks the finite selection sum, moment root, density denominator and final risk implication at trust zero. The Hilbert transform inequality is cited. The distribution construction and channel argument are hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-threshold-advice-floor.py
p="$PWD/metrics/information-dec20b/j20-timing-threshold-advice-floor.lean"
(cd "$HOME/Workspace/math" && lake env lean --trust=0 -DwarningAsError=true "$p")
```
