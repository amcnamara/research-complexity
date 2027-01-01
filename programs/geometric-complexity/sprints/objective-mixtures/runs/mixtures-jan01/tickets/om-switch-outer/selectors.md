# One squared-distance table for all marked gate faces

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · [direct mixtures and model limits](menu.md#model-and-first-adverse-tests) · author criterion at the [fixed uncentered comparison body](gates.md). The [planar prefix tests](secants.md) have different necessary and sufficient versions. This variant covers **all** the marked faces simultaneously. It has an exact extra condition on the column factors. Ties can occur in any positions.

## 1. Statement

Let $a$ be the least intermediate lift cost in the question. Use the [gate cube](gates.md#1-exact-cost-on-gate-choices) with $g$ gates. For each required vertex fix one binary gate pattern $z$ once and for all. For each marked facet $u$, let $`F_u`$ be the set of gates with a unique maximizing branch there, and $`b_{ui}`$ that branch at $`i\in F_u`$. Encode the face by $`a_{ui}=1+b_{ui}`$ on $`F_u`$ and zero elsewhere. The distance to this face in the cube at a retained pattern is

```math
             M(u,z)=\sum_{i\in F_u}\mathbf1_{z_i\ne b_{ui}}\gt0 .
```

This uses the same admissibility premise on the supplied comparison geometry as [the exposed list](../../reports/2027-01-01-exposed-list.md). Below we need only the gate incidence and positivity. The comparison count is polynomial under the stated premise.

Index gates from zero through $g-1$. Put $`l_i=5^i`$. Attach to each pattern **all** selectors $`t\in\{0,1\}^g`$. They specify which gates to inspect and have no effect on the target or the actual prices. Form one table

```math
 c_u=\sum_i l_i a_{ui},\qquad
 x(z,t)=\sum_i l_i t_i(1+z_i),\qquad
 D(u,z,t)=(x(z,t)-c_u)^2.                                           \qquad (1)
```

Let $b$ be the least number of nonnegative products in

```math
   D(u,z,t)-\epsilon=\sum_{\nu=1}^b U_{u\nu}\,V_\nu(z,t|_{S_\nu}),
   \qquad \epsilon\gt0,\qquad |S_\nu|\le2 .                           \qquad (2)
```

Each $`S_\nu`$ is fixed for that product. Dependence on the entire required pattern is free. The same products and shift must serve every selector and every mark. Both $D$ and its shifted version have ordinary rank at most three by expansion. Write $`P=\binom g2`$.

**Claim.** For unrestricted intermediate bodies with one common dilation,

```math
                  b\le a+9g+9P+1,\qquad
                  a\le4b+6g+4P .                                    \qquad (3)
```

Thus the polynomial decision is equivalent to polynomial width in (2), including its restriction on the selector arguments. The restriction has been obtained from an arbitrary successful lift. A negative result on (2) at every positive shift would therefore apply even to redesigned lifts with free equations and unbounded fibers. No lower bound on ordinary unrestricted nonnegative rank after shifting is needed for that implication.

## 2. From any intermediate body to the table

The [gate transfer](gates.md#1-exact-cost-on-gate-choices) gives a cube lift of cost at most $a+6g$ retaining all chosen patterns and avoiding every forbidden face. Each sum of affine mismatch coordinates at a mark has strictly positive minimum. Subtract a common positive $`\epsilon`$. Supporting multipliers and one constant give a nonnegative factorization of $`M-\epsilon`$ of width at most $a+6g+1$ with no selector dependence.

For a single entry write $`d_i=t_i(1+z_i)-a_{ui}`$ and let $`m_i`$ be the corresponding mismatch indicator, zero off $`F_u`$. Since $`l_i=1+4\sum_{j\lt i}l_j`$,

```math
 D-M=\sum_i(l_i d_i^2-m_i)
      +\sum_{j\lt i}2l_i l_j(2d_i^2+d_i d_j).                        \qquad (4)
```

Every displayed summand is nonnegative. If $`m_i=1`$ then even a selector omitting gate $i$ leaves a nonzero integer difference at that digit. In the second sum $`|d_j|\le2`$ and $`d_i`$ is integral, so $`2d_i^2\ge|d_i d_j|`$. In particular $D$ is positive. For each single summand split rows by the three possibilities for $`a_{ui}`$ and use their indicators as row factors. Its column factors see only $`t_i`$ in addition to $z$. For each pair split by the nine ordered digit pairs. This costs $3g+9P$ products. Adding the shifted mismatch payment proves the first inequality in (3). This argument is independent of the sizes of the margins.

## 3. From the table to one common lift

For each product use one nonnegative variable $`v_{\nu,\eta}`$ per assignment $`\eta`$ to $`S_\nu`$. Use a common fractional pattern $`p\in[0,1]^g`$ and variables $`w_{ij}`$ for unordered pairs with

```math
              0\le w_{ij},\qquad w_{ij}\le p_i,\quad w_{ij}\le p_j,
                    \qquad p_i+p_j-1\le w_{ij}.
```

For each selector put $`L_i=l_i t_i`$ and use the affine expressions

```math
 \begin{aligned}
 X_t&=\sum_i L_i(1+p_i),\\[0pt]
 Y_t&=\sum_i L_i^2(1+3p_i)+
              \sum_{j\lt i}2L_iL_j(1+p_i+p_j+w_{ij}).
 \end{aligned}
```

Impose **equations only** for every mark and selector,

```math
 Y_t-2c_u X_t+c_u^2-\epsilon
            =\sum_\nu U_{u\nu}\,v_{\nu,t|_{S_\nu}}.                   \qquad (5)
```

The variables are shared across all these equations. This is a finite system and even a basis of the augmented rows suffices. A chosen pattern has the lift $`p=z`$, $`w_{ij}=z_i z_j`$ and its factors from (2), since $`(1+z_i)^2=1+3z_i`$.

Suppose a feasible $p$ touches a forbidden face. Choose $`t=\mathbf1_{F_u}`$. The inspected coordinates are binary and equal the required branches. Every pair with both members inspected has $`w_{ij}=p_ip_j`$ by its four inequalities. All other pair terms have zero coefficient. Thus $`X_t=c_u`$ and $`Y_t=c_u^2`$, contradicting (5) by strict positivity of $`\epsilon`$. This uses no integrality on any tied gate. It also explains why just dropping the uninspected bits in a list of corner tests would be insufficient.

The cube lift costs at most $`4b+2g+4P`$. The [reverse transfer](gates.md#1-exact-cost-on-gate-choices) adds at most $4g$. It gives one compact intermediate body inside $H$ retaining the whole list while avoiding every marked facet at **every** point. Choose the single finite dilation by the minimum facet slacks. Closure of strict exposure regions gives support equality on the direct simplex. The [outer slack payment](trace.md#5-one-lift-and-all-its-costs) covers every word, tie, losing vertex and actual deficit with the same width at most $2g$ after this scaling.

## 4. What the selector restriction costs

There is a sharp elementary reason to permit two inspected positions. Suppose there is a row and a column pattern. At any fixed $z$, vary just $`t_i,t_j`$. The mixed difference in the four values of $`D-\epsilon`$, with signs $+,-,-,+$, is

```math
                         2l_i l_j(1+z_i)(1+z_j)\gt0.                 \qquad (6)
```

Any factor independent of either argument contributes zero. Consequently (2) needs a product dedicated to each pair. It is impossible with one selector argument per product for $`g\ge2`$. In fact when $`P\gt0`$ the kernel of the matrix $U$ in (2) has dimension at least $P-1$. For each pair divide the mixed difference vector of the column factors by (6). These $P$ vectors map to the same all-ones vector under $U$. They are independent since their supports are disjoint and they are nonzero. Their differences from one fixed vector give the claim. This is a constraint on the auxiliary table only.

For larger fixed argument sets the reverse cost $4b$ in (3) can be replaced by $`\sum_\nu 2^{|S_\nu|}`$. In particular logarithmically many selector arguments per product still give a polynomial implication for polynomial width. The argument also works if each column factor as a function of $t$ at fixed $z$ is a nonnegative sum of functions of pairs of selector bits. Group by the pair and split once per pair, allowing empty and singleton sets too. This costs at most $`1+g+P`$ times the width even when the contributing pairs vary with $z$.

One may instead allow each factor's selector function to lie in a **given polyhedral cone of nonnegative functions** on the selector cube. Use one variable function in each cone in (5), charging the sum of their lift costs. The rest of the argument is unchanged. The coordinate cones in (2) are examples. Merely knowing that each function takes nonnegative values, with all its values supplied in separate slots, could cost $`2^g`$ inequalities per product.

Thus the [conditional bound](charges.md) also holds on the width in (2) up to the stated polynomial addition. The first missing implication is a polynomial width for these simultaneous selector functions or a superpolynomial obstruction to such a representation. Ordinary rank three alone does not supply either conclusion.

## 5. Comparison and verification

This uses [support replacement and the marked-facet test](../../reports/2027-01-01-facet-shrink.md) at `e9ff5e8c0`, [the gate comparison](gates.md) at `a08e058cc` and the distance comparison in [secants.md](secants.md) at `f87f94164` for context. The direct proof of (3) uses no claim about optimal spacing. Compare [Hrubeš on squared distances, Section 4](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=6) and [on shifted Hamming cuts, Proposition 3.1](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=11). The new condition here is simultaneous dependence on the selected gates of the fixed comparison faces. The [literature coverage](secants.md#5-attribution-and-checks) leaves priority open.

[Exact fixtures](selectors.py) through four gates checked (4) on 17,940 allowed entries and verified contact on 340 forbidden entries with their own selectors. There were 1,214 entries with a free gate at the face's own selector. Further checks covered 7,810 forced moments with fractional omitted gates through five gates and 8,064 mixed differences. [Selectors.lean](Selectors.lean) verifies the two scalar signs, geometric tail and the whole finite expansion of the square, forced pair product, its use in a moment and the mixed difference. Its seven trust-zero reports used only `propext`, `Classical.choice` and `Quot.sound`. The conversion between representations, the rank and nullity counts and the physical transfer are hand arguments. No independent review of this criterion.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer
python3 -B "$d/selectors.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Selectors.lean")
```
