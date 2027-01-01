# Charging whole winning regions on a sequence of smaller triple problems

GLUE · [slack](../../../../../../OBLIGATIONS.md) · author proof. Use the [actual contacts and direct price transfer](contacts.md) throughout. A law means a probability distribution on physical triples. Only these legal tests on a fixed core occur.

## Result

Suppose the edge body $R$ on $N$ labels has a lift with $a$ inequalities. For **every** $`5\le l\le N/3`$, put $`s=\lfloor N/(3l)\rfloor`$ and $`M=\lceil3s^2/4\rceil`$. There exists an edge body $P$ on $l$ labels with $`H(P)\le H(R)`$ having the following properties simultaneously.

For every distinct nonempty face $X$ attained as the **whole** winning face of $P$ at a legal law, there is a set of $`p_X`$ original lift inequalities. A point $z$ of $P$ that wins somewhere has a smallest such attained face $X$ containing it. Its entire winning region on legal laws is described using just those $`p_X`$ nonnegativity constraints on multipliers, and free equations, in addition to the given law domain. In particular this counts winning regions at ties. We have

```math
   \sum_{X\ \mathrm{attained}} 2^{p_X}
       \ \le\ \sum_{Y\ \mathrm{minimal}} 3^{p_Y}
       \ \le\ 4^{a/M}.                                               \qquad (1)
```

Minimal refers to inclusion among attained faces. Sets assigned to smaller faces contain those assigned to larger ones. A law is allowed to use any nonnegative certificate on those indices. The bound includes all regions of positive dimension in the law simplex and all its boundaries. Both the logarithm of the number of attained faces and each individual region cost are thus $`O(l^2\log N)`$ if $`a=O(N^2\log N)`$. In fact the *same* scale bounds the total extra inequalities tight on reaching the end of any chain of further maximizations by legal laws on this smaller problem.

This is a local consequence about the **negative body alone**. The actual body $P$ is an affine image of a face of $R$, so its inherited **shared** lift uses at most $a$ inequalities. Formula (1) does not cut this last number down to $`O(a/M)`$. The cheaper descriptions are separate, with unrestricted reuse across them. No lower bound on the joint table is assumed.

## Many choices with all earlier targets zero

Use three banks, each with $s$ disjoint blocks of size $l$ indexed from zero. Take all triples of block indices $`i,j,k`$ with

```math
                    i+j+k=\lfloor 3(s-1)/2\rfloor .
```

There are $M$ such triples. For $`s=2b`$ stars and bars with the three upper bounds subtracted gives $`\binom{3b}2-3\binom b2=3b^2`$. For $`s=2b+1`$ it gives $`\binom{3b+2}2-3\binom{b+1}2=3b^2+3b+1`$. Use any order. At any stage the three specified blocks are current. In each bank give labels in lower blocks value zero, those in higher blocks value one. Every other block triple has at least one index smaller and at least one larger than the current ones, by equality of sums. Thus **every triple** taking one label from each block of any earlier block triple is tight, for all assignments in the current blocks. Unused labels can be constants.

Index the labels of each current block by $`1,\ldots,l`$ and give equal indices the same literal or constant under any desired labeling of the $l$ positions. Replace a triple of distinct positions by the uniform average over its six placements, one per bank. This respects all signs, patterns and monochromaticity tests. Write $`A_1,A_2,A_3`$ for the current lists of physical labels. The map on a physical edge point $z$ is

```math
               (\pi z)_{ij}=\tfrac16
                 \sum_{\alpha\ne\beta}z_{A_\alpha(i),A_\beta(j)}
                     \quad(i\lt j).
```

Indeed for each of the six placements of the two endpoints the third is forced. Hence a legal law on the $l$ positions acts on $`\pi z`$ exactly as its physical replacement acts on $z$, including the full set of optimizers.

Start with $`G=R`$. At a stage use $`P=\pi G`$, choose any law there, and replace $G$ by the full maximizing face on $G$ of its physical replacement. The new face is exposed on $R$ by an actual law on the blocks used so far. Inductively take an arbitrarily small positive step from the previous exposing law toward the new one. Every external vertex with a strict gap stays out. This allows choices conditional on the whole preceding history.

At **every** stage $`H(\pi G)\le H(R)`$. For each pattern at a common winning point of $`\pi G`$, use the specified embedding of its law and the same fixed preimage of that point in $G$. Mix toward each replacement by a sufficiently small positive amount from the previous exposing law, omitting this step at the root. All earlier mass is tight on the fixed current labeling. The moving mass remains positive however small it was. This proves the assertion for arbitrary representative mixtures at ties. In particular we never choose a preferred optimizer per row to count contacts.

## A weighted count with all ties included

Use the original fixed lift. For each face $G$ let $`I(G)`$ be the inequalities tight on its whole preimage face. Such a face is determined by those indices, including for unbounded fibers. For projected vertices $v$ use the corresponding preimage faces. Put

```math
           Z(G)=\sum_{v\in\mathrm{vert}(G)}
                      3^{|I(v)\setminus I(G)|}.
```

