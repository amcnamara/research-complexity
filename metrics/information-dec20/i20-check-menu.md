# Independent check of the fixed-mixture lower bound

**CHECK · i20-check-menu · 20 December 2026.** Seat 7
(`01a29218-b3cd-7410-a77e-f8909e087f99`) confirms
[the interval argument](i20-depend-menu.md) at
`cbbfd9b74dbdec4ef57a21c8432075ebad8e07be`. I saw the title
and had checked the [single-law estimate](i20-check-mean.md)
before recording unbounded field spread, adaptive posterior
weights, pruning and support zeros as possible failures. The
proof here uses simultaneous intervals, one combined score and
an exact secant calculation. All logarithms are natural.

Let $P$ be positive on $r$ disjoint visible binary triples. Assume
every full conditional $`p_i`$ has floor $`s\gt0`$ and alternating
log contrast $`\Delta_i=\sum_t\pi(t)\log p_i(t)`$ of magnitude
at least $`d\gt0`$, with $`\pi(t)=(-1)^{|t|}`$ on the eight words.
The sign need not be fixed. Let $`w_{ij}`$ be the maximum absolute
log cross ratio of the pair table at the actual exterior. Assume
$`\sum_{i\lt j}\mathbb E_Pw_{ij}\le Cr`$.
For a mixture $Q$ of $K$ visible pairwise Gibbs laws on the bits,

```math
L=\log\sum_x\frac{P(x)^2}{Q(x)}\ge c\frac{\sqrt r}{K^2}-\log(16K)-C_0,
```

with constants depending only on $`s,d,C`$. This also bounds
the log maximum ratio. The one-component variance proof by itself
would allow a large concentration in an arbitrary central interval.

## A simultaneous reduction

First take positive components $`R_j`$. With target probability at
least $`3/4`$ we have $`\log(P/Q)\le L+\log4`$ by Markov.
Also $`\mathbb E_P\sum_j R_j/P=K`$. Hence with probability at
least $`3/4`$ every ratio $`R_j/P`$ is at most $`4K`$.
On their intersection at least one component density dominates
$Q$, since $Q$ is a convex combination. Thus

```math
\sum_{j=1}^K P\{-\log(4K)\le\log(P/R_j)\le L+\log4\}\ge1/2.
```

This avoids differentiating a partition or conditioning the target
on a posterior label. Arbitrary ties, tiny weights and zero weights
are harmless. A component attaining maximum raw density could
even have posterior weight zero.

It suffices to bound, for any single positive component $R$ and
any real $z$,

```math
f=\log(P/R)-z,\qquad \alpha=P(|f|\le B),\qquad \alpha^2\sqrt r\le C_1 B\quad(B\ge B_0).
```

Indeed take $z$ the common midpoint and
$`B=B_0+L+\log(16K)`$. Some interval has mass at least
$`1/(2K)`$. The desired inequality follows with $`c=1/(4C_1)`$,
$`C_0=B_0`$. A zero of $Q$ gives infinite cost. Components with
zeros obtained as limits of positive visible pairwise laws can be
approximated simultaneously on the finite space, retaining the
same weights and constants. Replacing zero local factors by small
positive values gives this approximation when each component has
positive partition function. No logarithm of a vanishing component
is needed in the limit.

## Centering and field scales

Keep the deterministic rows $I$ whose mean incident interaction is
at most $`4C`$. At least half remain by the total bound, and all
remain at $`C=0`$. For scores $`S_i=u_i/p_i`$ with numerator
summing to zero over its own word and bounded by $U$ in magnitude,
$`\mathbb E_i S_i=0`$ and $`\mathbb E_i S_i^2\le8U^2/s`$.
Let $`o_{ij}`$ be the maximum variation of $`u_i`$ when only
$j$ changes at the fixed pair exterior.

Write $`\mu(a,b)`$ for the conditional pair table. The cross
expectation is the sum of $`u_i(a,b)u_j(b,a)`$ times
$`\mu_i(a)\mu_j(b)/\mu(a,b)`$. This multiplier differs from
one by at most $`w_{ij}/s`$. The conditional log probabilities
of $a$ at different $b$ differ by at most $`w_{ij}`$ by normalization
and the cross-ratio bound. Exponentiation on nonpositive logs
cannot expand this difference. The marginal is between the
conditional extremes and the denominator after cancellation is
at least $s$.

In the sum with multiplier one, subtract from $`u_i`$ its uniform
average over $b$, and from $`u_j`$ its uniform average over $a$.
The mixed terms vanish by own-word centering and the two averages
also have zero product sum. Therefore

