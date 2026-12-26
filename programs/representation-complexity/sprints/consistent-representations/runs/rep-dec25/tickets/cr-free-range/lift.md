# Substituting sums with unrelated scales into a common square representation

TIMING · `rep-dec25/cr-free-range` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate composition theorem

The [scalar estimate theorem](gauge.md) at `f765a88ac6f0485669a0ea1384e48245596dac93` can be applied **inside alternatives**, even when their sum has no small unambiguous estimate on any tree. This note gives the rule for doing so through arbitrarily many branching joins.

## Statement

Use $k$ disjoint nonempty blocks of Boolean inputs, with at most $q$ alternatives per block. The alternative $`P_{ia}`$ is a nonnegative tree contraction as in the scalar theorem, with its own unambiguous estimate. All alternatives and estimates in the same block use the same internal tree. One may use different trees in different blocks. No bound on ratios **between** alternatives is required. Let

```math
F(y)=\sum_{\alpha} c_{\alpha}\prod_{i=1}^k y_{i,\alpha_i},\qquad c_\alpha\ge0.
```

The coefficient table need not be listed. Suppose there is one outer circuit with $S$ edges and designated outputs in total, on a tree of the blocks, computing real amplitudes with squared norm

```math
F\big((u_{ia}^2+v_{ia}^2)_{ia}\big) . \qquad (1)
```

It must work for **all real** choices of these pairs, by signed linear operations at each block leaf, smooth sums and products on prescribed disjoint child scopes. Include the edges implementing the linear forms. This is a sufficient condition on the outer combination. It is not assumed to follow from low bond. A concrete test below covers products of sums and certain coupled choices.

Then $`F(P)`$ has one exact signed real square list with polynomially many total expanded edges whenever the following quantities are polynomial in the total number of bits.

* $S$ and $q$.
* The estimate widths and the log of the multiplicative distortion on each alternative.

Here source bond inside each alternative is fixed. The tree is obtained by replacing each outer leaf by the balanced tree used for its block. The representation need not identify which alternative dominates, even implicitly by an unambiguous state. All coefficients may be arbitrary reals.

## Two short entries and one longer list

Let $`s=8k^2`$, $`R=s^2`$. In the scalar proof use

```math
q_0=1+1/(16ms),\qquad
\delta=2^{-2B-6}K^{-m}/s
```

in place of the original mesh ratio and floor, with the mesh step divided by $s$. Here $B$ is the distortion exponent, $m$ the number of vertices of this alternative and $`K=128r^3`$. The number of endpoint choices becomes $`O(ms(1+B+m\log(2r)+\log s))`$. Use the same separators for all alternatives on this tree. With a single observed leaf, one can just take its table root and a zero second entry.

The normalized scalar $x$ at the root on the positive domain now satisfies

```math
(1-5/(64s))x\le f\le x\le h\le (1+9/(64s))x .
```

Indeed (4) of the scalar proof remains valid, $`q_0^{-m}\ge1-1/(16s)`$, $`q_0^m\le1+1/(8s)`$ and the additive error is at most $`x/(64s)`$. Thus $`t=(h-f)/f\le1/(2s)`$. With $`x=f(1+t z)`$ use the already constructed slots $`C_z`$ for $`1-z^2`$. Put $`H=Q b_{\rm root} f`$ in this case. Define

```math
a=\sqrt H(1+t z/2),\qquad b=\sqrt H\, t z/2,\qquad
c=(R-1)t^2/4.
```

Then $`P_{ia}=a^2-b^2`$ and

```math
a^2-R b^2
=H\left[(1-t-c)+\frac{t}{2}(1+z)^2+
\left(\frac{t}{2}+c\right)(1-z^2)\right]. \qquad (2)
```

All coefficients in brackets are nonnegative by $`t\le1/2`$ and $`Rt^2\le1`$. The constants $t,c$ depend only on the root label. The factor $`\sqrt Q`$ in $`\sqrt H`$ is already carried in every scaled gate. Consequently (2) gives actual signed amplitudes, one for each of the first two terms and the scaled slots for the last term. Sum disjoint cases slot by slot and take everything zero on rejected inputs. Thus all alternatives have two entries $`a_{ia},b_{ia}`$ and a list of length at most $M$ for the stronger difference, with scalar costs at most $E$ each, for common polynomial $M,E$. The subscript $a$ on an alternative just indexes it.

## Only one block needs its longer list

