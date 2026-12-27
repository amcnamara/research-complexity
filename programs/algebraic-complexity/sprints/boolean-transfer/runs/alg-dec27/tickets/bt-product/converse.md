# How closely does the product track the graph polynomial?

Use the [incidence construction (5)](lower.md) on a loopless graph without isolated vertices. Write $`\Delta=\max_v d_v`$. There is an **unconditional two-way comparison** over $`\mathbb F_2`$ in the exact binary gate model.

```math
 \frac{C(Z_{G,q})}{(k+1)^2}
 \ \le\ C(L)\ \le\ C(Z_{G,q})+O(2^\Delta N).
 \qquad (13)
```

In particular the reverse substitution costs only linearly many additional gates at bounded degree. This controls the entire formal representative, including all the terms discarded by the lowest-degree test. The first inequality is (6).

## Recovering every degree from the same state sum

Fix a vertex $v$, suppress its name, and put $`S_{e,j}=\sum_{b:\ b_e=j}Y_{e,b}`$. When $B$ chooses label $j$ on edge $e$ and $A$ chooses tuple $a$ at this vertex, the local reduced factor is

```math
 Y_{e,a}\left(S_{e,j}+{\bf1}_{a_e=j}(1+Y_{e,a})\right).
```

If $`a_e=j`$ the extra term cancels the square in the product and restores its linear term. Different incidences use disjoint variables. Condition on all labels in $B$, multiply over incidences, and sum the choices in $A$ independently at every vertex. This proves the formal identity

```math
 L(Y)=Z_{G,q}(H),\qquad
 H_{v,c}=\sum_{a\in P_v}\prod_{e\in E_v}
  Y_{v,e,a}\left(S_{v,e,c_e}+{\bf1}_{a_e=c_e}(1+Y_{v,e,a})\right).
 \qquad (14)
```

To tabulate without enumerating all pairs $a,c$, expand the brackets by the subset $`D\subseteq E_v`$ of incidences using the correction. Prepare the partial sums

```math
 J_{D,b}=\sum_{a:\ a|_D=b}
    \left(\prod_{e\in E_v}Y_{v,e,a}\right)
    \prod_{e\in D}(1+Y_{v,e,a}).
```

For each $D$, each tuple contributes to just one bucket. Then assemble

```math
 H_{v,c}=\sum_{D\subseteq E_v}J_{D,c|_D}
                  \prod_{e\in E_v\setminus D}S_{v,e,c_e}.
```

Per subset this costs $`O(d_v q^{d_v})`$ binary gates to prepare **all** buckets and add their contributions to **all** output entries. The marginal sums are computed once. Sum over subsets and vertices to prove (13). The intermediate polynomials can contain squares. No quotient operation is allowed in the circuit.

**A second transfer if a border lower bound is available.** Apply the incidence projection in (6), multiplying each projected input by a formal parameter $z$. For each nonzero scalar $z$ in the algebraic closure, multiply the result by $`z^{-k}`$. This uses at most one extra output gate and $O(N)$ scalar multiplications. The new output coefficients are polynomial in $z$, since all terms before scaling have order at least $k$. At zero the resulting coefficient vector is exactly $Z_{G,q}$. A polynomial curve with its nonzero points in a closed set has its zero point there as well, over this infinite field. Taking the component of degree $d gives the same argument in the degree-component border model. Thus a lower bound in that model loses only an additive $O(N)$ to give a bound on exact size for $L$. The exact-to-exact estimate (6) remains available without any premise about borders.

## A classical benchmark at two labels

Take the ordinary square grid of side $n\ge2$ with binary edge alphabet. Here $`N=\Theta(n^2)`$ and $`k=4n(n-1)=\Theta(N)`$. There is a direct projection of $`Z_{G,2}`$ onto the all-subsets clique polynomial

```math
 K_n(X)=\sum_{S\subseteq[n]}\prod_{\substack{i,j\in S\\i\lt j}}X_{ij}.
 \qquad (15)
```

