# Why even all flags through one intersection cannot add

**Author counterexample.** Fix **any** tuple of total orders, one at each selector in [the independent box](contact.md). Let $`F_*`$ be the contact where all edges at every selector pay their later endpoints. Use every allowed $X$ including arbitrary small perturbations around every interior matrix. The following two controls each cost $O(D)$.

1. One polytope bends on the **entire** wall of every connected cut containing $`F_*`$, including all their intersections. It can display all the nested contacts containing $`F_*`$ without subdividing any of them.
2. One zero-addition numerical factorization works on a neighborhood of $`F_*`$ inside $K$ for every continuous weight and every fractional assignment there, against all word columns. Every contact containing $`F_*`$ has a relatively open patch in this neighborhood.

Thus even the robust flag of [equation (8)](flag.md) is compatible with a linear number of inequalities **in $D$** on its whole family of mutually compatible demands. This includes arbitrary simultaneous changes at different selectors in the indicated neighborhood. It leaves out walls requiring a different deepest contact.

## All compatible cuts in one polytope

For the fixed tuple $A$ write $b_i^A(X)$ for the fully ordered totals. A cut is tight there exactly when membership of a later endpoint forces membership of every earlier neighbor. Such subsets are called ideals here. Group consecutive labels from the same part into runs. An ideal consists of the union $P$ of all runs before some run $B$ and an arbitrary subset $J$ of $B$. Indeed all pairs across consecutive runs are edges, so the condition propagates backwards, and no two labels of the same run are adjacent. Include also the empty and full sets, giving zero forms.

Let $u_i=b_i-b_i^A(X)$. Every compatible comparison is the linear form

```math
 L_{i,P\cup J}=u_i(P)+\sum_{v\in J}u_{iv}.                             \qquad (9)
```

The crossings pay outside at the ordered totals. For each $i,B$ take the affine image of $[0,1]^B$ with vertices the negatives of these forms. Take the convex hull of these boxes and zero. A lift uses one nonnegative weight per box and for zero, a sum-one equation, and a variable between zero and the box weight for each label in its run. Scale each affine offset by the same weight. This costs $O(tm)$ inequalities.

On $K$ the support of this polytope is zero. Every tight compatible form supplies both endpoints of a segment from zero in the optimal face, including on closures. The whole optimal face on a relative interior is the hull of zero and all the tight compatible negative forms. On every contact containing $`F_*`$ this list includes **all** tight forms, by containment of faces. Its span is exactly the required one in (2). Thus the construction works on whole wall pieces in the original coordinates even though it imposes no bends at incompatible cuts.

## All translated columns in a neighborhood

Let $L_0$ be the positive minimum of the lower box bounds. At unit scale allow all tested prices with $`\|u_i\|_1\le L_0/2`$ for every selector. Every nonideal has loss at least $L_0$ at the ordered totals, since at least one crossing edge pays inside. Its perturbed loss is therefore positive. Require the ideal inequalities (9), which need only a linear lift. Use $`v_{ia}\ge0`$, $`v_{ia}\ge-u_{ia}`$ and impose for every run

```math
 u_i(P)\ \ge\ \sum_{a\in B} v_{ia}.
```

Indeed the smallest sum over the subset of one run uses just its negative entries. The absolute-value bounds, total balance, box and penalty conditions are also linear after lifting and homogenizing. At zero scale all prices are zero. Thus on this restricted domain the resulting cone gives valid supports for every original word. Each price in the neighborhood has a witness. Multiplying the cone inequalities by the nonnegative dual multipliers of each valid word inequality gives the common factors, by Farkas. Equations are free. This is the [parent price argument](../paired-slack/cone.md) with $`Q=\{0\}`$ at `78a4dee43789f983ea8a8558456de85fb10e7b5c`. The count is $O(D)$ with arbitrary weights in the box.

The corresponding polytope in the wall test can also include the scaled box and neighborhood constraints. Take a bounded base of the polar cone of the above description and its convex hull with zero, with signs chosen for support zero on the cone. Explicitly normalize its nonzero valid **nonpositive** forms to evaluate to $-1$ at one interior point of the cone. A linear lift writes such forms as nonnegative combinations of negative inequality slacks with zero auxiliary coefficients and arbitrary equation multipliers. Normalizing the evaluation instead to lie in $[-1,0]$ includes zero. This keeps $O(D)$ inequalities. It displays the same contacts near $`F_*`$, up to rescaling their rays. An interior point exists by small strictly positive transfers from later ends along every edge at interior $X$.

