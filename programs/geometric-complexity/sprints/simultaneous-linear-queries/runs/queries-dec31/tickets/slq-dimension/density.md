# From a small fraction of queries to all queries at the same cubic cap

**DIMENSION · unrestricted author reduction.** [Model](../../../../SPRINT.md) · [Lean](Density.lean)

For all sufficiently large $u$ let $`K=u^4`$, $`G=\{0,\ldots,K-1\}^u`$. Use at most $`u^3`$ fixed real linear measurements of a real square matrix $W$ of side $u$. A successful query $a$ has one set of at most $s$ readings from which all entries of $`W^\top a`$ are recovered by exact real linear combinations for every $W$. Neither the list nor the coefficients depend on $W$ or on any readings. All work and precision are free. We measure a fraction under the uniform distribution on **queries**.

## Result

Suppose one dictionary succeeds on a fraction $`\delta`$ of the grid, with $`0\le s\le u^2`$. For any integer $`0\le r\le u`$,

```math
 \delta\gt (e^5/u)^{r+1}\qquad\Longrightarrow\qquad T(u)\le4s+ru . \qquad (1)
```

In fact the new dictionary uses at most $`u^3-u`$ labels. The same transformation works if all answers are required only for $W$ in a fixed linear subspace, preserving that requirement.

**Example.** For $`u\le s\le u^2`$, put $`r=\lfloor s/u\rfloor`$. A fraction at least $`u^{-r/2}`$ suffices for $`T(u)\le5s`$. Thus whenever $`5s\lt T(u)`$, every dictionary at the full cap serves less than this fraction with cost at most $s$.

For either $`f(u)=u^{3/2}`$ or $`f(u)=u^2/\log u`$, the desired $`T(u)=\Omega(f(u))`$ is **equivalent** to the following statement. There are constants $`c,c'\gt0`$ such that for all large $u$, in every allowed dictionary the fraction of the grid served with at most $`c f(u)`$ readings is at most

```math
 \exp\left(-c'\frac{f(u)}u\log u\right).
```

Indeed take $s$ the integer part of a sufficiently small multiple of $`f(u)`$ in the example. Conversely, the fraction bound excludes a full cover. The exponents have orders $`\sqrt u\log u`$ and $u$, respectively. This equivalence supplies neither lower bound.

## Reserving storage without changing the length

Pad to $`L=u^3`$ labels. Fix one successful list for each of the counted queries. Delete $`g=(r+1)u`$ uniformly chosen distinct labels, to make room for the shared corrections below. For each such query the probability that its whole list survives is at least

```math
 \prod_{j=0}^{g-1}\left(1-\frac{s}{L-j}\right)
 \ge (1-2/u)^g\ge \exp(-4(r+1)).
```

Here $`L-g\ge L/2`$ for large $u$ and $`\log(1-x)\ge-2x`$ for $`0\le x\le1/2`$. By averaging, fix a deletion for which the retained queries $A$ satisfy

```math
 |A|\ge\delta\exp(-4(r+1))K^u.
```

The deletion and all later choices are fixed before receiving a query. This step needs no independence between the lists. There is no random choice in the resulting data structure.

## Finding the shared directions

Put $`D=\{0,\ldots,u^2-1\}^u`$. We claim there is a set $`T\subseteq D`$ of at most $r$ vectors such that every $`x\in D`$ has a representation

```math
 x=c(a-b)+v,\qquad a,b\in A,\quad c\in\mathbb R,\quad
 v\in\mathop{\mathrm{span}}\nolimits_{\mathbb R} T . \qquad (2)
```

Start with $`Q=A`$ and $`T=\varnothing`$. Maintain that every $`q\in Q`$ equals a member of $A$ plus a vector in the span of $T$. While some digit vector $x$ fails (2), replace $Q$ by

```math
 \bigcup_{i=0}^{u-1}(Q+i x)
```

and adjoin $x$ to $T$. The sets in this union are disjoint. Indeed, from $`p+i x=q+j x`$ with $`i\ne j`$ one gets $`x=(q-p)/(i-j)`$, which is of the form (2). The invariant is preserved. The coefficients found on a collision can even be rational. There is no modular wrap.

If the process took $`k=r+1`$ steps, the translated set would have $`u^k |A|`$ elements, all integer vectors in a box of side $`K+k u^3`$, since each step adds less than $`u^3`$ per coordinate. Thus

```math
 \delta e^{-4k} u^k K^u \le u^k |A|
 \le (K+k u^3)^u \le e^k K^u ,
```

contrary to (1). This proves (2).

## One list for all outputs

