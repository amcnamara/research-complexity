# One set of auxiliary preimages at every name

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. For the [registered signed promise](../../../../MODEL.md#the-registered-test) there is a simultaneous redesign at **additive linear cost** with the following properties.

* At every binary input the **entire set** of feasible auxiliary vectors depends only on the decoded array. This includes cancellations and zero. Free corners receive a common answer for each array.
* Choose one such vector per genuine array. All physical slacks then have [fixed linear responses](contrast.md) across different encodings. This holds for all choices of one vector per array.
* One positive decrease works in every Hamming reading. The only multipliers responding to changes between names are local to one digit transition on one edge. Each needs at most **two possible linear parts** on decoding fibers. The [three-name obstruction](contrast.md) rules out reducing this to one on both sides of every product, even with unlimited extra inequalities.

This tests a proposed charge for sharing across blocks. A large response matrix on duplicates can be paid by one layer of digit constraints. The remaining cost on canonical arrays can still be large.

## Input to the construction

Put $w=dJ$, $N=2dw$. Restrict the Hamming table to canonical nonnegative arrays on both lists, with second fields zero. Take **any** nonnegative factorization there

```math
            H_0(z,T)-e=\sum_{i=1}^a A_i(z)B_i(T),\qquad e\gt0.
```

Here $z,T$ denote the single unsigned encodings. Necessarily $`e\le1`$ by the required zero and a forbidden isolated unit edge. The [checked grid comparison](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md) at `60b6b17981fd40c7e2126f7d24a3fea628649d0e` and restriction give $`a\le\sigma\le p`$ for an appropriate input to this construction. No lower bound on $e$ is needed.

Use as auxiliaries $dw$ real digits $u$ and $a$ nonnegative variables $v$. In the canonical system put the free equations, one per canonical forbidden array,

```math
                  H_0(u,T)-e=\sum_i v_i B_i(T).
```

Hamming distance to a binary point means its affine extension in the variable. A genuine $z$ admits $v=A(z)$. A forbidden $T$ cannot have $u=T$.

## Digit constraints

Write the positive and negative raw bits on one edge as $`p_j,n_j`$, starting at the least significant position. In formulas use

```math
 c_0=0,\qquad c_{j+1}=(u_j-p_j+n_j+c_j)/2 .
```

These are affine expressions **substituted out**, never additional coordinates. In particular $`2^j c_j`$ is the difference of the low $j$-bit prefixes of the output and the signed input. Impose the cube bounds on raw bits and $u$, the bounds $`0\le c_j\le1`$ for $`1\le j\lt w`$ and the equation $`c_w=0`$. This equation excludes negative entries once decoding is forced.

For each edge, position $`0\le j\lt w`$ and binary triple $t=(p',n',c')$ let $u',v'$ be the remainder modulo two and borrow of $p'-n'-c'$. Thus $u'-2v'=p'-n'-c'$. Write $h(a,b)$ for $a$ at $b=0$ and $1-a$ at $b=1$. Put $B=w+1$. With

```math
 d_j=h(p_j,p')+h(n_j,n'),\quad C_j=h(c_j,c'),\quad
 U_j=h(u_j,u'),\quad C_{j+1}=h(c_{j+1},v'),
```

impose the single inequality per triple

```math
           P_{jt}=B d_j+(B-j)C_j-U_j-(B-j-1)C_{j+1}\ge0.           \qquad (1)
```

There are eight inequalities per position, shared over all inputs and comparisons. This is a version of [the transition charges](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/fields.md#minimal-signed-cost-and-a-sharp-scale-for-subtracting-the-canonical-distance) with one extra unit reserved for the sign. We use them as actual decoding constraints and group by the opposite transition.

**Exactness on corners.** If the digits and borrows are true, a matching triple has zero charge. Otherwise $`d_j+C_j\ge1`$, and the first two terms cover $1+(B-j-1)$. Thus every true nonnegative decoding satisfies (1). Conversely, at a binary input start from $`c_0=0`$. Given a true incoming borrow, take the matching triple. Its two negative terms are nonpositive and both weights are strictly positive. By the bounds, (1) forces $`u_j=u'`$ and $`c_{j+1}=v'`$, even if the underlying variables were fractional. Continue to the last digit.

Consequently at a nonnegative array every feasible vector is exactly the true $u$ together with any $v$ solving the canonical system at that $u$. For a negative array the set is empty. There is no raw-dependent borrow left in these preimages. For example, on the complete set of encodings of zero choose just $u=0$ and $v=A(0)$. This same choice works under any simultaneous changes of the equal fields.

The total inequality count including the original cube is

```math
             2N+N+2d(w-1)+8dw+a = a+8N-2d .
```

Equations and unbounded fibers are allowed. This works without assuming the original lift had any common choice across encodings. The construction makes a new allowed choice on the free gap.

## The same inequalities fund all readings

For a forbidden string $y$, on each edge use its true triples, including the final borrow if negative. Let $T$ be its low output digits and $`b_y`$ the number of its negative edges. Sum (1) only for these triples. The borrow terms cancel and $`c_w=0`$ on the lifted set. Writing $x$ for the raw input, we obtain an identity modulo equations,

```math
              B H(x,y)-e = \sum_{j,\mathrm{edges}}P_{j,t(y)}
                               + H_0(u,T)+b_y-e .                    \qquad (2)
```

If $`b_y=0`$, the canonical equations pay the last part using the same $a$ physical nonnegativity slacks. If $`b_y\ge1`$, use the cube slacks of $u$ with nonnegative constant $`b_y-e`$. Thus the Hamming inequalities at decrease $e/B$ have simultaneous nonnegative multipliers on one lift. On the chosen preimages this even gives an explicit nonnegative factorization of width at most $a+5N+1$, using $8dw$ transition slots, $2dw$ output bounds, the $a$ core products and one constant. Count every slot once. No splitting by block, input matching, or particular choice of suffix is needed.

Each transition slack is affine in raw bits and canonical output digits with coefficients fixed before the row is chosen. On the other side its coefficient before division is the indicator that the actual triple $`t_y`$ equals a specified $t$. It is identically zero on a fiber with the wrong decoded output parity. At matching parity it is

```math
                   1-\tfrac12 H_3(t_y,t),
```

since two distinct equal-parity triples differ in two places. Here $`H_3`$ counts disagreements of the three bits. The incoming borrow is affine in raw bits plus a decoded function. Therefore the only possible slopes on all decoding fibers are zero and a fixed vector on that edge's prefix. All other multipliers are decoded functions. Transposing the factorization construction with the same local identity gives the corresponding choice of a fixed response on the forbidden side, using the table version of (2) and grouping by row triples instead. The nonlinear dependence in the first construction is essential somewhere by [the contrast proof](contrast.md).

This result still admits the [maximum joint rank](contrast.md#first-test-on-the-actual-strings) of responses even though the auxiliary vector is identical across equivalent names. The physical count gives no polynomial bound unless the core factorization itself is cheap.

## Precision, sources and checks

The new local inequalities can be generated using $`O(w+\log(w+1))`$ bits per coefficient by expanding the prefix expression, or clearing its power-of-two denominator. Listing the local constraints with their prefixes takes $`O(Nw^2)`$ bit work using shifted binary integers and ordinary addition, with polynomial indexing overhead. The output system copies the supplied real factors and shift. It has an equation per canonical forbidden name, reducible to a basis by linear algebra for a finite instance. Neither a polynomial generator for those equations nor any bit bound on supplied real entries is asserted. The new rational scale costs $`O(\log(w+1))`$ additional bits if the original shift is rational. All checks are exact. No approximation is applied to a strict loss or to a tied winner.

[Common.lean](Common.lean) checks the affine prefix identity, local positivity, forcing under bounds, a telescoping step and the negative-entry allowance. The five statements use only `propext`, `Classical.choice` and `Quot.sound` under [the pinned command](contrast.md#checks-and-scope) with `Common.lean`. [common.py](common.py) checks 9,280 local charges, 288 fractional probes, 37,292 ordered full-field comparisons at widths one through four and an indicator changing its response between two decoding fibers. Run `python3 -B common.py`. The all-width construction, joint cost and preimage claim remain hand proofs. The [earlier subtraction calculation](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/fields.md) gives a smaller overhead for a different guarantee. Priority and independent review are open.
