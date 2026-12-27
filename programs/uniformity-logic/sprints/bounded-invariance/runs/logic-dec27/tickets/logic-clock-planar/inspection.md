# The prescribed planar inspector

CLOCK · [drawings](planarity.md) · candidate

Fix a class $`\mathcal G`$ of connected planar simple undirected graphs. Use maximum degree at most three throughout, with two variations below. For an ordinary two-variable sentence $`\theta`$ over equality, adjacency and a unary predicate $F$, let $`B_{\mathcal G}(\theta,n)`$ mean

```math
 n\gt0\quad\land\quad
 \exists G\in\mathcal G\;\left(
 |V(G)|=n\quad\land\quad
 2\,|\{v\in V(G):(G,F=\{v\})\models\theta\}|=n
 \right).
```

Presentations may number the vertices. The sentence sees no numbering, colours, order, embedding or rotation. There is **one graph for all starts**. Reject zero and odd sizes. An inspector receives the explicit sentence and $`1^n`$. Its deterministic time, including reading, setup, rewriting, calls and output, is polynomial in $n+2$ for each fixed sentence. No exponent is given.

For each of the following three classes the same equivalence holds.

1. All connected planar simple graphs of maximum degree at most three.
2. Those graphs with the further condition of bipartiteness.
3. Those graphs instead required to have degree exactly three at every vertex.

An inspector exists if and only if $`\mathrm E=\mathrm{NE}`$, deterministic versus nondeterministic time $`2^{O(b+1)}`$ on $b$ binary input bits. In each case even a polynomial unary algorithm for **one designated fixed sentence** implies the equality. These are existence implications. They settle neither side separately.

## Recognition of an arbitrary witness

Encode a description self-delimitingly with linear overhead and give the size in binary. On a positive even size guess the neighbor lists of one graph and check the vertex ranges, distinctness, symmetry, absence of loops, degree condition and reachability from one vertex. For the second class also check a guessed two-colouring. All of this costs polynomial time in $n+2$ on every branch.

Guess a circular order on each list. After sorting the lists this takes at most one extra bit per vertex. For each oriented edge use the permutation

```math
 (u,v)\longmapsto(v,\mathrm{next}_v(u)).
```

