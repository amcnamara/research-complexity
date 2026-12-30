# Two price budgets on the same four columns

Use the [mixed grid](../common-zero-columns/grid.md) and [weighted tests (18)–(20)](../common-zero-columns/payments.md) at `9bc3d91b6bd208b052e71659a319eaf1ab943443`. This note specifies the rows needed here. The next [count](packing.md) uses many such comparisons with one common starting price. All measures below use physical products, so inverse scalings of factors have no effect.

## Which columns are fixed

Write $`C_n`$ for the convex hull of the $n$ binary singles and their unordered pair products, $`D=n(n+1)/2`$. For any nonempty real polytopes with $`C_n+Q=R`$ use

```math
 S_w(z)=h_R(w)-w\cdot z=\sum_{s=1}^b F_s(w) Z_s(z),\qquad F_s,Z_s\ge0.       \qquad (1)
```

Here $h$ denotes support. Use all prices and one column for each distinct sum of a word point and a point of $Q$, even when several decompositions exist. A positive lift with $b$ inequalities gives (1) by choosing one preimage per sum and optimal dual multipliers per price. Allow free equations, unbounded fibers and arbitrary replacement of both terms and all factors. There is no bound on $Q$.

After the [outer restrictions](../common-zero-columns/overlap.md#the-layout) fix the original selector and all short lengths on the base of the one-edge join. Keep $r$ ordinary lengths $l$ and $p$ reference lengths $`d_h`$ of the long chain. The indicator of a length is a difference of successive prefix bits with the two constant ends appended. Its product with a free bit is an affine reading of moments. Keep $p$ free anchor bits $U$ and $q$ free items $Y$. The test prices keep both endpoints. On the base take any tag array $`\mu\in[p]^{r\times q}`$, weights $`1/2\lt X_{aj}\lt3/2`$ and

```math
 H_j(k)=\sum_{a\le k}X_{aj},\qquad
 A_l(k)=\sum_j[H_j(k)-H_j(\mu_{lj})]_+ .
```

On ordinary length $l$ the last score at an anchor prefix of length $h$ is

```math
 \sum_j (H_j(h)-H_j(\mu_{lj}))Y_j-A_l(h).
```

Use $`\sum_a X_{aj}U_a`$ for $`H_j(h)`$ and the sum of successive increments of $`A_l`$ times the anchor bits for $`A_l(h)`$. At $`d_h`$ use tags $h$ for all items, omit the $`A_l`$ term and penalize each mismatch with prefix $h$. In every category penalize every missing anchor predecessor. Each penalty is $2pq+1$, larger than any possible gain. Thus all maxima are zero. The only pair terms among free bits are common to all categories. The independent prices $X$ on all anchor and item pairs remain available. Other prices of the original ambient identity are unrestricted. Earlier strict losses are preserved on both sides by taking a sufficiently small positive final step. Divide each row of (1) by its own step when using these scores.

Fix two such refinements on the same grid with a common maximizing $v$ of $Q$. Use prefix $h$ and one item $j$. Assume the other items have a common optimal choice at ordinary length $l$ at that prefix. Use these items at $`d_h`$ too. Write $`z_{l1},z_{l0},z_{d1},z_{d0}`$ for these four actual words translated by $v$, the last index giving item $j$. Set

```math
 u=Z(z_{l1})-Z(z_{l0})-Z(z_{d1})+Z(z_{d0}).                         \qquad (2)
```

The two normalized positive rows $`f,g`$ have signed values $a=f u$ and $`a'=g u`$ given respectively by $`H_j(\mu_{lj})-H_j(h)`$ with each row's own data. In either row the four slacks are exactly $`[a]_+,[-a]_+,0,0`$ using that row's value. If a fixed translate loses, the four entries acquire the same extra deficit. The alternating identity survives that operation but the following absolute identity need not.

## Exact cost of a residual

For every $s$ with $`f_s\gt0`$, the three winning entries have zero column coordinate by (1). At a tie all four do. Thus $`f_s u_s`$ has the weak sign of $a$ and $`\sum_s f_s |u_s|=|a|`$. The same applies to $g$. Whenever $`a a'\le0`$, no slot positive at both rows can pay on (2). In particular if an item coefficient vanishes in one row, even a large payment in the other must come entirely from slots with zero price in the tied row. A zero factor coefficient in one row imposes no separate cap on its value in the other.

For any scale $`\theta\ge0`$, keep the same $u$ and define

```math
 O_\theta=\sum_s\min(f_s,\theta g_s)|u_s|,\qquad
 L_\theta=\sum_s|f_s-\theta g_s|\,|u_s|.
```

Then

```math
 L_\theta+2O_\theta=|a|+\theta |a'|,\qquad
 L_\theta\ge |a-\theta a'|,\qquad
 O_\theta\le \frac{|a|+\theta|a'|-|a-\theta a'|}{2}.                 \qquad (3)
```

The first identity adds the scalar minimum formula, the second is the triangle inequality. The last bound is zero for opposite signs and the smaller budget for equal signs. It includes arbitrary fractional splitting. Cloning a slot and dividing its price in the same proportions at both rows preserves both quantities. Dividing it in different proportions can increase $`L_\theta`$ and decrease $`O_\theta`$, even at unchanged total payment. Consolidate proportional columns first if desired. All bounds apply anew to the consolidated table. For instance a unit paid in both rows can be moved to two identical columns, one used only by each row. At scale one the residual changes from zero to two.

For nonzero equal signs the overlap at the scale matching the totals has a probability interpretation. Each normalized payment vector $`f_s |u_s|/|a|`$ and $`g_s |u_s|/|a'|`$ sums to one. Their common mass is one minus total variation distance. Matching totals kills the signed sum of the residual. It need not kill its absolute mass. No control of arbitrary signed multipliers introduced **after** taking row spans is inferred just from positivity.

## A sharp comparison for two preassigned prices

For a fixed pair and fixed $`\theta\gt0`$ one can attain equality in the last two bounds of (3) simultaneously on **every** test satisfying the hypotheses, by adding just three inequalities to the given positive lift. On its existing visible output $z$ add a variable $m$ and

```math
 0\le m,\qquad m\le S_f(z),\qquad m\le\theta S_g(z),                 \qquad (4)
```

where the right sides are the normalized affine slacks. The projection is unchanged. Choose $m$ equal to the minimum once per output. Use the first and second slacks for $f$ and the first and third divided by $`\theta`$ for $g$. Keep all other rows of the old product. When the nonzero signs agree only one of the four columns can lose, so the minimum at this column pays the full smaller amount. For opposite signs each minimum vanishes. The all-zero cases follow as well. When the two price vectors coincide use the identical original row and the conclusion is immediate.

This operation leaves every support and every tied face unchanged. Its cost is per preassigned pair. The [simultaneous estimate](packing.md) keeps the representation fixed before choosing the price pair.
