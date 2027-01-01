# A numerical limit on the winning-column test

**Supervisor adverse test · convolution-dec31 · 1 January 2027.** [The small fractional loss](2027-01-01-fraction-loss.md#what-exact-restoration-still-costs) at `14fdd7573588d0d4e3add3a928134cd290a1119d` requires order $`D\log D`$ rectangles even on the chosen winners. Would **the numbers** force more if we keep the price differences but allow an offset from one common body? The answer is negative for this test. Its minimum nonnegative rank over those offsets has exactly the same order. The control uses the two existing sections from [the row audit](2027-01-01-common-payment.md#two-sections-of-a-common-addition), `df2bda53`.

## Which restriction is being tested?

Retain the $N$ normalized slacks of distinct two-part facets $`H_f`$ on all displayed words $X$ from the preceding comparison. In that comparison let $`v_g`$ be a negative winner for label $g$. At column $`(x,v_g)`$ the retained varying row pays $`H_g(x)`$. All retained payments from the other rows are independent of $x$. Hence the omitted amount is
```math
                 H_f(x)-H_g(x)+B_{fg},\qquad B_{gg}=0 .
```
Every $`B_{fg}`$ is nonnegative by evaluating at the common tight word. We compare nonnegative matrices of just this form. Allow $B$ to vary independently of the original lift. In the adverse example even the offset itself will be a matrix of support deficits at the given prices on one polytope with a small lift.

For every such matrix the diagonal blocks vanish. For $`f\ne g`$ choose $x$ tight at $g$ and losing at $f$. This forces a positive entry at row $f$ and column $`(x,v_g)`$. Thus the [antichain lower bound (2)](2027-01-01-fraction-loss.md#what-exact-restoration-still-costs) applies to the positive support of **every** allowed matrix. In particular its nonnegative rank is at least $`\log_2 N`$.

## Upper bound using the published slack data

Use the notation and hypotheses of the [two sections](2027-01-01-common-payment.md#scope). In particular $`u_f(v)=-1`$, $`u_f(d_i)=-c_{fi}`$ and the common readings belong to $`[0,1]`$. Applying the price $`u_f`$ to the decomposition with label $g$ gives
```math
              H_f(x)-H_g(x)=\sum_i\lambda_i(x)(c_{fi}-c_{gi}).       \qquad (1)
```
For any $`0\lt \eta\le1`$ take the section parameters with $`U\ge1/\eta`$ and $`M\gt 2U`$. Write $`z_g`$ for the winner in $`Z_0`$, and set
```math
  B_{fg}=\eta\big(h_{Z_0}(u_f)-u_f(z_g)\big),\qquad
  p_{g,x}=Lv+z_g+\eta^{-1}\sum_i\lambda_i(x)(d_i-c_{gi}v).
```
Here $`p_{g,x}\in Z_1`$. Indeed zero lies in the auxiliary simplex and each component moves from its starting point a distance in parameter units of at most $U$ on the available segment. It stays on that component's maximizing face for $g$. This also holds when $`H_g(x)=0`$, since the displacement uses no division by the target slack. The support value on $`Z_1`$ is the support value on $`Z_0`$ minus $L$. Consequently
```math
        \eta\big(h_{Z_1}(u_f)-u_f(p_{g,x})\big)
                  = B_{fg}+H_f(x)-H_g(x).                             \qquad (2)
```
This identifies the entire numerical matrix with a single list of nonnegative support deficits. All columns use the same points simultaneously for every listed price. At a different label at least one integer index is wrong and both segment endpoints lose strictly, so every off-diagonal entry is positive. A common offset may be arbitrarily large in the target units.

For clarity, [the existing price audit](2027-01-01-common-payment.md#actual-rows-and-certificates) gives at most $`2\sum_i p_i`$ rows for $`Z_0`$ and $`D+1+\sum_i(4p_i+2)`$ for $`Z_1`$, with $`p_i=\lceil\log_2(b_i-a_i+2)\rceil`$. Include both costs. These are bounded real lifts with free equations and a combined $`O(D\log D)`$ inequalities for the stated layout, unchanged by scaling. Choose any one preimage in the second lift per column. Supporting multipliers times its nonnegative slacks give a factorization of (2) of width at most the second count. Since $`\log_2 N=\Omega(D\log D)`$, the order is sharp.

## Decision

Retire the argument based only on this shifted numerical matrix. The lower bound holds for every admissible shift. The matching upper estimate leaves open the case of a shift already forced by all the other columns of a given pair. The exposed layout, the prices and the slack identity come from supplied tests. No identity $`Z_1=C_n+Z_0`$ is claimed. No conclusion follows on the price of incorporating these numbers into one exact real pair for all signed objectives with all ties, both lifts charged, possibly unbounded fibers and full redesign. In particular there is no starting pair or higher unrestricted lower bound here.

Equation (1), the geometry and application are checked by hand. [ShiftLoss.lean](ShiftLoss.lean) verifies the sign, rescaling and segment inequalities. [The square comparison](shift_loss.py) checks the supplied section points and both sides of (2) on negative coordinate prices, including every tight word. The two sections there use the same unreduced four- and eight-point lists as the [preceding control](fraction_loss.py), for eight and sixteen inequalities respectively. Independent verification is incomplete. Priority is open.
