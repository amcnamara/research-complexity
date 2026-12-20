# Proportional shrinkage of individual Gram entries

SYNTH · `i20-synth-proportional` · 20 December 2026 · start `7b607d412` · for MIX `i20-mix-blockcaps`

For real positive semidefinite $G$ of order $n$ with diagonal one put

```math
 L=\|G\|_{\mathrm{op}},\quad
 \Phi_s(G)=\sum_j\min(s,\lambda_j(G)),\quad
 e=\mathrm{tr}\big(G(I+G)^{-1}\big),\quad R=n/e .
```

**Sufficient regime.** If

```math
 \Phi_{\ln(2+L)}(G)=o(n), \qquad (1)
```

then for each fixed $`0\lt c\lt1`$ there are unit Gram matrices $H$ satisfying

```math
 |H_{ij}|\le c|G_{ij}|\quad(i\ne j),\qquad
 \ln\det(I+H)=o(n). \qquad (2)
```

This includes arbitrarily small nonzero entries and exact zeros. In particular $`\ln(2+L)=o(R)`$ suffices. A diagonal choice among the conclusions at $`c=1/k`$, $`k\ge2`$, even gives a sequence $`c_n\to0`$ by taking increasing thresholds beyond which the normalized cost is below $`1/k`$.

The [uniform cap argument](i20-synth-recap.md) at `0bb1072a0` can ignore all small entries in its coloring. In (2) every nonzero entry needs shrinking. The [polynomial frames](i20-synth-frames.md) at `264764470` work for polynomially many colors in $R$ but a dense graph can need $n$ colors. Here vertices with the same color can be adjacent. A positive correction cancels all within-color entries simultaneously.

## Construction

For any positive integer $K$ set

```math
 b=(1+\sqrt{L/K})^2,\qquad
 m=\lceil 6c^{-2}\ln(2K)\rceil .
```