At site $`(i,j)`$ enforce equality among its horizontal labels, and separately among its vertical labels. Each direction has at least one edge even at a corner. Denote the resulting bits by $h,v$. At diagonal sites require $h=v$. Give invalid entries zero, and valid entries weight $`X_{ij}`$ if $`i\lt j`$ and $h=v=1$, otherwise one. The horizontal bits are constant along rows and the vertical bits along columns. The diagonal identifies the two lists. Each bit vector has exactly one edge assignment, proving (15). The empty set and singletons together contribute $n+1$ to the constant coefficient before reduction modulo two. None of these multiplicities is removed by a promise.

**EXT-CLIQUE · classical completeness input.** [Hrubeš, 2015 author version, Section 5.1, Theorem 10](https://users.math.cas.cz/~hrubes/PDFs/Mult.pdf#page=8) gives VNP-completeness of (15) under polynomial projections over every field, including $`\mathbb F_2`$. See also the [journal record](https://doi.org/10.1145/2940323). Using just this completeness input, the binary-grid representative family in (5) is outside VP **if and only if** VP differs from VNP over $`\mathbb F_2`$.

Indeed, if these representatives had polynomial-size circuits, (6) and (15) would put the complete family in VP. Conversely, the representatives lie in VNP. For the latter, with $f=AB$, use

```math
 L(Y)=\sum_{b\in\{0,1\}^N} f(b)
   \prod_{i=1}^N\big(b_iY_i+(1-b_i)(1-Y_i)\big).
```

The summand is of polynomial size and degree in $b,Y$. The sum is multilinear in $Y$ and agrees at each cube point, as in [Hrubeš, Proposition 3](https://users.math.cas.cz/~hrubes/PDFs/Mult.pdf#page=3). The same calculation applies to all polynomially bounded families of our read-once products. The reduction from the grid to the canonical representative uses coefficient extraction. We make no claim of projection-completeness for the representative.

**Range at this parameter.** The cofactor bound can be exponential in $N$ when $k$ is proportional to $N$. For this particular binary-grid example (13) and the ordinary row sweep instead give $`2^{O(\sqrt N)}`$ gates. To see this, process vertices in row-major order and keep the partial sums indexed by labels on the current boundary. At most $n+1$ grid edges cross a prefix, and each step introduces at most two new labels. Multiply by the chosen vertex entry and add over forgotten labels. This costs $`O(n^2 2^{n+3})`$. The classical comparison gives no specific growth rate in that interval.

**Prior scope.** [Brand et al., CCC 2026, Lemma 25](https://doi.org/10.4230/LIPIcs.CCC.2026.11) use row and column transitions to project the permanent from a binary grid. In characteristic two the permanent is the determinant. [Huang v2.1.0, Section 6](https://zenodo.org/records/25536683) already represents directed Hamiltonian cycle with unit multiplicities on a binary grid of side $`O(n\log n)`$. That gives a different route to binary-grid universality. We use (15) to isolate the classical characteristic-two premise and give a direct check of the boundary conditions. The additional step for this ticket is the comparison with the **single overlapping product**, including the upper inequality of (13).

## What the earlier read-twice obstruction already implies

A second comparison needs no graph. Take any arithmetic **formula** using $n$ distinct variables, each at most twice, of which $b\ge1$ occur twice. Write $f$ for its function on the cube. There exists a product of two read-once formulas on $n+4b$ variables, of smaller degree at most $2b$, whose representative $L$ satisfies

```math
 C(L_f)\le 7C(L)+3b .
 \qquad (16)
```

For the first factor replace the two occurrences of each repeated variable $x$ by separate inputs $y,z$ for that pair. For the second factor take the product, one per pair, of

```math
 (y+p)(z+r)+w
```

with private fresh $p,r,w$ for each pair. Only $y,z$ are shared per block. This construction uses five leaves and four gates per block in the second factor, $b-1$ gates between blocks and a root product. It adds $5b$ gates. Its source is over the binary field.

After taking the multilinear representative of this product, substitute

```math
 p=r=1+x,\qquad w=x+x^2,\qquad
 y=\alpha,\qquad z=1+\alpha,\qquad
 \alpha^2+\alpha+1=0 .
```

Use $`\mathbb F_4`$ for this calculation. On pair inputs $`(0,0),(0,1),(1,0),(1,1)`$ the block values after substituting the private inputs are $`1+x,0,0,x`$. Substitution of private inputs commutes with reducing the pair because the private variables were multilinear and disjoint from all other factors. The interpolating basis weights on the two diagonal assignments at $`(\alpha,1+\alpha)`$ are both one. The off-diagonal terms vanish by the block values. Thus the pair contributes exactly the original zero and one restrictions weighted by $1+x$ and $x$. This is a polynomial identity with the other variables still free. Apply it successively to all pairs, leaving the single-use variables unchanged, to obtain $`L_f`$. [Lean verifies the four-term identity](Glue.lean).

Represent extension elements in the basis $`1,\alpha`$. Addition takes two base-field gates. For multiplication the output coordinates of $`(u+v\alpha)(s+t\alpha)`$ are $`us+vt`$ and $`ut+vs+vt`$, at most four multiplications and three additions in all. The private values cost three gates per block over the base field, giving (16) by reading the constant coordinate. The argument permits any formal circuit for the new representative.

The [repository's earlier TENSOR-2READ construction](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/branches/tensor.md#read-twice-monotone-3-cnf) produces a hard read-twice monotone formula conditional on EXT-GRID. Arithmetize each OR by $`1+(1+a)(1+b)`$ and AND by multiplication to preserve occurrences. Its conflict graph contains triangles, so grouping its unmodified clauses into two disjoint-read classes would fail. Equation (16) supplies a separate route to the qualitative result by changing the inputs. It gives no useful expander exponent in the smaller degree for that large conflict graph. Here the direct graph constructions control $k$ in terms of the **original** graph and the incidence version has no private variables.

## The fixed-degree exponent is a bounded-degree graph question

Here is an unconditional comparison for deciding where a better exponent would have to come from. For $k\ge1$ let $`P_k(N)`$ be the maximum of $C(L)$ for the read-once question on at most $N$ variables and smaller degree **at most** $k$. Define

```math
 \begin{aligned}
 \beta(k)&=\limsup_{N\to\infty}\log_N(1+P_k(N)),\\[0pt]
 \gamma(k)&=\max_H\limsup_{q\to\infty}\log_q(1+C(Z_{H,q})).
 \end{aligned}
```

Here $H$ ranges over loopless graphs without isolates, of maximum degree at most three and with between one and $k$ edges. There are finitely many up to isomorphism. The symbol $`\gamma`$ here refers only to these graphs. Then

```math
 \gamma(k)\le 3\beta(2k),
 \qquad
 \beta(k)\le \max\{7,2\gamma(5k)\}.
 \qquad (17)
```

The first inequality follows from (5) and (6) with $`N\le 2k q^3`$ and extraction cost at most $`(2k+1)^2`$. For the other direction take the two ordered shapes at $t\le k$ in [the marked expansion](upper.md), $t\ge1$. Sum over the $t!$ bijections between their leaves. For each bijection take both trees as a graph and add its matching edges. This graph has degree at most three and $`2(2t-2)+t\le5k`$ edges. On each tree edge transmit the two endpoint states and on a matching edge transmit the common variable identifier. Pad to one alphabet of size $`\lceil cN^2\rceil`$ for an absolute constant $c$.

At each node sum over its possible states, check all incident codes against that state, and multiply its weights including path weights for edges to its children. Each valid state assignment fixes all wire labels. Each valid pair of embeddings occurs in exactly one bijection because each variable is read once per tree. Thus the required sum for a fixed bijection is one state sum with polynomial entries. There are $`O_k(N^6)`$ table entries and $O(N)$ possible states per entry. The weights for each state use constantly many precomputed values. This gives the exponent seven including preparation. For fixed $k$ the numbers of terms, shapes and bijections are constants, and the choice of graph ranges over a finite list. Taking the limsup proves (17).

The bound using $t!$ here is solely for **fixed** $k$ as $`N\to\infty`$. It does not replace the list grouping in [the uniform bound](rate.md). In particular, a further improvement for the fixed-degree exponent transfers, up to constant rescaling, in either direction between these two problems.
