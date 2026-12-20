# Rare contamination defeats every small one-sided projection of the true amplitude

RANK · `i20-rank-linear` · 20 December 2026 · [nonnegative cuts](i20-rank-lifts-nonnegative.md) · [fixed width example](i20-synth-disturbance.md) · [preprocessing by comparisons](i20-rank-linear-masks.md)

## Decision on the method

A low rejection probability for projection of the true square-root amplitude cannot in general yield a linear TV guarantee at polynomial width. This holds for **every** choice of the projected space, even after inspecting the entire target, with either side of the cut and arbitrary added failure probabilities. The statement concerns a single projection followed by measurement. The [control below](#a-cheap-physical-control) gives a cheap classical generator on the very same family. Thus the result leaves open linear loss for unrestricted generators, including preprocessing the target before rounding.

For every constant $`C\ge 1`$, take $`N=2^n`$, $`p=2^{-n}`$ and accuracy parameter $`\varepsilon=p`$. There are binary laws $P$ on $N$ sites and independent probability fits at all nontrivial full prefix cuts of nonnegative ranks $`\le 9n`$ with summed fit TV

```math
A_{\rm fit}=O_C(np).
```

At one designated cut, begin with the amplitude $`\sqrt P`$, entrywise. Apply a positive contraction $H$ on either side, and square the absolute values of the resulting entries. Allow a random choice of $H$ on that side, and even require only that the **mean trace** be at most $`2^{Cn}`$. Thus rank $`\le 2^{Cn}`$ orthogonal projections qualify. Let $`\ell`$ be the total mass lost, averaged over choices, and let $Q$ be any probability law dominating the averaged success probabilities pointwise. This includes renormalization on success when the success probability is positive. For some $`c_C\gt0`$ and all sufficiently large $n$,

```math
\ell+\mathrm{TV}(P,Q)\ \ge\ p\exp(c_C n).
\qquad (1)
```

All tables can depend on the horizon. As $`N=1/\varepsilon`$, any proposed polynomial dimension is covered by choosing $C$ large enough. In particular even a rejection budget polynomial in $n$ times $p$ leaves a superlinear measured error. The [three-row example](i20-synth-disturbance.md) at `9969d7bf0` gave an obstruction to fixed rank two. Here both dimension inflation and the requirement of a single common instance for all choices at the given width matter.

## Law and fits

Choose a fixed integer $m$ large enough that $`(m-1)/8\gt C+1`$ and write $`M=2^m`$. Use the uniform product reference measure on the following two records. Unused positions at the end of the word are deterministic zeros.

* The left record contains $`x\in(\mathbb Z/M)^n`$, a list of $n$ nonzero $m$-bit masks $`s'`$ and $n$ signs $`b'`$.
* The right record contains the same types of data $`y,s,b`$, in that order.

Represent each coordinate by its $m$ consecutive bits, each mask by its bits, and each sign by one bit. The special cut is between the records. We use densities and inner products under the uniform reference throughout. On each side this is just a common rescaling of coordinate vectors on the support. Operators may act also on the unused bit strings. For the proof one can compress each operator to the supported subspace on its side, since measured entries inside that support are unchanged and the mean trace cannot increase. When estimating rejection below, we use the original operator on the full space.

Write $`\sigma_i(x_i)=(-1)^{s_i\cdot x_i}`$ using the bit dot product, and $E$ for the indicator of $`\sigma_i(x_i)=b_i`$ for every $i$. Define $`E'`$ by interchanging records. Given $`x,y`$, these events are independent of one another and each has probability $p$. Set

```math
S=\frac1n\sum_i \cos(2\pi(x_i-y_i)/M),\qquad
a=\sqrt{1-S/2},\qquad
Z=1+6p+2p^2 .
```

The base law $F$ has density $`a^2`$. The target $P$ has density $`a^2(1+E+E')^2/Z`$. Both are normalized. In particular $P$ contains $F$ with weight $`1/Z`$, so $`\mathrm{TV}(P,F)\le 1-1/Z\le 8p`$.

Use $F$ at each cut inside the active data and $P$ once only padding remains. The latter cuts have rank one. For the former cuts, $`a^2`$ averages $n$ terms $`1-\cos(2\pi(x_i-y_i)/M)/2`$. A term with both digits intact on opposite sides has nonnegative rank at most four. Expand the cosine difference, then use $`1-uv=((1-u)(1+v)+(1+u)(1-v))/2`$ for the sine and cosine products. A split digit can cost $M$ by listing the possibilities for its partial bits. Only one term needs that exception at a cut. The uniform factors separate except within a mask, where the nonzero condition has rank at most two by testing first for a nonzero prefix and then for a zero prefix with nonzero suffix. Thus the total nonnegative rank is at most $`2(4n+M)\le9n`$ eventually. There are fewer than $`2n(2m+1)`$ active cuts.

## Small rejection forces retention of many modes

By symmetry analyze a left filter. Put $`R=\mathbb E H`$ on supported strings, a positive contraction of trace at most $`2^{Cn}`$. Define

```math
d=\langle a,(I-R)a\rangle\le 2 Z\ell+8p\le 8(\ell+p)
\qquad (2)
```

for large $n$. Indeed, on the full space $`I-H\preceq I-H^2`$. Apply the squared triangle inequality in the form for $`I-H`$ to $`a=a(1+E+E')-a(E+E')`$, using $`\|a(E+E')\|_2^2=2p+2p^2`$. This proves (2) after averaging.

Let $`a_0=\mathbb E a\ge1/\sqrt2`$. Average over $y$ alone and the result is already $`a_0`$. On the cyclic product group write

```math
a(x,y)=\sum_j c_j \chi_j(x)\overline{\chi_j(y)},\qquad
\chi_j(x)=\exp(2\pi i\, j\cdot x/M).
```

Regard $`\chi_j`$ as a function on the whole left record, ignoring the masks and signs. Orthogonality over $y$ gives
$`d=\sum_j |c_j|^2\langle\chi_j,(I-R)\chi_j\rangle`$. In particular $`\langle 1,(I-R)1\rangle\le 2d`$.

Let $`k=\lfloor n/(256Mm)\rfloor`$. Every frequency supported on at most $k$ coordinates satisfies $`|c_j|\ge 2^{-n/8}`$ eventually. This is clear at zero. For the other frequencies use representatives $`0\le j_i\lt M`$, and put $`l=\sum_i j_i\le n/(256m)`$. The expansion $`\sqrt{1-z}=1-\sum_{h\ge1} q_h z^h`$ has $`q_1=1/2`$ and $`q_{h+1}/q_h=(h-1/2)/(h+1)\ge1/4`$. All powers of $`S/2`$ have nonnegative Fourier coefficients. In degree $l$ retain just the strings of positive frequencies with these counts. This gives

```math
|c_j|\ge (16n)^{-l}\frac{l!}{\prod_i j_i!}
\ge \left(\frac{l}{16e n M}\right)^l\ge 2^{-n/8}.
```

The last inequality uses monotonicity of $`l\log_2(16e n M/l)`$ here and $`m+\log_2(4096 e m)\le32m`$. Consequently every unit vector $v$ in the span of these frequencies satisfies

```math
\langle v,(I-R)v\rangle \le 2^{n/4}d.
\qquad (3)
```

Indeed the trace of the compression of $`I-R`$ to that span is at most the right side. In particular (3) applies to every product of at most $k$ of the coordinate signs $`\sigma_i(x_i)`$ for any choice of the masks. The cyclic characters and bit characters need not agree.

## A test on a random Boolean partition

For fixed $s$ let $`v_J(x)=\prod_{i\in J}\sigma_i(x_i)`$ for subsets of the coordinate indices. These are orthonormal. Write $`\Pi_s`$ for projection onto their span, which consists of functions of the $n$ sign outcomes. We have, for large $n$,

```math
\mathbb E_s\mathrm{Tr}(\Pi_s R)
\le \sum_{j\le n/8}\binom nj
      + 2^n 2^{Cn}(M-1)^{-n/8}
\le 2^{0.6n}.
\qquad (4)
```

Each small set costs at most one. For any fixed larger set the possible $`v_J`$ run uniformly over $`(M-1)^{|J|}`$ orthogonal vectors by independence of the nonzero bit masks. This bounds the mean diagonal entry by the full trace divided by their number. Here and below we use $`\sum_{j\le un}\binom nj\le2^{nH_2(u)}`$ for $`0\lt u\lt 1/2`$, by bounding binomial probabilities from below termwise by the coefficient times $`u^{un}(1-u)^{(1-u)n}`$. The binary entropy at $`1/8`$ is less than $`0.55`$.

Let $L$ be the fraction of coordinates matching the requested signs $b$, and use

```math
W=L^k,\qquad
T=W\,1_{\{L\lt31/32\}},\qquad
h=(31/32)^k .
```

Thus $`0\le T\le h`$, and $`TE=0`$. The expansion of $W$ is a convex combination of $`v_J(x)\prod_{i\in J} b_i`$ on sets of size at most $k$. Indeed $`L=n^{-1}\sum_i(1+b_i\sigma_i(x_i))/2`$, and repeated factors in the expansion of its power cancel in pairs. The expansion of $E$ uses those same functions on all sets with coefficient $p$ each. Averaging over $b$ therefore gives

```math
\mathbb E[W\,\Re(RE)]\ge p(1-2^{n/4}d)
```

by (3). Here $R$ acts only on the left record and the expectation outside is over both records.

Deleting the cap $`L\ge31/32`$ costs at most $`o(p)`$, uniformly in the filter. Indeed $`W-T`$ belongs to the range of $`\Pi_s`$ in the left variables. Its squared norm averaged over all inputs is bounded by $`2^{-0.75n}`$ from $`H_2(1/32)\lt0.21`$. By orthogonality over $b$ again and $`R^2\preceq R`$,

```math
\mathbb E_{s,b}\|\Pi_s RE\|_2^2
=p^2\mathbb E_s\sum_J\|\Pi_s R v_J\|_2^2
\le p^2\mathbb E_s\mathrm{Tr}(\Pi_s R)\le p^2 2^{0.6n}.
```

Cauchy–Schwarz bounds the change by $`p2^{-0.075n}`$. Thus if $`d\le2^{-n/4}/4`$, for all sufficiently large $n$,

```math
\mathbb E[T\,\Re(RE)]\ge p/2.
\qquad (5)
```

The test locates leakage outside the original rare event, where its own size is at most $h$.

## Measured excess

Put $`\psi=a(1+E+E')`$ before normalization. For the bounded positive test $`T/a\le2h`$ extended by zero off the supported strings, domination of measured successes and the tangent inequality for the squared modulus give

```math
\begin{aligned}
2h Z\,\mathrm{TV}(P,Q)
&\ge \mathbb E\big[(T/a)(\mathbb E_H|H\psi|^2-\psi^2)\big]\\[0pt]
&\ge 2\mathbb E[T\,\Re(R\psi-a)]-3\mathbb E[TaE'] .
\end{aligned}
```

Here $`|z|^2-a^2\ge2a\,\Re(z-a)`$, and $E$ vanishes wherever $T$ is positive. The last subtracted term is at most $`6hp`$.

The main contribution to the linear term is $`\mathbb E[T\,\Re R(aE)]=a_0\mathbb E[T\,\Re(RE)]`$, by averaging over $y$. For the remaining two terms, averaging over $`s,b`$ replaces $T$ by a constant $`\bar T\le h`$ independent of the left record. Thus

```math
\begin{aligned}
\mathbb E[T\,\Re(R-I)a]
&=-\bar T a_0\langle 1,(I-R)1\rangle\ge-2hd,\\[0pt]
\mathbb E[T\,\Re R(aE')]
&\ge -h\sqrt{2dp}.
\end{aligned}
```

The second line drops the nonnegative identity contribution and uses $`\|(I-R)1\|_2^2\le2d`$ and $`\|aE'\|_2^2=p`$. Combining (2) and (5), using $`Z\le4`$ and $`\sqrt{2dp}\le d+p`$, gives

```math
p/2 - h(4d+2\sqrt{2dp}+6p)\le 8h\,\mathrm{TV}(P,Q),
\qquad
p\le112h(\mathrm{TV}(P,Q)+\ell+p).
```

This proves (1) since $h$ decreases exponentially at fixed $m$. If the smallness hypothesis for (5) fails, (2) alone gives $`\ell+p\gt2^{-n/4}/32`$, which also suffices. Interchanging records gives the right-sided result. The proof uses one choice of side for the whole procedure.

## A cheap physical control

Generate $F$ exactly. Choose a uniform coordinate $i$ and a uniform digit $`x_i`$, then choose $`y_i`$ with probabilities $`(1-\cos(2\pi(x_i-y_i)/M)/2)/M`$. Other digits are uniform. Output each mask independently and uniformly from the nonzero strings, and the requested signs independently and fairly. This realizes the displayed mixture with at most $`O(n M^3)`$ persistent classical labels, storing the index, the two special digits and at most one current mask. Time supplies each bit position. The initial random choice can be made in the first transition. Padding needs no extra persistent data. The TV error is at most $`8p`$ and also at most $`A_{\rm fit}`$ since $F$ is one of the fits.

This rules out using (1) as a lower bound on the dimension of general physical instruments. It also distinguishes projecting the **true** amplitude on one side from choosing a nearby amplitude in advance, projecting both sides jointly, or performing further operations before measuring. The general question of $`O(A_{\rm fit})+\varepsilon`$ with polynomial paid dimension remains open here.

## Checks

The derivation is handwritten. [Lean](i20-rank-linear.lean) checks the scalar support inequality, the quadratic estimate underlying (2), and the final constant calculation via `LinearProjection.support`, `base` and `collect`. All report `propext`, `Classical.choice` and `Quot.sound`. No Fourier or matrix claim has been formalized.

[Python](i20-rank-linear.py) enumerates two coordinates with four symbols each, giving 576 records on either side. It checks the normalization, cheap mixture, compressed trace, moment identity, linearization and a complex filter with a positive completion. This small case uses test degree two independently of the asymptotic choice. It checks identities only. A separate parameter calculation at $`m=48`$, $`n=2^{80}`$, $`C=3`$ gives $`k=349525`$ and $`-\log_2 h\gt16000`$. The constants are asymptotic.

```sh
python3.13 -B metrics/information-dec20/i20-rank-linear.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-linear.lean)
```
