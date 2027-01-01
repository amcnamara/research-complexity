# The tilted obstruction and its neighboring strict losers

DUAL · [slack](../../../../../../OBLIGATIONS.md) · Author comparison for the [direct mixtures](../../../../MODEL.md) and the [specified uncentered SWITCH body](../om-switch-local/local.md). Use the [known zero winner and sign calculation](payment.md) at `a6465cc9e4db66a32aa18ebc4c62b15cc588ec23` under the supplied zero-function intermediate premise. Keep $`r=\lfloor n/12\rfloor`$, $k=3r$ and $`d=\binom k2`$.

The [interval count](../om-switch-outer/families.md) at `0194cabe6` and [separate leaf bound](../om-switch-outer/leaves.md) at `56f4c7f207703ed085a98c4bd1f48ee0fdc670a1` use a row near a tilted outside layer. The following two results delimit this obstruction.

1. Every vertex incident in a quantitative neighborhood of any such layer, **including strict losers**, has one joint factorization of width at most $`\mathrm{xc}(H)+d`$ on **all actual rows and words**. All neighborhoods are paid simultaneously. There is no restriction to prices in the neighborhoods.
2. Even in the separate leaf setting, the first two requirements there admit polynomial cost on the tested open exposures if the third, a bound on summed singleton demands, is dropped. The two-mask requirement can be kept for **all** laws satisfying its numerical hypothesis, without restricting support size.

## 1. An open neighborhood

Fix $`64\le t\le r`$, a core $K$ of size $r-t$, and $N=2r+t$ remaining labels with distinct indices $`1,\ldots,N`$. The tilted law keeps $K$ and adds a $t$-subset of the remaining labels with weight proportional to the sum of its indices. Let $w$ be the pair vector, put $u=t/N$ and set $`\epsilon=u^2/1000`$. For $`b=(N+1)/2`$ the outside marginals and pairs are

```math
 \begin{aligned}
 p_i(w)&=u\left(1+\frac{N-t}{t(N-1)}(i/b-1)\right),\\[0pt]
 w_{ij}&=\frac{t(t-1)}{N(N-1)}
       \left(1+\frac{N-t}{t(N-2)}((i+j)/b-2)\right).
 \end{aligned}                                                       \qquad (1)
```

Indeed condition the uniform $t$-layer on one or two labels. The other indices average to the mean of the remaining indices, and the unconditional expected sum is $tb$. This gives $`(1-1/t)u\le p_i(w)\le(1+1/t)u`$ and $`w_{ij}\ge(1-1/t)(1-2/t)u^2`$. A core pair is one and a cross pair is the outside marginal.

Use $`M(y)=2\sum_e y_e/(r(r-1))`$ and $`p_i(y)=\sum_{j\ne i}y_{ij}/(r-1)`$. Consider any dual point with $M=1$ and $`\|y-w\|_\infty\le\epsilon`$. Each marginal changes by at most $`4\epsilon`$. In particular all pairs are at least $`0.92u^2`$ and every outside marginal is at most $1.04u$. For any $`i\in K`$ and $`j\ne i`$,

```math
                  1-p_i\ge-4\epsilon,\qquad
                  p_j-y_{ij}\le5\epsilon .                          \qquad (2)
```

These bounds use only linear forms at the fixed scale. The perturbed point need not have a probability representation.

For mode $01$ let $`F_S=1-\sum_{i\in S}p_i+\sum_{\{i,j\}\subseteq S}y_{ij}`$. All words with $`|S|\ge3`$ have strictly positive reading throughout this neighborhood.

* On $h$ outside labels write $x=hu$. The reading is at least $`1-1.04x+0.46(x^2-u x)\gt1/5`$ by $`u\le1/3`$ and completing the square.
* In the presence of any one core pin $i$ use (2) on the $`h=|S|-1\ge2`$ other labels. The reading is at least $`u^2(-0.004-0.005h+0.46h(h-1))\gt0`$.

In fact these conclusions use only the displayed bounds on each pair, each outside marginal and (2). The resulting region given by homogeneous versions of the bounds will also be useful below.

## 2. One common refit

