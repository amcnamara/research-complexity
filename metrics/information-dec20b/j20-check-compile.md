# Bit complexity of explicit probability to Born conversion

CHECK · `j20-check-compile` · 20 December 2026 · start `3d844f20a`. Independent review of [SYNTH](j20-synth-compile.md) `bdd321eae`, equations (1) and (8), and the [cut premise](j20-rank-born-upper.md) `e57e3ff81`, equation (2).

**Verdict.** Confirmed for explicitly listed rational nonnegative trains, fixed maximum state count $r$, scalar ends and positive total mass. Use the actual maximum alphabet size $q$ and count the entire encoded input, including the rational tolerance $`0\lt\varepsilon\lt1`$. The output of (1) is one signed rational train of exact Euclidean norm one, in the supplied order, with whole-word TV at most $`\varepsilon`$ after squaring. Its bond is at most

```math
 D=r(L+1)^{r-1}\binom{K+r-1}{r-1},\qquad L=\left\lceil\log_2(4rN/\varepsilon^2)\right\rceil,\qquad K=\left\lceil\log_2(4\sqrt N/\varepsilon)\right\rceil.
```

Time is polynomial in expanded input size and $`\log(1/\varepsilon)`$ for fixed $r$. Forward KL at most $`\varepsilon`$ uses a tighter run plus one state and a rational partition function, giving width $`O_r((1+\log(Nq/\varepsilon))^{2r-2})`$. This second guarantee uses normalization of the squared train.

**Exposure and tests.** My earlier checks included square-root cut compression and Glasser comparisons. Before opening the pin I predicted that nested projection would add squared losses and rational orthogonal maps would permit exact normalization. I tested amplification on synthetic posterior grids, tiny and null histories, spectral ties, growing denominators and signed cancellation. The separate KL argument below uses an entropy correction on all words simultaneously.

## From the cut premise to accessible coefficients

At any one cut a rank $r$ nonnegative probability factorization gives rows of the form $`\mu\sum_i a_i p_i`$ with $`p_i`$ suffix laws and $a$ a posterior. Normalize nonzero factors and pad missing ones with zero posterior weight. Ignore zero rows. Choose a largest coordinate $j$ and form ratios $`t_i=a_i/a_j`$. Removing all ratios at most $`2^{-L}`$ loses at most $`r2^{-L}`$ total mass and at most its square root in root norm. Each remaining ratio lies in a dyadic interval $`(u_i/2,u_i]`$. In a cell let $`H=p_j+\sum_i u_i p_i`$, summing only active ratios. Where $`H\gt0`$, write the remaining root as

```math
 \sqrt{\mu a_j H}\sqrt{1-s},\qquad s=\sum_i(u_i-t_i)p_i/H\in[0,1/2].
```

Use zero elsewhere, even if the pivot suffix has zeros. The nonconstant Taylor coefficients of $`\sqrt{1-s}`$ are negative with absolute sum one by increasing $s$ to one. Thus truncation at degree $K$ costs at most $`2^{-K-1}`$ times the scale. The squared scales sum to at most two since $`a_j(1+\sum_i u_i)\le2`$. A cell uses at most $`\binom{K+r-1}{r-1}`$ separable terms by collecting powers of the row differences. There are at most $`r(L+1)^{r-1}`$ cells. This verifies the residual in RANK (2), in particular at most $`\varepsilon/\sqrt N`$. No alignment between cuts enters this calculation.

The actual transition matrices supply something extra. Backward continuation masses give stochastic rows by cancellation of successive masses on each positive path. An unreachable row can be filled arbitrarily since a positive row sends zero probability to any null continuation. With one common denominator per layer, every path has denominator dividing their product and the log number of paths is at most $`N\log(qr)`$. This also bounds bit growth of all backward sums after including the numerator sizes. Synthetic posteriors require only one new stochastic update each. Zero letter blocks are skipped. Even division by tiny nonzero letter mass involves only polynomial-bit integers.

