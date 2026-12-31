# A polynomial cost for a common random retraction

**VECTOR · [slack](../../../../../../OBLIGATIONS.md) · author proof.** Write $`p(f)=\Pr_x[f(x)\ne0]`$ on uniform signs in $u$ variables, counting a whole vector in $`\mathbb R^u`$ once. Let $`\mathcal H`$ be all $`x\mapsto W^\top x`$. For $`\mathcal H\subseteq V`$ and finite $`F\subset V`$ let $`B(V,F)`$ be the best constant for one distribution of linear maps $`P:V\to\mathcal H`$ fixing $`\mathcal H`$ pointwise in

```math
              \Pr_P[P f\ne0]\le B(V,F)p(f)\qquad(f\in F).
```

For every sufficiently large $u$ there is a space $V$ and a **generating set** $F$ with $`\dim V\le |F|\le u^3`$ such that

```math
 \begin{aligned}
 B(V,F)&=\Omega(u^\beta), &
 \beta&=\tfrac{1}{3}\log_2(7/4)\gt 0.269,\\[0pt]
 B(V,I)&=O(\log u) &&\text{for every independent list }I\text{ in }V,\\[0pt]
 B(V,F')&=O(u^{1/3}) &&\text{for every finite }F'\subset V .
 \end{aligned} \qquad (1)
```

The cost comes from dependence inside one space. In particular the example **satisfies** the proposed square-root bound. It separates the strength of the common test from rank bounds on all independent lists, even with a cubic cap on family size. It gives no opposing grid construction.

We use the [finite test in (6)](../ql-vector/layers.md). For any nonnegative weights, the minimum weight deleted until the remaining span meets $`\mathcal H`$ trivially is exactly the minimum weight hit by a retraction. Indeed an admissible remaining span can be killed by a retraction by extension on a direct sum. One distribution with factor $C$ exists iff this minimum is at most $`C\sum_f w_f p(f)`$ for every weighting, by separation of the convex hull of the finitely many hit patterns plus the nonnegative orthant.

## Many projections of a single table

Take $`n=2^h`$, $`q=\lceil 2^{14}n^{3/2}\rceil`$, $`b=64`$ and $`\rho=7/8`$. Fix maps $`g_a:[q]^2\to[q]`$ for $`1\le a\le b`$ so that for every set $T$ of at most $n$ cells

```math
                 \sum_a (|T|-|g_a(T)|)\le 4|T|. \qquad (2)
```

To see existence, choose all entries independently uniformly. For fixed $`|T|=s`$ expose the cells in order in each map. A repeated value has conditional probability at most $`s/q`$. For any specified $`4s`$ repeat positions use conditional multiplication. The union bound for any such $T$ of size $s$ is at most

```math
 \binom{q^2}{s}\binom{64s}{4s}(s/q)^{4s}
 \le (e(16e)^4s^3/q^2)^s
 \le (3\cdot48^4/2^{28})^s.
```

The sum for positive $s$ is below one. We use one fixed choice throughout.

For each of several tables $j$ let $`v_{j,z}`$ be real vectors in a **common** vector space indexed by cells $`z\in[q]^2`$. Give the table a cap $`c_j`$ and put

```math
 \Phi(v)=\min_S\left(\dim\mathop{\mathrm{span}}\nolimits\{v_{j,z}:j\in S,\ z\in[q]^2\}+\sum_{j\notin S} c_j\right).
```

Thus a table can be omitted for its cap. The same definition applies with any row index set. A projection $`g_a`$ replaces every table by the sums $`v^a_{j,y}=\sum_{g_a(z)=y} v_{j,z}`$ with caps unchanged.

**Lemma.** If each table has at most $n$ nonzero vectors, then

```math
                         \sum_{a=1}^{64}\Phi(v^a)\ge 56\Phi(v). \qquad (3)
```

Choose a minimizing set $`S_a`$ separately for every projected array. Sort the original tables in decreasing order of $`m_j=|\{a:j\in S_a\}|`$. Inside each table order the nonzero cells as follows. For any remaining set $T$, at most $`8|T|`$ incidences of cells and maps have an image shared with a different remaining cell. A fiber of size $`d\ge2`$ contributes $d$ such incidences and $`d-1`$ repeats. By (2), some cell is alone in its remaining fiber for at least 56 maps. Place this cell next and remove it. Continue to exhaustion.

Scan this total order, marking a pivot whenever a vector increases the span of its predecessors. Write $`p_j`$ for the pivot count in table $j$. Each pivot has at least $`(m_j-8)_+`$ maps in which its table is included and the pivot is alone among the remaining cells of that table in its fiber. In each such map its sum is the pivot plus a combination of earlier vectors. The sums so credited within a map are independent by the last pivot in any putative relation. This allows exact cancellation of any other sums. Thus

