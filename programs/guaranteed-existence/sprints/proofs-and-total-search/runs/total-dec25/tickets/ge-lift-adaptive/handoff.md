# Adaptive word scores for two parity tilts

LIFT · [lift obligation](../../../../../../OBLIGATIONS.md) · candidate, 26 December 2026 UTC

**Decision.** The unrestricted comparison remains open. The two orders separate on a large class of deficit patterns and even on one symmetry orbit. I constructed a single nonuniform law in the original TV ball that prices all scores strictly below the uniform control at leading order. It does **not** reach the fixed value. Any law reaching that value must meet a simultaneous packing condition. Several ways to arrange those packings fail.

## What transfers

Use two blocks of $n$ signs, half tilts, whole-law TV at most $`1/100`$, and $`b_n=2^{-n}\binom n{\lfloor n/2\rfloor}`$. A list of size $K$ is chosen in advance with arbitrary nonnegative weights summing to one. Every component may use any fields and interactions on all the visible signs including across blocks. Limits are allowed. Every signed word score vanishes at zero, is subadditive in its own mass and enters a sum $F$. The unit upper price must hold on **every** weighted label, even when the direction is chosen after seeing $Q$. See [the full model, source pins and controls](comparison.md).

For every such approximant $Q$,

```math
 \frac7{150 b_n^2}
 \le S_n=\sup_F\inf_{Q'\in\mathcal B}F(Q')
 \le A_n=\inf_{Q'\in\mathcal B}\sup_F F(Q')
 \le V(Q)=\sup_F F(Q)
 \le K .
```

The fixed price is $`S_n=7/(150 b_n^2)+O(\sqrt n)`$. The one-sided source expansion still charges up to $27K$ for a value of $27F(Q)$, so the factor $27$ cancels. The lower margin at the original heavy cap is $`1/8-2/100=21/200`$. The charge is one per weighted label, regardless of its weight. No regularity of the score between the target and the approximant is needed. The step lost on changing the order is the choice of a different bad law for each score via averaging random deletions.

The [common law (19)–(27)](common.md) yields the unrestricted interval

```math
 \frac7{150}
 \le\liminf_n b_n^2 A_n
 \le\limsup_n b_n^2 A_n
 \le\frac{0.222}{4\sqrt{1+2(0.1884)}}
 \lt 0.047300\lt\frac{21}{442}.
```

It correlates the central count directions with a fixed first-block count and varies the hit height by a quadratic exponential. Splitting heights and charging pairs of cells pays for the remaining mass. The error above the displayed leading upper term in units of $A_n$ is $`O(\sqrt n\log n)`$. This bounds the certificate. It gives no upper construction of that many actual labels.

There is a direct test of why this particular law still falls short. All its heavy atoms are at most $h$. By (22)–(23), $`2Q(C)-1`$ tends to $`H\rho`$, with $`\rho=0.9999(0.222)/\sqrt{1+2(0.1884+0.0184)}`$. Applying (2) at $h$ gives $`\liminf b_n^2 V(Q)\ge\rho/4\gt0.046675\gt7/150`$. Even this small amount of unused TV matters at leading order.

## Prediction and adverse tests

I authored the previous fixed theorem and proposed testing the order of optimization. I already knew the ordering and receiving comparisons. I recorded the prediction at 08:10:19 UTC on starting revision `a9f569f7f83eeba01539fb01ba79940da86c8333`. I expected no leading gap, via a deliberately placed hole and pair payments. I chose uniform dilution with a new cap, then deletion on a fixed sign prefix, as adverse tests. Both proposed witnesses fail. The general prediction is undecided.

* **Flatness control.** Requiring uniformity only in the heavy cell raises the leading term in both orders to $`21/442`$ in units of $`1/b_n^2`$. Concentrating deletion while keeping TV and cell masses identical defeats the cap calculation. The receiver supplied this comparison.
* **Reproducible structured hole.** Delete the heavy words with six prescribed initial signs, exhaust the remaining TV allowance anywhere in the heavy cell and add $`1/100`$ uniformly to the second cell. The deleted prefix costs $`H/64\lt1/100`$. [Projection (4)–(6)](projection.md) bounds its adaptive coefficient below by $`(7/150)\sqrt{64/63}`$ in the limit. The mask price is strictly smaller than the original price already at $`n=65`$.
* **Strict gap on one and the same restricted domain.** For the normalized shortfall $`L(D)`$ in [equation (7)](dispersion.md) at most $`(4+2n+\binom{2n}{2})\log(m+1)`$, the two leading coefficients are $`7/150`$ fixed and $`21/442`$ adaptive. Uniformly permuting any heavy profile meets the restriction with probability tending to one. Even restricting to the sign translations of one good deletion and promotion example keeps the fixed leading term while giving adaptive value $`\Omega(m/n^3)`$ on that orbit. These strict gaps do not lower-bound the infimum over the full ball.

## The first simultaneous requirement

