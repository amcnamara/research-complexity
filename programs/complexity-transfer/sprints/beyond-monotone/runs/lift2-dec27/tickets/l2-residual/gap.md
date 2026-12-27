# The exact weight cost of a decoded product

**GLOBAL · circuit · hand proof.** A counter can test a proposed hard restriction without knowing which restriction will be tried. Its unit of cost is weight. Here is the minimum gap forced by decoding one full product. The encodings of the two parties can be global, different and arbitrarily expensive.

## The product

Let $H$ be any connected simple graph of order $`n\ge2`$, with $m$ edges, any fixed odd charge and $`N_u=2^{\deg(u)}`$ tuples at $u$. Use the full two-address product. Alice has one bit per edge. Bob has two bits per edge and we select the addressed bits. An answer is any vertex whose incident selected bits have parity different from its charge.

Equivalently Bob chooses a slope set $D$ of edges and a demand $r$ of odd total on the vertices. The enabled tuples at $u$ solve $`\sum_{e\in D,\ e\ni u}x_e=r_u`$ over the binary field. To realize this, add a constant on each edge to both entries of the slope table. The required incident sums of the constants are the charge plus $r$, an even vector. Solve on a spanning tree from the leaves inwards. Conversely any two-entry table is affine and each offset is counted twice. A defect means the actual tuple is disabled.

Take **any** Boolean word maps $`A(x),B(y)`$ of the same finite length on Alice and Bob inputs respectively. Require a directed difference on every pair. For each position $i$ require a **fixed vertex** answering every pair with $`A_i(x)=1`$ and $`B_i(y)=0`$. A position need never differ in this direction. These are the leaf conditions for pulling back full directed input rectangles with one answer per input. They follow for the usual labelled port projections. No locality or monotonicity of either map is assumed.

Define

```math
 W=\max_y |B(y)|-\min_x |A(x)|,\qquad
 R=\min_{uv\in E(H)}(N_u+N_v)/2 .
```

Then

```math
 W\ \ge\ W_*(H):=\sum_{u}(N_u-1)-R .\qquad (1)
```

Equality is attainable. A regular graph of degree $h$ costs exactly $`(2^h-1)n-2^h`$. Choosing the best among overlapping encodings, after seeing all the gates of a circuit, preserves (1) on each successful product separately.

## Charge one edge against every hyperplane

Fix an edge $e$ attaining $R$. For each position $i$ labelled $u$, let $`T_i`$ be the tuples seen at $u$ on **some** row with a one at $i$. Ignore empty sets, which contribute zero on rows and nonnegatively on columns. Write $`N=N_u`$, $`t=|T_i|`$. A column enabling any member of $`T_i`$ must have a one there, by the label guarantee with the corresponding row. On a uniform row the probability of one is at most $`t/N`$.

At each vertex cover the pairs $`(z,d)`$ of a tuple and a nonzero incident mask. A set $`T_i`$ covers this pair if it contains $z$ and $`d\cdot z'`$ is constant for $`z'\in T_i`$. **All** pairs require coverage. Extend $z$ to a row, put slopes $d$ on the star and zero elsewhere, and choose demands equal to the row parities except for a flip at $u$. This legal column has only $u$ defective. A directed difference must be labelled $u$ and its entire set $`T_i`$ must avoid the enabled hyperplane.

If the affine dimension of $`T_i`$ is $j$, at most $`N/2^j-1`$ normals work since they annihilate its difference space. The number of covered pairs is at most

```math
 t(N/2^j-1)\le N-t .
```

This is the point versus hyperplane count used in [the earlier interface bound](../l2-same-host/interface.md) and [the star test](../l2-mass/stars.md). Here a different price at two vertices gives the exact subtraction in (1).

Choose a legal random column with **only** slope $e$, a fair demand at one end, its opposite at the other end and zero elsewhere. At nonendpoints every tuple is enabled. Hence position $i$ contributes at least $`1-t/N`$ to the difference of mean weights. This pays for each of its covered pairs at rate $`1/N`$, so the total at $u$ is at least $`N-1`$.

At an endpoint **omit** the unit normal of $e$ and price each remaining pair at $`1/(2N)`$. If $`T_i`$ varies on coordinate $e$, both column choices meet it. The same $`1-t/N`$ suffices. Otherwise at least one column choice meets it. The unit normal was counted for every point, so the number of remaining pairs covered is at most $`N-2t`$. The guaranteed contribution $`1/2-t/N`$ pays for all of them. The endpoint total is at least $`N/2-1`$, including the degree-one case. Summing gives (1) since the gap of the extrema dominates this difference of means. This argument counts word positions, including duplicates. It never adds circuit sizes over restrictions.

## Sharpness and the role of extra bits

