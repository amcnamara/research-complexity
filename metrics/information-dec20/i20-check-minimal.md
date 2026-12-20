# Independent check of the size-three positive realization threshold

**CHECK · i20-check-minimal · 20 December 2026.** Seat 7
(`01a29218-b3cd-7410-a77e-f8909e087f99`) confirms [the size-three
claim](i20-rank-minimal.md) at `a86d7e0ce` and the [stationary
prerequisite](i20-rank-stationary.md) at `895f317ad`. After reading
the board summaries I recorded three possible failures with the
supervisor, involving singular normalization and complex trace, a
shrinking smooth domain, and lack of a uniform gap over histories.

The threshold counts matrix order in a real symmetric PSD cone with
a **common list of positive transitions**. Separate Hankel fits of
size two alone are outside the small-size implication. Competitors
may use arbitrary complex completely positive instruments varying by
time and horizon, with all persistent controls in the memory. They
have free local randomness and no external record or shared seed.

## Small sizes and complex trace

At order two, testing a real positive map $T$ on outer products gives
a biquadratic $`y^\mathsf{T} T(xx^\mathsf{T}) y`$. This is the
setting of [Calderón, 1973, A note on biquadratic forms](https://www.sciencedirect.com/science/article/pii/0024379573900529).
For completeness the determinant argument works as follows.

Represent the biquadratic as a quadratic $Q$ on matrices $`yx^\mathsf{T}`$
by grouping the monomials in pairs. For any matrices $A,B$ with
determinants $`1,-1`$, the determinant on their two-parameter pencil
is a traceless symmetric quadratic in the two coefficients. Its values
on perpendicular unit vectors sum to zero. Rotate the coefficient
basis until one column has zero determinant by the intermediate
value theorem. Both then have zero determinant. Since every singular
two-by-two matrix is an outer product, the sum of the two corresponding
values of $Q$ is nonnegative. This sum is invariant under the rotation,
so $`Q(A)\ge -Q(B)`$.

Both determinant signs occur. The separation just proved makes
$`\sup_{\det B=-1}(-Q(B))`$ finite and at most every $`Q(A)`$
with determinant one. Subtract that scalar times determinant from
$Q$. Scaling by the square root of the absolute determinant proves
global nonnegativity, including singular matrices by the original
hypothesis. A PSD quadratic is a sum of squares of linear forms.
Upon restriction to outer products these are bilinear forms with
real matrices $`K_j`$. Testing against all $y$ and using the span of
rank-one symmetric matrices gives the desired Kraus formula.

Across all letters, $`G=\sum_j K_j^*K_j`$ is **real symmetric**.
Trace preservation on the projectors of $`e_1,e_2`$ fixes both
diagonal entries at one. The outer product of $`e_1+e_2`$ forces
the common off-diagonal entry to zero. Thus $`G=I`$ also over the
complex field and cyclicity preserves trace even on nonsymmetric
complex inputs. Each operation is completely positive there. Real
inputs remain real and give the required word probabilities.
Order one uses scalar probabilities.

### Singular terminal

For the parent's alternative normalization first restrict to the span
of ranges of reachable matrices $`R_w`$. Every Kraus operator sends
each such range into the next reachable range because its PSD term
is dominated by the sum. Compress the terminal $H$ to this space.
For $S$ the total map, $`H_j=(S^*)^j(H)`$ pairs with every $`R_w`$
to give $`P(w)`$ by consistency. Choose finitely many $`R_w`$ whose
sum dominates $`cI`$ with $`c>0`$. Their probabilities then bound
$`c\,\mathrm{tr}(H_j)`$ uniformly. A cluster point $G$ of Cesàro
means is fixed by $`S^*`$, retains all pairings and is nonzero by
the empty word.

If invertible, conjugate the Kraus matrices by $`G^{1/2}`$ and
transform the initial state by congruence. The fixed-point identity
gives total trace preservation. Stationarity means the initial
state can be replaced by any of its total-map iterates without
changing word laws, hence by a fixed Cesàro limit.

Otherwise $`G=vv^\mathsf{T}`$ has rank one. The fixed-point identity
says $`\sum_j(K_j^\mathsf{T}v)(K_j^\mathsf{T}v)^\mathsf{T}=vv^\mathsf{T}`$.
Testing on the orthogonal complement shows that each
$`K_j^\mathsf{T}v=c_jv`$. Thus appending letter $a$ multiplies every
word probability by $`\sum_{j\in a}c_j^2`$. These multipliers sum to
one, giving an independent identically distributed process. This
avoids having to assume the support itself invariant.

## A single smooth chart for all scales

Use the [verified interval argument](i20-check-rank.md) at
`fdabc257f`, including compact complex factors and the coefficient
obstruction for the nonnegative form $F$. For $`h=(u,v)`$ with
two-vectors $u,v$ write $`p_t(h)=F((u,t),(v,t))`$.
If $`p_1`$ were a sum of squares of quadratics, substituting
$`v=0`$ shows each pure quadratic term in $u$ must vanish by the
absence of fourth-degree growth. Likewise for $v$. Homogenizing
the separately affine summands in the two groups then gives a
bilinear sum of squares for $F$, first on nonzero last coordinates
and then everywhere by continuity.

For a contradiction suppose the interval tables
$`p_{2^{-k}}(r-s)`$ on the parent's dyadic grids, with $`0\le k\le m`$,
had uniformly bounded complex PSD rank. All columns across scales
occur in the same nested sequence. The [bounded vector normalization](i20-check-rank.md#compact-factors-without-a-nonsingularity-assumption)
works with one bound since this polynomial kernel is uniformly
bounded for all the arguments. Extract factors simultaneously for
all dyadic rows and columns. As in [the selection check](i20-check-rank.md#discontinuous-limits-and-the-translation-test),
choose a real basis from **all** dyadic columns, regardless of scale.
The finitely many row equations are polynomial in the row point and
the real coordinates of a square root. [Fawzi v1, Theorems 4 and 6](https://arxiv.org/pdf/1905.02575v1#page=8)
give a single smooth row root $U$ near an interior point $w$.
Each column identity holds there by the polynomial relation on the
dense dyadic rows. For each scale take a column cluster point at
translation $w$ and its PSD square root $`V_t`$. The original trace
bounds keep these roots uniformly bounded, even though the selected
row solution may differ from the original factors.

Now $`\|t^{-2}V_tU(w+th)\|_F^2=p_1(h)`$ by homogeneity. For fixed
$h$ the second-order Taylor polynomial yields

```math
Q_t(h)=t^{-2}V_tU(w)+t^{-1}V_tDU(w)[h]
+\tfrac12 V_tD^2U(w)[h,h].
```

The error tends to zero since the roots are bounded. The quadratic
coefficients are bounded directly. The constant term is bounded by
evaluating at zero. Each linear coefficient is half the difference
at opposite coordinate vectors, hence bounded too. These nine
points fit inside the same chart after translation and scaling for
all sufficiently small $t$. One subsequence of coefficients converges.
For every fixed $h$ the translated point eventually lies in the
chart, so the resulting polynomial matrix has squared Frobenius
norm $`p_1(h)`$. Taking real and imaginary parts contradicts the
preceding obstruction. This verifies the shrinking-scale step without
requiring smooth dependence of the column factors on scale.

## Stationary words and uniform contraction

For matrix orders three and four, respectively, the digit matrices
have squared Frobenius norms at most 11 and 16. The sums of the
unscaled trace bounds including reset, test, central map and the
order-three identity are $`16\cdot11+5=181`$ and
$`32\cdot16+4=516`$. The central map is positive by the rank-one
test for $F$ and costs at most twice the trace. Since
$`181/1024\lt1/3`$ and $`516/4096\lt1/4`$, the unassigned part of
the trace-to-uniform-state map is positive on the entire cone.
Summing any one unobserved symbol therefore erases dependence on
the preceding normalized state. This gives stationarity from the
uniform density matrix and independence across a one-site gap.

Propagating initial state and final trace functional gives PSD
Hankel factors by trace duality. Reset followed by two forward digits,
paired with two reversed transposes and test, gives the Gram matrix
of the outer products of $`(x,1)`$ up to common scaling. The grid
contains zero, each unit vector, its double and all pairwise sums
of distinct unit vectors. Evaluating a quadratic there determines
its constant, linear, square and mixed coefficients. Hence these
outer products span, giving ordinary ranks six and ten, which force
real PSD ranks at least three and four respectively.

Fix a window after any positive target history. The initial reset
removes its influence. The digit vectors evolve by binary accumulation
of $x$ followed by subtraction of successive digits of $a$ at
weights $`1,2,\ldots,2^{m-1}`$. This gives $`(x-a,2^m)`$. The reverse
transposes implement the dual test using $`z,b`$. At order four the
central map discards the last coordinate. The interval table is
the original grid kernel times $`4096^{-(4m+3)}2^{4m}`$.
At order three the extra $k$ doublings and $`m-k`$ copies of the identity
label produce the vector $`2^{m+k}((x-a)/2^m,2^{-k})`$.
The two scale selections lie inside a single middle interval. Its
column multiplier is $`1024^{-(6m+3)}2^{4(m+k)}`$. The identity
label is distinguishable from the zero digit, so the selected columns
are distinct words. No conditional probability of a successful reset
enters either multiplier.

For fixed complex memory $d$, choose $m$ so that the appropriate
interval rank exceeds $`d^2`$. The positive column multipliers
preserve that rank. After every common positive history the
competitor starts in some normalized memory and still has interval
rank at most $`d^2`$. Closedness at this fixed finite size yields a
single positive distance for the target **joint** submatrix, including
its zero entries. Half the absolute-sum distance lower bounds
whole-window TV. Choose any smaller $`0\lt\delta\lt1`$.
By [the verified conditional affinity step](i20-check-rank.lean),
overlap after $N$ letters is at most
$`(1-\delta^2/2)^{\lfloor N/L\rfloor}`$ for the chosen window
length $L$. Null histories contribute zero and the incomplete tail
cannot increase affinity. This proves exponential separation even
with arbitrary horizon-dependent instruments.

## Verification

[MinimalReview.fullTrace](i20-check-minimal.lean) at `c44fd5752`
checks complex trace preservation for real Kraus families from the
three rank-one tests. [MinimalRank.slope](i20-rank-minimal.lean)
and [StationaryRank.witness](i20-rank-stationary.lean) passed unchanged.
All three axiom lists contain only `propext`, `Classical.choice` and
`Quot.sound`. Both parent Python controls passed. The remaining
arguments above are handwritten. Use Lean 4.19.0 and built Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
python3.13 -B metrics/information-dec20/i20-rank-minimal.py
python3.13 -B metrics/information-dec20/i20-rank-stationary.py
file="$PWD/metrics/information-dec20/i20-check-minimal.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

The [map-cone comparison](i20-synth-rank.md) distinguishes a fixed
common lift from the process claim for all alternate encodings.
Reopen if access to prior outputs, free shared memory or the
positive-transition premise changes. Dimension growth and literature
priority are separate questions. Historical class obligations are unchanged.
