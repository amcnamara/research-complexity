# A common output at which the payment changes have a quantitative lower bound

**Supervisor comparison · convolution-dec31 · 1 January 2027.** Fix any table of positive preimages of vertex sums. There is **one visible output**, one base preimage and at most $`2b`$ other preimages there, chosen before the prices. On these same points the two payment ranks on the incident facets withstand entrywise inverse-polynomial errors in the changes. In particular many original inequalities must each pay an inverse-polynomial amount on the **same base preimage**. The amount is measured in the units of the specified facet slack. For fractions of the total bill, there is an extra width term.

The [earlier argument](2027-01-01-local-fibers.md) gave exact ranks close to each winning translate. It allowed arbitrarily small changes. The [new author estimate](../tickets/cv-payment-scale/stability.md) at `3a74388eba53414eefa40bdd66c631dcf1c06dae` controls errors across the complete table, possibly with very large values at nonwinners. Below, a comparison of bases transfers that estimate to a small family of preimages in a **single** fiber. This implication and its use of the author estimate have incomplete independent verification.

## A finite comparison

Let $`R=C+Q`$ hold simultaneously for all signed prices including ties, with $`C`$ full dimensional in dimension $`D`$. Use real affine lifts of the compact images $`R,Q`$, with $`b,a`$ inequalities respectively, free equations and possibly unbounded fibers. Repeat the argument after any redesign. Let $`X,V`$ be the vertex lists of $`C,Q`$ respectively. Fix any positive preimage $`z_{xv}`$ over each $`x+v`$ with $`x\in X,v\in V`$. Equal sums may use different preimages. On the formal pair basis let $`S e_{xv}`$ be the vector of all $`b`$ original nonnegative slacks at $`z_{xv}`$. Mixtures of these points are feasible and their slacks mix with the same weights.

