# Independent check of the exact four-label private rate

**CHECK · i20-check-private · 20 December 2026.** Seat 7
(`01a29218-b3cd-7410-a77e-f8909e087f99`) confirms
[the sharp argument](i20-coins-private-sharp.md) at
`2cb7811c8ac9b6c5d437a16a45c82bf9cf18a48a` and the required
[reveal estimates](i20-coins-private.md) at `5cdc5a326`. Prior
exposure was the [seed review](i20-check-seed.md) at `6be865436`
and the supervisor's nested observation discussion. Before opening
the sharp proof I flagged incompatible equality laws, singular
supports, dependence on dimension, endpoint interpolation, and
insufficient quadrature or rounding control. The new [replay](i20-check-private.py)
shares only [the weight data](i20-coins-private-weights.txt).
It uses analytic moments, binary squaring for logarithms and
alternating subdivisions with separate errors for each variable.

For arbitrary four-letter input words of length $n$, Bob sees a
copy with independent erasure probability $`q=2/3`$. Alice sees
only the original and sends a single fixed-length message. The
parties have independent private coins. Compare the marginal report
after averaging the mask to independent uniform choices avoiding
each input letter. For vanishing maximum TV over inputs the infimum
asymptotic bit rate is

```math
q(2-\ell)+1/3,\qquad \ell=\log_2 3.
```

The earlier intermediate bound exceeded 0.58631. The exact value is
about 0.610025. This is a verification of COINS. Priority remains open.

## Entropy and the fixed decoder

Use a uniform input $X$, message $J$, report $Z$, reveal probability
$`r=1/3`$, message rate $R$ and $`j=H(J\mid X)/n`$ in bits.
For independent inclusion of sites in $T$ at density $`t\in[r,1]`$,
thin with probability $`u=r/t`$ to get the actual reveals. Let
$P$ be the law of $`X_i`$ given $J$ and the other extended
sites with their letters. Expectations also average a uniform site.
Write $V$ for its erased response and $`L_x`$ for its revealed
response on letter $x$. Thinning the other sites is independent of
the entire input and message given the extension. Thus fixing the
remaining input letters also gives these same kernels, with $V$
independent of the current letter. This requires Bob's coins to be
independent of Alice's even after fixing $`X,J`$, which follows
because she samples the message without access to Bob's randomness.

Let $`F(t)=\mathbb E_T H(X_T\mid J)`$, where inside the average
the index set is fixed. Differentiate the finite multilinear
polynomial by varying each inclusion probability in turn. Each
difference is exactly an expected one-letter conditional entropy,
so $`F'(t)=n\mathbb E H(P)`$. The remaining entropy after the
actual observation and message is $`F(1)-F(r)`$. Without the
message it is $`2qn`$. The difference plus $`nj`$ is the entropy
of the message given the actual observation, at most $`nR`$. Hence

```math
R\ge q(2-\ell)+j+\int_r^1\Delta(t)\,dt,\qquad \Delta(t)=\ell-\mathbb E H(P).
```

If the maximum error is $`\epsilon`$, coupling to the target loses
at most $`1+2n\epsilon`$ bits in $`H(Z\mid X)`$. Conditioning on
$J$ loses at most $`nj`$ more. Given $`X,J`$, the extension
influences the report through the reveal mask, so conditioning on
$T$ loses at most $`n[h(r)-t h(u)]`$, with binary entropy $h$.
Bound the remaining entropy by summing coordinate entropies,
using membership in the extension and $`L=L_{X_i}`$. This gives

```math
\mathbb E G_t\ge 1/3-j-1/n-2\epsilon,\qquad G_t=(1-t)H(V)+tH((1-u)V+uL)-1/3-t h(u).
```

To test the global dependence on $t$, fix $`X,J,i`$ and the current
reveal status. Draw two independent thinnings of the same other
extension bits. For one pair of thinned bits the covariance is
$`r^2(1-t)/t`$, giving correlation $`z=(1-t)/(2t)`$.
Across sites the pairs are independent. For the decoder probability
vector $D$ as a function of the other actual reveals, expand in
products of centered variance-one bits. In the expected inner
product of the two responses a site present just once kills the
term, while a site present twice contributes $z$. The result equals
the mean squared length of the extension-conditioned response.
Averaging over $`X,J,i`$ therefore gives $`\sum_{k=0}^{n-1}c_k z^k`$
with nonnegative coefficients independent of $t$ and sum at most
one by setting $`t=r`$. Each of $V,L$ has its own coefficients.
The replay also enumerates all masks on three other bits with an
asymmetric stochastic kernel and verifies the identity at five
densities with all four levels nonzero.

