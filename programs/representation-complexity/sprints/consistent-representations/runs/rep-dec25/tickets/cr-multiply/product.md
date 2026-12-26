# Multiplying differences with one exceptional factor

TIMING · `rep-dec25/cr-multiply` · 26 December 2026 UTC · [simulation](../../../../../../OBLIGATIONS.md) · candidate product rule

**Rule.** For $`k\ge1`$ disjoint blocks put $`R=64k^4`$. Suppose on each block $j$ we have

```math
G_j=A_j-B_j,\qquad
A_j=\sum_{\ell=1}^2 a_{j\ell}^2,\qquad
B_j=\sum_{\ell=1}^2 b_{j\ell}^2,\qquad
A_j-RB_j=\sum_{\ell=1}^M c_{j\ell}^2 . \qquad (1)
```

Zero padding is allowed. The last identity must be an actual representation with controlled length and cost. It is insufficient merely to know the pointwise inequality. On each block assume all the scalar functions on the right use one binary tree and have smooth structured-decomposable signed real circuits of at most $E$ edges each. The block trees can differ from one another.

Then the product of all $`G_j`$ has a single exact real square list on a tree joining the block trees. It has at most $`4k^2(M+2)`$ outputs. Even with separate copies its explicit compatible self-products and final sum have

```math
O\big(k^4(M+2)(E+1)^2\big)
```

