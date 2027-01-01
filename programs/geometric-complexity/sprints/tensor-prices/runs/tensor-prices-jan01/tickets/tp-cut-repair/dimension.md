# How many new dimensions can a repair need?

CUT · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. Use [the original cone condition](../tp-cut-ever/ever.md#same-size-geometric-criterion) at `126bb52e37d2748e6324bfd6c7f5eda8439398a2` and [the fixed repair rule](guards.md#fixed-cone-requirement) at `529207bdf758af98c31ecf78b1581a59fb29e9a7`. Keep the supplied $P,C$ and allow **any** admissible inner polytope $R$, even a different one for each dimension budget.

## A necessary resource

For a lift projecting a polyhedron $L$ onto $R$ define its additional dimension to be $`\dim L-\dim R`$, using affine dimensions. Thus a change of coordinates or redundant equations does not affect the charge. Fibers need not be bounded. Write $f(h)$ for the least number of inequalities of any repair lift of additional dimension at most $h$.

With $`r=\lfloor n/12\rfloor\ge6`$, $k=3r$, $`d=\binom k2`$ let

```math
 N=\binom{3r}r,\qquad
 \ell=\left\lfloor\frac{d-\binom{2r}2-2}{6}\right\rfloor=\Theta(D).
```

For every integer $`q\ge2`$ there is a single physical body $P$ and comparison cone $C$ at this size satisfying the assignment, with costs
$`a=O(q\ell)`$ and $`b=O(N+q\ell)`$. They have the following properties.

* For $`0\le h\lt\ell`$, writing $s=h+1$,

```math
    \frac{s}{e}\,q^{\ell/s}\le f(h)
        \le O(\ell q^{12})+s q^{\lceil\ell/s\rceil}.                \qquad (4)
```

* In particular for $q=2$, with $`s=\min\{h+1,\ell\}`$, the full tradeoff is $`f(h)=\Theta(s\,2^{\ell/s})`$.
* For $q=N$, $P$ itself has a direct description with polynomially many inequalities in $n,a+b$. Yet **any** repair with polynomially many inequalities in $n,a+b$ requires $`h=\Omega(D)`$. This order is sufficient. This holds even using the minimum costs $a,b$ of the fixed inputs.

The unrestricted repair is cheap in these examples. They refute a dimension-restricted repair theorem and in particular rule out simply intersecting the physical body with polynomially many inequalities in its own coordinates. They leave the universal question with arbitrary additional dimension open.

## Price coordinates

Let $m$ be mass and $p$ the pair reading 12. Use $`6\ell`$ more independent linear readings, in blocks

```math
     (u_i,v_i,w_i,x_i,z_i,t_i),\qquad 1\le i\le\ell .
```

We require three properties. Together with $m,p$ they are linearly independent. With $m=1,p=0$ we can prescribe all values from a specified finite box by actual laws. Finally, all the block readings vanish on every pure mask from one fixed set of $2r$ labels omitting 1 and 2.

To see this, the [pair span](../tp-cut-visible/cone.md#a-price-exposing-at-most-one-edge) at `eb0da87baa87f1834d36e2746b42002511834e83` implies the face $`X\cap\{p=0\}`$ affinely spans $m=1,p=0$. Take $c$ in its relative interior. Annihilating this one point and all masks from the specified labels costs at most $`1+\binom{2r}2`$ linear conditions. On restriction to the variation space $m=p=0$ only the line spanned by $p$ is lost, since $m(c)=1$. Thus the required number of independent forms exists. Their map sends a relative neighborhood of $c$ onto a neighborhood of zero. Scale all forms by a common positive scalar to include the whole finite box used below. Complete $m,p$ and the scaled forms to a basis whenever an auxiliary price must be specified. This uses only real coefficients, with no change in size of the lifts.

## A product with forced and forbidden vertices

Identify linear readings with coefficient vectors. Each block of $P$ is the sum of two polytopes. For $`j\in[q]=\{1,\ldots,q\}`$ their point lists are

```math
 \begin{aligned}
 A_{ij}&=2j u_i-j^2 w_i,& A'_{ij}&=A_{ij}+j x_i+t_i-z_i,\\[0pt]
 B_{ij}&=2j v_i-j^2 w_i,& B'_{ij}&=B_{ij}-j x_i-t_i-z_i .
 \end{aligned}                                                    \qquad (5)
```

Take the hull of the two $A$ lists and the hull of the two $B$ lists separately. Write $`g=-p-m-\sum_i z_i`$. Add the interval $[0,g]$ to the sum of all blocks. This gives $P$ in pair space, physically realized by negating pair slots as in [the model](../../../../TRANSFER.md#1-the-actual-table). Each block lies in its own six coordinates, and $g$ is independent of them. The sum is linearly isomorphic to the product of the block sums and the interval. In particular the separate block points and the interval coefficient $`\theta`$ are linear readings of a point of $P$. A product of simplex lifts and the interval costs $`4q\ell+2`$.

For strings $`\sigma,\tau\in[q]^\ell`$ write

```math
 d_{\sigma\tau}=g+\sum_i(A_{i,\sigma_i}+B_{i,\tau_i}).
```

**Every off-diagonal point is mandatory.** For $`\sigma\ne\tau`$ choose one differing index $j$. At an actual price with $m=1,p=0$, set in every block

```math
       w_i=M,\qquad u_i=M\sigma_i,\qquad v_i=M\tau_i,\qquad
       M=10q(\ell+2).
```

The desired unprimed options separately beat the other unprimed labels by $M$ times a positive squared difference. At $`i\ne j`$ take $`x_i=t_i=0,z_i=1`$. At $j$ take

```math
 \begin{aligned}
 x_j&=4(\ell+2)\,\mathrm{sgn}(\tau_j-\sigma_j),\\[0pt]
 t_j&=-(\sigma_j+\tau_j)x_j/2,\qquad z_j=-(\ell+1).
 \end{aligned}
```

Both desired labels lose strictly upon priming, since the relevant signed terms before subtracting $`z_j`$ are at most $`-2(\ell+2)`$. Every competing label gains less than $M$ from priming, since $`|i'- (\sigma_j+\tau_j)/2|\le q`$ for each label $`i'`$. Also $`\sum_i z_i=-2`$ so $g$ reads one. All prescribed values belong to a finite box fixed before choosing the scale. Hence $`d_{\sigma\tau}`$ is a unique legal maximizer.

**No diagonal point can even tie legally.** If $`d_{\sigma\sigma}`$ were a maximizer, comparison with the same-label primed options in each of its two components would give $`z_i\ge\pm(\sigma_i x_i+t_i)`$. Thus every $`z_i\ge0`$. Selecting $g$ is impossible since $`p\ge0`$ and $m=1$. This excludes ties independently of other decompositions of the same point.


## One cone makes exactly the diagonal forbidden

Start with $`C_0`$ the epigraph of $P$ over the cone of $X$. This costs at most $a+1+N$ inequalities by epigraph duality and the nonnegative mask weights. In a second cone $`C_1`$ on price $y$ and height $T$ require

```math
 m\ge0,\qquad p=-(\ell+2)m,\qquad
 x_i=t_i=0,\quad z_i=w_i=m,\quad m\le u_i=v_i\le q m .
```

Set all unused basis readings to zero. Impose

```math
 T\ge m+2\sum_i H_i,\qquad
 H_i\ge(2j+1)u_i-j(j+1)m\qquad(1\le j\lt q).                        \qquad (6)
```

Here $`C_1`$ denotes the projection eliminating the auxiliary heights. At positive mass normalize to one. The support of each of the two lists in block $i$ is $`\max_{1\le j\le q}(2j u_i-j^2)`$. The primed options lose one. The extra interval contributes one. The minimum $`H_i`$ is the linear interpolation of $`j^2`$ between consecutive integers on $[1,q]$, since successive chord slopes increase. At $`u_i=j+\delta`$, $`0\le\delta\le1`$, this interpolation exceeds $`u_i^2`$ by $`\delta(1-\delta)`$, while the maximum of the tangent readings is at most $`u_i^2`$. Thus $`C_1`$ is in the epigraph, and equality forces every normalized $`u_i`$ integral. At those integers equality is possible, with a **unique** maximizing point $`d_{\sigma\sigma}`$ where $`\sigma_i=u_i`$. Zero mass gives only the zero price and a nonnegative height.

Use $`C=C_0+C_1`$. This is one homogeneous lifted cone with $`b=O(N+q\ell)`$ inequalities, containing the required graph and lying in the epigraph everywhere. At any bad contact the second contribution has nonzero price because $`C_0`$ uses genuine directions. Each maximizing point must attain equality in both contributions by adding their gaps. Thus the full maximizing face is one of the diagonal singletons and misses all legal winners. Conversely every diagonal appears by (6), at a negative pair reading $p$, so the input condition and the entire forbidden list are verified.

The lower size of $b$ for these examples matters when comparing to the actual input costs. Even the smallest lift of this $C$ needs at least $`(3/2)^r`$ inequalities. Indeed on masks from the fixed $2r$ labels in the coordinate construction every block reading is zero, $p=0$, and the interval is maximized at zero. Choose any single vertex on this common winning face. The mixed table implication of [the original cone test](../tp-cut-ever/ever.md#same-size-geometric-criterion) supplies all word losses at this vertex on these rows using $b$ factors. Its deficit vanishes there. On masks choosing one of each of $r$ pairs, record by $I$ the pairs using the first label. Mode $01$ selecting first labels in $J$ has value $`(|I\cap J|-1)(|I\cap J|-2)/2`$. Each factor avoids single hits and covers at most $`2^r`$ of the $`3^r`$ disjoint pairs by the [rectangle induction](../tp-cut-visible/cone.md#cost-and-comparison) at `eb0da87baa87f1834d36e2746b42002511834e83`. This proves the claimed lower bound. This choice of a costly cone is deliberate. No claim that such a lower bound holds for optimized $B$ is being made.

## Every admissible output needs exponentially many facets

Any repair $R$ contains all off-diagonal points and omits all diagonal points. All the latter lie in its affine hull. For strings $`\tau,\nu`$ distinct from each other and from $`\sigma`$, use
$`d_{\sigma\sigma}=d_{\sigma\tau}+d_{\nu\sigma}-d_{\nu\tau}`$.
For any distinct $`\sigma,\tau`$,

```math
            d_{\sigma\sigma}+d_{\tau\tau}
              =d_{\sigma\tau}+d_{\tau\sigma}.
```

Thus the midpoint of two omitted points is mandatory by convexity. A single affine halfspace valid for $R$ can exclude at most one diagonal. Every diagonal is therefore excluded by a different relative facet of $R$, giving at least $`q^\ell`$ facets. This conclusion does not assume $R$ is obtained by cutting vertices or that its other vertices are on any particular list.

Now let any polyhedral lift of $R$ have $`M_0`$ inequalities and additional dimension at most $h$. The preimage of a relative facet is a nonempty proper face, of dimension at least $`\dim R-1`$ because it maps onto the facet. Different facets have different preimages. Each such face in the lift has codimension at most $h+1$ and is specified by making at most that many defining inequalities tight. Indeed take a basis of its active normals in the affine hull of the lift at a relative interior point. The resulting equalities imply all active equalities there. This argument includes unbounded fibers, equations and non-coordinate projections. Therefore

```math
                  q^\ell\le\sum_{j=1}^{h+1}\binom{M_0}j .            \qquad (7)
```

In particular $`M_0\ge\ell\log_2 q`$. For $`s=h+1\le\ell`$ the right side is at most $`(eM_0/s)^s`$ by weighting the binomial expansion with $`s/M_0`$. This gives the lower bound in (4), and also controls unrestricted $h$ for the binary statement.

## Upper bound with a limited number of additional variables

Each block polytope has dimension at most six and at most $`4q^2`$ vertices. A relative facet contains an affine basis of its own hyperplane, hence there are $`O(q^{12})`$ such facets per block. Take their direct product description and the guard interval. This uses no additional variables, since block coordinates and $`\theta`$ are linear readings of the physical point.

For a point in block $i$ let $`D_i(j)`$ be its deficit at the block price $`u_i=v_i=j`$, $`w_i=z_i=1`$, $`x_i=t_i=0`$, against the maximum $`2j^2`$. This is an affine nonnegative function, zero exactly at $`A_{ij}+B_{ij}`$. It is integral on every block vertex by (5).

Partition the $`\ell`$ blocks into $`s=\min(h+1,\ell)`$ nonempty groups $I$ as equally as possible. Use variables $`c_I`$ summing to $`\theta`$ and require

```math
              0\le c_I,\qquad
              c_I\le\sum_{i\in I}D_i(\sigma_i)
                 \qquad(\sigma\in[q]^I).                             \qquad (8)
```

The sum equation leaves at most $h$ additional dimensions. If $`\theta=0`$ take all zero. A vertex of $P$ with $`\theta=1`$ outside the diagonal list has at least one block unequal to **every** matching unprimed sum. In its group every sum on the right is at least one. Set that group coefficient to one and the rest to zero. At a diagonal point every coefficient is forced to zero despite $`\theta=1`$. Consequently (8) keeps every other vertex, even all boundary winners, and misses every bad contact. This is a repair, with the upper cost in (4) absorbing the $s$ nonnegativity conditions. Exact joint payment on this new design for **all** words and vertices after one common dilation costs at most $b$ by [the unchanged-cone proof](guards.md#fixed-cone-requirement).

For $q=2$, $`s 2^{\ell/s}`$ dominates $`\ell`$ and the ceiling in (4) costs at most a factor two. For $q=N$, we have $`\log q=\Theta(n)`$ and $`\log(n+a+b)=\Theta(n)`$ from the upper costs and the common-face bound. Hence the original direct description costs polynomially in $n+a+b$. If the output has that polynomial bound too, (7) forces $`h+1=\Omega(\ell)`$, since $`\ell\log q\le(h+1)\log(1+M_0)`$ up to an absolute constant. Taking $`s=\ell`$ in (8) attains the order. The unrestricted inequality count can be reduced further to $`O(q\ell)`$ by using the original simplex lifts for each block instead of the direct descriptions.


## Comparison and verification

The projection count in (7) is the facet argument of [Conforti, Di Summa and Faenza, Lemma 5, p. 4, 2 November 2017](https://arxiv.org/pdf/1711.00891v1#page=4) ([journal](https://doi.org/10.1007/s10107-018-01358-9)). We keep the binomial sum and use relative dimensions, including for unbounded extensions. They study formulations of the hull of a union. Here we force many facets of **every** eligible output through actual strict winners and simultaneous forbidden singletons of one mixed cone. The midpoint test uses only linearity. The [earlier parabola comparison](../../reports/2027-01-01-parabola.md#a-planar-version-with-small-coordinates) at `2c97e9081444a2b8d20db1fb2552dd55402dad00` concerns prescribed planar lists and an optimum over shifts. The interpolation in (6) forces equal labels across two separate lists at a bad contact. The rectangle induction used only to check the input size follows [Kaibel and Weltge, corrected v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3).

I searched the shared semantic index for variable counts, auxiliary dimensions and projection, the academic title index for extended formulations with additional variables and for the union formulation, and checked the primary projection argument. The [earlier index coverage limits](separator.md#comparisons-and-replay) at `90edaef9c8d7aaa0a7ea29ef51bb10fa92e41ab5` apply. For arXiv 1711.00891 and the DOI the November 2026 S2AG return included seven citing papers, OpenAlex data dated 30 December 2026 included nine, and reference returns were empty. The rectangle source and both-edition search are recorded in [the prior comparison](../tp-cut-visible/cone.md#cost-and-comparison). Priority and independent review are open.

[Dimension.lean](Dimension.lean) checks diagonal exclusion under weak inequalities, the chord and tangent implication, injection of forbidden strings into separating inequalities, and the binomial count from the resulting injective small-set codes (permitting the empty code). All four trust-zero reports use only `propext`, `Classical.choice` and `Quot.sound`. [Exact finite checks](pairs.py) exercise 30,378 string pairs over four alphabets, 408 block endpoint tuples, the integer contacts and the group count test. They use the stated block coordinates. The legal coordinate embedding, cone and lift constructions, face count geometry and unrestricted payment argument are hand proofs.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-cut-repair
python3 -B "$d/pairs.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Dimension.lean")
```