```math
 \begin{aligned}
 \sum_a\Phi(v^a)
 &\ge \sum_j\big((m_j-8)_+p_j+(64-m_j)c_j\big)\\[0pt]
 &\ge \sum_{t=8}^{63}
       \left(\sum_{m_j\gt t}p_j+\sum_{m_j\le t}c_j\right)
 \ge 56\Phi(v).
 \end{aligned}
```

Every threshold selects an initial segment of the table order, whose pivot count is its actual joint rank. This is why varying the minimizing set with the projection is harmless. No disjointness of the different table spans was assumed.

## The dependent family

Use the first $n$ sign inputs and the first output. A color signal is a map from words to $`[q]`$. Its table consists of its color indicators times the first output unit vector. Begin with $n$ signals recording the individual signs using two colors. At height $i$ and each path $`\alpha\in[b]^i`$ there are $`n/2^i`$ signals. Pair consecutive signals to form joint tables of indicators of their ordered pairs of colors. Put every joint table in the list. For each $a$ apply $`g_a`$ to the pairs, making the signals for path $`\alpha a`$. At height $h$ put all the terminal single-signal tables in the list. Each table has one active member at every word. Finally add a basis of $`\mathcal H`$ at weight zero and take $V$ to be the resulting span. Remove zero functions and merge coincident members by adding weights.

A joint table contains both incoming tables as marginal sums in its span. It also contains each outgoing table as fiber sums. Thus the identities all hold under the **same** linear map $P$. Freezing a separate color per outgoing path need not respect these identities. In the earlier [single refinement](../ql-vector/layers.md), one shared choice per block respected the linear identities and allowed a logarithmic price.

Take $n$ the largest power of two with $`1024 n^3\le u`$. Even counting all occurrences before merging, the size is at most

```math
 u^2 + q b^h + q^2\sum_{i=0}^{h-1} b^i n/2^{i+1}
 \le u^2+q^2 b^h \le u^3 .
```

Indeed the sum divided by $`b^h`$ is below $`1/62`$, $`q\le (2^{14}+1)n^{3/2}`$ and $`b^h=n^6`$.

## Charging a retraction

Fix any retraction. Use its images of table entries as vectors in (3). At height $i$ use cap $`2^i`$ per signal, and let $`R_i`$ be the average of $`\Phi`$ on signal tables over the $`b^i`$ paths. The initial value is $`R_0=n`$, since the differences of the two indicator images at the leaves are the independent linear functions fixed by the retraction.

For $`i\lt h`$ let $`M_i`$ be the mean number of nonzero images per joint table, averaging uniformly over paths and pairs. Set $`M_h`$ to the corresponding terminal average. We have

```math
                  R_h\le M_h,\qquad R_{i+1}\ge \rho(R_i-M_i).
                  \qquad (4)
```

Indeed joint tables now have cap $`2^{i+1}`$. Passing to them cannot lower $`\Phi`$. Every set of included pairs gives a set of included children with the same outside cost and at most the joint rank. Temporarily set every joint table with more than $n$ nonzero images to zero. The loss in $`\Phi`$ is at most its cap per erased table, by omitting the erased tables in the original minimum. Averaged over paths, this costs at most

```math
               2^{i+1}\frac{n}{2^{i+1}}\frac{M_i}{n}=M_i .
```

Apply (3) and restore the erased tables after projection, which can only increase the minimum. This proves (4).

At height $i$ divide $`\rho^{h-i}`$ equally among the tables counted by $`M_i`$ and give **each entry** the weight of its table. The weighted activity is $`\sum_{i=0}^h \rho^{h-i}\lt 8`$. By (4) the weight hit by every retraction is

```math
              \sum_{i=0}^h\rho^{h-i}M_i \ge \rho^h n=(7/4)^h.
```

This gives the first bound in (1), with the exact same weighting against all maps and hence against every distribution.

## Independent lists and upper controls

For any scalar list of length $L$ with total activity $s$, suppose the span contains $r$ independent linear forms. If $`r\gt 0`$ then $`s\ge1/2`$, by conditioning on a sign with a nonzero coefficient. On at least half the words at most $`2s`$ labels are active. There are at most $`(L+1)^{\lfloor 2s\rfloor}`$ such subsets, by padding ordered lists. For a fixed subset of size $k$ the $r$ values have to lie in a fixed subspace of dimension at most $k$, from a fixed representation of the forms. The preimage on real inputs has codimension at least $`r-k`$, so its sign probability is at most $`2^{k-r}`$ by fixing the free coordinates. Thus

