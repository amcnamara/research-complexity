# What a third interaction transfers to one common pair

**Decision for the boundary obligation.** Keep the mixed configurations and change the score coordinates. Two designated products per bit admit one exact signed matching comparison. A third permits a direct exposed copy of the full correlation polytope. Any common pair for the mixed hull passes to a common pair on that copy. The reviewed depth bound assumes a signed affine and maximum network for the added support. The codimension bound needs no network premise.

## Review and a proof correction

The [opening review](../check-boundary/review.md) at `bf4e11d21a9b9b78b14fe65f55f219932a77f82f` confirmed the two opening assertions in [the experiment](../../../../EXPERIMENT.md) at `846a23e13ff2e9d4613fbddf7dd23eb4a43551f0`. It also found two exposures giving the same five stable sets with 96 and 8975 tight configurations. Multiplicity belongs to an exposure.

The [depth review](../check-depth/review.md) at `8cc0adacd0a635709d6830de6c9320275e05a665` confirmed the exact statement in [projected.md](projected.md) at `d89cc794046f4455e8069670c14ac220c6a9e71b`. Use the following **correction** to the path argument in both that pin and [directions.md](directions.md). The pinned files remain unchanged.

I claimed that every path through a maximum loses its first maximum. As CHECK observed, in $`\max(\max(0,u_1),u_2)`$ the wire from $`u_2`$ skips the inner gate. Instead give every node $z$ its old height $`h(z)`$ counting the maximum number of maxima ending there. Keep collapsed first maxima as affine identities. After restriction every path to $z$ uses at most $`\max(0,h(z)-1)`$ maxima. This holds at sources and propagates through affine nodes. A retained maximum has old height at least two. Each predecessor has old height at most $`h(z)-1`$, hence new height at most $`h(z)-2`$ by induction. Counting the retained gate proves the bound. This is the [reviewer's repair](../check-depth/review.md#repair-for-paths-that-skip-gates), including [the Lean height lemma](../check-depth/Heights.lean). The finite inequality and constants are unchanged.

## Scope of the transfer

1. [Matching and cubic stable sets](boundary.md). Fix any disjoint triples of port rows, $`4\mid m`$ with $`m\ge4`$, and $`9m/2`$ rows. Every unmatched row must exit and indices can repeat. The opening construction handles signed weights. One canonical matching per configuration works across **all** scores, including a negative second difference and simultaneous ties. Its support deficit plus local nonnegative deficits is exactly the original deficit. The labeled graph has $`20m`$ vertices and $`O(m^2)`$ edges. In the three-port exposure the fiber of a stable set $S$ has $`2^{|E(G[V\setminus S])|}`$ completions. Both directions, unused exits, padding, thresholds and output lengths are in the proof.
2. [Paired rows](paths.md). For $`n\ge4`$ take $`r=n(n-3)`$ active third products and $`m=4\lceil r/4\rceil`$ labels. A single normal with coefficients in $`[-3,2]`$ exposes an affine copy of $`C_n`$ with a coordinate selector. Some third products are paid only in the readout. Dense mixed coordinates cost $`\Theta(n^4)`$ entries, while the sparse direction and maps take $`O(m\log(2m))`$ bits. Connectivity forces this port count for disjoint connected groups of copies with separate links. Coordinate selectors and affine sections sending vertices to generators require quadratically many labels.
3. [Arbitrary fibers](count.md). Any fixed affine image of a mixed face onto $`C_n`$ with polynomially many labels needs $`r\ge n-O(\log^2(2n))`$. Fixing the active bits leaves families with polynomial positive-slack rectangle covers. A shattered coordinate set would force many rectangles by unique disjointness. The gap between this lower bound and the quadratic construction remains open.
4. [Common pair](paths.md#output-and-restriction-of-a-common-pair). Given $`P+Q=R`$, expose all three in the same direction $u$ and apply the same linear selector $`\pi`$. The resulting identity is $`C_n+\pi F_Q(u)=\pi F_R(u)`$. One equation per lift suffices with inequalities unchanged. For uniform rational descriptions the support height and printed equation take polynomial bit cost. An unpriced height only gives an existential real lift.

## Two consequences with different hypotheses

**Exact negative support and unrestricted positive lift.** In the projected identity write $`Q',R'`$ for the two new terms. Suppose one real network computes $`h_{Q'}`$ on all directions with signed affine gates, biases, finite maxima and reuse. Count depth $d$ from inputs and constants, and let $`B\ge1`$ bound the sum of $`\binom{s}{2}`$ over physical maxima with $s$ input slots. For every lift of $`R'`$ with $b$ inequalities, even with real coefficients, unbounded auxiliary variables and free equations,

```math
\ell=\lceil\log_2(2nB+1)\rceil,\qquad
n-d\ell\ge1\quad\Longrightarrow\quad b\ge(3/2)^{n-d\ell}.
```

The [proof](projected.md) with the correction above also applies starting with budgets on the original mixed pair by differentiation and restriction. Polynomial $`b,B`$ require $`d=\Omega(n/\log n)`$ in correlation bits, or $`\Omega(\sqrt m/\log m)`$ for the displayed mixed scale. The supervisor supplied the weighted binary register, quadratic grid avoidance, projected tie argument and improved depth scale, extending [the FACE directional restriction](directions.md) at `be060ebd61fe5310eb9156d82b0eb2715928a859`. The [supervisor's finite-box argument](../../reports/2026-12-29-192116-depth.md) at `720ed8d2bb853df6ec8e6e18545bbf2205740073` has a different radius, loss and error guarantee.

[Further deductions](consequences.md) allow the positive side to have a small cover of positive support slacks, which includes a fixed perfect matching projection. For a replacement positive side coming from a polynomial-label mixed face with $r$ thirds, and polynomial physical budgets $`B_i`$ by level, the price is

```math
r+\sum_i\lceil\log_2(2n B_i+1)\rceil\ge n-O(\log^2(2n)).
```

This excludes keeping the [two-port matching and cube comparison](../signed-control/result.md) at `ae677341eb9e092af2cb086af7c35bee166b5ec8` across the full clique transfer. The logarithmic spare-bit obstruction in the same note concerns deletion and visible comparison avoidance only.

**Arbitrary negative polytope.** The [codimension argument](rank.md) works independently. Use cut coordinates with $`N=n+1`$. If $`\mathrm{codim}(Q')\ge2048Nt\lceil\log_2(8t)\rceil`$ for $`2\le t\le N`$, then $`\mathrm{xc}(R')\ge(3/2)^{t-1}`$. Signed disjoint blocks supply a cut face transverse to the variation of $`Q'`$. Polynomial positive size therefore forces codimension $`O(N\log N\log\log N)`$, also forcing a correspondingly large actual auxiliary face for a generic exposure of each mixed copy. The hub example limits this injectivity proof within a logarithmic factor. Dimensions do not add across these faces.

## First unsupported implication and a test for redesign

[CANCEL](../deep-summand/depth.md) at `bb5e533ce46c6439ec5c783fd82d2e5d04d83891` refutes a general conversion from small lifts to shallow support by the cyclic polygon, including convex additions, finite error and a matching control. [The additional face test](survival.md) at `175b98aac0e0136faccf006a10fb3f48b27d72e6` uses this same polygon on many possible completions at once. Fix the retained bits in advance with at least three remaining and $`k=O(\log n)`$ discarded. One full-dimensional indecomposable pyramid of polynomial lift size preserves the depth obstruction on both supplied terms after **every** sequence of faces and projections ending in that selector with full target image. Even adaptive scores are allowed. A polynomial menu of selectors costs the sum of their additions. Removing the common addition remains legal.

Give MODEL and FACE the sparse normal, selector and inverse. For BRIDGE, CROSS and RED the next discriminating test is to choose the retained set after seeing the entire lift, beyond a prescribed polynomial menu, or find a bound on both costs that survives removal of common terms. The dimension, visible edge count and depth of one supplied term alone cannot certify that every pair is expensive. No unrestricted cancellation lower bound or manifold claim follows here.

## Sources and verification

The [baseline comparisons](boundary.md) use Edmonds, Theorem P, and the cubic comparison of Alimonti and Kann, Section 3. [Shao and Živný, Theorem 1.2](https://arxiv.org/pdf/2301.11761v4#page=3) treats edge-linear general factors. [Conflict pairs](https://www.sciencedirect.com/science/article/pii/S0305054812002481) forbid joint choices. Our paid products and repeatable exits require an explicit score map. [Fiorini et al., Lemma 8](https://arxiv.org/pdf/1111.0837v5#page=11) give the quadratic stable-set transfer. [Aboulker et al., Observation 5](https://arxiv.org/pdf/1806.00541v2#page=3) supplies the minor principle behind equality copies. The paired-row implementation and the budget for arbitrary fibers require additional arguments.

[The counting proof](count.md) gives the exact uses of Yannakakis, Kaibel–Weltge and Sauer, with Braun et al. only for the shifted test. [Safran, Theorem 1.1](https://arxiv.org/pdf/2601.01417#page=5) restricts networks for the numerical maximum. [Hertrich and Loho, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) goes from networks to virtual size. Neither comparison supplies shallow support on the negative side of an arbitrary pair.

I searched the program and historical graph and the mixed semantic index for matching, graph correlation, rectangle covers, exposed directions, support networks and cyclic lifts. Offline title and citation searches sampled preprints and publication identifiers in arXiv snapshot 316 with updates through 2026-12-29, S2AG CS v2 dated 2026-11-10 and Crossref to arXiv links through 2026-07. The CS slice filters citing years before 2020 and abstracts before 2018. Some program hits were lexical only. For example, the Aboulker and Kwan–Sauermann journal identifiers did not resolve fully offline. I checked primary texts for the claimed comparisons. The sparse capacity polytope lead `10.1016/j.fss.2026.110178` remained metadata only. No priority inference follows from these searches.

The two linked verdicts above cover their stated claims only. The remaining arguments are author evidence. From the repository root run

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer
for file in controls paths shifts rank projected survival
do
  python3 -B "$d/$file.py" || exit 1
done
node graph/github_math.cjs "$d"/*.md
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Ports Buckets Shifts Projected
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file.lean" || exit 1
  done
)
```

All six Python checks passed. Each note gives the tested ranges. Lean 4.19 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` checked [the local choices](Ports.lean), [rectangle and shattering counts](Buckets.lean), [shift separation](Shifts.lean) and [grid and tie lemmas](Projected.lean). Printed axioms are subsets of `propext`, `Classical.choice` and `Quot.sound`. Graph assembly, the full network induction, the arbitrary-subspace rank lemma and the simultaneous pyramid construction remain human arguments.
