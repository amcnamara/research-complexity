# Common additions, paid corrections and the limits of adaptive triples

Use the model, cut units and notation of [the restriction argument](restriction.md). All choices of face, projection, row family, orders and column points may depend on the supplied presentations. The point for a word must be shared across rows. An actual removal from both terms needs a bound on what is left. Below, the first transfer retains the original positive lift even if its implementation has mixed the terms.

## A paid signed correction before grouping

Let $Q$ be the actual negative body and $K,Y$ other nonempty polytopes in the same space. Suppose a single signed affine and maximum circuit of depth $a$ computes

```math
h_Q+h_Y-h_K                                                       \qquad (1)
```

on all real prices, exactly or with uniformly bounded absolute error. The sign of the correction is unrestricted. Depth counts maxima along a longest path including constants. Let $B\ge1$ bound the sum of $`\binom f2`$ over **physical** maximum gates with $f$ slots, including repetitions. Arbitrary fan-out, skip wires, real coefficients and biases are allowed. If (1) has bounded error, first scale the input to infinity, dividing the output by the same scale. Gatewise passage to the limit removes biases and returns (1) exactly. No finite box suffices for this step.

Suppose $K$ satisfies the simple projected diameter hypothesis of [restriction](restriction.md), with parameters $`\alpha,W`$. We can more generally take $`K=\sum_l K_l`$, with fixed tests $`M_j`$ as there. For each displacement $z$ of $`K_l`$ suppose that for **some** $j$,

```math
\|M_j^{1/2}z\|_2\le W_l,\qquad \sum_l W_l\le W .
```

These are global chord bounds. An assumption confined to faces of the original grouping type would need a new argument after the initial restrictions.

Put $`q=\lceil\log_2(2nB+1)\rceil`$, $`n_0=n-aq`$, $`D_0=\binom{n_0+1}2`$. Assume $`n_0\ge1`$ and $`D-D_0\le\alpha D/2`$. Then the conclusions of [restriction](restriction.md) hold with input size $`n_0`$, trace fraction $`\alpha/2`$, the same $W$ and the **original** positive budget $b$. In particular, for fixed $`\alpha\gt0`$, polynomial $B,J$ and $`a=o(n/\log n)`$, the same asymptotic bounds hold. This includes inserting any summand whose support has that circuit cost. The term $Y$ also permits an arbitrary further subtraction whenever the resulting identity holds.

### Proof

