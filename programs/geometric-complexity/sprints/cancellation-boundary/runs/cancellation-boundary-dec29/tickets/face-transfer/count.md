# How many third ports survive arbitrary projection?

Write $P_T$ for the [mixed hull](boundary.md), $`r=|T|`$ and $m$ for its number of labels. Suppose **any face** projects affinely onto $`C_n`$. The fibers may have any multiplicity, the projection may mix all coordinates and real coefficients are allowed. Put

```math
\begin{aligned}
s&=9m/2,\quad E=2\left(\binom s2+sm+3m\right)+s+m,\\[0pt]
K&=1+E+\binom E2+8m,\quad
V(n,K)=\sum_{\substack{0\le j\le n\\3^j\le K2^j}}\binom nj .
\end{aligned}
```

Then

```math
2^n\le 2^r V(n,K),\qquad
r\ge n-\lfloor\log_2 V(n,K)\rfloor .
```

For polynomial $m$ this gives $`r\ge n-O(\log^2(2n))`$. In particular exponential ordinary extension complexity of matching does not by itself let two ports realize this transfer with polynomial labels. The [upper construction](paths.md) uses $`n(n-3)`$ active thirds. The gap in active thirds for general projections stays open.

Here $r$ can count just the third coordinates used by the normal **or** any of the output linear forms, taking their union. Dropping unused coordinates preserves the exposed image since the normal and map factor through the deletion. This does not allow a different lift or different projection per target direction.

## Proof

A positive rectangle consists of a set of row directions and a set of point columns whose every entry has positive support slack. Cover all positive entries without covering any zero. The sets need not be disjoint.

