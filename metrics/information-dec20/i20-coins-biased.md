# Biased ternary erasures and the price of report randomness

**COINS · i20-coins-biased · seat 2 · 20 December 2026.** This finishes the biased-mask test of the [fair protocol](i20-coins.md) at `607209c83`. The useful operation for general channels is to give the analyst a more informative observation that can be degraded to the decoder's actual one.

## Exact rates

Alice knows the entire ternary word $x$ and sends one fixed-length message. She never sees the mask. Bob receives independent erasures with probability $`q\in[1/2,1]`$ and sees the remaining letters. They may use private coins and an independent uniform seed. The target report is uniform on the $`2^n`$ words differing everywhere from $x$. Average the report over mask and coins, then take worst-input TV. The seed is available before encoding and the report must work without knowing a later question.

Write $`d=\log_2(3/2)`$ and let $h$ be binary entropy in bits. With shared seed rate at most $s$, the infimum message rate for vanishing error is

```math
\boxed{R(s)=qd+\max\{0,1-h(q)-s\}.}
```

In particular the private excess over $`qd`$ and the minimum seed rate at message rate $`qd`$ are both $`1-h(q)`$. These refer to different budgets. Taking the length limit first and then $`q=1/2+\eta`$ with $`\eta\downarrow0`$, the private excess is $`2\eta^2/\ln 2+O(\eta^4)`$ by Taylor expansion.

## A more informative mask

Use uniform input $X$, message $J$, seed $C$, actual reveal set $A$ and report $Z$. Put $`r=1-q`$, $`t=2r`$ and $`j=H(J\mid X,C)/n`$. Generate an independent set $T$ with site probability $t$, then keep each site in $T$ independently with probability one half to generate $A$. Only the actual reveals reach Bob. Given $`X,J,C,A`$, the report is independent of $T$. The entropy cost of revealing the extension in a report bound is at most

```math
I(Z;T\mid X,J,C)\le I(A;T)=n(h(q)-t).
```

With vanishing error the report is valid except with probability $`o(1)`$, and $`H(Z\mid X)\ge n-o(n)`$ by coupling to the uniform valid report. Given the actual reveals and message and seed, the report is independent of the hidden input letters. Therefore $`H(X\mid J,C,A,X_A)`$ is unchanged by adding $Z$. Adjoin $T$ as well, which is conditionally independent given $`J,C,A,X_A`$ of the pair $`X,Z`$. The extra letters on $`T\setminus A`$ cost at most $`nr+o(n)`$ bits because $Z$ excludes one letter per site on validity. The error term follows by including a block validity indicator and allowing all three letters on failure.

Let $`U=(J,C,T,X_T)`$ and put

```math
P=\frac1n\sum_i\Pr(i\notin T)H(X_i\mid U,i\notin T),\qquad V=\frac1n\sum_i\Pr(i\notin T)H(Z_i\mid U,i\notin T).
```

Zero-weight terms are zero. Subadditivity on the remaining sites bounds the input entropy by $`n(r+P)+o(n)`$. The lower bound on this same entropy is $`n(q(1+d)-R+j)`$, since the mask is unknown to Alice, the reveals cost at most $`nr\log_2 3`$ and $`I(X;J\mid C)\le n(R-j)`$. Thus

```math
R\ge q(1+d)+j-r-P-o(1).
```

Given $U$, the decoder can be run by thinning the known letters and using independent coins. Hence $`X_i,Z_i`$ are conditionally independent off $T$. The conditional marginal laws have mean dot product tending to zero. On zero dot product the two supports are disjoint, and the product of their sizes is at most two. Compactness of the two probability simplices gives a uniformly vanishing entropy-sum error at small dot product. Markov's inequality handles the rest. Consequently

```math
P+V\le1-t+o(1),\qquad R\ge qd+j+V-o(1).
```

For the report, reveal $`C,J`$ given $X$ at cost at most $`n(s+j)`$. Apply the information bound for $T$. The sites inside $T$ then cost at most $`nt+o(n)`$ by validity. Outside, dropping the extra input letters from conditioning costs at most the use of $`nV`$ as an entropy upper bound. Therefore

```math
1\le s+j+h(q)-t+t+V+o(1).
```

Combining proves both inequalities on $R$. This allows arbitrary dependence between mask and report. The choice $`t=2r`$ makes thinning fair, so its conditional entropy pays exactly the entropy bound inside the extension.

## Attainment with all fields charged

Use the [first-hit label protocol](i20-coins.md#a-finite-code-with-no-shared-coins) with label rate just above $`qd`$. The mask now has a binomial blank count with parameter $q$. The same finite ordering calculation and concentration give vanishing mean disagreement. In the ideal response, use the first valid auxiliary on blanks and the other valid letter on reveals. For fixed input and random table the ideal auxiliary is uniform over valid words. Its conditional response channel on these two-letter alphabets has rows $`(q,1-q)`$ up to permutation, so the mean response is uniform. The information density is a sum of independent terms with mean per site $`1-h(q)`$.

Use a uniform index among $N$ independent tables at rate just above this mean. The [truncated density argument](i20-coins-four.md#upper-bound-by-randomizing-the-table-index) applies directly. At a threshold $`2^{nb}`$ with $`1-h(q)\lt b\lt(\log_2 N)/n`$ and fixed slack, the expected discarded mass vanishes by the law of large numbers. At each report the truncated density has second moment at most $`2^{nb}`$ since the full mean is one. The averaged density has standard deviation at most $`\sqrt{2^{nb}/N}`$. Coupling to successful decoding gives vanishing expected TV for every input. Changing one table changes TV by at most $`1/N`$. Bounded differences and a union bound over $`3^n`$ inputs fix a single list, since $N$ is exponential for fixed positive slack.

Take the index bits from the seed first, sending every missing bit as part of the message in addition to the label. Let slack decrease after the length limit. This proves the stated rates. At the fair endpoint the original deterministic construction also suffices.

## Verification and boundary

[Lean](i20-coins-biased.lean) checks `BiasedTernary.pay` and `split` with `propext`, `Classical.choice` and `Quot.sound`. [Python](i20-coins-biased.py) checks 1,134 masks and as many target words under exact rational laws, and 12 disjoint support pairs. The entropy and coding arguments are handwritten. Independent verification and priority are open. This does not give a coding formula for arbitrary finite channels.

```sh
python3.13 -B metrics/information-dec20/i20-coins-biased.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-biased.lean)
```
