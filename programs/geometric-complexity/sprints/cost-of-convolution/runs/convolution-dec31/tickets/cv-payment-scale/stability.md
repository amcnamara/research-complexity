# Two rank lower bounds under signed errors in the payments

**Author candidate for [faces](../../../../../../OBLIGATIONS.md).** On the supplied incident facets both ranks withstand an absolute error of

```math
                      \varepsilon\ \le\ \frac{1}{1024 b^2 n^2} .        \qquad (1)
```

Here $b$ counts original positive inequalities. Error is the **sum over rows of their individual maximum absolute payment errors** on the whole table. The rank tests include the nonwinning negative vertices. Even the rows with positive original multipliers alone satisfy the lower bounds. The argument does not assume a lower bound on any multiplier or a bound on the diameter of either lift.

## Data and order of choices

Use [the two-part family](../cv-target-rows/rows.md#a-single-face-with-two-families-of-tests) at `75ff62e00cfef754f903a8a77798960d42293bf3` with [the scope of the exact check](../cv-check-target/review.md) at `495474b10c2286363154359abe58c33057adac47`. Write $`C_n`$ for the binary moment hull of singles and unordered pair products, $`D=n(n+1)/2`$. In one supplied real identity $`R=C_n+Q`$ charge $a$ inequalities for a negative lift of $Q$ and $b$ for a positive lift of $R$. Both images are nonempty polytopes. Fibers may be unbounded, equations are free, and all signed real prices and all ties use this same pair. The test applies afresh after arbitrary redesign. It uses only a cap on $b$ and therefore applies also under the corresponding cap on $`a+b`$.

Fix any edge and use the normalized coordinates of the supplied face. Let $X$ consist of **all** displayed words of its base face, in moment coordinates. Let $`V=\mathrm{vert}(Q)`$. For each pair fix a positive preimage over $`x+q`$ and let $`s_i(x,q)\ge0`$ be its slack at original row $i$. Equal sums may have different preimages. The table is fixed before the exceptional sets below are selected.

Here are the features of the supplied tests used in the proof. Take $`m=t=\lfloor n/16\rfloor`$ and $`k=3\lfloor n/12\rfloor`$ for large $n$. The same proof works at fixed positive linear proportions within the supplied layout budget. A label consists of $t$ orders $`\pi`$ on $m$ payload bits and $`A\subseteq[k]`$ of size $`k/3`$. Use any exposing price $u$ with the specified restriction, rescaled so the target deficit on $X$ is exactly the following function $H$.

Each ordinary mode uses its assigned order. The auxiliary modes include [the six permutations of each initial triple](../cv-target-rows/facets.md#where-the-extra-equalities-come-from) with all remaining labels fixed in increasing order. In a mode with payload set $S$ and positions $`d_i`$,
```math
       H=\sum_{i\in S}(2d_i-1)-|S|^2
        =2\,\#\{(j,i):j\notin S,\ i\in S,\ d_j\lt d_i\}.
```
A prefix is tight. The singleton in position two has deficit two. Fix $`x_0`$ as the empty payload in the first ordinary mode, tight for every label.

On the second part $`H=(T-1)(T-2)`$ with $`T=x_1+1-x_2+\sum_{j\in A}v_j`$. In particular for $`x_B`$ having $`x_1=0,x_2=1,v=\mathbf1_B`$ the deficit is two at disjointness and zero at one or two hits.

In all cases $`0\le H\le2n^2`$. By the supplied face argument there is an actual ambient target facet through the prescribed edge per label, also exposing a positive facet. The proof below uses only the restriction, so every exposing extension with this normalization is covered.

For any positive supporting certificate with multipliers $`\lambda_i\ge0`$ let $`I=\{i:\lambda_i\gt0\}`$ and write

```math
  Y_i(x,q)=\lambda_i s_i(x,q),\qquad
  \sum_{i\in I}Y_i(x,q)=H(x)+h_Q(u)-u(q).                            \qquad (2)
```

Here $`h_Q`$ denotes support. This identity follows by equality of the support slacks in the certificate and additivity under the sum, including every maximizing pair. Equation terms vanish on the table. Ordinary LP duality gives such certificates with free equations and possibly unbounded fibers since the visible optimum is finite and attained.

Allow any real arrays $`P_i`$ on the pairs, possibly chosen separately for each price and certificate. No sign, affinity or total-sum constraint is imposed on them. Assume

```math
               \sum_{i=1}^{b}\|P_i-Y_i\|_{\infty,X\times V}
                    \le\varepsilon .                                 \qquad (3)
```

A larger table with this error bound suffices by restriction.

## Which ranks are measured

For possibly nonlinear readings use the formal space with basis $`e_{xq}`$ indexed by pairs. Let $W$ be spanned by

```math
                e_{xq}-e_{yq}-e_{xv}+e_{yv}
            \qquad(x,y\in X,\ q,v\in V).
```

Adjoin to $W$ all $`\sum_x d_x e_{x q_0}`$ with $`\sum_x d_x=0`$ and $`\sum_x d_x x=0`$ at any fixed $`q_0\in V`$ to get $G$. Changing the reference slice changes each such vector by a sum of mixed differences. For $`U=W,G`$ let $`r_U`$ be the dimension of the span of $`P_i|_U`$ for $`i\in I`$, equivalently the rank of the vector of changed readings on these tests. Using all $b$ rows can only increase the ranks. At zero error this definition reproduces the payment ranks on the corresponding preimage differences because affine constants cancel. For $W$ we keep the common tight word as well as all other displayed words. We make no stability claim on the smaller list $`\{x_B\}`$ alone.

## Simultaneous assertion

For $`b\le n^p`$ with fixed $`p\gt2`$, after fixing the table discard at most a fraction $`2^{-\Omega_p(D\log D)}`$ of the order arrays and $`2^{-\Omega_p(n)}`$ of the subset labels. For **every** remaining pair, every allowed price, every certificate and every perturbation (1)–(3),

```math
           r_G=\Omega_p(D),\qquad r_W=\Omega_p(n/\log n).              \qquad (4)
```

For $`b\le C_1D\log D`$ with fixed $`C_1\gt0`$ the first lower bound becomes $`\Omega_{C_1}(D\log D)`$ with the same order of mixed bound. In particular $`\varepsilon=n^{-(2p+3)}`$ works at the polynomial cap for all sufficiently large $n$, and $`\varepsilon=n^{-7}`$ works at the counting cap. The exceptional sets can depend on the edge, supplied lifts and table. No particular previously selected facet is promised. The proof counts failures of the two conclusions separately, so even different perturbations in the two tests are allowed.

## Step 1. Small supports without a conditioning loss

Fix $U$ to be either test space. Work on $I$ only. The true aggregate (2) annihilates $U$. For the following argument replace **one** of the readings on $I$ by (2) minus the sum of all the others on $I$. Denote the resulting arrays by $`Z_i`$. This is an algebraic device in the proof. It changes no supplied row or preimage. The replaced row on $U$ is a linear combination of the others, so the rank has not increased. The triangle inequality gives

```math
          \sum_{i\in I} Z_i=\sum_{i\in I} Y_i,\qquad
          \sum_{i\in I}\|Z_i-Y_i\|_\infty\le 2\varepsilon .            \qquad (5)
```

The active set is nonempty by the deficit-two entries. The vector of ones on $I$ is now a nonnegative dependence on the restrictions $`Z_i|_U`$. Split it as $`\sum_j w^j=\mathbf1_I`$ with each $`w^j\ge0`$ a nonzero dependence supported on at most $`r_U+1`$ rows, using at most $`|I|\le b`$ terms.

Indeed choose a nonzero nonnegative dependence of minimal support within the support of the current remainder. Its relation space on that support is one dimensional. Otherwise one can vary its positive coefficients along a nonproportional dependence up to a first zero, retaining a nonzero nonnegative relation on fewer indices. Rank-nullity gives the size bound. Subtract a positive multiple up to the first exhausted coordinate of the remainder, and repeat. This is the elementary support argument behind [the projection cone](https://personal.lse.ac.uk/Zambelli/papers/surveyextended%20formulations-Feb2010.pdf#page=3). The actual summands, including the multiples just described, have entries at most one.

For each term put

```math
  F_j=\sum_i w_i^j Y_i,\qquad
  L_j=\sum_i w_i^j Z_i,\qquad
  \eta_j=\sum_i w_i^j\|Z_i-Y_i\|_\infty .
```

Then $`F_j\ge0`$, $`\sum_j F_j=\sum_iY_i`$, $`L_j|_U=0`$, $`\|F_j-L_j\|_\infty\le\eta_j`$ and $`\sum_j\eta_j\le2\varepsilon`$. The signed readings need never themselves be nonnegative.

Choose any negative winning vertex $`q_*`$ and a target word $`x_*`$ of deficit two. At this cell the true component masses sum to two. Terms of mass less than $`1/b`$ together have mass less than one. Among the others there is a term of mass $`M=F_j(x_*,q_*)`$ with

```math
           1/b\le M\le 2,\qquad \eta_j\le2\varepsilon M .              \qquad (6)
```

This follows by summing errors against the retained total mass, including if the error is zero. No inverse of a matrix of restricted rows occurs. In what follows drop $j$ and denote the selected support by $J$.

## Step 2. Read the support at one common column

For each nonempty subset $`J\subseteq[b]`$ for which it is possible, fix **once from the original table** a column $`q_J\in V`$ with
```math
                       s_i(x_0,q_J)=0\qquad(i\in J).
```
Such a column exists for every support just used. Indeed $`q_*`$ qualifies by (2) at $`x_0`$ and strict positivity of the original multipliers on $I$. The chosen $`q_J`$ need not maximize the current price. A different certificate with the same selected support must use the very same comparison column in the proof.

The true component $F$ vanishes at $`(x_0,q_*)`$ and $`(x_0,q_J)`$. The changed component $L$ has zero mixed differences since $`W\subseteq U`$. Applying the four entries of the mixed difference based at $`x_0`$ gives
```math
               |F(x,q_J)-F(x,q_*)|\le4\eta\quad(x\in X).              \qquad (7)
```
All four errors are absolute. No other row's payment or negative deficit at $`q_J`$ has been bounded. In particular $`0\le F(x,q_J)\le H(x)+4\eta`$ by nonnegative domination at $`q_*`$. For $`H(x)=0`$ this is at most $`8\varepsilon M`$. At $`x_*`$ it is at least $`M-4\eta\ge M/2`$.

## Step 3. Quantitative rigidity of the six orders

For $`U=G`$ take $`x_*`$ to be the second-position singleton in the first ordinary mode. We show
```math
    F(x,q_J)\ \ge\ M/2
    \quad\text{on every nonprefix of every prefix mode}.             \qquad (8)
```
Here prefix modes include the ordinary and auxiliary orders. The second part of the display is not needed for (8).

The function $`g(x)=L(x,q_*)`$ is affine on the displayed words. In fact vanishing on the reference-slice dependencies holds on this slice too by the mixed identities. Assign the values on an affine basis. Every other value agrees with its affine extension by the dependency it forms with that basis. This qualitative step is exact, so there is no conditioning factor from that basis.

On each prefix mode $v$ we can thus write in the payload bits
```math
     g_v(S)=a(v)+\sum_{i\in S} l_i(v)
                     +\sum_{\{i,j\}\subseteq S}c_{ij} ,
```
with $`l_i`$ affine in the mode bits and symmetric $`c_{ij}`$ independent of the mode, by the singles and pairs display. All prefix values have absolute value at most $`\eta`$ because $F$ is zero there at $`q_*`$. The prefix increment at $i$ therefore satisfies
```math
         \Delta_i(v)=l_i(v)+\sum_{j\prec_v i} c_{ij},\qquad
                               |\Delta_i(v)|\le2\eta .                \qquad (9)
```

Take the six auxiliary modes beginning with distinct $i,j,k'$ in all orders. The signs of their permutations cancel every constant and every single position indicator. Each assignment of a label to a position among the first three has two completions of opposite sign. The remaining positions stay fixed. Hence $`l_i`$ cancels, and the signed sum of (9) is
```math
        -c_{ij}+(c_{ij}+c_{ik'})+c_{ik'}-(c_{ij}+c_{ik'})
                  =c_{ik'}-c_{ij}.
```
Thus incident coefficients differ by at most $`12\eta`$. Any two edges of the complete graph either meet or have a common adjacent edge. With $`c=c_{12}`$ this gives $`|c_{ij}-c|\le24\eta`$ everywhere.

For a nonprefix $S$ in any mode let $h$ denote its number of inversions, the count in the formula for $H$. Then $`h\ge1`$. Substituting (9) cancels the pairs within $S$, so
```math
      g_v(S)=a(v)+\sum_{i\in S}\Delta_i(v)
                     -\sum_{\substack{i\in S,\ j\notin S\\[0pt]j\prec_v i}}c_{ij}.
```
The selected positions form at most $`h+1`$ consecutive runs. The first element of every run after the first gives a distinct inversion with its immediately preceding unselected position. On each run the increments telescope between two prefixes, with absolute difference at most $`2\eta`$. Since the empty word also has error at most $`\eta`$,
```math
          |g_v(S)+ch|
            \le \eta+2(h+1)\eta+24h\eta\le29h\eta .                  \qquad (10)
```
At $`x_*`$ we have $`h=1`$ and $`|g(x_*)-M|\le\eta`$, hence $`|M+c|\le30\eta`$. At any nonprefix use (7) and the error at $`q_*`$ to obtain
```math
        F(x,q_J)\ge h(M-59\eta)-5\eta\ge h(M-64\eta)\ge M/2 .
```
The last bound uses (1) and (6). This proves (8). In particular a poor condition number in a lift cannot amplify the errors in (9).

## Step 4. A finite list independent of the changed readings

Every support $J$ having a comparison column gives the following fixed functions on the displayed words. Write $`d_i=\|s_i(\cdot,q_J)\|_\infty`$ on $X$ and set
```math
       p_i(x)=s_i(x,q_J)/d_i\ \text{ if }d_i\gt0,
       \qquad p_i(x)=0\ \text{ if }d_i=0 .
```
These are original nonnegative profiles, each bounded by one. For every $`T\subseteq J`$ use the set
```math
        E(J,T)=\left\{x\in X:\ \sum_{i\in T}p_i(x)
                                \ge\frac1{16bn^2}\right\}.            \qquad (11)
```
None of these sets uses a perturbed array, a price, a multiplier, or the choice of a winning column for that price.

For the selected component put $`\mu_i=w_i\lambda_i d_i/M`$ on $J$. We have
```math
       F(x,q_J)/M=\sum_{i\in J}\mu_i p_i(x),\qquad
       0\le\mu_i\le(2n^2+4\eta)/M\le4bn^2 .
```
Indeed each nonzero profile attains one, and every term is nonnegative. These bounds concern the products, regardless of the individual scales of $`d_i`$ and $`\lambda_i`$. Choose
```math
                         T=\{i\in J:\mu_i\ge1/(4b)\}.
```
The omitted terms contribute at most $`1/4`$ at any word. Two consequences follow.

* If $`H(x)=0`$, then $`\sum_{i\in T}p_i(x)\le4bF(x,q_J)/M\le32b\varepsilon\le1/(32bn^2)`$. Thus $`x\notin E(J,T)`$.
* If $`F(x,q_J)\ge M/2`$, the retained weighted sum is at least $`1/4`$. Since every $`\mu_i\le4bn^2`$, we have $`x\in E(J,T)`$.

This is the only extra subset needed because the perturbed dependencies can change with the certificate. A support by itself need not determine any one perturbed dependence.

## Step 5. Count the two failure sets

Write $`B(b,r)=\sum_{j=0}^r\binom bj`$ and
```math
           L(b,r)=\sum_{j=1}^{r}2^j\binom bj\le2^r B(b,r).
```
Out-of-range binomial coefficients are zero. A failure $`r_U\lt r`$ permits only supports of size at most $r$ in Step 1, hence at most $`L(b,r)`$ possible sets (11) across **all** failures, even with different perturbations.

**Order arrays.** If $`r_G\lt K`$ occurs for any subset label, certificate, normalized extension and error, (8) and (11) select precisely the nonprefix words on the prefix part. The unique omitted subset at each size in each ordinary mode recovers that mode's order. At most $`L(b,K)`$ arrays can admit even one such failure.

**Subset labels.** If $`r_W\lt\ell`$ occurs for any order array, certificate, normalized extension and error, apply Steps 1, 2 and 4 at **each** disjoint $B$, with $`x_*=x_B`$. Some set (11) contains that word while excluding every one-hit and two-hit word for the same $A$. Different disjoint entries may use different sets. For every set $E$ on the fixed list take the rectangle
```math
  \{A: |A|=k/3,\ x_{B'}\notin E
           \text{ whenever } |A\cap B'|\in\{1,2\}\}
      \ \times\ \{B:x_B\in E\}.
```
It has no singleton intersection. Its disjoint pairs form a valid set because crossed entries remain in the rectangle. By [Kaibel and Weltge, corrected v6, proof of Theorem 1, pp. 2–3](https://arxiv.org/pdf/1307.3543v6#page=2), at most $`2^k`$ disjoint pairs belong to it. The [direct rectangle check](../cv-check-target/review.md) also proves this estimate by deleting one coordinate. A failing $A$ has all $`2^{2k/3}`$ of its disjoint entries covered. At most $`2^{k/3}L(b,\ell)`$ subset labels admit any failure.

**Rates.** All logs are binary. The $`N=(m!)^t`$ order arrays satisfy $`\log N\ge cD\log D`$ for some fixed $`c\gt0`$ eventually by the largest half of the factors. With $`b\le n^p`$ and $`K=\lfloor\gamma D\rfloor`$ use $`L(b,K)\le(2(b+1))^K`$. A sufficiently small $`\gamma\gt0`$ gives $`L(b,K)\le\sqrt N`$. At $`b\le C_1 D\log D`$ use $`m'=\lceil C_1D\log D\rceil`$ and $`K=\lfloor\gamma D\log D\rfloor\le m'`$. The binomial expansion at $`K/m'`$ yields $`L(b,K)\le(2\mathrm e m'/K)^K`$. Since $`\gamma\log(2\mathrm e C_1/\gamma)`$ tends to zero with $`\gamma`$, the same saving holds.

The fraction of failing subset labels is at most
```math
            \frac{2^{k/3} L(b,\ell)}{\binom{k}{k/3}}
                     \le (k+1)(2/3)^k L(b,\ell),
```
using the modal term of the binomial distribution with parameter one third. For $`\ell=\lfloor\beta k/\log n\rfloor`$ take $`0\lt\beta(p+1)\lt\log(3/2)`$, since $`\log(2(b+1))\le(p+1)\log n`$ eventually. The counting cap also meets the polynomial estimate with $`p=3`$. This proves (4) and the larger counting rank on a product of large label sets. The cap substitutions in (1) use $`1024 n^{2p+2}\le n^{2p+3}`$ and $`1024(C_1D\log D)^2n^2=O_{C_1}(n^6\log^2 n)`$, respectively.

The two ranks are tested on the same incident facets, with no shared small-support decomposition required. No nested claim about perturbed minimal dependencies follows from this proof.