**Matching.** For a fixed loopless graph with $E$ labeled edges, at most $`E+\binom E2`$ rectangles suffice for all directions against perfect matchings. Use [Edmonds' Theorem P](https://www.math.u-szeged.hu/~hajnal/courses/MSc_Optimalizalas/Edmonds.pdf) on the degree-one face. Its inequalities are edge nonnegativity and at least one crossing edge at each odd cut. Parallel labels are allowed, or sum parallel coordinates and split each chosen edge among the labels in the desired proportions. A maximizing face is the intersection of its tight defining inequalities. A matching outside it uses a universally absent edge or crosses some universally tight odd cut more than once. In the second case any two distinct crossing edges witness positive slack, by odd parity. For a given edge pair take all rows with such a tight cut crossed by both and all columns containing both. These are rectangles even though the cut may depend on the row. The one-edge rectangles work the same way. This is the [Yannakakis matching protocol after Corollary 4](https://www.tcs.tifr.res.in/~prahladh/teaching/2011-12/comm/papers/Yannakakis1991.pdf#page=19).

**Two ports.** Pull back these rectangles by the compiled weights on rows and the canonical matching on columns in [the support gap identity](boundary.md#two-ports). Add one rectangle per bit and local triple $`(u,v,x)\in\{0,1\}^3`$. Its rows have a strictly suboptimal choice of $x$ for those flags and its columns have that triple. This uses at most $`8m`$ more. The matching for a column is independent of the direction. Choosing an arbitrary optimal encoding separately in each cell could invalidate this argument.

A face inherits this bound against its own generators. Each subface exposed by a secondary score is a face of the full hull. Pick any full exposing score for that subface and restrict columns. For a valid inequality that is strict on an entire face, include one extra all-column rectangle for all such rows together.

**The families of columns.** For each $`\sigma\in\{0,1\}^T`$, take the face fixing the indicated bits to $`\sigma`$. Every extra product is then a constant multiple of its flag. This face is affinely isomorphic to the same fixing in the two-port hull, by deleting and restoring these coordinates. Intersect with the original exposed face. Nonempty intersections are still faces of the fixing. Let $`X_\sigma`$ contain the target inputs $x$ whose correlation vertex $p(x)$ has a generator preimage in this intersection. Ignore empty families. Every target vertex has at least one such preimage, since a linear image of a finite hull is the hull of its images (also for affine maps).

Choose one representative per column for this family. For a nonempty set $A$ of target indices, use the inequality with right side one, unit single coefficients on $A$ and pair coefficients $-2$ inside $A$, as in the [control](../../../../../../CONTROL.md). Its slack on $p(x)$ is $`(1-|A\cap x|)^2`$ identifying $x$ with its support. Pull back through the given affine map. It may be strict throughout this particular intersection, which is why the extra rectangle is present. Put the empty row in the same all-positive rectangle. The predicate $`|A\cap x|\ne1`$ on **all rows** and columns $`X_\sigma`$ therefore has a cover by $K$ rectangles.

**Shattering.** If a set $S$ of $j$ coordinates realizes all patterns in $`X_\sigma`$ by restriction, use rows contained in $S$ and a representative for each pattern on $S$. This gives a full unique-disjointness test on $j$ coordinates. The $`3^j`$ disjoint pairs must be covered. Each valid rectangle contains at most $`2^j`$ of them by [Kaibel and Weltge, Theorem 1, proof](https://arxiv.org/pdf/1307.3543v6#page=3). Thus $`3^j\le K2^j`$. By [Sauer's lemma](https://doi.org/10.1016/0097-3165%2872%2990019-2), the number of columns is at most the number of shattered sets, at most $`V(n,K)`$. Sum over $`2^r`$ families, allowing overlaps. The largest permitted $j$ is $`O(\log(2m))`$ and $`V(n,K)\le(n+1)^j`$ for this largest $j$.

For example, with $n=4096$ and $m=16764928$ the largest permitted $j$ is 179. The lower bound is 3041 active thirds. Using just $`2^r K`$ rectangles on the whole matrix would lose the separate restrictions within each family. The argument does not improve the rectangle lower bound on one unrestricted partial matrix. The distinction matters in view of [Sergeev, Theorem 1](https://arxiv.org/pdf/2607.27014v1).

## What this prices after cancellation

Apply the [common-pair restriction](paths.md#output-and-restriction-of-a-common-pair) to obtain $`C_n+Q'=R'`$. Suppose the original positive side $R$ has a lift with $b$ inequalities. Then the following bounds hold with $`K'=b+2`$.

* For **each** $`q\in Q'`$, at most $`V(n,K')`$ nonempty rows have $q$ as a maximizer. On those rows take the columns $`p(x)+q`$. Their sum slack equals the target slack. Transpose the rectangle test and apply shattering to the row family, with all columns available. In particular, $k$ points covering all nonempty rows must satisfy $`kV(n,K')\ge2^n-1`$.
* At most $`V(n,K')`$ inputs $x$ can each admit a point $`q_x\in Q'`$ simultaneously maximizing **all** rows meeting $x$ exactly once. Use the columns $`p(x)+q_x`$ on these inputs. Their sum slacks are nonnegative target slacks plus auxiliary slacks. Every required zero stays zero and all other entries remain positive. Apply shattering directly, adding the empty row.

Indeed a lift with $b$ inequalities covering the restricted positive side gives at most $b$ rectangles for true support tests. Use a fixed lift of each column and the inequalities tight on the optimizing face upstairs. Equations are free. The stated budget also allows a constant and the empty row. Hence polynomial $b$ forces at least $`2^{n-O(\log^2(2n))}`$ optimizing points in the first test and at most $`2^{O(\log^2(2n))}`$ compatible columns in the second. Neither assertion assumes that an optimizer must be a vertex.

There is an approximate version of the first test for **fixed absolute** tolerance $`\epsilon\gt0`$ in these unscaled rows. A point $q$ covers rows of auxiliary deficit $`0\le e_A\le\epsilon`$. On this family the positive-side slacks at $`p(x)+q`$ have nonnegative rank at most $`b+1`$ by LP duality. Add the nonnegative row constant $`\epsilon-e_A`$ (one rank-one matrix). A shattered set of size $j$ now supplies a submatrix with entries $`1+\epsilon`$ at disjoint pairs and $`\epsilon`$ at singleton intersections. For a missing empty row one may append that constant row at cost one. [Braun, Fiorini, Pokutta and Steurer, Theorem 5(i)](https://arxiv.org/pdf/1204.0957#page=16) gives nonnegative rank $`2^{\Omega_\epsilon(j)}`$. Thus polynomial $b$ still permits only $`2^{O_\epsilon(\log^2(2n))}`$ rows per point. This deduction uses an external rank bound. Arbitrary nonuniform cell errors do not have the row-constant repair.

**Failure of a size inference.** In the singles coordinates take the sum of the segments from zero to $`(n+1)e_i-\mathbf 1`$ from [the control](../../../../../../CONTROL.md). Each nonempty row has a distinct unique maximizing corner, using the upper endpoint exactly on its set. A point cannot optimize two distinct such rows. For $`n\ge2`$, each nonempty proper column $x$ has singleton-intersection rows $`\{i\},\{i,j\}`$ with $`i\in x,j\notin x`$. For $`x=[n]`$ use two different singleton rows. Thus only the empty column is compatible. Scaling the segments by more than $`2\epsilon`$ also separates the approximate optimizers, since at least one segment has opposite optima with unscaled margins at least one. This summand costs $`2n`$ inequalities. It can be added on both sides through the kernel section in [the path transfer](paths.md). These two tests alone do not price an arbitrary pair.

## Formal boundary

[Buckets.lean](Buckets.lean) proves the disjoint-pair bound by three-way recursion, the pullback to a shattered coordinate set including nonunique representatives, and the finite inequality with $V$ expressed by the number of allowed subsets. The hypotheses of `price` are coverage of the cube by the families and the rectangle predicate `HasCover` for each family. Mathlib supplies `Finset.card_le_card_shatterer`. The matching and face arguments supplying the hypotheses, asymptotics and common-pair corollaries are outside this formalization.

From the root, with the checkout's Lean 4.19 toolchain and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling math workspace, run

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Buckets.lean")
```

`#print axioms` for `rectangle`, `shattered` and `price` lists `propext`, `Classical.choice` and `Quot.sound`. This is author evidence.