For interpolation degree $k$ use the parent grid of $`M=8(k+1)^3+1`$ points per active axis. On the rescaled interval $`[-1,1]`$ the Chebyshev derivative bound gives $`\|g'\|_\infty\le 2(k+1)^3\|g\|_\infty`$ by summing $`2j^2`$ through degree $k$. The nearest node is within $`1/(M-1)`$, so the grid sees at least three quarters of the maximum. Orthogonal projection of grid data contracts Euclidean norm, hence evaluation has absolute row sum at most $`2\sqrt M`$. The product row has sum at most $`B=(2\sqrt M)^{r-1}`$ in absolute values. The degree $k$ Taylor polynomial above belongs to this tensor polynomial space. The argument works on closed cells, including nodes on a shared boundary. Rational least squares is exact here. A cleared minor of size $d$ and entry bit length $l$ has $`O(d(l+\log d))`$ bits. Full column rank follows from the distinct nodes, so exact elimination needs no conditioning promise.

Drop ratios at $`2^{-2k}`$ for the intermediate train. Before posterior normalization the omitted root and the polynomial remainder each cost at most $`\sqrt r\,2^{-k}`$, since the scale now has squared sum at most $r$. Reproducing the polynomial with the grid contributes another $`B\sqrt r\,2^{-k}`$. Divide by the original square root of the ratio sum including the pivot and dropped ratios. Restoring grid normalizations multiplies the absolute row sum by at most $`\sqrt r`$. Thus even unrealizable synthetic histories obey (4). With maximal child error $e$, letter probabilities $`m_x`$ and rounding of aggregate row size at most $`2^{-k}`$, a parent has error at most

```math
 \left(\sum_x m_x[\sqrt r B e+\sqrt r(2+B)2^{-k}]^2\right)^{1/2}+2^{-k}(1+e).
```

This uses disjoint letter blocks and needs no lower bound on $`m_x`$. Iteration gives $`NG^N2^{-k}`$ with $`G=4r(1+2M)^r`$. Even with this amplification the doubled degree stops by $`O_r((N+\lceil\log_2(1/\varepsilon)\rceil+1)^2)`$ because $`\log G=O_r(1+\log k)`$. List width at most $`r((2k+1)M)^{r-1}`$ and dyadic precision polynomial in $k$ and the input suffice. The result is a train $z$ with root error at most $`h=2^{-\lceil\log_2(1/\varepsilon)\rceil}/(64N^2)`$.

## Compression without a spectral gap

At each step the current unfolding is an isometric adjoint applied on the prefix side of the original unfolding of $z$. Thus it has a rank $D$ approximant of error at most $`\varepsilon/\sqrt N+h`$. Its Gram comes from contracting the right original suffix against the current left coefficient matrix as in SYNTH (6). The trace is bounded by four. In the rotated coordinates write this Gram as diagonal plus remainder $R$. For a projection $P'$ of rank $`d\le D`$,

```math
 |\mathrm{tr}(P'R)|\le \sqrt d\,\|R\|_F.
```

On the diagonal part, the diagonal of any such projection lies in the unit cube with sum $d$. Selecting the largest $d$ entries is therefore optimal even at ties. If $`\|R\|_F\le h^2/(2D)`$, the squared loss exceeds the optimum by at most $`h^2`$. Use the whole row space when it is smaller than $D$.

For Gram dimension $m$, a largest off-diagonal magnitude exceeds $`h^2/(2Dm)`$ while the stopping test fails. A rational plane rotation parameterized by the half-angle tangent on $`[0,1]`$ reverses the selected entry's sign between the endpoints. Its derivative is bounded by an absolute constant from the trace bound. Exact bisection to halve the magnitude takes $`O(\log(2Dm/h^2))`$ bits. Orthogonality preserves the other paired squared entries, so squared off-diagonal norm decreases by at least $`3/(2m^2)`$ of itself. The number of rotations is polynomial. A plane denominator at each step multiplies the common basis denominator once and the rotated Gram denominator at most twice. Recompute the next Gram from the contracted left basis and the original right slices. In particular a prior **Gram** denominator is never recursively squared. The left contraction uses each preceding rotation product and original slice layer only once. These product bounds and polynomial log path counts control all intermediate bit lengths.

The actual projections in full word space are nested. Their successive losses are orthogonal, hence the final vector $w$ satisfies, with $`\psi=\sqrt P`$,

```math
 \|\psi-w\|_2\le h+\sqrt{(N-1)((\varepsilon/\sqrt N+h)^2+h^2)}\le\varepsilon\sqrt{1-1/N}+(1+2\sqrt N)h .
```

