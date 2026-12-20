# Independent check of the prefix rank and memory separation

**CHECK · i20-check-rank · 20 December 2026.** Seat 7
(`01a29218-b3cd-7410-a77e-f8909e087f99`) confirms [the RANK result](i20-rank.md)
at `a48c1a011`. Before opening that proof I had seen the assignment
and first review summary. I recorded three possible failures with the
supervisor, concerning discontinuous selections, singular or unbounded
factors and loss of the fixed error gap under adaptive repetition.
This check uses a different factor normalization, deterministic cell
averages, a coefficient contradiction and a formal conditional inequality.

For the specified binary process every full prefix cut has real PSD
rank at most four. For each fixed complex memory dimension $d$,
uniformly over permitted generators of length $N$, TV tends to one
exponentially in $N$. The rate depends on $d$. The order of quantifiers
matters. The argument provides no explicit dimension growth rate.

## What memory forces

A generator may choose a fresh sequence of instruments for each horizon.
All information persisting from earlier outcomes is in the memory,
including classical control. The result allows arbitrary encodings
there, time dependence and fresh randomness. It excludes an external
reader of earlier outputs or an uncharged common random seed.

Use consecutive groups $`x,(a,b),z`$. For the memory left by $x$
write the unnormalized state as $`\sum_i r_i r_i^*`$, and for the
effect of $z$ write $`\sum_j e_j e_j^*`$. A Kraus operator $K$ for the
middle output contributes $`|e_j^* K r_i|^2`$ on this pair of vectors.
This is the squared inner product between the column stacking of $K$
and $`\overline{r_i}\otimes e_j`$. Taking outer products and summing
separately over Kraus operators and pairs $`(i,j)`$ gives PSD factors
of size at most $`d^2`$ for rows $`(x,z)`$ versus columns $`(a,b)`$.
The Kraus family is the same for every $x$. This remains true for
rank-deficient states and varying memory spaces of dimension at most $d$.

For the parent's weights $`F(u,v)`$ with $`u=x-a`$ and $`v=z-b`$,
the matrix in $v$ has nonnegative principal minors through order two
because diagonal entry $i$ dominates $`u_i^2`$ and the off-diagonal
square is $`u_i^2u_j^2`$. Its determinant expands to
$`\sum_{i=1}^3 u_i^4u_{i+1}^2-3u_1^2u_2^2u_3^2`$ with cyclic
indices, nonnegative by AM–GM. Hence both separate quadratic forms
are PSD. The grid contains scaled copies of $`(e_1,e_2)`$ where
the weight is positive.

At a bit cut before the midpoint, hold the suffix fixed. The weight
is a PSD quadratic in the known prefix contribution to $u$ plus the
suffix translation. Homogenizing with a fourth coordinate gives the
suffix PSD factor by congruence and the prefix vector gives a rank-one
outer product. After the midpoint the suffix supplies the free vector
in $v$ and the prefix supplies the translated form. At the midpoint
the translation vanishes and size three suffices. This uses direct
sums of signed digit contributions, so carries never need encoding.
Other independent blocks multiply rows and columns by nonnegative
numbers. Summing over omitted terminal bits adds PSD factors on
the suffix side. Thus truncation preserves all these bounds.

## Compact factors without a nonsingularity assumption

For a finite matrix with entries at most $C$ and complex PSD factors
of size $r$, split each row factor into at most $r$ rank-one vectors.
If their joint span has dimension $`k\gt0`$, compress the column factors
to this span. In orthonormal coordinates let $V$ be the matrix of
$k$ vectors from this finite list with maximal absolute determinant.
It is invertible. Each vector $v$ in the list satisfies
$`\lVert V^{-1}v\rVert_\infty\le1`$ by replacing a single column
and using Cramer's rule. Use $`V^{-1}v`$ in the new row factors
and $`V^*BV`$ for each old column factor $B$. Pairings are unchanged.
Row traces are at most $`rk`$. Each column diagonal entry is a
nonnegative summand of an original matrix entry, so column traces
are at most $`kC`$. Pad by zeros. For zero span take both sides zero.

These uniform bounds imply compactness of the allowed individual
factors, since PSD matrices with bounded trace form a closed bounded
set. In particular a limit of fixed-size finite tables of PSD rank
at most $r$ still has that rank bound. This proof works over complex
coordinates without a bound on the original gauge.

## Discontinuous limits and the translation test

Assume the unnormalized interval tables on all dyadic grids had one
rank bound $r$. Their entries are bounded by the maximum $C$ of the
continuous kernel $`H(t-s)=F(x-a,z-b)`$ on the pair of unit cubes.
Extract a diagonal subsequence of the bounded factors on all dyadic
labels. We obtain $`H(t-s)=\mathrm{tr}(A_t B_s)`$ for dyadic points
only. Choose a real basis from the dyadic columns $`B_{s_j}`$.

For each interior $t$, the finite system

```math
\mathrm{tr}(UU^*B_{s_j})=H(t-s_j)\quad\text{for every basis column}
```

