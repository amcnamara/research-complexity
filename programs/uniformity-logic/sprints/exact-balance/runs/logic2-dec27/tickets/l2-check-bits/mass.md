# A direct error bound for a wrong nearest letter

This is an independent check of the numerical step in the [pinned short-list argument](https://github.com/amcnamara/research-complexity/blob/5f91cedb0dbcab58defffded0b2f141f24a4c0e6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-bits/prefix.md). I used the binomial transform of the [earlier exact reading lemma](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md#separating-the-first-coefficient). The calculation below keeps every error in absolute mass and uses only finite real coefficient identities. It avoids a determinant of the system of laws and also bypasses the small active minor in the pin.

## Inputs to the calculation

Fix the entire wrong-neighbour reading and a list of $m$ distinct markers on one side of the head, ordered away from it. This calculation concerns $`m\lt N\le s`$ where $N$ is the true marker count and $s$ is the side. For $`N\le m`$, retaining all markers already isolates the first by degree $`N-1`$ when $`N\gt0`$. At $`N=0`$ use the marker count directly.

Write $b$ for the mass of the observation, $`f_i\in[0,s]`$ for the true feature and $`u_i`$ for its unnormalized observed value on the retained marker at index $i$. Use one common absolute allowance $`E\ge0`$, including any charge to a list with smaller last key. Put $`h=s^2`$, $`K=N-1`$, $`c_i=u_i-b f_i`$ and $`P(z)=\sum_{i=0}^{m-1}c_i z^i`$. The hypotheses to be checked in the laws are

```math
 \begin{aligned}
 |c_0|&\ge b-E,\qquad 0\le u_i\le sb+E,\\[0pt]
 |S_\ell|&\le 2hb\binom{K-m}{\ell}+E
 \quad(0\le\ell\le m),\qquad
 S_\ell=\sum_{i=0}^{m-1} c_i\binom{K-i}{\ell}.
 \end{aligned}
```

In particular $`T=\sum_i|c_i|\le hb+mE`$. No lower bound on $b$ is assumed. These hypotheses are compatible with arbitrary real feature masses.

## From moments to samples

Set $`\delta=m/(8N)`$, $`y=\exp(-\delta m)`$. For $`1-2\delta\le x\le1-\delta`$, apply the binomial theorem to each column to obtain

```math
 P(x)=\sum_{\ell=0}^K (1-x)^\ell x^{K-\ell} S_\ell .
```

The weights **without** binomial coefficients sum to at most one. Through degree $m$ the contribution is therefore bounded in magnitude by $`2hb x^m+E`$. Beyond $m$ use only $`|S_\ell|\le T\binom K\ell`$. Increasing these terms by $`2^{\ell-m}`$ bounds the tail by $`T 2^{-m}(2-x)^K`$. Since $`2\delta K\le m/4`$ and $`\delta\le1/8`$, this last factor multiplying $T$ is at most $y$. Thus every sample obeys

```math
 |P(x)|\le 3hby+(m+1)E . \qquad (1)
```

## A finite real coefficient test

Let $`D=\lceil\log(4h)/\delta\rceil`$ with natural logarithm, and take $`x_i=1-2\delta+i\delta/D`$ for $`0\le i\lt D`$. Define

```math
 H(z)=\prod_{i=0}^{D-1}\frac{x_i-z}{1-x_i z},
 \qquad a=\prod_i x_i\le\frac1{4h},
 \qquad \Lambda=2D(D/\delta)^{D-1}.
```

To compute the first $m$ coefficients of the product, start with the coefficients of the constant one. For a single factor with parameter $x$, input coefficients $`p_i`$ and output coefficients $`q_i`$, use

```math
 v_0=0,\qquad v_{i+1}=p_i+xv_i,\qquad
 q_i=xp_i-(1-x^2)v_i .
```

Indeed $`q_0=xp_0`$ and $`q_{i+1}-xq_i=xp_{i+1}-p_i`$. Squaring gives the exact identity

```math
 q_i^2+(1-x^2)v_{i+1}^2=p_i^2+(1-x^2)v_i^2 .
```

Sum it to index $`m-1`$. The terminal term on the left is nonnegative. Each factor thus contracts the sum of squared coefficients on this finite prefix. Every resulting coefficient $`H_i`$ obeys $`|H_i|\le1`$.

The poles are simple and distinct. Comparing the constant at infinity and evaluating after clearing each linear factor gives

```math
 H(z)=a^{-1}+\sum_i\frac{w_i}{1-x_i z},\qquad
 w_i=(x_i-1/x_i)\prod_{j\ne i}\frac{x_j-1/x_i}{1-x_j/x_i}.
```

Each product factor has magnitude $`(1-x_i x_j)/|x_i-x_j|\le D/\delta`$ and $`|x_i-1/x_i|\le2`$. Thus $`\sum_i |w_i|\le\Lambda`$. Pairing coefficients through degree $`m-1`$ with the $`c_i`$ gives

```math
 \sum_{i\lt m} H_i c_i=c_0/a+\sum_{i\lt D}w_i P(x_i).
```

Let $`V=\max_i|P(x_i)|`$. Then $`b-E\le |c_0|\le a(T+\Lambda V)`$. Whenever $`3\Lambda y\le1`$, equation (1) and $`4ah\le1`$ imply

```math
 b\le 2\big(1+a(m+\Lambda(m+1))\big)E . \qquad (2)
```

In particular setting $`E=0`$ forces zero mass, and arbitrarily small positive probabilities introduce no reciprocal into (2).

## Effectivity and cost

With $`t=\lceil\log_2(j+2)\rceil`$ and $`m=\lceil(j+1)/t\rceil`$, the [physical marker count](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/clock.md#a-bound-on-actual-markers) gives $`\delta^{-1}\le U=8K_0 t(1+t)^6`$ for an effective fixed $`K_0\ge1`$. Here $`s\le3\cdot 2^{dt}`$, so $`D\le V_0=1+U(6+2dt)`$. It suffices to take

```math
 2^{t-1}\gt Ut(6V_0+V_0^2 U).
```

Indeed $`\delta m\ge 2^{t-1}/(Ut)`$ and $`\log(3\Lambda)\le6V_0+V_0^2 U`$. This is a comparison with a fixed polynomial of nonnegative coefficients. Beyond a computable point the polynomial increases by a factor less than two per step. The adjustment from $`2h`$ to $`4h`$ in the logarithm merely changes a finite threshold. The full-level argument covers the initial range. Even the crude $`\delta^{-1}\le8n`$, $`D=O(n^2)`$ gives $`\log_2\Lambda=O(n^2\log n)`$. Thus this check is within the elementary loss budget of the [pinned proof](https://github.com/amcnamara/research-complexity/blob/5f91cedb0dbcab58defffded0b2f141f24a4c0e6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-bits/budget.md#bits).

## Formal and finite checks

[Energy.lean](Energy.lean) proves the recurrence, finite sum identity, contraction for any list of factors, individual coefficient bound and inequality (2) from the norm, leading term, sample and numerical bounds. The partial fraction identity, the binomial mixing argument, the asymptotic cutoff and the derivation of the hypotheses from the local laws are hand calculations. All five declarations use only propositional extensionality, classical choice and quotient soundness in total.

[adverse.py](adverse.py) uses exact fractions. It checked 408 coefficient identities against the partial fractions and 360 binomial mixtures including a scaling by $`2^{-771}`$. One illustrative separation calculation used $`m=65536`$, $`N=65537`$, $`s=131072`$ and 289 factors, bounding the sum of absolute weights by a number below $`2^{3228}`$. The sample test uses a ceiling based on the binary logarithm to overestimate the needed number of factors. The script also checked 34,750 list replacements. In 5,155 the incoming name was already retained for another reason, and in 5,155 the dropped name remained observed. Its 110 abstract negative-square controls illustrate a failure without graph constraints. None of these numerical cases asserts a graph realization.

Run from the repository root with the pinned Lean toolchain and local Mathlib build.

```sh
set -eo pipefail
t=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-bits
python3 -B "$t/adverse.py"
cd lean
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin < "../$t/Energy.lean"
```
