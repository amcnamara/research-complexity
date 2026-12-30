# A matching image with every comparison pattern exposed

For every sufficiently large dimension $D$ there is a rational full-dimensional polytope $P$ with an exact homogeneous scalar support graph using

```math
G=mh+Lb=(1+o(1))D\log_2 D
```

binary maxima. It has exactly $`2^G`$ vertices, so **every** signed affine and binary maximum graph computing its support on all real prices needs at least $G$ physical maxima. There is a linear image from a polynomial-size simple bipartite perfect matching polytope. The image coordinates need not be binary. We also give a lift with $2G$ inequalities that makes the ties explicit.

Use the parameters

```math
\begin{aligned}
m&=D-1,\quad L=\lfloor m/2\rfloor,\quad h=\lceil\log_2\log_2 D\rceil,\quad q=2^h,\\[0pt]
b&=\lceil 2\log_2 D\rceil,\qquad N=2^b .
\end{aligned}
```

Here $`m\ge40`$ suffices for the geometry. The graph construction itself needs only $`m\ge2`$ and $`h,b\ge2`$, which allows small replays. The prices are $`w=(x_1,\ldots,x_m,z)`$. Write $`[s]_+=\max(0,s)`$. Count each such operation once, even when many later gates read it. All linear operations over the reals and fan-out are free.

## Independent folds, shared outputs

For each $i$ start at $`T=x_i`$. For $`j=1,\ldots,h`$ set

```math
\begin{aligned}
p_j &= 2^{2^{j-1}},\qquad a_j=1+1/p_j,\quad e_j=1+p_j,\quad f_j=(p_j-1)/(p_j+1),\\[0pt]
u_{ij} &= [T-f_j z]_+,\qquad T\gets -z+a_j(f_j z-T)+(a_j+e_j)u_{ij}.
\end{aligned}
```

Denote the final value by $`F_i`$. At $z=1$ each step maps both closed pieces of $`[-1,1]`$ onto that interval. The turning point goes to $-1$ and both endpoints go to $1$. Thus each of the $q$ bit patterns on one coordinate occurs on an open interval mapped bijectively onto $`(-1,1)`$. Its derivative in $`x_i`$ has absolute value

```math
\Big(\prod_{j=1}^h a_j\Big)\prod_{j\ \mathrm{right}}p_j.
```