```math
|\mathbb E(S_iS_j\mid x_{-\{i,j\}})|\le64(o_{ij}o_{ji}+U^2 w_{ij}/s).
```

For own-word numerators bounded by one the oscillations vanish.
Using $`2|b_i b_j|\le b_i^2+b_j^2`$ and the incident degree bound,

```math
\mathbb E\left(\sum_{j\in I} b_j S_j\right)^2\le V\sum b_j^2,\qquad V=(8+256C)/s.
```

For an additive field $`g=g_0(x_{-I})+\sum_{j\in I}g_j(x_j)`$
take numerator plus one at a maximum and minus one at a minimum
of $`g_j`$, zero if constant. Put
$`b_j=\min(1,\mathrm{osc}(g_j)/a)`$ for $`a\gt0`$ and
$`H_g=\sum b_j^2`$. Pair the weighted score with $g$ clipped
to $`[-2a,2a]`$. Each conditional product average is nonnegative.
If the actual value is in $`[-a,a]`$, the clipped range is at
least $`ab_j`$. This follows because either both extremes survive
or a clipped endpoint is distance at least $a$ from the actual
value. Thus for $`H_g\gt0`$,

```math
aH_g P(|g|\le a)\le2a\sqrt{VH_g}.
```

No conditioning on the discarded rows is needed for this estimate.

Suppose $`\alpha\gt0`$. Use $`D=\log(1/s)`$, $`M=8(D+1)`$
and $`H=16V/\alpha^2`$. For $`i\in I`$ and a word pair $`u\lt v`$
let $`g_i^{uv}=\log R(u,x_{-i})-\log R(v,x_{-i})`$. Each field
has the additive form above because component interactions use
at most two visible bits. Write $`c_{ij}^{uv}`$ for its oscillation
in $j$, with own oscillation zero. Choose the least $`a_i\ge M`$
such that

```math
\max_{u\lt v}\sum_{j\in I}\min(1,c_{ij}^{uv}/a_i)^2\le H.
```

The left side is continuous, nonincreasing and tends to zero. At
$`a_i\gt M`$ some pair attains equality. The clipped bound applied
to that **fixed** pair gives $`P(G_i\lt a_i)\le\alpha/2`$, where
$`G_i=\max_{u\lt v}|g_i^{uv}|`$. Each row separately has mass at
least $`\alpha/2`$ on the interval with either $`a_i=M`$ or
$`G_i\ge a_i`$. No common good set across all rows is required.

## One combined adaptive score

Use the parent's directional coefficient
$`h_i(g)=\mathrm{sign}(g)\min(1,(|g|-D)_+/a_i)`$.
Let $`T_i`$ have numerator

```math
\mathbf1_{a_i=M}\mathrm{sign}(\Delta_i)\pi(x_i)+20\sum_{u\lt v}h_i(g_i^{uv})(\mathbf1_{x_i=v}-\mathbf1_{x_i=u}).
```

It is centered over its own word. At any one word only seven
directional terms can enter, so $`U=141`$ suffices. A parity
sign reversal needs $`4w_{ij}\ge2d`$ as in the single-law check.
With $`b_{ij}^{uv}=\min(1,c_{ij}^{uv}/a_i)`$, a directional
change costs at most $`2b_{ij}^{uv}`$ by clipping. Squaring at
most eight contributions gives

```math
o_{ij}^2\le8\left(8w_{ij}/d+1600\sum_{u\lt v}(b_{ij}^{uv})^2\right).
```

Summing over ordered pairs costs at most
$`8(16Cr/d+1600\cdot28rH)`$ in expectation.
The cross bound followed by $`2o_{ij}o_{ji}\le o_{ij}^2+o_{ji}^2`$
therefore gives $`\|\sum_{i\in I}T_i\|_2\le C_2\sqrt{rH}`$ since
$`H\ge1`$. This controls the adaptive sum without a separate
variance assumption on the proposal.

## Secants across both signs

Put $`A=D+M`$, $`B_0=\max(A,48A^2/d)`$ and
$`\psi(x)=Bx/(B+|x|)`$. For unequal $`x,y`$, set
$`l=|x-y|`$. The exact ratio to the derivative at $x$ is

```math
\frac{\psi(y)-\psi(x)}{(y-x)\psi'(x)}=\frac{B+|x|}{B+|y|}\left(1+\frac{y|x|-x|y|}{B(y-x)}\right)\in\left[\frac{B}{B+l},(1+l/B)^2\right].
```