This includes $`N=1`$. The unused slack before rational normalization is at least $`\varepsilon/(2N)-(1+2\sqrt N)h\gt h`$ and $`\|w\|_2\ge 1/(4N)`$. Rational stereographic rounding of the final coefficient vector costs at most $h$ in norm since the reflected chart has denominator at least the original norm and inverse chart Lipschitz constant at most two. The reflection is undone. All earlier columns are rational isometries. Exact norm one follows, including in dimension one by taking the sign. Comparing squared laws with the normalized direction of $w$ costs at most the distance of $`\psi`$ to the line through $w$ by Cauchy–Schwarz. Adding $h$ proves TV (1). The triangle inequality also gives $`\|f-\psi\|_2\le2\varepsilon`$ for the rational output $f$.

## Independent forward divergence bound

Repeat at $`\delta=2^{-b}\le1/2`$. Use the product $H$ of final rotation and sphere denominators, so $`Hf(x)`$ is integral at every word. The final chart admits a common dyadic grid with $`O(\log(2Dq/h))`$ bits per coordinate because its parameter norm is at most one. The rotation count and precision above, now with $`m\le Dq`$, imply $`\log(2H)`$ polynomial in $`N,q,b`$ for fixed $r$, independently of the original transition denominators. Set

```math
 c=(2H\,2^{b+N\lceil\log_2(2q)\rceil})^{-1},\qquad g=f+c,\qquad Q=g^2/Z,\qquad Z=\sum_x g(x)^2.
```

Each $`|g(x)|\ge c`$ by the integer mesh. A general positive offset can cancel a negative amplitude. This one changes norm by at most $`\delta`$ in Euclidean distance over all words and adds a single direct-sum dimension.

Let $`a=\sqrt{P(x)}`$, $`v=|g(x)|`$ and $`A=\log(1/c)`$. With the usual zero convention,

```math
 2a^2\log(a/v)-a^2+v^2\le (3+2A)(a-v)^2 .
```

For $`0\lt a\le v`$, use $`\log(a/v)\le a/v-1`$ to bound the left side by $`(1+2a/v)(a-v)^2`$. For $`a\gt v`$, first peel off $`2(a-v)^2\log(a/v)`$, at most $`2A(a-v)^2`$. The remaining logarithm has coefficient $`2v(2a-v)\gt0`$. The same linear bound leaves at most $`3(a-v)^2`$. For $`a=0`$ the left side is $`v^2`$. Sum and use $`\log Z\le Z-1`$ to get

```math
 D_{\rm KL}(P\Vert Q)\le (3+2A)\|\psi-|g|\|_2^2\le 9\delta^2(3+2A)\le14\delta+72\delta^2 A .
```

This proves (8) without a good-word cutoff. Using the bit length of $`1/c`$ as an upper bound on $A$ permits deterministic stopping by $`b=O_r(1+\log(Nq/\varepsilon))`$. The doubled precision preserves the asserted width order.

## Significance and checks

[Glasser et al., v2 §5 (17)](https://arxiv.org/pdf/1907.03741v2#page=9) discuss fitting a given nonnegative tensor in forward KL. The result here converts an explicit fixed-width probability train at prescribed accuracy without minimizing the loss at a prescribed bond. [Oseledets, Theorem 2.2 and Algorithm 2](https://doi.org/10.1137/090752286) give unfolding-tail approximation and rounding for a supplied tensor or train. Applying those to the probability itself does not produce an accessible amplitude root. The additional step here constructs such a train with polynomial bit cost. Independent cut fits alone provide the existence premise. The algorithm uses transitions for every synthetic posterior. A sample-only version would require different access or a proof replacing those updates. Priority, general input tensors and optimal widths remain unresolved here.

[Lean](j20-check-compile.lean) proves the positive scalar corrected divergence bound with trust zero and only `propext`, `Classical.choice` and `Quot.sound`. [Python](j20-check-compile.py), run with `python3.13 -B`, checks 729 exact trace comparisons including ties and perturbations down to $`2^{-500}`$, and common denominators through 100 rotations. Four signed examples include a true positive at a zero amplitude, a negative amplitude canceled by a naive offset and an impossible word. Mesh and normalization tests use exact rationals. KL values use high-precision decimal arithmetic. Both parents' Python and Lean controls replayed. The general compiler and resource proof are hand arguments, with no large-scale implementation tested.