Store the $u$ readings giving $`W^\top x`$ for each $`x\in T`$ in the vacated slots. This uses at most $`ru`$ such slots and leaves at least $u$ unused. For any $`a\in G`$ take the two digit vectors $`a=x_0+u^2 x_1`$ in $D$. Fix one representation (2) for each digit vector. Read the union of the four retained lists for their two differences and the shared correction slots. Linearity gives $`W^\top a`$ exactly, by scaling and subtracting whole answer vectors and adding the stored corrections. The largest possible union is $`4s+ru`$. The old and new readings are never charged per output separately. The representation uses only the query and fixed data of the scheme.

## Combining partial query and partial data guarantees

This consequence uses [TENSOR's additive dimension amplification, (2)–(3)](https://github.com/amcnamara/research-complexity/blob/e77b3df41e19edac6404eaef412664d3ebc3fd6f/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-additive/amplification.md) as a separate author input. That argument starts with the **entire** grid.

Let $`\varnothing\ne A_0\subseteq G`$ have fraction $`\delta`$. Give arbitrary $`L\times u`$ real arrays $`B_a`$ for $`a\in A_0`$, each with at most $s$ nonzero rows, $`L\le u^3`$. Set

```math
 E=\{W:\exists c\in\mathbb R^L,\quad
 B_a^\top c=W^\top a\ \text{for all }a\in A_0\},\qquad
 d=\dim E,\qquad S=s+u\log_u(1/\delta).
```

One can choose $`c=c(W)`$ linearly on $E$ by choosing preimages on a basis. Thus the same dictionary of functionals on $E$ works across $`A_0`$. For $`s\le u^2`$ use $`r=\lfloor 2\log_u(1/\delta)\rfloor`$ if at most $u$. This satisfies (1) for large $u$ since $`e^5/u\lt u^{-1/2}`$. The transformed dictionary answers the entire grid on $E$ with at most $`4s+ru\le4S`$ readings. If $`r\gt u`$ or $`s\gt u^2`$ the coordinate dictionary already suffices at that cost. In all cases fixed linear functionals on $E$ extend to the full matrix space.

Applying TENSOR's amplification to that subspace gives for $`d\gt0`$, $`k=\lceil3u^2/d\rceil`$,

```math
 T(ku)\le24k^3 S.
```

Equivalently the two bounds below, each required uniformly for all partial arrays and nonempty query sets, correspond to the indicated worst-case targets.

| Worst-case lower target | Equivalent partial dimension bound |
|---|---|
| $`\Omega(u^{3/2})`$ | $`d=O(u S^{2/3})`$ |
| $`\Omega(u^2/\log u)`$ | $`d=O(S\log u)`$ |

Indeed $`k\le4u^2/d`$ and $`\log(ku)=O(\log u)`$. The first target gives $`u^{3/2}\le O(k^{3/2}S)`$, and the second gives $`u^2\le O(k S\log u)`$. For the converses take all grid queries with a true decoder so that $`d=u^2`$ and $`S=s`$. This deduction uses the partial matrix space directly, without identifying it with a quotient defined by additions inside a sparse query set.

## Comparison and verification

The packing step is a variant of the maximal disjoint translates argument in [Ruzsa's covering lemma, as stated by Tao, Lemma 1](https://terrytao.wordpress.com/2014/03/19/metric-entropy-analogues-of-sum-set-theory/). It grows an entire progression by a factor $u$ per vector. Real linear combinations let us divide by a nonzero coefficient difference and retain only the spanning vectors. The two small digits keep the box growth bounded.

[Asadi, Golovnev, Gur and Shinkar, Theorem 2](https://arxiv.org/pdf/2202.08996v1#page=5) addresses prime-field static data structures successful on a fraction of **preprocessed inputs** simultaneously for all scalar queries. Their randomized transformation has a leading factor four on both space and query cost, with additional terms depending on the success fraction. Here the fraction is on the query side, each successful query works for all real inputs, and storage stays below the original cap. [Choi, proof of Theorem 2](https://zenodo.org/records/25466113/files/linear-data-structures-rectangle-prices.pdf?download=1#page=4) covers tensor powers of a partial set using a transitive symmetry of a specific family in a price argument. The integer grid above needs no transitive symmetry of the original query set. Priority remains open.

[Density.lean](Density.lean) proves the collision implication and the full growth induction under failure of (2), including the exact cardinality after every step and containment in an arbitrary family of sets closed under the indicated shifts. Apply with the integer boxes of side $`K+j u^3`$. Both declarations use only `propext`, `Classical.choice` and `Quot.sound`. Deletion probabilities, the numerical bound on box sizes, decoding and the composition with TENSOR are hand arguments.

```sh
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-dimension
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$d/Density.lean")
node graph/github_math.cjs "$d/density.md"
```
