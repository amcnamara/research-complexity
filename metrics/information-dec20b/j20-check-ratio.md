# Stationary comparison through square tables of observed events

CHECK `j20-check-ratio`, starting at `46b49598f`. I confirm the [coordinator criterion and example](j20-ratio.md) at `74c954216` in chronological order. I knew the [scheduled comparison](j20-check-born-tv.md) before this review. The initial threats were an exceptional incoming posterior, a nonobservable subspace after restricting words and a future that leaves a mixture of amplitudes. After reading the criterion I tested it directly on a square table of completion probabilities, with a resolvent argument for general dimension and a separate rational recurrence in dimension two.

## External scope

[Adhikary et al., AISTATS 2021, Theorem 4.2 and Corollary 4.1](https://proceedings.mlr.press/v130/adhikary21a/adhikary21a.pdf#page=7) state an exact obstruction for hidden Markov models versus finite norm-observable operator models and a comparison with nonterminating uniform Born machines. An exact infinite-model obstruction alone would allow approximate finite-horizon fits whose tensors vary with position and horizon. The checked result excludes those fits at **any fixed whole-word TV below one**, for one stationary source and a single complex amplitude train of any fixed width, in chronological order. This supplies a concrete metric for the [approximation question at the end of Glasser et al., v2, section 4](https://arxiv.org/pdf/1907.03741v2#page=8). It does not require extending the equivalence of infinite models to finite horizons.

The two-state price counts a joint transition and bit emission, equivalently nonnegative tensor train width two. For [the state-emission convention of Adhikary et al., p. 5](https://proceedings.mlr.press/v130/adhikary21a/adhikary21a.pdf#page=5), four states suffice. Store the destination and emitted bit $`(i,b)`$, move from $`(j,a)`$ to that pair with probability $`(A_b)_{ij}`$, and read out $b$ deterministically. At stationarity these pairs have masses $`(A_b\pi)_i`$ for original stationary column $`\pi`$. No minimality claim for this conversion is needed.

## A minor that works on the whole simplex

Use the pinned matrices $`10 A_0=\left(\begin{matrix}5&1\\1&4\end{matrix}\right)`$ and $`10 A_1=\left(\begin{matrix}1&3\\3&2\end{matrix}\right)`$. Both are strictly positive and invertible. Their sum has diagonal $`3/5`$ and off-diagonal $`2/5`$, so the uniform initial column is stationary. Across a gap of $g$ unobserved steps the hidden distribution contracts toward it by $`5^{-g}`$ in TV, giving mixing of the observed process by stochastic contraction. Every word has positive mass.

For every probability column $`p=(u,v)^\top`$ use the same histories $01$ and $10$, in update order. Direct multiplication gives

```math
10^4\det[A_1A_0p,A_0A_1p]=-32u^2-120uv-44v^2\le -32(u+v)^2=-32 .
```

This avoids selecting histories by posterior. The two single-bit completion rows are $`(6,5)/10`$ and $`(4,5)/10`$, independent. The ratio

```math
R=A_0 A_1^{-1}=\frac17\begin{pmatrix}-7&14\\[0pt]10&-1\end{pmatrix}
```

has eigenvalues $`(-4\pm\sqrt{149})/7`$. The negative one is simple and strictly dominant in modulus. Strict positivity, invertibility, the two spanning conditions and spectral separation are open within the stochastic constraints. In general dimension use the minimum over the compact simplex of the sum of squared maximal prefix minors. A simple real isolated eigenvalue stays real under small real perturbations by conjugation and uniqueness.

## The observable table argument

Assume the three hypotheses from the pin in classical dimension $d$, with prefix and suffix lengths $l,h$. Take $`K=W^2+1`$ and $`L=l+2K^W-1+h`$. Suppose a block from an arbitrary probability column has an exact complex train of width at most $W$ ending in a vector of dimension at most $W$, scored by its squared norm.

Reserve the initial $l$ and final $h$ sites. Recall why the [RANK selection](j20-rank-born-tv.md) applies to the middle. Minimum product rank over words of any interval is positive by full support and cannot increase upon extending the interval. Split length $`2K^a-1`$ into $K$ children of length $`2K^{a-1}-1`$ separated by single sites. Descending to a strictly larger child minimum cannot last $W$ steps. At some parent all child minima equal its minimum $r$. Fix minimizing words in those children and all other middle letters outside the parent. For either separator bit the product including its two neighboring children has rank at least $r$ by extension to the parent and at most $r$ by the two endpoints. Thus the two separator updates through the next child are isomorphisms between the child images.

At each child exit form the real span of unnormalized column outer products varying the initial $l$ letters and preceding separators. Each alternative congruence injects this span into the next one. The $K$ positive dimensions are nondecreasing and at most $`r^2`$, giving consecutive equal dimensions. Write $`T_0,T_1:V\to V'`$ for the corresponding bijections. On $`V'`$, $`U=T_0T_1^{-1}`$ preserves positive semidefiniteness since even the inverse is a congruence between the image spaces.

Choose $d$ independent classical tests from final $h$-letter words and fix the later separators. The completion rows from the later exit form an invertible matrix $H$ since every fixed classical word product is invertible. Write $`f:V'\to\mathbb R^d`$ for these train tests, each of the form $`X\mapsto\mathrm{Tr}(B X B^*)`$. Thus $f$ is entrywise nonnegative on positive semidefinite arguments. Let $C$ denote the next child classical product.

For a reachable earlier outer product $X$ with classical column $x$ we have $`fT_b X=HCA_b x`$. In particular

```math
fT_0=S fT_1,\qquad S=H C R C^{-1}H^{-1},\qquad f U=S f .
```

The first identity extends from the reachable set by real linearity. This argument eliminates the hidden column before extending the identity. It also checks the proposed quotient because a relation among later reachable matrices annihilates all $d$ tests, and $H$ is invertible.

Take $d$ initial histories with independent classical columns, keeping earlier separators fixed. Independence survives all intervening classical maps, including the selected separator fixed at one and the next child. For their later outer products $`X_j`$ form the square tables

```math
B_k=[f(U^k X_1),\ldots,f(U^k X_d)]=S^k B_0 .
```

Then $`B_0`$ is invertible. Every $`B_k`$ is entrywise nonnegative whether or not any inverse step is reachable.

### General contradiction

Let $`-\gamma`$ be the strictly dominant negative eigenvalue of $S$ and $z$ a corresponding nonzero real eigenvector. Put $`a=B_0^{-1}z`$. Positivity gives $`B_k|a|\ge|B_ka|=\gamma^k|z|`$ entrywise. For $`0\le t\lt1/\gamma`$,

```math
(I-t S)^{-1}B_0|a|=\sum_{k\ge0} t^k B_k |a|\ \ge\ \frac{|z|}{1-t\gamma}.
```

The series converges by finite-dimensional geometric summation, since each Jordan block of $`t S`$ has eigenvalue modulus below one. The left side stays bounded at the endpoint since $`+\gamma`$ is absent. This contradicts the bound on any nonzero coordinate of $z$.

### Independent rational contradiction

In the two-state example Cayley–Hamilton forces every entry sequence $`a_k`$ to satisfy $`7a_{k+2}=19a_k-8a_{k+1}`$. Nonnegativity one step further gives $`8a_{k+2}\le19a_{k+1}`$. Together these imply $`a_{k+2}\le2a_k`$. Write $`B_0=\left(\begin{matrix}a&b\\c&d\end{matrix}\right)`$. Consequently

```math
(19/7)^{2n}|\det B_0|=|\det B_{2n}|\le4^n(ad+bc).
```

This fails for large $n$. It uses neither a spectral projection nor asymptotic access to hidden states.

## Uniformity and verification

True laws of length $L$ vary continuously on the entire starting simplex. Normalized terminal-vector laws of that length and fixed width form a compact set, by padding the terminal coordinate, using the unit sphere and bounding all successive matrix ranks by minors. The converse rank factorization and conditional range argument are given in [the preceding check](j20-check-born-tv.md). Explicitly, fixing a common prefix fixes the incoming column. Map the next block's exit through all future amplitudes and take orthonormal coordinates on the range of that map. Its dimension is at most $W$ even if singular. Scaling by inverse square root prefix probability gives the correct conditional terminal-vector law.

Disjoint compact sets give maximum affinity $`\alpha\lt1`$. The same bound holds after every common history, since the true incoming posterior belongs to the simplex. Summing backwards and omitting null prefixes bounds whole-word overlap by $`\alpha^{\lfloor N/L\rfloor}`$, hence by $`\exp(-c_W N)`$ for all sufficiently large $N$ with some $`c_W\gt0`$. This uses conditional bounds throughout and requires no independence of the successive blocks.

[Lean](j20-check-ratio.lean) proves the uniform minor and the two-state scalar contradiction given nonnegative recurrences and determinant growth. All four checks pass at trust zero with `propext`, `Classical.choice` and `Quot.sound`. [Python](j20-check-ratio.py) checks 16,875 integer tables with varied prefixes, children, suffixes and starting columns including both extreme points. First negative entries occur at iterations six through fourteen in these tests. The parent replay passed. The transfer, general resolvent proof, compactness and TV passage remain hand arguments. The result does not quantify required width growth, cover arbitrary permutations or establish priority.
