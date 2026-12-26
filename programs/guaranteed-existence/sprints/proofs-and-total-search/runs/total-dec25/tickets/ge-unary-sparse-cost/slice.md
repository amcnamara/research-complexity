# What a small set of routed wires can reveal

**Candidate lemma.** Repeat a permutation network $512$ times in series. Choose the permutations independently and uniformly. Expose arbitrary literals or signs on a total of $k$ wires, including internal wires. On the slice of $z$ ones among $M$ bits, $`z\le M/4`$, the contribution from harmonic degree $`j\ge\max(8,8k)`$ to conditioning on the final output has absolute value at most $`2^{-250j}`$, pointwise in **both** endpoints. Equation (6) below gives the normalization. The proof allows the choice of routes inside each network to depend on its entire permutation.

## Fixed switches

For $`M=2^m`$, $`m\ge1`$, use a Beneš network with $2m-1$ rows, $`M/2`$ switches per row. Each switch can pass or exchange its two bits. For two wires use one switch. Otherwise pair inputs and pair outputs. Put a switch on each pair, with one port going to each of two recursive networks of half the size. For any requested permutation draw its edges between input pairs and output pairs. The bipartite multigraph is 2-regular, including possible double edges, so alternate two colors around each cycle. Use one recursive network per color. This realizes the permutation with fixed wiring. Fix deterministic tie breaking, for example by the least input of each cycle. See [Nassimi and Sahni, opening and Figures 1–2](https://www.cise.ufl.edu/~sahni/papers/benesSetup.pdf#page=1) for the classical routing problem.

The claim concerns the bit wires. No switch setting is required as a formula input. Choose settings solely from the permutation. For that choice **every** wire copies one input coordinate. A product of $`k_i`$ observed literals or signs in block $i$ is therefore a function $`f_{i,\pi}`$ of its input of degree at most $`k_i`$ and bounded by one in absolute value on every word. A product on endpoint coordinates can be kept outside or charged to neighboring blocks. The general argument uses only these degree and absolute bounds.

The logarithmic price is necessary for this way of obtaining uniform destinations. In any fixed acyclic network of binary permutation switches and fixed wirings without duplication or deletion, follow one labeled input. Its sequence of switch decisions determines its destination and forms a prefix-free code for the possible paths. If its destination is uniform, the expected number of decisions is at least $`\log_2 M`$. Indeed the probabilities on paths are at most $`1/M`$, so entropy is at least $`\log_2 M`$ and at most mean code length by Kraft's inequality and Jensen's inequality. Each switch charges exactly two paths, hence at least $`(M/2)\log_2 M`$ switches are needed. Uniform individual destinations suffice for this lower bound. It leaves other count-link designs open.

## Slice algebra including real parameters

Here $M$ may be any positive integer. For $x$ Boolean let $`x_S`$ be the product on a subset and $`|x|`$ the sum of its bits. Denote by $`E_z`$ the linear functional

```math
 E_z x_S = \frac{(z)_{\underline{|S|}}}{(M)_{\underline{|S|}}},
 \qquad (a)_{\underline d}=\prod_{t=0}^{d-1}(a-t).
 \qquad (1)
```

It is uniform on the slice for integral $`0\le z\le M`$. For real $z$ it is a signed measure by the indicator basis of points. Products are multilinearized. By adjoining one coordinate to a monomial, $`E_z((|x|-z)F)=0`$ for $`\deg F\lt M`$.

We derive the facts needed from harmonic analysis on the slice. Compare [Filmus v2, Theorems 3.1–3.2](https://arxiv.org/pdf/1406.0142v2#page=6) and [Filmus and Mossel v5, §6.1](https://arxiv.org/pdf/1507.02713v5#page=27). Use real coefficient space on $j$-subsets with ordinary Euclidean metric. Write $`\partial_j`$ for summing over immediate supersets, $`U_{j-1}`$ for its adjoint and $`\partial_0=0`$. Counting entries gives

```math
 \partial_{j+1} U_j-U_{j-1}\partial_j=(M-2j)I .
```

Off-diagonal entries agree by exchanging a single element. The diagonal counts are $M-j$ and $j$. Thus $`U_j`$ is injective for $`j\lt M/2`$ by taking inner products. For $`j\le M/2`$, the harmonic vectors $`v\in\ker\partial_j`$ have dimension $`h_j=\binom Mj-\binom M{j-1}`$, taking the second term zero for $j=0$. Write $`p_v=\sum_S v_S x_S`$. For every $I$ with $`|I|\lt j`$, the sum of $`v_S`$ over $`S\supseteq I`$ vanishes by iterating the down map.

Consequently for $`|T|\le j`$, $`E_z(p_v x_T)`$ vanishes for $`|T|\lt j`$ and equals $`\alpha_j(z)v_T`$ for $`|T|=j`$, where

```math
 \alpha_j(z)=\frac{(z)_{\underline j}(M-z)_{\underline j}}{(M)_{\underline{2j}}}.
 \qquad (2)
```

Indeed expand the function $`(z)_{\underline{j+|T|-r}}/(M)_{\underline{j+|T|-r}}`$ of $`r=|S\cap T|`$ in the binomial basis $`\binom ri`$ through $`|T|`$. The coefficient sums kill every $`i\lt j`$. At $`|T|=j`$ the top finite difference is $`\sum_{a=0}^j(-1)^a\binom ja(z)_{\underline{j+a}}/(M)_{\underline{j+a}}`$. On integer slices this is the probability of $j$ specified ones and $j$ disjoint specified zeros. Equality to (2) extends by degree at most $`2j\le M`$.

For $`d\le\min(z,M-z)`$ each polynomial of degree at most $d$ is a sum of harmonic parts through $d$ modulo $`(|x|-z)`$ times polynomials of degree at most $d-1$. Split its leading vector orthogonally into a harmonic vector and an image under $`U_{j-1}`$. The latter corresponds on the cube to $`(|x|-j+1)p_w`$ for the preimage $w$, so reduce and repeat. The discarded multiple vanishes against every polynomial of degree at most $d$ under (1). The remaining parts are orthogonal with squared norms $`\alpha_j(z)\|v\|_2^2`$. This proves **positive semidefiniteness through degree $d$ even for real $z$**. Independent such functionals have the same property on polynomials of the indicated degree in each layer separately, by taking the tensor product of the Gram matrices.

## Reproducing kernels and covariance

For integer $`z\le M/2`$ use the uniform probability inner product on the slice. Denote the harmonic space of degree $j$ there by $`H_j`$ and the sum through degree $a$ by $`V_a`$, stopping at $z$. These are precisely the degree-at-most-$a$ polynomial spaces for the cumulative sums. Their dimensions are $`\binom M{\min(a,z)}`$, hence $`V_z`$ exhausts all functions. In any Euclidean orthonormal basis $`\mathcal B_j`$ of the harmonic coefficient space put

```math
 B_j(x,y)=\sum_{v\in\mathcal B_j} p_v(x)p_v(y),
 \qquad K_j(z;x,y)=B_j(x,y)/\alpha_j(z).
 \qquad (3)
```

The numerator is independent of $z$. It is the inner product of projected incidence vectors of the $j$-subsets contained in each word. In particular $`|B_j(x,y)|\le\binom Mj`$ on **all** pairs of Boolean words. The functions $`K_j`$ are also usable off the slice whenever the denominator is nonzero. For a uniform coordinate permutation $`\pi`$, even for arbitrary $x,y$, $`\mathbb E_\pi K_j(z;\pi x,y)=0`$ for positive $j$ by the vanishing coefficient sum. For degree zero the kernel is one.

On the slice, $`K_j`$ is the reproducing kernel of the orthogonal projection to $`H_j`$, by (2). Its diagonal is the constant $`h_j`$ by invariance and trace. Evaluation on $`H_j`$ has norm $`\sqrt{h_j}`$, and on $`V_a`$ has norm $`\sqrt{\dim V_a}`$. Completeness gives

```math
 \sum_{j=0}^z K_j(z;x,y) = \binom Mz [x=y].
 \qquad (4)
```

For a unit function $v$ with components $`v_l`$, let $`v^\pi(x)=v(\pi x)`$. Its average rank-one operator $`\mathbb E_\pi v^\pi\otimes v^\pi`$ has eigenvalue $`\|v_l\|^2/h_l`$ on $`H_l`$. Indeed it commutes with all permutations. Commuting matrices have entries constant on ordered pairs with the same intersection size. There are just $z+1$ such orbits and the $z+1$ invariant orthogonal projections are linearly independent. Thus the average is a scalar on each space, with trace there $`\|v_l\|^2`$. For any subspace $W$,

```math
 \mathbb E_\pi\|\mathop{\mathrm{proj}}\nolimits_W v^\pi\|^2
 \le \dim W \cdot \max_{l:v_l\ne0} h_l^{-1}.
 \qquad (5)
```

## Observations along independent routings

Now $`z\le M/4`$ is integral. Use $r=512$ blocks, $`x_0=x`$, $`x_i=\pi_i x_{i-1}`$, and $`k\ge\sum_i k_i`$. For $`0\le j\le z`$ define

```math
 g_j(z;x,y)=\mathbb E_{\pi_1,\ldots,\pi_r}
 \left[K_j(z;x_r,y)\prod_{i=1}^r f_{i,\pi_i}(x_{i-1})\right].
 \qquad (6)
```

Both endpoints have weight $z$ in this section. Their positions may be arbitrary. By (4) the sum over all $j$ is the conditional expectation of the product given $`x_r=y`$. Its magnitude is at most one. It vanishes for any test forcing disagreement of a final bit and the corresponding target. The same statements hold after multiplying by any endpoint factor of absolute value at most one.

To bound the tail, set $`T_i v(x)=\mathbb E_\pi f_{i,\pi}(x)v(\pi x)`$. These operators have bandwidth $`k_i`$ in the spaces $`H_l`$. For fixed $`\pi`$, degrees increase by at most $`k_i`$ under multiplication, permutations preserve each space and the adjoint satisfies the same degree bound. The band claim follows by orthogonality. Apply $`T_1\cdots T_r`$ from the right to $`K_j(z;\cdot,y)`$. For $`j\ge\max(8,8k)`$ every intermediate function has degree components only between $j-k$ and $j+k$.

For any unit $v$ supported on components at least $j-k$ and any unit $u$, the functions $`u f_{i,\pi}`$ have norm at most one and lie in the **fixed** space $`W=u V_{k_i}`$. By Cauchy and (5),

```math
 |\langle u,T_i v\rangle|^2
 \le \mathbb E_\pi\|\mathop{\mathrm{proj}}\nolimits_W v^\pi\|^2
 \le 2\binom Mk\bigg/\binom M{j-k}.
 \qquad (7)
```

Here $`h_l\ge\binom Ml/2`$ for $`l\le z\le M/4`$. Put $`R=M/j\ge4`$. The binomial ratio in (7) is a product of $`j-2k\ge3j/4`$ consecutive ratios at most $`4/(3R)\le R^{-3/4}`$. Also $`2\le R^{j/16}`$. Thus each block contracts this input in norm by at least the factor expressed by $`\|T_i v\|\le R^{-j/4}`$. The kernel norm and final point evaluation together cost at most $`\binom M{j+k}\le(3R)^{9j/8}\le R^{9j/4}`$, since $`j+k\le9j/8\lt M/2`$. Consequently

```math
 |g_j(z;x,y)|\le R^{9j/4-512j/4}\le R^{-125j}\le 2^{-250j}.
 \qquad (8)
```

If $`k\ge1`$ and $`8k\le L\le z`$, truncating (6) at $L$ gives magnitude at most two, or at most $`2^{-250L}`$ on a forced mismatch, by summing the geometric tail. With no observations the answer is exactly one at every truncation, even off slice by (3). Only the individual terms through $L$ will be used at nonintegral parameters.

## Verification

[Slice.lean](Slice.lean) proves the spectral cap from the scalar component bounds, and the masked-average inequality in finite coordinates given the orbit bound on each basis direction. These cover the two inequalities used in (7) before dimension estimates. Both report `propext`, `Classical.choice` and `Quot.sound`. The decomposition, equivariance and tail calculation are hand proofs.

[slice.py](slice.py) checks every permutation at sizes two, four and eight against a separately specified fixed wiring. On $(M,z)=(4,2),(5,2),(6,3),(8,2)$ it tests exact orthogonal projection products, (4) and off-slice normalization at all endpoint weights. For this check the entries of the coefficient projector for $j$-sets with intersection $t$ are obtained from their diagonal $`h_j/\binom Mj`$ and the down-map equations $`(j-t)b_{t+1}+(M-2j+1+t)b_t=0`$. At $(4,2)$ it also enumerates the masked averaging operators. One sign just before the last row in one network can give a discarded degree-two contribution of $`2/3`$ in magnitude. For the same position repeated in two or three independent networks, the maximum over positions is zero. The single-block control rules out simply asserting exact cancellation of all components above the observation degree.

```sh
python3 -B slice.py
file="$PWD/Slice.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
