# The cost of forgetting internal addresses

Fix the [same host and costs](overlap.md). We test a particular route to retaining hardness in two regions. If their monotone costs are small, can one recombine the answers cheaply by passing a summary of which boundary assignments extend? The obstruction below applies even if the downstream computation sees the entire opposite region, knows the graph and charge, and uses the signals arbitrarily often. All statements in this file are hand proofs.

## What the messages must distinguish

Take any nonempty proper vertex set $S$ inducing a connected graph. Write $k$ for its number of crossing edges. Split the input ports by vertex. Suppose a monotone separator has the form

```math
D(p(Z),W),
```

where $Z$ is the input on $S$, $W$ the rest, and $p,D$ are monotone. Count $m$ distinct Boolean signals sent from $p$ to $D$, including any raw wires. Omit constants and duplicate signals. With $s$ physical gates, $`m\le s+P`$. This is a one-way restriction on a proposed monotone redesign. It imposes no condition on the original one-NOT circuit.

At a vertex take the affine hull over $`\mathbb F_2`$ of its enabled tuples, keeping the empty set empty. Each new membership bit is a monotone function of a bounded number of ports, implemented for example by OR over subsets spanning the tuple of the AND of their input ports. This costs $`O_\Delta(v)`$ binary gates altogether. The **trace** on $S$ is the set of crossing assignments extendible through these local hulls.

On affine local inputs there is no promise gap. As in [ESCAPE](../l2-escape/projection.md) at `21d6c5c57f5be48a062dfdb0e15b4bdc1a0d40f3`, a common assignment gives a row. Otherwise the right sides of the local equations lie outside the image of their coefficient matrix. A linear functional separating them from that image selects equations summing to $`0=1`$. Group them by vertex as $`s_w\cdot a=r_w`$. Each edge has equal coefficients at both ends, say $`s_e`$, and the $`r_w`$ have odd sum. For public charge $c$ choose edge offsets $u$ with incidence vector $`c+r`$ by the tree argument. The Bob tables $`u_e+s_e j`$ cover all enabled tuples, proving negativity. In particular the empty relation can supply $`0=1`$. Every raw Bob relation is affine, so hull preprocessing preserves both closures. Any separator after preprocessing computes the same total predicate of global feasibility in the hulls, at the stated additive cost with no extra NOTs.

The following affine inputs suffice for the lower bound.

* The point word $`A(x,a)`$ has one tuple at each vertex in $S$ from crossing assignment $`x\in\mathbb F_2^k`$ and internal labels $a$. Its trace is $`\{x\}`$.
* For nonzero crossing mask $d$ and one right side $`r_w`$ per vertex, the word $`B(d,r)`$ enables tuples satisfying one equation per vertex. Sum **all** incident internal bits and those crossing bits selected by $d$, and require $`r_w`$. Its trace is $`H(d,b)=\{x:d\cdot x=b\}`$ with $`b=\sum_w r_w`$. Indeed the internal incidence equations can realize exactly the even demands by connectivity.
* The exterior pins $`W_x`$ are singleton tuples from $x$ with all exterior internal labels zero.

If $`x\notin H(d,b)`$, the exterior $`W_x`$ forces acceptance with every $`A(x,a)`$ and rejection with every $`B(d,r)`$ for that hyperplane. Thus **no** corresponding point message is below the hyperplane message. If $`x\in H(d,b)`$, for each $r$ there exists $a$ with $`A(x,a)\le B(d,r)`$, and for each $a$ there exists such an $r$ by evaluating the equations. These are comparisons of legal tests on the original ports.

## Exact bound and rigidity

Suppose merely that the message on $`A(x,a)`$ is independent of $a$ at each fixed $x$. Alternatively suppose the message on $`B(d,r)`$ is independent of the choice of $r$ at fixed $`d,b`$. **Either** hypothesis suffices for $`m\ge 2^k`$. Both hold for a trace summary.

Choose arbitrary representatives on both sides. By the comparisons just proved, writing sets for one-bits of the messages,

```math
p_x\subseteq q_H\quad\Longleftrightarrow\quad x\in H .
```

Each message coordinate covers a rectangle of nonincidences where the point bit is one and the hyperplane bit zero. If its nonempty point set has affine dimension $u$, there are at most $`2^u`$ such points. Every allowed normal annihilates all their differences. This gives at most $`2^{k-u}-1`$ nonzero normals, each with just one opposite offset. The area is at most $`2^k-2^u\le 2^k-1`$. All $`2^k(2^k-1)`$ nonincidences need coverage.