## Completing the bound

Use $`\lambda=\ell-1`$, $`m(V)=1-\|V\|^2`$ and
$`b(L)=\|L\|^2-1/2`$ with Euclidean norm. For the table functions
$`M,A,B`$ the local assertion at disjoint supports of $`P,V`$
and $`L_x(x)=0`$ for positive input mass is

```math
M G_t+B b(L)-(A-2\lambda)m(V)\le\ell-H(P).
```

Average over $`x\sim P`$ **before** passing to limits. The
violation and collision $`qP\cdot V+r\sum_xP(x)L_x(x)`$ are
continuous on a fixed product of simplices and each closed density
piece. At zero collision the assertion applies to every term of
positive weight and $`H(P)\le\ell`$. Compactness thus controls
both violations uniformly as collision tends to zero. Expected collision
is at most $`\epsilon`$ since even one match is forbidden.
On collisions above $`\sqrt\epsilon`$ boundedness and Markov give
vanishing loss. The number of pieces and dimensions here are fixed.

The expectation of $`b(L)`$ decreases with $t$, so subtracting its
value at $`1/2`$ shows its integral against $B$ is nonnegative.
The expectation of $`m(V)`$ is a nonnegative combination of 1 and
$`1-z^k`$ for positive $k$. All have nonpositive integral against
$`A-2\lambda`$ as checked below. Therefore

```math
\int_r^1\Delta(t)\,dt\ge \max\{0,(1/3-j)\int_r^1 M(t)\,dt\}-o(1).
```

Since $`\int M\ge1`$, adding $j$ always gives at least
$`1/3-o(1)`$. The argument permits incompatible extremizers across
densities and arbitrary encoder entropy.

For attainment reuse [the checked table construction](i20-check-seed.md)
with $`h_n=\lceil n^{2/3}\rceil`$. Send **all** the uniform index
bits privately, including the $`\lfloor n/3\rfloor`$ previously
shared. This preserves the joint sampling used in the proof and
costs at most $`\lceil nq(2-\ell)\rceil+2h_n+1+\lceil\log_2(3n)\rceil+\lfloor n/3\rfloor`$
bits. The fixed design handles every input with vanishing error.
No accuracy conditional on the mask is assumed.

## Independent certificate

The checker verifies signs and masses directly. The excess of
$`\int M`$ over one is $`132552/200000000`$. The total mass of
$B$ vanishes and its signs are nonnegative before half and
nonpositive afterwards. Endpoint conventions on the finite set
of breakpoints do not affect the integrals.

For $`j=1,2`$ here only, write $`I_{j,k}=\int_a^b t^{j-1}z(t)^k\,dt`$.
Differentiating $`t^j z^k`$ gives

```math
(j-k)I_{j,k}=[t^jz^k]_a^b+\frac k2 I_{j,k-1}.
```

Start at degree zero by integrating the monomials. At $`k=j`$
integrate $`2^{-j}(1-t)^j/t`$ directly. Keep rational coefficients
of 1 and $`\ln(b/a)`$ separately. The log is enclosed by 60 terms
of the odd series for twice the inverse hyperbolic tangent at
$`(b-a)/(b+a)\le1/2`$ and a geometric tail. This integrates each
affine weight through degree 49 without a quadrature grid. For
$`k\ge50`$, $`(\ln z)'=-1/[t(1-t)]\le-4`$ implies
$`\int_r^1z^k\le1/200`$. Bound the positive side by $`\int A`$
since $`A\ge0`$. The minimum certified slack including the constant
and tail is at least 0.001054555.

At fixed $`V,L`$, let $a$ be the reveal bit, $e$ its extension
and $O$ the output from $a$. Conditional independence of $`O,e`$
given $a$ gives
$`G_t+\ell-1/3=H(O)+I(a;e\mid O)`$. For each output the input
law is fixed, and the two arguments in the divergence defining
the mutual information vary affinely with $t$. Joint convexity
gives the endpoint reduction on each interval since $M$ is constant
nonnegative and $`A,B`$ affine. This holds for every fixed pair of
laws before substituting the actual kernels. Off the table,
$`2\lambda m(V)\le\ell-H(P)`$ follows by the possible support sizes.

