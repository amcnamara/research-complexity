# One-way conversion with singular priors and correlated decoder errors

CHECK · `i20-check-conversion` · 20 December 2026.
Confirmed the [one-way converse](i20-coins-strong-general.md) at
`6fd1be078`. This verifies the one-way input to
[VALUE equation (5)](i20-value-feedback.md) at `5bc7d54cc`.
Feedback constructions, the finite seed region, question-specific
outputs and the coding upper bound are outside this review. Before
reading the proof I recorded possible failures from seed dependence,
a decoder correlated across all observations, singular priors and
forbidden responses. Prior exposure included
[the restricted four-letter tilt](i20-check-coefficient.md).

## Claim

For finite channels $`A_x(y),B_x(z)`$, Alice sees only the input
word and sends one fixed-length $b$-bit message. Only Bob observes
the product channel $A$. Shared randomness is unrestricted and
input-independent, and private coins are allowed. Bob gives one
common report. Compare its law after averaging all observations
and coins to the product of $B$ at each input. Let $`\beta`$ be
the minimum row overlap.

For a prior $`\pi`$, minimize $`I(X;F\mid Y)`$ over kernels selecting
a map $`F:\mathcal Y\to\mathcal Z`$ given $X$, independently of
$Y$ given $X$, with evaluation reproducing $B$ at **every** input.
Write $`R_\infty`$ for the maximum of this minimum over priors.
Feasible kernels form a fixed nonempty compact polytope by using
constant maps. Uniform continuity of the finite entropy formula
gives a maximizing prior. At one such prior put $`d=|\mathcal X|`$
and take $`a_0,b_0,\pi_0`$ to be the respective smallest positive
entries of $`A,B,\pi`$. The claimed bound holds with

```math
\beta\le 2^{-n(R_\infty-b/n)_+^2/K^2},\qquad K=1+6\sqrt d(1+\sqrt{2/a_0})+\frac{(2+1/a_0)\log_2 d}{\pi_0 b_0}.
```

## Two exact likelihood identities

Take $`P=\pi A`$, $`P_*=\pi B`$. Denote full words by
$`\mathbf X,\mathbf Y,\mathbf Z`$. Let $`J=(C,M)`$ comprise the
seed and message. Arbitrary randomness may be reduced to a finite
distribution of deterministic action tables by presampling coins
at every possible local input and sharing this independent table
choice. The parties can ignore the extra information. Allow also
randomized kernels. Under the prior, the actual law factors as

```math
P_0=P^{\otimes n} E(J\mid\mathbf X) G(\mathbf Z\mid J,\mathbf Y).
```

Take **any** law $Q$ with full divergence to $`P_0`$ and pair
divergence to $`P_*^{\otimes n}`$ both at most $`n\kappa`$ bits.
For common mass, lift the input-report minimum by the actual
conditional distribution. Normalizing mass $`\alpha\ge\beta`$
gives these bounds with $`n\kappa=-\log_2\alpha`$ by domination.
The zero mass conclusion is immediate.

Let $`U_i=(i,J,X_{\lt i},Y_{\gt i})`$ and denote the pooled law
of $`X_i,Y_i,U_i,Z_i`$ at a uniform coordinate by $q$. Form
$`R=P q(U\mid X)q(Z\mid U,Y)`$ using arbitrary completions on
null cells. Define on each positive record

```math
L_i=\frac{q(X_i,Y_i,U_i,Z_i)}{R(X_i,Y_i,U_i,Z_i)} =\frac{q(X_i)q(Y_i\mid U_i)q(X_i\mid U_i,Y_i,Z_i)}{P(X_i,Y_i)q(X_i\mid U_i)} .
```

The ratio of the conditional probabilities of $`Y_i`$ and $`X_i`$
given $`U_i`$ is the ratio of probabilities under $Q$ given $J$
of consecutive mixed strings
$`(X_{\lt i},Y_{\ge i})`$ and $`(X_{\le i},Y_{\gt i})`$.
The product telescopes to
$`Q(\mathbf Y\mid J)/Q(\mathbf X\mid J)`$. Substitution gives
the following pointwise identity, with all terms evaluated at
the record.

```math
\frac{Q}{P_0}=\left(\prod_i L_i\right) \frac{Q(\mathbf X)}{\prod_i q(X_i)} \frac{Q(J\mid\mathbf X)}{E(J\mid\mathbf X)} \frac{Q(\mathbf Z\mid J,\mathbf Y)}{G(\mathbf Z\mid J,\mathbf Y)} \frac{Q(\mathbf X\mid J,\mathbf Y,\mathbf Z)}{\prod_i q(X_i\mid U_i,Y_i,Z_i)} .
```

After the first product each ratio has nonnegative expected log.
In the last one the denominator is a normalized sequential
predictor at each fixed $`J,\mathbf Y,\mathbf Z`$. Therefore
$`D(q\Vert R)\le\kappa`$. Likewise, subtracting divergence to
the product of pooled pair marginals from the second budget gives
$`D(q_{XZ}\Vert P_*)\le\kappa`$.

For the charge, consider

```math
\frac{Q(\mathbf X,\mathbf Y)}{P^{\otimes n}(\mathbf X,\mathbf Y)} \frac{Q(J\mid\mathbf X,\mathbf Y)}{Q(J\mid\mathbf Y)} .
```

Its expected log is at most $`n\kappa+b`$. Indeed the source
divergence plus $`I_Q(\mathbf X;C\mid\mathbf Y)`$ is at most
the divergence after retaining the source and seed. The reference
seed is independent. The extra message costs at most $b$.
Factor this same ratio as