has a solution. Approach $t$ by dyadic rows, take a cluster point of
the corresponding factors and a square root. The solutions form a
semialgebraic set in real coordinates of $`(t,U)`$ since the basis
entries are fixed real and imaginary constants. Projection to $t$ is
linear and has the full open cube as image. [Fawzi v1, Theorem 6,
page 9](https://arxiv.org/pdf/1905.02575v1#page=9) supplies a
semialgebraic section. Extending each selected scalar coordinate
by zero outside the cube preserves semialgebraicity. [Theorem 4,
page 8](https://arxiv.org/pdf/1905.02575v1#page=8) then supplies a
common interior smooth point $w$ because a finite union of proper
polynomial zero sets has empty interior. Only two derivatives are needed.

For every dyadic column its basis expansion gives the right identity
for dyadic rows and hence a polynomial identity in $t$ by density.
Thus the selected solution works for all dyadic columns and all
interior rows. Choose **one** cluster point $`B_*`$ of dyadic column
factors approaching $w$. Holding any row fixed along that same
subsequence yields

```math
H(h)=\lVert B_*^{1/2}U(w+h)\rVert_F^2.
```

No smoothness of the original factors or the column limits has been
assumed. Along each ray the real and imaginary scalar entries are
$`O(\lVert h\rVert^2)`$ by homogeneity. The constant and linear
Taylor terms therefore vanish. Dividing the squared identity along
each ray by the fourth power of its parameter gives a representation
of $F$ as a sum of squares of real homogeneous quadratics. The two
coordinate subspaces $`u=0`$ and $`v=0`$ force every summand to be
bilinear.

Collect the coefficients of $`u_i v_j`$ across these bilinear forms
into a real vector $`c_{ij}`$. The diagonal vectors are unit by the
coefficients of $`u_i^2v_i^2`$. For each distinct pair one of
$`c_{ij},c_{ji}`$ is zero because its squared monomial is missing.
The coefficient of $`u_i u_j v_i v_j`$ now forces
$`\langle c_{ii},c_{jj}\rangle=-1`$. The squared length of the sum
of the three diagonal vectors would be $`3-6=-3`$. This contradiction
proves unboundedness, and nesting of the grids makes it eventual.

## A positive TV floor by averaging cells

Fix $d$ and one coarse grid whose unnormalized interval matrix has
PSD rank above $`d^2`$. Its max-norm distance $`\gamma`$ to that
closed rank class is strictly positive. Choose dyadic side length
$`\ell`$ no larger than the mesh so that the kernel varies by at
most $`\gamma/2`$ when both arguments move within their rightward
half-open cells. This uses uniform continuity and the omission of
the upper endpoint from each grid.

On any sufficiently fine grid multiply the competitor probabilities
by the target normalizer. The mean absolute entry error is at most
$`2C\,\mathrm{TV}`$, including at zeros. Average each row cell and
each column cell. These are separate positive linear combinations
of factors, preserving the rank bound. Each product cell occupies
fraction $`\ell^{12}`$ of all entries, so even its worst mean absolute
error is at most $`2C\,\mathrm{TV}/\ell^{12}`$. Comparison with the
coarse matrix gives

```math
\gamma\le\gamma/2+2C\,\mathrm{TV}/\ell^{12},
\qquad \mathrm{TV}\ge\gamma\ell^{12}/(4C).
```

This deterministic bound allows arbitrary spikes in the competitor.
It is nonconstructive through the choice of the coarse witness and
its distance. It also verifies the parent's subsampling step.

## Amplification without resetting the memory

Fix one obstructed scale $m$ with TV floor $`0\lt\delta\lt1`$.
At each block boundary condition on a prefix of positive probability
under both laws. The competitor starts the next block in a normalized
state determined by that prefix. Summing out the future preserves
trace. Regardless of horizon or initial state, the next block obeys
the same interval test. The target conditional block is independent.
A null prefix contributes zero before and after extension.

For two conditional laws at TV distance at least $`\delta`$, use the
scalar inequality

```math
2ab+\delta|a^2-b^2|\le(1+\delta^2/2)(a^2+b^2).
```

It follows by adding squares of $`2(a-b)\pm\delta(a+b)`$ with the
appropriate sign and $`\delta(a-b)`$, then dividing by four.
Insert square roots of the two masses and sum. Root affinity is
at most $`\eta=1-\delta^2/2`$. Multiplying by each prefix affinity
contribution and summing bounds the extended affinity by $`\eta`$
times the old one. Use $`\delta=0`$ for all other extensions.

The first $`J=\lfloor N/24\rfloor`$ scheduled blocks fit because the
sum of their scales is $`\sum_{k\ge0}\lfloor J/2^k\rfloor\le2J`$.
At least $`J/2^m-1`$ have scale $m$. Thus
$`1-\mathrm{TV}\le\eta^{J/2^m-1}`$ by bounding pointwise minima by
geometric means. This proves exponential loss even when the generator
is replaced for every horizon. Free external feedback would invalidate
the common middle operation and falls outside the model.

## Coverage

[Independent Lean check](i20-check-rank.lean) at `08576e550` proves
`IntervalReview.affinity` and `IntervalReview.extend` for arbitrary
finite kernels, requiring the gap only on common positive histories.
The [parent Lean proof](i20-rank.lean) independently excludes bilinear
sums of squares. All three axiom reports contain only `propext`,
`Classical.choice` and `Quot.sound` on Lean 4.19.0 with Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`. The other steps above
are handwritten. The parent's [Python controls](i20-rank.py) passed
unchanged, including the transpose failure control. From the repository
root with `MATHLIB` pointing to that built checkout, run

```sh
python3.13 -B metrics/information-dec20/i20-rank.py
for name in i20-rank i20-check-rank; do
  file="$PWD/metrics/information-dec20/$name.lean"
  (cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
done
```

The archive comparison remains [family 885](../../branches/approximate-psd-ranks-of-the-two-cubic-totals.md).
The external premises checked here are the selection and regularity
statements in [Fawzi v1](https://arxiv.org/abs/1905.02575v1),
also [published](https://doi.org/10.1007/s00220-021-04163-2).
Reopen this verification if the memory interface or error criterion
changes. Literature priority is unresolved. Class obligations are unchanged.