```math
             r\le 1+2s(1+\log_2(L+1))\le (4+2\log_2(L+1))s .
```

In our $V$ every column with another output present has mass at least one half because each such output is linear. Discarding these columns changes the intersection dimension by at most their number. Apply the scalar bound to the rest. For any independent list the minimum weighted deletion is the integral over weight thresholds of these intersection dimensions. To see this, keep successive columns independent modulo $`\mathcal H`$ in descending weight order. On every threshold they attain the rank modulo $`\mathcal H`$, and independence before reduction makes the remaining count exactly the dimension of the intersection. Integrating the scalar and other-output bounds gives the second inequality in (1) by the finite test.

For the last inequality in (1), each function is affine on the set of coordinates outside the first $n$ when the others are fixed. Use those coordinates as one layer, and each of the first $n$ separately. The [first-difference map](../ql-vector/layers.md) at one uniform word is a retraction with factor $`n+2`$ on the whole space. Thus changing measurement basis arbitrarily inside this span preserves both upper controls. The lower bound concerns the specified dependent set, which remains a set in the span under a basis change. It does not charge an arbitrary basis the same amount.

**Published controls.** The sign blocks in the [transfer](../../../../TRANSFER.md) admit one layer per position in a block. Both checked grid designs yield sign columns by subtracting the decoders on the two complementary binary requests $`(1\pm x)/2`$. Every such column only depends on signs of its own row tile. Positions within a row tile give common affine layers for the entire span, including arbitrary label mixing. The [earlier checked design](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md) has height $`O(u^{1/8}\log u)`$. The [checked BUILD design](https://github.com/amcnamara/research-complexity/blob/b98e6700d9a2b9a44e361f7138a998e9e36a3da7/programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-check-build/review.md) has $`Rm=O(u^{1/8}\log^2 u)`$. Both are $`o(\sqrt u)`$. BUILD also requires $`\Omega((\log u/\log\log u)^2)`$ loss on some independent lists, since an independent generating sublist has activity at most twice the checked grid cost and its images must span $`\mathcal H`$. That obstruction uses many nonlinear outputs. The scalar estimate above has different hypotheses.

**What remains.** The unrestricted square-root question is open here for both family sizes. Even lossless propagation through this particular tree could only force a cost of order $n$, below $`\sqrt u`$. Any improvement by this method has to change how many projections or cells are stored relative to the rank transferred. A polynomial loss on dependent families gives no lower bound on the worst common list size of a grid design.

## Verification and sources

[Retention.lean](Retention.lean) proves the threshold summation for arbitrary caps and independently chosen minimizing sets under the pivot, loss and output hypotheses of (3). Both axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. The ordering, triangular independence, existence of the maps and tree argument are hand proofs.

[retention.py](retention.py) uses exact rational ranks. Two tables on a five-symbol alphabet with two occupied positions each have six projections and at most one bad projection per pivot. Among 6,561 ternary row assignments, 128 have no common minimizing set across all projections. There are 1,296 instances of an entire nonzero table cancelling under a projection, counting once per assignment and projection, and the least ratio is $`5/6`$. A two-level test uses the seven-symbol plane, Fourier projection and three perturbations by a nonsingleton including a multiplier of $`10^{20}`$. It checks marginal identities, (4) and the final charge. The script also checks integer size bounds at heights 1 through 80. These are finite checks, separate from the asymptotic existence proof.

```sh
D=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-vector-retract
python3 -B "$D/retention.py"
node graph/github_math.cjs "$D/retention.md"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Retention.lean")
```

**Attribution and scope on 31 December 2026.** Condition (2) is the standard lossless expansion property with neighbors labeled by the map and value, as in [Zimand v1, introduction](https://arxiv.org/pdf/2102.08243v1#page=2). The proof only needs the elementary counting argument given here. [Forbes and Guruswami v1, Definition 2.4](https://arxiv.org/pdf/1411.7455v1#page=5) measure aggregate rank loss over a collection of linear maps for every fixed input of given rank. Here the maps are fiber sums preserving one active color per word. Their rank guarantee is restricted to sparse tables and includes a separate choice of tables omitted at a price for each projection. The application to weighted deletion uses that last feature.

Published program and historical searches covered linear retractions, weighted deletion, support sparsification, unique neighbors and rank condensers. The semantic history index warned of staleness. The offline academic graph included arXiv 316 with updates through 29 December, S2AG CS v2 dated 10 November and Crossref links from July. Preprint and DOI lookups for both comparisons resolved separately for the [rank condenser conference version](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2015.800) and together for Zimand's arXiv DOI. The graph had no S2AG references for the former preprint or S2AG citations for the latter. No separate published edition of the latter was verified. Priority is open.
