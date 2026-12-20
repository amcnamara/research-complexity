# Independent check of reverse regression under the true suffix law

CHECK · `j20-check-regression` · 20 December 2026 · start `72023807a`

**Confirmed** [RANK](j20-rank-posterior.md) at `b74d8ac71`, (4)–(8), conditional on the specified bounded test evaluators. The pass certifies whole-word TV for an evaluable reverse law at ordinary cut rank at most $r$. At nonnegative cut rank at most $r$ the [reverse transfer](../information-dec20/i20-check-reverse.md) at `cf212a380` then supplies rational forward instruments with polynomial paid dimension in $`2^r,N,q,1/\varepsilon`$. A failed test permits progress in the regression potential. No search for efficient tests is covered.

I had reviewed the reverse transfer, earlier one-sibling and repeated-prefix constructions and signed compression. Before reading this pin I knew the title and ticket and froze adaptive validation, near-null suffixes, stopped signed rows, resources and composition. I use scalar prediction residuals, a projection identity and one-sided accounting on terminal cylinders.

## The quantity available to a sibling pair

Use the parent's notation. Fix a cut with prefix $U$ of law $`\pi`$, suffix $W$ of law $`\mu`$ and posterior density $`p(w)(u)=P(w\mid u)/\mu(w)`$ on positive supports. Conditional expectation on prefixes is a contraction of rank at most $r$, so its squared Hilbert–Schmidt norm $`\mathbb E_\mu\lVert p\rVert_2^2`$ is at most $r$. The constant column has norm one. For the list $`\phi`$ of bounded tests, $`C=I+\mathbb E_\mu\phi\phi^\top`$, $`F=\mathbb E_\mu(p-1)\phi^\top`$ and $`g=1+FC^{-1}\phi`$, minimization of the quadratic objective gives error at most $r$ by comparison with zero coefficients.

For a new scalar test $h$ set $`c=C^{-1}\mathbb E_\mu\phi h`$ and $`e=h-c^\top\phi`$. Then

```math
v(h)=\mathbb E[e(W)\mid U]-\mathbb E e(W),\qquad \lVert v(h)\rVert_2^2=\mathbb E[e(W)e(W')]-(\mathbb E e(W))^2 .
```

Here $`W,W'`$ are conditionally independent suffixes at the **same sampled prefix**. This identity follows by inserting $c$ in (4). It also follows by eliminating the old columns in the augmented normal equations. With the new column coefficient $x$ the minimized objective changes by

```math
-2\langle v(h),x\rangle + \left(1+\mathbb E h^2-c^\top Cc\right)\lVert x\rVert_2^2.
```

The scalar multiplier lies in $`[1,2]`$ since its excess over one is the regularized scalar residual loss. Thus the full refit gains at least $`\lVert v(h)\rVert_2^2/2`$, including for repeated probes. Formula (4) requires no lower bound on suffix probability. At either endpoint the lists stay empty and the defect vanishes.

## From scalar tests to the signed row

Fix suffix $w$ one cut later. Let $`d_a`$ be the true preceding-letter probability, $`D_a f(u)=P(a\mid u)f(ua)`$, $`z_a=D_a g_+(w)`$, $`b_a=\langle1,z_a\rangle`$ and $`u_a=\bar g(aw)`$. Prefix expectations of $g$ and $`u_a`$ are one, even off support, since each column of $F$ has mean zero. The exception rule replaces the whole column by one only for its incoming use. A raw column marked exceptional has norm above $`B/2`$. Its probability is at most $`16r/B^2`$ by the second moment bound $`4r`$. The mean replacement cost is at most $`16r/B`$ by Cauchy–Schwarz. All unmarked or replaced columns have norm at most $`2B`$.

Use the projection $`J_a=I-u_a\langle1,\cdot\rangle`$. It removes the mass direction along the incoming column, regardless of its signs. Since $`D_ap_+=d_a p(aw)`$ and $`\langle1,D_a(p_+-g_+)\rangle=d_a-b_a`$,

```math
b_a u_a-z_a=d_a(u_a-p(aw))+J_a D_a(p_+-g_+).
```