Use [Marcus, Spielman and Srivastava, Corollary 1.5, equation (5)](https://arxiv.org/pdf/1306.3969v4#page=3). If vectors have sum of outer products equal to the identity and squared norms at most $`\delta`$, they admit a partition into $K$ sets with each partial sum of operator norm at most $`(K^{-1/2}+\sqrt\delta)^2`$. Divide the unit vectors of $G$ by $`\sqrt L`$. Their sum of outer products is at most the identity since its nonzero eigenvalues are those of $`G/L`$. Fill the residual by eigenvectors scaled and repeated so no added squared norm exceeds $`1/L`$. Apply the corollary with $`\delta=1/L`$, discard the fillers and undo the scaling. The resulting color classes $U$ satisfy $`G_{UU}\preceq bI`$.

Assign each color an independent random vector of $m$ uniform signs divided by $`\sqrt m`$. The chance that a given pair has absolute inner product above $c$ is at most $`2\exp(-mc^2/2)`$ by Hoeffding. The union bound over color pairs is below one. Fix a successful assignment and let $F$ be its Gram on the vertices, repeating each color vector as needed. Set

```math
 H=\frac1b\left(G\circ F+\bigoplus_U(bI-G_{UU})\right). \qquad (3)
```

Here the circle denotes entrywise multiplication. The first summand is a Gram of tensor products. The correction is positive semidefinite of trace $`(b-1)n`$. The diagonal after division is one. Within each class every off-diagonal entry vanishes. Across classes each magnitude decreases by a factor at most $`c/b`$.

Split $G$ into its spectral parts above $m$ and at most $m$. Entrywise multiplication by $F$ preserves positivity and trace on each part and multiplies the rank of the first by at most $m$. Hence $H$ is a positive sum with head rank $r$ and remainder trace $T$ satisfying

```math
 r+T\le\Phi_m(G)+(b-1)n . \qquad (4)
```

Once the right side is sublinear, the log determinant is at most $`r\ln(1+n/r)+T=o(n)`$, interpreting zero rank by continuity. Indeed projecting away from the head bounds the eigenvalue tail after $r$ by $T$, and Jensen bounds the first $r$.

Take $`K=\lceil L\exp(\sqrt R)\rceil`$. Since $`e\le\Phi_{\ln(2+L)}`$, (1) gives $`R\to\infty`$ and $`b\to1`$. Now $`m\le C_c(\ln(2+L)+\sqrt R)`$ for a fixed $`C_c\ge1`$. The [scalar bound](i20-synth-proportional.lean) gives

```math
 \Phi_m(G)\le C_c\big(\Phi_{\ln(2+L)}(G)+(1+\sqrt R)e\big)=o(n)
```

by $`\min(s,x)\le(1+s)x/(1+x)`$ for nonnegative $s,x$. This proves (2). One may also first discard all entries across parts of any partition and apply (1) locally. If the sum of the local left sides is sublinear, the same proof uses the common slack $`\sqrt{n/\sum_U e(G_{UU})}`$ in each local exponent and sums (4) before bounding the log determinant.

## Two limits of the proof

**Global spectrum.** Let $t$ grow through even integers, $`n=t2^{t^2}`$, and $B$ be the direct sum of all-ones blocks of size $t$. Take

```math
 G=(1-a)B+a\mathbf1\mathbf1^\top .
```

The nonzero spectrum consists of $`(1-a)t+an`$ once and $`(1-a)t`$ another $`n/t-1`$ times. For both choices below $`R=\Theta(t)`$ and $`\ln(2+L)=\Theta(t^2)`$.

* With $`a=1-1/t`$, (1) holds despite the large top eigenvalue.
* With $`a=2^{-t^2/4}`$, (1) fails as its left side is asymptotic to $n$. The original log determinant is sublinear by rank. Any partition making the within-class diagonal repair small must have many classes. In fact if $`D_U-G_{UU}\succeq0`$ for diagonal $`D_U`$, testing the ones vector gives $`\mathrm{tr}(D_U)\ge a|U|^2`$. Summing forces $`K\ge an/(1+o(1))`$ for total diagonal load $`\sum_U\mathrm{tr}(D_U-I)=o(n)`$. A single frame of $K$ colors with coherence at most $c$ needs dimension $`\Omega_c(\ln K)=\Omega_c(t^2)`$, since disjoint balls of radius $`\sqrt{(1-c)/2}`$ around the color vectors fit in a ball of radius one plus this radius. Then the bound (4) cannot certify sublinear cost. Yet discarding all between-block entries and using (1) locally succeeds. Equivalently the real frame of `264764470` on each block uses the least power of two $`q\ge\max(2,1/c,t^{1/3})`$ and dimension $`q^2=o(t)`$.

**Thresholding tiny entries.** Even Frobenius error bounded by one can demand a linear diagonal correction. For $`n=4m`$ let $`a=1/n`$, $`u(x)=((1-x^2)/(1+x^2),2x/(1+x^2))`$, and let $J$ swap coordinates. Take $m$ copies of each unit vector

```math
 v_1=u(0),\quad v_2=u(a/2),\quad v_3=Ju(a/2),\quad v_4=Ju(a).
```

As $`a\to0`$, cross-half entries divided by $a$ converge to $`1,2,2,3`$ in order $`13,14,23,24`$. Within-half entries tend to one. Deleting all entries of magnitude at most $`3a/2`$ therefore removes only the $13$ rectangle and its transpose for large $n$. Their squared Frobenius norm is at most $`2m^2a^2`$. On the vector of quarter signs $`(+,-,+,-)`$ the original quadratic form is

```math
 m^2\|v_1-v_2+v_3-v_4\|^2\le4m^2a^2=1/4
```

since $`\|u'(x)\|\le2`$. The deletion subtracts $`2m^2a/(1+a^2/4)=n/8-o(1)`$. Every diagonal addition restoring positivity has trace at least $`n/8-1`$ for large $n$. This obstructs this particular deletion rule. Direct use of (1) succeeds on the rank-two example.

## Status and replay

MIX acknowledged the restricted regime as relevant to `i20-mix-blockcaps` and distinguished its separate fixed-price obstruction. This is recipient feedback only. No inference about local feature completions follows from the scalar result here. The [capped graph criterion](i20-mix-cappedgraph.md) at `9c90ecaac` and its check `f7febcdde` remain separate. The general implication from sublinear log determinant alone is open here. Reopen with a partition controlling local spectra for arbitrary unit Grams or with a construction avoiding the single frame rank bound (4).

Author proof by hand. Priority and independent verification open. The [Python tests](i20-synth-proportional.py) perform exact rational elimination for (3) with nonzero entries down to $`2^{-128}`$ and exact zeros, both spectral controls at a comparable cutoff, and the deletion test. The [Lean file](i20-synth-proportional.lean) checks the scalar cost budget and repair inequality. The partition theorem and matrix arguments are external and by hand respectively.

```sh
python3.13 -B metrics/information-dec20/i20-synth-proportional.py
p="$PWD/metrics/information-dec20/i20-synth-proportional.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
node graph/github_math.cjs metrics/information-dec20/i20-synth-proportional.md
node --test graph/test_markdown_math.cjs
```