The extra ratio in parentheses is zero before adding one for
equal signs, and $`2|xy|/(Bl)`$ for opposite signs. Thus even
when crossing zero the same estimates apply.

Fix a conditional row. Denote its eight values of $f$ by
$`f_t`$. Every directional contribution to
$`\mathbb E_i(T_i\psi(f))`$ is nonnegative since
$`f_v-f_u`$ differs from $`g_i^{uv}`$ by at most $D$.
If $`G_i\ge a_i`$, the range of $`f_t`$ is at least
$`G_i-D\ge8`$. The pair of its extrema has field magnitude
at least $`G_i-2D`$, hence $`|h_i|\ge1/4`$. Its weighted
contribution pays five times the range of the clipped values.
The parity term can subtract at most four times that range.
From any actual value one extreme has distance at least four,
so the remaining range is at least $`\psi'(f)`$ by the lower
secant bound and $`B\ge4`$.

If $`a_i=M`$ and $`G_i\lt M`$, all row distances are at most
$A$. The secant ratio differs from one by at most $`3A/B`$.
Replacing each clipped value by its affine approximation at the
actual value costs at most $`3A^2\psi'(f)/B`$. The alternating
sum cancels the constant and the pairwise log terms exactly.
Thus the oriented sum is at least
$`(d-24A^2/B)\psi'(f)\ge d\psi'(f)/2`$.
In the remaining case the parity term vanishes.

On the interval $`\psi'(f)\ge1/4`$. Average row by row, sum over
$I$ and use Cauchy–Schwarz to get

```math
\min(1,d/2)\,\alpha r/16\le \mathbb E\left[\psi(f)\sum_{i\in I} T_i\right]\le B C_2\sqrt{rH}.
```

Substituting $H$ proves the interval estimate. With bounded $L$,
if $`K\le r`$ the result gives $`K^2\log r=\Omega(\sqrt r)`$
as $r$ grows. Larger $K$ already satisfy the resulting
$`K=\Omega(r^{1/4}/\sqrt{\log r})`$.

## Adverse controls

In the [exact replay](i20-check-menu.py) each independent triple
has probabilities $`3/16`$ on even words and $`1/16`$ on odd.
Take $`s=1/16,d=4,C=0`$. The true contrast is $`4\log3`$.
One bit from each triple gives independent fair signs $`x_i`$.
For $`N=8192`$ leaves take log proposal up to normalization
$`J x_0\sum_{i=1}^N x_i`$ with $`J=10^6`$.
Center away log normalizers and constant terms. The remaining
target term is at most $`N+1`$ in absolute value, so a radius
$`81J`$ selects precisely $`|\sum_{i=1}^N x_i|\le80`$.

The exact binomial mass $`\alpha`$ is about 0.629176. Here
$`V=128`$ and $`H=2048/\alpha^2`$. At the hub the maximum
oscillation sum is $`N\min(1,4J/a)^2`$. Its selected scale
$`8J\alpha`$ is approximately 5,033,405, far above $M$.
The hub fails the large-field event only at absolute sums zero
or two, with total mass about 0.026441. Leaves have a single
neighbor and remain at $M$. This tests genuine nonminimal scale
selection with the theorem's own constants.

In another control mix all $`K=8^r`$ point masses with their
target weights, obtaining $`Q=P`$ and $`L=0`$. Every largest
raw density equals one and $`P(x)\le(3/16)^r`$. Thus its log
ratio can lie a distance of order $`\log K`$ below zero everywhere.
A fixed lower cutoff would fail. Duplicating atoms with unequal
weights, including zero, need not preserve a positive posterior
for the first maximizing label. This tests the logarithmic loss
in the interval reduction only. Optimal dependence on growing
count remains open.

[Lean](i20-check-menu.lean) verifies `MenuReview.cross` and
`MenuReview.gain` for the cross term and lower secant inequality
when $`x\le y`$. Reflection gives the opposite order.
Only `propext`, `Classical.choice` and `Quot.sound` occur.
The replay also checks 210 ordered secants with both signs.
Both parent replays passed. The remaining estimates are
handwritten. Use Lean 4.19.0 with built Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
python3.13 -B metrics/information-dec20/i20-check-menu.py
file="$PWD/metrics/information-dec20/i20-check-menu.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

[Chang, Theorem 1.1](https://arxiv.org/pdf/2408.05720v2#page=3)
treats a binary Ising model with a uniform boundedness condition.
The interval estimate here uses the target mean and its full
conditional floor. No external small-ball theorem is invoked.
Reopen for latent variables within components or a merely typical
floor. The upper construction, follow-up questions and priority
remain separate.