[Equation (13)](partitions.md) gives an exact description of $V(Q)$ by fractional lists. Every positive word must realize a convex combination of partitions of its prescribed mass using the same list of weighted labels with the same multiplicities across words. Leakage on zero words is taken to zero. Even the first moment and individual height bounds alone fail to certify a split of $`1/2`$ into parts of height $`3/10`$ with multiplicity $`5/3`$.

At the fixed leading value [equations (15)–(17)](rigidity.md) force a common family of nearly sharp quadratic thresholds on the heavy cell $C$. Each has about $`B_n^2`$ words and lies where the word mass is at least $`(1-o(1))h`$. Their fractional coverage must have mean tending to $`14/75`$, vanishing mean excess over one, and at least fraction $`4/225-o(1)`$ of words untouched. Averaging separate laws does not meet this requirement.

For shifted near-central count products, even allowing the stated small perturbations, these conditions fail in the following cases.

1. [Independent shifts (18)](intersections.md) fail with high probability for a subexponential collection, even with selection and reweighting after inspection.
2. [A bounded number of count groups (28)](counts.md) cannot describe either the heavy law or the coverage. Directions and multiplicities may otherwise be arbitrary.
3. [Every angular scale (29)–(33)](correlations.md) requires positive squared-load contribution on words of load at most two from pairs almost parallel or antiparallel in some block. [The collision test (34)](separation.md) excludes a uniformly bounded number of such neighbors per index at any fixed scale. This permits dependent shifts and arbitrary deficit locations.

**Next decision.** Test whether a component with clipped price tending to one and negligible miss mass must have a near-full-height set within $`o(B_n^2)`$ words of a shifted count product. A contrary example would show which geometry escapes these tests. Even under such a classification, growing clusters of close directions remain, and packing alone would still leave the exact partitions and light-cell payments to prove. The verified label bounds remain unchanged.

## Receiving evidence

**Fixed adoption received.** The [receiving verdict](https://github.com/amcnamara/research-complexity/blob/d202cfc79c4486de7a25c06ac74e549f3598f4fb/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/reports/2026-12-26-081053-lift.md) at `d202cfc79c4486de7a25c06ac74e549f3598f4fb` adopted the fixed limitation from `fc7e769ce2aab2a6a17b744871884ecd9065b868` on the exact same two-tilt model. The receiver replayed Python and Lean after reading the proof. This is guidance for reuse. There is no independent CHECK or novelty verdict. **Adaptive receiving decision pending.** See [sources and search limits](sources.md).

## Audit and replay

The intermediate deliveries cover projection at `1409919b0ee1b784f2d44e1a9ae2719dba20f809`, dispersion at `8eebab92c34a806a2e178accfdab5d6bb2b963e5`, fractional partitions and packing at `2232179c970cdadb09c183ceca76090fa954a124`, the common law at `a59f1399a2c7aad57edac2e1f2b6c49065529b3a`, bounded counts at `1b464978b6e8e316e29804f8549c5f0e427e0414` and angular overlap at `879bd20832e4e1196e8ad1ce9f03954332f98b51`.

From the repository root, Python 3.14 and Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and dependencies built in the sibling math checkout were used.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-adaptive
for check in projection.py dispersion.py packing.py common.py counts.py angles.py
do
  python3 -B -W error "$d/$check" || exit 1
done
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
for src in Adaptive.lean Split.lean Aggregate.lean
do
  file="$PWD/$d/$src"
  (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file") || exit 1
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [Projection](projection.py) checks character means through length 150 and small mask incidences. [Dispersion](dispersion.py) checks 14,168 cut counts, 4,257 varying capped profiles, 818 conditional size pairs and 785,920 orbit incidences. [Packing](packing.py) tests split flows through 15, lattice peaks through six, small intersections and the strict moment margin.
* [Common law](common.py) checks the strict margins with rational bounds and 380 exact incidences. The six large count evaluations at lengths 10,000 to 100,001 are floating-point diagnostics with TV near 0.0099904. [Counts](counts.py) checks 870 two-group shifts, 49,310 conditional counts and the variance through length 64. [Angles](angles.py) checks 11,704 parity intersections, 39 projection thresholds, 448 pattern identities and 1,820 span determinants. Its Gaussian comparisons through length 2,048 are numerical only.
* [Adaptive](Adaptive.lean) checks the threshold charge, layer summation, target evaluation and projected price dichotomy. [Split](Split.lean) checks the scalar split (27), small-hit implication and tail estimate. [Aggregate](Aggregate.lean) sums the common-law bound, proves the weak partition-price implication and small-hit sum, and checks the squared-error comparison in (33) given the moment estimates. All eleven declarations print only `propext`, `Classical.choice` and `Quot.sound`.
* These are partial formal checks. The receiving induction, support constructions, compactness and finite duality argument, asymptotics, projections, probabilistic estimates and geometric obstructions remain hand proofs. The finite checks do not establish the limit statements.
