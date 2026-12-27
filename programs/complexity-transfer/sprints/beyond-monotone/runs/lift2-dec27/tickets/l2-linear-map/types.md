# Each gate type separately costs linearly many gates

Keep the pair, direction, charges, full closures and gate convention of [the shared cost comparison](shared.md). Let $`\Delta=n-1`$ be the triangle gap. Use $`C=3`$ for $`S\to W`$ and $`C=7`$ for $`W\to S`$. Write $`k_\land,k_\lor`$ for the numbers of physical binary gates of the two types in the **added** positive circuit. Then

```math
11\Delta\le 22624 C k_\land,\qquad
88\Delta\le 22624 C k_\lor . \qquad (4)
```

Thus even unbounded use of the other gate type and free positive predicates of individual rows leave a linear cost. The proof permits arbitrary sharing and depth. It uses the flip tests from [the two-row argument](two.md) and the marking principle from [the stability argument](shared.md). The particular estimates here have hand proofs independent of the C++ search.

## Two classes of functions on arbitrarily many rows

Use the same uniform independent edge assignment $x$ and mask $D$. Let a signal be active on a chosen subset of points on which it is true, of total probability $p$. Its normalized rejection count $L$ is the expected number of eligible flipped tests on which it turns off while active, divided by $`11/16`$. One may use an upper bound for this count. We need the following alternatives for each class.

* **Strong.** The activity event is contained in the event of a specified single source tuple and misses less than $`1/512`$ of the entire probability space from it. Only flips at that vertex can be rejected. Take $`L=p`$.
* **Weak.** We have $`808L\le528p+17`$, equivalently $`L\le100d_p`$ with $`d_p=33p/50+17/800-L`$.

Both give nonnegative deficit. A signal always identifying a single tuple and rejecting only at its vertex can use the weak bound when $`512p\le31`$.

### Disjunction of single-row predicates

Combine terms belonging to the same row. Count only predicates true on at least one singleton. If none, activity is empty. If there is just one row, the selected tuple patterns there have some nonempty affine hull. A rejection requires the eligible mask to be constant as a linear form on those patterns. With two or more distinct tuples, at most seven of the eleven eligible masks qualify, so $`L\le7p/11`$. With just one tuple use the single-label alternatives above.

If at least two rows are represented, take a point of activity and choose any true row term there. A rejection must flip its row. Fix a singleton accepted by a predicate in a different represented row. This tuple must fail the unchanged parity test there. Conditional on eligibility at the first vertex, the probability of failure is at most $`7/11`$. A private bit in the difference gives probability one half. The common edge alone gives seven out of eleven eligible masks. A zero difference gives zero. Again $`L\le7p/11`$, which suffices for weakness.

In particular the normalized rejection count for activity on **all** true points is at most $`7/11`$ in every case, since an identified tuple has probability just $`1/16`$.

### Conjunction of single-row predicates

Combine conditions on each row. For each vertex $w$ let $`R_w`$ contain the singleton labels accepted by its predicate. Use all labels at an omitted vertex. An empty set precludes any activity. Otherwise let $`U_w`$ consist of the linear masks constant on $`R_w`$, extending masks by zero away from the four incident edges. Write

```math
r=\dim\sum_w U_w,\qquad
K=\sum_w |\{a\in U_w: |a|\ge2\}| .
```

Every true point satisfies the fixed parities in these spaces, so $`p\le 2^{-r}`$. An eligible flipped test at $w$ can be rejected only if its mask is constant on $`R_w`$. Otherwise it admits some passing singleton, and all other rows still admit the generating point. Thus $`L\le pK/11`$. In particular this reasoning uses only the local mask distribution.

Here are sufficient upper bounds for $K$.

| $r$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | $`r\ge8`$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Outside a full star at rank four | 0 | 1 | 3 | 7 | 10 | 14 | 22 | 33 | $`11r/2`$ |

At rank four a row with $`\dim U_w=4`$ pins that tuple. Every other space is supported on at most one common edge. Only flips at $w$ can be rejected and the single-label alternatives apply. Outside this case the table gives

```math
808K\le 11(528+17\cdot2^r),\qquad 8K\le7\cdot2^r .
```

For $`r\ge8`$ use $`32r\le2^r`$. Multiplying by $p$ proves weakness and an unconditional capacity of $`7/88`$ for a conjunction. The same capacity holds for a pinned tuple.

### Proof of the table

Eligible masks at different vertices are distinct because two stars share at most one edge. This gives $`K\le2^r-1`$. Choose $r$ pivot edges on which projection of the summed space is injective. For example take independent columns of a basis matrix. Write $j$ for a vertex's pivot degree. Its projected masks have support on those $j$ positions. Since $`\dim U_w\le j`$, the eligible count at the vertex is at most $`2^j-1\le11j/4`$. The sum of pivot degrees is $`2r`$.

For a more precise count allow $r$ projected singletons globally. The projected masks of weight at least two contribute at most $`2^j-1-j`$ locally, which is $`0,0,1,4,11`$ for degrees zero through four. At degree four the last contribution drops to at most seven if the local dimension is less than four. With dimension four, all four incident projected units lift to actual unit vectors. They must be removed from the global singleton allowance. More generally, a pivot edge joining two vertices whose projected spaces both fill their pivot stars cannot yield an eligible projected singleton. Its unique lift lies in both original stars and therefore has weight one.

