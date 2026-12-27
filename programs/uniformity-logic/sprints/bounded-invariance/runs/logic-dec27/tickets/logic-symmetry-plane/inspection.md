# What an inspector would decide

With [the shared graph and exact-half predicate](spectrum.md), write $`B(\theta,n)`$ for the prescribed question and $`I(\theta,N)`$ for existence at some $`1\le n\le N`$. Both reject zero. Odd prescribed orders fail. A positive order means a positive number of vertices. The singleton is the only trace of an order seen by the ordinary two-variable sentence.

An inspector is **one computable deterministic algorithm** on the explicit description and unary argument. Require polynomial time in that argument plus two for each fixed description, including preparation, conversions, writing, all calls and output. No degree is given or assumed computable. Descriptions are fixed first.

| Inspector | Equivalent existence statement |
|---|---|
| Prescribed $B$ | $`\mathrm E=\mathrm{NE}`$ |
| Inclusive $I$ | Full bounded order inspection for least fixed-point sentences with auxiliary order |

Full inspection asks for order independence through the inclusive bound over all finite structures of the given signature. Any disagreement is on a single structure with two orders. Empty structures have only one order. The [program criterion](https://github.com/amcnamara/research-complexity/blob/05d818df6f714f94660e71442ed027776faa230d/programs/uniformity-logic/STATE.md) identifies this second existence statement with a p-optimal proof system for TAUT via [Chen and Flum, definitions 5–6, equation (4) and theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5). In one direction inspect and then evaluate on the input. Conversely disjoin their bounded model checks of the sentence and its negation on the same empty-relation structure of the bound size, charging construction. Both checks fail precisely on noninvariance through that bound.

## Recognition for arbitrary descriptions

Use a separate rotation certificate as in [CLOCK](https://github.com/amcnamara/research-complexity/blob/1aa4544ace3aaf94fbc15da8aeb841f2c4290f4d/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-planar/inspection.md#recognition-of-an-arbitrary-witness) and [Esperet and Lévêque, sections 3.1–3.2](https://arxiv.org/pdf/2102.04133#page=4). On a nonempty connected simple cubic graph give a cyclic successor at every neighborhood. For each oriented edge use the permutation

```math
 (u,v)\longmapsto(v,\mathrm{next}_v(u)).
```

With $m$ undirected edges let $f$ be its number of orbits. Require $`n-m+f=2`$. A plane rotation exists exactly for a planar graph. A drawing gives the face walks, including both sides of a bridge. Conversely take oriented vertex disks joined by untwisted edge strips in the specified orders. Boundary walks are these orbits. A spanning tree thickens to a disk, and each remaining strip splits a boundary or joins two. Equality requires all $`m-n+1`$ additions to split. Place the tree disk on the sphere. Each split can be drawn inside the complementary disk at that boundary and leaves two complementary disks. This realizes the rotation and proves planarity. Failure of a particular rotation excludes only that certificate.

## Prescribed sizes

Over a self-delimiting description with linear overhead and a binary size, guess one graph and one rotation. Verify simplicity, symmetry, exact degree three, connectedness, bipartiteness and the rotation test. Evaluate every start on that very graph by bottom-up tables of at most $`(n+1)^2`$ assignments per subformula, projecting by scanning all possible values. Reject malformed inputs. The total time is a fixed polynomial in $`|\theta|+n+2`$, even with sequential scans. Thus the joint binary language belongs to $`\mathrm{NE}`$, nondeterministic time $`2^{O(b+1)}`$ in bit length $b$. If $`\mathrm E=\mathrm{NE}`$, deterministic time $`2^{O(|\theta|+1)}(n+2)^{O(1)}`$ suffices including unary conversion.

For hardness use [the cubic fixed test](https://github.com/amcnamara/research-complexity/blob/3de535068cbeadb1d0d4fb7a66a988201ad43e3f/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-cubic/inspection.md) with our new spectrum. Let $U$ contain binary codes of triples $`(P,x,1^a)`$ where the explicit nondeterministic machine accepts $x$ within $`2^a`$ steps. Use self-delimiting linear coding. Simulation with sequential tape and instruction lists and a counter takes polynomial time in the input length plus $`2^a+2`$ per branch. Each language in $`\mathrm{NE}`$ reduces to $U$ with linear output length by fixing its machine and taking $`a=K(|x|+1)`$ for a fixed sufficiently large integer $K$.

Use the binary numeral $1y$ of unary index $`j\ge1`$ to test $`y\in U`$. This has a known polynomial bound in $`j+2`$. Apply the [parallel timer](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) to this test. For any such explicit bound choose a fixed effective $`D\ge1`$ so that the power below strictly exceeds the branch bound. The blank machine guesses a positive length in parallel on data and timer tapes. Writing delimiters and marks, returning and staying once at the left delimiter cost $`2j+3`$ joint transitions (move left on writing the right delimiter). Run the test in parallel with $D$ timers. Each takes $`j+1`$ signals to cross and one to reverse and relay on that tick. The first timer receives one signal per tick and subsequent timers receive the preceding relays. Retain the test bit, stopping acceptingly only on success at the first final relay. Endless guessing never accepts. The exact acceptance time when successful and its graph order are

```math
 T(j)=2j+3+(j+2)^D,\qquad W_M(j)=C_M(T(j)+1)^2 .
```

Both maps strictly increase. The [spectrum](spectrum.md) gives one fixed sentence $`\theta_*`$ with $`y\in U`$ exactly when $`B(\theta_*,W_*(j))`$. This includes the empty string. The binary order has length $`O(|y|+1)`$ and takes polynomial work in that length to compute. Writing it in unary and using a fixed polynomial algorithm even for **this sentence alone** costs $`2^{O(|y|+1)}`$. Composing with the linear-output reduction gives $`\mathrm{NE}\subseteq\mathrm E`$, hence equality. The timer bounds our own explicit test.

## Inclusive sizes

**Using the inclusive inspector.** For a fixed least fixed-point sentence $`\chi`$ and positive unary $j$, guess the relation tables once, guess and verify two linear orders and evaluate twice, looking for disagreement. A fixed-point iteration of arity $r$ from empty has at most $`j^r`$ strict increases. Nested evaluation and all assignment scans have an effective polynomial bound for the given syntax, including the table guesses. Apply the same timer with this test's bound, then the spectrum. For $`N\ge1`$ the **one** query

```math
 I(\theta_M,W_M(N))
```

detects precisely a disagreement through $N$. Complement the answer. The syntax expansion, including construction of $D$ and the full alphabet, depends only on $`\chi`$. Unary powers can be produced by repeated nested scans, and the final square by writing $`C_M`$ marks per pair of positions in two rows of length $`T(N)+1`$. This costs polynomial time per description including writing. No runtime degree of the inspector enters the construction.

**Using the full inspector.** Build a least fixed-point sentence on the graph relation and an additional ternary relation encoding cyclic successor at each vertex. These relations are **fixed across the two orders**. They have the original domain. The additional relation belongs only to this reduction, and is absent from $`\theta`$.

1. Guard positive size, simplicity, symmetry, exact degree three, connectedness by reachability and bipartiteness by excluding odd closed walks. For the last test seed with edges and close under extension by two edges as in [Odd.lean](https://github.com/amcnamara/research-complexity/blob/b512c71b739c14cd378044118aa6933728576eec/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-bipartite/Odd.lean). Require the ternary relation to give exactly one cycle on each neighborhood and no other triples.
2. On ordered adjacent pairs compute reachability by iterating the dart permutation. Choose the lexicographic least pair of each orbit using the auxiliary order. Require at least two representatives. Compare the set of undirected edges represented by $`u\lt v`$ with the union of all diagonal pairs and the face representatives except the first two. The union is disjoint because darts are loopless. Its size is $`n+f-2`$, so equality is exactly Euler's test. Valid plane cubic graphs have $`f=2+n/2`$. The representative choices may depend on order, while this Boolean result cannot.
3. After renaming bound variables replace $F$ in $`\theta`$ by equality to a new free vertex. This defines the order-independent success set $A$. Compare $A$ with its complement. In both comparisons, for two nonempty lists in the induced order, seed a relation with the first pair of items and close positively under simultaneous immediate successor. Require the two last items to be paired. Induction gives equal ranks and exactly the available ranks, as in [Ranks.lean](https://github.com/amcnamara/research-complexity/blob/651ce79259ccf27811277e491d95b28a2e394075/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-balance/Ranks.lean). This works also for lexicographically ordered pair lists, using a four-place relation. Empty vertex lists must fail the positive balance test.
4. Conjoin all guards with membership of the first vertex in $A$. A failed guard is constant across orders. With all guards true both first choices occur, so two orders disagree.

Thus one bounded inspection at the unchanged bound, complemented, decides $I$. The full inspector ranges over structures supplying possible rotations. A planar balanced graph admits a valid one and no invalid graph can obtain disagreement. A bad rotation on a good graph is harmless. Deriving each local rotation by sorting its neighbors under the changing order could discard real witnesses, as [the cube test](guard.py) illustrates.

Scanning prescribed sizes would suffice for inclusive inspection. No converse of this last observation, strict separation, class equality or unconditional lower bound follows here.