Binary expansion gives $q$ distinct magnitudes, hence $q$ distinct signed slopes. Two adjacent intervals meet at exactly one tied comparison. After the first tie, all remaining inputs are endpoints and all remaining comparisons are strict. This uses the iterated triangle-wave idea of [Telgarsky, Lemma 3.8](https://arxiv.org/pdf/1602.04485v2) with unequal slopes to distinguish the branches.

Mix the **same** $m$ outputs into $L$ pairs using

```math
\rho_i=1+i/m^2,\qquad B_{i\ell}=\rho_i^{\ell-1},\qquad
(X_1,Y_1,\ldots,X_L,Y_L)^{\mathsf T}=B^{\mathsf T} F .
```

Here $`1\le i\le m`$ and $`1\le\ell\le 2L`$. Any $k$ rows of the first $k$ columns give an invertible Vandermonde matrix. In particular the map to all pairs is onto.

## Polygon comparisons

For each pair compute the support $`S_b(X,Y)`$ of the polygon with vertices $`(a,a^2)`$ for $`0\le a\lt N`$ integral. Use the [one-comparison recursion](../path-overlap/chain.md) at `31334b76b48a81bc975402d7b1da71891239b2e1`. With $`d_j=2^j-1`$, start at level $b$ and descend with

```math
g_j=[X+d_jY]_+,\qquad S_j(X,Y)=d_jg_j+S_{j-1}(X-2g_j,Y),\qquad S_0=0.
```

Indeed the difference of the scores at $`d_j-a`$ and $a$ is $`(d_j-2a)(X+d_jY)`$ for $`0\le a\le d_{j-1}`$. The factor is positive. Both choices remain at equality. Compare [Bogomolov et al., Lemma 1](https://arxiv.org/pdf/1401.8138v2) on extended formulations of cyclic polygons.

Every vertex wins uniquely near $`(2a,-1)`$ by completing the square. The successive reflections give a bijection of the $b$ comparison bits to the $N$ indices, since at each step the lower half and its reflection partition the indices. Hence every bit pattern is strict somewhere. At the origin all $b$ comparisons tie.

Fix **any** front pattern and independently prescribe any polygon vertex in every block. Choose the displayed strictly exposing prices, take a linear preimage under $`B^{\mathsf T}`$ and scale by a common small positive factor so that every $`F_i`$ is interior to $`[-1,1]`$. Invert the chosen intervals at $z=1$. This realizes all $`2^G`$ global masks strictly. The same argument allows any subset of blocks to have pair zero, and any other block to expose an edge.

## Making all patterns vertices of one support

Keep these comparisons fixed. Write them in topological order with fresh indices $`1\le i\le G`$ after absorbing all linear operations,

```math
s_i=r_i\cdot w+\sum_{j\lt i} A_{ij}u_j,\qquad u_i=[s_i]_+,\qquad H(w)=\sum_i c_i u_i.
```

Here $u$ includes the polygon hinges and their coefficients $`c_i=d_j`$ are already specified by their levels. We choose the **front** coefficients below. In reverse order define a bounded polytope of multipliers by

```math
0\le t_i\le \ell_i(t)=c_i+\sum_{l\gt i} A_{li}t_l. \qquad (1)
```

Every permitted later choice leaves a strictly positive width. In a polygon block the width at level $j$ is $`d_j-2\sum_{v\lt j}t_{(v)}`$ with $`t_{(v)}`$ the same block's multiplier at level $v$. By induction the sum through level $`j-1`$ is at most $`d_{j-1}`$. Thus the width is at least one, and adding at most that width to the sum gives at most $`d_j`$. Set $`U_i=d_j`$ there. At front indices choose, in reverse order,

```math
c_i=L\Big(1+\sum_{l\gt i}\lceil |A_{li}|\rceil U_l\Big),\qquad U_i=2c_i .
```

Then $`1\le \ell_i\le U_i`$ by induction. This even holds with every front coefficient divided by $L$, a margin used below. The raw coefficients have polynomial bit length by the explicit folds, powers and linear substitutions. For instance each substituted coefficient is a sum over paths with common denominator dividing the product of the edge denominators and at most exponentially many terms in the graph size. Reverse rounding increases the maximum bit length of the bounds by only a polynomial amount per step. The unabsorbed circuit uses $`O(mL+G)`$ wires with shared pair values, and maximum depth $h+b$ counted in binary maxima.

Let $P$ be the image $`t\mapsto \sum_i t_i r_i`$ of (1). Substitution gives for every real price

```math
H(w)-\sum_i t_i(r_i\cdot w)
=\sum_i\big((\ell_i-t_i)u_i+t_i(u_i-s_i)\big)\ge0. \qquad (2)
```

The maximizing multipliers choose upper endpoints for positive inputs, zero for negative ones and the full allowed interval at a tie. These choices are possible in reverse order. Thus $`H=h_P`$, including the entire exposed face at each price. Each endpoint mask gives one point and distinct masks give distinct multipliers by positivity. Every strict price has only its mask as optimizer. Since every mask occurs strictly, their images are distinct exposed vertices. Conversely choosing endpoints always suffices, so these are all the vertices. At any price the winning vertices correspond exactly to all compatible masks.

The image spans $D$ dimensions. Keeping later endpoints fixed, earlier ones zero and varying just endpoint $i$ gives a difference $`\ell_i r_i`$. The first two front rows on each coordinate span its $`(x_i,z)`$ plane. With the first hinge set to zero, the second input at $`x_i=f_1,z=1`$ equals $`-1-f_2`$ while the first vanishes. Finally any graph with $M$ maxima has at most $`2^M`$ affine expressions obtained by fixing all slots. Every vertex form must occur among them since it wins on an open set. This proves minimum size even with arbitrary biases and complete redesign. For an all-real uniformly bounded additive error, dividing along rays by their positive scale and taking the limit gives an exact homogeneous graph at no extra maximum cost. Claims about ties for that reduction concern the limiting graph.

## Explicit tractable realization

Split the front correction equally over the $L$ block supports. For a single block fix a polygon endpoint mask, or equivalently an index $a$. The expression for that index is

```math
aX+a^2Y+\frac1L\sum_{i\ \mathrm{front}}c_i u_i .
```

With the polygon endpoints fixed, substitution of the linear expression for the chosen index gives the corresponding back multipliers in (1). Indeed setting a hinge formally to zero or its input and collecting coefficients backwards chooses exactly that endpoint. Other blocks can be set to zero multipliers. Each coordinate now contributes independently, with only its own front hinges and a raw linear form in $`(x_i,z)`$. The margin for $`c_i/L`$ ensures positive widths for every such front chain. Applying (2) to that chain shows its contribution is a maximum of $q$ linear forms, one per endpoint mask. This holds on all real prices, including outside the interval used to expose patterns. Taking the maximum over $a$ and summing over blocks therefore represents $H$ exactly.

Use one directed acyclic network for each block. Between its terminals put $N$ parallel private branches, one per index, each with $m$ stages in series and $q$ choices per stage carrying those linear forms. Subdivide alternatives with private vertices to keep the graph simple, and concatenate the blocks. The maximum path score is $H$. Make a left copy of every vertex except the sink and a right copy of every vertex except the source. Use each arc from its left tail to its right head with that price, and zero-price diagonal edges for internal vertices. A perfect matching gives one source-to-sink path plus diagonals, since an internal vertex off its diagonal has one incoming and one outgoing arc and directed cycles are impossible. Conversely each path completes uniquely. The graph has $`O(LNmq)`$ edges and vertices, polynomial in $D$. Project by summing edge coefficient vectors. Equality of support functions gives equality of polytopes, hence all exposed faces with ties. The larger matching description certifies tractability. The $G$ count applies to the shared scalar graph above.

## Checks

[Slopes.lean](Slopes.lean) proves (2) and the individual and simultaneous equality tests for finite arrays, assuming the forward and reverse linear equations, hinge equations and feasible intervals. It does not construct the intervals or prove the geometric and matching statements. Lean 4.19.0 with trust zero reports only propext, Classical.choice and Quot.sound. The [rational replay](cube.py) takes four coordinates plus the scale and two levels per stage. It checks 4,096 distinct vertex images, 256 full polygon ties and 34 all-vertex evaluations against the path prices. It enumerates local paths by their independent stages. These are author checks.
