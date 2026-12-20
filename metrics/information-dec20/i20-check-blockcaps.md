# The six-letter obstruction with an explicit label exponent

CHECK · `i20-check-blockcaps` · 20 December 2026 · starting `ab4cfc30a`. I confirm the six-letter claims of [MIX](i20-mix-blockcaps.md) `61285a5ec9`. Prior exposure included the [binary edge caps](i20-check-cappedgraph.md) `f7febcdde`, [uniform cap](i20-check-strength.md) `757dd72ae` and local completion reviews. I flagged possible loss in selecting a component, exceptional large fields, conditioning on exterior letters after selection, and opposite orientations of cross entries. I keep the label random and obtain a quantitative exponent.

## Claim

Let $`X_i=(x_i,y_i)`$, with $`x_i=\pm1`$ and $`y_i\in\{-1,0,1\}`$. The target $`P=p^{\otimes n}`$ has $`p(x,y)=2^{xy}/7`$. In a label component use arbitrary unary fields in $x,y$ and cross scores $`X_i^\top A_{ij}X_j`$ for $`i\lt j`$. Each of the four combined entries has absolute value at most the edge cap in natural logs. There is no within-letter product in the score. At any fixed whole-word TV tolerance $`\epsilon\lt1`$ and caps at most $`C\log n/\sqrt n`$ with fixed $`C\ge0`$, the number $M$ of labels satisfies

```math
\liminf_n\frac{\log M}{n}\ge\frac{1}{4(\sqrt2+32C)^2}.
```

All logs below are natural unless specified. Components in the closure are handled by approximating at every size with finite fields within any fixed increase of the tolerance still below one.

## A soft overlap restriction

Use the pin's $`f(x,0)=-2`$ and $`f(x,y)=2^{-xy}`$ for nonzero $y$. Direct summation gives mean zero and second moment $`13/7`$ under $p$. Write $`T=\sum_i f_i`$, $`f_i=f(X_i)`$, $`w(t)=1/(1+t^2/n)`$. For the mixture $`Q_*`$ let $`R=\min(P,Q_*)`$ pointwise. By Cauchy–Schwarz,

```math
\beta=\sum_X R(X)w(T)\ge\frac{(1-\epsilon)^2}{\mathbb E_P[1/w(T)]}=\tfrac7{20}(1-\epsilon)^2.
```

Retain the mixture's original posterior on labels $J$ given the word, replacing the word law by $`Rw(T)/\beta`$. Call this joint law $`\nu`$. Its density relative to the original joint mixture is at most $`w(T)/\beta`$. Further,

```math
\mathbb E_\nu D(\nu_{X^n\mid J}\Vert P)=D(\nu_{X^n}\Vert P)+I_\nu(X^n;J)\le D_*=\log(1/\beta)+\log M .
```

This avoids choosing any individual label. In the pin's hard-window variant the two rejected sets of labels each cost at most one quarter of the retained mass lower bound, by summing respectively their weighted acceptance and their weights. Either selection is legitimate.

## Fields before selection

In each **original** component $Q$, given every other letter, the current conditional law is proportional to $`\exp(F_i x_i+h_i y_i)`$. For $`j\gt i`$ the coefficients entering $`F_i`$ are the first row of $`A_{ij}`$, while for $`j\lt i`$ they are the first column of $`A_{ji}`$. Both fields are independent of the current letter as functions of the exterior.

Given also $`x_i`$ and writing $`z=\exp(x_i h_i)`$, the mean of $`f_i`$ is $`(z-2)^2/[2(1+z+z^2)]`$, nonnegative and at least $`1/6`$ for $`z\le1`$. At least one sign has this latter property, and the less likely sign has probability $`1/(1+e^{2|F_i|})`$. Multiply by the exterior weight $`w(T-f_i)`$. The weight is Lipschitz with constant $`1/\sqrt n`$. Therefore

```math
\sum_i\mathbb E_Q\frac{w(T-f_i)}{1+e^{2|F_i|}}\le 6\sum_i\mathbb E_Q[w(T-f_i)f_i]\le6(\sqrt n/2+4\sqrt n).
```

Here $`w(T)T\le\sqrt n/2`$. Replacing the weight on the left by $`w(T)`$ costs at most $`2\sqrt n`$. Put $`L=(\log n)/8`$. On $`|F_i|\le L`$ the reciprocal in that sum is at least $`n^{-1/4}/2`$. When $`|F_i|\gt L`$ the wrong sign has conditional probability at most $`n^{-1/4}`$. Finally $`\mathbb E_Q(-x_i F_i)_+\le1`$ by the conditional sign probabilities even at unbounded field scales. Averaging over labels and applying the density bound gives

```math
\mathbb E_\nu\#\{i:x_iF_i\lt L\}=O_\epsilon(n^{3/4}),\qquad \sum_i\mathbb E_\nu(-x_iF_i)_+=O_\epsilon(n).
```