Equality forces every coordinate to cover a single point and all its opposite hyperplanes, with one coordinate per point. This holds for **any** representatives. Changing one point representative fixes its coordinate because all the others are occupied. Consequently all point variants send the same unit vector for their crossing assignment. On any affine input the message is then the trace indicator up to a single permutation. Every point in the trace gives a contained point word. A spurious bit would force acceptance against the corresponding exterior pin, contradicting rejection. This rigidity makes no assertion about gap inputs. The trace indicator achieves the width, by monotone enumeration and gluing.

There is a useful relaxation independent of **how** messages depend on labels. If each point has at most $l$ different messages, fix one representative per hyperplane. For a nonincidence choose a coordinate absent from its hyperplane message and present in each respective point variant, one choice per variant. The resulting set of at most $l$ coordinates hits every variant and misses the whole hyperplane message. Each such set defines a rectangle by these two conditions. No incidence is covered, by the existence of a contained variant. Dually, with at most $l$ messages per hyperplane, use one point representative, a set contained in that point message and contained in no hyperplane variant. Thus either bound gives

```math
\sum_{i=1}^{\min(l,m)}\binom mi\ \ge\ 2^k .
```

## Fixed observations of internal edges

Let $T$ consist of $t$ internal edges. Assume only that for every $x$ the message on $`A(x,a)`$ is constant **among** assignments with $`a|_T=0`$. Delete $T$ in $S$. Let $`k_1,\ldots,k_b`$ count the crossing edges attached to the resulting components, discarding zero counts. Here $`b\le t+1`$ and $`\sum_j k_j=k`$. Then

```math
m\ \ge\ \sum_{j=1}^b 2^{k_j}\ \ge\ 2^{k/(t+1)} .
```

Take point representatives with zero internal labels. For each block $j$ use every hyperplane on its crossing coordinates, with mask supported there and right side supported at one vertex of that component. Each incidence still admits a contained point variant with the observed labels zero, by solving the incidence equations separately in the components. Nonincidences still force rejection. Consequently the coordinate rectangles cover exactly the nonincidences of full points against all these block hyperplanes.

Give each nonincidence in block $j$ weight $`2^{k_j}/(2^k(2^{k_j}-1))`$. Their total weight is the claimed sum. Consider one rectangle with nonempty point set. If the projected affine dimensions are $`u_j`$, set $`h_j=k_j-u_j`$. There are at most $`2^{\sum_j u_j}`$ points by projecting, and at most $`2^{h_j}-1`$ columns in block $j$ by annihilation. Its weight is at most

```math
2^{-\sum_j h_j}
\sum_{j:h_j>0}\frac{2^{k_j}(2^{h_j}-1)}{2^{k_j}-1}
\ \le
2^{-\sum_j h_j}\sum_{j:h_j>0}2^{h_j}
\ \le\ 1.
```

The first inequality uses $`h_j\le k_j`$. The last uses that the sum of a nonempty list of factors each at least two is at most its product, by $`a+b\le ab`$ and induction. Zero factors in the list of deficits contribute nothing to the sum. This bound prices all block tests simultaneously even when a single signal is reused across blocks.

## Addresses chosen separately at each point

Even let each $x$ choose its own at-most-$t$ internal edges such that fixing those labels to zero suffices to fix the message to $`p(A(x,0))`$. This includes adaptive inspections of $t$ addresses on point words, by following their zero transcript. With $e$ internal edges put $`L=\sum_{i=0}^{\min(t,e)}\binom ei`$. Then

```math
(t+1)\log_2 m\ \ge\ k-\log_2 L .
```

At least $`2^k/L`$ points have one common choice. Project those points onto the blocks left by that deletion. The product of projection sizes is at least the size of the point set. Some block therefore has at least $`(2^k/L)^{1/(t+1)}`$ projected points when the bound is nontrivial. Retain one representative of each. The single-block rectangle argument on those rows still requires one coordinate per projected point **in count**, since each row has $`2^{k_j}-1`$ nonincidences and this also bounds rectangle area.

On balanced cuts of bounded-degree expanders, $`k=\Omega(v)`$ and $`e=O(v)`$. For $`t=o(v)`$, the binomial bound gives $`\log_2 L=o(v)`$. If in addition $S$ has internal edge expansion $`\beta\gt0`$, deletion leaves a component containing all but at most $`2t/\beta`$ vertices for large orders. Indeed the total original boundary of all components is at most $`2t`$, so the vertices in components of size at most half sum to at most this bound. Projection onto the giant loses at most $`2\Delta t/\beta`$ bits. Hence even adaptive observations in this range leave $`\log_2 m\ge k-o(v)`$ in that case.

