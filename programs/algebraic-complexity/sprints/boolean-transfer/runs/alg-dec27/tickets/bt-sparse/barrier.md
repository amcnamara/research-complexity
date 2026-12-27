# What a bounded strip computation must transmit

**GRID · formal · structural obstruction.** Use the [grid, field, domain and cost of (1)](circuit.md). Write $D$ for the output degree after cancellation. No bound is imposed on intermediate degrees. We prove a tradeoff for sums of products supported on narrow bands. The bands may overlap, change from summand to summand and run in both directions within the same product. The proof needs a quantitative restriction on the information carried by a shared table. We state it on the computed functions, so sharing gates is allowed throughout.

## Interface and claim

Fix an integer $`L\ge1`$. Each factor may see any collection of whole vertex tables contained in at most $`L+1`$ consecutive rows **or** at most $`L+1`$ consecutive columns. Consider circuits whose Boolean function on **all** inputs has the expression

```math
 P(X)=\bigoplus_{\nu} \lambda_\nu
       \left(\prod_j f_{\nu j}(X)\right),
 \qquad R=\sum_\nu [F_\nu:\mathbb F_2] .
 \qquad (4)
```

All sums and products are finite. Take $`c\ge0`$. The factors in a summand take values in one finite extension $`F_\nu`$ of $`\mathbb F_2`$ and $`\lambda_\nu:F_\nu\to\mathbb F_2`$ is linear over the base field. Each summand may use its own bands. The factor functions can be arbitrary within their bands. Correctness is required only on the promise. Expression (4) must describe the actual circuit also **off** the promise. The only polynomial degree used below is that of the final binary circuit.

For a function of several tables its rank at one table is the ordinary matrix rank over its field with that table indexing the rows and all remaining arguments indexing the columns. Fix the path test below. Group each summand into two products $`U_\nu`$ and $`V_\nu`$ so that only the first may see start terminals and only the second may see end terminals. Factors seeing neither can go on either side. For each internal path vertex $v$, require

```math
 \min\{\mathrm{rank}_v U_\nu,\ \mathrm{rank}_v V_\nu\}\le Q^c .
 \qquad (5)
```

It suffices to impose (5) on the restricted inputs below for each fixed mask on vertices outside the path interiors. In taking a rank at $v$, vary the other interior tables independently and include the terminal label vector of that side in the column index. Even for the interior tables it suffices to allow blanks, tables of weight at most $k$ and the all-enabled setting **on the path tuples**. The cheaper side may depend on the vertex, summand and mask.

For example, one occurrence that uses a table through a vector of $p$ arbitrary local functions and is linear in that vector costs rank at most $p$. For affine dependence add one. Rank bounds multiply for pointwise products by expanding separated terms. Thus a bounded number of multilinear uses of polynomial-length vectors on one side suffices. More generally, total degree at most $t$ in $p$ such feature coordinates on that side gives rank at most $`\binom{p+t}{t}`$ by collecting all feature monomials. Here the degree is in the features, whose own input degrees can be arbitrary. The other side may have unrestricted rank there. The same argument covers any two-group representation obeying the terminal separation and (5), even when obtained without bands.

For $`r\ge 8(L+1)`$ put

```math
 m=(L+1)\left\lfloor\frac{r}{4(L+1)}\right\rfloor^2
 \ \ge\ \frac{d}{64(L+1)} .
```

If $`k\ge1`$ and $P$ agrees on every input with at most $k$ enabled tuples per vertex, then $`D\ge d`$ and

```math
 m\ \le\ \log_Q R + 2d\log_Q 2
       + c\left\lfloor\frac{D-d}{k}\right\rfloor .
 \qquad (6)
```

With bounded $`L,c`$ and $`R\le Q^{O(1)}`$, the excess is $`\Omega(kd)`$ for growing sides, since $`\log_2 q\ge d^3`$. This excludes $`D=d+O(d)`$ for **any unbounded** $k$, along the subsequence where $k$ diverges. More generally, for positive $c$ and polynomial $R$, the excess is $`\Omega(kd/(c(L+1)))`$ in the displayed range. A circuit of size $S$ belongs to this comparison if, for instance, it has (4) with $`R\le(S+N)^{O(1)}`$ and the stated rank control. Small gate count alone supplies no such hypothesis.

The circuit in (1) has $`R\le\ell k^s`$. Each strip is linear in its copy of the local vector of length $`n_v\le Q^4`$, even at a dense table or in a different input mask. Each vertex is used by at most two strips, so $`c=4`$ suffices by taking the side with at most one copy. On the path tables in fact $`c=1`$ suffices since both copies vanish outside the $Q$ allowed coordinates. Hence (1) has the optimal order of excess in this interface for fixed $L$ and $`k^s`$ polynomial in $Q$. The obstruction includes other choices of the local functions and arbitrary cancellations among the summands. For instance, the position-selector alternative pairs the two copies by summing over active ranks $`1,\ldots,k`$ in a fixed tuple order. A coordinate of each local vector is its bit times the indicator that the number of earlier active bits is the designated rank minus one. These vectors have the same length and supported coordinates as in (1). Any off-promise definition using only the local table still gives $`c=4`$.

