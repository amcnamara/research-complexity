# Polynomial visible mixtures from approximate Gram zeros

SYNTH · `i20-synth-leakage` · 20 December 2026 · start `b1c65a3a5` · for MIX `i20-mix-polygraph`

Fix a positive dependent law $p$ on a sign pair $`(x,y)`$. Write $`\ln p=\mathrm{const}+hx+ky+Jxy`$, $`J\ne0`$. At $n$ vertices the target is $`P=p^{\otimes n}`$. Each normalized component allows unary fields and two-sign interactions between adjacent vertices of a prescribed graph. Neither interactions within a vertex nor interactions on nonedges are allowed. Arbitrary mixing weights are allowed. Logs are natural.

**Result.** Take a real unit Gram $G$ and let $D$ agree with $G$ at distinct nonadjacent vertices and be zero elsewhere. Write $`|D|`$ for the matrix of entrywise absolute values. Assume $`\||D|\|_{\mathrm{op}}\le A`$ for a fixed constant. For every $`0\lt\eta\lt1`$ there exists a mixture of strictly positive legal components at TV at most $`\eta`$ with count $M$ satisfying

```math
 \ln M\le C_{p,A}\big(1+\ln\det(I+G)+\|D\|_F^2\big)+2\ln(1/\eta). \qquad (1)
```

