# Boundary tests and the cost of keeping every sign

[Main argument](flags.md) at `0472b75f210815668f2ea2896af33010f7d6fefd` · ESCAPE · author checks. The lift cost is polynomial but this particular lift cannot reach counting order.

## Where the polynomial escape spends too much

The [GLUE list review](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-lists/review.md) at `f93e0499e457245ce8f06b39f814b6ff76da0dd2` already forces

```math
 a\ge(2-o(1))r^2\log_2 r
```

whenever $`f(Q)`$ is polynomial for a family of bodies. Use its proof up to the local table at a common vertex. Containment of two chosen winner lists yields the actual subset test of dimension $`\lceil(\log_2 r)^2\rceil`$ on contacts with one common optimizer. Each allowed rectangle there avoids single hits. Fractional covering would cost at least $`(3/2)^{\lceil(\log_2 r)^2\rceil}`$, impossible. Hence the same antichain of exposed faces survives. A lift with $a$ inequalities has at most $`2^a`$ faces by their tight sets, including for unbounded lifts. This argument buys the charge on $a$ alone, without assuming a joint factorization.

In contrast the step refining **every** integer sign in [Section 3](flags.md#3-a-polynomial-lift-refining-all-the-required-signs) forces $`a=\Omega(d^{7/2})`$ at our choice $`H_0=d!2^{k(d-1)}`$. This is the [KERNEL grid (19)](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-radial/interior.md) at `4d5337e367b7fb239e65104ca59a4f822ad7f332` with a larger radix. To see the dependence on $`H_0`$ directly, reserve two labels and use the remaining pairs for a reference edge $e$, $m$ data edges $`i_a`$ and $m$ scale edges $`j_t`$, all distinct, with $`m=\lfloor(\binom{k-2}2-1)/2\rfloor`$. Start at the uniform pair mean. Choose $`B=\lfloor(H_0-2)/(2m)\rfloor+1`$. For integers $`0\le x_a\lt B^m`$ give data and scale edges increments $`\delta(x_a+1/2)`$ and $`\delta B^t`$ respectively, $`0\le t\lt m`$. For each increment on $ij$ put the same increment on the reserved pair $uv$ and its negative on $iu,jv$. These are legal simultaneous displacements at sufficiently small $`\delta\gt0`$. One can make the corresponding signed changes on four masks with those pairs and a common set of $`r-2`$ other labels, starting from a full-support law. The changes preserve singles. For digits $`0\le b_t\lt B`$,

```math
 (w_{i_a}-w_e)-\sum_{t=0}^{m-1}b_t(w_{j_t}-w_e)
   =\delta\left(x_a+1/2-\sum_{t=0}^{m-1} b_t B^t\right).
```

The coefficient norm is at most $`2+2m(B-1)\le H_0`$. Two distinct arrays force opposite strict signs somewhere, so they have disjoint sets of winners. At least $`B^{m^2}`$ vertices are needed and $`a\ge m^2\log_2 B`$. Here $`\log B=\Theta(kd)`$. Even fixing all comparisons of equal-size mode $00$ words has a [cubic cost in the label count](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-kernel-radial/radial.md#a-face-lower-bound-at-every-positive-shift) by the same idea at `0a56ead5c12c0c94102c3ef8e96f16f0c804d887`.

A cheaper method could leave those comparisons undecided. Nothing here forces a general contact cover to refine that grid. This uses incompatible strict signs on actual laws, not a tally of edges whose readings happen to cross. Compare the [repaired packing proof](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-packing/review.md) at `d2ebb50c4434d304e2074122e5db34abe5d01682` and the [segment adverse example](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover/crossings.md) at `3ae98d758565fba1489e83664dc953f1c32389bd`.

## What the previous promises miss

The [layer result](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-layers.md) at `73eda8e451684e494278509b412b321342d633b1` already includes **entire** segments from low moment rank to uniform. On its promise the full dictionary pays the contacts as well. At any positive uniform mass all nonzero loss columns are positive throughout that open part, so support alone gives little information. The [deletion result](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-peel.md) at `af28ad3b023e1458a2a48d836fe4fc93dbe14f5e` gives another exact dictionary at arbitrary weights. The new argument covers both domains simultaneously at the weaker contact price.

For a test beyond both, split $`2r`$ labels into pairs and average uniformly over the $`N=2^r`$ transversals (one choice per pair), with mean $`\mu`$. Use a fresh label $h$ instead of the first pair and retain one choice per other pair to get any of $`2^{r-1}`$ tips $`A_y`$. Give the tip mass $u$ and the transversal law mass $`1-u`$.

* For $`0\le u\lt1`$ the moment rank is at least $`r+1`$ by a transversal and the independent differences of single flips. A uniform background of positive mass is impossible because unused labels have zero frequency. Even outside logarithmically many exceptions in the stronger layer promise, two unused labels force common disagreement zero, so a positive background would be supported entirely inside the exceptions. Eventually there are fewer exceptions than the mask size.
* For any transversal passing a one-label presence or absence test, two other pairs can be flipped while preserving the test. The subfamily of transversals fails deletion. The same failure holds for the price even if another representing law is proposed. The removal quantities are fixed by the moment fields and any removable amounts would have to work also on the exhibited law, whose transversals persist through every finite sequence.
* The mode $01$ word on the first pair has loss exactly $u$. Thus an arbitrarily small positive disjoint event changes a zero, with no triple hits. These laws remain on a proper boundary. For the general body and any fixed tip some common vertex wins at zero and through a positive initial interval by finiteness.

## A direct check of the sharing at ties

The transversal hull $F$ is a face of $X$ by setting outside singleton and within-pair frequencies to zero. Its dimension is $`t=r+\binom r2`$ by the independent constant, bit and pair monomials on the cube of choices. The join of $F$ with each tip is also a face. Allow $h$ and keep the same within-pair zeros. Require that a mask containing $h$ contains each of the tip's other $`r-1`$ labels by equating their pair frequencies with $h$ to its singleton frequency. These are tight valid inequalities. The tip adds one dimension and the new center lies at $`c=1/(N+1)`$ on the segment.

For this restricted test only, use an explicit physical cube with vertices indexed by a predicted tip $p$ and a bit $b$. Give them readings

```math
 \sum_{j\in A_p\setminus\{h\}} w_{hj} + b(p_h-c),
 \qquad T=u|A_y\setminus A_p|+[u-c]_+-b(u-c),
```

where $`p_h`$ is the singleton frequency. The $`r-1`$ choices and the last bit use $`2r`$ inequalities, since their affine parameters are independent. All predictions tie at $`u=0`$, and both bits tie at $`u=c`$. In the three used colors $`0,t,t+1`$ take the shared row

```math
 \left(\frac{[(N+1)u-1]_+}{N},\ [1-(N+1)u]_+,
     \min\left((N+1)u,\frac{(1-u)(N+1)}{N}\right)\right).
```

On the low side use a fixed transversal, $`\mu`$ and the join center for the predicted tip. On the high side use the predicted tip, the center of its join with the facet of $F$ fixing the first choice, and the center of its join with all of $F$. These are actual subchains of the indicated colors. Each formula reconstructs the row on its closed contact set. The two unused corner choices may affect losing entries. On each side of $c$ the displayed estimates of [Section 5](flags.md#5-losing-values-and-the-price-of-equality) are affine inequalities, so the endpoints and $c$ check them for the continuum at this size.

## Replay and source comparison

[Exact fixtures](flags.py) checked 575,631 triangular entries for $`3\le r\le12`$, 82,980 offset trials including 576 failed offsets, 4,584 deletion witnesses and 98,304 entries on the above cube for $`r=3`$. All 20,480 contacts agreed, including 3,468 zeros. The uncorrected payment differed at 43,200 losing entries. The residual inequality and the exact weighted payment passed there too, with $`C=100`$, $`L=2CJ`$ for the tested column count $J$. The test includes $`u=2^{-160}`$. I replayed the supplied sprint controls, `mixture_layers.py` and `mixture_peel.py`. The finite fixtures do not generate the large all-sign lift.

[Lean](Flags.lean) checks extension of a sign through a relative interior point, paired residual signs, coordinate elimination, global sharing given compatible used colors, the fractional mark count and the residual identity and inequalities. All six axiom reports list only `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0 at trust zero. The triangulation, finite sequence choice, lift, combinatorial witnesses and asymptotic assembly are by hand.

```sh
R=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-escape
python3 -B "$R/flags.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$R/Flags.lean")
node graph/github_math.cjs "$R/flags.md" "$R/checks.md"
```

The closest comparison input is [Black et al., v1, Sections 4 and 6–8](https://hexagonmath.org/pdf/2612.00451v1#page=10), especially Lemmas 4.1–4.3 for [the classical rational approximation](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf#page=11) and lexicographic signs. Compare [Frank and Tardos](https://doi.org/10.1007/BF02579200), [Hertrich and Loho, Section 4](https://arxiv.org/pdf/2411.03006#page=12) on virtual formulations, [Kaibel and Weltge, Theorem 1 proof](https://arxiv.org/pdf/1307.3543v6#page=3) on rectangles and [Fawzi and Parrilo, equation (9)](https://arxiv.org/pdf/1404.3240#page=6) on normalized weights. The distinction here is exact sharing at all contacts, with an additive lift cost and a separate price for errors away from contacts.

I compared the program and historical indexes by optimizer regions, nested supports, shared coefficients, barycentric subdivision and simultaneous approximation, including semantic search. The historical index warned of staleness. The academic snapshot had arXiv 316 with updates through 29 December 2026, S2AG CS through 10 November and Crossref links through July. I sampled references and citations for the classical papers and the three arXiv items and their journal identifiers. Coverage was partial, including unresolved DOI 10.1007/BF01457454 and empty reference lists. I inspected the relevant primary statements for approximation, rectangle counting and the gauge and compared the v1 residuals. No complete edition comparison, priority or independent verification of this ticket is claimed.
