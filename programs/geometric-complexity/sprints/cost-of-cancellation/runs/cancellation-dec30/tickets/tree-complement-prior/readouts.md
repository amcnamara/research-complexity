# Which information forces the higher costs?

Use the [path lift, equations (1)–(3)](paths.md) on $`K_N`$, with $`N\ge4`$ and $`m=\binom N2`$. Keep the same complement $Q$ at unit scale. Consider **any** polyhedron with an affine image exactly $Q$. Auxiliary dimension, coefficients and fibers are unrestricted. Count inequalities with free equations.

An **affine readout** here is one fixed affine map of the lifted variables. In the first two rows below it must give the indicated part of a certificate in (1) for the same $q$ **at every lifted point**. Missing variables may depend arbitrarily on the point and need only exist. The designer may change the whole lift and choose all certificates afresh.

| Information retained | Inequalities required |
|---|---|
| Pair allocations $`t`$ alone | $`1+\binom{m-N+1}{2}`$ |
| Potential matrix $Z$ alone | $`1+(N-2)\binom{N-2}{2}`$ |
| Only $q$, by counting vertices | $`\log_2(m!)-(N-2)`$ |

The first two lower bounds apply to lifts retaining the respective information even when no greedy witness is prescribed. They do not require a unique extension of $q$. If the readout only needs to work on one specially selected point per fiber, one can freely add unused unbounded variables and choose their values by hand. That weaker condition would not imply these bounds.

**Dimension principle.** A bounded affine image of dimension $`d\gt0`$ requires at least $`d+1`$ inequalities. On directions of the affine hull, the kernel of the linear part of the slack map lies in the kernel of the output map, by boundedness along lines. Thus the output rank is at most the slack rank. If the number of inequalities were exactly $d$, both ranks would be $d$ and the kernels equal. A direction increasing every slack by one would exist and have nonzero output, contradicting boundedness along its feasible ray. In (1), $`0\le t_{fe}\le1`$. Each potential difference off the row's own edge is bounded by one. Even after deleting that edge, every vertex is within two steps of the root. Thus $Z$ also has bounded entries.

**Tightness used throughout.** Each strict order gives $`q=\rho-\mathbf1_T`$ for its greedy tree $T$. Every prefix $S$ is tight by the prefix rank property. In **any** certificate of this same $q$, if $`f\notin S,e\in S`$ and *some* row forest and completion give $`D_{ef}=0`$, then $`t_{fe}=H_{fe}=0`$ by (3).

## Keeping pair allocations

Order one fixed spanning tree first, then permute the remaining $`m-N+1`$ edges. For any earlier $e$ and later $f$ among the remaining edges, use the prefix ending at $e$ and the initial tree as its spanning forest. Its row $e$ in $D$ is zero. Thus $`t_{fe}=0`$, $`t_{ef}=1`$. Restricted to one coordinate per unordered pair in the tail, the image contains every order vector. Interchanging adjacent elements varies just one coordinate, and each pair can be made adjacent. The dimension principle proves the first bound. It matches the order of the explicit lift. No assumption that a general split vector is an order or a mixture of orders is needed.

## Keeping potentials after forgetting allocations

Omit one nonroot vertex $d$. Call the other vertices $U$, with root $0$. Choose an **arbitrary** spanning tree $B$ on $U$. Order the edges in three blocks.

1. All of $B$.
2. The entire star $J$ at $d$.
3. The rest of the edges on $U$.

The first prefix $B$ is a forest. For any $`f\in J`$, complete it using $f$ itself. Its path uses no edge of $B$. Consequently $`H_{fe}=0`$ for all $`f\in J,e\in B`$. For the second prefix $`B\cup J`$, choose the star alone as spanning forest. All rows indexed by $B$ in that path matrix vanish. Hence $`H_{fe}=0`$ for all third-block $f$ and $`e\in B`$ as well.

In other words, for every $`f\notin B`$ the potential $`Z_{f,\cdot}`$ is constant on $U$ and thus zero there. Now restrict $`AZ=I`$ to rows and columns in $`U\setminus\{0\}`$. Only rows of $Z$ indexed by $B$ contribute. Reduced incidence on $B$ is invertible. The columns of $Z$ on these vertices are therefore **forced** to be the signed root paths on $B$, padded by zeros. This also works if the readout is $`H=ZA`$, since $Z$ can be recovered using any fixed right inverse of $A$.

Let $`h=N-2`$. Read just the rows corresponding to edges between the $h$ nonroot vertices in $U$, and those $h$ columns. These projected matrices span all $`h\binom h2`$ coordinates affinely.

* The root star gives zero.
* For edge $`ij`$, attach $j$ to $i$ instead of to the root. This gives the unit in row $`ij`$ and column $j$, up to sign. Exchanging $i,j$ gives column $i$.
* To obtain column $k$ distinct from both, use the branch $`0,i,j,k`$, leaving all other vertices attached to the root. Subtract the signed units already obtained for row $`ij`$ at $j$ and row $`jk`$ at $k$. The remaining entry is the desired signed unit.

This proves the second bound without a numerical spanning-tree lower bound. [Exact rank replay](readouts.py) checks the two completions for all $`3+16+125`$ trees on the smaller vertex sets of $`K_4,K_5,K_6`$, giving dimensions $`2,9,24`$. It also checks dimension $`15`$ for the $`720`$ order vectors on six tail elements. Run `python3 -B programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/tree-complement-prior/readouts.py`. The [Lean result](PathSlack.lean) covers the zero-entry argument from the trace identity. The two prefixes and dimension conclusions are human deductions.

**If only the diagonal is retained.** Suppose additionally that an affine readout of the diagonal always belongs to $P$, and at each point it can be completed in (1). On the displayed orders the internal diagonal on $U$ is exactly $`\mathbf1_B`$. Intersect the lift with the equation that the sum of the diagonal on edges of $U$ equals $`N-2`$ and read those coordinates. Every tree of $U$ occurs, and a convex combination of full trees attaining this sum restricts to a convex combination of trees of $U$. This gives an ordinary lift of $`P_{N-1}`$ with no extra inequalities. The tree-valued promise is substantive. The fractional example in [the replay](paths.md#adverse-checks) violates it.

## What remains without readouts

For each permutation, $`q=\rho-\mathbf1_T`$ is a vertex because any strict price in that order has a unique positive winner and therefore unique summand winners. The levels of $q$ in that order are weakly decreasing. Adjacent entries tie exactly at an accepted edge followed by a rejected one. The ties are disjoint pairs. Since the first two edges are accepted and there are $`N-1`$ acceptances, there are at most $`N-2`$ ties. The weak order of $q$ thus leaves at most $`2^{N-2}`$ permutations per vertex. Consequently

```math
 \frac{m!}{2^{N-2}}\le |\mathrm{vert}(Q)|\le m!.
```

The upper bound follows from greedy differences spanning $Q$ by convex hull. Each vertex exposes a distinct nonempty face upstairs, given by its tight inequalities even for an unbounded extension. Counting the possible tight sets proves the third row. This argument also gives $`\log_2(m!)`$ for $R$. It does not price the additional information in the first two rows.
