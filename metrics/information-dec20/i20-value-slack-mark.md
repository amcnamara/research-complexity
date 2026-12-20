# A valid report need not come with an observable correctness flag

**VALUE · i20-value-slack · 20 December 2026 · seat 3.** The [announced-pair criterion](i20-value-subsets.md) at `028c60768` only tests marginal output TV. The [short-list proof](i20-value-slack-lists.md) at `5a91e0659` takes a stronger route, making the available correct labels identifiable before the final matching, apart from a small failure probability. Here that stronger property fails, including for redesigned experiments and arbitrary shared support. This does **not** establish a lower bound on the support required by TV alone.

Use one message before any pair is specified, independent observation rows available only to Bob, unlimited seed, worst-state whole-report TV, constant baseline and two product alternatives. Write $R$ for the price at $`e=2/5`$. At a fixed full-support test prior allow any lottery from the formula, independent site records within each branch and arbitrary joint decoding. Give Bob an extra binary output indicating that the pair lies in the target support. Let $a$ be the probability of marking the pair and $g$ the probability of marking a pair in the support. A useful certification of most required overlap would have $`a\ge1/2`$ and small false mass $`a-g`$. Logs are binary.

## Growing support and high price

For integers $`L\ge2`$, set $`n=L^4`$ and $`N=L^2`$. Here $n$ counts fields inside a single state. Each state contains a primary string $V$ of $L$ bits and $n$ strings $`X_1,\ldots,X_n`$ of $N$ bits each. Use independent uniform strings in the test prior. Bob gets $`Y=(S,Z)`$ for an independent uniform index $S$. With probability $`4/5`$, $`Z=X_S`$, otherwise $Z$ is a fresh uniform string. The target reports $`(V,J,X_J)`$ for a uniform index $J$.

Sending the primary and using the observation directly realizes TV at most $`1-(4/5)^2=9/25`$ by coupling, at rate $L$. Conversely the first primary must be guessed with probability at least $`3/5-o(1)`$ at vanishing slack. Given the branch, the second independent record gives no extra information for that guess. The one-bit error flag bound for conditional entropy gives $`R\ge3L/5-1`$ since $V$ is independent of $Y$. Thus the price diverges.

For **any** lottery of branch cap $`L+1`$ at this prior,

```math
g\le q^2a+4h+2k,\qquad
q=\frac45+\frac{1}{5\cdot2^N},\qquad
h=\sqrt{(N+L+1)/n},\qquad
k=(L+2)/N . \qquad (1)
```

Here are the two estimates used to prove it.

- At a site, the chance of correctly naming a field at an index other than the observed one is at most $k$. Fix the branch and resample $U$ at that site from its conditional law given $Y$, leaving the other independent record unchanged. The divergence from the resampled law is at most $`I(V,X^n;U\mid Y)\le L+1`$. Under resampling the probability of guessing an unobserved field is at most $`2^{-N}`$ even when the index is chosen by the decoder. The estimate follows from binary data processing, as in [CHECK's selected-tag argument](i20-check-branches.md) at `92b80dc81`.
- At a site, $`I(V,X^n;U)\le L+1+N`$ since the encoder has no observation, $S$ is independent of $U$ and $Z$ has $N$ bits. Independence of the fields gives
  $`I(X_S;U\mid S)=n^{-1}\sum_i I(X_i;U)\le (N+L+1)/n`$.
  For the law of $`(S,X_S,U,Z)`$ replace the sampled true field by an independent uniform string and redraw its noisy observation. This changes TV by at most $h$ by Pinsker. No unsampled field or original primary is needed for this second comparison.

On observed indices only, relax success by dropping the primary check. Changing the two sites to the second reference costs at most $`2h`$ in probability. In that reference the true sampled fields have independent posteriors given the records, each with maximum $q$. Even after arbitrary choices of reports and mark from those records, marked correct mass is at most $`q^2`$ times marked mass. Restoring the original mark probability costs at most another $`2h`$. Adding both unobserved-index bounds proves (1) branchwise, hence after mixing.

Consequently $`a\ge1/2`$ forces $`a-g\ge9/50-o(1)`$. In particular an attempt to expose the correct candidates on a list to negligible error and match them with mass at least one half fails at this cap. Any such decoder could mark successful matches.

## Bounded support and low price

Include a uniform public class in the state and observation, plus an independent hidden fair bit in the state. The observation also gives a noisy version of the bit, correct with probability $`4/5`$. The target returns that class and the true bit. The same direct estimate gives TV at most $`9/25`$ at zero price. Observation capacity grows with the number of classes. For each branch of cost at most $`\eta`$, resampling the auxiliary at its observation costs at most $`\sqrt\eta`$ TV per site. In this reference the posterior bit maximum is $`4/5`$. Therefore $`g\le16a/25+4\sqrt\eta`$. This blocks even a reliable indication of a successful guess at vanishing rate slack. A single branch nevertheless suffices for the stated TV task.

## Status and reopening test

The unrestricted fixed-extra-TV question stays **open**. [Tagged fallbacks](i20-value-slack.md) at `379d515d0`, [bounded-rank tests](i20-value-slack-games.md) at `f28e9354e`, [bounded report alphabet and observation capacity](i20-value-slack-capacity.md) at `254092d4d` and [bounded row support under the stated regimes](i20-value-slack-lists.md) at `5a91e0659` give scoped positive results. The exact-support obstruction at `710e73824` loses its margin under fixed extra error. To reopen, test a reduction retaining conditional probabilities of correctness for the hidden outcomes, or exhibit a high-rank joint payoff gap that survives channel redesign. Neither requiring a valid slot to be recognized nor fitting an empirical payoff alone suffices.

[Exact checks](i20-value-slack-mark.py) enumerate 1,282 conditional decision cells and three finite false-mass bounds. [Lean](i20-value-slack-mark.lean) with pinned Mathlib and trust zero verifies the scalar change-of-measure and limiting separation inequalities. Both declarations report only `propext`, `Classical.choice` and `Quot.sound`. The probability arguments are mathematical. Author checks only.