Apply the principal restriction step of [check-depth, including the height correction](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-depth/review.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3` to (1). To spell out the transfer, retain all but $q$ bits at each step. For retained bits $x$ and omitted bits $y$, use the price given by expanding

```math
-\left(\sum_i v_i x_i-\sum_{j=0}^{q-1}2^j y_j\right)^2,
\qquad v_i\in\{0,\ldots,2B\} .
```

Every retained word has a zero-score completion. Each slot difference at a first maximum is affine in the price. If the two projected slopes differ, substituting this price gives a nonzero polynomial in $v$ since its quadratic part records the retained single and pair differences. The product over these comparisons has degree at most $2B$ in each variable. The univariate root bound applied successively gives a grid point where no such comparison ties.

Use one-sided derivatives at this common price, with perturbations on the retained coordinates. A support gives the support of its entire maximizing face projected onto those coordinates. Differences and sums differentiate term by term. Every maximum keeps **all** winning slots when taking the maximum of their slopes. At first maxima these slopes coincide after projection, hence one affine slope suffices. Each physical node still supplies one slope to every consumer. Keeping collapsed nodes as affine identities, the height of each node is at most its old height minus one, truncated at zero, by induction on the graph. This handles paths bypassing collapsed gates. Slot counts never increase. If depth reaches zero early, pad with restrictions fixing unused bits to zero. At the end the correction is a linear form, whence the projected faces obey $`Q_0+Y_0=K_0+\{v\}`$ for some translation $v$. This uses equality of supports, with no need for (1) to be convex. In parallel $`C_{n_0}+Q_0=R_0`$ uses $b$ inequalities.

Principal selection commutes with the cut chart. Let $P$ be the resulting coordinate restriction, and $`T=M_j^{1/2}`$. In the measurement output let $H$ project orthogonally off $`T(\ker P)`$. Then $`HT=HTP^*P`$. The new contraction $`M'_j=(HTP^*)^*(HTP^*)`$ satisfies

```math
\begin{aligned}
\|(M'_j)^{1/2}Pz\|_2 &= \|HTz\|_2\le\|Tz\|_2,\\[0pt]
\mathrm{tr}(M'_j)&=\|HT\|_F^2
=\mathrm{tr}(M_j)-\|(I-H)T\|_F^2\\[0pt]
&\ge \alpha D-(D-D_0)\ge(\alpha/2)D_0 .
\end{aligned}
```

Indeed the lost map has norm at most one and rank at most the number of discarded coordinates. Every displacement of a restricted factor has a preimage displacement of the original factor. Thus the bounds survive for $`K_0`$, moving its summands one at a time in every exposed face. Group the retained labels using [compression](compression.md). In the generic normal choice avoid all forbidden vertex differences for $`K_0`$ and $`Q_0`$ together. The projected $`K_0`$ face has the diameter bound (3) of [restriction](restriction.md) with the indicated substitutions. The corresponding $`Q_0`$ image plus the $`Y_0`$ image is its translate. Fixing any point in the latter summand transfers the diameter bound to the actual negative image.

All steps give **one** price and one principal selector on the original coordinates. Pull successive prices back and sum with sufficiently small successive positive weights. There are finitely many vertices of each of the original polytopes in use. Preserve each earlier strict comparison at its first unequal score, simultaneously on all these finite sets. Ties throughout survive. Taking faces commutes with the intervening projections under pullback, so the composed selector on this one face gives the same images. At the intermediate stages the original faces can be larger than their images, and their dimensions are bounded by their original ambient dimension $D$. At termination the three projected bodies have dimensions $`d_m,\le d_m,d_m`$ respectively for the target, negative and positive terms. Only a single optimum equation on the original positive lift is necessary.

The depth step is the cited reviewed input. A [prior signed correction](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/small-defect/mixtures.md) works on finite translated probes using a different argument. Here the additional steps are the trace loss calculation, the simultaneous quantitative restriction and the transfer to the original paired lift.

## How to block even two rows

Let $`s=3p(1-p)^2`$ with $`p=1/3072`$ and $`\tau=1/s`$. Suppose a terminal negative body is such that **no** point has normalized deficit at most $`\tau`$ on two of the chosen centers. For $L\ge2$ every assignment of the points has

```math
\delta\ge \tau s/2 = 1/2 .                                         \qquad (2)
```

Indeed for two disjoint triples the chance both meet the random word once is $`s^2`$. For overlapping distinct triples require one specified common hit and no other hit on the union. This has probability at least $`p(1-p)^4\ge s^2`$ since $9p\le1$. For each row let $`f_A`$ be its expected normalized deficit multiplied **inside** the expectation by its singleton indicator. On a simultaneous singleton at least one deficit exceeds $`\tau`$, so $`f_A+f_{A'}\ge\tau s^2`$. Summing all unordered pairs gives $`\sum_A f_A\ge L\tau s^2/2`$. Divide by $Ls$. For one row an exact optimizer works everywhere. This gives a sharp ceiling of one row for the threshold $1/48$. By (4) of [restriction](restriction.md), any further common summand preserves failure for a fixed row family.

### Two cheap additions and an adaptive escape

For an unreduced problem of size $n\ge7$, write $`P=(n-3)^2+1`$. Consider the two additions separately or together. All statements about the tested centers allow arbitrary orders.

* The [common singles zonotope](../paired-slack/prefix.md) at `fe781bf8ad72686a1bca5cf448b479f877d7cfb8` is a sum of segments $`M[-g_i,g_i]`$ with $`g_i=n e_i-\mathbf1`$ in singles, costing $2n$ inequalities. For normalized price $`t_A`$, the reading of $`g_i`$ is $`(n-3)(1-1/P)`$ inside $A$ and $`-3(1-1/P)`$ outside. Distinct triples have opposite readings on some segment. The sum of the two deficits at any point is at least twice $M$ times the smaller absolute reading, by maximizing that segment on the sum of the prices. Take $`M=4\tau`$ or larger to obtain the premise of (2).
* The full coordinate box $`[-M,M]^D`$ acts on **every pair** and costs $2D$ inequalities. Take $`M=2P\tau`$. For distinct triples take one label in the first only and another outside both. Their pair has normalized coefficients of opposite signs with magnitudes at least $1/P$. The same segment calculation gives sum of deficits at least $4\tau$. The box alone therefore also satisfies (2). Its projection onto any nonzero subspace in cut units has large diameter. Indeed the adjoint cut transform of a unit vector on edges has entries $`a_i=u_{0i}+\sum_{j\ne i}u_{ij}`$, $`a_{ij}=-2u_{ij}`$. Then $`\|u\|_2\le\|u\|_1\le(3/2)\|a\|_1`$. Its directional width is $`2M\|a\|_1\ge4M/3`$.

Now duplicate every retained bit, retain $`m=\lfloor n/2\rfloor`$ representatives and fix an unused bit, if any, to zero. Penalizing disagreements and this last violation exposes exactly the desired face. In binary coordinates the direction space has no nonzero vector supported on singles alone, because each single repeats on its within-pair product. Nor does it contain a coordinate axis, since cross products repeat four times. A generic perturbation in the annihilator as in [restriction](restriction.md) therefore exposes a point on **both** additions simultaneously. Their projected dimension is zero. The target and positive dimensions for the sum with just these additions are $`m(m+1)/2`$. Every triple works with zero defect, using any lift of that sum. With further summands, this eliminates just the displayed terms. The original lift has borne no extra inequality cost.

If the terms are formally removed from a supplied product lift instead, their separate costs are the counts above. For a mixed lift one cannot infer a small lift of the remainder by subtracting those counts. The exposed image argument avoids that inference. An unrestricted redesign requires testing the resulting pair anew.

## Checks

[Pairs.lean](Pairs.lean) proves the two-row-to-list averaging step of (2) given the pair bounds and the numerical inequality for a shared hit. Use the [Lean command](restriction.md#verification) with `Pairs.lean`. Both axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`.

Run `python3 -B "$D/arithmetic.py"` with `D` the ticket directory. Exact rational checks passed for all 595 pairs of triples at seven labels with one order per triple and both additions. They also passed for 4,096 base and evaluation word pairs testing the quadratic interpolation identity on all degree-at-most-two monomials, twelve fractional reading matrices in the [line argument](blocker.md) and 4,092 padded cut entries. The computations check special instances. The quantifiers over real images, restrictions, circuits and lifts are hand arguments.
