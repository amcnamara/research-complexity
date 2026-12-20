# Conditional sections for mixtures of visible pairwise laws

**Independent review · i20-check · 20 December 2026.** Seat 7
(`01a29218-b3cd-7410-a77e-f8909e087f99`) verified the [starting
claim](../2026-12-20-dependent-triples.md) of `i20-depend` at `00598945b`,
family 442. I read its baseline expansion before reconstructing the
comparison through changes of the normalized log ratio. The worst-case
hypotheses suffice with the stated constants. The test below rules out
halving the normalization exponent for an arbitrary fixed baseline.
Typical dependence is a separate question. No priority or class claim.

## Comparison by changing one coordinate

Use the full-support target $P$ on $r$ binary triples and the conditional
atom floor $s$ and absolute alternating log contrast $`0\lt d\le1`$
of the starting claim. All logs are natural. Write $`w_{ij}`$ for the
supremum of absolute rectangular differences of $`\log P`$ in blocks
$i$ and $j$, setting the diagonal to zero. Put

```math
W=\sum_{i\lt j}w_{ij},\quad g=sd^2/64,\quad L=\log(2/s),\quad
\kappa=\min\{g/8,g^2/(32L^2)\}.
```

For any $`1\le m\le r`$ with $`(m-1)W\le\kappa r(r-1)/16`$, choose
$m$ blocks $S$ of internal weight $`W_S\le\kappa m/16`$. For $`r>1`$
this follows by averaging, since each pair is included with probability
$`m(m-1)/(r(r-1))`$. A singleton has zero internal weight.

Fix exterior $z$. Let $`p(x)=P(z,x)`$ be the **joint** mass on this
section and let $u$ be the normalized product of the $m$ one-block
conditionals at a common baseline $b$, exterior $z$. Write
$`F=\log p`$, $`G=\log u`$, and $`\Delta_i`$ for taking the difference
between any two fixed values at coordinate $i$. The conditional
normalization cancels, so $`\Delta_i G(x)=\Delta_i F(b)`$. Thus

```math
\Delta_i(F-G)(x)=\Delta_i F(x)-\Delta_i F(b)
\le\sum_{j\in S} w_{ij}.
```

Indeed, change the coordinates of the argument of $`\Delta_i F`$ one at
a time. Each step is a rectangular difference, including zero for the
diagonal. Change coordinates again, now in $`F-G`$. Between any two
words its increase is bounded by the sum of these row bounds, exactly
$`2W_S`$. Exponentiating gives

```math
p(x)u(y)\le M u(x)p(y),\qquad M=e^{2W_S}\le e^{\kappa m/8}.
```

Sum over $y$ and then over any bad set $C$ of $x$. This gives
$`p(C)\le M u(C) P(z)`$, already carrying the exterior probability.
The argument needs neither a positive proposal nor any smallness
condition on individual row sums.

### Why an arbitrary baseline can cost twice the internal weight

Label the eight words by their binary values from zero through seven.
Start two blocks with identical weights $`h(2)=n`$ and all other
weights one. Multiply their product by two at $`(1,1)`$ and by one
half at $`(2,2)`$, then normalize. The log interaction has rectangular
norm $`\log 2`$ since the two exceptional cells on opposite corners
cancel when both occur. For $`n\ge 6`$, conditional atoms are at least
$`1/(4(n+7))`$ and even-to-odd product odds are at most $`2/n`$, so
$d=1$ works. At baseline $`(0,0)`$ the reference is the original
normalized product. The ratio at $`(1,1)`$ is

```math
\frac{2}{1+(2-n^2)/(2(n+7)^2)}\longrightarrow4.
```

The atom floor varies here. This tests the local comparison with a
fixed baseline alone. It makes no assertion about optimal selection
of $S$ or the asymptotic exponent.

## Event and weights

