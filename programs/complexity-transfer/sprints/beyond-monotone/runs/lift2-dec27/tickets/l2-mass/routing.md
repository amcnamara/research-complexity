# Pricing joint tests by linear constraints on the same host

**Positive criterion.** Write $`P=\sum_w2^{d_w}`$ and $`N=C_1(G)+1\ge P`$ for the [sprint model](../../../../SPRINT.md), with the last inequality by [port sensitivity](../l2-same-host/overlap.md). Use one given connected simple graph with $v$ vertices and $m$ edges. A circuit knows the public odd charge. The distribution is used only in choosing the design. Each successful test here is deterministic, accepts every raw row and rejects **all** demands of the relevant support family. It therefore works on the corresponding closures. The tests handle even highly correlated masks and arbitrary laws within the family.

## Two placements

Work over $`\mathbb F_2`$. For each of two designs, make these choices independently.

* Choose a vector $`a_e`$ for each original edge, all in one binary vector space for this design. The covered family consists of all support indicators of the form $`d_e=\lambda(a_e)`$ for a single linear functional $`\lambda`$. It suffices that the vectors represent the supports of interest. For any list of masks, taking the columns of the matrix of those masks works.
* Partition source vertices into groups $`W_u`$ indexed by physical host vertices $u$, allowing empty groups. For each edge of the **same** host choose a vector $`b_f`$ in the same space. Define two linear maps on global assignments,

```math
(Ax)_u=\sum_{w\in W_u}\sum_{e\ni w}a_e x_e,\qquad
(By)_u=\sum_{f\ni u}b_f y_f .
```

Require $`\mathop{\mathrm{im}}\nolimits A\subseteq\mathop{\mathrm{im}}\nolimits B`$. Equivalently, the two endpoint contributions of each original edge can be realized by some one global host labeling. In particular an edge internal to a group gives zero total contribution. No requirement to find a route in the circuit is made.

For a port with tuple $t$ at $u$, output one iff one can choose **one enabled tuple per source vertex in that group** whose vector contributions sum to $`\sum_{f\ni u} b_f t_f`$. This is a monotone substitution $`\pi`$. Use a constant for an empty group. It costs at most

```math
L=\sum_{u:W_u\ne\varnothing}|W_u|\,2^{\sum_{w\in W_u} d_w}
```

binary gates. Compute an AND for each tuple selection and group by equal sums with OR, sharing every repeated wire. The vector calculations describe wiring decisions. No XOR gates on the variable input are free. For singleton groups the bound is $P$. For maximum group size $`O(\log N)`$ at bounded degree it is polynomial in $N$.

On a row $x$, membership of a host tuple is precisely its local equation with right side $`(Ax)_u`$. Thus every solution of $`By=Ax`$ gives a contained host row. On a covered column with odd demands $r$, apply $`\lambda`$ to each local equation. Every enabled output tuple obeys slopes $`\lambda(b_f)`$ and demands $`\sum_{w\in W_u}r_w`$ of odd total. It lies under a column on the same host for the original public charge by the offset argument in [the law](stars.md). This column need not have connected slopes.

## One physical NOT

Attach subscripts one and two to the two designs. Let their covered masses be $`p_1,p_2`$. Define the following rank loss using the actual physical edge space shared by the maps.

```math
h=\dim\mathop{\mathrm{im}}\nolimits A_2
-\dim\bigl(\mathop{\mathrm{im}}\nolimits A_2
\cap B_2(\ker B_1)\bigr).
```

There is a monotone test rejecting at least $`\min(p_1,p_2)`$ mass with size plus one at most

```math
\max\{N+L_1,\ 2^h(N+L_2)\}.
```

Take an optimal circuit, with monotone producer $g$ and continuations $`H\le J`$ at zero and one for the output of the NOT. With no NOT use the first design directly. If $`g(\pi_1(x))=1`$ for every raw row (writing $x$ also for that row), $`H\circ\pi_1`$ accepts all rows. It rejects all covered columns since $H$ never exceeds the original output. Otherwise save one image $U$ of a row with producer zero, and a host labeling $`y_0`$ satisfying its equations.

In the second design, shift the output tuples of $`\pi_2`$ by the incident labels from $`y_0`$, then intersect with the fixed word $U$. This uses only wires and zeros. Every resulting image has producer zero. On any column covered by the second design a translation preserves negativity, since it adds an incidence vector to the demands. Intersecting preserves negativity by downward closure. Thus $J$ rejects throughout the covered family.

A row $x$ has a contained host row in the intersection precisely when

```math
A_2x\in B_2(\ker B_1).
```

Indeed the host assignment can then be written as $`y_0+z`$ with $`B_1z=0`$ and $`B_2z=A_2x`$, and any contained row has this form. The good $x$ form a subspace of codimension $h$. For each of its $`2^h`$ cosets, use one translated copy on the input ports, adding a representative to the input addresses. These translations preserve each slope mask and total parity. OR the resulting answers. Every row now has an accepting copy and every covered column is rejected by **every** copy. The binary ORs cost $`2^h-1`$. Each copy pays the full substitution and at most the original binary gate count. Cutting the NOT replaces every use at once. There is no search for a saved word, label or coset at execution time.