This is the multilinear version of [derivative interpolation](../cr-multiply/product.md#a-derivative-formula-with-controlled-signs) at `5584ac068da3b0cd30c213928a4d6188a7e05ea6`. To simplify notation put $`A_{ia}=a_{ia}^2`$, $`B_{ia}=b_{ia}^2`$, and use the vectors $`C_i(t)=A_i+t B_i`$. For the polynomial $`p(t)=F(C_1(t),\ldots,C_k(t))`$ of degree at most $k$ that identity gives

```math
p(-1)=\frac1k\sum_j p(t_j)+\sum_j d_j p'(t_j),
\qquad t_j\ge0,\quad |d_j|\le30k^2 .
```

There are $k$ nodes. The identity follows by interpolating the derivative on the affinely rescaled Chebyshev nodes and integrating from minus one to each node. All weights are fixed in advance. At node $j$ define

```math
D_{ji}=k^{-2}(A_i-RB_i)+\big(k^{-2}(R+t_j)+d_j\big)B_i .
```

By multilinearity and $`D_{ji}=k^{-2}C_i(t_j)+d_j B_i`$ we obtain

```math
F(P)=\sum_{j=1}^k\sum_{i=1}^k
 F\left(C_1(t_j),\ldots,C_{i-1}(t_j),D_{ji},C_{i+1}(t_j),\ldots,C_k(t_j)\right). \qquad (3)
```

There is no division by an input value. At ordinary blocks substitute $`(a_{\ell a},\sqrt{t_j} b_{\ell a})`$ in (1). Each coordinate of the distinguished vector $`D_{ji}`$ has at most $`M+1`$ square entries by (2), since $`R/k^2=64k^2`$. In turn choose a coordinate and one of its entries. At block $i$ use just that entry in the first position of its pair, setting all other inputs of the block to zero. The sum of squared norms over these choices gives the summand of (3) by linearity in the entire block vector. Concatenate all lists. This step explains why the stronger difference needs only a polynomial certificate, whereas the ordinary blocks require a fixed pair each.

A conservative bound on output length is $`J=k^2 q(M+1) S`$ (take $`S\ge1`$ including designated outputs). For each scalar output the substituted DAG needs at most $`O(S+kq(E+1))`$ gates and edges, sharing a substituted input within that copy. The same vector has joint rank at most $`O(J(S+kq(E+1)))`$ at each tree edge by expansion in the gates at that scope. Separate compatible self-products and their final sum take

```math
O\left(J(S+kq(E+1))^2\right)
```

edges by the memoization rule in the scalar proof. The cost does not multiply the $M$ choices from different blocks.

## Outer combinations that pass

For a product of sums $`\prod_i\sum_a\lambda_{ia}y_{ia}`$ with arbitrary $`\lambda_{ia}\ge0`$, the inputs at a block in (1) use $`2q`$ real coordinates after scaling by square roots of the weights. At $`q=2`$ use quaternion multiplication to combine these four entries. Any bracketing works. For $`q=O(\log n)`$ one can also build a scaled orthogonal matrix per block by [the matrix rule](../cr-build/lift.md#construction) at `920affd4871ad26e48b977431fb8a757bc85bc3e`. A scalar uses order one. To add squared norm factors of matrices $X,Y$ use the block matrix

```math
\begin{pmatrix} X\otimes I & I\otimes Y \\ -(I\otimes Y)^\top & (X\otimes I)^\top \end{pmatrix} .
```

Both diagonal Gram blocks are the sum factor times identity, and cross blocks vanish by commuting the operators on different indices. Hence order at most $`2^{2q-1}`$ suffices per block. Block diagonal repetition equalizes smaller orders to the largest power of two. Across a product multiply matrices and retain one column at the root. With $`d=2^{2q-1}`$, this takes $`O(kq d^3)`$ gates and edges including linear forms. A polynomial sum of such weighted products also passes if the same block tree is used, by concatenating the columns.

More generally, for a smooth structured nonnegative circuit combining the $y$ values, start the log orders at one per variable (the two entries of a pair give a two-by-two complex multiplication matrix). Use the maximum log order at each product and one plus the sum of log orders at an overlapping sum, scaling by the weight roots. This supplies (1) whenever the root log order is logarithmic and the circuit has polynomial size. A final polynomial collection of such roots can again be concatenated. These tests allow arbitrary real parameters. They do not bound the log order in terms of the source bond.

## Checks

[Lean](Lift.lean) checks the difference and reserve identities, coefficient signs, interval resolution and distribution at the distinguished block. Its five axiom reports list `propext`, `Classical.choice` and `Quot.sound` at trust zero. [Python](lift.py) evaluates 33,856 real output coordinates across 36 instances, with two possible center states and one through six arms. Each link is either identity or the matrix with entries one except for a four at the lower right. Both alternatives can be live in every arm. The check uses rational square nodes for these small lengths and verifies the weight bound at each one. A rational scalar and its nonnegative rational square weight represent each output exactly. The uniform proof instead uses the Chebyshev bound from the pinned product rule. The examples use single complement slots for rational deviations, independently of the detailed interval test in [the scalar replay](gauge.py). The global interpolation, compilation and asymptotic size arguments are hand proofs pending review.

```sh
python3 -B "$T/lift.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Lift.lean")
node graph/github_math.cjs "$T/lift.md"
```
