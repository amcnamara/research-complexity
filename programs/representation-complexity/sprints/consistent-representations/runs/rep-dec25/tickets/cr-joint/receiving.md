# Alternating Bernoulli blocks, with and without the hidden bit

**VALUE · cr-joint · receiving test for RANK · 26 December 2026 UTC.** The [startup report](../../reports/2026-12-26-042058-startup.md#evidence-and-handoff) at `32de084b6223c3d5b00d7764e5e56fe95aacb4fb` records the receiving reservation at 04:24:07, the freeze at 04:26:52 and the relay order. I read the designated case at 04:48:26 after publishing [the predicted rule](train.md#the-prediction-for-a-second-investigation) at `efa1be87be07838a5b4024691bf266f7836f8a6f`. This is the proposing owner's test. No independent verdict is claimed.

**Result.** On the hidden source, two real amplitudes attain joint width two exactly, with linear total edge cost. Requiring one real amplitude raises the optimal exact width to $`\Theta(h)`$ even with arbitrary signs, bit order and binary tree. Revealing every hidden bit restores one real amplitude of width two. The single-real lower bound is an additional deduction after disclosure. It does not apply to one complex amplitude.

## Source and successful prediction

Take $`r\ge1`$ independent blocks of $`h\ge2`$ bits each. Within each block choose a uniform hidden bit $Z$. Conditional on $`Z=0`$, bits are independent with success probabilities $`1/3`$ at odd sites and $`1/5`$ at even sites. Conditional on $`Z=1`$, complement these probabilities. Let $`p_0,p_1`$ be the two conditional laws and $`P_h=(p_0+p_1)/2`$. The full target is $`P_h^{\otimes r}`$. In the exposed variant include $Z$ itself as an extra observed leaf per block. All costs below count outputs. Joint width is the maximum rank across cuts with the output index outside the subtree.

Use one hidden choice at the beginning of each block, stays in its interior and a common state at its end. Tag the first transition by the chosen bit and all other transitions by zero. Every single excursion has XOR one, passing the frozen test with $`k=1`$ and $`B(a,b)=ab`$ over the binary field. The register is a plane. The nontrivial signed shift is a quarter turn. Written in complex form the construction is

```math
f(x)=\prod_{j=1}^r
  \frac{\sqrt{p_0(x_j)}+i\sqrt{p_1(x_j)}}{\sqrt2},
\qquad v(x)=(\Re f(x),\Im f(x)) . \qquad (1)
```

Its squared norm is exactly the target. The predicted width upper bound is four on the chronological train. In fact on a tree grouping each block and joining the blocks in any binary tree the joint width is at most **two**. Inside a block every column lies in the span of the two conditional square roots restricted to the subtree, by their product form. At cuts between blocks use the real and imaginary parts of the product of the completed factors on one side. Inside and outside the blocks these are the spaces of the same vector (1). Scalar site functions, two componentwise products per within-block join and real and imaginary multiplication at block joins give $`O(rh)`$ edges. Paired contractions for each of the two real squares have constant local sizes, hence $`O(rh)`$ edges including their sum. This compresses the direct $`2^r`$ expansion with no TV error.

An exposed bit selects just one term in each block. Use a real factor $`\sqrt{p_Z(x_j)/2}`$ with the two terms multiplied by opposite bit indicators and added. Multiply these scalar block amplitudes. Again the width is at most two and the explicit square costs $`O(rh)`$. There are no distinct hidden histories on a single complete exposed word. The control changes the observations. Conversely a joint edge bound of one in either model forces a product law by factoring the vector at each singleton. Two bits in a block have nonzero covariance, so the achieved joint width is optimal.

## One real amplitude, allowing a new tree

Write $`o=\lceil h/2\rceil`$, $`e=\lfloor h/2\rfloor`$, $`W=o+2e`$, and let $K$ be the sum of odd-position bits plus twice the sum of even-position bits. Then

```math
p_0(x)=\frac{2^{W-K}}{3^o5^e},\qquad
p_1(x)=\frac{2^K}{3^o5^e} . \qquad (2)
```

A scalar train counts $K$ up to $W$ inside each block and returns $`\sqrt{P_h(x)}`$ at its end. Reset between blocks. This gives width $`W+1`$, with $`O(rh^2)`$ edges using deterministic count updates. Its square can use the same updates with squared terminal values, or explicit paired transitions with $`O(rh^3)`$ edges.

**Converse.** Fix all other blocks in any one real square for the target, absorbing a positive constant. Contracting fixed leaves never increases a dimension. The binary tree induced on the $h$ surviving leaves has a cut with each side containing at least $`h/3`$ leaves. For example descend into a child larger than $`2h/3`$ while possible and take a largest child at stopping. A cut after suppressing unary nodes comes from a cut before suppression. We show that *every* signing of $`\sqrt{P_h}`$ has rank greater than $`h/96`$ there for $`h\ge64`$.

After nonzero row and column scalings using (2) an entry is a signed square root of $`1+2^{2K-W}`$. On the two sides the attainable partial counts are all integers from zero through their side weights $`W_A,W_B`$, except that a side with no odd site attains exactly the even counts. This follows by adding the odd-site counts to each even count. At least one side is unrestricted.

Choose a prime $p$ strictly above $`\lfloor h/8\rfloor`$ and at most twice this integer by Bertrand's postulate. In particular $`p\gt h/8`$ and $`p\gt5`$. Set $`g=1`$ for odd $W$, $`g=2`$ for even $W$, $`n=gp`$, $`k=(W+n)/2`$ and $`s=\lfloor h/48\rfloor`$. Choose $`u+v=k`$ with $u$ within one of $`kW_A/W`$ and the necessary parity on the restricted side, if any. Then $v$ is equally close to $`kW_B/W`$. Since $`1/2\le k/W\le3/4`$ and both side weights are at least $`h/3`$, both counts have margin at least $`h/12-1\ge2s`$ at either endpoint. Select counts $`u+2i`$ and $`v-2j`$ for $`0\le i,j\le s`$. The resulting square matrix has entries

```math
T_{ij}=\pm\sqrt{1+2^{n+4(i-j)}} . \qquad (3)
```

All exponents lie strictly between zero and $2n$, since $`4s\lt p`$. The diagonal has a radical that can be flipped independently of all off-diagonal entries.

Indeed, put $`d=2^g+1`$ and $`Q=(2^n+1)/d`$. This quotient is integral for odd $p$. Its alternating geometric sum gives $`Q\equiv p\bmod d`$, since $`2^g\equiv-1\bmod d`$. Thus it is coprime to the prime $`d\in\{3,5\}`$. As $`2^n+1\equiv1\bmod 8`$, we have $`Q\equiv3`$ or $`5\bmod 8`$. It cannot be a square. Take a prime $`\ell`$ occurring to odd multiplicity in $Q$. The order of two modulo $`\ell`$ divides $2gp$ but does not divide $gp$. Its only possibilities are $`2g,2gp`$ since $g$ is one or two. The smaller order would give $`\ell\mid 2^g+1`$. Hence the order is $2n$. Among exponents strictly between zero and $2n$, only $n$ gives minus one modulo $`\ell`$. This argument needs no assumption on the multiplicities of primitive prime divisors.

Use the multiquadratic sign change on $`\sqrt{\ell}`$ fixing the other prime radicals in (3). For completeness, independent prime signs exist by induction. In the field generated so far the products of distinct prime radicals are a basis with distinct characters under the sign changes. If the next prime had a square root there, each automorphism would send this root to itself or its negative. Thus it would be a rational multiple of a single basis monomial, impossible by prime valuations. The next quadratic extension therefore doubles the basis and permits both signs.

The conjugate matrix has the same rank by preservation of minors. Its difference from $T$ is a nonsingular diagonal matrix. Consequently $`2\,\mathrm{rank}(T)\ge s+1\gt h/48`$. This is the diagonal argument of [Lee and Wei v1, Theorems 9 and 12](https://arxiv.org/pdf/1411.6712v1#page=5) applied to the grid and cofactor above. The lower bound is on the signed root of the **actual weights**, with no assumption of uniform transport, degree, parameter precision or reuse of source paths.

For any $`h\ge4`$ the same balanced cut already rules out width two. There are at least three distinct attainable counts on each side, giving three pairwise nonproportional rows and columns of a positive rank-two submatrix of the probability table. A signed root of rank two would factor with two planar vector lists. No two vectors on either list can be proportional. The three quadratic lifts $`(a^2,ab,b^2)`$ on either side are independent, by the degree-two Vandermonde determinant in projective coordinates. Squaring the entries then pairs these two bases by a nonsingular diagonal form with weights $`1,2,1`$, giving probability rank three, a contradiction.

## What survives at positive error

For a single scalar, the exact growth is sensitive to the error criterion. Use the sum of the two **positive** conditional square roots in place of the relative phase in (1) and normalize each block. With

```math
F=\sum_x\sqrt{p_0(x)p_1(x)}
  =(2\sqrt2/3)^o(4/5)^e ,
```

the squared block law is $`(P_h+\sqrt{p_0p_1})/(1+F)`$. The product law dominates $`(1+F)^{-r}P_h^{\otimes r}`$. Thus one real width-two amplitude attains TV at most $`1-(1+F)^{-r}\le rF`$, vanishing when $`rF\to0`$.

There is also a uniform small-error obstruction at $`h=4`$, for any number of blocks. A balanced cut of four sites is two against two. Up to transpose, take row and column counts $`(0,1,2),(0,2,4)`$ if the odd sites are grouped, or $`(0,2,3),(0,1,3)`$ otherwise. For all signings the absolute determinant of the three-by-three root minor exceeds $`3/4000`$. The integer certificate in [receiving.py](receiving.py) checks all 1,024 signings by rounding each absolute entry down to a multiple of $`10^{-12}`$ using integer square root. The determinant error is below $`18\cdot10^{-12}`$ by expanding six triple products of entries bounded by one.

The two largest singular values have product at most $`1/2`$ by the Frobenius norm bound one. Therefore the least singular value exceeds $`2(3/4000)`$. A rank-two matrix annihilates some unit vector, so its root error in Frobenius norm is at least that much. Choose target signs to match the proposed real scalar. TV is at least half the squared root error. For many blocks, condition on all exterior bits. Each positive proposal fiber is a normalized real width-two-or-less scalar after restriction, whereas the target fiber is unchanged. The proposal-weighted average conditional TV is at most twice the joint TV by the triangle inequality through the proposal exterior marginal times target conditional. This gives joint TV at least $`(3/4000)^2`$ uniformly in $r$. These two regimes do not determine the full scalar width-error curve.

## Verification boundary

Run `python3 -B receiving.py`. Exact integer and quadratic-surd tests cover 9,984 words against the expansion over hidden choices, including the exposed control. The arithmetic checks cover 783,221 balanced profiles with all profiles from length 64 through 256, and selected larger cases through 4,096. They verify the side margins, the cofactor residues and coprimality with off-diagonal radicands. The finite determinant bound uses integer arithmetic. Numerical entropy examples are separate.

[Diagonal.lean](Diagonal.lean) verifies the nonsquare obstruction and the half-rank conclusion given a rank-preserving change affecting exactly the diagonal. At Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors, the printed axioms are subsets of `propext`, `Classical.choice`, `Quot.sound`. The tree restriction, prime selection, order and field arguments, and TV proof are on paper. The result concerns a **real** scalar. A complex scalar already realizes (1), so this gives no lower bound for a single complex Born machine.
