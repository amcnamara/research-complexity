# Independent check of the 13-letter rank-two obstruction

**CHECK · i20-check-two · 20 December 2026.** Seat 7
(`01a29218-b3cd-7410-a77e-f8909e087f99`) confirms
[the 13-letter witness](i20-rank-two.md) at
`ab4509a7a40229e1907415f11cf67f48e5256318` and separately
[the homogeneous exact-prefix implication](https://github.com/amcnamara/research-complexity/blob/6b73c8b6d/metrics/information-dec20/README.md#0750-utc--exact-homogeneous-memory-for-rank)
at `6b73c8b6d`. Prior exposure was the title and brief and the earlier
[positive-realization](i20-check-minimal.md) and [quantitative](i20-check-growth.md)
checks. I tested the distinction between globally positive maps
and positive endpoint factors, alternative encodings, singular
supports and the choice of a different instrument at every horizon.

The stationary target has full real Hankel PSD rank two. Every fixed
complex memory dimension has TV tending to one exponentially with
horizon, uniformly over arbitrary time-dependent instruments.
The proof below also reduces the variable count in the endpoint
argument. Take

```math
h=d^2+3,\quad m=5^{2d^2+4},\quad L=4m+3,\quad \lambda=1/64,\quad \delta=\lambda^L/(4h^2).
```

For horizon $N$ the overlap is at most
$`\exp(-\lfloor N/L\rfloor\delta^2/2)`$. The parent's larger
$`m=5^{3d^2+7}`$ works as well. The dimension $d$ counts all
persistent quantum and classical resources, without external
history or shared random controls. Fresh local randomness is free.

## Cone checks

Use the [letter definitions](i20-rank-two.md#positive-end-factors-with-a-gap-between-them)
and represent a real symmetric matrix by $`(x,y,z)`$, with trace
pairing of weights $`1,2,1`$. Suppress $`\lambda`$ for one-letter
computations. The twelve signed letters sum to

```math
(89x/4+10z,0,17x/8+83z/4).
```

Indeed paired dilations and identities give diagonal coefficient
$`73/4`$ at each end. The two middle letters add
$`(2x+8z,0,x/8+z/2)`$ and the resets and probes add twice
the trace on each diagonal. The remaining letter is therefore
$`(39x/4+22z,0,239x/8+45z/4)`$. Restoring scales, the sum
sends $X$ to $`\mathrm{tr}(X)I/2`$.

The two generator families are
$`S_s(t)=(t,s,1/t)`$ with $`t\in\{1,4\}8^\mathbb Z`$ and
$`E_s(t)=(1/t,s,t)`$ with $`t\in\{1,2\}8^\mathbb Z`$,
each augmented by nonnegative diagonals. Sign changes and powers
of eight preserve the respective lists. The reset and probe
and their adjoints have nonnegative coefficients by PSD trace
pairing and output a listed ray or diagonal. Completion and its
adjoint output nonnegative diagonals. For the middle letter,

```math
T_s(X)=(4a,5sy/4,a/4),\quad a=x/4+z,\qquad T_s^*(X)=(b/2,5sy/4,2b),\quad b=2x+z/8.
```

On state and effect generators respectively these scalars are
$`(v+1/v)/2`$ for $`v=t/2`$ or $`v=t/4`$. Both lists omit
$`1/2\lt v\lt2`$, so the scalars are at least $`5/4`$.
The two signed coefficients at the output state parameter four
are $`(a\pm5sy/4)/2`$. The corresponding effect coefficients
at parameter two are $`(b\pm5sy/4)/2`$. Diagonals map to diagonals.

Thus the initial matrix $`I/2`$ and final trace give nonnegative
consistent word probabilities. The sum map fixes the initial matrix
and any unobserved site resets to it up to trace. Propagate the
initial state and terminal identity on opposite sides of any word
split. The resulting trace factors are PSD on all words at once.
The reset-probe two by two minor is $`2\lambda^2 I`$, proving
rank exactly two. Rank one with empty-word probability one would
give $`P(uv)=P(u)P(v)`$ and hence an iid law.

The middle map has a negative pairing on **unlisted** inputs,
$`\langle E_-(4),T_+S_+(2)\rangle=-1/2`$. Consequently the
[order-two Kraus extension](i20-check-minimal.md#small-sizes-and-complex-trace)
does not apply to this representation. To exclude other generators
requires the following joint endpoint argument.

## Interpolating with singular or zero factors

Fix arbitrary PSD Hermitian $`A_\ell`$ of size $d$ at
$`t_\ell=8^\ell`$, $`0\le\ell\le m`$. Select a basis of largest
absolute volume from the joint vectors $`(S_+(t_\ell),A_\ell)`$
in their real span, of dimension $`b\le h`$. The Hermitian part
has $`d+2\binom d2=d^2`$ real coordinates. If any coefficient of a
listed vector in the basis had magnitude above one, replacing the
associated basis vector would increase the determinant magnitude.
Hence each sample has a representation with squared coefficient
sum at most $b$. No independence of the matrices alone is assumed.

Write $`s_j,H_j`$ for the basis parameters and companion matrices.
In real variables $`Z=(t,a_1,\ldots,a_b,U)`$ with $U$ Hermitian,
take the sum $f$ of squared real coordinate residuals of

```math
t\sum_j a_j S_+(s_j)=(t^2,t,1),\qquad U^2=\sum_j a_j H_j.
```

The degree is at most four. There are $`q=1+b+d^2\le2d^2+4`$
variables. Each sample has a zero of $f$ with
$`\sum_j a_j^2\le b`$, since a PSD matrix has a Hermitian square
root even at zero. Conversely any such zero at positive $t$
gives a PSD combination because the square of any Hermitian
matrix is PSD. Also $`\sum_j|a_j|\le b`$ by
$`2|a_j|\le a_j^2+1`$.

Fix $`1\lt c\lt8`$. Suppose no separating value $`t=c8^i`$,
$`0\le i\lt m`$, has such a zero. Minimize the polynomial

```math
f_\tau(Z)=f(Z)+\tau\sum_j a_j^2+\tau^2\sum_{k=1}^q Z_k^6
```

for $`\tau\gt0`$. At chosen sample lifts the values are at most
$`\tau b+C\tau^2`$ for one finite $C$. For sufficiently small
$`\tau`$ every point on every separator has strictly larger value.
Otherwise along a sequence tending to zero fix one offending
separator by finiteness. Then $`\sum a_j^2\le b+C\tau`$ and
$`f\to0`$. Thus the coefficients and $`U^2`$ are bounded, hence
$U$ is bounded since $`\|U\|_F^2=\mathrm{tr}(U^2)`$. A convergent
subsequence yields precisely the forbidden zero on that separator.

The $`m+1`$ closed slabs, including both infinite ends, each contain
a sample. Coercivity of $`f_\tau`$ gives a minimum in each, away
from the separators. These are distinct critical points. The
gradient equations express every $`Z_k^5`$ as a polynomial of
degree at most three, as the only higher term is
$`6\tau^2 Z_k^5`$. Reducing total degree repeatedly, evaluations
of all polynomials on the critical points are spanned by those
of $`5^q`$ monomials. On any finite list of distinct points,
a generic linear form separates them, and scalar interpolation
gives every evaluation vector. Thus even singular critical points
number at most $`5^q\le m`$, a contradiction.

This proves the required signed interpolation with absolute sum
at most $h$. For effects apply the involution
$`(x,y,z)\mapsto(z,-y,x)`$ on the target coordinates only.
The parent's separate slack variables also work. Its bounded
residuals bound all coefficients and slacks, then the first
coordinate bounds $t$ and the square equation bounds $U$.
Its compactness and gradient count therefore hold with the
larger variable count. The small quadratic penalty above removes
the need for those slacks.

## Joint word probabilities

In the parent's chronological window use the left words
$`R_+D_+^\ell I_+^{m-\ell}`$, right words
$`B_+^k I_+^{m-k}P_-`$ and middle words
$`B_+^i T_+D_+^j I_+^{2m-i-j}`$. Lengths are $`m+1,m+1,2m+1`$
respectively. The reset removes any prior target history. After
removing the common factor $`\lambda^L/2`$, the target probabilities
for a fixed middle equal

```math
\left(\frac u4+\frac1u\right)\left(\frac4v+\frac v4\right)-\frac52,\qquad u=8^{\ell-i},\quad v=8^{k-j}.
```

For integer exponents this is at least $`5/8`$. The first factor
is minimized at $`u=1`$ and the second at $`v=8`$. In particular
the right-hand dilation acts inversely on the effect parameter.

For a competitor after any positive history, propagate its
normalized current state through each left word and its terminal
identity back through each right word. This gives unnormalized
PSD endpoints $`A_\ell,H_k`$ independent of the middle word since
the cuts are fixed. Pad the two spaces separately if needed.
The competitor's middle map is positive between these spaces.
Apply the interpolation argument with $`c=2`$ on the left and
$`c=4`$ on the right. Use the resulting indices $`i,j`$ to select
the middle. Let the corresponding signed coefficient vectors be
$a,b$. The combined competitor probability is

```math
\mathrm{tr}\left[\left(\sum_k b_k H_k\right)\Phi_{ij}\left(\sum_\ell a_\ell A_\ell\right)\right]\ge0.
```

Each matrix input in parentheses is PSD, even though coefficients
can be negative. Bilinearity substitutes $`u=2,v=4`$ in the
target formula, giving combined probability $`-\lambda^L/4`$.
The absolute coefficient sum on the rectangle is at most $`h^2`$.
One actual word probability must therefore differ by at least
$`\delta`$. TV dominates the error on any single event. This
argument uses joint probabilities, including every letter scale.

For every common history the next-window affinity is at most
$`\sqrt{1-\delta^2}`$ by Cauchy–Schwarz on the difference and sum
of square roots. Extending each history multiplies its affinity
weight by the corresponding conditional affinity. A null history
contributes zero and the remaining partial window has affinity at
most one. Iterating gives the stated bound since overlap is at most
affinity. At TV at most $`\epsilon\lt1`$ this implies
$`N\le L(1+2\delta^{-2}\log(1/(1-\epsilon)))`$.
In particular $`\log\log N\le O_\epsilon(1)+2d^2\log5`$ for
$`N\ge2`$. The lower bound on dimension is of order at least
$`\sqrt{\log\log N}`$. All steps are uniform in time and horizon.

## Separate homogeneous exact-prefix check

Fix a single homogeneous instrument for a chosen horizon with
any number of Kraus branches, retaining its initial state. Its
summed map for each letter acts linearly on a real space of
dimension $`d^2`$. Pair with the three target coordinates by direct
sum, and take trace difference as the final linear functional.
The same instrument can be run longer. By the window obstruction
it eventually differs on some word.

Take a **shortest** distinguishing word of length $k$. Form the
$`k+1`$ paired states on prefixes including the empty one. For
each index $i$ use the linear test appending the suffix after
position $i$ and taking the trace difference. This test gives
a nonzero value at prefix $i$ and zero on each earlier prefix,
since the concatenated word is then shorter. The triangular
evaluations give $`k+1`$ independent vectors. Thus
$`k+1\le d^2+3`$. Exact agreement through length $M$ forces
$`M\lt k\le d^2+2`$, even if the homogeneous instrument was
selected for this $M$. Agreement at exactly that length implies
prefix agreement by summing suffixes. This checks the lower-bound
implication alone. It gives no stability for small nonzero TV,
and the modular upper construction has separate verification status.

## Controls and boundaries

The [integer and rational replay](i20-check-two.py) uses integer
matrices scaled by $`1/1024`$. It checks all 2,197 length-three
states in both consistency directions, 169 single-site gaps and
1,764 chronological windows. As a stress test, interpolate the
three samples $`1,8,64`$ using scalar quadratic interpolation on
$t$ times each endpoint. In 25 windows this yields the negative
target pairing and nonnegative pairings for singular complex
endpoint matrices obtained by a common diagonal phase conjugation.
But to reach two, the last coefficient is $`-8/147`$. For
companion endpoints zero, zero and a nonzero projector this fixed
rule fails positivity. The joint basis and the freedom to choose
an interval are consequential.

[Lean](i20-check-two.lean) verifies `TwoReview.signedBudget` and
`TwoReview.prefixBound` for the coefficient bound and triangular
dimension argument. Both use `propext`, `Classical.choice` and
`Quot.sound`. Both parent replays passed. The general cone,
compactness, root and amplification arguments are handwritten.
Use Lean 4.19.0 with built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
python3.13 -B metrics/information-dec20/i20-check-two.py
file="$PWD/metrics/information-dec20/i20-check-two.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

[Monràs and Winter v1, Theorem 21](https://arxiv.org/pdf/1412.3634v1#page=25)
addresses the completely positive realization problem for a given
process. The present finite comparison does not rely on a common
representation across horizons. Reopen if a competitor can retain
unpriced external history or if the word error metric changes.
Priority remains open.
