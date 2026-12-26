# Exact counts in the earlier equal-sized groups

Consider the [law of the previous grouped example (8)–(12)](../sim-limit-hidden/groups.md) at `5dc61eff95c89c9440d72bd5c5e2289ea464dd1c` with $`L=kG`$ marked no types arranged into $`G`$ groups of even size $`k`$. This note keeps that law fixed, including its hypothesis of positive ambient width $`D`$ at every start and its uniform target on the types. Write $`h=DR/N`$ and use [the uniform test](rounding.md) for any $`1\le m\le N`$. The following prices include mixtures on unmarked graphs.

For $`a`$ marked copies define

```math
\tau_a=\min_{j\in\mathbb Z}|a/G-kj|,\qquad
B_a=\mathbf1_{\{G\nmid a\}}+\sqrt{\tau_a}.
```

Then the earlier law satisfies

```math
U_m\asymp\frac1m\min_{a\in\{0,\ldots,m\}}\big((m-a)h+B_a\big). \qquad (6)
```

A zero right side gives exact zero. In particular $`U_L=0`$ while

```math
U_{L-1}\asymp\min(h,1/L),\qquad
H_{L-1}\asymp\min(h,k/L^2). \qquad (7)
```

The first estimate in (7) follows because $`B_a\ge1`$ for $`1\le a\lt L`$ and $`B_{L-1}\le2`$. The second was [proved for arbitrary masses](../sim-limit-hidden/groups.md#nearly-full-mixtures-and-exact-zero). At any denominator, taking $`a=m`$ gives $`U_m\le O(\sqrt k/m)`$. In this example $`k=O(R)`$, so (6) cannot force the extra square root of a logarithm in [the general bound (4)](rounding.md#application-at-the-original-order).

## Cost at fixed counts

Work first on ideal cores before the extra marker branch. Write $`n_i`$ for the number of occurrences of type $`i`$ in the no population, $`a=\sum_i n_i`$, $`y_i=a/L-n_i`$. Put $`y^{(g)}`$ for the vector in group $`g`$ and $`d_g`$ for the sum of $`y_i`$ through group $`g`$, so $`d_0=d_G=0`$.

The infimum at those counts is within absolute constant factors, allowing dependence on the fixed construction parameters, of

```math
\frac1m\left((m-a)h+\frac1G\sum_{g=1}^G(|d_g|+\|y^{(g)}\|_2)\right). \qquad (8)
```

Indeed, in count units the three forward discrepancies for sign row $`j`$ at group $`g`$ are

```math
d_{g-1},\qquad
\frac{d_{g-1}+d_g+\langle\epsilon_j,y^{(g)}\rangle}{2},\qquad
d_g .
```

The reverse cells have opposite discrepancies. These describe lower bounds on label differences before adding the nonnegative main term, with the common branch and address factors as in [the earlier calculation](../sim-limit-hidden/groups.md#the-population-bound). Keep the favorable orientation after hiding the draw. All address probabilities on the matched cells are between a positive constant and one. The three absolute values pay for both endpoints and at least half the absolute inner product, up to a constant in the sum. Apply the lower sign estimate (9) there. This gives (8) from below. For the upper bound repeat the earlier comparison yes $`Y_*`$, choose the stated counts of realized no types and fill the remaining copies with the unmarked no $`U_*`$ passing the extension test. Now the signed differences hold with equality before the positive part. Triangle inequality and the upper sign estimate give (8) from above. The two controls are [fixed source graphs](../sim-limit-hidden/groups.md#ideal-core-tests-and-a-pair-of-controls). This also handles $`a=0`$ directly.

## Minimization

For the endpoint term, $`d_g`$ is $`g a/G`$ minus an integer. If $`G\nmid a`$, the fractional parts run equally often through all multiples of $`1/q`$ modulo one with $`q=G/\gcd(G,a)\ge2`$. The average distance to an integer is $`\lfloor q^2/4\rfloor/q^2\ge2/9`$. This gives the indicator term and controls $`\sqrt{\tau_a}`$ whenever $`0\lt\tau_a\lt1`$.

For the other term, let $`\alpha=a/L`$ and take a nearest integer $`j`$ to $`\alpha`$. Then $`\tau_a=k|\alpha-j|`$. For any integer $`n`$, $`|n-j|\le4(n-\alpha)^2`$, since a nonzero integer distance is at least one and moving the center by at most a half retains at least half the distance. Consequently for each group,

```math
\tau_a\le |d_g|+|d_{g-1}|+4\|y^{(g)}\|_2^2 .
```

When $`\tau_a\ge1`$, either the first two terms pay at least $`\tau_a/2`$ or the group norm is at least $`\sqrt{\tau_a/8}`$. Summing and dividing by $`G`$ proves the lower bound.

For the upper bound take

```math
n_i=\lfloor i\alpha\rfloor-\lfloor(i-1)\alpha\rfloor .
```

Each endpoint drift is in $`[0,1)`$ and is zero when $`G`$ divides $`a`$. In a group the counts are $`j`$ or its neighbor on the side of $`\alpha`$, with at most $`\lceil\tau_a\rceil`$ exceptions to $`j`$. This follows by telescoping the floors over $`k`$ indices. Thus the squared norm is at most $`k|\alpha-j|^2+\lceil\tau_a\rceil\le\tau_a/2+\lceil\tau_a\rceil`$. For $`0\lt\tau_a\lt1`$ the indicator is one, and for $`\tau_a=0`$ all counts equal the target. This proves the upper bound.

Any nonzero minimum in (6) is at least $`\min(h,1)/m=\Omega(N^{-2})`$ for $`m\le N`$. The previous decoder error $`2^{-\Omega(V)}`$ and extra branch of probability $`N^{-5}`$ are negligible. If the minimum is zero then $`L`$ divides $`m`$ and the same uniform type comparison as in the parent, repeated, gives exact zero.

[Counts.lean](Counts.lean) checks the nearest-integer estimate, its group sum and a scalar root bound. [flat.py](flat.py) tests 369,808 integer allocations for 92 marked totals with all signs in small groups, including 340 mixed minima and 28 cases each at one missing and full support. The general minimization and use of the earlier circuit construction are hand proofs.