For any compatible partial contact and fixed interior $X$, interpolate the ordered totals a short way toward relative interior totals of that contact at the same weights. Strictness of every other inequality persists along the open segment. Hence the neighborhood includes patches of every compatible contact, at every such $X$. The choice of order was arbitrary. This extends [the three-group neighborhood](../dense-mixtures/repeated.md) at `663628d156324a360a8616f0441af114a80999f9` in a different direction. Here the full order tuple is fixed before the lift, and **all** its runs are included.

## A common lift for many different deepest contacts

At each selector prescribe the end paid on an arbitrary subset of the edges, leaving the others flexible. The **template** consists of all totals obtained with those prescriptions and unrestricted flexible payments. Write $s_i$ for the number of flexible edges. Use an auxiliary directed graph on the labels and possible extra nodes. Require that reachability on the labels is exactly that generated by arcs from the prescribed paid ends to the opposite ends. Let $a_i$ be its number of arcs. Then **one** polytope of lift cost

```math
 O\left(D+\sum_i(s_i+a_i)\right)                                      \qquad (10)
```

bends along every full wall which meets the template at positive scale, and simultaneously on all their intersections. The same cost gives zero-addition width on a neighborhood of the template.

Here is the lift. Choose continuous payments on flexible edges and start at the resulting template totals, with zero at extra nodes. Allow an arbitrary nonnegative amount on each directed arc, adding inflow and subtracting outflow. Require the observed totals at the labels and net zero at every extra node. Impose scaled box and price equations. The resulting polyhedral cone contains $K$. For an actual assignment send the change on each prescribed edge along a directed path between its ends. There is no upper bound on an arc.

A subset $S$ can be tight in the template precisely if no prescribed crossing pays inside. Necessity uses positive weights. For sufficiency pay all flexible crossings outside. This means $S$ is closed under reachability on the labels. Enlarge it by its reachable extra nodes. No arc exits the enlargement, and extra nodes have zero net flow. Thus the transfers can only **increase** its total. The starting totals satisfy (1), so the cone enforces that inequality. Take the normalized negative polar as above. This proves the wall assertion, with no restriction on where a point of the wall lies relative to the template. For the numerical version impose distance at most $L_0/2$ per selector in sum norm to some template totals at the same $X$, with separate flexible payments as witnesses. Every comparison omitted by the argument above has loss at least $L_0$ at those totals. Homogenize the radius. This cone certifies validity on all words at the claimed cost.

For one ordered tuple without flexible edges, a single intermediate node between consecutive runs suffices. Use arcs from the later run to the node and from the node to the earlier run. This recovers the first bound in a different form. For a larger example prescribe an ordered partition into mixed blocks of size at most $s$ at each selector. Only edges within a block are flexible. Pay the later block on crossings. Use two chains of auxiliary nodes to implement the two kinds of comparisons. In one chain, connect each later left label to the node of the immediately preceding block. Each node points to all right labels of its own block and to the preceding node if present. In the second exchange the parts. A path between labels decomposes into permitted crossings, and each required crossing has a path. Thus $\sum_i a_i=O(tm)$, while $\sum_i s_i=O(tms)$.

For balanced sizes with $p=q$, partition into balanced blocks of size $2\lfloor s/2\rfloor$ up to a possible smaller balanced remainder. Each full block alone admits at least $(\lfloor s/2\rfloor !)^2$ distinct orientations from alternating orders, by the distinct preceding counts on each side. For $s=\lfloor n^\alpha\rfloor$ and any fixed $0\lt\alpha\lt1$, the lift covers $`2^{\Theta(D\log D)}`$ different deepest contacts at cost $`O(n^{2+\alpha})`$, below the cubic benchmark up to any fixed logarithms. For logarithmic $s$ it costs $O(D\log D)$ and the logarithm of the number of deepest contacts is $\Theta(D\log\log D)$. Every coarsening of any of these contacts meets the numerical neighborhood in a relatively open patch, by the same short-segment argument. The upper estimates on the numbers follow from at most $s!$ permutations per full block. The full continuous family still allows unprescribed orders **between** blocks.