## Consequence for the relative question

Take any sequence of balanced cuts with connected sending shore on the expanders of the ticket. A balanced connected shore can always be chosen with balance depending on degree, by taking a largest branch at a centroid of a spanning tree. For fixed $t$, monotone recombination of the above kind with size polynomial in $`N(G)`$ is possible **if and only if** $`\log_2 N(G)=\Omega(v)`$. The forward implication uses $`m\le s+P`$ and $`P\le N(G)`$. The reverse uses $`2^{O_\Delta(v)}`$ gates by listing extendible assignments on both shores and testing a common boundary assignment. The same equivalence holds for constant variant bound $l$. The constants in a uniform comparison must depend only on the expansion and degree bounds and the fixed model parameters.

Thus these recombinations require the *full* absolute exponent, even when one seeks only a relative comparison. This obstruction uses no absolute lower bound. It goes beyond the single parity routing test in [CHECK](../l2-check/parity.md) at `ad79eb53524211499e0594d4ff9a1cf5d7e2642a` by deriving the necessary comparisons from legal point and hyperplane inputs and pricing multiple blocks together. It still restricts messages. Sending every port independently can violate the hypotheses, and an arbitrary monotone circuit may mix both shores immediately. See the [two paths](paths.md) for the distinction between width and total gate cost.

## Feedback and actual calls to regional separators

The width obstruction applies to a wider class of constructions than a single simultaneous table. Consider an acyclic monotone circuit split into a region with the $Z$ ports and a receiver with the $W$ ports. Every use of a regional signal at the receiver must cross this interface. For each distinct such signal $i$, view its regional computation $`p_i(Z,f)`$ with all incoming receiver wires cut to independent feedback bits $f$. Include just the feedback ancestors in the regional cone of this output, stopping at the cut. Count $`b_i`$ such bits. Assume the point invariance hypothesis for $`p_i(\cdot,f)`$ at each fixed relevant feedback word. The word may depend on the input in the actual computation. Let $`U_i`$ be the set of feedback words actually seen at this cut on global raw rows. Then

```math
2^k\ \le\ \sum_{i=1}^m |U_i|\ \le\ \sum_{i=1}^m 2^{b_i}.
```

Indeed send the bank $`p_i(Z,u)`$ for $`u\in U_i`$ without feedback. At the receiver replace output $i$ in topological order by

```math
\bigvee_{u\in U_i}\left(p_i(Z,u)\land\bigwedge_{j:u_j=1} f_j\right)
```

using the reconstructed incoming wires. By monotonicity this never exceeds the true signal, inductively on every input. On each raw row the true transcript is available and previous signals agree, so the expression is exact. Thus every negative stays rejected, and every positive is accepted by monotonicity. The one-way lower bound applies to this bank, even if the reconstruction is large. This is a counting argument, with no claim that reconstruction gates are free in an upper bound. The same argument gives $`\sum_j 2^{k_j}`$ on the left for a common set of fixed observations. If only a global bound $B$ on distinct incoming wires is known, one gets $`B+\log_2 m\ge k`$ in the invariant case.

Here is a sufficient condition **on calls**, with no semantic restriction to impose on the implementation of the regional solver. Use the output bit of any exact regional separator on the connected graph induced by $S$. Filter each local tuple by an arbitrary allowed set of its incident crossing addresses and project away those crossing addresses by OR. The filters may be chosen using previous answers and outside wires through monotone gates. This includes full pins, partial pins and independently allowed sets at different vertices. On $`A(x,a)`$, with the filters fixed, either every vertex passes and the query is a regional row, or some vertex has no tuple and the query is negative by constant tables with their sole defect there. Thus its answer depends only on $x$ and the filters, for **every** valid choice of separator. The property composes through monotone combinations and further queries whose filters use only these answers and feedback. Exposing internal gates of a solver or filtering internal coordinates can invalidate it.

Consequently any construction with only such calls across the cut and $`s`$ physical gates must have at least one output receiving at least $`2^k/(s+P)`$ different feedback words on rows. This is a requirement on the *realized* interaction. Merely allowing many redundant wires does not satisfy it. It leaves open constructions in which sufficiently many distinct feedback patterns occur.