* **Rank four.** If the pivots form a star and some outside column of the basis matrix is nonzero, exchange a pivot with that column using a nonzero coefficient. Three edges still meet the old center, and the new edge misses it. If no outside column is nonzero, only the center can contribute eligible masks and in the nonfull case it contributes at most seven. On four nonstar pivots at most one vertex has degree three. With one such vertex there are at most two of degree two. Without it there are at most four of degree two. This gives at most $`4+4+2=10`$.
* **Rank five.** A degree-four star leaves one further edge. Besides the center at most two vertices have degree two and the rest have smaller degree. The bound is at most $`5+7+2=14`$ by either degree-four rule. Without degree four at most two vertices have degree three. If both do, they share an edge. The naive bound is $`5+4+4+2=15`$. Lose at least one by the common projected unit if both projected stars are full, or because a nonfull three-star space has at most three nonzero vectors. With at most one degree three the count is smaller.
* **Rank six.** With a degree-four center there are only two additional edges. At other vertices their total contribution beyond projected singletons is at most six, attained as an upper estimate with one degree three and two degree two. Use $`6+7+6`$. Without degree four the nonsingleton contribution per degree is at most $`4/3`$, giving $`6+16=22`$.
* **Rank seven.** At most two vertices have pivot degree four, since three require at least nine edges. If there are $a$ such vertices, allow nine each after charging at least two of the four excluded units per full star, since each unit is counted at most twice. A nonfull star costs at most seven. The total is at most $`7+9a+4(14-4a)/3\le33`$.

The [profile check](types.py) also enumerates degree counts and a necessary inequality for each prefix of the sorted degrees. A prefix of $j$ vertices gets at most $`j(j-1)`$ internal degree and at most $`\min(j,d_i)`$ from each outside vertex of pivot degree $`d_i`$. This gives slightly smaller ceilings at six and seven. The displayed looser bounds suffice.

## Flatten the circuit while counting physical gates

For the AND bound, retain the physical AND gates. Each target port and each input pin of a retained gate becomes a disjunction of earlier retained outputs and one disjunction of single-row predicates, called its local part. Flatten OR paths only as an identity of Boolean functions. Constants can be included, and repeated terms can be dropped. For the OR bound retain the OR gates instead and use conjunctions throughout. A local part here can read the whole graph. Both arguments may also treat any retained gate already expressible in the respective local class as a free leaf.

Use a coherent selected target witness at each positive point as before. For each output position, count its local part as active when the output is selected and the local part is true. The sum of these probabilities is at most $v$. A selected output rejecting a test either has an active local part rejecting the test or has a retained predecessor that is true on the point and false on the test. This statement holds for both flattenings by the truth tables of AND and OR.

In the latter case, at least one input pin of that retained predecessor also distinguishes the two words in this direction. Follow earlier retained gates until a **pin's local part** distinguishes them. The circuit is acyclic. Each such pin needs to be counted only once across all uses. Let $X$ bound the normalized total of tests charged to these pins, charging each test to just one place. There are at most two pins per physical retained gate. Hence

```math
X\le 2k_\land\,7/11 \quad\text{or}\quad X\le 2k_\lor\,7/88
```

respectively. These bounds use the unconditional capacities, so even a pin selected after seeing the test is covered.

The output local parts must cover at least $`v-X`$ normalized demand. Their deficits sum to at most $X$. The weak ones cover at most $`100X`$. Just as in [the marking argument](shared.md#allow-arbitrary-larger-scopes), at most $`16\cdot101X`$ source labels are absent among strong ports. Mark distinct labels and use the $`1/512`$ error tolerance to embed all fully marked rows. This uses no C++ step. It gives $`\Delta\le C\cdot1616X`$, which proves (4). [Types.lean](Types.lean) checks the numerical steps from the rank and counting hypotheses.

## Why a single arbitrary producer can defeat this count

There is a limitation even on the fixed pair. Choose $m$ pairwise disjoint triangles with no edges between them, one per selected isolated filler. Each isolate with four consecutive requests makes a triangle with consecutive slots in one cycle. The candidate triangles of different isolates are disjoint. Each has just six outgoing edges, so greedy selection keeps at least one in seven. The number of isolates is linear in $v$ by the pinned filler count. Thus $`m=\Omega(v)`$ is possible.

For each triangle test whether its three lists permit a common assignment of the three internal edges, leaving exterior bits free. Per vertex form four ORs over four tuples each, for the two incident internal bits. This costs 36 gates over the three vertices. Test the eight internal assignments with two ANDs each and combine them with seven ORs. AND together the triangle tests. The resulting single output uses exactly $`60m-1`$ gates in this implementation and accepts every positive.

For a flip inside a selected triangle, whenever both internal edges at the flipped vertex are selected and all six outgoing edges are absent from $D$, the test rejects. The internal component has odd demand. This event has probability $`1/256`$ per center. In fact these are all its eligible rejections. With an active exterior edge in the flipped component, route the changed demand to that edge. A smaller closed component inside the triangle has no vertex of active degree two. The normalized rejection count of this one output is therefore $`3m/176`$. Yet for a full all-edges mask and odd demands, a negative, every internal pair at every triangle vertex extends through its free exterior bits. The producer accepts. Counting only its many rejections would miss that failure.

The example also distinguishes two mask distributions. Condition the uniform mask to have **odd** parity across each selected triangle's six outgoing edges. These edge sets are disjoint. Each contains three vertex-disjoint edges. Indeed every triangle vertex has two exterior neighbours, and their union has size at least three since the two core vertices have no other common core neighbour or common requester. The three-vertex case of Hall's theorem applies. Thus no two stars cover even one of these six-edge sets. At least one unconstrained bit per boundary can absorb its required parity, leaving the two-star marginal uniform under conditioning. All bounds above using at most those marginals still apply, while the triangle producer now rejects none of the eligible tests. The [mask replay](types.py) checks all 512 local masks and two arrangements of exterior neighbours. This example limits the use of the original independent masks for bounding unrestricted signals. It supplies no map of the promises.
