# Width when the paired directions have small rank

**Claim checked.** The assertion in `check-visible-rank` holds. This is the low visible rank implication [equation (28)](../overlapping-columns/rank.md) at `d7fe044e5952f3a7bb0bf08daf3a3dd2079c81f5`. This proof uses an exact cube of selected weights, a shift determined by exterior query bits, and a direct support argument at zero loss.

## Model and quantifiers

Fix $`0\lt\delta\lt1`$ and $`0\lt\alpha\lt1/5`$. The $n$ labels are partitioned into three selector groups and left and right payload parts $`L,R`$, each of the five sizes at least $`\alpha n`$. On binary words with selectors $`y_i`$, selector count $`u=\sum_i y_i`$ and payload bits $`x_v`$, let $c$ list all singles and unordered distinct pair products. Its dimension is $`D=n(n+1)/2`$. With $`P\gt(1+\delta)|L||R|`$, use all prices $`w\in K`$ defined after reducing bit squares by

```math
 w\cdot c=P(1-(u-1)^2)+\sum_{a\in L,j\in R}X_{aj}x_ax_j
     -\sum_{i,v}y_i b_{iv}x_v .
```

The weights vary independently in $`[1-\delta,1+\delta]`$. At each selector independently, each edge weight splits into arbitrary nonnegative amounts at its two ends, with $`b_{iv}`$ the resulting endpoint totals. Take any nonempty polytope $`Q\subset\mathbb R^D`$ with support $`h_Q`$. The rank $k$ is that of the dot product between $`\mathop{\mathrm{span}}\nolimits(K-K)`$ and $`\mathop{\mathrm{span}}\nolimits(Q-Q)`$. Assume nonnegative vectors of length $r$ satisfying

```math
 f(w)^\top g(c+z)=P-w\cdot c+h_Q(w)-w\cdot z
 \qquad(w\in K,\ c\text{ a word vector},\ z\in Q).
```

There is one row per price and one column per visible sum. Count each coordinate of this common factorization once. We show that for all sufficiently large $n$,

```math
 k\le\gamma n^2\quad\Longrightarrow\quad
 r\ge\lambda\frac{n^3}{(\log_2 n)^3},                                 \qquad (1)
```

with positive constants and a lower threshold depending only on $`\alpha,\delta`$. The argument fixes any redesign before choosing a test. It needs neither regularity nor bounds on the coefficients, the penalty above its stated minimum, or the vertex count.

## A common optimizer

Choose $k$ vectors in the second span whose restrictions as linear functionals on the first span form a basis of those restrictions. Let $M$ read their dot products with a price, using the zero map at rank zero. When $`Mw=Mw'`$, for every $`z,z'\in Q`$,

```math
 (w-w')\cdot(z-z')=0 .
```

Thus all comparisons on $Q$ agree throughout this fiber, including ties. An optimizer at one price exists by compactness and serves the whole fiber. The argument depends only on the rank of the **pairing**, even if both spans are much larger. See `sameFace` in [Routing.lean](Routing.lean).

Use the [exact section construction](section.md) with this observation and its stated $`\gamma`$. It gives $`T\ge\alpha n`$ tested selectors with blocks $`L_i,R_i`$ of size $`s=\lfloor c_* n\rfloor`$, where $`c_*=\alpha(1-\delta)/32`$. For a single edge set $F$, independently uniform signs $`\sigma_e`$ there give weights $`X_e=1+\delta\sigma_e`$ on $F$. Other weights are fixed functions of these signs alone. Every internal assignment in every tested block, simultaneously at the same matrix, has a completion in the fiber. Crossings to the complement pay the complementary end. For each $i$ at least $`s/8`$ right labels $`j\in R_i`$ have

```math
 H_{ij}=\{a\in L_i:(a,j)\in F\},\qquad m=|H_{ij}|\ge s/8 .
```

Call those columns selected. Here a column of weights is indexed by its right label. We will also use the factorization columns indexed by whole translated words.

Fix one common optimizer $`z_*`$ in this fiber. For each selector $i$ independently, choose a symbol equal to a star with probability one half, otherwise a uniform subset of $`L_i`$. Let $A$ be the symbol tuple, independent of the signs. Write $`A_i^0`$ for the corresponding subset, taking the empty set at stars. In block $i$ pay the entire edge to the right if its left endpoint is in $`A_i^0`$, and otherwise to the left. Choose a completion for each tuple and sign vector. Repeated prices use exactly the same row. The finite choices require no measurability.

