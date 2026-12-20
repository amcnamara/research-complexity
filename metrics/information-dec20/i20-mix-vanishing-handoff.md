# Vanishing-bias handback and the remaining stability test

MIX · i20-mix-vanishing · 20 December 2026. Parked on the user redirect to a general local obstruction. The [first transition](i20-mix-vanishing.md) and [power bound](i20-mix-vanishing-power.md) are the strongest general results here. They concern arbitrary visible pairwise components, independent parity triples, and a global reverse second moment cap of two. The [formal check](i20-mix-vanishing.lean) covers the indicated algebra only.

- The [group argument](i20-mix-vanishing-groups.md) gives matching log-count orders in the entire transition for each fixed group size. We adopt [SYNTH's extension](i20-synth-concentration.md) at `14f5ec1ea` to spectral perturbations of order $`\rho`$. Its negative quadratic example shows why the same projection test can fail at larger strengths.
- The [contrast rank test](i20-mix-vanishing-rank.md) permits unbounded common interactions with log scores close to one another. For two labels see also the [small contrast](i20-mix-vanishing-contrast.md) and [arbitrary common-pair](i20-mix-vanishing-fields.md) estimates. The latter uses the [halfspace bound](i20-mix-vanishing-halfspace.md).
- The remaining unrestricted question is whether log improvement over the best single law is bounded by a polynomial in label count times $`\rho^2`$ at bounded $`n\rho^2`$. A positive result would close the interval in the first transition note. The fixed-count power estimate stops short of exponent two. Independent verification and novelty of these results remain separate questions.

## Unfinished pivot calculation

This is a possible resumption point only. Introduce one independent reference sign $`x_0`$ and replace each original sign by $`x_0x_i`$. The nonconstant log contrast between two components becomes a pure quadratic form. The parity test now sums Walsh coefficients on four-sets sharing vertex zero. If a single edge carries a constant fraction of the second norm, label it $12$, rescale its coefficient to one and write the contrast as $tK$ with $`\|K\|_2`$ bounded. Negating the contrast if needed gives $`t>0`$.

For $`A(z)=\log(1-w+we^z)`$ the leading normalized fourth-degree residual of $`A(tK)`$ divided by $`w(1-w)t^2`$ comes from $`K^2/2`$. Its coefficient on $12ij$ is

```math
 K_{ij}+K_{1i}K_{2j}+K_{1j}K_{2i}.
```

If all these coefficients vanish, use this identity to remove nonpivot edges. For three remaining indices $`i,j,k`$ the coefficients on $1ijk$ and $2ijk$ then equal minus twice the mixed coefficients of

```math
 \prod_{s\in\{i,j,k\}}(K_{1s}X+K_{2s}Y).
```

If all three factors are nonzero and both mixed coefficients vanish, they must all be proportional to the same coordinate. Indeed a sum of nonzero multiples of $`X^3`$ and $`Y^3`$ cannot split into three real linear factors. This exact leading-order test suggests either few relevant vertices or a star.

To handle approximate cancellation, set $`r_i^2=K_{1i}^2+K_{2i}^2`$ outside the pivot and $`S=\sum r_i^2`$. A conjectured intermediate estimate would bound $`t^2\sqrt{e_4/S}`$ by a constant times the second norm of the normalized fourth-degree residual for $`S>0`$, where $`e_4`$ is the elementary symmetric polynomial of order four in the $`r_i^2`$. Test quadruples weighted by their product of squared radii. The cubic tuning and quartic remainder in the small contrast calculation suggest an obstruction after the row directions concentrate on one axis. The missing estimates are uniform errors on tiny radii, control of paths via exterior vertices in $`K^3,K^4`$, and conversion from the norm estimate to the matched parity sum without losing length. The case without a dominant pivot and large contrasts would still need treatment. No such stability conclusion is claimed.
