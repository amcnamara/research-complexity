# Logarithmic nonnegative cut ranks suffice for polynomial quantum memory

RANK · `i20-rank-lifts` · 20 December 2026 · [PSD separation](i20-rank-lifts.md) at `bb8bc6534` · [nested rounding](i20-synth-realization.md#rounding-unrelated-spaces) at `5ff16c718`

## Answer

**No** family of binary probability tables with nonnegative rank $`O(\log N)`$ at each full prefix cut can require superpolynomial paid quantum dimension at a fixed positive whole-word TV tolerance. The following bound works on arbitrary finite alphabets. It permits separately chosen and even inconsistent approximate factorizations.

Let $P$ be a probability law on $N$ ordered sites. At each proper nonempty prefix cut $t$ let $F_t$ be a probability table on full prefixes and suffixes, at TV distance $`\alpha_t`$ from $P$, of nonnegative rank at most $`r_t`$. For any integer $`D\ge1`$ there is one sequential quantum generator of dimension at most $D$ with law $Q$ satisfying

```math
\mathrm{TV}(P,Q)\le
\sqrt{2\sum_t\alpha_t}
+\frac{2}{D^{1/4}}\left(\sum_t r_t 2^{r_t}\right)^{1/2}.
\qquad (1)
```

In particular if $`r_t\le r`$ take

```math
D=\left\lceil\left(\frac{4N r 2^r}{\varepsilon^2}\right)^2\right\rceil
```

to make the second term at most $`\varepsilon`$. Exact cuts set the first term to zero. Time and horizon may enter the instruments. No shared seed, past output access or free classical labels are used. The construction is offline on probability tables. It asserts neither efficient learning from samples nor exact polynomial dimension at zero error.

The argument selects the **same** amplitude $`\sqrt P`$ at every cut, with entrywise square root. A low nonnegative rank bound controls its Schatten norm of order $`4/3`$. The bound is uniform over tiny probabilities and arbitrary dependence among the coordinates in either factor. It does not require the factors themselves to have compatible updates.

## A matrix estimate

For a real matrix $A$ write $`\|A\|_q=(\sum_i s_i(A)^q)^{1/q}`$ using singular values in decreasing order. Write $`\circ`$ for entrywise product. We first bound the action $`A\mapsto M\circ A`$ on the Schatten 4 norm, with no dependence on matrix sizes.

### Triangular masks

If $M$ has entries zero or one and its column supports are nested by inclusion, then

```math
\|M\circ A\|_4\le\sqrt2\,\|A\|_4 .
\qquad (2)
```

This is a triangular projection estimate. For background see [Aleksandrov and Peller, p. 2](https://arxiv.org/pdf/2402.08045#page=2) on uniform boundedness for orders strictly between one and infinity. Here is an elementary proof for the needed order. Sort columns in increasing order of supports and let $`B=M\circ A`$. When $`i\le j`$,

```math
(B^\top B)_{ij}=(B^\top A)_{ij}
```

since a row kept by column $i$ is also kept by column $j$. Symmetry and Frobenius Cauchy–Schwarz give

```math
\begin{aligned}
\|B\|_4^4
&=\|B^\top B\|_2^2 \le 2\|B^\top A\|_2^2\\[0pt]
&=2\langle BB^\top,AA^\top\rangle
\le 2\|B\|_4^2\|A\|_4^2 .
\end{aligned}
```

This proves (2), including zero matrices. Here $`\langle\cdot,\cdot\rangle`$ is the entrywise inner product.

For nonnegative scalar lists $a,b$ and $`t\ge0`$, the mask with entries $`\exp(-t a_u b_v)`$ is an average of masks of the form (2). Indeed use a uniform threshold in $[0,1]$ and keep each entry above that threshold. Sorting $b$ in decreasing order suffices. Zeros and ties cause no problem.

### Square root of a simplex pairing

Suppose $`S_{uv}=\langle f(u),g(v)\rangle`$ for probability vectors of length $r$. Multiplication by $S$ contracts the Schatten 4 norm. With independent uniform signs $`\xi_i`$, it is an average of the maps

```math
A\mapsto
\mathrm{diag}_u\langle f(u),\xi\rangle\,A\,
\mathrm{diag}_v\langle g(v),\xi\rangle .
```

The diagonal factors are contractions, so singular values cannot increase. On the other hand, for $`E_t`$ with entries $`\exp(-t S_{uv})`$, multiplication by $E_t$ is a composition of $r$ exponential multipliers as above. Consequently

```math
\|E_t\circ A\|_4\le C_r\|A\|_4,\qquad C_r=2^{r/2}.
```

This step makes no product measure assumption about the $r$ coordinates.

Let $`\mathbf1`$ denote the matrix of ones. Multiplication by $`\mathbf1-E_t`$ has norm at most $`1+C_r`$ by the triangle inequality. It also has norm at most $`t C_r`$ by integrating the multiplier $`S\circ E_s`$ from zero to $t$. For $`y\ge0`$, integration by parts and the Gaussian integral give

```math
\sqrt y=\frac{1}{2\sqrt\pi}
\int_0^\infty (1-e^{-ty})t^{-3/2}\,dt .
```

Apply this identity entrywise and split the integral at one. The two norm estimates prove

```math
\|\sqrt S\circ A\|_4
\le\frac{2C_r+2(1+C_r)}{2\sqrt\pi}\|A\|_4
\le 2 C_r\|A\|_4 .
\qquad (3)
```

### A probability table

Take any nonnegative rank at most $r$ probability matrix $F$. Normalizing each nonzero product term gives $`F_{uv}=\sum_i\lambda_i a_i(u)b_i(v)`$, where $a_i,b_i$ and the weights $`\lambda`$ are probability vectors. Set

```math
Z=\sum_i\sqrt{\lambda_i}\le\sqrt r,\qquad
\mu(u)=Z^{-1}\sum_i\sqrt{\lambda_i}\,a_i(u),\qquad
\nu(v)=Z^{-1}\sum_i\sqrt{\lambda_i}\,b_i(v).
```

Divide the terms in each mixture by their sum to get probability vectors $`f(u),g(v)`$ on the component indices. Use arbitrary vectors at zero mass. Then

```math
F_{uv}=Z^2\mu(u)\nu(v)S_{uv},\qquad
S_{uv}=\langle f(u),g(v)\rangle .
```

In particular, for any real test matrix $A$,

```math
|\langle\sqrt F,A\rangle|
= Z\left|(\sqrt\mu)^\top(\sqrt S\circ A)\sqrt\nu\right|
\le Z\|\sqrt S\circ A\|_4\le K_r\|A\|_4,
\qquad K_r=2\sqrt r\,2^{r/2}.
```

Both square-root vectors are Euclidean unit vectors and the operator norm is bounded by the Schatten 4 norm. Choosing $A$ with the same singular vectors as $`\sqrt F`$ and singular values $`s_i^{1/3}`$ for $`s_i=s_i(\sqrt F)`$ proves

```math
\|\sqrt F\|_{4/3}\le K_r,\qquad
\sum_{i\gt D}s_i^2\le K_r^2 D^{-1/2}.
\qquad (4)
```

Indeed $`\sum_i s_i^{4/3}\le K_r^{4/3}`$, and on the tail $`s_i^{2/3}\le K_r^{2/3}/\sqrt D`$. This is a bound for the **entrywise** root even though the matrix can be rectangular and have zeros.

## One paid sequential realization

View $`\psi=\sqrt P`$ as a unit vector on the product of all output spaces. Let $V_t$ be the span of at most $D$ leading left singular vectors of $`\sqrt{F_t}`$ at cut $t$. Write $`\Pi_V`$ for a prefix projector extended by identity on the remaining sites. Since $`(\sqrt a-\sqrt b)^2\le|a-b|`$ for nonnegative numbers, (4) gives

```math
\|(I-\Pi_{V_t})\psi\|_2
\le \sqrt{2\alpha_t}+K_{r_t}D^{-1/4}.
```

Apply [the nested rounding argument](i20-synth-realization.md#rounding-unrelated-spaces) with no flags. Specifically start with $`U_0=\mathbb R`$ and let $U_t$ be the image of $V_t$ under projection onto the previous space tensored with the next output space. Each dimension is at most $D$. At a new step with previous extended projector $J$ and independent projector $H$, the vector $`JH\psi`$ belongs to the new extended space. Thus the new squared residual is at most

```math
\|\psi-JH\psi\|^2
=\|(I-J)\psi\|^2+\|J(I-H)\psi\|^2
\le \|(I-J)\psi\|^2+\|(I-H)\psi\|^2 .
```

By induction and the Euclidean triangle inequality on the list of cut errors, the final residual norm is at most the right side of (1). If that side reaches one use any deterministic generator. Otherwise normalize the final projection to $`\phi`$. Its squared overlap with $`\psi`$ is one minus the squared residual. Measuring $`\phi`$ gives TV at most that residual by Cauchy–Schwarz applied to the sum and difference of the two vectors, using $`|\phi_w^2-\psi_w^2|=|(\phi_w-\psi_w)(\phi_w+\psi_w)|`$. Signs of projected entries are allowed.

By nesting, the Schmidt rank of $`\phi`$ at each cut is at most $D$. For completeness let $R_t$ be its right Schmidt support, the span of suffix vectors obtained by contracting arbitrary bras on the first $t$ sites. Then $`R_0`$ is generated by $`\phi`$, $`R_N`$ is scalar and $`R_{t-1}\subseteq H_t\otimes R_t`$ where $H_t$ is the site space. With orthonormal bases these inclusions are isometries. Start in $`\phi`$ represented by a scalar and successively apply the inclusions, emitting and measuring each site immediately. This gives trace-preserving sums of instrument maps on the occupied spaces. Any unused dimensions can be completed by measuring the complementary subspace and resetting it. All persistent control fits within $D$. The projection is performed offline, with no postselection during generation.

## Scope

The [ordinary-rank obstruction](i20-rank-log.md) and its [PSD strengthening](i20-rank-lifts.md) rule out this conclusion under either weaker promise. In the PSD example a [single cut already has excessive nonnegative rank](i20-synth-cones.md), even though angle probabilities inside the rotations themselves have small nonnegative factors. The difference in the proof above is the simplex pairing. A PSD pairing need not give a sum of nonnegative scalar products with few terms. [Large canonical tails can also coexist with small paid quantum memory](i20-synth-amplitude.md), so (4) is a sufficient test. [Grouping short intervals](i20-rank-spacing.md) can be combined with (1) by treating them as single sites and paying for their internal outputs.

No lower bound matching the dependence on $r$ or $`\varepsilon`$, no guarantee of a polynomial number of classical labels, and no priority claim are asserted here.

## Verification status

The derivation of (1)–(4) is by hand. [Lean](i20-rank-lifts-nonnegative.lean) checks `RankNN.triangular`, the nested mask inequality for the squared Frobenius norms of the two Gram expressions, with `propext`, `Classical.choice` and `Quot.sound`. The singular-value estimates, Laplace integral and sequential construction have not been formalized.

[Python](i20-rank-lifts-nonnegative.py) checks 2,016 small integer instances covering all nested column heights on a five-by-four grid. It also tests the simplex normalization, random signs, multiplier bounds, log-scale integration of the square root and tail bound on rectangular probability tables with zero rows and columns at mixture sizes one through seven. A ten-site example perturbs each cut independently, rounds prefix spaces of dimension two and replays all 1,024 words through the resulting right-support isometries. Here TV was about 0.170, below the computed root summed projection loss of 0.304. These diagnostics test identities and rounding rather than sharpness of the analytic width.

```sh
python3.13 -B metrics/information-dec20/i20-rank-lifts-nonnegative.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-lifts-nonnegative.lean)
```
