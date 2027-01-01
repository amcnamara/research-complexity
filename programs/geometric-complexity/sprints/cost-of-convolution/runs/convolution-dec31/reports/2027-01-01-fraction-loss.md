# An arbitrarily small fraction can carry the entire rank obstruction

**Supervisor adverse test · convolution-dec31 · 1 January 2027.** In the [independently checked payment estimate](../tickets/cv-check-pay/review.md) at `21fc73cb` the error is absolute in units fixed by the target. If each cell's error is measured against its total payment, **both rank requirements can disappear on the complete table**. All negative vertices can be tested at once. The distinction matters even with nonnegative readings and with the original total at every cell.

Two changes of the readings give different guarantees. First, reducing the payments by an arbitrarily small fraction leaves only one row that can vary with the target word. The retained slack profiles are common to all prices. Second, giving the removed amount to that row restores the exact total and makes both ranks zero. Its new profile can then depend on the price. The positive entries of these corrections can require order $`D\log D`$ rectangles for an exact cover.

This is a conditional cost audit of two published changes to **any supplied exact pair**. It does not supply an inexpensive starting pair. The physical descriptions and their support identities stay exact. The altered readings test the inference from limited accuracy and need not be feasible slack vectors. The [unrestricted lower bound](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) stays unchanged.

## Hypotheses and cost

