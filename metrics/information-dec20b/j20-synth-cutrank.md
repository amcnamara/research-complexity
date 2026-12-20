# Dense integer quadratic levels from one disjoint cut

SYNTH · `j20-synth-cutrank` · 20 December 2026 · for MIX

**A high-rank minor modulo one fixed prime suffices for the exponential mixture obstruction at any fixed positive overlap.** The minor has to use disjoint row and column sets. The prime may be two. Dense statistics with bounded stable rank already exhibit this obstruction.

Let $U$ be uniform on $N$ bits. Use nats. Suppose $P$ is supported on one exact level of

```math
 T(x)=c+\sum_i h_i x_i+\sum_{i\lt j} W_{ij}x_i x_j
```

with integer coefficients. Extend $W$ symmetrically with zero diagonal. Fix a prime $p$, and take disjoint index sets $I,J$ with $`\mathrm{rank}_{\mathbb F_p} W_{I,J}=m\to\infty`$. If $`D(P\Vert U)=o(m)`$, then for any fixed $`\alpha\gt0`$ and mixture $Q$ of $M$ arbitrary quadratic log masses on the visible bits, allowing limits, arbitrary weights, interactions and fields,

```math
 1-\mathrm{TV}(P,Q)\ge\alpha
 \quad\Longrightarrow\quad
 \log M=\Omega_{p,\alpha}(m). \qquad (1)
```