When $`\mathop{\mathrm{im}}\nolimits A_2=\mathop{\mathrm{im}}\nolimits B_2`$, $h$ equals the dimension of the intersection of the row spaces of $`B_1,B_2`$ by rank-nullity. In general that intersection dimension is an upper bound. It is at most the number of common nonzero edge positions, and can be far smaller. A loss $`h=O(\log N)`$ is affordable. This generalizes the two sets of edges in [the earlier containment bound](../l2-same-host/relative.md) at `72dc226a251f243d061c39d56b994baff7cd64f8`. The relevant masses now refer to representable **masks**, even when the original supports have a large common part.

## Rerouting a common parity

Suppose all masks can vary arbitrarily on $U$ and equal a prescribed mask on its complement. Give each edge in $U$ a distinct basis vector. Give all prescribed ones a single additional basis vector $q$, and prescribed zeros the zero vector. Fixing $`\lambda(q)=1`$ and choosing its other values represents every desired mask. The following sufficient condition is useful.

Place the nonisolated vertices of $`(V,U)`$ injectively in the host so that the variable edges have corresponding physical edges. Use those same basis vectors there. Complete this injection to a permutation for the remaining vertices. On **any** spanning tree avoiding the variable image use $q$. Put zero elsewhere. The variable contributions route identically, and the $q$ demands have even total so are routed by the tree. If there are two such placements with disjoint physical edge sets, the second map loses zero rank. The test therefore rejects the entire family at cost plus one at most $`N+P`$. The result allows every demand assignment. The fixed edges need not be contained in the realizing tree, and the two trees need not be subgraphs of the common support.

Even a fixed mandatory spanning tree with every remaining edge optional has exponentially many distinct supports when the cycle count is linear. Merely finding a common tree does not give the two placements. The next example supplies them explicitly.

## An example with every physical edge shared

Start with any simple bounded-degree edge expander $X$ of order $n$, maximum degree $D$ and expansion $`\beta`$. Take two copies with edge sets $`U_1,U_2`$ and join corresponding vertices by a perfect matching. On these same $`v=2n`$ vertices add four edge-disjoint spanning paths avoiding everything already used. For large $n$ the residual simple graph at each step has minimum degree at least $`v/2`$. To see the path existence directly, take a longest path. All neighbors of its two endpoints lie on it. The indices of successors adjacent to the first endpoint and of predecessors adjacent to the last, compared on the same path gaps, have total size at least $v$. They overlap on one gap, giving a cycle on the path vertices. The residual graph is connected by minimum degree, so a proper cycle would allow a longer path. This justifies each choice.

The maximum degree is at most $`D+9`$, so $`P=\Theta_D(v)`$. For a set with $`a\ge b`$ vertices on the two layers and $`a+b\le n`$, when $`a\le n/2`$ the layers already give $`\beta(a+b)`$ boundary edges. Otherwise their contribution plus the matching is at least $`\beta(n-a+b)+a-b\ge\min(\beta,1)n`$. The extra paths preserve expansion.

Keep all edges outside $`U_1`$ and take an independent fair mask on $`U_1`$, then uniform odd demands. Every support spans and contains all four paths and the second layer. There are $`2^{|E(X)|}=2^{\Theta(v)}`$ equally likely supports with high-treewidth variation whenever $X$ has linear treewidth. One could apply the preceding disjoint placement criterion, one path per copy. To test the rank price more stringently, use **every** edge in both maps as follows.

Use separate copies of a space with two additional basis vectors $p,q$ and one vector per edge of $X$. Use the identity placement in the first design and swap the layers in the second. On the source side assign the variable basis vectors to $`U_1`$, and use $p,q$ on the remaining edges, with at least one complete path assigned to each. The functionals with both extra values one cover the law. On the physical side assign the variable vectors to $`U_1`$ in the first design and $`U_2`$ in the second. Use the following pairs of coefficients on the four physical paths, in order,

```math
(p,p),\quad(q,p),\quad(p,q),\quad(p,p+q).
```

In all remaining unfilled positions use $p$. Each edge has a nonzero coefficient in both maps. The four displayed pairs form a basis on the four extra coordinates. Indeed the sum of the last two gives $`(0,p)`$, after which the other three individual coordinates follow.

To realize **any pair of source rows**, first set the physical labels on the two variable layers to match their respective demands. All remaining residual demands in the four extra coordinates have even sum. Expand those demands in the paired basis and solve the four incidence systems independently on the paths. This proves simultaneous routing, hence $`h=0`$. It also works with zero demand in the first design and any row in the second. Thus a single monotone test of size plus one at most $`N+P`$ rejects the entire law. This example demonstrates the strict difference between shared physical positions and shared rank for the **given maps**. It does not require that all possible maps share positions.

For contrast, a test guessing one slope mask, forming the allowed local parities under that mask and accepting when some choice has even sum, rejects at most $`2^{-|E(X)|}`$ here. A wrong nonempty guess differing at an active vertex gives either a free local parity or zero there. In detail, rejection requires the guessed mask at each vertex to be zero or equal to the true local mask. Otherwise both parities occur on the affine hyperplane. On any active edge, selecting the true nonzero mask at one endpoint forces the same choice at the other. Connectivity propagates this through the support. The everywhere-zero guess accepts. Consequently only the exact support guess rejects, for any odd demand. The joint test avoids enumerating these guesses.