Count its orbits $f$ and require $n-m+f=2$ for $m$ undirected edges. A one-vertex graph would have one face by convention. Counting is over walks, including both traversals of a bridge. See [Esperet and Lévêque, Sections 3.1–3.2](https://arxiv.org/pdf/2102.04133#page=4).

For completeness, a plane drawing gives such a rotation by walking its faces and applying Euler's formula. For soundness take oriented vertex disks with the prescribed intervals and glue untwisted edge strips, matching the orientations. The boundary curves trace precisely the permutation cycles. The spanning tree thickens to one disk by successive leaf attachment. Each of the remaining $m-n+1$ strips splits one boundary curve into two or joins two curves into one. The required final count is $1+(m-n+1)$, so every addition splits. Draw the tree disk on the sphere. At each step the two ends lie on the same boundary and its complementary disk accommodates the strip, leaving two complementary disks in its place. Thus the graph embeds in the sphere and hence in the plane. This is a recognition certificate only. In particular, a guessed order is never a relation in $`\theta`$.

For each of the $n$ starts, put that vertex alone in $F$. Evaluate from the leaves of the syntax tree with at most $`(n+1)^2`$ assignments per subformula, scanning the possible values for a quantified variable. Add the Boolean answers and compare twice the resulting count with $n$. A sequential implementation, even with full table scans, takes a fixed polynomial in $`n+|\theta|+2`$ over all descriptions. The joint binary language is therefore in $`\mathrm{NE}`$. If $`\mathrm E=\mathrm{NE}`$, one deterministic algorithm, including unary conversion, takes time $`2^{O(|\theta|+1)}(n+2)^{O(1)}`$. This supplies the required inspector.

## Realization of every accepting time

Let $M$ be a blank nondeterministic machine with finitely many tapes, heads initially at zero and simultaneous unit moves or stays. Use exactly the [connected history convention](../logic-clock-connected/squares.md#machine-and-exact-cost). A legal accepting stop at time $t$ spends no extra transition. This includes an allowed initial stop. Write $`A_M`$ for the set of such transition counts.

Use the [free-tip decoder](../logic-clock-connected/ports.md) and [connected square proof](../logic-clock-connected/squares.md) at `f7531c6fe49f247d65cfa2838e578a4c18265f39` for the first two classes. For the third use the [cubic decoder and square proof](../logic-clock-cubic/spectrum.md) at `3de535068cbeadb1d0d4fb7a66a988201ad43e3f`. With $q$ the alphabet size for the particular compiler, produce $`\theta_M`$ and the cost $K$ before any size is supplied.

| External degree condition | Cost per site $K$ | Successful positions in a valid site |
|---|---|---|
| At most three, also with bipartiteness | $2(3+8(q+11))$ | All $K/2$ tail positions |
| Exactly three | $64(q+9)+128$ | All $K/2$ positions after the two reserved tail diamonds, excluding the cap |

Here are the precise dependencies of the transfer.

* In each decoder, votes come from checked cells, disjoint unless identical. On a graph in the degree class, with $a$ distinct checked cells and $b$ votes, $`2b\le Ka\le n`$. Thus equality covers all vertices, tests the local rule at every cell and exhausts the permitted joins. The tests use finite unary designations from $F$, including exact neighborhoods and the reverse end of each join. The cubic argument invokes degree exactly three. The first two classes use their own decoder throughout.
* The only intercell edges are the defined moves, with the [parity change of directions](../logic-clock-cubic/blocks.md#from-total-permutations-to-partial-moves) for cubic cells. The connected component of the graph projects onto one connected partial grid. To recall the pinned argument, sign transitions give one zero per finite path and none on a cycle. With no zero all lines would be cycles. Summed carry equations along each horizontal cycle multiply its positive digit sum by two or divide by three on moving vertically. Commutation would force a positive return with $`2^i=3^j`$ and $`i+j\gt0`$. Hence there is a zero. Its two paths have backward endpoints and the commuting steps with stays give a corner. From there horizontal and vertical path coordinates are injective by resetting one coordinate at a time. Closure under all steps and connectivity make the rectangle exhaustive. Counting zeros by rows and columns makes it a square.
* The initial row has blank symbols and one head per tape at zero. One common indexed instruction per nonlast row checks reads, updates and exact head arrivals. Missing steps never supply head bits. A legal accepting stop is required in the last row. Thus side $s$ gives exactly $s-1$ transitions. This soundness uses no assumption about how a graph was drawn.
* Conversely a run of $t$ transitions fits side $t+1$ including the last head moves. The [finite slope construction](../logic-clock-connected/squares.md#realizing-every-side) supplies row fields and the sign of column minus row supplies signs. The [integer drawing](planarity.md#an-integer-drawing-for-the-free-tips) and [cubic drawing](planarity.md#a-simultaneous-drawing-for-the-cubic-joins) realize the same respective encodings without any new vertices or relations. Every designated position votes. At $t=0$ use the lone cell, with both first and last row tests.

It follows that the entire spectrum is

```math
 \{n:B_{\mathcal G}(\theta_M,n)\}
     = \{ K(t+1)^2:t\in A_M\}.
```

Indeed, subject to the decoder hypotheses every connected balanced graph for these compiled sentences in the respective original degree classes already admits the relevant drawing. Graphs need only be quantified abstractly. There is no time or input allowance for a supplied drawing. The map starts at $K$, has increment $K(2t+3)$ and can be written in unary in $`O_M((t+1)^2)`$ time by sweeping and rewinding one row of $t+1$ marks for each mark of another and writing $K$ symbols per pair. Expanding the sentence, including all finite local tables, costs a computable amount depending only on $M$.

## One fixed sentence for the hard implication

Use the [earlier fixed test](../logic-clock-connected/inspection.md#the-prescribed-question). On a binary string $y$ of length $b$ test a self-delimiting triple $`(P,x,1^a)`$ for acceptance of $x$ by the explicitly listed nondeterministic machine $P$ through $`2^a`$ transitions. Reject malformed codes. Use a linear-overhead encoding. Scanning the description and the used portion of each tape to check an instruction, update and count steps gives an effective polynomial in $`b+2^a+2`$ on every branch. Each $`\mathrm{NE}`$ language has a fixed witnessing $P$ and a constant integer $C$ for which $`a=C(|x|+1)`$ suffices. Thus the test is $`\mathrm{NE}`$-complete under polynomial-time reductions of linear output length.

For $`j\ge1`$ convert $`1^j`$ to the binary numeral $1y$ of $j$ and perform that test on $y$. This has an effective polynomial bound in $j+2$. Choose a fixed positive integer $D$ so that $`(j+2)^D`$ strictly exceeds that bound on all branches including initialization and small inputs. Apply the [counted timer](../logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) at `1c40eff9c4cafd828760b547b0fee358d5b69715`.

On blank tapes write a left delimiter, guess a positive number of marks simultaneously on the data and $D$ timer tapes, write the right delimiter moving left, return across the marks and stay at the left delimiter for one step. This costs $2j+3$ transitions. During the test signal the first timer every step. Starting on one delimiter each timer takes $j+1$ signals to reach the other, then one more to stay, reverse and signal the next timer in that very transition. A finite product of controls suffices. Store the outcome and accept only at the first final signal on success. Infinite guessing and failed tests cannot accept. The exact accepting times of this one machine are therefore

```math
 T(j)=2j+3+(j+2)^D
 \quad\text{for exactly the successful indices }j .
```

Both $T$ and the graph size map are strictly increasing. With the fixed sentence $`\theta_*`$ for this machine, each $y$ including the empty string satisfies

```math
 y\text{ passes}\quad\Longleftrightarrow\quad
 B_{\mathcal G}\bigl(\theta_*, K(T(j)+1)^2\bigr),
 \qquad j=(1y)_2 .
```

The size has $O(b+1)$ bits and is computable in polynomial time in binary. Writing the whole unary size costs $`2^{O(b+1)}`$, as does any polynomial in that size for this fixed sentence. A unary polynomial algorithm for it therefore gives $`\mathrm{NE}\subseteq\mathrm E`$ by the triple reduction, and the opposite containment is immediate. No time bound of a putative inspector is used to construct the timer, choose the exponent or translate an input. The one fixed binary spectrum is complete with linear output length. A through-bound answer would lose the exact-index implication.