Use every ordinary tuple port and, at $u$, add $`p_u=\max(0,R-N_u)`$ identical bits testing whether the local table is nonempty. On raw rows each added bit is one. On raw columns each is one except at a completely empty table. Label each by its vertex. A positive difference there always answers correctly. Relative to the full padded word every column loses at least $R$ bits. An empty table alone loses $`N_u+p_u\ge R`$. Any nonzero slope forces a loss of half the original ports at both its ends. With no slopes some table must be empty. The one-edge column above loses exactly $R$ bits. This proves equality, since the added bits increase the all-one and raw row weights equally. On irregular graphs a single empty table could have been cheaper than any edge without this padding.

For a realization on the assigned four-regular host of order $v$, take **any** connected induced $H$ on $`2\le n\le v/2`$ vertices. Use its original ports at the corresponding host vertices, filling all incident exterior addresses with zero and disabling the other tuples. At exterior vertices set the all-zero tuple to one. Use distinct spare exterior positions for the added nonemptiness bits and, optionally, set any number of the other spare exterior positions to one. All remaining positions are zero. Label the varying positions as above, ignoring constants.

Every coherent row extends by zero addresses. Every column extends by setting the active slopes as given, all other slopes zero, and all exterior demands zero. The offset argument on the connected host respects its one fixed charge. Thus the exterior is unrestricted on the negative side. The map is monotone, so it carries **both full closures** into the host closures. Saturation on raw rows and columns gives the same minimum and maximum as on the closures.

There are $`15(v-n)`$ spare exterior positions. Each $`p_u\le14`$. For all sufficiently large $v$ the row weight can in particular be set to

```math
 v+\left\lfloor 15(v-1)/2\right\rfloor
```

since the increment is between $`14n`$ and $`15(v-n)`$. The maximum negative weight is that value plus $`W_*(H)`$. This placement attains the interval criterion for the counter.

## Pay for the residual on the original host inputs

Let $`b=m-n+1`$ be the number of chords of a spanning tree. For integers $`h\ge1`$,

```math
 2^h-1\ge 2h-1,\quad 2^{h-1}-1\ge 2h-3,\quad
 2^h-1\ge 7(h-2),\quad 2^{h-1}-1\ge 7(h-2)-7 .
```

Check through $h=5$ and then use increasing differences. Apply the second and fourth bounds at the two endpoints, the first and third elsewhere. With $`\sum_u\deg(u)=2m`$ this gives

```math
 W\ge 4m-n-4\ge 3n-8,\qquad
 W\ge 14(b-2).\qquad (2)
```

The leading chord coefficient is sharp as a weight inequality on cubic graphs. This gives no matching circuit lower bound.

**Correction to `c6009ec546d370483ea033537af82461ac5a5ef4`.** The original image version of (3) omitted a row locality condition. The weight and chord inequalities (1) and (2) hold without it. For completely arbitrary maps use the OR over all positive images of the AND of their one bits. A directed difference defeats every term on every column. This costs at most $`P2^m`$ for words of length $P$, with $`3m\le W+5`$ by (2) and connectivity.

For the sharper calculation assume maximum degree at most four. For a bound on the **images** assume in addition that $`A_i(x)`$ is determined by the tuple at its labelled vertex. Column bits can still be global. This includes the sharp construction above. A monotone separator then costs at most

```math
 16P+2^b\left(3\sum_u N_u+1\right).\qquad (3)
```

On a word $Z$ require for tuple $z$ at $u$ the conjunction of all $`Z_i`$ labelled $u$ with $`z\in T_i`$. The empty conjunction is true. At most $`16P`$ incidences suffice. Accept exactly when some global assignment meets these local requirements. By the row locality assumption, an image of a row permits its actual tuples. On an image of a column, **every** proposed assignment $x$ has a directed difference with that column. Its witnessing position makes one required conjunction false. This rules out all assignments, even if a disabled tuple by itself passes its local test.

For each fixing of the $b$ chords, root the tree. For each vertex compute whether its subtree is feasible for each allowed bit of its parent edge. OR the locally permitted tuples respecting the fixed bits, each ANDed with one message per child at that tuple's child bits. This recursion is exact by disjointness of the child subtrees once chords are fixed. At the root there is just one output. For the gate count start with the table after fixing chord bits and eliminate one child at a time. For every remaining tuple combine the two entries on this child's bit, each ANDed with its corresponding message, by one OR. This costs three gates per pair. Each step halves the table size, so fewer than $`3N_u`$ gates suffice per vertex. The final OR over all chord settings costs less than $`2^b`$. This proves (3) with the conjunctions shared. Depth and fan-out are free.

For a failure of the stronger inference, take a path of length two. Keep the usual ports and add one bit labelled by the left endpoint. On a row it equals the bit of the **right** edge. On a column make it one exactly when the left table is nonempty. Every directed difference on this extra bit certifies the left endpoint. Both tuple values at that endpoint occur with the new row bit one, so the proposed conjunction requires the new bit for either tuple. It rejects every row image with right edge zero. This refutes the unrestricted argument for the sharper price, without proving a lower bound against other implementations.

The same tree computation on ordinary source ports, omitting the initial conjunctions, separates its full closures regardless of the image maps. Taking the upward closure of the mapped rows and downward closure of the mapped columns also preserves (3). Neither claim requires a monotone simulation of the maps themselves.