Take the word with selector $i$ alone, payload $`S\subseteq L_i`$ on the left and $`R_i\setminus\{j\}`$ on the right, and no other payload. Denote its column after adding $`z_*`$ by $`g(i,S,j)`$. It is fixed independently of the signs and symbols. Internal edges of the payload cancel, and only crossing payments into the payload remain. Crossings out of the block pay nothing into it. Consequently

```math
 f(w)^\top g(i,S,j)
 =\sum_{a\in S\setminus A_i^0}X_{aj}
  +\sum_{a\in A_i^0\setminus S}\sum_{b\in R_i\setminus\{j\}}X_{ab}.
                                                                     \qquad (2)
```

The loss is exactly zero at $`S=A_i^0`$. At a star it is $`\sum_{a\in S}X_{aj}`$. A star and an ordinary empty subset can coincide in price. The sampling law still distinguishes the two symbols.

## Correlations of a single physical row

Assume $`r\le n^3`$ since larger widths suffice. Put $`B=12\ln n`$. Fix the whole tuple $A$ and average over the independent signs. Call coordinate $`\ell`$ active if its row entry is positive for some sign choice. On such a coordinate write

```math
 M_\ell=\max_\sigma f_\ell(w),\quad m_\ell=\mathbb E_\sigma f_\ell(w),
 \quad \mu_\ell=m_\ell/M_\ell,\quad
 v_\ell=\mathbb E_\sigma[f_\ell(w)\sigma]/m_\ell .
```

Each entry of $`v_\ell`$ has magnitude at most one. Call an active row heavy if $`\mu_\ell\ge e^{-B}`$. For any vector $a$ on $F$, independence gives $`\mathbb E e^{a\cdot\sigma}\le e^{\|a\|^2/2}`$ by the cosh bound. Under the probability law with density $`f_\ell/m_\ell`$ relative to the uniform signs, Jensen gives

```math
 a\cdot v_\ell\le\ln\mathbb E_\sigma[(f_\ell/m_\ell)e^{a\cdot\sigma}]
             \le\ln(1/\mu_\ell)+\|a\|^2/2 .
```

Taking $`a=v_\ell`$ gives $`\|v_\ell\|^2\le2B`$ for heavy rows. [Signs.lean](Signs.lean) checks this estimate directly.

Let $`v_{\ell,ij}`$ denote the projection onto $`(a,j)`$ for $`a\in H_{ij}`$. Call a heavy row informative at a selected column when $`\|v_{\ell,ij}\|\ge\tau=\delta/(2^{16}\sqrt B)`$. Within any one selector, the projections for distinct right labels are disjoint. Thus each row can be informative at most

```math
 J=2B/\tau^2=2^{33}B^2/\delta^2                                      \qquad (3)
```

times there. The same edge can occur at many selectors. No disjointness across selectors is used.

## Counting positive informative terms

At a star and a selected column, a fresh uniform query $S$ satisfies

```math
 \mathbb E_S\,\#\{\ell\text{ informative at }(i,j):g_\ell(i,S,j)\gt0\}
 \ \ge\ m/(256 B) .                                                 \qquad (4)
```

To see this, fix all the query bits outside $`H_{ij}`$. Let $`x\in\{0,1\}^m`$ denote the remaining ones. For each query define masses $`\beta_\ell=m_\ell g_\ell(i,S,j)`$ for active rows. By (2), expectation and evaluation at a maximum of each row respectively give $`\sum_\ell\beta_\ell\le2s`$ and $`\beta_\ell\le2s\mu_\ell`$. This is where positivity and using a fixed column throughout the sign experiment matter. Correlate (2) with the selected signs in this column to obtain

```math
 \sum_\ell \beta_\ell v_{\ell,ij}=d+\delta x,\qquad
 d=\mathbb E_\sigma\left[
       (\sigma_{aj})_{a\in H_{ij}}\sum_{a\in S\setminus H_{ij}}X_{aj}\right]. \qquad (5)
```

The vector $d$ can be nonzero. It is known once the exterior bits are fixed, since the weights were fixed as functions of the signs before any query. For the selected positions the correlations are exactly diagonal by independence.

