# One Gaussian cutoff for the four-label message and seed budgets

**COINS · i20-coins-critical · seat 2 · 20 December 2026.** The converse uses the signed shift inequality from the [private coefficient proof](i20-coins-coefficient.md) at `1dca85885`. The construction uses the [first-hit protocol](i20-coins-four.md#upper-bound-by-randomizing-the-table-index) at `e6d0c875a` with joint truncation and the overload estimate transferred by SYNTH (`i20-synth-critical`). The supervisor also identified the optimal split of the two budgets.

## Statement

Alice sees any word of length $n$ on four letters. Bob sees its independently erased copy with blank probability $`q=2/3`$ and reveal probability $`r=1/3`$. Alice never sees the mask. They have independent private randomness and a shared uniform seed of fixed bit length $`C_n`$. Alice sends one fixed-length message of $`B_n`$ bits. The report target is uniform over words differing from the input everywhere. Average over mask and coins before taking TV, then maximize over inputs. Write $`S_n`$ for the optimal minimum report overlap, one minus this optimal error.

Put $`d=\log_2(4/3)`$ and $`\sigma=\sqrt{rq}`$. At the [critical shared seed](i20-coins-seed.md), perturb both budgets by square-root terms,

```math
B_n=nqd+a\sqrt n+o(\sqrt n),\qquad C_n=n/3+s\sqrt n+o(\sqrt n).
```

For all fixed real $a,s$, with standard normal CDF $`\Phi`$,

```math
\boxed{\lim_{n\to\infty} S_n =\Phi\left(\frac1\sigma\min\left\{\frac a d,\frac{a+s}{2+d}\right\}\right).}
```

Equivalently the limiting error is at most $`\epsilon\in(0,1)`$ exactly when, for $`t_\epsilon=\sigma\Phi^{-1}(1-\epsilon)`$,

```math
a\ge d\,t_\epsilon,\qquad a+s\ge(2+d)t_\epsilon.
```

Both constraints track the same random blank count $K$. Treating them as independent Gaussian tests would give the wrong limit. The [ternary comparison](i20-coins.md) has only the communication cutoff because a fair mask can choose the entire report from a fixed valid auxiliary.

## Converse at the two cutoffs

A uniform input suffices. For fixed mask, revealed letters and shared and decoder coins, at most $`2^{B_n}`$ candidate reports are possible before the message arrives. Each is valid with probability at most $`2^{-dK}`$ over the remaining uniform input letters. The validity union bound $`\mathbb E\min(1,2^{B_n-dK})`$ therefore gives limiting upper bound $`\Phi(a/(d\sigma))`$ by the binomial central limit theorem, even with encoder randomness.

For the sum constraint, Alice samples the seed and sends it along with the original message. This gives an equivalent private protocol with rate

```math
R_n=(B_n+C_n)/n=R_*+(a+s)/\sqrt n+o(n^{-1/2}), \qquad R_*=qd+1/3.
```

Write $`P_0`$ for its full law with uniform input, and $`Q_*`$ for the ideal input-report law. Lift the common mass $`\min(P_0(x,z),Q_*(x,z))`$ to all variables using the actual conditional law given the pair. Call this subprobability measure $H$. Its total mass is the mean report overlap. It is dominated by $`P_0`$ on all variables and by $`Q_*`$ on the pair. This construction does not assume any target mask coupling.

Fix $`\tau\gt0`$, put $`t=(a+s)/(2+d)`$ and restrict $H$ to

```math
K\ge nq+(t+\tau)\sqrt n.
```

The mass $`\beta_n`$ of this restriction must tend to zero. Otherwise pass to a subsequence with mass bounded below and normalize the restricted measure to a law $Q$. The conditional distribution of the mask given the pair can change in this operation. Both domination bounds survive with factor $`1/\beta_n`$, so the full divergence to $`P_0`$ and the pair divergence to $`Q_*`$ are at most $`n\kappa_n=-\log_2\beta_n=O(1)`$. Validity holds with probability one. The binomial limit and full domination before normalization bound $`\beta_n`$ away from one as well.

**Applicability of the signed shift bound.** The [coefficient argument](i20-coins-coefficient.md#tilted-protocol-and-two-masks) uses precisely these two divergence bounds and validity. The [mask transport](i20-coins-exponent.md#a-coupled-pair-of-masks) generates the new conditional mask probabilities and resamples the report from its new conditional law. Its information penalty follows from the full divergence to the private protocol. No later step needs the original conditional mask law given the pair. The proof of saturation uses $`R_n\to R_*`$ and permits either sign of the offset. Use its [first, signed inequality](i20-coins-coefficient.md#matching-the-paid-table-tilt) before replacing the mean shift by a divergence bound. With $`\mu_n=q-\mathbb E_Q K/n`$, it gives

```math
R_*-R_n\le(2+d)\mu_n+o(\sqrt{\kappa_n}) \le-(2+d)(t+\tau)/\sqrt n+o(n^{-1/2}).
```

This contradicts the chosen budgets. The mass of $H$ outside that tail is at most the actual probability of the complementary event by full domination. Hence mean overlap has limiting upper bound $`\Phi((t+\tau)/\sigma)`$. Send $`\tau\downarrow0`$ and combine with the first cutoff.

## Joint retention for achievability

Spend $p$ message bits on a uniform random supplement to the shared seed. Use the resulting $`N=2^{C_n+p}`$ possible indices to select a table from a fixed list. The remaining bits send one of $`m=2^{B_n-p}`$ labels. These are the only message fields. We first generate the tables independently by randomly permuting all pairs of a candidate word and a label.

For fixed input $x$, Alice takes the first valid pair in the selected table. Call its word $U$. Bob takes the first pair with the transmitted label avoiding all revealed letters. He uses its letters on blanks and chooses uniformly among the two other valid letters on each reveal. Under a random table $U$ is uniform on the valid words. For any mask with $k$ blanks, agreement on the auxiliary has probability

```math
p_m(k)=\frac{m}{m-1+(4/3)^k}.
```

This is the [finite ordering count](i20-coins-four.md#upper-bound-by-randomizing-the-table-index). It holds conditional on any fixed valid $U$ by symmetry of the remaining three letters at each site.

Take the integer cutoff

```math
k_0=\left\lfloor\min\{(\log_2 m)/d,(n+\log_2 N)/2\}\right\rfloor.
```

For each table keep only the subprobability on which Bob agrees and $`K\le k_0`$. This is used only to lower bound overlap. For a fixed valid report $z$, the ideal response using $U$ can give $z$ only for the mask whose blanks are exactly the matches of $U$ and $z$. Its likelihood ratio to the uniform target is $`2^{2k-n}`$ if there are $k$ matches. Under a uniform $U$ the count is binomial with parameter $`1/3`$. Multiplying that mass function by the likelihood ratio gives exactly $`K\sim\mathrm{Binom}(n,2/3)`$. Thus the retained density at $z$ of one random table has first and second moments

```math
\mu=\mathbb E[p_m(K)\mathbf1_{\{K\le k_0\}}], \qquad v=\mathbb E[p_m(K)2^{2K-n}\mathbf1_{\{K\le k_0\}}].
```

This joint restriction includes the decoder agreement event inside the density calculation. [Cuff, Theorem 2](https://arxiv.org/pdf/1605.06396#page=3) concerns the ideal random codebook output. Its guarantee alone would not price disagreement with the auxiliary. The joint step and the following fixed-error refinement were supplied by SYNTH.

Average the retained density over $N$ independent tables to give $D$. Its variance is $`(v-\mu^2)/N`$. Since $`2^{2k_0-n}\le N`$ and the weights to the left decrease geometrically by a factor four,

```math
v/N\le(4/3)\max_k\Pr(K=k)=O(n^{-1/2}).
```

For $`\mu\lt1`$ use $`(D-1)_+\le(D-\mu)^2/(4(1-\mu))`$, which follows by squaring. The actual overlap is at least the target average of $`\min(D,1)`$. Its expectation over table lists is therefore at least

```math
\mu-\frac{v-\mu^2}{4N(1-\mu)}.
```

Also $`\mu=\Pr(K\le k_0)+O(n^{-1/2})`$ by summing $`1-p_m(k)\le2^{d(k-k_0)}`$ on the retained side. Thus for any bounded normalized cutoff $`(k_0-nq)/\sqrt n`$ the loss is $`O(n^{-1/2})`$. The binomial normal approximation keeps $`1-\mu`$ bounded away from zero in this range.

**Uniformity over inputs.** Changing one table changes actual overlap by at most $`1/N`$. Bounded differences and a union bound over $`4^n`$ inputs give probability at most $`4^n\exp(-2N/n^2)`$ of some overlap falling more than $`1/n`$ below its expectation. The number of tables is exponential. Fix one successful list as part of the code. This avoids sending an additional list index and uses no free run-time randomness.

## Allocating the bits

For $`p=u\sqrt n+O(1)`$ with $`u\ge0`$ the limiting normalized cutoff is $`\min((a-u)/d,(s+u)/2)`$. Its maximum is $`t=\min(a/d,(a+s)/(2+d))`$, achieved with $`u=\max(0,2t-s)`$. Integer rounding changes the cutoff by a bounded amount. This proves achievability by the binomial central limit theorem.

For fixed $`0\lt\epsilon\lt1`$, a constant number of additional message bits suffices at the normal boundary. Choose $`k=\lceil nq+t_\epsilon\sqrt n+C\rceil`$ and budget at least $`\lceil dk\rceil`$ label bits and $`2k-n`$ total index bits. Pay any index deficit from the message. Retain only up to $k$ even if more bits are available. Berry–Esseen bounds the binomial CDF error by a constant times $`n^{-1/2}`$. The geometric and variance losses above are of the same order with constants uniform in a fixed neighborhood of $`t_\epsilon`$. Since the normal density there is positive, a sufficiently large constant $C$ gives overlap at least $`1-\epsilon`$ for all large $n$. This sufficiency applies at rounded normal budgets. Arbitrary unspecified $`o(\sqrt n)`$ deficits need not be bounded. The converse here establishes the second-order limit only.

## Verification

[Python](i20-coins-critical.py) checks both retained moments for every valid one-letter input-report pair, all 40,320 table orders with two labels and both cutoffs. It tests 2,108 integer budgets through length 17. [Lean](i20-coins-critical.lean) checks `CriticalSeed.paid`, `CriticalSeed.overload` and `CriticalSeed.tail` with `propext`, `Classical.choice` and `Quot.sound`. The probability, change-of-measure transfer and asymptotic arguments are handwritten. Independent verification of the first-order private rate does not cover these refinements. Priority remains open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-critical.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-critical.lean)
```