edges. This uses the [explicit edge convention](../cr-scope/scope.md#edges-and-sharing) at `53fe687748feab72029df70c98ab5ecc5ab58c3d` for [Loconte, Mengel and Vergari, Definitions 1–4](https://arxiv.org/pdf/2408.11778v3#page=2). All statements are about size. In particular, we allow real coefficients specified by the identities below.

The reason a long list in (1) is affordable is that we can arrange to use it in **just one block** in each term. The remaining blocks each use four real squares. We prove the necessary extrapolation formula first.

## A derivative formula with controlled signs

Take the $k$ nodes

```math
\theta_i=\frac{(2i-1)\pi}{2k},\qquad u_i=\cos\theta_i,\qquad
t_i=k^2(1-u_i),\qquad 1\le i\le k .
```

For some real $`d_i`$ depending only on $k$, every univariate polynomial $F$ of degree at most $k$ satisfies

```math
F(-1)=\frac1k\sum_i F(t_i)+\sum_i d_i F'(t_i),
\qquad |d_i|\le30k^2. \qquad (2)
```

Here is a derivation. Use the [Chebyshev polynomials](https://dlmf.nist.gov/3.11#ii) $`T_j(\cos\theta)=\cos(j\theta)`$. On the displayed nodes, the mean of $`\cos(j\theta_i)`$ vanishes for $`1\le j\lt 2k`$. This follows by reflection for odd $j$ and the geometric series for even $j$. The cosine product rule therefore gives orthogonality of the first $k$ sampled polynomials, with mean square one at degree zero and one half otherwise. They span the degree-at-most $`k-1`$ polynomials by the cosine recurrence. Thus

```math
F'(t)=\sum_i F'(t_i)\,\ell_i(t),\qquad
\ell_i(t)=\frac{1+2\sum_{j=1}^{k-1}\cos(j\theta_i) T_j(1-t/k^2)}{k}.
```

For $`-1\le t\le 2k^2`$ the argument of the Chebyshev polynomials lies in $`[-1,1+1/k^2]`$. On the excess part write it as $`\cosh v`$ for $`v\ge0`$. Then $`v\le\sqrt2/k`$ by the quadratic lower bound on the hyperbolic cosine, and $`T_j(\cosh v)=\cosh(jv)\le\cosh 2\lt5`$ by the same recurrence. Consequently $`|\ell_i|\le10`$ on the whole interval. Take

```math
d_i=-\frac1k\sum_h \int_{-1}^{t_h}\ell_i(t)\,dt.
```

Integrating the derivative interpolation and averaging the starting values proves (2), since $`10(2k^2+1)\le30k^2`$. These integrals are integrals of specified polynomials and introduce no approximation.

## Distribute each derivative over blocks

At one complete assignment write $`C_j(t)=A_j+tB_j`$ and $`F(t)=\prod_j C_j(t)`$. Set $`h=1/k^2`$. The derivative product rule in (2) gives the following exact formula, including at zero factors.

```math
\prod_j G_j
=\sum_{i=1}^k\sum_{j=1}^k
\left[h(A_j-RB_j)+\big(h(R+t_i)+d_i\big)B_j\right]
\prod_{\ell\ne j} C_\ell(t_i). \qquad (3)
```

Indeed the bracket equals $`h C_j(t_i)+d_i B_j`$. Summing the first contribution over $j$ supplies $`F(t_i)/k`$. All coefficients on the displayed square lists are nonnegative, including when $`d_i\lt0`$, since $`hR=64k^2`$. The identities hold with the same coefficients on every assignment. There is no pointwise selection of a favorable node or factor.

For each fixed pair $`(i,j)`$, the bracket uses at most $`M+2`$ squares scaled by square roots of constants. In every other block $`C_\ell(t_i)`$ is a sum of four squares. Treat these four functions as quaternion coordinates and multiply on the prescribed tree. Use the unit quaternion times one scalar function at the exceptional block, once for each of its $`M+2`$ entries. The four-square identity gives the required product of squared norms. This is the classical composition method, see [Shapiro on products of sums of squares](https://bpb-us-w2.wpmucdn.com/u.osu.edu/dist/c/5162/files/2018/06/Constructions-1jdsyms.pdf) and [the earlier scaled-matrix rule](../cr-build/lift.md) at `920affd4871ad26e48b977431fb8a757bc85bc3e`. There is no product of the exceptional lists.

For a scalar coordinate use a DAG carrying four entries at each interblock join and a constant number of signed sums and disjoint products there. It costs $`O(k(E+1))`$ edges, even rebuilding this DAG per output. Paired multiplication per scalar costs at most the square of this order. The final sum adds one link per output. This gives the stated edge bound. At any edge, joint rank of the one vector with input below the edge as row and exterior input and coordinate as column is at most $`O(k^2(M+2)(E+1))`$. Indeed for each output the functions of that scope span its columns by stopping the linear expansion there. At most four functions are needed at an interblock edge per output, and inside a block one has at most four constituent circuits with $`O(E+1)`$ functions each. This ranks the same vector compiled by (3) at all edges.

## Why some reserve matters

Consider identities of this form valid symbolically, with nonnegative coefficients, factors $`A+tB`$ for $`t\ge0`$ or $B$, and at most one $`A-RB`$ per term. Substitute $`A=1,B=z`$ in all blocks. Each term $H$ has $`H'(0)\ge-RH(0)`$ for $`R\ge0`$ by differentiation. But $`(1-z)^k`$ has derivative $`-k`$ at zero. Therefore $`R\ge k`$ is necessary for that symbolic rule. We make no optimality claim for the fourth power in (1). This argument restricts only the rule and places no lower bound on redesigned square lists.

## Verification

[Lean](Product.lean) checks the four-square identity, coefficient sign given the weight bound and the sum over the distinguished block for a finite index type. Its three axiom reports at trust zero list `propext`, `Classical.choice` and `Quot.sound`. [Python](product.py) checks (2) on 528 monomials and (3) on 96 products for lengths one through 32 with rational arithmetic. It averages the cosine nodes exactly by their constant Fourier coefficients. For degree $`m\lt2k`$ the mean of $`t_i^m`$ is $`k^{2m}\binom{2m}{m}/2^m`$ by expanding $`(1-\cos\theta)^m`$. It also checks 500 quaternion products. Floating point is used only to sample the sign bound separately. Interpolation, its uniform estimate and circuit accounting are hand proofs. Independent verification and priority remain open.

From the repository root, with `T` set to the ticket directory, run

```sh
python3 -B "$T/product.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Product.lean")
node graph/github_math.cjs "$T/product.md"
```
