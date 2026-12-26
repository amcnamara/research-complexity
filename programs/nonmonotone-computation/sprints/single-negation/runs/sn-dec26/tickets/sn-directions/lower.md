# A connected family with superpolynomial joint price

Use the [transfer and its gate model](transfer.md). For an unbounded sequence of lengths there are explicit positive continuations with

```math
h=O(n\log n),\qquad
\exp\!\big(\Omega(n^{1/14}\log n)\big)\le Q(H)\lt\infty .
\qquad (6)
```

Thus **no fixed polynomial in the raw length and continuation size suffices**, even for a connected pivotal set. The example uses a classical lower bound for monotone separation. We include a weaker elementary estimate sufficient for (6), to keep the deduction independent of any unbuilt formal library or sparse matching premise.

## Specifying both positive verifiers

Take $d$ tending to infinity through powers of two, $`v=d^7`$ vertices and $`k=d^2+1`$. The data $u$ are the $`m=\binom v2`$ edge indicators of a simple graph. In this note $v$ denotes the vertex count. We account separately for the two verifier circuits in (2).

* The positive witness uses $v$ pairs to name a set of vertices. On exact codes write $`P_x^1,P_x^0`$ for the selected and unselected positions. Require at least $k$ selected vertices, and for each pair of distinct vertices $x,y$ require $`P_x^0\lor P_y^0\lor u_{xy}`$. Counting whether at least $j$ among the first $i$ bits are set takes at most two binary gates per state by the usual recurrence of retaining the old answer or using the new bit. Including the clauses and final conjunction costs at most $`2vk+3m`$.
* The negative witness uses $`v b`$ pairs with $`b=\log_2(k-1)`$ to name a color at every vertex. All bit strings of length $b$ are legal. For each edge test equality of endpoint colors, using the OR of two ANDs for equality in each position and then an AND across positions. The failure circuit ORs the conjunctions of edge presence and endpoint equality. This costs at most $`(4b+1)m`$ binary gates.

Both tests are positive on raw bits, including noncodes. The two projected sets are graphs containing a $k$-clique and graphs admitting a proper $`(k-1)`$-coloring. They are disjoint, so a separator exists. The existence direction of (2) and hence (19) apply. We have $`n=m+2v(1+b)+9=\Theta(v^2)`$, $`h=O(v^2\log v)`$. A constant direction cannot work since the two projected sets are both nonempty and (4) forces different values. A linear-size variant follows by adding $`O(v^2\log v)`$ ignored raw inputs, but (6) uses no such padding.

## A classical approximation argument with explicit slack