Use one real identity $`R=C+Q`$ at every signed objective and every tie. Both images are nonempty polytopes. Count $b$ inequalities for the positive lift and $a$ for the negative, with free equations, possibly unbounded fibers and arbitrary redesign. Fix the finite list of prices $`u_f`$, displayed points $`x\in X`$ and common winner $`y\in X`$ of [the common payment test](2027-01-01-common-payment.md#scope), `df2bda53d9fc1ff293352cff7913c42c863e0332`. Assume its decomposition with integer coefficient ranges $`[a_i,b_i]`$. Write $`H_f(x)=u_f(y-x)`$. One fixed [two-part layout](2027-01-01-witness-vertices.md#checking-the-condition-on-the-two-part-face) qualifies with one chosen normalized extension per label. Its half-slacks use half the units in [the full-table estimate](../tickets/cv-payment-scale/stability.md), immaterial to fractions. The assertion concerns that finite set of prices.

For any $`0\lt \epsilon\lt 1`$ use the [scalar padding](../tickets/cv-trim/labels.md#ambient-facets-without-adding-any-positive-index) at `95cf20b4` and [the same two sections](2027-01-01-common-payment.md#two-sections-of-a-common-addition) as before. With $`A\gt 0`$ and that note's $Z$ the audited pair is
```math
   \widehat Q=Q+A R+Z,\qquad \widehat R=(1+A)R+Z=C+\widehat Q .
```
Output scaling on the positive lift leaves its $b$ inequalities intact. Negative padding costs another $b$. The two copies of the bounded common addition cost at most $B$ each, where
```math
 B=D+3+\sum_i(6\lceil\log_2(b_i-a_i+2)\rceil+2),\qquad
 \text{total}\le a+2b+2B .
```
For the two-part application $`B=O(D\log D)`$. No size bound on real coefficients or widths is used. The padding tests require no facets of $R$ beyond the stated hypotheses.

## Comparison of readings

There is one fixed positive preimage table for all $`(x,v)\in X\times\widehat Q`$, including nonwinners. The same pair appearing twice uses the same preimage. Different pairs with equal sum may use different ones. Take the specific supporting certificates from the common payment test, with the old certificate scaled by $`1+A`$. Let $`s_i(x,v)`$ be the original positive slacks and $`Y_{fi}=\lambda_{fi}s_i`$ the payments. Their total is
```math
 T_f(x,v)=H_f(x)+d_f(v),\qquad d_f(v)=h_{\widehat Q}(u_f)-u_f(v).
```
Call the row for the lower weight bound $`t\ge 0`$ the **star row**. Its multiplier is the same $L$ at all prices. Each of the next two tables $P$ satisfies, for every $f$,
```math
   \sum_i \sup_{x,v}\frac{|P_{fi}(x,v)-Y_{fi}(x,v)|}{T_f(x,v)}
           \le\epsilon .                                             \qquad (1)
```
At a zero total all entries stay zero and the ratio counts as zero.

1. Keep $`Y_{f*}`$ unchanged. For every other row replace the slack by $`(1-\theta)\min_{x'\in X}s_i(x',v)`$, with a common $`0\lt \theta\lt 1`$ specified below. Keep every multiplier. No entry increases. The total lies between $`(1-\epsilon)T_f`$ and $`T_f`$, and both ranks are at most one. Indeed only the star row can contribute on the [formal differences](../tickets/cv-payment-scale/stability.md#which-ranks-are-measured) $`W,G`$.
2. Let $`E_f(x,v)\ge0`$ be the amount removed in the first comparison. Add it to the star entry. All readings are nonnegative, still confined to rows with originally positive multipliers, and now sum exactly to $`T_f`$. The new star entry equals $`H_f(x)+d_f(v)`$ minus a function of $v$ alone. Every row therefore vanishes on mixed differences and on the target affine dependencies at fixed $v$. Both ranks are zero. This comparison allows a zero individual entry to turn positive and allows the changed star reading to depend on $f$.

Neither step assumes a limit on the number of negative columns. The second step does not give a single new common factorization of the whole table.

## Proof of the fraction bound

Put $`S=\max_{f,x} H_f(x)`$ and $`W_0=\max_f (h_Q(u_f)+h_Q(-u_f))`$. Take $L$ large enough that
```math
  \theta=(1+S+W_0)/L,\qquad 3(b+B+1)\theta\le\epsilon .
```
In the earlier two-section calculation take $U$ as required there and $`M\gt 2\max(U,L)`$. At price $f$ the unique winner of $Z$ is $`z_f`$ in its first section $`Z_0`$. Every other vertex loses at least $L$. Indeed points of $`Z_1`$ lose at least $L$, and at a different vertex of $`Z_0`$ at least one wrong integer index costs $`M/2`$ or more. Equality $`z_g=z_f`$ forces identical indices by the unique component winners, and hence $`H_g=H_f`$ on $X$.

Choose $A$ so that each positive deficit of a vertex of $R$ at a listed price, multiplied by $A$, is at least $L$. This uses finiteness. Write any vertex of $`\widehat Q`$ as $`v=q+A r+z`$. A price exposing it uniquely exposes every summand uniquely, so $q,r,z$ are vertices of $Q,R,Z$ respectively. Moreover $`r=c+q`$ with $`c\in C`$, by exposing $`R=C+Q`$ at that same price. If $r$ wins at a listed price, then $q$ wins too. Consequently either $`d_f(v)=0`$ or $`d_f(v)\ge L`$.

For the old part of the positive lift use the mixture of fixed preimages of $r$ and $`\tilde x+q`$ with weights $`A/(1+A)`$ and $`1/(1+A)`$. Its scaled output is $`Ar+\tilde x+q`$. For $`z=z_g`$ at any listed winner, use precisely [the earlier column rule](2027-01-01-common-payment.md#actual-rows-and-certificates), now also when $q$ loses. Set
```math
 t=H_g(x)/L,\qquad
 \tilde x=\begin{cases}y&t\gt 0,\\ x&t=0.\end{cases}
```
Use one fixed lift of $`z_g`$ in $`Z_0`$. At positive weight use a lift of $`z_g+(x-y)/t`$ in $`Z_1`$. This keeps the sum equal to $`x+v`$. If $z$ is outside the list of winners, keep a fixed lift of $z$ throughout and take $`\tilde x=x`$. These choices are made once. At a winning $v$ all payments except the star payment are zero for every $x$, by the common payment calculation and the fact that $r,q$ both win.

For all rows except the star row first take the minimum over $x$ **without** the factor $`1-\theta`$. Bound the removed mass by keeping the following common nonnegative contributions, each dominated coordinatewise by the corresponding slack at every $x$.

* Retain the old $r$ contribution in full. The leftover old payments sum to $`H_f(\tilde x)+h_Q(u_f)-u_f(q)`$.
* When $z$ is outside the list of winners keep all contributions from $Z$ except the star payment. Otherwise write $`d_z=h_Z(u_f)-u_f(z_g)`$. Keep the homogeneous $`Z_0`$ slacks with weight $`1-S/L`$ and keep zero from $`Z_1`$. These are common lower bounds because $`t\le S/L`$. Keep zero for the upper weight bound, whose multiplier vanishes. The remaining amounts from the two sections, excluding the star row, are
```math
 (S/L-t)d_z,\qquad
 t(d_z-L)+H_f(x)-H_f(\tilde x).
```
The second formula also holds at $`t=0`$. It follows from the support value of $`Z_1`$ and the displacement $`(x-y)/t`$ when $`t\gt 0`$.

Adding and using $`Lt=H_g(x)\ge0`$, the removal before shrinking is at most
```math
                 W_0+S+(S/L)d_f(v).
```
For a nonwinning vertex this is at most $`2\theta T_f(x,v)`$ by the loss gap. Shrinking the common minima adds at most $`\theta T_f(x,v)`$. For any other $v$ fix a decomposition into vertices independent of $x$ and average the chosen preimages. The minimum of a common convex combination is at least the same combination of minima. The total is affine in $v$, so $`E_f\le 3\theta T_f`$ everywhere. Each individual error, including the possible star correction, is bounded by $`E_f`$. Summing the individual suprema proves (1).

## What exact restoration still costs

For the two-part layout retain $N$ distinct relative facets with their stated slacks, using the [facet calculation](../tickets/cv-target-rows/rows.md#a-single-face-with-two-families-of-tests) at `ff430f95`. The values of $`H_f`$ are distinct. For example, with $`m,t_0,k`$ respectively the numbers of payload bits, orders and subset bits there, we can take $`N=(m!)^{t_0}\binom{k}{k/3}`$, so $`\log_2 N=\Omega(D\log D)`$ at the displayed linear proportions.

For each $g$ choose **any** winning negative vertex $`v_g`$. Restrict the nonnegative residual matrix $E$ to rows $f$ and columns $`(x,v_g)`$. Its positive entries are exactly
```math
                      E_f(x,v_g)\gt 0\quad\Longleftrightarrow\quad f\ne g .
```
Indeed $`z_f\ne z_g`$ when $`f\ne g`$, so $`d_f(v_g)\ge L`$. The star payment is $`H_g(x)\le S\lt L`$. Thus some other row pays positively. Shrinking its minimum by $`1-\theta`$ removes a positive amount. On the diagonal the whole removal is zero.

By the elementary antichain bound, the minimum number of all-positive rectangles covering this restricted support is exactly
```math
         \min\left\{c:\binom c{\lfloor c/2\rfloor}\ge N\right\}.       \qquad (2)
```
For completeness, mark each row by the rectangles using it. For any two distinct rows $f,g$, covering $`(f,(x,v_g))`$ requires a mark of $f$ absent at $g$, since the diagonal entry at $g$ vanishes. Thus no set of marks contains another. On a random permutation of the $c$ marks each set of size $j$ occurs as an initial segment with probability $`1/\binom cj`$. These events are disjoint. Conversely use distinct middle-sized subsets and for each mark take the rows having it against the columns whose labels lack it. This proves (2). A nonnegative rank-one summand covers a rectangle, so the same lower bound holds on the number of nonnegative summands needed to restore the removed entries across prices. The exact upper assertion in (2) is for support only.

There is also a lower bound without any padding hypothesis. For any supplied pair on these tests suppose a common slack table is reduced entrywise, keeping one row with a price-independent positive multiplier as the only retained profile that can vary with $x$. Keep the certificates fixed. Let $E$ be the resulting nonnegative shortfall, and let $`T_*(x,v)`$ be that row's retained payment. For some $`B_f(v)\ge0`$,
```math
                   E_f(x,v)+T_*(x,v)=H_f(x)+B_f(v).
```
Subtract the retained constant-in-$x$ payments from the original total and evaluate at $y$ to see nonnegativity of $`B_f`$. At a winning $v$ all original payments at $y$ vanish, so $`B_f(v)=0`$. Given $`f\ne g`$, take a displayed word $x$ tight at $g$ but losing at $f$, possible for distinct relative facets. At $`(x,v_g)`$ the star and $`E_g`$ vanish, while $`E_f`$ is positive. This gives the same directed separation of the sets of marks, hence the lower bound (2), without asserting a matching upper bound. If the star multiplier varies but remains strictly positive, the same argument uses only its common zero set.

The classical antichain calculation is included to isolate the cost of correcting all prices at once. This charge by itself recovers only counting order. Small fractional error can hide the charge even though no physical inequalities were removed from the lift.

## Verification and limits

[FractionLoss.lean](FractionLoss.lean) checks the two-section arithmetic, shrinkage estimate, relative comparison, additive repair, mixed cancellation and directed separation. [Exact checks](fraction_loss.py) use the two negative coordinate prices on $`C=Q=[0,1]^2`$, $`R=[0,2]^2`$. For this control the common direction is $`(1,1)`$ and the two separate directions are the coordinate vectors. The coefficients and readings are the selected coordinate indicators and the two input bits respectively. The control uses four direct rows per original square and unreduced simplex lifts on the four- and eight-point lists, hence $`2(4+8)+2=26`$ inequalities per copy of $Z$ and $`4+2\cdot4+2\cdot26=64`$ total. It tests all generating tuples of the two sections with all four old padded vertices, including representations of every new negative vertex. The script checks 7,680 cells and 86,054 pairs of equal-size masks. The lift proof, common choices across prices, cost and asymptotic conclusions are hand arguments. Independent verification is incomplete. Priority is open.

[The absolute comparison at one output](2027-01-01-reading-basis.md) at `bce1a6f6` gives a different guarantee. The [checked payment estimate](../tickets/cv-check-pay/review.md) covers the original absolute error test only. Neither gives an upper bound on simultaneous reuse. No order improvement or exclusion of polynomial cost follows here.

```sh
d=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports
python3 -B "$d/fraction_loss.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/FractionLoss.lean")
```