Keep every vertex $z$ whose normal cone $`N_z`$ contains such a point for **any** choice of $K,t$ and index order. On each such cone all pair forms and all mode $01$ forms of size at least three are nonnegative, by strict positivity at one point and [uniform orientation](payment.md#2-one-orientation-per-word-on-each-normal-cone). In particular all other direct modes are nonnegative there as well. This uses the actual sign property on each entire closed cone, including at its non-exposing points.

Take any optimal lift of $H$ in the inequality count. For each of these nonnegative forms $`a_x^\top y`$ a sufficiently large finite $`\gamma`$ gives

```math
                            z-a_x/\gamma\in H .                     \qquad (3)
```

Indeed every incident facet permits this displacement by its outward normal, and there is strict slack at every other facet. Take one $`\gamma\ge1`$ over the finite words and vertices. Evaluating the support inequality at fixed preimages of (3) gives $`G_x(w')+\gamma(h_H(w')-w'^\top z)`$ by scaling. The same optimal dual multipliers at $w'$ work for every column, with equations free. The zero word supplies the pure deficit.

Add just the $d$ common row factors $`F_{\{i,j\}}(w')`$, the absence probabilities of the two labels. These pay the remaining size-two readings. A size-one reading $`1-p_i`$ is the sum of its incident absences divided by $2r-1$, by counting the other absent labels on each mask. The empty reading is mass, already nonnegative on each retained cone by the pairs. This proves the first result. A full winner can always be adjoined without extra factors by the [regional containment](../../reports/2027-01-01-exposed-list.md). No restriction on deficits or choice of winner on the row simplex has been made.

**Strict and boundary examples.** Take $`t\lt r`$, a core pin $i$ and any mask $A$ avoiding it. Test the signed contrast $`y=(1+\delta)w-\delta w_A`$ for $`0\lt\delta\le\epsilon`$ using only these actual rows. Its distance from $w$ is at most $`\delta`$ and $`1-p_i(y)=-\delta`$. A vertex incident at the contrast cannot win at any actual row if $`\delta=\epsilon`$ for sufficiently large $r$. Indeed by [the first-signal diameter](refit.md#1-geometry-of-the-first-comparison-signals), under its stated additional premise, nonnegative points in that cone normalized to maximum coordinate one differ by at most $`2/d^{2d}`$ per coordinate. At the normalized contrast the homogeneous $`M-p_i`$ is at most $`-\epsilon/(1+\epsilon)`$. The diameter times its polynomial coefficient sum is smaller in magnitude, excluding every actual row. Along a sequence tending to zero at fixed size a vertex occurs infinitely often and wins at $w$ by closure. Its cone has $`M-p_i\le0`$ by orientation and the strict negative readings on the sequence. Thus it wins only on the actual boundary. Both types are paid by (3) and the same $d$ absence slots.

## 3. Dropping just the last leaf requirement

Here fix the particular layer and core in [the separate leaf test](../om-switch-outer/leaves.md#the-class-of-descriptions), $`t=\lfloor\sqrt r\rfloor`$ with $r$ sufficiently large. Take the homogeneous cone $J$ defined by $`M\ge0`$, the pair lower bounds $`y_{ij}\ge0.92u^2 M`$, outside caps $`p_i\le1.04uM`$, (2) homogenized with $M$ and all absent-pair inequalities $`F_{\{i,j\}}\ge0`$. All direct readings are nonnegative there by section 1 and the singleton identity. At mass zero the pair bounds force the origin. The cone costs $`O(k^2)`$ and contains every actual pair vector in the neighborhood. In particular it contains the tested exposures within $1/C$ since $`1/C\le\epsilon`$.

Use intervals $`U\subseteq V\subseteq U\cup D`$. Take every mandatory triple $U$ with $D$ its entire complement. For shorter words take $`U=V`$ with empty $D$. These $`O(k^3)`$ intervals cover all direct label sets. Take $s=1$ everywhere.

For a given interval let $Q$ be the cone of nonnegative pair arrays satisfying [the ordinary weights (5)](../om-switch-outer/trace.md#2-a-certificate-for-one-family-of-words) with just the empty and singleton weight slots, **before** adding admissibility constraints. The corresponding lift has $`O(k^2)`$ inequalities. Take the separate polyhedron

```math
                               R=Q+J .                               \qquad (4)
```

The two preimages and a sum equation prove the same cost order. No membership test on a hidden distribution is required.

* All interval readings are nonnegative on each summand and hence on (4).
* Every actual law with $`T\le sG`$ belongs to $Q$. Directly give a singleton slot the probability of containing that optional label and missing $U$. Demand is met and no pair budget is used. Compared with the probability of missing $U$, the excess total mass is at most $T$, the total weighted optional size on misses with more than one optional label. The probability $G$ of at least three mandatory hits fits in the remaining budget of $`F_U`$. In particular this includes every required two-mask law. Each triple interval admits a law with weight $`1/(r+1)`$ on **any** mask missing the triple and the rest on any mask containing it, since then $T=G=r/(r+1)$.
* At every tested true exposure use its own positive rescaling in $J$. For the original first-prefix admissibility (4) of [the trace note](../om-switch-outer/trace.md#1-what-the-outer-geometry-must-supply), a genuine first step at $w'$ gives $`q_1w'/A_1`$ with maximum-norm error at most $1/C$ from $`v_1`$. For [the terminal version](terminal.md#1-a-sufficient-test-on-binary-terminal-data) take its admissible rescaling of $w'$. Thus these are legitimate witnesses in (4).

The missing third property genuinely fails. Choose a mandatory triple among the outsiders and take two core labels in $D$. At the tilted law the mean number of triple hits is at most $`6t/N\le1/16`$ for sufficiently large $r$. Each of the two core demands is one minus this mean. In contrast $`F_U\le1`$ by the four possible hit counts. The summed demand therefore exceeds $`sF_U`$ strictly. This persists throughout the tested $1/C$ neighborhood and at the rescalings above by the polynomial coefficient bounds. Hence the two-mask property and nonnegative readings alone leave room for inexpensive separate cones at that very example. This is compatible with the lower bound requiring all three properties.

## Verification

[Tilt.lean](Tilt.lean) verifies the two strict gap estimates, the incidence identity, the strict sign at the contrast, the compensating budget and the scalar failure of the demand cap. All six declarations passed with trust zero and only `propext`, `Classical.choice` and `Quot.sound`. [Exact controls](tilt.py) check 1,834 weighted incidence formulas on small layers, 1,144 pairs of large-layer estimates through $`r=10^6`$ and 29,400 two-mask laws at $r=3,4$. The coverage of normal cones, factorization, general law argument and order estimates are hand proofs. The diameter application has the [external qualifications of the refit test](refit.md#5-checks-and-nearest-comparisons). The application of the interval result does not require its external lower bound.

The nearest comparisons are the two linked interval notes and the [first refit](refit.md), which used signals coupled to the new factors. Program and history checks of tilted layers and rare labels included a stale local snapshot. The [trace comparison's source checks](terminal.md#3-verification-and-scope) apply. Priority and independent review are open. The new cones cover the indicated exposures, leaving arbitrary unrelated laws and the [full polynomial question](terminal.md) unresolved.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers
python3 -B "$d/tilt.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Tilt.lean")
node graph/github_math.cjs "$d/tilt.md"
```