For completeness, with zero-based rank $`u=0,\ldots,k-1`$ this alternative can use the binary polynomial

```math
 x_i\sum_{j=u}^{k-1}\binom{j}{u} e_j(x_1,\ldots,x_{i-1}).
```

Here $`e_j`$ is elementary symmetric of order $j$. For an enabled $i$ with $w$ earlier ones, $`w\le k-1`$ and the sum counts pairs of nested subsets of those ones, the smaller of size $u$. It is zero for $`w\lt u`$ and $`\binom{w}{u}2^{w-u}`$ otherwise, giving the claimed indicator modulo two. The prefix recurrence of (2) and the linear combinations cost $`O(d k^2 Q^4)`$ gates. Two such copies and the same strip sweep give degree at most $`d+(2k-1)s`$ and a further $`O(d k^s(Q^4+Q^{3L+2}))`$ binary gates.

There is cancellation even as a formal polynomial. For the two copies, the coefficient pairing elementary orders $`a,b\lt k`$ after summing over positions is $`\sum_u\binom{a}{u}\binom{b}{u}=\binom{a+b}{a}`$ by the binomial theorem. Put $`K=2^{\lceil\log_2 k\rceil}`$. If $`a+b\ge K`$ then $`(1+z)^{a+b}=(1+z^K)(1+z)^{a+b-K}`$ in characteristic two. The coefficient of $`z^a`$ vanishes since $`a+b-K\lt a\lt K`$. Each matched pair thus has degree at most $`K+1`$ including the two explicit input bits. Summing independently at the shared vertices gives the stronger bound $`d+Ks`$. This matches (1) for powers of two. Formula (1) gives $`d+ks`$ for the intervening values as well.

## One test for all band positions