Thus polynomial count suffices at any inverse-polynomial TV if both the log determinant and the **sum of squares** of the forbidden entries are $`O(\log n)`$ and the absolute operator bound holds. In particular bounded Frobenius leakage always meets the latter two leakage requirements. The general signed operator bound alone is a different assumption. No rounding of $G$ to exact zeros is claimed. A direct diagonal repair can be expensive even at bounded Frobenius leakage, as in [the rank-two deletion example](i20-synth-proportional.md#two-limits-of-the-proof) at `395787241`.

The [Gaussian representation](i20-synth-gram.md) at `3230bd9e5` used a worst-word proposal ratio to give uniform relative error at sublinear cost. Here we use a centered second moment averaged under the target, which suffices for TV. The main additional step is to cancel the distortion from the forbidden entries by averaging signed representations and correcting the resulting partition function with random products of unary fields.

## Centered Gaussian calculation

Let $`G=B^\mathsf TB`$ and define

```math
 s_i=\sqrt{|J|}(x_i+\mathrm{sign}(J)y_i),\quad
 u_i=s_i-\mathbb E_P s_i,\quad b=4\sqrt{|J|}.
```

Then $`u_i`$ are independent, centered and bounded by $b$. For fixed signs $`\sigma_i`$ put $`v_i=\sigma_i u_i`$, $`Q_\sigma=v^\mathsf TDv/2`$. Use the density $`\phi_v`$ of $`N(Bv,I)`$ and proposal density $q$ of $`N(0,I+cBB^\mathsf T)`$, with $`c=\max(1,4b^2)`$. At any fixed $z$ the unnormalized table

```math
 P(w)e^{Q_\sigma(w)}\frac{\phi_v(z)}{q(z)} \qquad (2)
```

is legal. The log contains $`-\sum_i u_i^2/2`$, cancelling each $`Jx_i y_i`$ up to unary fields and constants. The forbidden cross coefficients in $`-v^\mathsf TGv/2`$ disappear exactly against $`Q_\sigma`$. Centering affects only constants and unary fields. Extra products of nonnegative functions of **single signs** preserve legality, allowing limits for now.

Put $`L=\ln\det(I+G)`$, $`K=G(I+2cG)^{-1}`$. Completing the square in each singular direction gives

```math
 \mathbb E_{z\sim q}\left(\frac{\phi_v(z)}{q(z)}\right)^2
 =\frac{\det(I+cG)}{\sqrt{\det(I+2cG)}}\exp(v^\mathsf TKv)
 \le \exp(cL+v^\mathsf TKv). \qquad (3)
```

In a direction with proposal variance $`1+a`$ and shifted mean $t$, the integral is $`(1+a)\exp(t^2/(1+2a))/\sqrt{1+2a}`$ by the [scalar square completion](i20-synth-leakage.lean). This also works in the null space.

For each sign choice,

```math
 \mathbb E_P\exp(2v^\mathsf TKv)
 \le\det(I-4b^2K)^{-1/2}\le \exp(4b^2 L). \qquad (4)
```

Indeed linear forms in $v$ have moment generating function at argument $t$ bounded by $`\exp(b^2\|t\|^2/2)`$ by Hoeffding. Substitute $`t=2K^{1/2}g`$ with $g$ standard Gaussian, integrating in either order. The second inequality uses $`4b^2K\preceq I/2`$, $`-\ln(1-x)\le2x`$ on that range and $`\mathrm{tr}(K)\le L`$ by $`x/(1+x)\le\ln(1+x)`$.

## Direct transfer at small leakage

First take all signs positive. By [Rudelson and Vershynin, Theorem 1.1](https://arxiv.org/pdf/1306.2872v3#page=2), applied to the independent centered $`u_i`$ with subgaussian norm at most $b$ in their moment convention, $`Q=Q_\sigma`$ satisfies for $`d=\|D\|_F\gt0`$

```math
 P(|Q|\gt t)\le 2\exp\big(-c_p\min(t^2/d^2,t/d)\big).
```

Here the diagonal is zero so $`\mathbb E_P Q=0`$, and $`\|D\|_{\mathrm{op}}\le d`$. Integrating $`4e^{4t}P(|Q|\gt t)`$ on $`[0,d]`$ and then $`[d,\infty)`$ gives $`\mathbb E_P e^{4|Q|}\le 1+O_p(d)`$ for small $d$. In particular $`\mathbb E_P|e^Q-1|=O_p(d)`$. Equations (3) and (4) with Cauchy–Schwarz bound the second moment of (2) divided by $P$ under $`P\times q`$ by $`\exp(O_p(1+L))`$, where the ratio is squared inside the expectation. Average $M$ independent tables and normalize as below. This gives TV

```math
 O_p(d)+\exp(O_p(1+L))/\sqrt M .
```

For merely bounded $d$ and a fixed TV allowance one can already partition vertices independently into a fixed large number $r$ of colors and zero $G$ across colors. Expected remaining squared leakage is $`d^2/r`$, the diagonal is preserved and the log determinant cost is at most $rL$ by interlacing on each principal block. This argument alone need not give a fixed polynomial exponent as the tolerance vanishes.

## Making the absolute operator norm small

For the proof of (1) assume first that

```math
 W=8b^2|D|,\qquad \|W\|_{\mathrm{op}}\le1/8 . \qquad (5)
```

This costs a bounded coloring even for the full stated range. When $`A\gt0`$, $`I+|D|/A`$ is a unit Gram of operator norm at most two. By [Marcus, Spielman and Srivastava, Corollary 1.5](https://arxiv.org/pdf/1306.3969v4#page=3) it has a partition into $r$ classes of principal operator norm at most $`(1+\sqrt{2/r})^2`$. Indeed scale its vectors by $`1/\sqrt2`$, pad their outer-product sum to identity by splitting residual eigendirections into pieces of squared norm at most $`1/2`$, apply the corollary, discard the extra vectors and scale back. On each class the largest eigenvalue of the restricted $`|D|`$ is at most $`A((1+\sqrt{2/r})^2-1)`$. This also bounds its operator norm, by testing the absolute value of any real vector. Choose $r$ depending only on $`p,A`$ for (5). Replace $G$ by its direct sum across this partition. Again its log determinant is at most $rL$ and squared leakage cannot increase. Relabel the resulting matrices $G,D$ and cost $L$. When $`A=0`$ no partition is needed.

## Exact cancellation of the averaged tilt

For vertex set $S$ let

```math
 Z_S(w)=\mathbb E_\sigma
 \exp\left(\sum_{i\lt j\ \mathrm{in}\ S}D_{ij}u_i u_j\sigma_i\sigma_j\right)
```

for independent uniform signs, with $`Z_\varnothing=1`$. These quantities are strictly positive for every word. We will multiply (2) by a random product of unary factors of mean $`1/Z_{[n]}`$ pointwise, independent of its signs and Gaussian field.

Expand the exponential on each edge in its ordinary power series. The average keeps exactly the multigraphs with all degrees even, including the empty graph, since each sign has mean zero. This uses the same parity filter as the [Ising high temperature expansion](https://web.mit.edu/8.334/www/lectures/lec15.pdf#page=3), here retaining multiplicities. A nonempty connected even multigraph $H$ with support $U$ and edge multiplicities $`m_{ij}`$ contributes the function

```math
 f_H(w_U)=\prod_{i\lt j}\frac{(D_{ij}u_i u_j)^{m_{ij}}}{m_{ij}!}.
```

Arbitrary surviving terms factor over disjoint connected components. All rearrangements are absolutely convergent at fixed $n$ by the exponential series.

For bookkeeping use an expansion of functions as sums of terms depending on subsets $U$ of the vertex letters. Charge a term $f$ by $`4^{|U|}\|f\|_\infty`$. Use the sum of charges, allowing countable expansions. Addition by concatenation and multiplication by distribution cost at most the sum and product respectively, since a product depends only on the union of the supports. A finite charge gives absolute uniform convergence. The constant one has charge one on empty support.

For each vertex put

```math
 d_i=\sum_{k\ge2}(W^k)_{ii}\le1/56,\qquad
 \sum_i d_i\le\frac87\|W\|_F^2 . \qquad (6)
```

These follow from (5) and the spectral bound on powers beyond two. For each $i$, the sum over connected even $H$ containing $i$ of $`8^{|U|}\|f_H\|_\infty`$ is at most $`d_i`$. Indeed a connected even multigraph with $k$ edges has $`|U|\le k`$ and admits an Euler tour from $i$. One such sequence determines all multiplicities, so picking one per multigraph is injective. Its product of $W$ entries bounds the summand, even after ignoring all factorial denominators. The closed walks summed by (6) include all these tours.

**Inverse ratios.** For each $`i\in S`$ there is an expansion

```math
 \frac{Z_{S\setminus\{i\}}}{Z_S}=1+R_{S,i},\qquad
 \text{charge of }R_{S,i}\le2d_i . \qquad (7)
```

Induct on $`|S|`$. Isolate the component at $i$ when present. This gives

```math
 \frac{Z_S}{Z_{S\setminus\{i\}}}=1+
 \sum_{\substack{H\ \mathrm{connected,\ even}\\[0pt] i\in U\subseteq S}}
 f_H\frac{Z_{S\setminus U}}{Z_{S\setminus\{i\}}}.
```

Each inner ratio is a product of $`|U|-1`$ deletion ratios on smaller sets, each with charge at most $`1+2/56\le2`$. Thus the entire sum after one has charge at most $`\sum_H 4^{|U|}2^{|U|-1}\|f_H\|_\infty\le d_i`$. The geometric expansion of the inverse costs at most $`d_i/(1-d_i)\le2d_i`$ beyond one. This includes the singleton base case with empty sum.

**Nonnegative realization.** For one ratio in (7), write $`R_{S,i}=\sum_j g_j(w_{U_j})`$ and let $`p_j=\|g_j\|_\infty`$, discarding zero terms. With probability $`1-\sum_j p_j`$ output constant one. With probability $`p_j`$ choose an assignment $a$ uniformly among $`k_j=4^{|U_j|}`$ assignments of its support and output the function

```math
 k_j\left(1+\frac{g_j(a)}{p_j}\right)\mathbf1\{w_{U_j}=a\}.
```

The probability is valid by (7). Every output is a nonnegative scalar times a product of single-sign indicators. Its unconditional pointwise mean, including the constant choice, is precisely the ratio. The second moment at every word is at most

```math
 1+4\sum_j k_jp_j\le 1+8d_i .
```

This follows by counting the single matching assignment, as in [the scalar check](i20-synth-leakage.lean). Multiply independent outputs for the ratios deleting vertices successively from the whole set. This gives a random function $H_0$ with

```math
 \mathbb E H_0(w)=1/Z_{[n]}(w),\qquad
 \mathbb E H_0(w)^2\le\exp\left(8\sum_i d_i\right). \qquad (8)
```

Conflicting assignments simply yield zero. No new visible interaction has been introduced.

**Sign moment.** Also $`\mathbb E_\sigma e^{4Q_\sigma(w)}\le\exp(\sum_i d_i)`$ pointwise. Expand as above using $4D$ and take absolute values. Each connected term is majorized by an Euler tour with weights $W$ since $`4b^2|D|\le W`$ entrywise. Their total weight is at most $`\sum_i d_i`$. Collections of vertex-disjoint components cost at most the exponential of this sum, by dropping the disjointness restriction in each ordered power divided by its factorial.

## Finite discretization

Take $`H_0,\sigma,z`$ independently as above. Define the nonnegative weight function

```math
 U(w)=H_0(w)e^{Q_\sigma(w)}\phi_v(z)/q(z).
```

By (8) its pointwise expectation is one. Apply (3), then Cauchy–Schwarz over signs and target words using (4) and the sign moment. This yields

```math
 \mathbb E_{P,H_0,\sigma,z} U(w)^2
 \le\exp\left((c+2b^2)L+\frac{17}2\sum_i d_i\right)=:V . \qquad (9)
```

In particular (6) controls the exponent by a constant times $`L+\|D\|_F^2`$. Average $M$ independent copies of $PU$. The expected sum of absolute errors against $P$ is at most $`\sqrt{V/M}`$ by pointwise variance and Cauchy–Schwarz under $P$. At $`M=\lceil4V/\eta^2\rceil`$ some realization therefore has absolute sum error at most $`\eta/2`$. Its total mass differs from one by at most that amount. Normalization adds at most the same absolute sum error, giving TV at most $`\eta/2`$. The mixture weights are proportional to the individual table masses, with zero tables discarded. Approximate the finitely many hard unary indicators by positive fields with arbitrarily small additional TV, possible by continuity at each positive total mass. This proves (1) with a strictly positive legal mixture. The count is existential, with no efficiency assertion.

## Stress tests and scope

**Biased pairs.** In a two-half example take $G$ equal to one within each half and $a$ across, with precisely the cross-half edges forbidden. This is a rank-two unit Gram for $`0\lt a\lt1`$. Suppose $`\mu=\mathbb E_P s_i\ne0`$ and let $`a=n^{-5/4}`$. Omitting centering and all sign corrections would leave a tilt by

```math
 Q'=a S_1 S_2,\qquad S_j=\sum_{i\ \mathrm{in\ half}\ j}s_i .
```

Here $`\|D\|_F=n^{-1/4}/\sqrt2`$. Under $P$, $`Q'-a\mu^2n^2/4`$ divided by $`n^{1/4}`$ is tight by bounded variance of the normalized half sums. Yet Jensen in the second half gives

```math
 \ln\mathbb E_P e^{Q'}\ge\frac n2\ln\mathbb E_P\exp(a\mu n s_1/2)
 \ge a\mu^2 n^2/4+c_p n^{1/2}
```

for large $n$ by positive variance and Taylor expansion. Hence the normalized likelihood ratio tends to zero in $P$ probability and TV tends to one by the bounded overlap formula. The centered construction avoids this effect.

**Large bounded leakage.** Even centered deletion alone can fail. In the same example take zero fields, $`J\gt0`$, and $`a=C/n`$ with $C$ a large fixed constant. Now $`Q`$ is tight under $P$, but the all-positive word alone contributes $`\exp(n(CJ+\ln p(+,+)))`$ to the normalizer. This is exponential for sufficiently large $C$. Again TV tends to one. Both examples test a deletion rule. One can alternatively use two orthogonal directions here.

**Sparse leakage.** A constant-color graph of nonzero forbidden entries can be eliminated exactly by the first partition trick, even with unbounded squared leakage. Also one can first isolate $`O(\log n)`$ exceptional vertices as singleton Gram blocks at additive log determinant cost $`O(\log n)`$, then apply (1) to the rest. Sparsity by fraction of edges alone gives neither the coloring nor the norm premises. For instance a forbidden clique of size $`\lceil\sqrt n\rceil`$ in an all-ones Gram violates both, with only $`O(n)`$ forbidden ordered pairs.

MIX confirmed the relevance of the transfer if an optimum log determinant gap can be shown. Their current lower-bound investigation proceeds separately. No separation of exact and approximate matrix costs or necessity result is claimed here. Reopen on a regime with large absolute operator norm that cannot be removed by bounded coloring or a few isolated vertices. Recipient feedback is separate from proof review. Independent verification and priority remain open.

**Replay.** The proof is by hand. [Lean](i20-synth-leakage.lean) checks the scalar geometric budget, assignment moment and Gaussian square completion. [Python](i20-synth-leakage.py) checks exact partition identities on a signed triangle with a tail, compares connected multigraph weights with rooted closed walks through eight edges, and verifies assignment moments. Numerical tests check forbidden and within-pair coefficients on biased tables for either sign of $J$ and the one-dimensional density integral. These finite tests do not certify the infinite series or asymptotic claim.

```sh
python3.13 -B metrics/information-dec20/i20-synth-leakage.py
p="$PWD/metrics/information-dec20/i20-synth-leakage.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
node graph/github_math.cjs metrics/information-dec20/i20-synth-leakage.md
node --test graph/test_markdown_math.cjs
```
