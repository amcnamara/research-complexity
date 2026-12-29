# Zero certificates chosen after the table

Keep the [balanced experiment](density.md). The following two bounds remove the common support menu. They concern attempts to transfer the original monotone lower bound onto individually independent paths. The input map and all positive witnesses are fixed before the experiment. For each tested negative $Y$ of nullity at most $d$, draw a graph $`F_Y`$ on the vertices of the source.

Put $`uv\in F_Y`$ when no disabled coordinate occurs in both a witness with sole violation at $u$ and one with sole violation at $v$. These edges are usable endpoint pairs for the [rank split](splitting.md#the-rank-test). For any other table set $`F_Y=\varnothing`$. Write $`\beta_Y=|F_Y|/\binom n2`$, $`H=d+\log_2(N+1)`$.

In particular, one can certify edges by selecting sets $`T_{i,Y}`$ of vertices, one for each disabled switch $i$, such that every positive witness using $i$ violates at some vertex of $`T_{i,Y}`$. A pair outside all the cliques on these sets is usable. This follows directly from the definition. The certificate may be a negative-specific zero certificate of a monotone circuit, including one reached adaptively in a decision tree. If the queried zero ports forcing the answer are supported on those vertices, an enabling row must use one of the queried zeros. The union of the cliques over **different** negatives could be complete.

## An expectation bound for every even alphabet of size at least four

For **any** edge-disjoint family of positive-length simple paths $`\mathcal P`$ in the connected graph, with endpoints $`u_j,v_j`$,

```math
 \sum_{j\in\mathcal P}\Pr_Y[u_jv_j\in F_Y]\le H .
 \qquad (4)
```

Take independent uniformly random ordered pairs of distinct addresses on all edges. Build one common row cube, with one independent row bit repeated along each path and the first address elsewhere. For each path $j$ make a test table. Prescribe constants on the first addresses giving one violation at $`u_j`$. The second addresses have the same entries off path $j$ and the opposite ones along that path. Complete each edge table independently and uniformly subject to these entries and balance. This is possible even for two equal entries. For any fixed $j$ the result has exactly the product uniform balanced law, by permutation symmetry of the address pairs and independence across edges.

For every outcome, retain the paths whose test table gives a usable pair. Freeze the other row bits. Each retained path gives one binary split on the common remaining cube, since the only violation is at its indicated endpoint. The test for a different path may reuse the same rows and no independence between tests is required. The rank bound limits the number retained to $H$. Taking expectations gives (4). For single-vertex certificates take all edges separately, obtaining density at most $`H/M`$ for the tested family without an expansion hypothesis.

On a bounded-degree expander the result is

```math
 \mathbb E_Y\beta_Y
   \le O_{D,\chi}\left(\frac{H\log_2^2(2n)}{n}\right).
 \qquad (5)
```

Here is a direct packing argument. Use the symmetric lazy walk $`I-\mathcal L/(2D)`$ for the ordinary graph Laplacian $`\mathcal L`$. With $`t=\lceil 4D^2\ln(2n)/\chi^2\rceil`$, each transition after $t$ steps has probability at least $`1/(2n)`$. Indeed, the [level-set argument](../l3-review-band/placement.md) at `eaf79faedb8adf3edb909bf08cb5a9e0538ff0e5` gives for $f$ supported on at most half the vertices, $`f\ge0`$,

```math
 \chi\sum f^2\le\sum_{uv\in E}|f_u^2-f_v^2|
 \le\sqrt{2D\sum f^2}\sqrt{\sum_{uv\in E}(f_u-f_v)^2}.
```

Apply this to both parts after subtracting a median. For mean-zero input their squared norms sum to at least the original squared norm and the energies sum to at most the original energy. All eigenvalues of $`\mathcal L`$ are at most $`2D`$ by the squared difference inequality, proving contraction by $`1-\chi^2/(4D^2)`$ on mean-zero vectors. This yields the entry bound.

Take $`s=\lfloor n/(4(t+1)^2)\rfloor`$ independent stationary walks of length $t$. Discard every walk meeting another. Conditional on one trajectory, its chance of deletion is at most $`(s-1)(t+1)^2/n\le1/4`$ by stationarity of the others. Discard equal endpoints and erase loops in the remainder. Give each unordered distinct pair weight $`\Pr_Y[uv\in F_Y]`$ and loops weight zero. Before deletion the expected weight of a walk is at least $`(n-1)\mathbb E_Y\beta_Y/(2n)`$. The expected sum after deletion is at least three quarters of $s$ times this. Every resulting family obeys (4). This proves (5) for large orders, with smaller ones absorbed by the constant. In particular if $`H=o(n/\log^2 n)`$, the proportion of tables with small nullity and even a fixed positive fraction of usable pairs tends to zero.

## Exponentially small exceptions under the alphabet inequality

Let $`0\lt\delta\le1`$. Consider the event $`\beta_Y\ge\delta`$, of density $\eta$. For integers $`1\le r\le\delta(n-1)/8`$, $`1\le h\le M`$ put

```math
 k=\lfloor H\rfloor+1,\qquad
 l=h+\lceil C k\log_2(2n)\rceil .
```

Use the [diameter constant](density.md#consequences-with-the-alphabet-condition-explicit) $C$. Suppose $`l\le\chi n/32`$ and $`r\gt k+4l/(3\chi)`$. With $`b=q/2-1\ge2`$ the density satisfies

```math
 \eta\le (2/\delta)^r\binom Mh\big((b+1)2^{-b}\big)^h.
 \qquad (6)
```

Choose $r$ uniformly random disjoint vertex pairs in succession. For each table in the event at least half of its initial $`\delta\binom n2`$ lower bound on usable pairs remains at every step, since at most $`2rn`$ pairs touch the used vertices. Each choice succeeds conditionally with probability at least $`\delta/2`$. Hence some fixed matching works simultaneously for a family of density at least $`\eta(\delta/2)^r`$.

If (6) fails, apply [the shattering test](density.md#quantitative-test) to this common family. The order of choices matters. A linear supply of **endpoints** has already been reserved. No path has been prescribed. After the deficient edges are known, greedily join a fresh reserved pair inside the surviving large component by a shortest path and remove its edges. At most $`4l/(3\chi)`$ vertices are lost in any step, spoiling at most that many pairs since they form a matching. Fewer than $k$ pairs have already been used. There is always another pair. We obtain $k$ edge-disjoint paths in one initial flexible component. For every test, any table realizing the prescribed two-address values in the common family has the corresponding usable pair. The [moving-defect argument](density.md#moving-the-ends-of-a-test) and the rank test give $`k\le H`$, a contradiction.

For example take $`r=\lfloor\delta(n-1)/8\rfloor`$, $`h=\lfloor\chi r/16\rfloor`$, $`H=o(n/\log n)`$. For all sufficiently large orders both routing inequalities hold. For fixed $\delta$ an explicit sufficient alphabet condition is

```math
 \left(\frac{2}{\delta}\right)^{r/h}
       \frac{eM}{h}(b+1)2^{-b}\le \frac12 .
```

Then the density is at most $`2^{-h}`$. This is a conditional numerical comparison on the fixed alphabet. Bound (5) always remains available. As a concrete scope, linearly many switches with $`o(\sqrt n)`$ queried vertices per zero certificate leave $`1-o(1)`$ of pairs usable, even with no restriction on the union of supports over the possible tables.

These statements exclude broad local substitutions into one small-nullity family. They leave open a genuinely global encoding with few usable pairs, a source hard on a still rarer set, and height arguments requiring no such embedding. Probabilities in these proofs measure the size of the excluded **source** family. They impose no probability threshold on the final chain.
