# One set of strict reversals on a prescribed star

**REUSE · signed · author candidate.** Let $`C_n=\mathrm{conv}\{p(x):x\in\{0,1\}^n\}`$ with $`p(x)`$ listing singles and distinct unordered pairs. Write $`D_j=j(j+1)/2`$, $`D=D_n`$. Logs below are binary. An open wall consists of prices exposing exactly one edge, including both endpoints. Give the two slots of each physical maximum a fixed order. A reversal requires **strictly opposite** comparisons. A tie at either sample earns nothing.

Choose a center word and $s$ other words in advance. Complement bits to send the center to zero. Count the distinct columns of the $`s\times n`$ array of the other words, including the zero column when present. For any $q$ at least that count with $`m=n-q-1\ge1`$, there is a nonzero price $`w_0`$ and a face $`E\simeq C_q`$ with all these words among its vertices. The price and face are independent of the circuit.

Suppose one deterministic acyclic scalar graph of signed real affine gates and $`G=O(D\log D)`$ binary maxima computes $`h_{C_n}`$ exactly on a neighborhood of $`w_0`$. Allow arbitrary depth, biases, fan-out and raw inputs at any layer. If $`m=\Omega(n)`$, there are

* a **single set** of $`\Omega(D\log D)`$ physical comparisons, all tied at $`w_0`$, and
* in every neighborhood of $`w_0`$, two prices for **each** edge of $E$, strictly reversing this set with identical orientations across edges.

Every segment between paired prices stays in its open wall. For two edges through one vertex the entire construction moves continuously from one wall to the other via their common triangle. On the seam the only winners are its three vertices. All charged signs at the two ends persist during this move. The same pair of underlying directions and the same small step work throughout. As the step tends to zero all prices tend to the one limit. No distinct switching times are promised.

In particular **any three prescribed incident walls** work for large $n$, even if the vertices differ on nearly every bit. More generally $`2^s\le q`$ suffices. Taking $`q=\lfloor n/\log n\rfloor`$ includes an arbitrary such list in a star of $`2^q-1`$ walls. For $`q=o(n)`$, if $`G=(1+o(1))D\log n`$ is attainable, the common set has size $`(1-o(1))G`$. There is no assumed construction at this budget.

This is an intersection lower bound. It invalidates multiplying the observed strict reversals by the number of walls without more information. It does not preclude other price pairs with less overlap. The distinction between a strict sign and a surviving change in the scalar is essential.

## An exposed join through the specified words

Complementation is an invertible affine recoding on the displayed features, by expanding products. Pull prices back by its linear part and drop common constants. Partition the coordinates into $q$ nonempty groups refining the equal-column classes. This is possible by splitting groups. Choose one anchor bit $`a_j`$ in each group and one extra bit in some group as switch. Subtract its own group anchor from each nonanchor bit. Write $z$ for the switch difference, $`d_1,\ldots,d_m`$ for the other differences, and $`A=\sum_j a_j`$. Use the negative of the quadratic

```math
H=(q+1)\frac{z(z-1)}2+zA+\sum_{i=1}^m d_i(d_i-z).
```

Squares of raw bits are singles. Each difference lies in $`\{-1,0,1\}`$, so all data terms are nonnegative. At $`z=-1`$ the first two terms together cost at least one. The zero set has precisely the following two parts.

* At $`z=0`$ every difference vanishes. The anchors are free and repeated on their groups. This is $E$ and contains every specified word.
* At $`z=1`$ all anchors vanish. The switch is one and all $m$ data bits are free.

The negative price $`w_0`$ exposes a proper face $J$, since a negative switch is possible. Its linear readout is

```math
(p(a),p(d),z).
```

Here $`p(d)`$ denotes the same monomials in differences. On $J$ the image is exactly the join of $`(C_q,0,0)`$ and $`(0,C_m,1)`$. The map is injective there. Each original single or pair on the first part is a repeated anchor feature, and on the second it is zero, a data feature or the switch. Add the two linear reconstructions, which vanish on the opposite part. Thus all further prices in the argument are legitimate directions of the one original graph.