The equal-label path assignment follows the routing in [Cui, Freedman, Sattath, Stong and Minton, Theorem 3.8, pp. 10–11](https://arxiv.org/pdf/1508.04644#page=10). Here the paths also have to separate every start from every end in both coordinate directions.

Index grid coordinates from zero. Tile as many whole squares of side $`4(L+1)`$ as possible starting at the origin, in a square array. Within each tile take one path for each $`i=0,\ldots,L`$. It starts at $`(0,i)`$, goes down to $`(3L-i,i)`$ and then right to $`(3L-i,3L)`$, using local coordinates. Paths are vertex-disjoint. For $`i\lt j`$ the vertical part at $i$ is farther left and its horizontal part lies lower. Across **all** tiles, every start differs from every end by more than $L$ in **each** coordinate. In a single period the gaps are at least $2L$, and across a period boundary the gaps are at least $`4(L+1)-3L`$. This gives $m$ paths and ensures that no allowed factor can see both kinds of terminal.

Let $I$ be their internal vertices. Make a matrix with rows $`a\in[Q]^m`$ and columns $`b\in[Q]^m`$. On path $p$, prescribe label $`a_p`$ at the start and $`b_p`$ at the end on the one path edge there. At an internal vertex $v$ allow just the $Q$ tuples with the same label $u$ on its two path edges, with independent bits $`x_{v,u}`$. All unused edge labels are fixed to one default label. Every vertex outside $I$ has a single prescribed tuple, multiplied by its own bit $`y_v`$. These restrictions have degree at most one in the new bits for each fixed pair of indices. On the resulting inputs the true grid polynomial is

```math
 Z_{ab}(x,y)={\bf 1}_{a=b}
    \left(\prod_{v\notin I} y_v\right)
    \prod_{p=1}^m\prod_{v\text{ internal to }p}x_{v,a_p} .
 \qquad (7)
```

Indeed each path must carry a constant label and unused edges impose no further choices. With all displayed bits one, (7) is the identity of rank $`Q^m`$. This setting generally exceeds the sparse promise. The next step explains why it can still be used.

## How degree limits the number of tables that need correction

Work entrywise in the matrix of the restricted circuit. Replace each positive power by the first power to obtain its multilinear representative $B$. Its degree is at most $D$. On any set of bits $S$ containing at most $k$ bits of each table, the coefficient of the squarefree monomial on $S$ equals the XOR of values on all subsets of $S$ with all other bits zero. Every proper support occurs evenly many times. All of these evaluations are promised, so the coefficient agrees with (7). In particular $`D\ge d`$.

Let $`J_v`$ keep monomials involving the vertex, and at interior vertices let $`H_v`$ keep those using more than $k$ distinct bits there. These linear filters commute since they act diagonally on monomials. The filter $`J_v+H_v`$ keeps local weights from one through $k$. Multiplying all the filters, evaluating at all ones and expanding over the choices of $`H_v`$ gives

```math
 \begin{aligned}
 \mathrm{Id}_{Q^m}
 &= \left[\left(\prod_{v\notin I} J_v\right)
            \left(\prod_{v\in I}(J_v+H_v)\right) B\right](\mathbf 1) \\[0pt]
 &= \sum_{\substack{A\subseteq I\\[0pt] k|A|\le D-d}}
    \left[\left(\prod_{v\notin A} J_v\right)
          \left(\prod_{v\in A} H_v\right) B\right](\mathbf 1).
 \end{aligned}
 \qquad (8)
```

Here $`v\notin A`$ ranges over *all* vertices outside $A$. Full support costs at least $d$ and every selected high block costs at least $k$ more. This deletion of terms applies to the **whole** output, before passing to the decomposition (4). Estimating by the degrees of the individual factors or summands could lose the conclusion after cancellations.

At evaluation, $`J_v`$ takes the sum of the values with its block all ones and all zeros. Each evaluated $`H_v`$ is a linear functional on the truth table of its block. It equals evaluation at all ones plus the sum of the coefficients of weights zero through $k$, expressible by the subset formula above using just sparse points. Crucially, it acts on **only one table**. Their joint action is the product of these separate linear functionals. No extension of the factors as formal polynomials is required.

## How the rank charge survives projection

Fix $A$ in (8), expand the $`J_v`$ evaluations into at most $`2^{d-|A|}`$ masks, and fix one mask and one summand. The remaining expression before $`\lambda_\nu`$ has the form $`U(a,x_A)V(b,x_A)`$. For one vertex $`v\in A`$, suppose the cheaper side is $U$. Choose a basis of at most $`Q^c`$ **actual rows** of its flattening at $v$, with settings $`z_i`$. This writes

```math
 U=\sum_i p_i(x_v)\,U(a,z_i,x_{A\setminus\{v\}}).
```

Zero rank makes the product zero. Applying the one-table linear functional for $`H_v`$ to the product gives a sum of at most $`Q^c`$ products. On the left it freezes $`x_v`$ at $`z_i`$. On the right it applies that functional to $`p_i(x_v)V`$. Neither operation increases the rank at any other table, since it restricts or combines columns of the corresponding flattening. If the cheaper side was $V$, exchange sides. Induction leaves at most $`Q^{c|A|}`$ products separated in $`a,b`$. This argument pays for the rank of a table only once even when the evaluated functional uses many inputs.

Each separated product over $`F_\nu`$ gives binary rank at most $`[F_\nu:\mathbb F_2]`$ after $`\lambda_\nu`$. Expand its left factor in a binary basis and move each basis constant into the projected right factor. The binary filters commute with this linear projection. Summing ranks across masks, summands and high subsets in (8) proves

```math
 Q^m \le R
 \sum_{\substack{A\subseteq I\\[0pt] k|A|\le D-d}}
      2^{d-|A|} Q^{c|A|}
 \le 2^{2d} R Q^{c\lfloor(D-d)/k\rfloor},
```

which is (6). A variable price works as well by using the maximum product of the cheaper ranks on an allowed $A$ in place of $`Q^{c\lfloor(D-d)/k\rfloor}`$. The argument uses ordinary finite-dimensional linear algebra and no preprint premise.

## Limits of the conclusion

* **Full cube.** If $`k\ge Q`$, (7) with every displayed bit set to one is already promised. At this single input pattern (4) gives $`R\ge Q^m`$ by terminal separation alone, at every degree and without (5). This also applies to full-cube agreement, which allows up to $`Q^4`$ entries at an interior vertex. In particular an expression with small $R$ on the sparse promise cannot simply be assumed to describe a circuit that works on the full cube.
* **General circuits when $`k\gt D-d`$.** For any circuit in the original model, sum its values over all $`2^d`$ masks that independently keep or blank each whole table. This applies $`\prod_v J_v`$ on the Boolean cube. Every surviving multilinear monomial uses at most $`D-d+1`$ variables at any one vertex. Subset interpolation on the original tables now gives exactly $Z$ on the whole cube, with degree at most $D$ and at most $`2^d(S+1)-1`$ binary gates. This is polynomial overhead here. The converse is restriction. Thus when $k$ exceeds the allowed excess, sparse and full-cube polynomial-size existence are equivalent at that cap. This argument does not establish either existence or hardness. The strict inequality is needed for this particular completion rule. If some table has at least $`k+1`$ bits, add to $Z$ one monomial using that many distinct bits there and one bit everywhere else. At degree $`d+k`$ this perturbation vanishes on the promise, survives the mask and changes a cube value.
* **Why a general size bound is missing.** On the test alone, (7) is easy even as a formal polynomial. Let $`z_{p,u}`$ and $`w_{p,u}`$ denote the terminal indicators for label $u$ on path $p$, each including its on/off bit. Multiply the unused-vertex bits by the product over paths of

```math
 \sum_{u=1}^Q z_{p,u} w_{p,u}
     \prod_{v\text{ internal to }p} x_{v,u}.
```

This costs $`O(dQ)`$ binary gates, has degree $d$ and gives rank $`Q^m`$ on the dense test. It can connect the two terminals directly. The example computes just this restriction. Deriving (4) with small $R$ and (5) from unrestricted gate count would need to use additional properties of the original computation. A second pitfall is to replace (5) by small rank at each **fixed** interior input. Even a matrix $`e_i e_i^{\mathsf T}`$ depending on a common varying index $i$ has rank one at every setting, yet summing over the settings gives the full identity. The cheaper-side hypothesis controls variation, which is precisely what the high filters need.