This is well-defined even when $`d_a=0`$ by assigning any finite value to the unused posterior. Pair against the computed sign vector $`H(aw)`$. The first summand integrates with the true current suffix measure by $`\mu_+d_a=\mu(aw)`$. The second uses $`J_a^*H=H-1\langle u_a,H\rangle`$, precisely the coordinate and scalar successor tests. The operator $`D_a`$ has norm at most one. At defect norm at most $`2\delta`$, the resulting integrated signed test costs at most

```math
2r\delta+16r^{3/2}/B+2qr\delta+4qrB\delta+M^{-80}.
```

The last slack covers rounding of the normalized dot product and coordinates since $`\mathbb E\lVert p_+-g_+\rVert\le\sqrt r`$. Taking the sign at an estimated value $`s'`$ costs at most $`2|s-s'|`$ against the true value $s$, including ties. With coordinate errors $`M^{-100}`$, $`\mathbb E|b_a|\le2\sqrt r`$ and $`B=M^{12}`$, the additional loss over all coordinates is below $`M^{-80}`$. Absolute coordinate sums dominate Euclidean norms.

The negative tests use $`\widehat b_a\lt0`$, so by $`d_a\ge0`$ their total expected negative mass is at most $`q(2\delta+M^{-100})`$. Clipping and renormalizing to $k$ costs at most twice this plus $`2qM^{-100}`$ in absolute sum relative to $b$, by $`\sum b_a=1`$. The positive total stays above $`1-qM^{-100}`$. Multiply this cost by $`2B`$. Substituting $`q,r\le M`$, $`\delta=M^{-26}`$ and $`M\ge10^6`$ leaves the entire residual below $`M^{-8}`$. Only the population expectations in (6) are used here.

## One-sided terminal loss

The reverse model gives suffix mass $`\nu(w)`$. Follow the parent's theoretical tree, stopping at exceptions, $`\nu\gt2\mu`$ or cut zero. With $`y(w)=\nu(w)\bar g(w)`$, the signed column has mean $`\nu(w)`$. At a continuing node the successor is raw. By triangle inequality the sum of child column errors in prefix $`L^1`$ is at most the parent error plus the local residual times $`\nu(w)`$, since $`\sum_a\lVert D_a f\rVert_1=\lVert f\rVert_1`$ even for signed $f$. Expanding every child, including model-null children, and using $`\nu\le2\mu`$ only at continuing nodes gives

```math
\sum_{\text{terminal }w}|\mu(w)-\nu(w)|\le L=2NM^{-8}.
```

Compute TV by summing the true mass deficit $`(P-\nu_0)_+`$ over full words. At cut zero the terminal absolute error pays that deficit. At a ratio stop all descendants together lose at most $`\mu(w)\le\nu(w)-\mu(w)`$. At remaining exceptional stops charge the whole true cylinder. Terminal cylinders are disjoint. Thus

```math
\mathrm{TV}(P,\nu_0)\le L+16Nr/B^2\le M^{-6}.
```

This also verifies the weaker (8). The unknown mass ratios never enter deployment.

## Adaptive costs and compilation

A prefix cut is chosen before drawing its training word. Raw columns are conditional means of bounded functions, including indicators times next-cut tests. Hence all raw Gram entries use just one further suffix on a realized original prefix. Single words give unconditional means and scalar moments. This is weaker access than [Liu and Moitra v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3). Shifted arguments in scalar evaluation are strings for supplied evaluators, never new conditional queries.

Freeze each computed list, including signs, thresholds and proposed replacements, before fresh validation. Conditional Hoeffding with the given batch size covers $`M^{-3000}`$ entry errors after rounding. At most $`M^{56}`$ rounds, $`M^{56}`$ extra proposals per round and size below $`M^{60}`$ per Gram fit within $`M^{300}`$ entries even with separate augmented estimates. A conditional union bound suffices. Use symmetric estimates. The empirical $C$ differs by at most $`M^{-2940}`$ in operator norm. The identity ridge gives inverse norm at most two and inverse perturbation at most $`2M^{-2940}`$.