Every triple in $E$ spans a triangle face. After another complementation write the three anchor words as $`0,p,r`$. Distinct nonzero binary vectors $`p,r`$ are linearly independent. Take two coordinates with a nonsingular minor. Penalize squared linear equations of their plane and add the product of the two bit literals for the **missing** two-coordinate pattern. The projection is injective on that plane, so the negative penalty exposes just the three words. An edge follows by exposing a side in the triangle, or by the analogous line penalty. In particular the route uses genuine adjacent walls.

## Counting signs over one flat face

The argument works for any exposed join of two polytopes $E$ and $B$ in the indicated coordinates. For the present join put $`B=C_m`$. At $`w_0`$ take the directional graph on directions pulled back from join prices. Drop affine biases, follow strict choices, and retain a single maximum with its original ID at each tie. Along every fixed ray these are the exact first-order rules by induction on the graph. The same rule for the target follows by taking the maximum over the finitely many winners at $`w_0`$. The resulting graph computes

```math
\max\{h_E(u),t+h_B(v)\}.
```

Denote the number of retained comparisons by $`g\le G`$. In this section restrict the input to $`u=0`$ and take $`W=\{(v,t)\}`$ of dimension $`w=D_m+1`$ in the application. The closed region $`K=\{t+h_B(v)\le0\}`$ has dense interior $U$ given by strict inequality. Only the endpoint part wins there. For each nonempty face of $B$, choose $v$ exposing it and $`t=-h_B(v)`$. This gives $`N(B)`$ distinct winning faces containing $E$ on the boundary of $K$.

Resolve the $g$ comparisons by every binary string in turn. Avoid the finitely many proper comparison hyperplanes in $W$ of all these linear substitutions. On the remaining points of $U$ collect the distinct ternary records, one point per record. Denote their number by $M$. Each record holds on an open patch in $W$. Indeed, for any compatible substitution, its strict forms there remain strict locally and all its tied forms vanish identically on $W$. Induction in graph order gives the same actual record throughout the patch.

Two distinct records have an opposing strict sign. Otherwise one binary substitution works for both. Any tie in either makes the same substituted form zero on all of $W$, so all signs agree. Each record gives a closed cone cut out by the at most $g$ weak inequalities of one compatible substitution. That substitution is valid throughout its cone, even at ties. Its linear output vanishes on the open patch and hence on $W$. Consequently the cone lies in $K$. These finitely many closed cones cover $K$ by density.

On the relative interior of each face of each cone the winning face is fixed. Indeed each gap from a base vertex to zero is linear and nonnegative on the cone, so a zero in that relative interior forces a zero throughout that face. Any face is determined by at most $w$ independent active rows, including when the cone has lineality. It follows that

```math
 M\sum_{j=0}^{\min(w,g)}\binom gj\ \ge\ N(B).                    \qquad (1)
```

There is also a reserve at each representative. Before restricting directions to $W$, differentiate the join graph there in arbitrary endpoint directions. The resulting scalar is $`h_E`$. At least $`L(E)`$ comparisons of its record must therefore tie, where $`L(E)`$ is the minimum exact signed cost of $`h_E`$. The sets of compatible binary strings are disjoint subcubes of size at least $`2^{L(E)}`$. Thus $`g\ge\log M+L(E)`$. These ties can differ between records. This reserve is charged once at the central prices, with no assertion that all these ties persist on each edge.

Apply the [overlapping prefix count](../scalar-records/blocks.md) at `9f502ec5368aaa2bdb8b3c03918d33f8b8bcf59e` to $B$. It gives $`\log N(C_m)\ge D_m\log m-O(m^2)`$. For $`m=\Omega(n)`$ the log of the binomial sum in (1) is $`O(D\log\log n)`$, by $`2^g`$ if $`g\le 2w`$ and $`(\mathrm e g/w)^w`$ otherwise. Thus

```math
H_*=\log M\ \ge\ D_m\log m-O(D\log\log n).
```

For completeness, the [finite record estimates](../finite-reversal/records.md) at `d695eebc7040c9d1398bb9eda75d984de7c96303` apply to this list with coverage one. With independent uniform records and $S$ the number of opposing strict positions, they give

```math
\mathbb E S\ge\frac{H_*^2}{2g},\qquad
\max S\ge g-2(g-H_*)-\sqrt{2g(g-H_*)\ln 2}.                     \qquad (2)
```

