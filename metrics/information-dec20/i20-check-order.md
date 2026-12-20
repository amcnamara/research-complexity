# Product separation at arbitrary interaction order

CHECK · `i20-check-order` · 20 December 2026. I checked the
[MIX product lemma](i20-mix-order.md) at `94e8cc516` and the
[product premise](i20-depend-contrast.md#setting-and-product-premise)
of `be749de2c`. Prior checks concerned triples and conditional
orientation. Before the new proof I recorded mixed marginal failure,
unequal floors, null sections and missing orientation as rivals.
The first character proposal had a simultaneous-hit gap. MIX then
suggested the boundary transform. Several seats independently found
the conditioning trick. I sent the explicit strip comparison before
reading the derivation. An initial message omitted the surviving
factor $`2^{-d}`$ in its weight. The corrected calculation follows.

**Verdict.** The analytic lower bound works at every fixed order.
The direct character argument and its four-site repair have different
ranges. I verify the product input for DEPEND only. No conclusion
about overlapping targets follows here without an additional transfer.

## The signed tables and their limits

For the first attempt use binary signs, with row indices in a binary
vector space. A column is a constant sign times a character
$`(-1)^{u\cdot r}`$ in row $r$. For a fixed collection of $d$ nonzero
slopes whose only dependency is the full set, assigning the same
slope to each site of its color at every active block works for
crossed counts. Any $`d-1`$ sites use a proper subset. The distinct
characters there are independent fair signs under uniform rows.
Flipping one whole color preserves their joint table including
repetitions and constant columns. But a singleton on one active even
face is hit with positive probability per row and zero probability in
all rows. The conditional hitting step in
[family 442](../../branches/four-coupled-words-for-dense-pairwise-mixtures.md)
needs a separate justification.

### Four sites

Reserve independently in each block a fraction $`a_i`$ of uniform
favored parity on its binary face. This is feasible if
$`a_i/8`$ is at most the least favored-cell mass. Nonreserved words
are frozen using the residual. A favored class may be identified
with the even group by fixed bit translations. On a reserved block
draw uniform even $x$ and a fair bit $h$. When $`h=0`$, use $x$ in
all eight rows. When $`h=1`$, draw two further independent uniform
even directions $u,v$ and use

```math
x+r_1\mathbf 1+r_2u+r_3v,\qquad r\in\{0,1\}^3 .
```

All nonconstant slopes have first bit one. Flip all columns of slope
$`(1,0,0)`$. Every joint moment of at most three columns is preserved.
An odd number of nonconstant entries has zero mean. Two have zero
mean unless the slopes coincide, when both flip or neither does.
Binary moment inversion gives every cell count. The four slopes in
a toggled block sum to zero, so odd multiplicity of the flipped
slope occurs exactly when all four are distinct. There are
$`4!=24`$ such pairs out of 64. Uniform $x$ makes each transformed
row uniform in its new parity. Independence across blocks survives
within each row. Each reserved block switches parity with probability
$`3/16`$, moving $`3a_i/128`$ per favored cell. With positive floor
and contrast, sufficiently small positive shifts raise entropy by
the directional derivative, the absolute alternating log contrast.

For an event $B$ condition first on the reserve set and residual
words. Fix also the toggle set $S$ and all untoggled words.
On the remaining product group use
$`f(x)=\mathbf1_B(x)\mathbf1_B(x+\mathbf1_S)`$, inserting frozen
letters implicitly. The probability all eight rows hit equals

```math
\mathbb E_u\left(\mathbb E_x f(x)f(x+u)\right)^2\ge(\mathbb E_x f(x))^4.
```

This can be zero even for a positive conditional one-row hit.
Average the fourth power over toggles and untoggled words using
Jensen. The inner pair is now iid conditional on the coset of the
all-ones subgroup in **each** reserved block. Thus its mean hit is
at least the squared one-row probability given the reserves and
residuals. Jensen again gives the unconditional eighth-power bound.
The [exact test](i20-check-order.py) includes all 256 single-face
events.

### An obstruction from four-column supports

Consider an adaptive binary doubling with original slopes and all
their successive prefix projections present together, padded with
zeros to full length. Zero slopes may be treated as virtual constant
columns. In any output row preserving all tables through order four,
divide each sign by its value in the original row of index zero.
The resulting ratio $`R(u)`$ is well defined on slopes by pair
supports, with $`R(0)=1`$. For any two lifted slopes $`u+e,v+e`$
using the newest direction $e$, the four-column support forces

```math
R(u+e)R(u)R(v+e)R(v)=1.
```

Indeed the corresponding input product is constant, and repeated
slopes cancel. Thus every appended bit one contributes the same
ratio increment. A block with slope sum zero has an even number
of such bits. Its output parity ratio is that of its projection.
Recurse on coexisting earlier projections to reach all constants.
This excludes even arbitrary output tables changing such a parity
when $`d\ge5`$ and lower tables are preserved. Independent sampling
of finitely many profile types with probabilities bounded below
produces simultaneous representatives except with exponentially
small probability by a union bound. Mutually exclusive types or
absent counterparts evade this argument. It does not preclude all
possible couplings.

## The analytic alternative

Let $`P=\bigotimes_i p_i`$ on finite blocks having $`d\ge2`$ color
groups each, $`N=2^d`$. A binary face selects two distinct values
per group. Allocate $`s_{if}\ge0`$ **per cell** to face $f$ of
block $i$, respecting each cell's total mass, including where
faces overlap. Ignore zero allocations. Let $`D_{if}`$ denote the
absolute alternating sum of natural log probabilities on that face.
Each factor of a component $Q$ omits some whole color across all
tested blocks. In particular every factor on at most $`d-1`$ sites
qualifies without degree, geometry or strength constraints.

Start with positive factors and set

```math
A(z)=\sum_{P(x)\gt0}P(x)\exp\left(z\log(Q(x)/P(x))\right).
```

This entire function is bounded in modulus by one on the strip
$`0\le\Re z\le1`$ by the weighted arithmetic-geometric mean
inequality term by term and normalization. At the right edge it
may sum over only part of the proposal support.

At the left edge independently select a face per block with
probability $`Ns_{if}`$, or a frozen value with the residual mass
of that value. Conditional on selections, use independent fair
bits across every active block and color. This realizes $P$.
Keep the original $`\log p_i`$ in the phase. Replacing it by the
conditional sampling density would destroy the contrast.

Assign each proposal phase to an omitted color. After $k$ squarings
the integrand contains alternating conjugates over a $k$-cube of
the target phase and the still unremoved factors. For the next color,
average first in its string, leaving out all copies of its assigned
factor, which form a single unit scalar independent of that string.
Cauchy–Schwarz on the other strings bounds the squared modulus by
the mean squared inner modulus. Expanding doubles just that string
and adds conjugation in its second copy. This proves the invariant
through $d$ steps, bounding the conditional modulus to power $N$
by a product of block box averages.

At frequency $t$ each such average is
$`1-(1-\cos(tD_{if}))/N`$. Any equal bit pair cancels the
alternating exponent. All pairs differ with probability $`1/N`$
and then the two orientations are equiprobable. Taking the root
costs another factor $N$ by the concave tangent at one. Averaging
the bound over face choices releases **one** factor $N$. This
gives, with $`w_{if}=s_{if}/N`$,

```math
|A(it)|\le\prod_i\left[1-\sum_f w_{if}(1-\cos(tD_{if}))\right]\le\exp\left(-\sum_{if}w_{if}(1-\cos(tD_{if}))\right).
```

If blocks share selectors, the release need not factor. The argument
requires a product target or a separately justified product reduction.

## Strip and error conversion

Drop zero contrasts. For each remaining contrast $D$ and weight $w$
add to the analytic multiplier exponent $H$ the term

```math
w\left(1-z-\frac{\sinh((1-z)D)}{\sinh D}\right).
```

At $`z=x+it`$ its real part is
$`w(1-x-\sinh((1-x)D)\cos(tD)/\sinh D)`$, bounded above by
$`2w`$ throughout. Hence $`A\exp H`$ is bounded with modulus at
most one on both boundaries, even at resonances or zeros. Hadamard
three lines gives the same bound at the midpoint. The double-angle
identity yields

```math
\mathcal A(P,Q)\le e^{-K},\qquad K=\sum_{if}\frac{s_{if}}{2N}\left(1-\frac1{\cosh(D_{if}/2)}\right).
```

Replace each zero-containing factor by its sum with a positive
constant and renormalize before taking the limit. A positive original
partition function is needed. Finite-simplex continuity also handles
closure. No logarithms at missing cells are required. If fixing an
exterior, apply this argument only where the component has positive
exterior mass. At a null exterior its joint affinity contribution
is zero and there is no posterior conditional to normalize.

For a single paid label among $M$ components with weights $`v_j`$
and laws $`Q_j`$, put $`R=\sum_j v_jQ_j`$. Each label may certify
its own grouping and score $`K_j`$. Pointwise minimum, subadditivity
and Cauchy–Schwarz give

```math
1-\mathrm{TV}(P,R)\le\mathcal A(P,R)\le\sum_j\sqrt{v_j}e^{-K_j}\le\left(\sum_j e^{-2K_j}\right)^{1/2}.
```

Hölder with powers $`3/2,3`$ applied to
$`(\sqrt{PR})^{2/3}(P^2/R)^{1/3}`$ gives the inverse squared
affinity lower bound on reverse second moment, infinite if support
is missing. Thus a common score $K$ implies
$`M\ge(1-\epsilon)^2e^{2K}`$ at global TV error at most $`\epsilon`$,
or $`M\ge e^{2K}/C`$ at reverse moment at most $C$.
These costs concern visible factors with no extra hidden labels.

For DEPEND at floors $`s/2`$ and contrasts $`g/2`$ this verifies
exactly $`C_*=1`$ and
$`c_*=s(1-1/\cosh(g/4))/(4N)`$. Restriction to positive sections
preserves bounded arity. High arity requires a compatible coloring
for the whole product test. The repeated positive table dichotomy
uses a fixed grouping. The anchored full mixed difference vanishes
on all faces exactly when the log table is a sum of functions of
proper subsets by inclusion–exclusion.
The clarification in `aa92d4144` is sound. For larger fixed blocks
an anchored term of order at least $d$ is an alternating sum of
$d$-site differences at fixed exteriors. If any such difference is
nonzero, put the remaining sites at those same exterior values in
both alternatives of their assigned colors. This realizes the
witness with the original cell probabilities. Otherwise all the
higher terms vanish. Point masses give an exponential count upper
bound for a fixed block alphabet. Recoloring can remove a
witness. For instance a positive nonproduct pair times an independent
third coordinate has a witness separating the first coordinate from
the other two, but is already a product across the pair versus the
third. Reopen for variable groupings lacking uniform scores or for
latent variables. [Montúfar, Theorem 16](https://arxiv.org/pdf/1008.0204)
concerns a universal representation upper bound. Priority is separate.

## Verification

[Lean](i20-check-order.lean) proves `OrderReview.strip` from the
entire-function, unit strip and left-edge hypotheses, including
the multiplier, its boundedness, interpolation and the exact
midpoint. Lean 4.19.0, Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`. Only `propext`,
`Classical.choice` and `Quot.sound` occur. The probabilistic steps
are handwritten. Parent Lean checks and all 500 parent strip evaluations passed on replay. [Python](i20-check-order.py) checks 388,700
exact tables, the toggle probabilities and coexisting prefix
obstructions in orders five through seven. Its 350 complex probes
and five null sections use NumPy 2.3.4 and test overlapping faces,
unequal floors, dense high-arity factors and zeros numerically.

```sh
python3.13 -B metrics/information-dec20/i20-check-order.py
file="$PWD/metrics/information-dec20/i20-check-order.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