For the raw Gram, symmetric rational diagonalization and rank truncation cost at most $`4M^{-2900}`$ in Frobenius norm before square-root rounding. One direct check of alignment is to expand the positive square roots in their two eigenbases. With squared overlaps as weights, $`(\sqrt a-\sqrt b)^2\le|a-b|`$ and Cauchy–Schwarz bound squared Frobenius root error by the Gram error times square root of the matrix size. The best alignment of two smaller factors attains at most this error by padding and orthogonal Procrustes, whose nuclear term is unchanged by zero rows. Rounding square roots by $`M^{-1400}`$ still leaves errors below $`M^{-1200}`$. The centered columns and their shifted images use the same raw Gram at the current cut. Multiplying by bounded test vectors of norm at most $`M^{30}`$ and the inverse gives ample slack for $`M^{-100}`$ coordinate error. Validation checks a norm only and can use a new basis. All threshold decisions refer to computed values, avoiding continuity assumptions on sign.

Rational elimination has polynomial bit lengths by minors, with the cited bounded precision rotations and a failure guard on inverses. Bounded dyadic test outputs with polynomial bit length are assumed. Estimated defects above $`7\delta/4`$ expose a violation and accepted estimates at least $`5\delta/4`$ have true norm at least $`\delta`$ given the $`\delta/4`$ error. The budget $`Nr`$ permits at most $`2NrM^{52}\lt M^{56}-1`$ such gains. This is conditional on actually implementing corrections within the evaluator budget. Recursively storing test formulas can entail exponentially many shifted arguments.

Rounding each reverse row at TV $`M^{-4}/N`$ adds at most $`M^{-4}`$ globally by sequential coupling. The squared distance between square roots is then at most $`4M^{-4}`$. Under the nonnegative rank premise the [canonical tail check](../information-dec20/i20-check-nonnegative.md) gives summed squared tail at most $`4Nr2^r/\sqrt D\le\varepsilon^2/1024`$ at the parent's $D$. With width $`\lceil64ND/\varepsilon^2\rceil`$, `cf212a380` gives TV at most

```math
\sqrt{4M^{-4}+\varepsilon^2/1024}+(1/\sqrt8+1/5)\varepsilon/2\lt\varepsilon .
```

The two failure budgets add to $`\beta`$. The compiler uses the fitted law alone, with bounded dyadic path lengths and rational forward instruments. Only the stated width persists, with time and horizon available.

## Adverse controls and boundary

On [the nine-state example](../information-dec20/i20-rank-oneshot-projection.md) `45a644c4a`, projecting separately on dominant Gram spaces can amplify errors. With the final sign fair, the proposed suffix classes determine the normalized column. An immediate trigger admits the two names, a later one only the preceding digit, filler only the stopped group, and all-digit strings split by constancy and digit. At trigger probability $`1/(64n)`$ every present group has mass at least $`1/(256n)`$ by Bernoulli's inequality and the first trigger. A class posterior density has squared norm at most the reciprocal floor. Repeating at most twelve class indicators $`M^{55}`$ times permits equal coefficient splitting. Restoring the last sign of bias $`2^{-n/6}`$ keeps the suffix law unchanged by balanced prefix signs and costs mean square at most $`9\cdot2^{-n/3}`$. Thus the proposed witness lists suffice eventually at fixed tolerance. This gives no procedure for finding the classes.

[Exact Python](j20-check-regression.py) checks 160 sparse binary fits with duplicate probes and 8,656 projection equations. It visits 426 tiny true suffix masses, 464 true-null and 59 model-null stops with opposite side positive, 169 negative entries and 100 exceptional stops at illustrative thresholds. [Lean](j20-check-regression.lean) checks the scalar projection, centering, sign error and ratio-cylinder charge at trust zero with standard axioms. Parent controls passed. The matrix, conditional sampling, resource and deployment arguments remain hand proofs. Reopen on a stale validation dependency, a failed domination or a missing supplied-evaluator assumption. No priority claim.

```sh
python3.13 -B metrics/information-dec20b/j20-check-regression.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-regression.lean)
```