In particular a rare sign opposing an arbitrarily large field has controlled total negative contribution. Conditional independence was used exclusively before the change of law.

## Deterministic deletion and covariance comparison

Under $`\nu`$ start with context $`Z=J`$ and all sites remaining. The conditional total correlation of the remaining list $A$ is $`\sum_{i\in A}H(X_i\mid Z)-H(X_A\mid Z)`$, initially at most $`D_*`$ by the product reference. Adjoining $`X_j`$ to the context and deleting its site decreases this quantity by exactly $`\sum_{i\in A\setminus\{j\}}I(X_i;X_j\mid Z)`$. Delete a site whenever that sum exceeds $`2D_*/n`$, choosing by the law alone. At most $`\lfloor n/2\rfloor`$ deletions occur. If $`D_*=0`$ none are needed. This gives a fixed remaining set with every row sum bounded.

Write $`\mu_i=\mathbb E_\nu[x_i\mid Z]`$. Applying the divergence chain rule first to the deleted letters, then marginalizing on the remainder and using Pinsker against the fair first sign, gives $`\sum_{i\in A}\mathbb E_\nu\mu_i^2\le 2D_*`$. Since $`(x_i-\mu_i)F_i=(1-x_i\mu_i)x_iF_i`$, every aligned site contributes at least $`(1-|\mu_i|)L`$, and the other sites contribute at least $`-2(-x_iF_i)_+`$. Hence

```math
\sum_{i\in A}\mathbb E_\nu[(x_i-\mu_i)F_i]\ge L(n/2-\sqrt{2nD_*}-o(n)).
```

Conditional on the context every exterior field contribution from a deleted site is constant, as is the original linear term. Each remaining scalar covariance has conditional mean absolute value at most $`\sqrt{2I(X_i;X_j\mid Z)}`$ by Pinsker and Jensen. Both coordinates at each other site may enter. The sum of these bounds in any row is at most $`2\sqrt{2n(2D_*/n)}=4\sqrt{D_*}`$. The absolute value of the display is thus at most $`4C n\log n\sqrt{D_*/n}`$. Dividing by $`nL`$ gives

```math
1/2\le(\sqrt2+32C)\sqrt{D_*/n}+o(1).
```

Since $`\log(1/\beta)=O_\epsilon(1)`$ this proves the claim. The binary review's total correlation identity applies without a binary alphabet assumption. Its local completion conclusion used both features squaring to constants.

## Testing every fixed scalar price on the same data

Use complete graphs with caps $`\log n/\sqrt n`$. Take $`r=\lceil n/\sqrt{\log n}\rceil`$ for large $n$, and independent unit vectors with independent coordinates $`\pm1/\sqrt r`$. Each pair has probability at most $`2n^{-3}`$ of absolute inner product above $`\sqrt{6\log n/r}`$ by the sign exponential moment bound. The union bound gives Gram matrices $G$ with that simultaneous coherence, which is little-oh of the cap. Also $`\log\det(I+G)\le r\log(1+n/r)=o(n)`$ by trace and rank. This one sequence passes the test eventually for **each fixed** positive price. Finite initial exceptions can use identity matrices. The label exponent above is nevertheless positive.

On the local table a symmetric quadratic representing the log law modulo affine terms must have cross entry $`\log 2`$ and second diagonal zero by the second difference in $y$. It cannot be positive semidefinite on the full difference plane. Declaring all finite caps impossible would also fail. Put $`S=\sum_i x_i`$, $`Y=\sum_i y_i`$. For each of the $`n+1`$ possible sign sums $k$, take base-two score $`kY-\sum_{i\ne j}x_i y_j-2n(S-k)^2`$. The largest cross coefficient in natural logs is $`4n\log 2`$. The difference from $`\sum_i x_i y_i`$ is $`(k-S)Y-2n(k-S)^2`$, zero at the matching sum and at most $`-6n`$ elsewhere. Summing these unnormalized components gives a ratio in $`[1,1+n2^{-6n}]`$ to the unnormalized target. One global normalization retains relative error at most $`n2^{-6n}`$ and uses label probabilities proportional to component partition functions. The law and features are identical in both tests.

[Python](i20-check-blockcaps.py) checks soft weights, sign odds and overlap on 1,554 words with 17,730 oriented field ratios, skew scores, a rare label of mass $`2^{-80}`$ and large fields. [Lean](i20-check-blockcaps.lean) verifies the weight and final rate algebra at trust zero with standard axioms. The parent checks passed. The entropy and probabilistic arguments are hand proofs. This concerns the six-letter obstruction alone. It leaves the finite-price redundant-feature case and proportional shrinking open.

```sh
python3.13 -B metrics/information-dec20/i20-check-blockcaps.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-blockcaps.lean)
```
