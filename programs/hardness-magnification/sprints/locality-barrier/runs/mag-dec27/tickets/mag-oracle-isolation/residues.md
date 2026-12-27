# Isolation on residue fibers

**ORACLE · [locality](../../../../../../OBLIGATIONS.md) · candidate hand proof.** Take $`N=2^n`$, $`s=n^2`$, $`H=s\log_2 s`$, $`B=\Theta(n^4\log n)`$, $`L=N/B`$. Write $Y$ for the tables computed on addresses by at most $s$ binary AND, binary OR, unary NOT and constant gates at unit cost, with free inputs, output designation and fanout. Then $`\log_2|Y|=O(H)`$ by gate descriptions. The raw tests are simultaneous. There is no promise on the table.

For any answer map $A$, let $`I_A(x)`$ be the minimum total degree of a polynomial over $`\mathbb F_2`$ agreeing with the point indicator of $x$ on $`A^{-1}(A(x))`$. Multilinear reduction on Boolean inputs is free. Passing to a smaller fiber containing $x$ can only **decrease** this minimum. Thus we may refine the answers before proving a lower bound.

**First test.** Suppose $A$ gives the Hamming weights modulo three on all parts of two partitions of the $N$ positions, with $`q=O(L)`$ parts in total. Each part has at most $B$ positions. Then at **every** table,
```math
 I_A(x)\ \ge\ N/3-O(\sqrt{N(q+1)})=(1/3-o(1))N. \qquad (1)
```
There is no restriction on the overlap. This includes the [high-girth graph test at 80f3e8936](../mag-oracle-simultaneous/overlap.md#a-control-for-overlapping-affine-spaces). Keeping the additional $`O(L)`$ bucket parities of that control costs at most $`O(L)`$ in the lower bound. Thus that full control also has linear isolation degree. The residue argument itself uses neither the girth nor the parity layer.

## Products that vanish after summation

Let $m$ be a number of Boolean variables. Over a field of characteristic two let $U$ be a set of $d$ distinct nonzero scalars. Suppose a function $f$ is represented on the whole cube by
```math
 f(z)=\sum_{\ell=1}^T P_\ell(z)\prod_{i=1}^m u_{\ell i}^{z_i},
 \qquad u_{\ell i}\in U,\qquad \deg P_\ell\le D. \qquad (2)
```
If $f$ is a nonzero multiple of a point indicator, then
```math
 D\ge m/d-\sqrt{(2m/d)\ln(2T)}. \qquad (3)
```
In fact choose $`a_i`$ independently and uniformly in $U$. For any fixed row of scalars, the number of agreements has mean $`m/d`$. By the binomial lower tail and a union bound, some choice has at least the right side of (3) agreements with **every** row. If the right side is nonpositive the bound is automatic.

Sum (2) over $z$ with weight $`\prod_i a_i^{-z_i}`$. The result on a point indicator is nonzero. But if $D$ is smaller than the common agreement bound, each monomial in each row omits an agreeing index. In the two settings of that bit its weighted values are equal, hence sum to zero. The index may depend on the monomial and the row. This proves (3). Only one weight vector is used for all rows, and the coefficients of the polynomials are unrestricted.

## Applying the product bound

Take $`\mathbb F_4`$ and a primitive cube root $`\omega`$. For one equation $`\sum_i b_i z_i=r\pmod 3`$ use its indicator
```math
 \sum_{j=0}^2\omega^{-jr}\prod_i(\omega^{jb_i})^{z_i}.
```
The geometric sum is zero off the equation and one on it since $`3=1`$ in this field. Multiplying all $q$ indicators for the answers at $x$ yields at most $`3^q`$ products using only the three cube roots. Multiply further by any isolator on that fiber. The resulting function on the **entire** cube is the point indicator. Apply (3) with $`m=N`$ and $`d=3`$ to obtain (1).

More generally suppose there are further Boolean observations of binary polynomial degrees summing to $E$. For each such $g$ multiply by $`1+g(z)+g(x)`$ as well. This increases the degree in (2) by at most $E$. Thus the refined isolation degree still satisfies the previous lower bound less $E$. In a deterministic conversation the same step works with polynomial observations chosen from earlier replies, using the functions on the fixed transcript of $x$. On the original fiber the product enforces the same replies in order.

If these answers and the further observations permit exact decision on every input, at a positive $x$ the refined fiber contains only positives. It is then possible to isolate $x$ there by $`O(H)`$ more linear tests. Indeed $`\lceil\log_2|Y|\rceil+1`$ independent uniform linear tests separate $x$ from all other positives with positive probability, by the union bound. Their agreement product has degree at most their count. Consequently
```math
 E\ge I_A(x)-O(H). \qquad (4)
```
For the residue pair this requires $`E\ge (1/3-o(1))N`$. A free final decoder, shared arithmetic and arbitrary choices of the tests do not change this degree accounting. The physical number of ordinary gates remains unbounded by this argument.

## Sharpness of the leading coefficient

For a fixed odd integer $`d\ge 3`$ the same proof with $d$ in place of three gives $`N/d-o(N)`$ for $`O(L)`$ weight residues modulo $d$. For sharpness use identical partitions into parts of length $`b=d2^k-1\le B`$ with largest possible $k$, and a final shorter part if needed. This uses $`O(L)`$ parts and $`b=\Theta(B)`$. At the zero table require the weight in each part also to be divisible by $`2^k`$. The two conditions force zero in the part. A binary polynomial testing the additional condition is
```math
 \prod_{j=0}^{k-1}(1+e_{2^j}(z)),
```
where $`e_a`$ is the elementary symmetric polynomial of degree $a$ on that part. At weight $w$, $`e_{2^j}`$ is the coefficient of $`t^{2^j}`$ in $`(1+t)^w`$, namely bit $j$ of $w$ by binary expansion in characteristic two. The product costs degree at most $`2^k-1`$. Multiplying over parts gives degree at most $`N/d+O(B)`$. Use $`d=3`$ for the claimed sharp constant in the four-value model. This example addresses the uniform bound over partitions, with no upper claim for a particular high-girth graph.

## Finite abelian sums

Allow the raw observations to be arbitrary functions of $q$ sums of the form $`\sum_i z_i w_{gi}`$ in finite abelian groups of bounded order. Refine to the sums themselves. Decompose each group into cyclic prime-power components. There are $`O(q)`$ components. Let $d$ be a common odd multiple of the odd component orders, chosen bounded and equal to one if there are none. In a characteristic-two splitting field the $d$-th roots are distinct. Expanding each odd equation by the same geometric sum uses at most $`\exp(O(q))`$ products, all factors $d$-th roots.

For a component of order $`2^k`$ take nonnegative representatives $`w_i`$ below $`2^k`$. In
```math
 \prod_i\left(1+z_i\big((1+t)^{w_i}-1\big)\right)
```
the coefficient of $`t^{2^j}`$ gives bit $j$ of the integer weighted sum at Boolean inputs. Its degree in $z$ is at most $`2^j`$, since every selected $`z_i`$ costs at least one power of $t$. Testing the low $k$ bits therefore costs at most $`2^k-1`$ in degree. The total extra degree is $`O(q)`$. Combining with (3) gives
```math
 I_A(x)\ge N/d-O(\sqrt{N(q+1)}+q) . \qquad (5)
```
All constants here may depend on the order bound. If the groups are all binary the elementary degree bound $`N-O(q)`$ follows directly.

In contrast to [the earlier zero-sum count](../mag-oracle-simultaneous/overlap.md#disjoint-toggles), (5) survives arbitrary additional polynomial tests of small total degree by (4). There is no inference from the cardinality of a fiber to the degree needed at any specified point of it. The argument needs the short product expansion in (2) and the common set of nonzero factors.