All 80 endpoint prescriptions pass. For reference, the following
are the support reductions used in the replay.

- With three input letters, $V$ is a point. Equalizing the two
  other masses in $L$ is favorable by binary entropy curvature and
  $`B\ln 2\le Mr`$. At mass $p$ on the point the residual equals
  $`M(t[h(u(1-p))-h(u)]-rp)+B(3p^2/2-p)`$. At zero it vanishes.
  The replay checks that the initial slope
  $`Mr\log_2(u/(2(1-u)))-B`$ and curvature bound
  $`3B-4Mru/\ln2`$ are nonpositive.
- With one input letter, center $`V,L`$ about uniform on the other
  three. For a law with largest atom $a$ and others $`b,d`$, splitting
  off $a$ bounds divergence from uniform in nats below by
  $`2(a-1/3)^2+(b-d)^2/[2(1-a)]`$. This follows twice from
  binary curvature and extends by continuity. It dominates
  $`4/3`$ times squared centered length since $`a\ge1/3`$.
  Apply this estimate to both entropy terms. For squared length
  coefficients $`U,W`$, cross coefficient $`2C`$ and offset $S$
  in the parent's slack, the replay checks $`W\gt0`$, $`S\ge0`$
  and $`(3S+2U)W\ge2C^2`$. Completing the square suffices as the
  first squared length is at most $`2/3`$. I flagged a draft
  rounding description. The pinned revision correctly rounds
  $`\lambda`$ **up** here because its net coefficient in the
  slack is $`-2m(V)`$.
- With two input letters, permute so $`V=(p,1-p,0)`$ with
  $`0\le p\le1/2`$, allowing $L$ the entire triangle. Bound both
  entropies above by cross entropy at their respective cell centers,
  omitting the fixed zero of $V$. These are affine. The remaining
  terms on the left are $`-2(A-2\lambda)p(1-p)+B\|L\|^2`$ up to
  a constant. The replay rounds $`\lambda`$ down on the right and
  independently up inside the left. The parent's shared lower
  approximation also works because $`1-2m(V)\ge0`$ in the slack.

For this last test let the interval width be $w$ and the triangle
have side length $`\sqrt2 s`$ in three coordinates. Randomize among
vertices with the desired barycenter. The variance in $p$ is at most
$`w^2/4`$. The sum of variances in $L$ is half the expected squared
distance of two independent vertices. Their probability of differing
is at most $`2/3`$. Thus the correction to the maximum at vertices
is at most

```math
2[2\lambda-A]_+w^2/4+[-B]_+2s^2/3.
```

Start with the whole product. If the test fails, bisect the interval
when $`2w\ge s`$ and otherwise subdivide the triangle into its four
midpoint triangles. Every child must pass or split. At denominator
$`2^{18}`$ all midpoint operations are exact until mesh exhaustion,
which would reject. The replay visits 75,700 cells including 51,686
passing leaves. The minimum of $`w,s`$ reached is $`2^{-7}`$.
The parent visits 87,688 cells with a different subdivision.

For base-two logarithms the replay normalizes a positive rational
to $`[1,2)`$ and repeatedly squares, removing factors of two.
Enclose each operation outwards at 160 fractional bits. Any ambiguous
comparison to two rejects. The 44 extracted bits give a lower bound
with one last-place unit added for an upper bound. Cross entropy
costs round up and the entropy subtracted in $`G_t`$ rounds down.

## Reproduction and scope

The pinned parent Python and data SHA256 digests are
`74416186b32355126971f95bcbaba6f6b5a3628970b9444cf13d7bfe371f2903`
and `813820a099cd358f309cbebda5bba2c689cb89c8ac9e10b525c5a2cea22bf021`.
Both parent replays passed. The [independent Lean file](i20-check-private.lean)
checks `PrivateReview.lineVariance`, `triangleIdentity`,
`triangleVariance` and `gap` for the variance correction using only
`propext`, `Classical.choice` and `Quot.sound`. Use Lean 4.19.0 with
built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
python3.13 -B metrics/information-dec20/i20-check-private.py
file="$PWD/metrics/information-dec20/i20-check-private.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

The entropy derivation and continuum reductions are handwritten.
The finite inequalities rely on the integer and rational verifier.
Reopen on a failed interval enclosure, a different decoder observation
or a change to the score or coin model. No historical class claim changes.
