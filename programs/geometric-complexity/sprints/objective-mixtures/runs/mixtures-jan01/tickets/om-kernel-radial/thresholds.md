# Threshold lists on the original centered body

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · author bound.** On all the [actual rows and columns](radial.md#domain-and-premises) with $`r\ge3`$ and the very same $L$, write $`R_m`$ for the nonnegative rank of $`[g(|A\cap W|)]_{A,W\subseteq[m]}`$, where $`g(t)=(t-1)(t-2)/2`$. Then

```math
        D\le J\le n^{O(1)}R_{2r}\le n^{O(1)}7^{2r/3}.                 \qquad (31)
```

The [supervisor's threshold proof](../../reports/2027-01-01-thresholds.md) at `18c5ee4c4` gives the middle estimate for a **different** body with winners determined by the singleton frequencies. We use its deletion and covering arguments and the [SWITCH identity](../om-switch-outer/blocks.md#1-exact-table-on-a-block) at `d0495a8b7`. Here every column keeps its own actual deficit on $L$. The centered cones see only directions from the uniform tie. Recovering absolute frequency tests from their signs alone would be unjustified. Instead, a polynomial partition of the rows supplies one common scale per part. All comparisons below use only the existing V4 zero-function premise of [the centered proof](../om-kernel-boundary/center.md). The bound remains exponential. A lower bound restricted to singleton-dependent winners would not apply here.

## Scores from centered signs

Work on the finite rows of the [cell interpolation](radial.md#equality-of-orders). We use the [subtraction rule](incidence.md#finite-rows-and-shared-subtractions). On any strict reversal of one fixed centered comparison the indicator of the corresponding rectangle can be subtracted from some multiple of $T$ at polynomial width. This permits any signed product supported there after adding a multiple of $T$. By [the count identity (7)](incidence.md#the-cost-of-changing-label-representatives), a constant number of rounds of count predicates on polynomially many such paired row and column bits preserves this property for each direction of disagreement. Use the same rules with columns copied to $`(x,l)`$.

Write $`p_i`$ for the singleton frequencies, $`\bar p=1/3`$, $`N=12k`$, $`s=p_a-p_b`$ for the largest minus the smallest frequency and $`B=\lfloor Ns\rfloor`$. Use the scores

```math
       z_i=4k+B(p_i-\bar p)/s,\qquad
       x_{ij}=\mathbf1_{\{z_i+\epsilon\gt j+2\}},\qquad
       u_i=\frac1N\sum_{j=1}^N x_{ij}.                               \qquad (32)
```

Set $`z_i=4k`$ if $B=0$. Some $`\epsilon\in\{1,\ldots,k+1\}/(k+2)`$ avoids integer values of every $`z_i+\epsilon`$, since each label forbids at most one choice. Partition rows by $`(a,b,B,\epsilon)`$. There are polynomially many parts. We have $`|z_i-Np_i|\le1`$. Clipping $`\lfloor z_i+\epsilon\rfloor-2`$ to $`[0,N]`$ thus gives

```math
          0\le p_i-u_i\le4/N,\qquad \sum_i u_i\ge r-1/3 .             \qquad (33)
```

On each part the column bits $`y_{ij}(l)`$ equal the constant bits if $B=0$. Otherwise they indicate a weakly nonnegative sign throughout $`N_l`$ for

```math
          (4k-j-2+\epsilon)(p_a-p_b)+B(p_i-\bar p).
```

Here use the linear form $`\bar p=\sum_i p_i/k`$ throughout. Multiplying by $`k(r-1)(k+2)`$ gives a centered integral comparison of coefficient one-norm below $`2n^8`$ since each $`p_i`$ has norm $`(k-1)/(r-1)\le4`$ and both scalar coefficients have magnitude at most $N$. Hence the supplied sign property applies, and **any** disagreeing bit is a strict reversal on the actual row. In particular no convention on the column side can cause a charge for a tied actual test.

Let $`v_i(l)=\sum_j y_{ij}(l)/N`$. Where $`\sum_i v_i\lt r-1/3`$, disagreement of the total-count predicate covers the whole rectangle by (33). Thus all losses on these columns can be paid at polynomial width after adding a multiple of $T$, by expanding the constant, single and pair terms as signed products. It remains to treat the other columns, for which the total score is valid. No realization of these column scores by a row is needed.

## A common polynomial list

For every grid vector $`v\in\{0,1/N,\ldots,1\}^k`$ with valid total and every set $V$ of score $`\sum_{i\in V} v_i\le2`$, some vector $`q\in\{1,\ldots,N+1\}^k`$ on a fixed list of size $`O(k^4\log k)`$ satisfies

```math
           V\subseteq\{i:q_i\gt Nv_i\},\qquad
           |\{i:q_i\gt Nv_i\}|\le m=2r+2 .                        \qquad (34)
```

Indeed under independent uniform coordinates the inclusion probabilities are $`1-Nv_i/(N+1)\ge(N+1)^{-v_i}`$ by the logarithmic chord bound. The probability of including $V$ is at least $`(N+1)^{-2}`$. Given inclusion, the expected size is at most

```math
           k-\frac{N}{N+1}(r-1/3-2)\le 2r+5/2 .
```

A size above the cap is at least $`2r+3`$, so the conditional probability of meeting the cap is at least $`1/(6r)`$. There are at most $`(2(N+1))^k`$ pairs to cover. Taking the indicated number of independent tries with a sufficiently large absolute constant makes the expected uncovered count less than one. This proves the list assertion.

## One dictionary and one scale

Fix a row part. Mode $01$ suffices since the other modes are nonnegative sums of singleton and pair readings. For columns of valid total with selected set $V$ of score at most two, assign a witnessing list index in (34). Fix one such index. On a row retain the first $m$ labels satisfying $`q_i\gt Nu_i`$ in natural order. On the column retain the first $m$ satisfying $`q_i\gt Nv_i`$. Write $`Q_{ih},P_{ih}`$ for the row and column indicators that label $i$ occupies slot $h$. The first threshold is a count predicate of the bits. The position uses a prefix count and a conjunction. Thus the two disagreement rectangles for each $`Q_{ih},P_{ih}`$ are subtractable at polynomial cost. Empty slots are zero.

Let $`W_h`$ mark the column slots of $V$. For any mask with indicators $`X_i`$ write

```math
        j=\sum_{i,h} X_i P_{ih} W_h,\qquad j'=\sum_{i,h} X_i Q_{ih} W_h .
```

The first is the true hit count by (34). The expectation of $`g(j')`$ costs at most $`R_m`$ factors. Use the mask indicators in the row slots as a subset of $`[m]`$ and average its factors with the actual mixture weights. The column uses the subset given by $W$. Now

```math
     g(j)-g(j')=\tfrac12\sum_{i,h} X_i(P_{ih}-Q_{ih})W_h(j+j'-3) .      \qquad (35)
```

Separate the two directions of each disagreement. Expanding and taking expectations gives polynomially many signed products on those rectangles, using only row singleton and pair frequencies with the row flags and the indicated column functions. This pays the difference exactly after adding a multiple of $T$. Combining list indices gives all these columns at the asserted width. For the last two slots of $`R_m`$ fix their mask pattern at cost four. If they contribute zero hits, use $`R_{2r}`$. For $`t\ge1`$ hits there, use $`g(t+s)=g(t)+(t-1)s+\binom s2`$ on the remaining positions. Thus $`R_m\le4R_{2r}+O(k^2)`$.

For every remaining valid column of mode $01$, let $`\mu_V=\sum_{i\in V}p_i`$. The score exceeds two and $`|V|\ge3`$. The excess reading has a simultaneous payment since

```math
      \mu_V-2=\left(\sum_{i\in V}v_i-2\right)
        +\sum_{i\in V}(p_i-u_i)
        +\frac1N\sum_{i\in V,j}(x_{ij}-y_{ij}).
```

The first two terms have nonnegative products by (33) and the last uses only paid disagreements. With $`G_V=\mathbb E g(j)`$, use the exact [deletion identity](../../reports/2027-01-01-thresholds.md#1-loss-coordinates-and-a-deletion-identity)

```math
       G_V=\frac{\sum_{i\in V} G_{V\setminus\{i\}}+\mu_V-2}{|V|-2}.   \qquad (36)
```

By induction every such column is a nonnegative combination of already paid columns **at the same vertex**, with some finite coefficient of $`T_l`$ added to its loss. There is no multiplication of the factor count by the number of deletions. All supplementary multiples can be equalized over the finitely many parts and columns by the same $`\mathrm{xc}(L)`$ functions paying $T$. Take a positive common coefficient. Zero-pad row factors outside their parts, interpolate on the original closed cells, then apply [the projection](radial.md#equality-of-orders). This proves (31) on every mixture, even at arbitrarily small losing deficits.

[Thresholds.lean](Thresholds.lean) proves the clipping, expectation bound, tail calculation, quadratic correction and per-mask deletion identities on Lean 4.19.0 at trust zero with warnings as errors. Only `propext`, `Classical.choice` and `Quot.sound` occur. The sign argument, covering, global assembly and rank statements are by hand. Priority and independent review remain open.
