# The same array resets fail even after arbitrary vertex relabelling

The [labelled objection](routing.md#a-positive-test-catching-the-change) extends to **every** relabelling of the unmodified graphs in (28) and (32). At each fixed native weight $w$ a single polynomial positive test accepts all their native no graphs and rejects all their native yes graphs. It follows that a reset has positive drop **one**, even after independent uniform relabelling. This is a failure at some fixed polynomial price. The degree of that polynomial can be very large.

We give a structural circuit bound for these particular images. The circuit need not recover a unique labelling. The ingredients are polynomially many independent sets, a fractional constraint on their sums and the parity argument for [the comparison example](contrast.md#an-invariant-of-one-layer-that-separates-game-equivalent-graphs). These arguments deal with ordinary circuits inside one layer. We do not assume positive circuits for matching on a band.

## A polynomial family containing the hidden parts

Ignore isolated vertices. On the remaining graph the parts together with the fillers as singletons partition the vertices into exactly $`k=V/2`$ independent sets. This partition is unknown to the test. For an ordinary circuit we can include the following candidate sets, keeping only independent sets, at polynomial size.

1. Include every set of at most 256 vertices. This covers all control parts, each two-vertex address part, and each filler.
2. For each set $U$ of 256 vertices and each half $H$ of it, take the group of all vertices outside $U$ whose neighbours within $U$ are **exactly** $H$ or **exactly** $`U\setminus H`$. Allow unions of up to three groups and up to one additional vertex.
3. In the batched case use also the common nonneighbours of two vertices, excluding the two themselves, with up to two vertices adjoined. Allow any set formed this way, or a set of size at most two, with one optional deletion and up to three more vertices adjoined. This includes sets needed for a column bound below.

In 2 take $U$ to be a control part for one bit of a selector number, a bucket address or a flag's prescribed bucket. Its options are all eight-bit assignments. Take $H$ to be the even class. The indicated group consists exactly of the external vertices asking for that bit in either polarity. Indeed other parts of the parity construction either see the whole part or see a class specified on a nonempty **proper** subset of the eight positions. Such a class contains both parities. Distinct rows have proper intersection by (26). The bit fields in the construction are disjoint and each equality requirement specifies all bits of its field. Their lengths are positive for sufficiently large $m$.

Thus 2 gives the whole selector part. It also gives all incident options in one bucket, to which we add the unused option. It gives all bucket choices for one matching flag. There are at most three flags per matching row, so the union with an optional dummy gives the entire row part. This covers the enabling row as well.

For (32) the remaining part is the set $S$ of section choices. For $`q\ge 2`$ take a real row option in each of two different sections. Among the remaining vertices their common nonneighbours are precisely $S$ with these two section choices removed. Indeed their conflicts inside the sections are disjoint and their control requirements are on disjoint parts. The selector and fillers see both. Step 3 now includes $S$, and also $`S\setminus\{s\}`$ with up to three mutually nonadjacent real options of section $s$ adjoined. All of these sets are independent. For small $S$ the direct enumeration works too.

The number of tuples used here is polynomial in $V$. In particular the number of half choices in 2 is a constant. Enumeration requires no evidence about which particular tuples found the true partition.

## What an ordinary circuit can infer on this family

For this family $`\mathcal A`$ of independent sets consider formal nonnegative rational weights $`y_v`$ on nonisolated vertices with
```math
\sum_v y_v=k,\qquad \sum_{v\in A} y_v\le1\quad(A\in\mathcal A). \qquad (35)
```
Infeasibility implies a native no. Call a set in the family tight if every solution attains equality on it. Each part of the hidden partition is tight, since their upper bounds sum to exactly $k$. There may be additional tight sets. Tightness is a polynomial size ordinary predicate by minimizing each indicated sum in this bounded rational system. We use the [polynomial linear programming theorem of Khachiyan](https://www.mathnet.ru/eng/dan42319) in [the rational optimization formulation](https://www.mi.fu-berlin.de/wiki/pub/AgMathLife/OptLecture4MaterialsWS15/LinOpt4.pdf#page=4). All coefficients have polynomial bit lengths and there are polynomially many sets and vertices.

For each vertex $v$ consider one further predicate on the graph, using formal bits $`z_x`$ for all nonisolated vertices and the following **linear equalities modulo two**.

* Require $`z_v=1`$ and $`z_x=0`$ on all other vertices nonadjacent to $v$.
* Require the sum on each tight set to equal one.
* For each pair of tight sets use their two copies as the sides of a bipartite graph, joining equal or adjacent vertices. In every connected component require the sum of the bits on one side to equal the sum on the other.

These are ordinary polynomial size predicates of consistency of linear equalities, with connected components given by ordinary reachability. Add $`y_v=0`$ in (35) whenever this predicate fails for $v$. Use feasibility of the resulting rational system as the ordinary test. Only the **initial** tight sets are needed.

Any threshold clique here has exactly $k$ vertices. Its indicator satisfies (35), meets every tight set exactly once, and witnesses the bit equalities for every one of its vertices. The equality edges in the bipartite graphs allow the same choice on overlapping tight sets. Thus every such clique survives the additional zero constraints.

Conversely, if an external vertex requires even one incorrect displayed bit, its consistency predicate fails. Apply the equalities to the true control parts. Their option sums are odd. Between any two such parts the connected components group options by their common restriction on the intersection, since all restrictions there occur on both sides. Taking the sum modulo two of the assignments marked in each part produces local assignments agreeing on every intersection. These combine into one global assignment with all basis parities zero, so every row parity is zero. If a vertex $v$ requires an incorrect bit, all marked options in its designated part must have odd parity to be adjacent to $v$. Their number is odd. Their sum cannot have even parity. This contradiction proves the claim. It uses no recovery of names by the circuit.

## The surviving fractional weights force a matching

Suppose (35) with these zero constraints is feasible. The unique correctly prescribed selector has weight one. Every real row option with positive weight uses the correct bucket for its flag. It is incompatible with that bucket's unused option, which therefore has weight strictly below one by the two-vertex inequality. Since the bucket part sums to one and wrong addresses have zero weight, the option for the prescribed address has positive weight. Its conflict with that address's idle option forces positive weight on the demanding option. This in turn forces the array edge to the weight-one selector to be present. All these inferences use only strict positivity and the independent pair inequalities.

In (28) the remaining row options therefore give unit weight in each matching row on actual high flags. At most one unit enters each matching column, since its options using the prescribed buckets form an independent set of size at most three. For any set of matching rows its total mass equals its cardinality, and its neighbouring columns absorb at most their cardinality. Hall's condition holds.

In (32) some section choice $s$ has weight $`\lambda\gt0`$ since $S$ sums to one. Its conflict with every dummy in that section gives total real weight at least $`\lambda`$ in each row there. This includes the enabling row, so its switch is high. For each matching column take $`S\setminus\{s\}`$ together with all its real options at the prescribed buckets in section $s$. The inequality supplied by 3 bounds the column mass by $`1-(1-\lambda)=\lambda`$. Hall's argument after division by $`\lambda`$ gives a matching. This proves the ordinary test correct on both constructions. It makes no assertion of correctness on arbitrary graphs.

## Consequence for the actual comparisons

Complement the ordinary output, keeping two polarities at each gate. On weight $w$ use the positive threshold for $w$ **other** ones at every negative input. This gives the asserted polynomial positive test on that layer with all $N$ inputs counted. Both endpoints of each prescription change in (30), or each batch boundary in (33), have the very same deterministic total weight. This proves the unit drop on these links at a sufficiently high fixed polynomial price. Relabelling, mixing and hiding the programme in larger index sets do not reduce it on these supports.

More generally write $F$ for this complemented ordinary output. For $`1\le t\le N+1`$, OR the native weight cut at $t$ with the positive version of $F$ on layer $`t-1`$ guarded by the native cut at $`t-1`$. The result tests $`|x|+F(x)\ge t`$ on every graph. Summing intervening gaps gives
```math
\mathbb E|P_{i+1}|-\mathbb E|Q_i|\ge 1-(N+1)\epsilon \qquad (36)
```
whenever the two laws are on these images. Thus even an equal **mean** reset fails at $`\epsilon\lt1/(N+1)`$ if the price is high enough. A positive increase of one at each reset could absorb this last bound. The comparison does not exclude a different design spending that amount or answer the unrestricted implication to bands.

In particular, the [pebble equivalence](game.md) is a real restriction on this very array experiment. The cut agrees on all vertex relabellings for the relevant support and nevertheless separates two graphs equivalent with linearly many pebbles. No marker vertices have been added.