```math
\frac{Q(\mathbf Y)}{P_Y^{\otimes n}(\mathbf Y)} \frac{Q(\mathbf X\mid J,\mathbf Y)}{\prod_i q(X_i\mid U_i,Y_i)} \prod_i\frac{q(X_i\mid U_i,Y_i)}{q(X_i\mid Y_i)} \prod_i\frac{q(X_i\mid Y_i)}{P(X_i\mid Y_i)} .
```

Only the first product is needed for the rate. It contributes
$`n I_q(X;U\mid Y)`$. The remaining terms have nonnegative
expected log by marginal, sequential and pooled conditional KL.
This proves all three inequalities in the parent's (3) without
assuming seed independence or decoder conditional independence
after tilting. Using every other observation in the auxiliary would
invalidate the first telescope. For example, conditioning fair
observations on even parity costs one bit while every omitted bit
is determined by all the others.

[Tyagi and Watanabe v2, Theorem 4 and Corollary 5](https://arxiv.org/pdf/1805.04625v2#page=12)
use mixed coordinates in Wyner–Ziv coding with an excess distortion
criterion. For the prescribed marginal here the second divergence
also controls forbidden cells. No joint target involving $Y$ was
inserted.

## Exact repair and constants

Use $`h(p,r)=\|\sqrt p-\sqrt r\|_2`$. Cauchy–Schwarz gives
$`\mathrm{TV}\le h`$ and contraction under taking marginals.
By Jensen, squared root distance is at most divergence in bits.
Conditional entropy of $X$ given arbitrary finite data is
$`3\sqrt d`$-Lipschitz in this distance. Indeed the summand for
a root vector $v$ at one value of the data is its squared norm
times the entropy of the normalized squares. Each derivative
$`2v_x\log_2(\|v\|^2/v_x^2)`$ is bounded by
$`4\|v\|/(e\ln 2)`$, with continuous zero extensions.
The function is differentiable at the zero block by its quadratic
bound. Sum squared gradients over blocks along the straight
segment, where the entire root vector has norm at most one.

Under $R$ sample a random map from $U$ by drawing one output
independently for every possible observation from the repaired
decoder, including arbitrary null completions. The resulting map
is conditionally independent of $Y$ given $X$. Data processing
and the two conditional entropy bounds yield

```math
I_R(X;F\mid Y)\le b/n+\kappa+6\sqrt{d\kappa}.
```

The input-report marginal under $R$ is within $`2\sqrt\kappa`$
TV of $`P_*`$. On forbidden pairs it has mass at most
$`1-2^{-\kappa}\le\kappa`$ by binary data processing from $q$
to $R$, since $q$ charges no forbidden pair. This smaller estimate
is essential for the stated order of this repair.

Discard a map at input $x$ if it can produce a forbidden output
for some **positive** observation probability there. Its failure
probability is at least $`a_0`$. [Lean](i20-check-conversion.lean)
bounds total discarded joint mass by $`\kappa/a_0`$.
Redirect to a constant allowed symbol. The distance in TV on
$`X,Y,F`$ is at most this mass. Using $`h^2\le2\mathrm{TV}`$
charges at most $`6\sqrt{2d\kappa/a_0}`$ additional information.
At zero-prior inputs use a constant-symbol mixture with row $`B_x`$
directly. Nothing at such inputs affects this cost.

For the resulting output rows $`D_x`$, one exact mixing weight
is the maximum of zero and $`1-B_x(z)/D_x(z)`$ over positive
$`D_x(z)`$. A positive ratio deficit requires
$`D_x(z)\gt B_x(z)\ge b_0`$. Thus this weight is at most

```math
\lambda=\min\left(1,\frac{2\sqrt\kappa+\kappa/a_0}{\pi_0 b_0}\right).
```

Using the larger common weight also works, including when clipped
to one. Add constant maps with unconditional row contributions
$`B_x(z)-(1-\lambda)D_x(z)`$ to the retained fraction of the
kernel. They sum to $`\lambda`$. Revealing the independent mixing
bit upper bounds the resulting conditional information by the
convex combination, so the cost increase is at most
$`\lambda\log_2 d`$. No input-dependent mixing entropy is paid.
For $`\kappa\le1`$ the costs sum to at most $`b/n+K\sqrt\kappa`$.
For larger values $`R_\infty\le\log_2 d\le K`$ suffices.
Feasibility and $`\beta\le2^{-n\kappa}`$ give the claimed exponent.

## Verification

The [rational replay](i20-check-conversion.py) checks both
factorizations record by record for lengths two through four,
before and after a further restriction by an input, seed and
observation parity test. Its singular prior has a null input and
its channels have forbidden outputs and impossible observations.
All six experiments have seed dependence and residual decoder
dependence on the input given the seed, message and side data.
Across 354 retained records the identities hold exactly. Repair
after pooling encounters positive forbidden mass and restores
all three target rows exactly. The displayed decimals are
diagnostics. Parent Python and Lean checks passed.

`ConversionReview.rejected` checks the support deletion inequality
on finite maps using `propext`, `Classical.choice` and `Quot.sound`.
The likelihood decompositions, continuity and coding implications
are handwritten. Use Lean 4.19.0 and Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`. Reopen if the encoder
observes the side data or if the required simulator can change
its output with the question. No priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-conversion.py
file="$PWD/metrics/information-dec20/i20-check-conversion.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