Suppose at most $`m_0=\lfloor m/(128 B)\rfloor`$ positive informative terms occur. For large $n$ we have $`m_0\ge m/(256 B)`$ since $`m\ge s/8`$. Approximate the left side of (5) as follows.

1. Drop light rows. Their norm contribution is at most $`2sr e^{-B}\sqrt m\le\delta\sqrt m/256`$ for sufficiently large $n$.
2. Record the indices of the positive informative terms and round their masses down in steps of $`\delta/(256m\sqrt{2B})`$. Their projected norms are at most $`\sqrt{2B}`$. Rounding costs at most $`\delta/256`$ in norm.
3. The remaining heavy terms have projected norms below $`\tau`$ and total mass at most $`2s`$. Divide the sum by $`2s`$ to get a convex combination of these vectors and zero. Take the mean of $`m_0`$ independent samples from it and multiply back by $`2s`$. The expected squared error is at most $`4s^2\tau^2/m_0`$, since the centered cross terms vanish. Some sample list therefore costs at most $`2s\tau/\sqrt{m_0}\le\delta\sqrt m/256`$, using $`s\le8m`$.

The combined error is below $`\delta\sqrt m/64`$. The rounded list padded with blanks has alphabet size at most $`1+r(1+512sm\sqrt{2B}/\delta)`$ and each sample has at most $`1+r`$ choices. Both are at most $`e^B=n^{12}`$ for sufficiently large $n$. Thus the book of possible approximations, common to all $x$ with these exterior bits, has size at most $`e^{2Bm_0}\le e^{m/64}`$.

After subtracting $d$, predict each bit by the nearer of zero and $`\delta`$ with a fixed tie convention. A mistake costs at least $`\delta/2`$ at that coordinate, so there are at most $`m/1024`$ mistakes. Giving their positions suffices. The number of choices is bounded by

```math
 \sum_{a\le m/1024}\binom ma
 \le 1024^{m/1024}(1+1/1024)^m\le 2^{m/64} .
```

Including the book, at most $`2^{3m/64}`$ strings have a short description, since $`\ln 2\ge1/2`$. For large $n$ at least half the strings therefore require more than $`m_0`$ terms. This gives (4) after averaging the exterior bits, because $`m_0+1\gt m/(128B)`$.

## One charge per coordinate

For coordinate $`\ell`$, let $`G_{\ell i}`$ consist of all subsets $S$ for which $`g_\ell(i,S,j)\gt0`$ for **some** selected $j$ at selector $i$. Put $`u_{\ell i}=|G_{\ell i}|/2^s`$, $`U_\ell=\sum_i u_{\ell i}`$, and let $`R_\ell(A)`$ be the activity indicator above. Each $`G_{\ell i}`$ is fixed before drawing $A$. For a tuple with $`N_\star(A)`$ stars, summing (4) over at least $`s/8`$ selected columns per star, each with $`m\ge s/8`$, yields

```math
 \frac{s^2 N_\star(A)}{2^{14}B}
    \le J\sum_{\ell=1}^r R_\ell(A) U_\ell .                           \qquad (6)
```

Indeed at fixed selector and query a row contributes at most $J$ times by (3), and then only if active and the query belongs to its support. Averaging over the uniform query gives the corresponding fraction.

If an ordinary symbol at any $i$ belongs to $`G_{\ell i}`$, the corresponding true subset has zero loss in (2) for every sign choice. At a witnessing column the positive entry of $g$ forces $`f_\ell=0`$ for **all** those choices. The independent selector law therefore implies

```math
 \mathbb E_A[R_\ell U_\ell]
 \le U_\ell\prod_i(1-u_{\ell i}/2)\le U_\ell e^{-U_\ell/2}\le2.
```

Star hits can simply be ignored. [Reuse.lean](Reuse.lean) verifies this charge. No independence of the row activity indicators is needed. Taking expectations in (6) and using $`\mathbb E_A N_\star=T/2`$ gives

```math
 r\ge \frac{\delta^2 T s^2}{2^{49}B^3}.
```

Since $`T\ge\alpha n`$, $`s\ge c_* n/2`$ for large $n$, and $`B\le12\log_2 n`$, one may take $`\lambda=\alpha c_*^2\delta^2/(2^{51}12^3)`$ in (1). This also covers $`r\gt n^3`$. Every bound on the required size of $n$ depends only on the two prescribed constants. No choice of a different translation at each sign or a different factorization at each selector has been used.
