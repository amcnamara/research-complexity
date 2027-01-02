# Dense quadratic observations and the entrywise endpoint

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** Two extensions of [the exact collision](collision.md) have different guarantees. Both are on the **full signed promise** and allow any one positive shift. Write $`a=\lceil r^{1/4}\rceil`$, $`c=\lfloor r^{1/8}\rfloor`$ and $`3\le h\le(\log_2 r)/32`$ as there. All statements are for sufficiently large sizes.

1. Add $c$ shared dense quadratic signs, exposed at once, to the whole adaptive test. Every subsequent choice may use their entire joint value. There are still two uniform promised lists with **identical joint laws** of those signs together with any $c$ further outputs. In particular no strict norm reserve can be obtained for the associated unit Gram error.
2. Separately, let **all** $`s\le e^c`$ output signs use [the more general formula for selecting cuts](collision.md#operations-covered), including arbitrary dense binary degree below $h$. Without any spectral hypothesis the normalized Gram error has $`\gamma_2\ge1-\exp(-\Omega(r^{5/8}/\log r))`$. The [entrywise endpoint](../cc-reflect-suffix/threshold.md) fails at **every** product width, even for certain nonsymmetric total errors. The quantitative estimate alone leaves extremely small norm savings open. A condition on the pair-product Gram matrix below gives exact collisions in this larger family as well.

## Shared dense signs, with branching

Take the exact model of [collision.md](collision.md#operations-covered). Grant also up to $c$ signs of arbitrary quadratic polynomials over the two-element field in arbitrary Boolean star observations. These polynomials are fixed before the other decisions. There is **no interaction bound** for them. Conditional on the value of these signs the rest of the model is unchanged, but the entire query strategy and every output formula can differ across values.

In the [placement proof](collision.md#choose-labels-and-slots-simultaneously-for-all-products) use all $`2^c`$ conditional strategies simultaneously. The union still costs $`\exp(O(a))`$ against $`\exp(-\Omega(a\log r))`$. In [the reply proof](collision.md#positive-replies-on-a-whole-subcube) pay the same factor again, and leave

```math
                         b'=\lfloor r^{9/16}\rfloor
```

segments free. We have $`hb'+c=o(l)`$ since $`l=\Omega(r^{5/8}/\log r)`$ is the number of intervals. All ordinary queries on all the fixed reply paths have strictly positive loss on this subcube. The proof makes no assumption that the dense signs are independent of this event.

Keep three columns $`x,y,z`$ of the free segments, setting any others to ones. The promise is determined by the parity of a constant plus $`\sum_j x_j y_j z_j`$. Each dense sign now has a quadratic binary exponent $`Q_i(x,y,z)`$ by [star locality](twins.md#locality-of-the-varying-entries). For its $z$ part form the alternating bilinear form

```math
 B_i(u,v)=Q_i(0,0,u+v)+Q_i(0,0,u)+Q_i(0,0,v)+Q_i(0,0,0).
```

Use binary arithmetic in this argument. There is a common subspace of dimension $`k\ge b'/(c+1)`$ on which all these forms vanish. Indeed from dimension $j$ impose orthogonality to each basis vector for every form. There are at most $`cj`$ equations, leaving dimension at least $`b'-cj`$. If this exceeds $j$, add a vector outside the old space. Alternation supplies the remaining self condition.

Write $`z=Vw`$ in any basis of the resulting subspace, with $V$ of full column rank $k$. For each dense sign, its exponent in $w$ is affine and its linear coefficient is a vector affine in $`x,y`$. The vanished polar forms remove all quadratic cross terms in $w$, and squares of binary bits are linear. Denote the resulting frequencies by $`L_i(x,y)`$.

**A frequency avoidance bound.** For independent uniform $`x,y`$ and **every** affine vector function $L$ of them,

```math
 \Pr[V^\top(x\odot y)=L(x,y)]\le (3/4)^k ,                      \qquad (17)
```

where $`\odot`$ is coordinatewise multiplication. Expand the equality indicator as the average of parity signs indexed by $`u\in\{0,1\}^k`$. For index $u$ each nonzero position of $`Vu`$ contributes an absolute bias of $`1/2`$ by the four-entry table of a product plus affine bits. Other positions cost at most one. Keep just $k$ independent rows of $V$. Their values on uniform $u$ are uniform on $k$ bits. Averaging $`2^{-\mathrm{weight}}`$ on those rows gives (17).

For each branch, project the character supports in [the short product count](collision.md#exact-distributions-on-the-two-lists) to $w$. They are fixed before varying $`x,y`$, since only the restrictions to the $z$ coordinates and the map $`V^\top`$ enter their frequencies. A product of any subset of the shared dense signs adds a sum of some $`L_i(x,y)`$. Across branches and subsets this gives at most

```math
                   2^{2c}(1+e^c e^a 4^{2a})^c
                              =\exp(O(r^{3/8}))
```

possible affine predictions. The same count includes the indicators of dense sign patterns by Walsh expansion on those signs. Since $`k=\Omega(r^{7/16})`$, (17) allows a single $`x,y`$ avoiding every prediction. The target frequency is nonzero by inclusion of the empty product. Uniform $w$ on its two opposite parity halves gives the stated matching laws on two lists of $`2^{k-1}`$ distinct words. Indeed multiply each conditional product by its branch indicator and sum over branches. This also allows later choices of which outputs to read to depend arbitrarily on the dense signs. The [one-sided total-column argument](collision.md#consequence-for-changed-products) applies to their combined observation space with the same degree budget on ordinary taps and arbitrary dependence on the shared signs.

For instance entire libraries of products of the same $c$ quadratic signs can be used with no count of their pair interactions. If the quadratic signs are supplied by ordinary shared Boolean gates the [payment](payment.md) counts every gate once, including every branch selected by the network. The proof gives the extra observations and conditional formulas for free to the obstruction. It supplies no free circuit for evaluating an arbitrary star function.

## Dense signs as separate outputs

Now drop the additional branching model and allow every final output itself to have form (11) in [collision.md](collision.md#operations-covered), with both term count and coefficient absolute sum at most $`e^a`$. Use at least one output, including a constant if needed. The same results below also apply if the outputs of the original sparse model are intermixed, even with their unbounded combination coefficients. For those, use their Walsh support bound and the fact that they are signs.

Use the full placed cube of $`mh`$ bits with the uniform law, **before** fixing segments. Write $`W=(-1)^{\sum_j u_j}`$ for its class sign, negative genuine and positive forbidden. Let $T$ be the vector of the $s$ output signs. Let $`\mu,\nu`$ be uniform conditional on $`W=-1,+1`$ respectively. Then for an absolute constant $`C\gt0`$, and all sufficiently large $r$, set $`\zeta=\exp(-Cr^{5/8}/\log r)`$. We may choose $C$ small enough that

```math
 |\mathbb E W|\le\zeta,\qquad
 |\mathbb E W T_i T_j|\le\zeta,\qquad
 \left|\mathbb E_\mu T_i T_j-\mathbb E_\nu T_i T_j\right|\le\zeta
                      \quad\text{for all }i,j .                \qquad (18)
```

To see this while keeping actual adaptive outputs, first restrict to the successful reply path. Its formula on the whole cube decomposes into degree below $h$ phases of coefficient absolute sum $`\exp(O(a))`$ per output, using the same matching proof and both query and output formulas in the union. Thus the expected signed product against $W$ is bounded by $`\exp(O(a)-2m/4^h)`$ by (12). This uses the sign formulas **on the path**. If a final output formula is required to equal a sign only when the path is followed, its value elsewhere is still bounded in absolute value by $`\exp(O(a))`$ in the bounded model. In the unbounded sparse model the support bound alone need not control its value off the path. For that case, if a function has $`d_0`$ Walsh coefficients, then $`\|F\|_\infty^2\le d_0\mathbb E|F|^2`$ by Cauchy–Schwarz. If $`|F|=1`$ off an exceptional fraction $`\rho`$ then $`\mathbb E|F|^2\le 1+\rho d_0\mathbb E|F|^2`$. Here $`d_0=\exp(O(a))`$ and $`\rho\le e^c 2^{-l+o(1)}`$ from (13). Thus its coefficient absolute sum is at most $`\sqrt{2d_0}`$ by Parseval. In either case switching to the actual outputs costs at most $`\rho\exp(O(a))`$. This proves the first two bounds after reducing $C$ as needed. For the last one, subtract the conditional means using the probabilities $`(1\pm\mathbb EW)/2`$ and absorb the constant factor by reducing $C$ again.

## A diagonal comparison for arbitrary products

Let $P$ be **any** list of $u$ nonnegative products on the promised rectangle, $`e\gt0`$ any common shift and $D$ the physical or packed square. Write $`E=(P-D)/e+1`$ for the normalized total error. Assume only that each forbidden column has a coefficient vector $`a_y`$ with

```math
 E_{xy}=T(x)^\top a_y\quad(x\in X),\qquad
 T(y)^\top a_y\ge1,\qquad
 \left(\mathbb E_\nu\|a_y\|^2\right)^{1/2}\le \exp(c).     \qquad (19)
```

A bound on all columns suffices. Normalized Gram errors with arbitrary nonnegative weights summing to one satisfy this with bound one. There is no restriction on the functions in any individual product.

Let $`R,S`$ have rows $`\sqrt{\mu_x}T(x)^\top`$ and $`\sqrt{\nu_y}T(y)^\top`$ respectively on the two supports. Let $`A=R^\top R`$, $`B=S^\top S`$. Then $`\|A-B\|_F\le s\zeta`$. There is a contraction $O$ from the first support space into the second with

```math
               \|OR-S\|_F^2\le \sqrt{s}\|A-B\|_F
                                         \le s^{3/2}\zeta .     \qquad (20)
```

For the proof write $`R=U\sqrt A`$ and $`S=V\sqrt B`$ by polar decomposition with partial isometries, and take $`O=VU^\top`$. Then $`OR=V\sqrt A`$ even at rank drops. For eigenvalues $`a_i,b_j`$ and squared overlaps $`p_{ij}`$ of orthonormal eigenbases,

```math
 \begin{aligned}
 \|\sqrt A-\sqrt B\|_F^2
 &=\sum_{ij}p_{ij}(\sqrt{a_i}-\sqrt{b_j})^2\\[0pt]
 &\le\sum_{ij}p_{ij}|a_i-b_j|
 \le\sqrt{s}\left(\sum_{ij}p_{ij}(a_i-b_j)^2\right)^{1/2}
 =\sqrt{s}\|A-B\|_F .
 \end{aligned}
```

Take $Z$ with rows $`\sqrt{\nu_y}a_y^\top`$ and let $`M=RZ^\top`$ be $E$ weighted by square roots of the two probability vectors. Test its trace norm $`\tau`$ against $`O^\top`$, using (19) on the diagonal and (20) to get

```math
 \gamma_2(E)\ \ge\ \tau\ \ge\ \langle OR,Z\rangle_F
    \ge 1-s^{3/4}\sqrt\zeta\exp(c)=1-\eta .                     \qquad (21)
```

Indeed the first bound follows by inserting the probability weights into any vector factorization. Each weighted Frobenius norm is bounded by the respective maximum vector norm, and the product bounds the trace norm by singular value duality. Here the two measures are uniform on their supports, as in [Linial, Mendelson, Schechtman and Shraibman, Lemmas 3.4–3.5](https://www.cs.huji.ac.il/~nati/PAPERS/complexity_matrices.pdf#page=10). The root estimate in (20) is included to avoid any additional operator inequality hypothesis.

At entry error $`|E_{xy}|\le1/\sqrt{u+4}`$ one has $`\|M\|_F\le1/\sqrt{u+4}`$. Its rank $k$ is at most $s$ and at most $`u+3`$, by (19) and the expansion of the shifted square. Hence

```math
                    \tau^2\le\frac{k}{u+4}
                            \le\frac{k}{k+1}\le\frac{s}{s+1}.
```

But $`2(s+1)\eta\lt1`$ at large sizes, contradicting (21). This works even if the list is compressed or padded. It cannot meet the entrywise endpoint at **any width** under (19). The same argument with a larger column coefficient bound multiplies the loss term accordingly. Magnitude is a separate condition from bit length. Exponentially large coefficients can still use polynomially many bits.

## When the larger library also gives exact matching moments

On the full placed cube used in (18), let $F$ collect the constant and all distinct pair products of taps, identifying equal or opposite functions and keeping one representative. Keep the constant with its positive sign. Put $`p=|F|`$ and $`G=\mathbb E FF^\top`$. If the least **positive** eigenvalue $`\lambda`$ of $G$ satisfies

```math
                              \lambda\gt p\zeta,                 \qquad (22)
```

there are distributions on the two actual lists with identical second moments of $T$. They need not be the uniform ones.

Indeed $`b_0=\mathbb E FW`$ lies in the range of $G$ since each kernel vector gives an identically zero combination. By (18), $`\|b_0\|\le\sqrt p\,\zeta`$. Take $v$ solving $`Gv=b_0`$ perpendicular to the kernel. Then $`|F^\top v|\le p\zeta/\lambda\lt1`$. Thus $`W-F^\top v`$ has exactly the signs of $W$ and is orthogonal to every product and to the constant. Normalize its two parts to get the measures. This extends the [earlier parity projection](https://github.com/amcnamara/research-complexity/blob/ff2e74ce65c228a99d5a7e01a13c140662e4ee05/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/reports/2027-01-02-local-gram.md#why-the-cheap-parity-list-cannot-use-this-reserve). The strict norm obstruction of [the total-column comparison](collision.md#consequence-for-changed-products) now applies to arbitrary linear combinations of $T$, with no bound on column coefficients. The proof of that comparison uses only equality of expectations of squares, so nonuniform weights cause no change.

For a sufficient example, suppose the direct outputs on this section are signs of binary quadratic polynomials. Assume every difference of two distinct retained exponents for $F$ is either nonconstant affine or has polar rank at least $`2\log_2(2p)`$ over the two-element field. Then each off-diagonal entry of $G$ has magnitude at most $`1/(2p)`$. In fact square the bias of the difference sign by translating by a uniform independent vector. Averaging over the base point kills each translation outside the kernel of the polar form, so the squared bias is at most the kernel fraction. A nonconstant affine sign has zero bias. The off-diagonal absolute row sums are below $`1/2`$, giving $`\lambda\ge1/2`$ by the quadratic form bound. Since $`s\le\exp(c)`$ this implies (22) for large sizes. Such an example can be dense. More generally (22) allows exact linear dependencies among products. It is a sufficient condition only. A dense direct library escaping this projection needs a tiny positive eigenvalue on every applicable placement. No conditioning theorem for all libraries is asserted.

## Scope and checks

All three calculations use the nonlinear signs at the endpoints, before forming any error table. The two moment obstructions allow arbitrary replacements satisfying the same total-column conditions. They leave arbitrary positive shifts available. Neither the restriction on the diagonal continuation nor the observation bounds follow from width alone. In particular the [local norm repair](https://github.com/amcnamara/research-complexity/blob/ff2e74ce65c228a99d5a7e01a13c140662e4ee05/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/reports/2027-01-02-local-gram.md#turning-the-reserve-into-nonnegative-products) can still use an exponentially small reserve with polynomial logarithmic cost. The trace comparison does not rule out that regime.

I checked the normalized trace estimate and dual inequality in the primary text at the link in (21). The local semantic and offline academic search for factorization and trace norms identified [the 2007 publication](https://doi.org/10.1007/s00493-007-2160-5), with partial citing records and empty references in the [slices described here](collision.md#comparison-and-verification). No paired preprint identifier surfaced. The root bound also follows from the stronger Powers–Størmer inequality. The [1970 publication](https://doi.org/10.1007/BF01645492) did not resolve in that local citation graph and I did not verify that original proof. Equation (20) needs only the displayed eigenbasis calculation. No priority or independent verification claimed.

[Dense.lean](Dense.lean) verifies the scalar root estimate, weighted square bound, simultaneous rank caps, strict endpoint contradiction and scalar projection margin. All five declarations use only `propext`, `Classical.choice` and `Quot.sound` at trust zero. [dense.py](dense.py) checks the binary calculations on 21,760 contexts and 344 affine predictions including offsets, then an example with common dimension five, two shared quadratic signs and equal joint laws on two lists of 16. Its 96 NumPy 2.2.6 diagnostics check the contraction, pairing and rank bounds at tolerance $`10^{-9}`$, including singular cases. Only the binary tests are exact. General subspaces, distributions, asymptotics, spectral and trace arguments are by hand.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-features
.research-cache/venv/bin/python -W error -B "$d/dense.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Dense.lean")
```
