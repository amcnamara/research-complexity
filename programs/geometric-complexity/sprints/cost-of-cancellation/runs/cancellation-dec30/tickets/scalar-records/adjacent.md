# Which adjacent winners can one physical comparison serve?

**Author results for the signed obligation.** Work with the exact homogeneous graph obtained by [ray scaling](records.md#3-signed-scalar-work). This preserves the physical labels of a finite-error graph on all real prices. The claims concern actual scalar jumps after subtraction. The tree conclusion below needs an independence hypothesis. The edge charge and rank estimates do not.

* Conditional on the earlier choices a charged gate distinguishes just one unordered correlation edge. With $`G`$ polynomial, almost every edge must be charged through a gate whose raw input rows together with those of its ancestors have rank $`D-O(n\log n)`$. One such gate receives at least $`(1-o(1))\binom{2^n}{2}/G`$ edges, hence that many earlier choices.
* If the last $`s`$ comparisons introduce $`s`$ independent new raw rows, they split the winners according to one binary tree with only $`s+1`$ classes. On the full correlation family this forces $`s\le3`$. When $`s\gt0`$, every one of those comparisons is forced to distinguish at least $`4^n/16`$ different edges.
* On a simplex facet of $`C_n`$ with $`D`$ vertices, the best possible peak number of edges at a physical maximum in a **minimum-size** graph of depth at most $`h`$ has order $`D^2/(1+h-\lceil\log_2 D\rceil)`$ in the feasible depth range up to $`D-1`$. Just one extra gate allows a fixed pair of comparisons to serve order $`D^3`$ adjacent triangular changes with the earlier separator hidden in the answer.

## A charge that survives signed reconvergence

Fix a topological order, write $`[t]_+=\max(0,t)`$ and use

```math
 z_i=[a_i\cdot w+\sum_{j\lt i}b_{ij}z_j]_+,\qquad
 f=\ell\cdot w+\sum_i c_i z_i.
```

Replace each binary maximum by its second slot plus the positive part of the slot difference, absorbing free linear operations into these rows and the output. Every nonzero $`b_{ij}`$ comes from a path in the old graph. A bypass from a raw input contributes to $`a_i`$ without passing through any earlier maximum.

For distinct words $`x,y`$, their vertices $`p(x),p(y)`$ form an edge. The negative product of the two Hamming distances to $`x`$ and to $`y`$ exposes exactly these two words, and is quadratic on the cube. Their difference also determines the unordered pair up to scaling. Normalize one nonzero single entry $`i`$ to $`+1`$ so $`x_i=1,y_i=0`$. The pair entries $`ij`$ give $`x_j`$, and the singles then give all of $`y`$. In particular two different unordered pairs cannot have parallel differences.

Take a generic point on the wall between the two open winning regions. This is possible in the relative interior of the edge's normal cone, avoiding the intersections with any other hyperplanes from the finitely many formal comparison forms. In a small ball there is one strict or identically tied record on each open side. Resolve identical ties consistently. Call the two binary words $`\sigma^-,\sigma^+`$, where bit one passes the slot difference and zero passes zero. Write $`d_i^-`$ for the slope of the input to the positive part with the earlier minus choices, and put

```math
 r_i^+=c_i+\sum_{k\gt i} b_{ki}\sigma_k^+ r_k^+ .
```

Replace the minus choices by the plus choices **from last to first** in the formal linear evaluations. The change at $`i`$ uses the actual earlier minus slope and the later plus coefficient. The intermediate words need not be realizable. The scalar gradient jump is exactly

```math
 p(x)-p(y)=\sum_i r_i^+(\sigma_i^+-\sigma_i^-)\,d_i^- ,                    \qquad (1)
```

orienting the wall toward $`x`$. Every changed slot gap vanishes on the wall patch by continuity, so every nonzero term is parallel to this edge. This covers a gap identically zero on one side. At least one term survives and at least one has positive inner product with the jump. Select one such index per unordered pair, for instance the first in the fixed order at the chosen patch. It is a witness to a net jump, without a claim that deleting that single label defeats every alternative realization. A switch with no downstream coefficient earns nothing. Subtraction can cancel an individual path or a whole group of terms.

Given $`i`$ and the earlier choices, $`d_i^-`$ is fixed. Thus each distinct pair charged to $`i`$ requires a different realized earlier choice on the minus side. This conclusion is independent of which later choices are made. Reversing the order of interpolation gives the analogous plus-side rule with a potentially different charge.

## Most charges need nearly full ancestral rank

Let $`W_i`$ be the span of $`a_i`$ and the raw rows of all its ancestors, of rank $`r_i`$. Induction through the conditional linear forms gives $`d_i^-\in W_i`$. If only the first $`k`$ rows are considered one may instead use their joint span for all those labels. The following estimate controls both cases.

For a space $`W`$ of dimension $`r`$, partition the words by equality of $`p(x)`$ modulo $`W`$. Every nonempty class $`X`$ satisfies

```math
 |X|\le1+r\,2^{\sqrt{2r}} .                                                 \qquad (2)
```

Indeed evaluations on $`X`$ of all monomials through degree two have rank at most $`r+1`$ by affine containment. In degree then lexicographic order, retain each squarefree monomial independent of earlier evaluations. The resulting family is closed under taking subsets. If a subset was rejected, multiply its earlier expansion by the missing variables. Multilinear reduction lowers the degree on overlap, and disjoint multiplication preserves the lexicographic comparison at equal degree. The larger monomial would have been rejected too. All monomials together span the point indicators, so the family has size $`|X|`$. Its singletons and pairs form a graph with at most $`r`$ vertices and at most $`r`$ edges. Each nonempty set in the family is a clique. Repeatedly remove a vertex of degree at most $`\sqrt{2r}`$, which exists by the edge count. Each clique has a first removed vertex and at most $`2^{\sqrt{2r}}`$ choices of its later members. This proves (2).

Hence at most $`2^{n-1}r2^{\sqrt{2r}}`$ pairs can lie in common classes. The bound applies even if all patches of each edge are considered. For $`G\le n^a`$ with fixed $`a`$ take $`r=D-(a+6)n\log_2 n`$. For large $`n`$, $`\sqrt{2r}\le n+1/2-(a+6)\log_2 n`$ by concavity. A union bound over all gates of rank at most $`r`$ gives $`o(4^n)`$ eligible pairs. This proves the first claim. Large rank of the raw rows is cheap with free input access. The estimate does not price them again. The [simultaneous test](simultaneous.md) separately forces many expensive-to-cover slope families, including gaps on hidden walls.

## An independent tail forces a binary tree

Here the target may be any finite polytope with no parallel distinct vertex differences and full dimension in its effective price coordinates. A simplex qualifies. The arguments also work with redundant coordinates by restricting to a linear section where price differences are free. Fix a cut after comparison $`k`$. Let $`U`$ annihilate $`a_1,\ldots,a_k`$. Suppose the last $`s=G-k`$ raw rows restricted to $`U`$ are independent. Assume the whole price space is effective, so the entire row span is full by (1) or the linear readout. Thus $`\dim U=s`$.

**Free terminal choices.** A full-dimensional earlier cell is invariant under translations by $`U`$. On it the earlier signals are linear, with slopes vanishing on $`U`$ for the positive parts. Once their contributions are absorbed, the terminal input rows $`\tilde a_i`$ restrict to $`a_i`$ on $`U`$. The $`s`$ terminal preactivations can be set to any real values by such a translation. Prescribe them in order, subtract their known earlier contributions and solve for the independent linear coordinates. In particular all strict terminal choices occur on open sets over the same earlier cell. For a terminal word $`\sigma`$ its output slope is a fixed vector for this earlier cell plus $`\sum_{i\gt k}\delta_i\tilde a_i`$, where

```math
 \delta_i=\sigma_i\left(c_i+\sum_{h\gt i} b_{hi}\delta_h\right).            \qquad (3)
```

The projected slope on $`U`$ depends only on the tuple $`\delta`$ and distinguishes these tuples. Every such output slope is a target vertex, since it is attained on an open set. Conversely every vertex occurs on some open cell by perturbing a uniquely exposing price. Its projection is therefore among the same tuples. In particular the tuple set has affine dimension $`s`$.

**One split at each step.** Read (3) backwards. Each attainable later tuple extends by zero and possibly by one nonzero entry. At least one tuple must split at this step or the corresponding coordinate would always be zero. If two different later tuples split, extend both ways at $`i`$ and turn all remaining terminal bits with smaller index off. Over the same earlier cell there would be two different vertex pairs with parallel differences along $`\tilde a_i`$. This is impossible. Thus exactly one later tuple splits, giving $`s+1`$ final tuples and a binary tree of projected vertex classes. They are affinely independent. The tree is independent of the chosen earlier cell.

A parent split $`h`$ and its child split $`i`$ require $`b_{hi}\ne0`$. Indeed fix the later tuple split at $`h`$ and switch the bit at $`h`$. Choose all intervening bits zero. The child class has not split yet. At step $`i`$ one of the two suffixes splits and the other does not. Their coefficients in parentheses in (3) can differ only by $`b_{hi}`$ times the nonzero change at $`h`$. This gives an actual path and bounds tree height by physical maximum depth.

**Which gate pays.** On a wall between vertices in different classes the normal does not vanish on $`U`$, so no nonzero earlier gap can define that wall. At a generic patch only one terminal bit can change. Indeed in a fixed choice of earlier terminal bits the conditional gap rows on $`U`$ are a unit triangular transformation of independent rows. Two cannot vanish on the same open wall patch. There are no identically zero terminal gaps on an open cell. Consequently the changed comparison is the unique split where the two tuples first differ in reverse order. Within a class no terminal comparison can have a nonzero term in (1) since its conditional gap row does not vanish on $`U`$. These statements only charge pairs that are actually edges.

**Application to $`C_n`$.** All pairs are edges and $`C_n`$ is full dimensional by linear independence of the squarefree monomials. An affine function on the $`s+1`$ projected vertices can select any one class by its indicator. Pulling it back gives a nonzero polynomial of degree at most two on the binary words. Such a polynomial is nonzero on at least $`2^{n-2}`$ words. Fix all variables outside a maximum-degree monomial with nonzero coefficient. The surviving monomial cannot cancel, so at least one filling works. The classes partition all words, hence $`s\le3`$. Every terminal split has at least one class on either side, so at least $`4^n/16`$ distinct pairs must use this gate. This conclusion is conditional on the raw row hypothesis. A dependent last row can make the maximal such suffix empty.
## A sharp test on a face of the same family

Write $`M=D`$ for this application, $`n\ge2`$. At weight $`s=\sum_i x_i`$ the score $`-(s-1)(s-2)`$, up to an additive constant, exposes all singletons and two-element subsets. The $`M`$ vertices are linearly independent by first reading pair coordinates, then singles. This is a simplex facet. At this price the derivative of the scalar graph must compute its support. In a section of the price space modulo a common shift this is the maximum of $`M`$ scores with $`M-1`$ free differences. Any list of scores is realizable on the facet by independence.

This effective problem requires at least $`M-1`$ maxima since all gradient differences lie in the raw row span. A comparison tree suffices. In **every** minimum graph all rows are independent, so the whole graph is the terminal tree above. The result holds as well for a minimum graph with redundant price inputs. Restrict to an effective section. The raw span already equals the span of the true differences by dimension, hence the ignored directions only add a common linear term and do not change comparisons. At a split with $`a,b`$ leaves on the two sides exactly $`ab`$ unordered pairs charge this physical gate. Conversely an ordinary max tree realizes these counts. This treats arbitrary signed redesign at minimum size.

Let $`h`$ be an integer depth budget from $`\lceil\log_2 M\rceil`$ to $`M-1`$ and $`k=1+h-\lceil\log_2 M\rceil`$. Shallower minimum graphs are impossible. Follow the larger child until the first subtree of size at most $`M/2`$. That subtree has at least $`M/4`$ leaves, so the path thus far has length at most $`h-\lceil\log_2(M/4)\rceil=k+1`$. Each product on the path is at least $`M/4`$ times the number of leaves lost in that step. Together the losses are at least $`M/2`$. Conversely split the leaves into $`k`$ almost equal groups, compare within each by a balanced tree and combine the groups in a chain. Its depth is at most $`h`$ and each product is at most $`M\lceil M/k\rceil`$. Thus the smallest peak charge lies between

```math
 \frac{M^2}{8(k+1)}\quad\text{and}\quad M\left\lceil M/k\right\rceil .
```

A balanced tree serves quadratically many edges at its root. A fully skew tree has peak $`M-1`$. This refutes a depth-independent quadratic necessity at minimum size. The facet does not force a minimum-size derivative in a minimum graph for the entire hull.

## When an earlier separator disappears

Suppose two adjacent earlier cells share a facet in the hyperplane with normal $`h`$. The slot gap of one later gate has linear slopes $`d_1,d_2`$ on the cells. Continuity forces $`d_1-d_2`$ to be a multiple of $`h`$. If the same gate carries nonzero terms of (1) on two walls meeting at a triangular tie with vertices $`A,B,C`$, say on $`AB`$ and $`AC`$, the slopes are nonzero multiples of $`A-B`$ and $`A-C`$. Hence $`h`$ belongs to the plane of these differences. When it is not parallel to a triangle side, its expansion on the three vertices has all coefficients nonzero and they sum to zero.

For correlation vertices such a fixed separator direction determines the triple. In fact any at most seven distinct vertices are affinely independent. To see this, nonzero weights on binary words annihilating all monomials through degree $`d`$ need support at least $`2^{d+1}`$. At $`d=0`$ use the vanishing sum. Split at a bit varying on the support. On each nonempty part the weights annihilate all monomials through degree $`d-1`$ on the remaining bits, by multiplying them by that bit or its complement. Induct and take $`d=2`$. Two different three-vertex expansions would give a forbidden relation on at most six vertices. Equivalently the symmetric augmented moment matrix with entries $`0`$ at the leading corner, singles in the first row, column and remaining diagonal, and pair values elsewhere has rank three for this separator. It is a sum of three signed outer products of the independent vectors $`(1,x)`$.

This argument needs the triangle. For disjoint edges, the difference of $`p(10z)-p(00z)`$ and $`p(11z)-p(01z)`$ is the negative of one pair coordinate for **all** remaining words $`z`$. This rank-two direction alone cannot distinguish the transitions. Likewise a fixed third-side direction is compatible with many triples. Most importantly a physical separator is allowed to change its direction with earlier outcomes.

**One extra gate realizes cubic reuse of the same two labels.** On the simplex facet for $`n\ge3`$, partition the $`M`$ scores into three nearly equal nonempty sets and let $`A,B,C`$ now denote the three group maxima. Use $`M-3`$ maxima for these. Use exactly three more, writing a minimum by negation,

```math
 H=\min(2(A-B),A-C),\qquad g=\max(0,H),\qquad
 f=\max(B+g/2,C+g).
```

If $`A\le\max(B,C)`$ then $`g=0`$ and the output is correct. Otherwise both slots are at most $`A`$ and at least one equals $`A`$. This is an exact signed graph with $`M`$ paid maxima. The $`H`$ comparison has no scalar kink on the relative interior of its separating line with fixed group winners. On $`2(A-B)=A-C`$ either $`A`$ wins strictly or $`C`$ does, except at the triple tie.

Choose any one winner from each group and maintain their strict internal wins. Other comparisons within each group can also be made strict. On $`A=B\gt C`$ only $`g`$ switches, $`H`$ uses its first slot and the last gate uses $`B+g/2`$. On $`A=C\gt B`$ only $`g`$ switches, $`H`$ uses its second slot and the last gate uses $`C+g`$. Both jumps have unit weight in their respective score differences. The two walls meet at $`A=B=C`$, across the earlier hidden separator with normal from $`A-2B+C`$. Thus the same physical pair $`(H,g)`$ serves the product of the three group sizes in distinct triangular transitions. The slopes change with the earlier winners. Replacing this signed readout by two ordinary maxima erases the hidden separator at lower cost. The example tests the charge for hidden separators under a change of graph.

## Checks, sources and remaining decision

The structural calculations use no preprint as a premise. [Moran and Rashtchian, MFCS 2016, Theorem 8](https://doi.org/10.4230/LIPIcs.MFCS.2016.70) already give downward compression with bounded low-degree size, also [arXiv 1511.08245](https://arxiv.org/abs/1511.08245). The clique estimate in (2) and its application to the particular ancestors use that principle. [Safran, v1, Theorem 1.1](https://arxiv.org/pdf/2601.01417v1#page=2) gives a width lower bound for the maximum on a cube at ReLU depths from three to $`\log_2\log_2 M`$ in the paper's convention. The present peak charge fixes minimum total work, allows signed skip wires and compares how many different walls each gate serves. It does not give a width theorem without the minimum assumption. For the conversion from the scalar graph compare [the replication](records.md#comparison-and-limits). The [historical restriction review](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-rounds/review.md) at `3d9e1bf68fb5261e7b091d108f0a25fcbdbda1e3` concerns incremental observations on a path, a different rank from the span of the ancestors of an individual maximum.

I searched local and academic records for maximum networks, maximum depth, simplex and maxout, correlation neighborliness, downsets and Boolean Hilbert functions, with semantic and external searches alongside them. The [snapshot dates](records.md#comparison-and-limits) apply. The CS graph linked five citations to the MFCS work under both identifiers and four to Safran's preprint. This is incomplete coverage, with no priority or independent verdict.

[adjacent.py](adjacent.py) checks (3) through four independent rows for all 59,808 choices of coefficients in $`\{-1,0,1\}`$ after normalization, including 442 full simplex slope sets. It checks the parent links and the exact cuts of single-bit changes, without inferring convexity from the number of gradients. It also checks 1,758 tree size and depth combinations by splitting at every possible root size, and 4,913 triples for the hidden switch. [Switch.lean](Switch.lean) proves its real scalar identity. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound` for `TriangleSwitch.readout`. The general graph, incidence and rank arguments remain hand proofs.

```sh
T=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records
python3 -B "$T/adjacent.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$T/Switch.lean"
)
```

The independent tail, the simplex controls and the per-edge charges do not convert different earlier histories into different physical gates. To force a diverging gain one would need a lower bound on **jointly** providing the many required histories to different gate labels, valid when the raw rows are dependent.