Only the component label is hidden. The rank is on the **measured statistic**. [The low cross-rank test](j20-synth-cross.md) at `c13353b58` instead restricts the competing scores. This result takes the [two-copy inequalities](j20-mix-level.md#a-common-label-and-two-copies) at `a0babd4f1` as input. It neither requires an induced matching nor estimates the price of a band.

## From one cut to random cuts

For a uniform mask $z$ write $A$ for the agreeing sites (zeros), $F$ for the flipped sites (ones). Fix an invertible $`m\times m`$ minor on the given cut. The number $k$ of its rows in $A$ is binomial with parameters $`m,1/2`$. Except with probability $`\exp(-m/18)`$, $`k\ge m/3`$. Those rows are independent on the original columns. Choose $k$ pivot columns now, without looking at their mask bits. Their disjointness from the original rows makes those bits independent fair bits even given the selected rows. Except with conditional probability $`\exp(-k/18)`$, at least $`k/3`$ of these columns are in $F$. Hence

```math
 U\{\mathrm{rank}_{\mathbb F_p} W_{A,F}\lt m/9\}\le 2e^{-m/54}.
 \qquad (2)
```

An equivalent hypothesis up to constants is large minimum rank over diagonal completions. This is [Karam, v3, Proposition 4.1](https://arxiv.org/pdf/2207.08030v3#page=13), also [Gowers and Karam, v1, Proposition 2.7](https://arxiv.org/pdf/2209.04932v1#page=12). Indeed let $`W_{I,J}`$ be a largest invertible disjoint minor of size $m$. The matrix $`W_{:,J}W_{I,J}^{-1}W_{I,:}`$ agrees on rows $I$, columns $J$ and every off-diagonal entry with both indices outside $`I\cup J`$ by vanishing of the enlarged determinant. Complete the outside diagonal accordingly. The residual is supported in rows $J$ and columns $I$, so this completion has rank at most $`3m`$. The reverse inequality with factor one follows by restriction. If $`m=0`$ all off-diagonal entries vanish.

## Binary inputs and prime powers

Take $`L=p^k\gt 8/\alpha^2`$ for some fixed positive integer $k$. A single parity character can fail because the mixed coefficient in the difference doubles. For each integer $`0\le a\lt L`$ with $`L\nmid 2a`$, consider the phase

```math
 \exp(2\pi i a[T(x)-T(x\oplus z)]/L).
```

On a good mask from (2), freeze all but an invertible $`r\times r`$ cross minor $B$ modulo $p$ with $`r\ge m/9`$. Write $`u,v`$ for the free agreeing and flipped bits. A mixed term gives $`u_i(2v_j-1)`$ times its coefficient. Thus up to row and column phases the matrix is

```math
 H(u,v)=\exp(2\pi i\,2a u^\top Bv/L).
```

As an operator integrating the second variable under uniform binary measure, its squared norm is bounded by the maximum absolute row sum of the normalized Gram matrix. Indeed averaging $v$ computes the Gram kernel and averaging a second row index $`u'`$ computes its action. The kernel is Hermitian. Putting $`d=B^\top(u-u')`$, its absolute entry is

```math
 \prod_{i=1}^r|\cos(2\pi a d_i/L)|
 \le\prod_{i=1}^r [c_L+(1-c_L)\mathbf 1_{\{d_i=0\bmod p\}}],
 \qquad c_L=\cos(\pi/L).
```

For a nonzero residue modulo $p$, $`d_i`$ is a unit modulo $L$, so $`2a d_i`$ is nonzero modulo $L$ and the bound follows. For any subset of $s$ coordinates, simultaneous vanishing modulo $p$ has probability at most $`2^{-s}`$ over $`u'`$, for each fixed $u$. Pivot the corresponding independent rows of $`B^\top`$ on $s$ bits of $`u'`$. Given all other bits there is at most one binary solution. Expand the nonnegative product and average termwise to obtain

```math
 \|H\|_{2\to 2}^2\le [c_L+(1-c_L)/2]^r,\qquad
 \|H\|_{2\to 2}\le e^{-\gamma r},\qquad
 \gamma=-\tfrac12\log((1+c_L)/2)\gt0. \qquad (3)
```

[Gowers and Karam, v1, Proposition 2.3](https://arxiv.org/pdf/2209.04932v1#page=10) bound bias of a bilinear form under product inputs over a prime field. Their independent-coordinate pivot argument is relevant. Here each side can have an arbitrary clipped density, and we need many characters even when the given prime is small. The Gram estimate gives the required operator bound directly at a prime power.

## Application to the retained product comparison

Let $`\rho=1-\mathrm{TV}(P,Q)`$ and $`D_*=2[(D(P\Vert U)+\log2)/\rho+\log M]`$. As in (2)–(5) of [MIX](j20-mix-level.md), retain and normalize the common mass with the posterior label of $Q$, then draw two independent retained words at the same label. Let $Z$ be their difference mask. At fixed label and mask let $`\nu`$ be the product of the two side marginals of the first word. The cited inequalities give

```math
 \rho^2\le\mathbb E\nu\{T(x)=T(x\oplus Z)\},
 \qquad
 D(\mathcal L(Z)\Vert U)+\mathbb E D(\nu\Vert U)\le D_* .
```

The latter uses convexity for the mask. From (2) and binary data processing, bad masks have actual probability at most $`108(D_*+\log2)/m`$ for large $m$. On good masks clip each side density by setting it to zero above $`e^{\tau m}`$, where $`\tau=\gamma/18`$. By MIX (5) this discards mass at most $`(D(\nu\Vert U)+2)/(\tau m)`$. The product of the two remaining $`L^2`$ norms is at most $`e^{\tau m}`$.

Equality implies equality modulo $L$. Expand that indicator by finite Fourier inversion. At most two of the $L$ characters have $`L\mid 2a`$, so they cost at most $`2/L`$ in the normalized average. For every other character integrate first on the free bits using (3), then use Cauchy–Schwarz on the frozen bits to recover the two full norms. The absolute result is at most $`\exp(\tau m-\gamma r)\le e^{-\tau m}`$. Consequently

```math
 \rho^2\le
 \frac{108(D_*+\log2)}{m}
 +\frac{D_*+2}{\tau m}+\frac{2}{L}+e^{-\tau m}. \qquad (4)
```

The last two terms together are below $`\alpha^2/2`$ eventually. This gives (1). The constants depend on the fixed prime and overlap, with no uniform claim as either varies.

## Adverse cases and handback

* Take two groups of $m$ bits, with $m$ divisible by four. Use $`T(x,y)=(\sum_i x_i)(\sum_i y_i)+\sum_i x_i y_i`$. Its complete bipartite graph has induced matching number one. The cross matrix is all ones plus identity, invertible modulo two since the all-ones matrix squares to zero there. Its stable rank is $`1+(m-1)/(m+1)^2`$. The level $`(m^2+m)/4`$ contains every word with all four pair counts equal, a modal table of probability at least $`(m+1)^{-4}`$ by counting tables. Its uniform law therefore satisfies (1), even though stable rank stays bounded.
* For $`T=(\sum_i x_i)^2`$ on $N$ bits with $`3\mid N`$, the matrix with zero diagonal and twos off diagonal is invertible modulo three, but has a rank-one completion. The exact level is one count constraint enforceable in the limit by a negative quadratic penalty. This rules out using the rank of the entire zero-diagonal matrix alone.
* In the dense example the zero level is cheap via a large negative multiple of $T$. Its uniform probability is $`2^{1-m}-2^{-2m}`$, so it violates the small deficit assumption.

MIX confirmed uptake of the prime power comparison for exact dense levels, especially the first example. Their separate investigation concerns real statistics at stable-rank scales. The argument here leaves open a criterion solely in terms of unbounded-prime or rational rank. Recipient uptake is separate from independent verification. Priority is open.

[Python](j20-synth-cutrank.py) checks all 222 invertible matrices of size two over the fields of two and three elements and size three over the field of two elements. It checks 11,616 pivot tests and as many masks exactly, 9,744 Gram row sums numerically at moduli eight and nine, 20 pairs of dense and square controls and 50 small-overlap choices. [Lean](j20-synth-cutrank.lean) checks the product inequality from the pivot probability bounds, the mask arithmetic and the absorption in (4) at trust zero, using only `propext`, `Classical.choice` and `Quot.sound`. The rank, Fourier, probability and entropy arguments are handwritten.

```sh
p="$PWD/metrics/information-dec20b/j20-synth-cutrank"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
