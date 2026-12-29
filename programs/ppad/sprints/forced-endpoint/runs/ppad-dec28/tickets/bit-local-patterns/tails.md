# A common rare region in every extension family

Here is a second signed sample, with much smaller subsets than in [the mixing construction](sample.md). It gives an exact-parity test after both scores have been redesigned. The region is specified before choosing the three patterns. The same sample and the same base work for all of them. Only the **number** of exceptional sizes will be bounded uniformly over all scores. The exceptional sizes themselves can depend on the scores.

Use the [repair sizes and laws](sample.md#laws-and-tests) with $`m=\Theta(n^{29/40})`$. The first case means the grouped or full-pool layers. The second means the ordinary candidate cubes. For a large absolute constant $`A=10^7`$, use

```math
 l=\lceil A n\ln n/m\rceil,\quad R_0=lm/n,\quad
 h_*=\lfloor m/(10^4 R_0)\rfloor,\quad u=n^{1/5}.
```

Give the second sample its own tagged sets, signs and selection probability as in [the word construction](sample.md#choosing-the-words) with $l$ replacing $k$. Write $`N_I,S_I`$ for its active and signed counts at a marked set $I$, and $`T_I=S_I/\sqrt{N_I}`$. Thus $`\ln N_I=\Theta(l)`$, with polynomial advice and at most $`8l`$ probes per word. This proof uses $`R_0\asymp \ln n`$, **outside** the first sample's stated range, so we give the required estimates below.

## High moments on every layer

One selection and sign table can be chosen so that, for every base $X$, every law above for $Y$ at each permitted size $j$ and all integers $`1\le d\le 2h_*`$,

```math
 \mathbb E T_{X\cup Y}^{2d}=(1+O(n^{-6}))M_{2d},
 \qquad M_{2d}=(2d-1)!! .                                   \qquad (1)
```

The pointwise estimate (2) in [the first sampling proof](sample.md#choosing-the-words) and its upper tail count condition apply since $`l\gg\ln n`$ and $`R_0=o(l)`$. At sign selection use $`p=2n^2`$ and $`4p h_*`$-wise independence.

First take fully independent signs. The constant term of $`T_I^{2d}/M_{2d}`$ is between $`1-d^2/N_I`$ and one by pairing, allowing collisions in the upper count and requiring distinct pairs in the lower. The coefficient of any fixed square-free product of $a$ signs is zero unless all those indices are active at $I$ and $a$ is even. Its absolute value is at most

```math
 (2d)^a N_I^{-a/2}.
```

Indeed designate one position per required odd multiplicity, pair the remaining positions and assign arbitrary active indices to these pairs. There are at most $`(2d)^a`$ choices of positions and at most $`M_{2d}`$ pairings. The remaining index assignments cost $`N_I^{d-a/2}`$. This relative estimate avoids a loss exponential in $d$ at small $a$.

For two independent extensions $`I=X\cup Y`$, $`I'=X\cup Y'`$, the normalized overlap of their active index sets is

```math
 \rho=\frac{N_{I\cap I'}}{\sqrt{N_I N_{I'}}}
   =(1+O(n^{-8}))(1+\theta)^{-|Y\setminus Y'|},
 \qquad \theta\gt l/(2n).
```

For each fixed $Y$ the probability of missing fewer than $`m/1000`$ of its marks in $`Y'`$ is at most $`e^{-m/25}`$ for large $n$. To see this take $`a'=\lfloor m/1000\rfloor`$, choose $`a'`$ exceptions among $j$ and use the common inclusion bound $`(3/4)^{j-a'}`$ for the other marks. The binomial factor is at most $`(em/a')^{a'}`$, and $`j\ge m/4`$. Otherwise $`\rho\le e^{-R_0/5000}`$, since $`\ln(1+\theta)\ge l/(4n)`$. Always $`\rho\le1`$.

The sign-space second moment of the averaged part of degree $`1\le a\le 2d`$ is at most $`(2d)^{2a}\mathbb E\rho^a`$ by counting common supports. Its sign-space norm of order $p$ is therefore at most

```math
 (2d)^a(p-1)^{a/2}
 \left(e^{-aR_0/10000}+e^{-m/50}\right)\le n^{-40}
```

by the [Boolean moment bound](https://arxiv.org/pdf/2105.10386#page=262). For the last inequality the prefactor is at most $`n^{3a}`$, $`R_0\ge A\ln n`$ and $`a\le4h_*`$. These moments agree with those under the stated limited independence. Markov at $`n^{-10}`$ per part and the same $`\exp(O(n^2))`$ union bound give (1). The [additional sign bounds](sample.md#additional-uniform-bounds-and-implementation) with $`R_0,l`$ in place of $`R,k`$ hold too. Their order-$`p`$ pairing estimates suffice since $`R_0\ge10^7\ln n`$. This does not require (1) for arbitrary reweightings.

## One polynomial across all sizes for each base

For fixed $X,V$ define $`J=\lceil 10 R_0\rceil`$. In $`S_{X\cup Y}`$ retain just the terms requiring at most $J$ new marks, giving a degree-$J$ polynomial $`S'`$ in the reserved bits. Put $`v=\ln(1+\theta)/2`$, $`N_0=2^l(1+\theta)^{|X|}`$ and

```math
 P(Y)=\frac{S'(Y)}{\sqrt{N_0}}
       \sum_{a=0}^{J}\frac{(-v|Y|)^a}{a!}.
```

This real polynomial has degree at most $`2J`$, is fixed for all sizes and approximates $T$ on the entire truncated family. Since $`v m\le R_0/2`$, the exponential remainder is at most $`(e/20)^{J+1}`$ by the real Taylor bound. Combining it with (2) of the first sample proof and the additional sign bounds gives, uniformly for $`|Y|\le m`$,

```math
 P(Y)=(1+O(n^{-8}))T_{X\cup Y}+O(n^{-100}).                 \qquad (2)
```

In detail, the truncated numerator divided by $`\sqrt{N_{X\cup Y}}`$ differs from $T$ by at most $`e^{-R_0/4}`$. The ratio of the square roots of counts is $`(1+O(n^{-8}))e^{v|Y|}`$. Multiplication of the Taylor error by $`e^{R_0/2}(n^2+1)`$ is harmless.

For each specific support $`D\subseteq V`$, $`|D|\le J`$, the coefficient of $`S'/\sqrt{N_0}`$ is at most $`2n^2 e^{vJ}`$ in magnitude by the sign bound for exactly those new marks. There are at most $`(2n)^J`$ supports. The Taylor factor has coefficient norm at most $`\sum_{a=0}^J (vn)^a/a!\le(2n)^{J+1}`$. Hence $`\ln\|P\|_{\rm coef}\le O(R_0\ln n)`$.

For any integer $`1\le h\le h_*`$ take

```math
 W=P^{2h}/M_{2h}.
```

On every permitted layer the triangle inequality for norms, (1) and (2) give

```math
 \mathbb E W=1+o(1),\qquad \mathbb E W^2\le e^{O(h)},\qquad
 \sup_{|T|\le u}W\le (C u^2/h)^h .                          \qquad (3)
```

Indeed the relative norm error from (2) is $`O(n^{-8})`$ since each true norm is bounded below by a constant. Raising to the power $`4h=o(n)`$ still gives relative error $o(1)$. Use $`(h/e)^h\le h!\le M_{2h}`$ and $`M_{4h}\le(4h)^{2h}`$. The log coefficient price for $`2W`$ is at most $`O(hR_0\ln n)`$, and the group degree of $`P^h`$ is at most $`2Jh`$.

## Exact parity forces all three patterns in this region

Assume the [exact model](groups.md#the-observations) with $`\ln H\le C_0 n^{3/5}`$, orienting the exceptional pair as there. Fix $`h=\lceil C_1 n^{3/5}/\ln n\rceil`$ for a sufficiently large constant depending on $`C_0`$. Eventually $`h\le h_*`$. On every **full-pool or grouped** family, in the interval $`[\lceil m/4\rceil,m]`$, all but $`O(n^{3/5})`$ rejecting sizes have the following property simultaneously for the three cells,

```math
 \Pr_{\pi_j}\{\text{specified cell},\ |T|\gt u\}
          \ \ge\ \exp(-O(n^{3/5})).                         \qquad (4)
```

Indeed apply [the common size bound](counts.md#a-single-weight-for-many-sizes) with the one weight $`2W`$ of log price $`O(n^{3/5}\ln n)`$. Its mean is at least one by (3). On each successful rejecting layer and for each $`F=f,g,fg`$ we have $`\mathbb E W F\ge 1/4`$. The contribution from $`|T|\le u`$ is at most $`H^2(Cu^2/h)^h\le1/8`$ since $`\ln(h/(Cu^2))\ge(\ln n)/6`$ eventually. Only the specified cell has positive $F$ on this layer. Its weight above the cutoff must be at least $`1/(8H^2)`$. Cauchy–Schwarz with (3) proves (4). In contrast with a tail somewhere under an aggregate law, the **same base, same pool, same size and same sample condition** work for the three occurrences. The actual inputs necessarily differ.

For the unconditioned grouped law one may also use [the squared test](groups.md#simultaneous-consequences) directly with $`p=P^h`$ and no coefficient charge for it. The central sizes have probability tending to one and (3) gives $`\mathbb E_\mu W\ge1/2`$. The degree is $`O(n^{3/5})=o(m)`$. This gives a positive fraction of each corresponding absolute weight in its own cell. For (4) we used the stronger localization by size.

## If a required pattern is absent

Suppose the rejecting answers on **one** full-pool or grouped family miss even one of the three cells whenever $`|T|\gt u`$ on every rejecting size in the interval. Then completing all accepting inputs without changing that absence requires

```math
 \ln H=\Omega(m)=\Omega(n^{29/40}).                          \qquad (5)
```

For a direct proof take $`h=\lfloor c m/R_0\rfloor`$ with $`0\lt c\le10^{-4}`$ small enough that the exception count in the common size bound is below $`m/8`$ when $`\ln H\le c' m`$. This is possible because $`\ln B_0=\Theta(\ln n)`$ there and $`\ln\|2W\|_{\rm coef}=O(cm\ln n)`$. Choose $`c'\gt0`$ sufficiently small after $c$. Now $`h\ln(h/(Cu^2))=\Omega(m)`$ since $`R_0=\Theta(\ln n)`$. The same calculation forces all three cells at high $`|T|`$ on some common rejecting size, a contradiction. For a fixed AND orientation, absence of the positive cell of either individual score gives this cost on **that score** alone by using just its test.

The conclusion also holds for any polynomial-advice sample satisfying (1)–(3) at the specified costs. These estimates are a sufficient criterion. We do not assume that every arbitrary signed sample has large tails. The tests use no oracle beyond the two required bits. They are inequalities on the surviving membership polynomials.

## Price and use of the diagnostic

The underlying additional sample uses at most $`8l`$ membership probes per signed word and $`e^{O(l)}`$ active words. The polynomial $P$ and the weight $W$ are analytic tests on the common cube. They may use real coefficients and knowledge of the whole base. They require no extra returned bits. A literal coefficient table for $P$ uses at most $`(2n)^{2J}`$ entries. A degree-$`4Jh`$ table for $W$ uses at most $`(2n)^{4Jh}`$ entries. One support check on the reserved bits would use at most its degree many probes. The coefficient bounds above charge the normalized absolute sums, allowing aggregation over fixed marks. They do not imply polynomial-size physical printing of these collected lists. In particular counting all copies in an uncollected expansion can cost more. The polynomial-size boards in this investigation use only the actual tagged counts.

At $`h=\lceil 32 u^2\rceil`$, (3) also shows that on every permitted layer $`|T|\gt u`$ has probability at least $`e^{-O(u^2)}`$. Indeed on the complement $`|P|\le 2u`$ by (2), so the weight there is at most $`(4eu^2/h)^h`$. Apply Cauchy–Schwarz on the remaining event. Thus the event is available before exposing the scores. The same proof holds with $u$ replaced by $`n^{1/10}`$. This observation will be used to check how much the occurrence conclusion by itself can detect.