The relevant classical assertion concerns **separation**, even with arbitrary behavior off the two sets. See Alon and Boppana, [The monotone circuit complexity of Boolean functions, Lemma 3.8 and Theorem 3.9](https://web.math.princeton.edu/~nalon/PDFS/Publications/The%20monotone%20circuit%20complexity%20of%20Boolean%20functions.pdf#page=12) and [the observation credited to Frankl on p. 21](https://web.math.princeton.edu/~nalon/PDFS/Publications/The%20monotone%20circuit%20complexity%20of%20Boolean%20functions.pdf#page=21), Combinatorica 7 (1987). The following is a version of the Razborov approximation method using the ordinary sunflower bound. The lower bound for this graph pair is prior work.

Take a uniformly random $k$-subset $K$ as a positive test, keeping exactly its internal edges. For a negative test color vertices independently and uniformly in $`k-1`$ colors and put in all edges between different colors. A term on $S$ requires all edges within $S$. Empty and singleton terms both mean one. Normalize singleton terms to empty.

Keep at each gate a disjunction of terms of sizes at most $d$, discarding duplicates. Write

```math
p=\lceil 16d\log_2 d\rceil,\qquad B=(d+1)d!\,p^d .
```

Whenever more than $B$ terms are present there are $p$ sets of a common size with identical pairwise intersection, their core. Indeed a family of distinct $r$-sets without such a sunflower has at most $`r!(p-1)^r`$ members. For $`r=0`$ this is immediate. Otherwise a maximal disjoint subfamily has at most $`p-1`$ members. Its union hits every set, and the sets through each vertex minus that vertex obey the preceding bound at size $`r-1`$, giving the claim. Sum over the sizes.

Replace the $p$ terms by the core term, normalizing again. This never loses a positive test. A new false acceptance of a negative test requires an injectively colored core with every petal failing to extend it injectively. Conditional on fixed distinct core colors, these failures are independent and each has probability at most $`\binom d2/(k-1)\le 1/2`$ by the union bound over pairs of vertices. Thus the probability per replacement is at most $`2^{-p}`$, also when the core is a singleton.

Start with the edge terms and Boolean constants. At an OR take the union of the two families. At an AND take all unions of one set from each family, representing such a union by its clique term, and discard unions larger than $d$. The AND operation can only strengthen the product before compression. On the positive test the untruncated product is exact because every nonempty normalized passing set lies inside $K$. A discarded term has probability at most $`(k/v)^{d+1}`$ of lying in $K$. After either gate compress down to at most $B$ terms. There are at most $`2B^2`$ replacements at one gate since each reduces the count.

Union bound over physical gates. In the absence of any local loss on the positive test, the approximated output dominates the exact one there by topological induction. In the absence of any local gain on the negative test, the reverse inequality holds there. Thus for $g$ binary gates the probabilities of false rejection and false acceptance at the output are respectively at most

```math
g B^2 (k/v)^{d+1},\qquad 2gB^2\,2^{-p}.
\qquad (7)
```

No dependence on unfolded path counts enters (7). Since $`B\le d^{(2+o(1))d}`$ and $`k/v=d^{-5+o(1)}`$, both probabilities tend to zero if $`g\le d^{d/3}`$. Yet an empty family rejects every positive test, and any single retained term passes a negative test with probability at least $`1-\binom d2/(k-1)\ge1/2`$. This contradiction and the projection in (4) give (6).

## How components and local choices affect the price

Products give four controls at comparable lengths. A product of pivotal sets is realized by conjoining the lower tests and disjoining the upper bad tests in (3). In general take $`H_1(x,z)\land H_2(y,z)`$ only with care, since that need not realize the product. Using the separate lower and upper tests costs two binary gates per factor added, besides their tests and the final two output gates.

For a nonempty product, the vector price is at least the maximum of the factor prices and at most their sum. For the lower bound pin the other inputs at any pivots and retain one factor's outputs. Projecting both the intersection and union proves that they work on that factor. For the upper bound place all vectors side by side. Sharing across factors is permitted in both inequalities. With coordinate adjacency, component counts multiply, since each edge changes just one factor and paths may also change one factor at a time.

* A pair required to have exactly one bit present has two isolated pivots. The two opposite input wires give a vector of zero gate cost, with $Z$ equal to the pivot on that pair.
* A triple required to be nonempty and nonfull has six connected pivots. Either cyclic permutation of the three raw wires works. The corresponding zero set enlarges a singleton to a doubleton or shrinks a doubleton to a singleton. There is no fixed choice of constant preferences passing the earlier test on every face. Two preferences agree. Pin the third input to one for two one preferences and to zero for two zero preferences. The resulting square is missing exactly the desired common corner.

Take $q$ triples and optionally $q$ pairs. Without the hard factor these examples have zero joint gate cost. With the hard factor, take $`q=n`$ for the length in (6). They still have the lower bound (6) up to constants, since the new length is within a constant factor. Both variants have at least $`2^q`$ distinct optimal extensions of a minimum vector on the first factor, by the two choices per triple. Without pairs the product is connected. With pairs it has $`2^q`$ components. Thus neither exponential multiplicity decides the question.

**Actual guard control.** Without pairs the output again has a constant replacement. With pairs any compatible guard is constant on each component. Fix a single word in every connected factor and in a dual copy of the guard supply its complemented constant bits. At each remaining pair feed the opposite raw port. This supplies the desired complement on every pivot with at most the original guard's binary count and no extra NOT. The full output costs at most that count plus the continuation size. Thus the lower bound survives many components and many equally good local choices, while a single actual guard still admits cheap deletion.
