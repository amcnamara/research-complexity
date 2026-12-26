# The square-root range of the centered pigeonhole lift

Take $n\ge2$ holes, $d\ge1$ surplus pigeons, $m=n+d$ and

```math
R=m+n\binom m2+m\binom n2,\quad
I(d,n)=\int_0^1u^{d-1}(2-u)^n\,du,\quad U=R I(d,n).
```

**Result.** For $1\le d\le n$, the minimum real coefficient masses $`T_F`$ with functionality and $T$ without it satisfy

```math
\frac{U}{24}\exp\left(-\frac{(d-1)^2}{n+d-2}\right)
\ \le\ T_F\ \le\ U,\qquad T\ge T_F. \qquad (1)
```

In particular $`T_F=\Theta_C(U)`$ uniformly for $`d\le C\sqrt n`$ as $n$ grows. This closes the polynomial gap in the matching-domain comparison in [Tripodo, Hexagon 2611.01187v1](https://hexagonmath.org/pdf/2611.01187v1), Proposition 14 and Lemma 15, in that range.

**Limit of the construction.** For a mass-one signed measure, let its peak be the largest absolute mass of a permitted column. Its best objective under rescaling is the reciprocal peak. The [previous two-surplus construction](../ge-surplus/proof.md) extends to every $m$. The ratio of $U$ to this objective is bounded along a sequence with $n\to\infty$ **exactly when** $`d=O(\sqrt n)`$. The same criterion holds even after optimizing over all one-hot extensions whose **every single-row deletion** equals the specified centered measure on $m-1$ rows. Fixing only the tight marginals would be a different requirement. This limitation gives no converse for arbitrary duals or the true functional minimum.

## Same relation and cost

Use [Potechin–Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), Definitions 5–9, Remark 10, Proposition 12 and §4 question 1. On any $mn$ input bits the output can be any violated clause. There are $m$ empty rows and $`n\binom m2`$ same-hole pairs as possible violations, plus $`m\binom n2`$ within-row pairs when functionality is included. A column is a violation indicator times any conjunction of positive or negative literals. Charge total absolute coefficients in a pointwise identity equal to one on the entire cube. There are no charged Boolean or twin identities, extra variables, degree caps, errors or algorithmic access assumptions. Pairing a proof against any mass-one witness of peak $b$ gives $`1\le b\sum|c_i|`$. This lower bound also covers integers.

For reference, Tripodo's functional upper counts empty rows plus column excess minus row excess, where the excess is the number of marks after the first in that line. Specify both the first and the later mark and forbid all marks before the first. Together these $R$ signed terms sum to $d+z$ where $z$ counts empty holes. Expand $`1/(d+z)=\int_0^1u^{d-1}u^z\,du`$ by writing one factor $1-(1-u)$ per empty hole. For each set of $k$ holes this gives a cube requiring those holes empty, weighted by $`(-1)^k/(d\binom{d+k}k)`$. The absolute sum is $I(d,n)$. Products cost at most $U$ and stay legal or vanish. The subtraction of row excess uses functionality and need not be legal for $T$. Ignoring all but $n+1$ rows still gives $`T\le 2^{5(n+1)}`$ by Potechin–Zhang Theorem 2.

Before merging, the functional expansion has at most $`R2^n`$ terms, degree at most $mn$, maximum magnitude $1/d$ and $O(m)$ coefficient bits per term. Dense masks and precomputed denominators allow enumeration in $`O(R2^n mn)`$ bit operations including polynomial preprocessing, for example by the successive binomial recurrence. Merging cannot increase total cost. Every denominator divides $m!$ since its reciprocal is $`(d-1)!k!/(d+k)!`$, giving $O(m\log m)$ bits per merged coefficient. This upper bound uses rationals.

## The two surviving levels

Write $N=m-2$, $t=d-1$, so $N=n-1+t$. For $m\ge n$ define $`L_m`$ on maps of pigeons to holes. For row functions $`f_i`$ let $`a_i`$ be the mean over holes and $`g_i=f_i-a_i`$. Use the multilinear prescription

```math
L_m\left(\prod_i f_i\right)
=\sum_{|S|\le n}\left(\prod_{i\notin S}a_i\right)
\mathbb E_{\mathrm{inj}(S)}\prod_{i\in S}g_i. \qquad (2)
```

Here injections are uniform. Testing singleton functions determines a signed measure by multilinearity. Its mass is one, setting any test to one deletes the row, and any $n$ rows have the uniform injection law by expansion. For $m\gt n$ expanding the centered factors also gives the mixture of injections on $S$ with independent uniform rows elsewhere weighted by $`(-1)^{n-|S|}\binom{m-|S|-1}{n-|S|}`$, by the partial alternating binomial sum. This agrees with the normalized tight witness at $m=n+1$. All centered moments above order $n$ are set to zero.

Give all other boards zero mass. Empty rows and within-row pairs disappear even under further literals. Each remaining nonzero column fixes a pair to hole $j$ and allows arbitrary sets on the $N$ other rows. Use their indicators as the tests below. For $`|S|=n`$ let $`P_S`$ be the uniform permutation mean of the product of its $`g_i`$. For $`|S|=n-1`$ let $`A_S`$ be the uniform injection mean of that product and $`B_S`$ the mean conditional on omitting hole $j$. For this column $W$,

```math
n^2 L_m(W)=
\sum_{|S|=n}P_S\prod_{i\notin S}a_i+
\sum_{|S|=n-1}(2B_S-A_S)\prod_{i\notin S}a_i. \qquad (3)
```

All sets and products here run over outside rows. Indeed, at most $n-2$ selected outside rows allow both collision rows to be expanded in full in (2), giving zero on distinct images. With $n$ selected only the two means fit. With $n-1$ selected the remaining hole $h$ is uniform. The constant and two single centered terms together contribute $`(2n\mathbf1_{h=j}-1)/n^2`$. This proves (3) without a factor for assignments to unused rows.

## Retaining the omitted means

Let $`x_i=2a_i-1`$ and $`s_i=\sqrt{1-x_i^2}`$, twice the root mean square of $`g_i`$. Use the [Carlen–Lieb–Loss inequality](https://arxiv.org/abs/math/0508096v1), Theorem 1.1, in its normalized form. A uniform permutation average of a product is bounded in modulus by the product of row root mean squares. A direct proof is in [the earlier comparison](../ge-surplus/proof.md). This bounds $`|P_S|`$ and $`|A_S|`$ by $`\prod_{i\in S}(s_i/2)`$, inserting a constant row in the latter. For $`|B_S|`$ restricting the mean squares to $n-1$ holes multiplies the bound by at most $`(n/(n-1))^{(n-1)/2}\le\sqrt e`$.

The key is to apply the same inequality a second time. For $0\le k\lt N$, put $r=k/N$ and

```math
M_k=(1+r)^k(1-r^2)^{(N-k)/2}.
```

Then for all biases $`x_i\in[-1,1]`$,

```math
\frac{1}{\binom Nk}
\sum_{|J|=k}\prod_{i\in J}(1+x_i)\prod_{i\notin J}s_i
\le M_k. \qquad (4)
```

Give the first $k$ slots of row $i$ the value $`(1+x_i)/(1+r)`$ and all other slots $`s_i/\sqrt{1-r^2}`$. Its mean square is

```math
r\frac{(1+x_i)^2}{(1+r)^2}
+(1-r)\frac{1-x_i^2}{1-r^2}
=1-\frac{(x_i-r)^2}{(1+r)^2}.
```

In a uniform permutation the rows assigned to the first slots form a uniform $`k`$-subset, since each has $`k!(N-k)!`$ realizations. The average is the left side of (4) divided by $`M_k`$. This proves (4), with equality for equal $`x_i=r`$. This equality concerns the mixed norm estimate alone. Replacing every omitted mean by one earlier would have lost a factor $`2^k`$ at zero bias.

Set $`\beta=\binom Nt/(n^2 2^N)`$. For the peak $b$ of (2), applying (4) to the two levels yields

```math
\frac b\beta\le(2\sqrt e+1)M_t+\frac tn M_{t-1}. \qquad (5)
```

Drop the last term when $t=0$. Its ratio comes from $`\binom N{t-1}/\binom Nt=t/n`$. We have $`M_k\le\exp(k^2/N)`$ and, for $`k=o(N)`$, $`\log M_k=k^2/(2N)+O(k^4/N^3)`$ by the symmetric logarithm expansion.

For the comparison put $`F=2^{-m}\sum_{j=0}^n\binom mj`$. Tripodo's Lemma 15 gives the evaluation of the integral below. It also follows at every size by differentiating the binomial tail with success probability $u/2$ for at least $d$ successes and integrating from zero to one.

```math
I(d,n)=\frac{2^m F}{m\binom{m-1}n},\qquad
\beta U=\frac{4R F}{nm(m-1)}
=\left(4+\frac{4/n-2d}{m-1}\right)F. \qquad (6)
```

For $d\le n$, $`1/2\le F\le1`$, hence $`1\le\beta U\le4`$. Equations (5) and (6) give $`bU\le24\exp(t^2/N)`$, proving (1). For $n\ge4$ the cited matching lower bound is $mI(d,n)$, so the gain in guaranteed mass from (1) is at least $`R\exp(-t^2/N)/(24m)`$, of order $`n^2`$ throughout the square-root range.

## Identical biased boxes force the loss

Let all outside sets equal a $k$-set containing $j$, $0\lt k\lt n$. Use $p=k/n$, $x=2p-1$, $`D=(1-p)^k(-p)^{n-k}`$ and $`Q=D/(p(1-p))`$. Write $W'$ for the box with all outside sets complemented. A full permutation gives $D$. The pinned product is $`D/(1-p)`$ and the unpinned average is $`D(p/(1-p)-(1-p)/p)`$, giving $`2B_S-A_S=Q`$. Complementation changes each centered factor's sign. Thus (3) gives

```math
\begin{aligned}
L_m(W)/\beta &= 2^{n-1} Q(1+x)^t(1+(t/n)(1-p)),\\[0pt]
L_m(W')/\beta &=(-1)^{n-1}2^{n-1} Q(1-x)^t(1-(t/n)p).
\end{aligned} \qquad (7)
```

The gain in the first line, apart from the factor $`(1+(t/n)(1-p))/(2p(1-p))`$, is the exponential of

```math
H=t\log(1+x)+\frac n2\log(1-x^2)-nx\,\mathrm{arctanh}(x).
```

Take $`k`$ nearest to $`n/2+t/6`$. For $`\sqrt n\ll d\ll n`$ this gives $`x=t/(3n)+O(1/n)`$, hence $`H=(1/6+o(1))t^2/n`$ by Taylor expansion. Together with (5) and (6) the logarithmic loss is between $`(1/6+o(1))t^2/n`$ and $`(1/2+o(1))t^2/n`$. Here $`a\ll b`$ means $`a/b\to0`$.

For the whole range $`\sqrt n\ll d\le n`$, before rounding put $`x_0=t/(3n)\le1/3`$. Using $`\log(1+x_0)\ge x_0-x_0^2/2`$, $`\log(1-y)\ge-y/(1-y)`$ at $`y=x_0^2`$ and $`\mathrm{arctanh}(x_0)\le x_0/(1-x_0^2)`$ gives

```math
H(x_0)\ge tx_0-\left(\frac12+\frac{27}{16}\right)nx_0^2
=\frac{13t^2}{144n}.
```

Rounding changes $H$ by $O(1)$ since the derivative is $O(n)$ on $[0,1/2]$ here for large $n$. Also $`|L_m(W')/L_m(W)|\le\exp(-2tx)=o(1)`$ in this range.

Now allow any signed measure $\Lambda$ on maps whose single-row deletions are all $`L_{m-1}`$. Its difference from (2) vanishes on every test missing a row. Expand the complementary indicators on the one-hot support. The full product is the only term seeing the difference, so

```math
\Lambda(W)-(-1)^N\Lambda(W')=L_m(W)-(-1)^N L_m(W').
```

Thus at least one column has absolute mass at least $`(1-o(1))|L_m(W)|/2`$, independently of the top interaction. This proves the same divergent loss and logarithmic lower estimate under these prescribed deletions. For $d\gt n$, projecting to $2n$ rows already forces the peak at $d=n$, exponentially large since there $`\beta\ge1/((2n-1)n^2)`$ by the central binomial average. Also $`I(d,n)\ge1/d`$ and $`R\ge m`$. The comparison fails there as well. An unbounded $`d/\sqrt n`$ has a subsequence tending to infinity, establishing the stated criterion.

This proof leaves room for an extension that changes earlier marginals. In particular (7) does not rule out replacing a sequence of higher centered moments beginning below the last row, nor does it price all possible plain certificates.
