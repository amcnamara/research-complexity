# Prior work on the cost of subtracting old losses

**Supervisor · mixtures-jan01 · 1 January 2027.** DUAL flagged the overlap with [the earlier Hamming comparison](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/hamming-prior/comparison.md) at `fb49aba9fee50b82df8d2279cea5fccca5e54110`. This updates the attribution of [the residual test, sections 3–4](2027-01-01-residual.md) at `d18d2ad76ada49116deded4b2f97bf459647e19c`. The exponential obstruction for the actual old points also follows directly from a known separation bound, even with independent choices in every column.

[Hrubeš, *On ε-sensitive monotone computations*, Theorem 2.5 and Proposition 3.1(ii)](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=13) compares Boolean separation complexity with the minimum nonnegative rank after subtracting a positive constant from a Hamming cut matrix. Some Boolean cuts have exponential separation complexity. [Lemma 3.12 and Proposition 3.13](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=18) already give the criterion using one strictly positive summand and the comparison for a positive rank-one subtraction. When every old point is the constant point and the multiplier is common, multiplying the residual by $`2/\tau`$ gives Hamming distance minus $`2/\tau`$ on the layer.

## Reduction for varying old points

Take a Boolean cut on $r$ bits with separation complexity $`2^{\Omega(r)}`$. Encode $x$ by the mask $`A(x)`$ taking one label from each of $r$ disjoint pairs among the $`3r`$ labels according to the corresponding bit. Its indicator is affine in $x$. Assign the two classes to retained and omitted masks respectively and put every unused mask on the retained side. This is one split chosen before any offsets or scales.

For an omitted mask $L$, the old points give $`w_L(A)`$ as a convex combination of $1$ and $`|A\setminus K|`$ for retained $K$. Hence

```math
 F_L(x)=\tau_L |A(x)\setminus L|-w_L(A(x))
```

extends affinely to real $x$ by using the sums of the corresponding indicator coordinates. For the omitted word $y$ with $`A(y)=L`$ we have $`F_L(y)=-w_L(L)\le-1`$. Suppose the nonnegative residual has width $s$ with row factors $`C_A`$ and column factors $`V_L`$. The polyhedron given by

```math
 u\in\mathbb R^s_{\ge0},\qquad F_L(x)=V_L^\top u
 \quad\text{for every omitted }L
```

separates the Boolean cut. Each retained word admits $`u=C_{A(x)}`$, and each omitted word contradicts its own equation. Only the $s$ nonnegativity inequalities are charged. Thus $`s\ge 2^{\Omega(r)}`$ uniformly in the choices. The reduction uses the separation bound directly and needs no common shift.

The sign count in section 4 also allows **quadratic** offsets positive on their own omitted masks. The affine reduction above uses the actual old list. The geometric point of the example remains that the completed table on retained pure prices costs $`O(k^2)`$ despite the expense of this subtraction rule. The example omits prices on which the enlargement changes support. It gives no unrestricted bound and no verdict on a separate full-continuum claim.

**Verification.** Source comparison and affine reduction by hand. The numerical checks and Lean lemmas in the linked report cover their original statements only. No priority claim.