Only the first inequality is needed for the general order bound. To see it, independently fill each position with positive probability $`p_i/(p_i+q_i)`$, where $`p_i,q_i`$ are its two strict frequencies, and fairly at all-tie positions. At most one record is covered. The geometric mean of the coverage probabilities is at most $`1/M`$. Taking logs bounds $`H_*`$ above by the sum of binary entropies weighted by $`p_i+q_i`$. The elementary bound $`h_2(x)\le2\sqrt{x(1-x)}`$ and Cauchy give $`H_*\le2\sum_i\sqrt{p_iq_i}\le\sqrt{2g\,\mathbb E S}`$. The second estimate is also dispensable for the qualitative near-total conclusion by [Alon et al., Corollary 1](https://arxiv.org/pdf/2212.05133v4#page=2). The code here is a complete biclique cover by the opposition property, as in [Alon, Proposition 1.2](https://web.math.princeton.edu/~nalon/PDFS/gp.pdf#page=2).

## Moving the same records across walls

Use one representative $`b_i=(0,v_i,t_i)`$ per record. Choose endpoint prices $`\alpha_F`$ exposing each desired edge and triangle in $E$. Include zero and the whole convex hull of these finitely many prices. By continuity and compactness, for one sufficiently small $`\eta\gt0`$ the directions

```math
 b_i+(\eta\alpha,0,0)
```

preserve **all strict signs** of their respective records and keep the base strictly below the endpoint support for every such $`\alpha`$. This works simultaneously for the full list. It also keeps the base below the endpoint support on the segment between any two such directions at fixed $`\alpha`$, by convexity of $`t+h_B(v)`$. The winner set everywhere on that segment is exactly the face selected by $`\alpha`$.

Take an edge price to a containing triangle price by a straight segment. At every point before reaching the triangle the winning set is the edge, since a positive weight remains on its exposing price and all its winners are shared. Continue to any other side. Throughout this motion each pair retains every original strict opposition at its endpoints. No inference about ties becoming reversals is needed. In particular a constant fraction of the ordered pairs of this **same** list give order $`D\log D`$ reversals on every wall, by (2) and $`S\le G`$.

Pull back these bounded directions and multiply them by a common sufficiently small positive step before adding $`w_0`$. The strict gaps at $`w_0`$ persist uniformly by continuity on a small ball. The directional rules then hold exactly on the chosen compact set, including the segments and seams. This proves the claim for original comparisons in a locally exact biased graph.

If the original scalar instead has uniformly bounded absolute error on **all real prices**, scaling inputs by $`\lambda`$ and dividing outputs by $`\lambda`$ gives the exact zero-bias graph in the limit. At every node the absolute normalized discrepancy from that graph is bounded uniformly by $`c/\lambda`$ for a node-dependent finite $c$, by affine propagation and the maximum inequality. The local theorem and ties at $`w_0`$ apply to the zero-bias graph. Moreover, for each fixed small step all selected strict signs at the paired endpoints along the entire routes have positive minimum margin in that graph. They occur in the original graph at one sufficiently large common dilation, with the same **target** winners by homogeneity. As the step shrinks the dilation may grow without bound. This gives a common limit in normalized prices only. No finite local exactness, actual ties at the limit or bit bound follows for the approximating graph.

## Scope and checks

The [one-edge argument](../merged-fan/reversals.md) at `42e6ad27fc609c811288e93dcfa5b6c69aaf32fa` allows separately chosen limits and witnesses. The join above treats arbitrary prescribed short stars, transports the whole record list across their seams and uses the later prefix count. None of these arguments identifies a reversal with a nonzero output jump or with an ancestor of a particular pivot. A common set of signs need not be the only possible set. This is a structural obstruction to one charge, with no general upper bound on signed cost. Priority and independent review remain open.

Run `python3 -B join.py` in this directory. [The check](join.py) tests 3,502 partitions with a distinguished switch on 402,752 words for sizes three through seven. For 2,547 triangles through zero in dimensions two through six it checks the exact winners and the edge intersections. Excluding missing singleton and pair patterns alone left extra winners in 1,278 triangles. [Join.lean](Join.lean) proves nonnegativity and the zero classification for arbitrary finite families of ternary differences with the supplied anchor-sum bound. From `lean/` run the following with the path of this directory relative to the repository root in `d`.

```sh
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
"$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Join.lean"
```

All three axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. The join interpretation, face count, comparison argument, continuity and asymptotic deductions are human proofs or the linked inputs.