The active sets of different vertices are distinct, so $`1\le Z(R)\le(1+3)^a`$. For this fact compare [Goemans's face count, page 2](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=2). A local attained face $X$ corresponds to a whole subface $`G_X=G\cap\pi^{-1}X`$. Put $`J_X=I(G_X)\setminus I(G)`$, $`p_X=|J_X|`$. All the $`J_X`$ are distinct, and inclusion is reversed.

Intersecting attained faces that have a common point gives another attained face, by averaging their laws with positive weights. Therefore distinct minimal attained faces $Y$ are disjoint. Every attained face contains a minimal one, and its set of new indices is a subset of the latter's set. This proves the first inequality of (1) by summing $`2^{|J|}`$ over all subsets of each $`J_Y`$. It also proves the existence of the smallest attained face containing a given point with a nonempty winning region, by intersecting all attained faces containing it.

The vertex sets of the corresponding $`G_Y`$ are disjoint. On each such set the exponent splits into $`p_Y`$ and the remaining exponent within $`G_Y`$. Thus

```math
      Z(G)\ \ge\ \sum_{Y\ \mathrm{minimal}}3^{p_Y}Z(G_Y)
          \ \ge\ \left(\min_{Y\ \mathrm{minimal}} Z(G_Y)\right)
                              \sum_{Y\ \mathrm{minimal}}3^{p_Y}.
```

Continue at a minimizing child at each stage. Along the single resulting sequence the product of the last sums is at most $`Z(R)\le4^a`$. At some stage the sum is at most $`4^{a/M}`$, proving (1). This charges actual indices and actual full faces even when the optimizer fan has many walls. No independence across alternative sequences is used. More generally, for a fixed positive integer $t$ use base $`1+t`$ throughout to get the three bases $`t,1+t,2+t`$ in (1), possibly at a different stage.

## The region description

Restrict the original lift to the preimage of $G$ by making $`I(G)`$ equations. Use the current affine projection to $P$. For a point with smallest attained face $X$, a legal row wins at that point precisely when all of $X$ wins. In the direction space of the lift's equations on this preimage, impose that the pulled-back row functional be a nonnegative combination of the outward inequality functionals indexed by $`J_X`$. Necessity follows from linear duality and complementarity at a relative interior point of the preimage of $`G_X`$. Sufficiency follows by evaluating the inequalities there and at any competitor. Differences remove all affine constants. The optimum is finite and attained. This proves the stated description with $`p_X`$ inequalities even if the preimage has rays. It applies on the given domain of triple laws and charges no description of that domain.

Any chain of later legal restrictions within $P$ ends in a single attained face by the same small-step argument. The active index increments telescope and their total is bounded by its $`p_X`$. Different chains may use entirely different subsets. In particular the inequality about the sum in (1) is stronger than bounding a single chain, but does not make the union of all physical indices small.

## A limit on amplification by this argument

Even with arbitrary physical laws and labelings, any ordered list of complete smaller triple tests in which **all** earlier rows are tight on the current test and all the current monochromaticity columns are preserved up to a positive scale satisfies

```math
                      \sum_j\binom{l_j}2\le\binom N2
                                \qquad(l_j\ge5).                     \qquad (2)
```

Here the current words on physical labels are fixed for the entire current test. On those words the map from physical edge readings to target columns is linear in the law's edge vector. Use total edge mass divided by three for the constant in [the loss formula](contacts.md#applied-price-and-resource). Earlier rows map to zero. The current pure triple losses have rank $`\binom{l_j}2`$. In sign variables a pure loss is one quarter times one plus the three pair products. Pair characters are independent, by averaging against each. The edge incidence vectors of triples span the entire edge space on at least five labels. Indeed in an annihilating array compare triples swapping two labels. The differences of their incident entries sum to zero at any two other labels. Three other labels force all these differences to vanish, leaving only a constant array, necessarily zero. Positive rescaling preserves rank. Thus each stage adds at least this much dimension modulo all earlier rows. This proves (2), also for adaptive lists satisfying the stated condition along a path.

For equal sizes the block construction therefore attains the largest possible order $`\Theta(N^2/l^2)`$ of this particular repetition. Formula (2) does not apply if only some earlier rows have to vanish. In particular, it is no upper bound on the total number of optimizer changes.

## Evidence and first gap

[Local.lean](Local.lean) checks the index sign split, weighted subset sum, covering by active supersets and the inequality for one layer. At Lean 4.19 with trust zero and warnings as errors the reported axioms are `propext`, `Classical.choice` and `Quot.sound`. [local.py](local.py) checks every ordered pair of block centers for $`1\le s\le21`$, the six placements through nine positions, all 65,535 nonempty active-set families on four indices and every attainable face for the edge cubes on three to six positions (1, 11, 186 and 6,114 faces). Use [the same commands](contacts.md#evidence-and-scope) with the indicated filenames. The projection, face and dual arguments, dimension ceiling and asymptotics are hand proofs.

The active-preimage count uses the standard face argument cited above. See [the simultaneous bounds](incidence.md#evidence-and-gap) for coverage and source limitations. A further title query on extension complexity of faces had no exact title hit in those snapshots. The local count and the dimension ceiling are author deductions. Priority is unresolved. Earlier work on [simplex faces](../om-glue/simplex.md) used additional mask labels for pair separation. The sum condition here uses only actual triples, and pays for subdivision through all attained faces of one smaller body.

The missing step is a lower bound on these weighted incidences or another charge that survives shared lift indices across incompatible law choices. With the present bounds, $`a=O(N^2\log N)`$ permits $`2^{O(l^2\log N)}`$ local attained faces. A short list of walls is not justified.