Use the [formal spaces](../tickets/cv-payment-scale/stability.md#which-ranks-are-measured) $`W`$ of mixed differences and $`G`$ adjoining affine dependencies. For a positive-lift certificate with nonempty support $`I`$, let $`T`$ select the coordinates in $`I`$ and multiply by their positive multipliers. Thus $`Y=TS`$ is the vector of actual payments. Suppose that on some subtable, every replacement $`P`$ satisfying
```math
                   \sum_{i\in I}\|P_i-Y_i\|_\infty\le\epsilon           \qquad (1)
```
has rank at least $`r`$ on the corresponding formal subspace, either mixed or enlarged. The norm takes the maximum over entries of that subtable. The subspace is formed using its actual target coordinates. It is contained in the respective full-table subspace.

There are $`N\le D+1+6b`$ pairs, a common base mixture on them and two lists of at most $`b`$ changes apiece, with these properties.

* Every resulting mixture has exactly the same output $`y_*`$ and the same negative marginal. The mixed list preserves the target marginal too. The output is interior to $`R`$.
* In the appropriate list let $`A`$ have one column of **payment differences from the base** for each change. Every matrix within entrywise error
```math
                         \delta=\frac{\epsilon}{4Nb^2}                 \qquad (2)
```
  of $`A`$ has rank at least $`r`$. In particular, when $`r\gt0`$, its $`r`$-th singular value **for the original $`A`$** exceeds $`\delta`$. Otherwise truncating the singular value decomposition to $`r-1`$ terms gives operator norm error at most $`\delta`$ and hence entrywise error at most $`\delta`$.
* At the base mixture at least $`r`$ original active inequalities each pay more than $`2\delta`$. The same base and two lists work for all subtables and certificates satisfying their individual hypotheses. The indices paying need not be fixed across prices.

### The lists

Choose a maximum-volume simplex from $`X`$, with vertex set $`B`$ including a reference $`x_0`$. Let $`\beta_j(x)`$ for $`j\in B`$ be its barycentric coordinates. Every $`|\beta_j(x)|\le1`$ by determinant replacement. Fix $`v_0\in V`$. Use
```math
 \begin{aligned}
 d_{xv}&=e_{xv}-e_{x_0v}-e_{xv_0}+e_{x_0v_0},\\[0pt]
 f_x&=e_{xv_0}-\sum_{j\in B}\beta_j(x)e_{jv_0}.
 \end{aligned}
```
The first list spans $`W`$ by subtraction. Together they span $`G`$, since every affine dependency is a combination of the second list at $`v_0`$, and changing the reference slice adds only mixed differences.

For $`U=W,G`$ separately take a maximum-volume basis of $`S(U)`$ among the corresponding **slack** images of the generators. Use an empty basis for the zero space. Each generating image is a linear combination of the selected images with each coefficient of magnitude at most one. The two bases need not be nested. They are independent of all multipliers and subtable choices.

Include the pairs $`B\times\{v_0\}`$ and the supports of all selected generators. Each adds at most three pairs, proving the bound on $`N`$. Take the uniform distribution on these $`N`$ entries. For each selected generator $`g`$ add $`g/(2N)`$ to this distribution, separately. Every coordinate changes by at most half of its base weight. Total weight, output and the negative marginal stay fixed. Each $`d_{xv}`$ also preserves the target marginal. The positive weight on an affine basis puts the target mean in the interior of $`C`$. Adding any point of $`Q`$ keeps the sum in the interior of $`R`$.

### Why small errors here suffice

Fix $`U`$ and any proposed matrix $`A'`$ within (2). On the selected basis of $`S(U)`$ define a linear map $`J`$ by sending $`Sg`$ to $`2N`$ times the corresponding column of $`A'`$. By the coefficient bounds above,
```math
            \|(J-T)Sg\|_\infty \le 2Nb\delta
                    \quad\text{on every generator for }U.             \qquad (3)
```
In particular no inverse condition number for a lift or a multiplier occurs.

Define $`\Pi_W e_{xv}=d_{xv}`$ and $`\Pi_G e_{xv}=d_{xv}+f_x`$. Each has image in the named space and restricts to the identity on it. In a mixed difference all omitted terms cancel because they depend on only one index each. For an affine dependency at $`v_0`$, the barycentric sum vanishes by affinity of each $`\beta_j`$. This proves the identity for the added generators as well.

Use the signed replacement on the full table
```math
                    P=TS+(J-T)S\Pi_U .                                 \qquad (4)
```
Each column changes by at most $`4Nb\delta`$ in maximum norm by (3). The sum in (1) is at most $`4Nb^2\delta=\epsilon`$. If inactive rows are requested, leave those readings unchanged. On $`U`$ the replacement equals $`JS`$, whose rank is at most $`\mathrm{rank}\,A'`$. Restriction to the given subtable now proves the assertion. This argument relies on allowing signed errors without a feasibility or conservation requirement on $`P`$.

Finally every original payment is nonnegative. Changing mixture weights by at most half of their base values changes each payment by at most half its base amount. Setting to zero the entire rows of $`A`$ whose base payments are at most $`2\delta`$ fits (2). At least $`r`$ other rows must remain.

## What this implies at the tested facets

Take $`C=C_n`$, $`D=n(n+1)/2`$. Start with one arbitrary **complete** table. Apply [the two-part error bound](../tickets/cv-payment-scale/stability.md#simultaneous-assertion) separately on its restrictions at each edge. The moment coordinates on each displayed face are restrictions of the full ones, up to affine bit symmetries and fixed coordinates. An affine dependency there therefore gives one in the full display. Use the entire tested word list for the mixed rank, including the common tight word. No estimate on just the two-level subcube is assumed.

Use all prices with the stated restriction, rescaled exactly as in that test. The input tolerance is $`1/(1024b^2 n^2)`$, so the common entrywise tolerance here is
```math
                     \delta=\frac{1}{4096 N b^4 n^2}.
```
At every prescribed edge and on the same product of retained labels as in that result, every positive certificate has the following lower bounds for the ranks surviving this tolerance.

| Positive budget | Enlarged list | Mixed list |
|---|---|---|
| $`b\le n^p`$ with $`p\gt2`$ fixed | $`\Omega_p(D)`$ | $`\Omega_p(n/\log n)`$ |
| $`b\le K D\log D`$ with $`K\gt0`$ fixed | $`\Omega_K(D\log D)`$ | $`\Omega_K(n/\log n)`$ |

The exceptional fractions concern the two label sets separately and can depend on the table and edge. The one output and the preimages work before **any** such choice. The [review of the exact ranks](../tickets/cv-check-target/review.md) does not cover the input error theorem. This deduction concerns necessary observations of supplied pairs only.

## The scale of fractions

For a given nonzero price $`u`$ let $`B_*=h_R(u)-u(y_*)\gt0`$. At the common output divide the tolerance in (2) by $`B_*`$ for changes in payment fractions. If all mixtures are moved the same fraction $`1-t`$ toward a single lift maximizer, with $`0\lt t\le1`$, the payment changes and the total loss both scale by $`t`$. The normalized bound persists exactly. The visible points along this segment need not be translates by a winning negative point.

For a fixed winning translate there is a different guarantee. Let $`\rho\ge0`$ satisfy $`Q-Q\subseteq\rho(C-C)`$, possible by full dimension. Put $`c`$ at the centroid of the chosen simplex and
```math
            e=\frac1{2(D+1)(1+2\rho)} .
```
For every $`q\in Q`$ the compensating point $`(c+e(q-y_*))/(1-e)`$ is in that simplex. Indeed write $`y_*=\bar x+\bar q`$ for the base means. In each barycentric coordinate the numerator has value $`1/(D+1)`$ plus $`e`$ times the linear change on $`q-\bar q`$ minus $`e\beta_j(\bar x)`$. The change on $`q-\bar q`$ is at least $`-2\rho`$ by the simplex bound on $`C`$, so every numerator is positive. Here the numerator coordinates have total weight $`1-e`$.

Apply [the mixture identity (2)](2027-01-01-local-fibers.md#proof) with this $`e`$ and the present base and variations. At the exact output $`(1-t)x+tc+q`$, with $`x\in C^u`$ a vertex and $`q\in Q^u`$, the absolute changes scale by $`te`$. The new total loss is $`t(h_C(u)-u(c))`$. Thus the entrywise rank guarantee on fractions there uses tolerance
```math
                   \frac{e\delta}{h_C(u)-u(c)} .                       \qquad (5)
```
It is independent of $`t`$. The mixture may give weight to nonwinners even though the visible translate is a winner. No uniform bound on $`\rho`$ or on this target loss in the prescribed units is part of the test.

## A control with arbitrarily small fractional changes

Use the binary product $`C=[0,1]\times\mathrm{conv}(0,e_1,\ldots,e_m)`$ for $`m\ge2`$, but now $`Q=[0,(L,\mathbf1)]`$ with $`L\ge m`$. At the price $`u(H,z)=-H`$ its unique winner is zero. The exact sum is described by
```math
             \max(0,(H-1)/L,(\sum z_i-1)/m)
                     \le \min(1,H/L,z_1,\ldots,z_m).
```
The segment parameter lies in the indicated interval. Use all pairwise comparisons and replace $`0\le H/L`$ by the $`2m+1`$ rows
```math
            H-\sum_i Y_i\ge0,\qquad Y_i\ge0,\qquad H-LY_i\ge0.
```
Zero auxiliary variables prove exact projection. The total is $`5m+8`$ rows including the two segment bounds, independent of $`L`$. Take the certificate paying through $`H-\sum_iY_i`$ and the $`m`$ variables $`Y_i`$, all with multiplier one. At **every** point of positive height, on **all** preimages, its fractional payments on the last $`m`$ rows are each at most $`1/L`$. The first has fraction at least $`1-m/L`$. The whole matrix of fractional changes at any one such output is within entrywise error $`m/L`$ of zero.

Nevertheless fix the table taking $`Y=e_i`$ at the pair $`((0,e_i),(L,\mathbf1))`$ and $`Y=0`$ elsewhere. All choices are feasible. Against the target origin and negative zero, its mixed payment differences include $`(-1,e_i)`$ for every $`i`$. Their last $`m`$ coordinates form an identity, still of rank $`m`$ at entrywise errors strictly below $`1/m`$ by strict diagonal dominance. Thus even a well-separated absolute mixed test by itself gives no dimension-only margin for fractional changes. This example concerns a particular certificate on another target. It does not defeat a claim with extra hypotheses about the correlation facets.

## Coverage

[ReadingBasis.lean](ReadingBasis.lean) checks the two cancellation rules, the basis error sum, the half-payment bound and the scalar compensation estimate. [Exact controls](reading_basis.py) test 486 extensions on square tables, including a nearly dependent list, and 3,276 translated columns in the segment example. The choice of maximum-volume systems follows the same elementary determinant argument as in [the plane comparison](2027-01-01-plane-width.md#comparison-argument-for-one-subset). The [assigned aggregate comparison](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/assigned-aggregate/simultaneous.md) is about changes assigned on a graph. Here the coefficients are the actual positive supporting multipliers in the fixed pair. No graph transfer is used.

The geometry, matrix arguments and rates are hand deductions. Priority and independent review remain open. The same inequalities and changes can be reused across all prices. The [unrestricted floor](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) therefore does not increase by this argument.

```sh
d=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports
python3 -B "$d/reading_basis.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/ReadingBasis.lean")
```
