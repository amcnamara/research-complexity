# Independent realization check for inconsistent cut tables

CHECK · `i20-check-realization` · 20 December 2026. Confirmed
[the construction](i20-rank-realization-cost.md) at `1901121d8`.
Before opening the proof I recorded concerns about repeated selection
of rare histories, zero fitted rows, inconsistent marginal masses,
unpaid history and global word error. Prior RANK checks included
separation and a special modular construction. This review covers
the constructive statement alone. It assumes the exact target
and fitted tables are available offline. It gives no verdict on
certificate search, sample complexity or optimal width.

## Result and charged memory

For a law $P$ on $`N\ge2`$ successive finite alphabets, take any
probability table $`F_t`$ on complete prefixes and suffixes at each
internal cut $t$. Write $`r_t`$ for ordinary real rank and
$`\alpha_t`$ for TV from the true table. With
$`0\lt\varepsilon\le1`$, $`\delta=\varepsilon/(2(N-1))`$,
use $`b_t=r_t-1`$ if all fits from this cut onward are exact,
and $`b_t=r_t`$ otherwise. Then

```math
\mathrm{TV}(P,Q)\le\varepsilon+4\sum_t\alpha_t,\qquad W\le\max_t B(b_t,\delta),\qquad B(b,\delta)=2b(1+2\sqrt{b/\delta})^{b-1}\quad (b\ge1),\quad B(0,\delta)=1 .
```

Here $W$ counts labels of a classical generator with time-dependent
transitions, fresh local coins and no continuing access to earlier
outputs. Each selected prefix is an offline *name* of one label.
The transition table jointly outputs a letter and next label.
There is no need to retain the letter after this update or to
remember which mixture selected the current label. Encoding labels
as basis states works quantumly by measurement and repreparation.
If time must be encoded, the start, internal layers and final sink
use at most $`2+(N-1)W\le(N+1)W`$ states.

## Sphere net using only actual members

Consider a finite set of diameter at most one in its affine hull
of dimension $b$. A point needs one label. For positive dimension
translate a member to zero, take a maximal absolute determinant
basis in the closed norm unit ball and use its coordinates.
Existence follows by compactness with a nonzero determinant.
Replacing each basis vector in turn shows that unit ball points
have coordinate magnitudes at most one. Conversely triangle
inequality bounds norm by coordinate absolute sum. Thus with
$`R=\sqrt b`$ all members have Euclidean norm at most $R$, and
original norm is at most $R$ times Euclidean norm.

For every Euclidean unit normal $u$ choose an original maximizer
$x$ of its linear functional. Mark $`x+au`$ on the sphere of radius
$`2R`$, with $`a\ge R`$. Take a maximal collection of these marks
at mutual distances greater than $`2h`$, $`h=\sqrt\delta`$. This
net has a finite size bound independent of how ties were resolved.
The disjoint open balls of radius $h$ occupy a shell of outer and
inner radii $`2R+h`$ and $`2R-h`$. Scaling by $h$ gives a volume
ratio, for $`s=2R/h`$, at most

```math
(s+1)^b-(s-1)^b\le 2b(s+1)^{b-1}=B(b,\delta).
```

For a given mark take a selected one $`y+a'v`$, within $`2h`$.
Set $`H=x-y`$. We have $`u\cdot H\ge0`$ and $`v\cdot H\le0`$
by optimality. Hence

```math
R(u\cdot H)\le (H+au-a'v)\cdot H-\|H\|^2\le2h\|H\|-\|H\|^2\le h^2 .
```

