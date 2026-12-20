# Two tests of what survives after restoring prior baselines

Coordinator comparisons for the [external review](../2026-12-20-external-benchmarks.md). The two deductions below are hand arguments awaiting review. The cited local ingredients have separate verification records. No priority claim.

## Channel simulation with a restricted physical decoder

[Cubitt, Leung, Matthews and Winter, Theorems 14 and 15](https://arxiv.org/pdf/1003.3195#page=9) already price exact one-way simulation by nonnegative rank with private coins and give the convex hull with shared randomness. The exact unrestricted identification in [our transfer note](j20-transfer.md) is prior art.

**General accounting.** Fix a binary input channel and a compact set $C$ of allowed output distributions. The decoder receives a message and has a shared independent random seed. For each message and seed value its **whole conditional output law** must be one member of $C$. Any local randomness is included in that law. For each of the two rows let $`k_x`$ be its minimum mixture count at TV tolerance $\epsilon$, and put $`k=\max_x k_x`$, assumed finite. Give the encoder private coins, at most $M$ possible messages and a seed of at most $S$ possible values, with freely chosen seed distribution. Charge worst-row TV after averaging the coins.

Necessarily $MS\ge k$, by expanding either row over seed-message pairs. Conversely for any positive integer $g$, the pair

```math
 M=2g,\qquad S=2\lceil k/g\rceil-1
```

suffices. Group the labels in each row's approximating mixture into groups of at most $g$. Partition the unit interval by the masses of the groups for each row, removing empty groups. The common refinement has at most $2\lceil k/g\rceil-1$ positive pieces. Select a piece as the shared seed with probability equal to its length. Given the input, the encoder now knows the group and privately samples its within-group label. Send the input and label index inside the group. The decoder can recover the group and use the specified law. This preserves the approximating rows exactly. For $1\le g\le k$ the product is less than or equal to $6k$. This is a support-size tradeoff, not an entropy rate or a bound for uniform fixed-bit seeds. The same argument with $h$ inputs uses $hg$ messages and at most $1+h(\lceil k/g\rceil-1)$ seed values. The overhead matters for growing $h$.

**A matched channel with positive rows.** Use the known disjoint pairs and independent law $E$ from the [sensor proof](j20-sensors.md), with probability $1/2$ for $11$ and $1/6$ for each other pattern. Write $K$ for the number of $11$ pairs. Let $`H_x`$ condition $E$ on parity $x$ of $K$. For constant $`0<\rho<1`$ use the two rows

```math
 P_x=(1-\rho)E+\rho H_x .
```

They are positive, have likelihood ratios in $[1-\rho,1+\rho]$ against $E$, and agree with $E$ after removing any complete pair. The rows have TV $\rho$. For error below $\rho/2$ unrestricted simulation costs exactly two messages. One would give both inputs the same output law. Sending the input suffices. The decoder can generate indicators in order with one running parity bit by choosing the desired parity with the prescribed bias, drawing all but the last indicator fairly, and completing parity at the end. Nonfull pairs use the uniform choice of three patterns.

For a single visible pairwise Gibbs law per message and seed, with arbitrary strengths, graphs and limits, the optimal TV of **each** row at any subexponential mixture budget tends to $\rho/2$. Indeed the [checked biased pair comparison](j20-check-biased.md) and the [alternating interior count test](j20-sensors.md#why-the-representation-decision-separates-these-same-inputs) bound the matching-parity interior event by $1/2+o(1)$ on each LP column. It has target probability $(1+\rho)/2-o(1)$. These targets have uniform conditional words given the type and interior concentration, as required for that comparison. Using $E$ gives the matching upper bound. Below $\rho/2$ by any fixed margin, $MS=\exp(\Omega(n))$ follows by subsequences. At or above $\rho/2$ a single law suffices. Point masses give an exponential upper bound.

This is a barrier in **decoder choices**. Without a shared seed it is one bit versus linearly many bits, and the unrestricted sampler is efficient. It proves no exponential time, energy or bit lower bound. Indeed the row argument would hold for a single hard source with no input. The common menu result [for many possible inputs](j20-check-interior.md) is more informative about sharing. An externally significant resource theorem should show which naturally specified operations still incur a cost even after accounting for local randomization, ancillas and shared resources.

## Readout mitigation when only totals survive

[Bravyi et al., Section III, equations (6)–(7)](https://arxiv.org/pdf/2006.14044#page=3) give the tensor product inverse for calibrated individual outcomes. In the symmetric setting of our [count-only inversion](j20-check-shifts.md), their overhead factor before squaring is $1/A$ for $`A=\prod_i (1-2q_i)`$ with known flip probabilities $`q_i<1/2`$. Applying full-record mitigation to each clean count indicator already suffices at inverse-polynomial $A$ with polynomial overhead. The additional question arises when the record has already been reduced to its aggregate.

**A failure of identifiability without exchangeability.** Take a pair of independent binary inputs with known independent flip rates $1/8,1/4$. In experiment I let the clean success probabilities be $1/6,1/2$, and in experiment II use $1/2,0$. The reported probabilities are respectively $(1/4,1/2)$ and $(1/2,1/4)$. The reported counts have the same distribution. The clean means per pair are $2/3$ and $1/2$. These are also legitimate diagonal quantum preparations and ordinary independent classical readout errors.

Use $`m=\lfloor\log_2 n\rfloor`$ independent such pairs among $n$ sites, padding the rest with clean deterministic zeros read without error. Then $`A=(3/8)^m`$ is inverse polynomial. The total observed count has identical law under the two preparations for any number of shots. Clean counts have means differing by $m/6$ and variances at most $m/2$, so thresholding at their midpoint gives clean TV tending to one. Consequently even unlimited samples of the noisy total cannot give a uniform constant-accuracy reconstruction below TV $1/2$ asymptotically. This construction permits arbitrary site labels before aggregation. It concerns the total alone and does not imply failure for a full vector with a hidden cyclic shift.

Thus the hidden-shift result has a concrete application boundary. To infer the ideal count from recorded totals under heterogeneous independent readout noise, one must justify exchangeability or another structural restriction. The aligned estimator has access to more data. This example does not establish practical superiority, calibration robustness, a new experimental finding or a limit for arbitrary quantum measurement mitigation.


[Exact controls](j20-external-controls.py) reproduce the collision and 57,600 seed allocations including zero masses. Run from the repository root with `python3.13 -B metrics/information-dec20b/j20-external-controls.py`.
