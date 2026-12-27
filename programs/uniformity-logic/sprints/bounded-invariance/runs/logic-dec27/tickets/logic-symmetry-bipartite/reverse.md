# Testing the graph before varying its order

## Exact reverse translation

Given any allowed two-variable sentence $`\theta`$, work in full least fixed-point logic on a structure with a single binary input relation $E$ and an auxiliary order. Guard nonemptiness, irreflexivity, symmetry and exactly three neighbors at every point. The degree check can name three pairwise distinct neighbors and require every neighbor to be among them. There is no variable limit on this side.

For the bipartiteness guard take the positive binary least fixed point $P$ with body

```math
 E(x,y)\ \lor\space
 \exists a\,\exists b\,(P(x,a)\land E(a,b)\land E(b,y)).
```

Starting from empty, this gives the pairs linked by walks of odd length. One edge starts the induction and two more extend a walk, with every odd length obtained. Require no diagonal pair. Any two-coloring precludes an odd closed walk. Conversely take a root in each component and color each vertex by the parity of a walk to it from the root. Conflicting parities would give an odd closed walk by reversal and concatenation. Adjacent colors are different, proving bipartiteness. [Odd.lean](Odd.lean) checks the fixed point, leastness and the two-coloring equivalence. The auxiliary order plays no role in this test.

Replace $`F(u)`$ throughout $`\theta`$ by $`u=z`$ for a fresh variable $z$. The resulting $`T(z)`$ is independent of the order. Let $U$ and $W$ be the order subsequences satisfying and failing $T$, respectively. Define first, last and next within each subsequence by comparing positions and excluding earlier, later or intermediate members. As in [the rank comparison](https://github.com/amcnamara/research-complexity/blob/651ce79259ccf27811277e491d95b28a2e394075/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-balance/review.md#reverse-sizes-and-uniformity), take a second binary least fixed point $R$ with body

```math
 \bigl(\mathrm{First}_U(x)\land\mathrm{First}_W(y)\bigr)\lor
 \exists a\,\exists b\,
 \bigl(R(a,b)\land\mathrm{Next}_U(a,x)\land\mathrm{Next}_W(b,y)\bigr).
```

Each strict stage adds the next pair of equal ranks. Require a related pair consisting of the last element of each subsequence. This rejects an empty part and tests equal positive lengths independently of the order.

Conjoin all these conditions with $T$ applied to the first element of the entire order. On a qualifying balanced graph choose a success first or a failure first to obtain disagreement. On every other input the sentence is constantly false. This gives the equivalence **at each exact size** on the unchanged relation. The two orders witnessing disagreement may even differ by exchanging the first two points, one of each kind. Compilation is fixed before the unary bound, and copying the bound takes linear time.

The [forward construction](decoder.md) forces bipartiteness at exact half, but this reverse direction handles **arbitrary** $`\theta`$. Omitting the guard would change it.

## A sixteen-vertex test

Use a sentence asking whether the first vertex has a different vertex with the same neighbors. For a singleton $F$, let $`D_i`$ denote its distance layers. In a simple cubic graph this sentence can be written

```math
 \exists x\,\bigl(D_2(x)\land
 \forall y\,(E(x,y)\to D_1(y))\bigr).
```

The inclusion is equality by the degrees. Different vertices with equal neighborhoods share a neighbor and cannot be adjacent, so distance two is necessary. Both layer names use [only two variables](units.md#reading-distance-layers). Call these pairs twins.

Use an eight by eight bipartite adjacency table with the following row supports, numbering rows and columns separately from zero.

```math
 \begin{aligned}
 &012,\quad 012,\quad 013,\quad 234,\\[0pt]
 &345,\quad 467,\quad 567,\quad 567 .
 \end{aligned}
```

Each string denotes the three column indices of the neighbors. In each part exactly positions $`0,1,6,7`$ have twins. Thus there are eight successes. On the prism made from two eight-cycles with corresponding vertices joined there are none. Both graphs are bipartite and cubic. On unmarked graphs ordinary two-variable logic cannot separate them even with counting quantifiers. For a retained vertex there are always one equal, three adjacent and twelve distinct nonadjacent choices. Induction on formulas using these three assignment types gives agreement, as in the [cubic comparison](https://github.com/amcnamara/research-complexity/blob/6bccf8a91ff0ad0fd379e548d16a485af53ca1d9/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-regular/comparisons.md#an-instance-on-twelve-vertices).

For the guard control take a disjoint union of $`K_{3,3}`$ with a triangular prism. Exactly the six vertices of $`K_{3,3}`$ have twins. This simple cubic graph meets the half condition but an odd closed walk in the other component makes the guard fail for **all** orders.

## Minimality for this sentence

Each part of a nonempty cubic bipartite graph has the same size $`s\ge3`$. A twin class of three forces an entire $`K_{3,3}`$ component by the degree condition. Every other nonsingleton class has two vertices. The total number of successes is therefore even, excluding odd $s$ at balance. At $`s=4`$ the table is the complement of a perfect matching, with no twins.

It remains to rule out $`s=6`$. A $`K_{3,3}`$ component forces the remaining graph to be another such component, yielding twelve successes. Otherwise take two twin rows if there are any twins, transposing if necessary. Each of their three columns has one other incident row.

* If those other rows are all distinct, the four remaining rows have degrees $`2,2,2,3`$ toward the three remaining columns. Each such column omits one of the four, and the omitted rows are distinct. All these rows and columns are distinguished, giving only the initial two successes.
* If two columns share a third row and the last uses another, the degrees toward the remaining columns are $`1,2,3,3`$. The two rows of residual degree three are twins. The initial three columns have a twin pair, as do the remaining columns, since two of them omit the row of residual degree one. The original pair makes eight successes in all.
* If all three use the same third row there is a $`K_{3,3}`$ component, already handled.

Consequently sixteen is the smallest positive order for this sentence under the promise. [reverse.py](reverse.py) also enumerates the tables with smaller parts up to permuting rows, tests the odd-walk fixed point against two-coloring and checks the matching of ranks.
