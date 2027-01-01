# Exact product with one long list and a sharp common parameter

SQUARE · [transfer](../../../../SPRINT.md#two-independent-receiving-tests) · 1 January 2027 · candidate

This is a sufficient local condition for an unchanged product of $k$ factors. It improves the reserve $`64k^4`$ of the [earlier product rule](https://github.com/amcnamara/research-complexity/blob/776178a1a49ddb858ffdd5b81be26f39777dfe18/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-multiply/product.md) to order $`k^2`$ and identifies the exact threshold for a specified class of formulas. The redesign blocks simultaneous composition above the dimension of the short local features on any two factors, even after an arbitrary linear output change. The price of finding those features is separate.

## Hypothesis

On each of $`k\ge2`$ disjoint original factors, assume

```math
 f_i=A_i-B_i,\qquad
 Y_i=R B_i,\qquad C_i=A_i-R B_i,\qquad R\gt1 .
 \qquad (1)
```

Here $`A_i`$ and $`B_i`$ are sums of real squares of linear combinations of the **same** $`d_i`$ scalar functions on block $i$. Require $`C_i`$ to be an explicit sum of at most $M$ real squares. The local functions and the long list must share a tree on that block. Let $E$ bound the edge cost per scalar, $`d=\max_i d_i`$. The functions may have arbitrary signs. One can take the concatenated short lists as features. Zero lists are allowed. A pointwise inequality alone supplies no cheap circuit for the $`C_i`$ list.

Use a common ordinary factor at parameter $u$,

```math
 L_i(u)=Y_i+u C_i=uA_i+(1-u)R B_i,\qquad 0\le u\le1.
```

It has at most $`d_i`$ squares in the same features by positive semidefinite factorization. In a term, one ordinary factor may be replaced by its long list $`C_i`$.

## Exact threshold

Write $`k=2r+\alpha`$ with $`\alpha\in\{0,1\}`$. Let $`\theta`$ be the largest zero of the degree $r$ orthogonal polynomial on $`[0,1]`$ for weight $`v^\alpha`$. Set

```math
 R_*=\frac1{1-\theta},\qquad D_0=r(r+\alpha+1).
 \qquad (2)
```

For $`R\ge R_*`$ there is a positive identity with at most $`1+k(r+\alpha)`$ terms of the above type for $`\prod_i f_i`$. Conversely any **symbolic** identity with nonnegative coefficients using ordinary products with one common parameter per term and at most one replacement by $`C_i`$ requires $`R\ge R_*`$, regardless of term count. One has

```math
 \frac{D_0}{2}\le R_*\le D_0 .
```

**Construction.** Write $`x=R/(R-1)`$ and $`F(u)=\prod_i L_i(u)`$. Then $`F(x)=x^k\prod_i f_i`$. Use the $r$ zeros and also the left endpoint zero if $`\alpha=1`$ as quadrature nodes $`v_l`$ on $`[0,1]`$. Their weights $`w_l`$ integrate degree through $`k-1`$ against ordinary Lebesgue measure. These are [Gaussian quadrature](https://dlmf.nist.gov/3.5#v) and [left Radau quadrature, Gautschi (1.1)–(1.2)](https://www.cs.purdue.edu/homes/wxg/selected_works/section_08/164.pdf#page=1).

For completeness, let $P$ be the orthogonal polynomial. It has $r$ distinct interior roots, since otherwise the product of the linear factors at the interior sign changes would have smaller degree, with product against $P$ of constant sign and nonzero integral under the weight. Divide the integrand by $`v^\alpha P(v)`$. The quotient has degree at most $`r-1`$, so the multiple integrates to zero. The remainder is interpolated on the nodes. The weights are positive by exactness on the squares of the cardinal polynomials, of degree at most $`2(r+\alpha-1)\le k-1`$.

Now apply this rule to $`F'(xv)`$. The resulting identity is

```math
 x^k\prod_i f_i
 =\prod_i Y_i+x\sum_l w_l\sum_i C_i
       \prod_{j\ne i} L_j(xv_l).
 \qquad (3)
```

The largest ordinary parameter $`x\theta`$ is at most one precisely under (2). This is exact polynomial integration. There is no error tolerance and no selection of nodes from the observed input.

**Necessity in this class.** If an identity holds symbolically in independent $`Y_i,C_i`$, average its terms over permutations of the factors. This writes $`F(x)`$ as a nonnegative combination of $`F(u)`$ and $`F'(u)`$ at points of $`[0,1]`$. Indeed the distinguished site becomes uniform. The resulting linear functional identity holds on every polynomial of degree up to $k$, since products of affine functions include the monomials. If $`x\theta\gt 1`$, take the primitive $Q$ starting at zero of

```math
 Q'(u)=(1-u)u^\alpha
   \prod_{\substack{v_l\ne0\\ v_l\lt\theta}} (u-xv_l)^2 .
```

On $`[0,1]`$ both $Q$ and $`Q'`$ are nonnegative. The same exact quadrature for $`Q(x)`$ sees only the last node and gives a strictly negative value. This contradiction proves necessity. It does not cover different parameters at different ordinary sites in the same term, additional types of correction, or arbitrary redesigns of the Boolean factors.

**Scale.** Choose the polynomial normalized at one,

```math
 P(v)=\frac{1}{r!\,v^\alpha}
 \frac{d^r}{dv^r}\big[v^{r+\alpha}(v-1)^r\big].
```

Integration by parts $r$ times proves orthogonality. Expanding at one gives $`P(1)=1`$, $`P'(1)=D_0`$ and $`P''(1)=D_0(r-1)(r+\alpha+2)/2`$. For the reciprocals $`h_j=(1-v_j)^{-1}`$ on just the $r$ roots, logarithmic differentiation yields $`\sum_j h_j=D_0`$ and $`\sum_j h_j^2=D_0^2-P''(1)`$. Their maximum lies between the ratio of these two moments and $`D_0`$. This proves the bounds, including $`r=1`$.

## If ordinary sites may choose independently

The **symbolic** threshold drops to $`R=k`$ if ordinary sites can use different parameters within one term and there is no term budget. The lower bound is the [earlier derivative test](https://github.com/amcnamara/research-complexity/blob/776178a1a49ddb858ffdd5b81be26f39777dfe18/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-multiply/product.md#why-some-reserve-matters). Put $`A_i=1`$, $`B_i=z`$. In each product the derivative at zero is at least $`-R`$ times its value at zero, since all ordinary factors have nonnegative constant and linear coefficients. Summing and testing $`(1-z)^k`$ requires $`R\ge k`$.

For sufficiency let $`P_J=\prod_{j\in J} B_j\prod_{j\notin J} A_j`$. For every odd set $J$ choose $`i=\min J`$ and take the single nonnegative product

```math
 \frac1R C_i\prod_{j\in J\setminus\{i\}}B_j\prod_{j\notin J}A_j
 =\frac1R P_{J\setminus\{i\}}-P_J .
```

Here $A_i$ and $B_i$ are ordinary endpoint choices up to positive scaling. Every odd monomial now has its desired coefficient. Each even set receives at most $`k/R`$, since it has at most $k$ one-element enlargements. Add the missing nonnegative multiples of the even products to reach one on each. This proves the exact expansion. It uses at most $`2^k`$ terms and the same feature kernels as (3). Its displayed edge guarantee is polynomial for logarithmically many factors at polynomial local costs and logarithmic feature dimension. The cost of achieving linear reserve with polynomially many terms for arbitrary $k$ is left open.

## Circuit and obstruction

Use the [explicit edge convention](https://github.com/amcnamara/research-complexity/blob/53fe687748feab72029df70c98ab5ecc5ab58c3d/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-scope/scope.md#edges-and-sharing). For $`d=1`$ take register dimension $`D=1`$. Otherwise $`D=2^{1+\lfloor(d-1)/2\rfloor}`$ suffices. We need matrices $`T(a)`$ linear in $`a\in\mathbb R^d`$ with $`T(a)^\top T(a)=\|a\|^2 I_D`$. Here is the standard Clifford construction, included to specify its cost.

Set $`h=\lfloor(d-1)/2\rfloor`$. On $h$ binary complex tensor sites use $`Z=\mathrm{diag}(1,-1)`$, $X$ the coordinate swap and $`Y=\mathrm i XZ`$. For each site take the two matrices having $Z$ on all earlier sites, $X$ or $Y$ there and identity on later sites. Include also the all-$Z$ matrix, interpreted as one for zero sites. These $`2h+1`$ Hermitian involutions anticommute pairwise, by the first differing active site. Multiply by $`\mathrm i`$ and take real coordinates to obtain skew orthogonal matrices. Use any $`d-1`$ of them together with identity as coefficients of $`T(a)`$. Cross terms cancel. All coefficient matrices are signed permutations. For comparison see [the earlier matrix compiler](https://github.com/amcnamara/research-complexity/blob/920affd4871ad26e48b977431fb8a757bc85bc3e/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-build/lift.md).

For each product in (3) start from a unit vector and apply the matrices of the ordinary sites in order with zero padding. At an exceptional site use a scalar times identity, one version for each long-list coordinate. Keep the terminal coordinates and scale by the positive square roots of the coefficients, including $`x^{-k}`$. The squared norm sums to the unchanged product. Use one chain tree joining the block trees, with the same order even at the exceptional site. The first site initializes a column, all later joins multiply disjoint scopes. For later sites a row needs at most $d$ products and a sum. A gate at an earlier join can be shared at all later uses. The short local linear combinations cost at most $`O(d^2)`$ per block. With $`J=1+k(r+\alpha)M`$ this gives

```math
 \text{outputs}\le JD,\qquad
 H=O(kd(E+D+d+1)),\qquad
 \text{compiled edges}\le O(JD(H+1)^2).
 \qquad (4)
```

Here $H$ bounds amplitude edges for one complete register, including the local features. Even rebuilding each output separately pays the last bound, including the final sum. Joint ranks on the same tree are at most $`O(J(H+D))`$ by cutting at each scope and spanning by the corresponding gates. All costs are polynomial for polynomial $`M,E`$ and logarithmic $d$ in the budget.

For each block extend the vector of its $`d_i`$ features linearly from the free real space on its words. In **every** term the entire amplitude factors through that vector on all but at most one site. Thus two local inputs in their respective feature kernels force zero in every coordinate, before and after any linear output map. Under the [synthetic test and lift from the row quotient](https://github.com/amcnamara/research-complexity/blob/1304eb80ae711d28e13fec8c75d2f72d2370dd2e/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-square-map/kernels.md#order-of-operations), each proposed dimension $`q_i\gt d_i`$ supplies such a nonzero local input by rank-nullity. A norm composition on two oversized factors would have to be positive on a tuple with these inputs and every other input nonzero. This is impossible. The argument permits any basis and any local subspace after the readout, with no observed-exterior constraints on synthetic inputs.

## Verification

[Lean](Reserve.lean) checks the degree bound, the derivative expansion on a finite set, the product identity given exact derivative quadrature, the target scaling and the last-node sign step. Only `propext`, `Classical.choice` and `Quot.sound` occur in the reports. [Rational replay](reserve.py) works modulo the node polynomial for $`2\le k\le18`$. It checks 170 monomials, 51 products and a negative quartic test at $`k=R=4`$ with value $`-7/324`$. The independent endpoint expansion is checked on 32,764 coefficients through 14 factors. General quadrature, necessity, the compiler and its costs are hand arguments. Priority and independent verification remain open.
