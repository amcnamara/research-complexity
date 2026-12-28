# Repairing every recognized torus in an arbitrary graph

COUNT · [cores and their exact label counts](flat.md) · [route calculation](routes.md) · [replay](flat.py) · candidate

A selection on a torus can force arbitrarily many of its eight-cycle comparisons. We can account for all those wins simultaneously, even in a component containing many such tori connected to one another and to an arbitrary remaining graph.

## Intrinsic rule

In a labelled simple subcubic graph take the union of all edges on simple eight-cycles, ignoring isolated vertices. Use any connected component of this union which as a graph is a [plain core](flat.md#which-graphs-and-how-many). Restore any direct leaf edges there. Allow two cases.

* **Plain.** No direct leaves. The $f$ midpoints are available.
* **Pendant.** Direct leaves exactly at one full set of $X$ in a lattice presentation. Include these leaves in the core. The $f/2$ other midpoints are available.

Call the core eligible when, at each available midpoint, either there is no additional edge, or that edge starts a path with its first **five** vertices outside the core of degree two. Require these vertices distinct, following the forced continuation without backtracking. There is no restriction after the fifth vertex. Count the midpoints using an additional edge as exits. In the pendant case the actual attached leaves specify the subset, and (13) counts the resulting graph once. Denote by $q$ the core size with any leaves, $v$ the number of available sites and $m$ the number of exits.

Each use of an exit requires at least six edges before reaching any core again via the exterior. Distinct midpoints in one core are at distance at least three there. Thus no cycle of length at most eight can enter a core and leave it. Indeed it needs both an exterior stretch of length at least six and an inside stretch of length at least three between distinct midpoints. At a midpoint there is just one possible exterior edge. This also proves that gluing with these conditions always reproduces the specified eight-cycle components. Additional eligible cores elsewhere need not be detected in a gluing.

In a core the [three base scores](routes.md) agree. Write $a$ for this common contribution and $g$ for the extra wins to restore.

| Type | $q$ | $v$ | $a$ | $g$ |
|---|---:|---:|---:|---:|
| Plain | $3f$ | $f$ | $0$ | $2(f-m)$ |
| Pendant | $7f/2$ | $f/2$ | $2f$ | $f-2m$ |

In fact the [core vote calculation](flat.md#scores-and-selectable-roots) changes only by losing the two unique wins opposite each exit. A path of length at most four cannot leave and return by the exterior. There is no leaf in reach along an exit and no new short cycle at the first five vertices. None of these can supply a nonleaf witness since every incident witness edge must belong to a cycle of length at most eight. The lost degree-two witness is now cubic with an outward edge. A remaining face still has at least six cubic vertices. The two opposite corners lost per exit are distinct across exits. In the pendant case these are exactly from the first row of the distance-three table.

For the whole graph put

```math
 \widehat b(G)=b_*(G)+\sum_{\text{eligible cores }T}g_T,\qquad
 F_n(z,t)=\sum_G z^{\widehat b(G)}(1+t)^{b(G)-\widehat b(G)} .
 \qquad (15)
```

**Claim.** For every fixed $K$, all coefficients of (15) through degree $K$ in $t$ are computable deterministically in polynomial bit time on $1^n$, even jointly with the three earlier base scores. In particular the whole distribution of $`\widehat b`$ is computable with zero error. Any number of cores and exits in a single host is allowed.

## Cutting out a subset of cores

Take a subset of the eligible cores. Remove them, keeping every exit as a **dummy** vertex on its own label, now of degree one with just its exterior edge. Mark precisely these dummies. In the resulting residual graph require every dummy to be a leaf followed by five ordinary degree-two vertices. This is a bounded walk test. In particular a six-edge path between dummies is legal. No residual vertices are duplicated, even if two of the prescribed paths use the same degree-two vertices.

In the residual graph score ordinary roots only, excluding dummy vertices as witnesses in every rule. These residual votes are exactly the original votes on the remaining vertices.

* A simple path of length at most four between remaining vertices cannot traverse a removed core. Even one edge in, a shortest connection of distinct midpoints inside, and one edge out require at least five steps. Dummy vertices cannot be internal to any such path.
* No remaining root has a witness in the removed part. A nonleaf witness there needs at least two arrivals, whose last split gives a cycle. Such a cycle must be a face of length eight, so that the root itself would be on that face. A pendant leaf in a removed core is also out of reach, since entering at $Y$ takes at least one step and reaching a leaf then takes at least four.
* Every genuine remaining candidate has the same neighbours, counting the neighbouring exit itself when present. The distance-three test for that exit is unchanged. Reaching it through a different midpoint from outside would take at least four, too long to give distance three. In particular a fourth-layer witness next to an exit would have to be on the forced degree-two stretch, impossible by the short-cycle condition. All genuine successful arms are unchanged with their degrees.

Thus the restricted base count is still available by the same [projection tests](routes.md#how-to-evaluate-the-first-two-rules). Test the dummy bit at any proposed endpoint and the ordinary bit at the scored root. The extra true-mark tests use fixed colours as in (8), with the same exclusions.

Write $`R_{s,m}(z,t)`$ for the residual sum $`z^{b_*}(1+t)^{b-b_*}`$ with these conventions on $s$ labels, with exactly $m$ dummies anywhere, subject to the dummy condition. There is **no** test for other cores. Use [(8)](routes.md#an-exact-residual-sum) with one extra two-valued colour, count dummies and extract their total. Assemble components retaining the dummy count, working modulo $`t^{K+1}`$. The dummy condition can also be tested by a counter for violations, retained through anchor removal. With the names used for the fixed moments, all counts and checks are still in fixed dimension. This prices $`R_{s,m}`$ even if its ordinary part has arbitrarily large width.

## Signed label identity

Count noninteracting **chosen core vertex sets**, with their actual edges to be attached later, by the following one-core weights on specified labels. Let $`U_{q,m}`$ sum, over rows of the table with the indicated $q$ and $m\le v$,

```math
 L_f^{\rm type}\binom vm z^a\left(z^g-(1+t)^g\right).
```

Use (13). In particular every choice of exits on a labelled graph is distinct. Form $`C_{Q,M}`$ for an unordered collection of chosen cores on $Q$ labels with $M$ exits in total, by

```math
 C_{0,0}=1,\qquad
 C_{Q,M}=\sum_{q,m}\binom{Q-1}{q-1}U_{q,m} C_{Q-q,M-m}\quad(Q>0),
```

with all other empty or out-of-range entries zero. This takes the core of the least label first. Then

```math
 F_n(z,t)=\sum_{Q,M}\binom nQ C_{Q,M}(z,t)
       \frac{R_{n-Q+M,M}(z,t)}{\binom{n-Q+M}M}.
 \qquad (16)
```

Here the residual graph has its ordinary labels on the complement of the $Q$ labels and its dummy labels **fixed** at the $M$ exit sites. By relabelling symmetry precisely the indicated divisor turns an arbitrary dummy set into this prescribed set. There is no second bijection factor. Equivalently discard the arbitrary dummy labels and assign them afresh, cancelling their permutations. Gluing at those labels restores each chosen core, with one new outside edge at each exit. The neighbours are ordinary, and the first five degree-two vertices cannot be core vertices. The short-cycle argument recovers each chosen core in the host. Conversely cutting is forced for a given host and subset, including any connections between the chosen cores through the remaining graph.

To see the signs fix a host. Let $`D=b-b_*-\sum_T g_T`$ with the sum over all eligible cores. The common outside factor is $`z^{b_*}(1+t)^D`$. An unchosen core supplies $`(1+t)^{g_T}`$ from the residual sum. A chosen core instead supplies $`z^{g_T}-(1+t)^{g_T}`$. The sum over subsets gives exactly $`\prod_T z^{g_T}`$. This proves (16) and explains why it is essential to allow all remaining graphs even if they contain further eligible cores.

The sizes $`Q,M,s`$ are bounded by $n$. All additional tables use a fixed number of integer parameters and polynomial degrees at most linear in $n$. Lattice enumeration and (13) have polynomial bit cost. For the extra sums even expanding all signed factors would give absolute mass at most $`n^{O(n)}`$ by labelled graph, subset and binomial bounds. The division for fixed dummy labels is exact coefficientwise. Together with the [route cost](routes.md#counting-the-presentations), this proves the claim. For joint totals add counters for each core's known base scores. The identity also works using a weaker base in place of $`b_*`$.

All eligible cores are defined componentwise. Recover the connected version of (15) by subtracting products with the component of label one smaller than the full order, as in (9), before substituting $t=z-1$. Thus we can again cap the number of remaining corrections **per component**. Even after all these torus repairs (11) continues to hold for this cap, since none of its contributing active pairs has an eligible core. The cubic pair would need either unused degree-two midpoints or degree-two stretches, and the pair with leaves has no eight-cycle.

## A balanced connected test

At any $f$ divisible by 16 in the plain family choose $`m=f/8`$ exits all of kind $X$. Pair them and run a separate path of length nine for each pair. The graph is connected. There are $`3f+4m`$ vertices and $`2f-2m`$ wins, all missed by the base. These numbers give exact balance. Every face still has its win opposite $Y$. Even periods divisible by four and at least twelve give arbitrarily large examples. This test needs no designation of $X$ in the calculation. The sum over **all** exit sets of size $m$ on one plain core joined by such paths on $n$ labels is

```math
 \binom n{3f}L_f^{\rm plain}\binom fm
 \frac{m!}{2^{m/2}(m/2)!}(4m)!
 \qquad(n=3f+4m).
```

Order pairs by their smaller label and orient from that label when assigning the path interiors. All these graphs balance whether or not every face retains a win. The core and the paths are recoverable from the graph. The same factor follows from (16) for the corresponding dummy paths, illustrating the label divisor.

[flat.py](flat.py) checks the first example of order 504 with 18 exits and 144 faces. It also joins a plain and a pendant core to a graph with competing witnesses, using paths of lengths six, eight and nine, some returning to the same core. Cutting either core or both preserves each ordinary root's four scores. Counting dummy leaves as real witnesses would change four, four and eight ordinary vote vectors respectively. This is a direct finite test of the cut, separate from the counting proof.