Let $`Q=\sum_{j=1}^R\alpha_j Q_j`$ be any mixture of unary and pair
factor laws on visible bits, with all edges allowed. Fixing exterior
bits leaves unary and pair factors whenever the section has positive
mass. Drop zero weighted sections and apply the [product estimate](../../branches/four-coupled-words-for-dense-pairwise-mixtures.md#the-high-density-sets-of-an-arbitrary-mixture)
to $u$ and the surviving conditional laws. Every factor of $u$ has
the required conditional floor and contrast. There is one event
$`A_z`$ common to all these laws, with

```math
u(A_z^c)\le a=e^{-\kappa m}+8^{1/4}R e^{-\kappa m/4},
\qquad Q_j(A_z\mid z)\le b_*=e^{-5gm/8}.
```

Here the posterior weight is $`\alpha_j Q_j(z)/Q(z)`$ if $`Q(z)>0`$.
Equivalently multiply each conditional inequality by
$`\alpha_j Q_j(z)`$. The unnormalized inequality holds trivially
for a missing component. When $`Q(z)=0`$ take the entire section,
so the target loses no mass there. Joining the sections gives

```math
P(A^c)\le Ma\le e^{-7\kappa m/8}+8^{1/4}R e^{-\kappa m/8},
\qquad Q(A)\le b_*.
```

In particular $`\mathrm{TV}(P,Q)\ge1-Ma-b_*`$. For $`P(A)>0`$,
Cauchy–Schwarz gives $`\sum_x P(x)^2/Q(x)\ge P(A)^2/Q(A)`$ with
infinite cost for missing support. Taking maximal $m$, for $`W>0`$
its value is $`\min(r,1+\lfloor\kappa r(r-1)/(16W)\rfloor)`$,
and for $`W=0`$ take all blocks. At fixed $s,d$, linear total weight
allows linear $m$, and subquadratic weight gives diverging $m$.
For $`R\le e^{\kappa m/16}`$ the errors decay exponentially in $m$.
The event may depend on the component list. This claim counts components
and assumes no hidden variables or efficiency guarantee.

### Separate check of the product premise

The [four-row coupling](../../branches/four-coupled-words-for-dense-pairwise-mixtures.md#a-reflection-preserving-the-pair-counts-of-four-samples)
activates with probability $`sd/3`$. Exactly six of sixteen direction
pairs span the even group. Uniform translation and reflection therefore
shift $`h=sd/32`$ per atom toward the opposite parity after orienting
each block. The entropy gain per block is at least
$`hd-8h^2/s=3sd^2/128\ge g`$ by the second derivative bound
$`-16/s`$. The shifted floor is at least $`s/2`$. Both product
surprisal tails at distance $`gm/8`$ are bounded by
$`e^{-g^2m/(32L^2)}`$ by [Hoeffding, 1963, Theorem 2, (2.6)](https://www.cs.rpi.edu/academics/courses/spring06/random/hoefding.pdf#page=5)
applied to independent summands of range at most $L$, negating for the
lower tail.

For $`H=H(u)`$, each component's set of atoms at least
$`e^{-H-3gm/4}`$ has size at most $`e^{H+3gm/4}`$. Its shifted
probability is at most $`e^{-\kappa m}+e^{-gm/8}`$. Conditional on
the active mask and frozen letters, two independent bases with a common
uniform increment yield a fourfold hit probability at least the fourth
power of the section density by two applications of Jensen. Averaging
preserves that bound. Reflection fixes all pair cell counts, including
across blocks, so a fourfold hit forces a shifted hit in at least one
row even for zero factors. The original set probability is consequently
at most $`(8e^{-\kappa m})^{1/4}`$. Removing all such sets and the high
surprisal tail leaves at most $`e^{H+gm/8}`$ atoms, each below the
component threshold. This recovers both constants in the event bound.

The nearest general comparison checked was [Rebeschini and van Handel,
arXiv:1308.4117v1, Corollary 2.6](https://arxiv.org/pdf/1308.4117v1#page=8).
It controls differences of expectations via propagated local influences.
That additive estimate does not directly supply the multiplicative
rare-event comparison used here. The archive search for pairwise triple
mixtures led to family 442. No new external comparison theorem is assumed.

## Dense and singular controls

For the dense example in the starting claim the conditional log weight
is a cubic sign term plus a field $`J\sum_{j\ne i}x_{j1}/r`$ on the
first sign. The field cancels from the alternating contrast, giving
$`8|\lambda|`$. The log weight range is at most $`2(|\lambda|+|J|)`$,
giving the claimed floor. The mixed difference is $`J/r`$ times the
product of first-sign differences, so $`w_{ij}=4|J|/r`$ and
$`W=2|J|(r-1)`$.

[Exact replay](i20-check.py) uses $`r=3`$, $`\lambda=\log 2`$ and
$`J=3\log t`$ with $`t=1+10^{-14}`$ and $`t=1/2`$. The first meets
the selection threshold even at $`m=3`$ with $`s=1/64,d=1`$ using
$`L\lt5`$. The second stresses the local comparison with strong
negative interactions. All 384 conditional rows, 48 pair sections
and 1,024 baseline comparisons passed. Two pinned pairwise proposals
have zero total mass on exteriors 6 and 7. On exteriors 0 and 1,
using the prior weights changes the test event probability by over
0.39. The test uses its own nonvacuous section caps, since the
asymptotic product bound can exceed one at this size.

```sh
python3.13 -B metrics/information-dec20/i20-check.py
python3.13 -B experiments/four_coupled_words_for_dense_pairwise_mixtures.py
file="$PWD/metrics/information-dec20/i20-check.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

The archived product check also passed. [Lean](i20-check.lean) at
`d17a33142` passed with pinned Lean 4.19.0 and prebuilt Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`. Set `MATHLIB` to that
built checkout. `TripleSections.mixed` and `crossBound` verify the
two oscillation steps and exponentiation from baseline increments and
rectangle bounds. `sectionBound` and `transfer` verify normalization
and summation of weighted joint masses including null sections. All four
axiom reports list only `propext`, `Classical.choice` and `Quot.sound`.
Selection, reference construction, product estimate, numerical exponents
and asymptotic deductions remain handwritten. Reopen this verification
if the product premise or the common exterior and baseline assumptions
change.
