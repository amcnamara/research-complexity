# Can one bit replace an anchor name?

These are the adverse controls I developed after the statement freeze, before reading the new parent's evidence. They concern the [chain obligation](../../../../../../OBLIGATIONS.md). I used the graph formulation in the [earlier noisy conversion](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/proof.md#sending-a-short-answer-for-every-question), which I had reviewed before this assignment.

## A shared graph would be enough

Suppose the parties have $n$ indexed rectangles. At a fixed transcript let $S$ be the indices whose left side contains the supplier. Suppose they share a simple undirected graph on all $n$ indices. Require two properties.

* The true set $S$ is independent.
* The observer can retain all true active indices, label them with the correct common sign, and label other retained indices so that opposite labels always form an edge.

Take any integer $`1\le t\le n`$. Order all pairs of disjoint $t$-subsets publicly. In order, if both sides remain and every cross pair is an edge, remove an entire side missing $S$. Such a side exists by independence. Send one bit specifying which side, choosing the first if both qualify. At most $`\lfloor n/t\rfloor`$ bits are used and zeros fill the unused slots. The observer knows exactly when to consume a bit. Every step keeps $S$ and a skipped test cannot become applicable later. No surviving pair of parts of opposite signs can both have size at least $t$.

The [Lean proof](Side.lean) of `Side.eliminate` generalizes this calculation to an arbitrary ordered list of pairs of sets. Each set has size at least $t$, and at least one of the two sets in each pair misses $S$. It verifies the bound on the number of bits, survival of $S$ and failure of every listed test on the final set, including arbitrary padding after the last bit. The common list is a hypothesis.

After restricting to survivors, check overlaps as in the earlier conversion. For each pair of retained indices sharing any sensitive question allowed by the observer, compare their signs with predictions made on one such question. All comparisons incident to any true index are legal by the product domain. When those predictions are accurate, deleting all disagreeing endpoints preserves all true active indices and ensures the right answer at every covered question. A default sign and $t$ padded names suffice, by listing the smaller surviving sign class. No inference about the sign of an illegal comparison is required.

Set $`b=\lceil\log_2(n+1)\rceil`$ and $`t=\lceil\sqrt{n/b}\rceil`$. Then

```math
\lfloor n/t\rfloor\le\sqrt{nb},\qquad
tb\le\sqrt{nb}+b\le2\sqrt{nb}.
```

Here $`1\le b\le n`$. This balances a bit per removal against a full name per exception. The old construction supplied two close score vectors. The shared graph assumption needs its own justification.

## Two graphs arbitrarily close to one another

Index four consecutive groups of $t$ sites by $`0,1,2,3`$. The true sites are the first members of groups one and two. Consider two tests, on groups zero and one and on groups two and three respectively. Give the first observer access only to the first two groups and the second observer only to the last two. There is no cross conflict between the tests. On the second test the scores are $+1$ on group two and $-1$ on group three. Group one has score $+1$. On group zero take scores

```math
-1/5-\eta\quad\text{at the supplier},\qquad
-1/5+\eta\quad\text{at the observer}
```

with arbitrarily small $`\eta\gt0`$. True scores agree and have full margin. For the rule that thresholds opposite scores at magnitude $`1/5`$, the supplier sees both tests and the observer sees only the second. In the common ordering, the bit string is zero then one, removing groups zero and three respectively. Reading the first bit at the second test removes group two and loses its true site.

These scalar scores are compatible with the one-hot representation of a first message. On three tape atoms use masses

```math
\frac{1+1/5-3\eta}{2},\quad 2\eta,\quad
\frac{1-1/5-\eta}{2}.
```

Let the supplier vector be one-hot on the first label everywhere. Another vector uses a second label just on the middle atom. Use their midpoint for the observer. Give the first label signs $`(-1,-1,+1)`$ on group zero, and the second signs $`(-1,+1,+1)`$. On other groups keep the specified constant signs. The squared distance from the supplier to the midpoint is $`\eta`$. The discrepancy can thus occur within any fixed positive norm tolerance. The example tests a local rule under the stated graph and score properties. It makes no assertion that a particular stopping procedure produces those vectors.

## Other controls

A dictionary that merely gives a superset of the true anchors need not work. With a complete conflict graph and one true index, adding any false anchor and deleting all neighbors erases the only true index. This failure is specific to treating all names in a superset as valid anchors.

For a nonintegral cover take unequal pairs on five symbols. Give each of the ten directed cuts from a two-element subset to its complement weight $1/3$. Each ordered unequal pair is covered by three cuts. A complete rectangle has disjoint projections and covers at most six of the twenty edges, proving optimality at $`w=10/3`$. Use sixteen equally likely slots with two for each of the first six cuts and one for the others. Each pair has sampling mass at least $`3/16`$. On 27 independent draws the miss probability plus a conditional error of $`1/8`$ is below $`1/3`$. The calculation is pointwise and does not require covering all pairs on the same draw.

Run `python3 -B controls.py` here. [The exact tests](controls.py) check 33,856 graphs and 578,099 graph and independent-set pairs at $`(n,t)=(4,1),(5,2),(6,2)`$. They check the two-test failure for three side sizes down to $`\eta=2^{-42}`$, false anchors on cliques through ten vertices, all weighted pairs on the fractional example and rounding through powers of two of exponent 256.

## How much pointwise slack is enough?

The following calculation tests the last conversion independently of how the list of tests is produced. Suppose that for every distribution on the covered legal triples of a fixed list of $n$ rectangles some chain has success at least $`1/2+1/100`$ in expectation, with the **same** length bounds for every distribution. Finite minimax on triples versus deterministic capped maps gives a public mixture with that success on each triple. The set of deterministic maps is finite, so round the distribution to dyadic weights within total variation $`1/200`$. The advantage is now at least $`1/200`$. No input is chosen after this draw.

Take 80,001 independent repetitions and majority. The variance of the number of successes is at most $`80001/4`$, so the probability of failure is at most $`10000/80001\lt1/8`$ by Chebyshev. The supplier concatenates all messages, the observer reads only its corresponding fields in each copy, and the reader knows the same public tape. There is only a constant length multiplier, even when the separate codes have no spare accuracy.

For $`n=\lceil 8w\rceil`$ draw the list independently with replacement, with probability at least half the normalized weight at every rectangle. Rounding upward from those half weights with resolution smaller than half the reciprocal of the finite support size leaves space to distribute the remainder. Each fixed legal pair has hit probability at least $`1/(2w)`$ per draw. For $`0\lt p\lt1`$, the binomial theorem gives $`(1-p)^{-n}\ge1+np`$. Thus a miss has probability at most $`1/5`$. With fresh coins conditional on the list, even a sure error on a miss costs at most

```math
1/5+1/8=13/40\lt1/3.
```

There is no simultaneous coverage requirement. Empty restricted domains can use constant maps. All lengths can be fixed before sampling because $`w\ge1`$, $`n\le9w`$ and the layout is uniform over lists.

A small adverse example explains the need to fix representatives before using a prediction tape. Take one supplier, one observer, three nested nonempty right sides $`\{1\},\{1,2\},\{1,2,3\}`$ and a constant positive target. On a uniform tape in $`[3]`$ let the decoder be negative on just the question named by the tape. Each fixed question has error $`1/3`$. Choosing the question from the last right side to be the tape itself produces error one. If the exact decoder maps its two possible bits to opposite signs at all three questions, inversion alone cannot repair that selection. A valid overlap comparison can instead choose any one fixed question on each relevant pair and use a fresh independent block for all those comparisons. Their errors can be arbitrarily correlated across pairs since the union bound requires only the marginal estimates.