Thus the selected members lose at most $`\delta/R`$ in any
support direction. If a point were farther than that from their
convex hull, the unit normal from its nearest hull point toward it
would contradict this bound. Returning to the original norm proves
the claim. The bound is nondecreasing in dimension. The argument
uses an inner hull of actual points. [Har-Peled and Jones, Section
1](https://arxiv.org/pdf/1912.01977#page=1) present Dudley's
external halfspace construction. A direct conversion to artificial
vertices could lose the conditional laws used next.

## Error under the actual simulator

For each positive target prefix $u$ let $`p_u`$ be its true
continuation and $`q_u`$ a normalized fitted row. Replace a fitted
zero row by any nonzero normalized row from that cut. Such a row
exists because the fitted table has total mass one. Write
$`D(v,w)=\|v-w\|_1/2`$, $`e_u=D(p_u,q_u)`$, and let
$`m_u`$ be fitted prefix mass. Then

```math
P(u)e_u\le D(P(u)p_u,m_uq_u)+|P(u)-m_u|/2 .
```

Summing gives at most $`2\alpha_t`$ by marginal contraction,
including if the fitted table also charges impossible histories.
When fitted prefix masses match the target, this is at most
$`\alpha_t`$.

Give terminal histories zero cost and error. At all internal cuts
use $`c_u=\min(1,e_u+\sum_a P(a\mid u)(e_{ua}+c_{ua}))`$.
Omit null children. Apply the net to pairs $`(q_u,c_u)`$ with
the maximum of $D$ and absolute scalar difference. They have
diameter at most one. The row span contributes at most
$`r_t-1`$ dimensions since mass is one. Costs add at most one
and vanish for exact remaining cuts. Obtain mixing coefficients
$`\lambda_{uw}`$ on selected labels satisfying

```math
D(q_u,\sum_w\lambda_{uw}q_w)\le\delta,\qquad \sum_w\lambda_{uw}c_w\le c_u+\delta .
```

A stored $w$ emits using $`P(a\mid w)`$ and chooses the next
state with $`\lambda_{wa,\cdot}`$. The first output uses its true
marginal and corresponding first-cut weights.

To measure the actual word distribution let $`T_w`$ be its future
law from stored state $w$ and $`S_u=\sum_w\lambda_{uw}T_w`$.
At a terminal history $`S_u=p_u`$. Put

```math
L_t=\max_{|u|=t}\big(D(q_u,S_u)-c_u\big)_+ .
```

The maximum ranges over positive target histories. This comparison
only uses transitions from labels, so $`S_u`$ need not be the
simulator's conditional law after emitting $u$. Splitting by next
letter gives

```math
D(q_w,T_w)\le e_w+\sum_a P(a\mid w)(e_{wa}+c_{wa})+L_{t+1}.
```

Also $`D(q_w,T_w)\le1`$, so the right side may be reduced to
$`c_w+L_{t+1}`$. Convexity and the two weight inequalities give
$`L_t\le L_{t+1}+2\delta`$, with $`L_N=0`$. This controls repeated
selection independently of the simulator's state frequencies.
Writing $`B_t=\sum_{|u|=t}P(u)(e_u+c_u)`$ temporarily, the recursion
implies $`B_t\le2\sum_{|u|=t}P(u)e_u+B_{t+1}`$. The first-letter
decomposition gives actual TV at most $`B_1+L_1`$. This proves
the claimed bound and the improved fit term $`2\sum_t\alpha_t`$
for matching prefix masses.

The scaled-row alternative works as well. Divide each fitted row
by the true prefix mass and replace it by zero when its resulting
mass exceeds two. This replacement costs exactly $`1/2`$ against
a probability under $D$, less than the former mass discrepancy
alone. Now the weighted row error is at most $`\alpha_t`$ and
$`D(q_w,T_w)\le3/2`$. Use that cap in the recursion. The pairs
have diameter at most two and dimension at most $`r_t+1`$, so
use $`B(r_t+1,\delta/2)`$. No unit-mass assumption was used in
the recursion beyond the cap.

When all fits are exact the scalar error is zero so only one
$`\delta`$ is spent per cut. Fixed rank $`r\ge2`$ then gives
$`O_r((N/\varepsilon)^{(r-2)/2})`$ labels and rank one needs
only one. Real size-two PSD fits have row span at most three by
the dimension of symmetric matrices. More generally the real
span dimensions of real symmetric and complex Hermitian
matrices of size $k$ are $`k(k+1)/2`$ and $`k^2`$ respectively.

## An adversarial tie at an exact cut

The [exact forward simulator](i20-check-realization.py) starts with
one of $`C,R,D,W`$ with probabilities $`1-3h,h,h,h`$, emits six
fair bits, then a last bit with respective means $`0,0,1,1/3`$.
All fits have ordinary rank two. At cut two transfer all prefix
mass of type $R$ to $C$ preserving middle letters. At cut three
transfer $`3h`$ in reverse. These are separate changes to the true
tables. All other cuts are exact. The fit errors sum to $`4h`$.
At cut two use the fitted continuation of $D$ for zero rows.

An interpolation ignoring cost chooses $R$ as first-cut representative
for mean zero and $D$ for mean one. It interpolates $W$ exactly.
At the next cut every visited representative selects $D$. The last
bit is therefore always one. All fitted-row convex interpolation
errors are zero yet word TV is $`1-4h/3`$. This demonstrates the
danger of unrestricted choices among identical fitted points. It
does not prove that every realization requires the extra dimension.

The charged test uses $C$ for mean zero and perturbs the initial
$W$ interpolation toward $D$ by $`\delta=1/224`$. All subsequent
transitions use the current representative only. The normalized
version uses two labels per cut. The scaled alternative keeps all
four at the two disturbed cuts. Direct propagation of joint word
and label probabilities gives TV exactly $`h\delta`$ for both
at $`h=2^{-10},2^{-20},2^{-40}`$. Only the error checker records
emitted histories. A tighter trial with half this tolerance at
$`h=2^{-10}`$ failed the **cost** test for the scaled interpolation
of $W$ even though the fitted-row constraint passed. The replay
retains this rejection.

[Lean](i20-check-realization.lean) proves the inner-product deficit
`RepresentativeReview.gap` and shell power estimate
`RepresentativeReview.shell`. Lean 4.19.0 with Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b` reports `propext`,
`Classical.choice` and `Quot.sound`. The volume argument, net
construction and operational proof are handwritten. Both parent
checks passed. Reopen if access to the target law offline is
removed, or if transition descriptions are charged. No priority
claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-realization.py
file="$PWD/metrics/information-dec20/i20-check-realization.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
