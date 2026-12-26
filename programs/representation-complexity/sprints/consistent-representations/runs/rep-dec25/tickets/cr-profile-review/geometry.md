# One whole-word budget for the plane distance

Independent CHECK of [distance (10)–(11)](https://github.com/amcnamara/research-complexity/blob/285da5eeba7da651a4e5906768f022721da355f6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-plane-gap/distance.md). I use a TV dual objective directly and reconstruct the finite score polytope by cutting a pyramid over a cube. This gives an alternative to classifying supports by size and then completing a subprobability to one plane mixture.

## Control for the first adverse test

On $`G=\mathbb F_2^3`$ let $`\chi_a(i)=(-1)^{a\cdot i}`$. The fourteen plane laws have nonconstant character means equal to the signed unit vectors of $`\mathbb R^7`$. In these coordinates the hull has inequalities $`\sum_i p_i f(i)\le1`$ for the 128 signed sums $`f=\sum_{a\ne0}s_a\chi_a`$ with $`s_a\in\{-1,1\}`$. This is the [earlier Fourier comparison](https://github.com/amcnamara/research-complexity/blob/a054637fda21dee90c37630e3d1e8b8c4787d0d3/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/reports/2026-12-26-070558-planes.md#all-the-signs-of-the-fourier-transform). Dividing a violation by $`\max f-\min f`$ gives a necessary TV cost. Taking the maximum of those costs can miss half the answer.

In binary cell order take the full-support profile

```math
 p=(12,11,10,4,9,3,2,1)/52,\qquad S=\{000,001,010,100\}.
```

The largest individual cost is $`3/104`$ by enumeration in [projection.py](projection.py). But $`p(S)=42/52`$ and every plane gives $S$ at most $`3/4`$, so $`d_1\ge3/52`$. For each $`i\in S`$, the three other elements of $S$ together with $`i+111`$ form a plane. Mix their uniform laws with weights $`(7,11,15,19)/52`$ in the displayed order. Every mass on $S$ decreases by $`3/208`$ from $p$, and every mass off $S$ increases by the same amount. Hence $`d_1=3/52`$. This tests a shortcut in converting inequalities to distance.

## Reconstruction with exact cuts

Write $`\pi(x)`$ for the three negative-count parities of a word of $`3n`$ signs in three equal blocks, and $`b_n=2^{-n}\binom{n}{\lfloor n/2\rfloor}`$. For a vector $w$ write $`w(H)=\sum_{i\in H} w_i`$. The desired set of scores is

```math
 \mathcal W=\{w\ge0:w(H)\le4\ \text{for every plane }H\}.
```

Temporarily replace nonnegativity by $`w(G)\ge0`$. Put $`m=w(G)/8`$, $`z_a=\sum_i w_i\chi_a(i)/8`$ for nonzero $a$. The two complementary plane bounds in direction $a$ become $`m\pm z_a\le1`$. Thus $`0\le m\le1`$ and $`|z_a|\le1-m`$. By character inversion this is a pyramid with apex the all-ones vector and base vertices exactly the 128 signed sums above.

The exact check in `reconstruct` intersects this pyramid with the eight coordinate halfspaces in binary order. Every new vertex is a retained vertex or a crossing of an old edge with the new boundary. Indeed the minimal old face through a new point must have dimension at most one, or some segment through that point in the face would lie on the cutting hyperplane. For two distinct vertices, the smallest common face is obtained by imposing their shared tight inequalities. Their midpoint satisfies all others strictly. This face is an edge exactly when its only vertices are those two. The code intersects the vertex sets of the shared equalities to decide this property, then interpolates with rational arithmetic. The counts are

```math
 129,\ 269,\ 269,\ 243,\ 217,\ 195,\ 177,\ 172,\ 186.
```

The following table is the full output by type. Use $`z\in H`$, $`T=H\setminus\{z\}`$, $`O=G\setminus H`$ and any nonplanar four-set $S$. The last column bounds $`w\cdot A-F_G`$ in units of $Mt$ with $F$ the full cell masses of one weighted component and $A$ the cell masses after clipping each word at $t$. Here $`M=\binom{n}{\lfloor n/2\rfloor}^3\sqrt{3n-1}`$.

| Score | Count | Upper coefficient |
|---|---:|---:|
| Dominated by ones | 10 | 0 |
| $`4e_i`$ | 8 | 3 |
| $`(4/3)1_S`$ | 56 | $`4/3`$ |
| $`2e_z+1_O`$ | 56 | 1 |
| $`(4/3)1_T+(2/3)1_O`$ | 56 | $`4/3`$ |

The score comparison uses $`A_i\le F_i`$ and the following inequalities.

* The [quarter estimate](https://github.com/amcnamara/research-complexity/blob/da940943257207aec5d2839e593d6920dd0b27ca/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-thresholds/review.md) gives $`3A_i\le F_G-F_i+3Mt`$. This yields the largest coefficient, three.
* [The one-hit estimate](https://github.com/amcnamara/research-complexity/blob/3e970fc405e8397cbd53cce90adff2374b70e265/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-four-cells/lower.md) gives $`A_z-F_T\le Mt`$, sufficient for the five-cell row. For a nonplane $S$, use the plane through each of its points missing the other three. Each outside cell occurs in three tests, as checked for each of the 56 supports. Thus $`A_S-3F_{G\setminus S}\le4Mt`$. Subtracting $`F_S-A_S`$ after division by three yields the four-cell row.
* The [reverse comparison](https://github.com/amcnamara/research-complexity/blob/285da5eeba7da651a4e5906768f022721da355f6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-plane-gap/reverse.md#what-to-clip) gives $`2A_T-F_G-2F_z\le4Mt`$. Three times the last row's excess is at most this left side since $`A_T+A_O\le F_T+F_O`$. The charge on the entire component, including overshoots inside $T$, is essential to this calculation.

Consequently $`w\cdot A\le F_G+3Mt`$ over the entire polytope. The vertex enumeration here is an exact finite check. The pinned support classification gives a hand proof of the same list.

## Direct TV dual

Let $`\mathcal A_1`$ be the hull of plane laws and $`c(v)=\max_H v(H)/4`$. Then

```math
 d_1=\max_{0\le v\le1}\big(v\cdot p-c(v)\big).
```

Any such test is bounded by TV against each law in the hull. Conversely, if $`0\le r\lt d_1`$, the hull is disjoint from $p$ plus the compact ball of signed vectors of total zero and one-norm at most $`2r`$. Take a closest pair in Euclidean distance between these convex compact sets. Their nonzero difference, oriented toward the ball, separates strictly by differentiation along segments. Subtract its minimum coordinate and divide by its range, positive because constant vectors cannot separate two sets of equal total mass. The resulting test $v$ has minimum over the translated ball equal to $`v\cdot p-r`$, by transferring $r$ between extreme coordinates. Thus $`v\cdot p-c(v)\gt r`$. This proves the identity, including zero distance by the zero test.

For such a test, $`v/c(v)\in\mathcal W`$ unless $`v=0`$, which is trivial. Use $`\rho=\max_i p_i`$, $`t=8\rho\,2^{-3n}`$ and write the single proposed mixture as $`Q=\sum_{j=1}^K f_j`$, incorporating probabilities into the weights. Every target word has mass at most $t$. Each label's clipped test sum is bounded by $`c(v)(\sum_x f_j(x)+3Mt)`$. For each word $x$,

```math
 v_{\pi(x)}P(x)\le P(x)-\min(P(x),Q(x))
       +\sum_j v_{\pi(x)}\min(f_j(x),t).
```

Indeed $`0\le v_i\le1`$ and the sum of clipped terms before weighting covers the overlap. The first difference sums to TV **once**, even when the approximation varies inside a cell. Summing, subtracting $`c(v)`$ and using $`c(v)\le1`$ gives

```math
 d_1\le\epsilon+3KMt
       =\epsilon+24K\rho\, b_n^3\sqrt{3n-1}.
```

Zero weights and component limits are admitted by continuity. [ProfileCheck.one_budget](ProfileCheck.lean) verifies the finite-sum step given the per-label estimate. No part requires $p$ or the tolerance to be fixed across lengths.

## Independent optimization replay

Run `python3 -B -W error projection.py` here. The script also solves two rational linear programs. It maximizes overlap with plane mixtures directly, then checks the resulting test and primal law agree. For partial overlap it minimizes the total mass of plane laws needed to dominate that vector by solving the dual score problem and extracting the covering weights. Both programs check nonnegativity, all constraints and equal primal and dual values. Domination prices agree with the maximum over the reconstructed vertices.

Across 106 profiles the individual character tests were strictly weaker in 17 cases. All 424 domination checks passed, including zeros, equalities and repeated active constraints. These finite tests supplement the dual argument.
