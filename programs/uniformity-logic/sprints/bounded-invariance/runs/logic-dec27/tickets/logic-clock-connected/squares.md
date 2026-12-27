# Exactly one square in each connected component

CLOCK · [partial moves](ports.md) · candidate

Let $`A_M`$ be the exact accepting transition counts of a finite nondeterministic blank machine. One can effectively produce a two-variable first-point sentence $`\theta_M`$ and a positive integer $c$ such that the positive sizes attaining exact half on one **connected** simple undirected graph of maximum degree at most three are precisely

```math
 \{2c(t+1)^2:t\in A_M\}. \qquad (1)
```

The only visible predicates are adjacency, equality and the first-point singleton. No isolate, order or extra colour is available. The degree and connectedness tests are external conditions on the graph. In fact every connected balanced witness for this sentence is planar and bipartite.

## Geometry with real endpoints

Use [the partial-move translation](ports.md). The cells have horizontal and vertical partial injections with their inverses. Forbid self-steps. Write $R,L,U,D$ for right, left, forward in time and back in time. A first column lacks $L$ and a last column lacks $R$. Similarly a first row lacks $D$ and a last row lacks $U$. Use the actual missing joins for these tests. Do not permit a seam that resets a comparison while continuing to a different square.

Along every defined horizontal edge require the two vertical availability bits to agree, and conversely. For each perpendicular pair with both steps available require both orders of taking the steps to reach the same cell. These are finite conditions on walks of length at most two. For the proof only, make missing steps stay at the current cell. Then all four perpendicular pairs commute everywhere, including when one or both steps are absent. A stay means exactly absence because physical self-steps were forbidden. The inverse equations apply to every nonstay step.

A finite partial injection decomposes into directed paths, including singletons, and cycles. Each point has at most one predecessor and successor. A walk first repeating a vertex cannot have a nonempty path entering a cycle, by predecessor uniqueness.

## Forcing a corner

Use the sign and row fields from [the finite square rule](../logic-symmetry-degree/squares.md) at `65c92b2356fd6c203e4bb7815879cd642ee42c06`. Here the comparisons are imposed on every **defined** step.

* Each point carries a sign. Along horizontal edges require successive signs $`(-,-),(-,0),(0,+),(+,+)`$. Forbid positive at a first column and negative at a last column. Vertically reverse the signs and impose the corresponding tests. Each path has exactly one zero. This holds also for a one-point path. Cycles have none.
* Give a point a digit $`d\in\{1,\ldots,6\}`$, a multiplier pair $`(p,q)\in\{(2,1),(1,3)\}`$ and left and right carries $`a,b\in\{-1,0,1,2\}`$. Along horizontal edges keep the pair fixed and identify the right carry with the next left carry. Along an available $U$ step require
```math
 p(x)d(x)-q(x)d(Ux)=b(x)-a(x).
```

If there were no zero in a nonempty component, every line of either type would be a cycle. The two successors would be commuting permutations. Then $U$ maps a horizontal cycle to a whole horizontal cycle. Summing gives twice the former sum of digits or one third of it on the image cycle. Return to the same horizontal cycle after a positive number of steps, allowing a shift. The initial positive sum would force $`2^i=3^j`$ with $`i+j\gt0`$, impossible. See [the checked row identity](../logic-symmetry-degree/ClosedRows.lean). This argument rules out a whole unmarked component even if other components exist.

Choose a zero $e$. Its horizontal and vertical lines must both be paths, so there are $a,b$ for which $`L^a e`$ is fixed by $L$ and $`D^b e`$ is fixed by $D$. By commutation $`z=L^a D^b e`$ is fixed by both. Thus a genuine first corner exists. This also excludes a strip wrapped in only one direction.

## Why a connected system cannot contain two squares

Starting at $z$ let the numbers of actual steps to the two far endpoints be $w,u$. Use coordinates

```math
 P(i,j)=R^i U^j z,\qquad 0\le i\le w,\quad 0\le j\le u .
```

The endpoints exist because both lines start with a missing predecessor. These positions are distinct. Applying $`D^u`$ returns $`R^i z`$, by commuting past $R$ and staying once the first row is reached. Applying $`L^w`$ similarly returns $`U^j z`$. The two path positions determine their indices.

The image is closed under every actual edge and its inverse. For a horizontal step write $P(i,j)$ as $`U^j R^i z`$ and commute the horizontal step inside, where it either changes the index by one or stays at the endpoint. Use the other expression for a vertical step. Connectedness and nonemptiness therefore make the coordinates exhaustive. The edge relation is exactly that of the rectangle with no further identifications or joins. Each row and each column has exactly one zero, so $w=u$. The total number of cells is $`(w+1)^2`$.

[Grid.lean](Grid.lean) checks termination from a missing predecessor, the corner calculation, coordinate distinctness and coverage, and the square cardinality under the indicated sign hypotheses. In particular connectedness enters as closure under the four individual steps. A path through the graph projects to such steps by the component correspondence.

## Realizing every side

Use the actual horizontal and vertical paths of a square, omitting all moves across the boundary. The sign of column minus row works. For the multiplier fields use the [finite floor construction](../logic-clock-squares/squares.md#why-a-corner-exists-before-balance-is-used) at `96da699cad6b69a26b11155aaf0a87ba2b5b401c`. For clarity, start at slope $`\alpha=1`$. Double it when at most three, otherwise divide by three. The next slope $`\beta=p\alpha/q`$ stays in the interval $[1,6]$. At column $i$ use

```math
 d_i=\lfloor(i+1)\alpha\rfloor-\lfloor i\alpha\rfloor,\qquad
 c_i=p\lfloor i\alpha\rfloor-q\lfloor i\beta\rfloor,\qquad
 (a_i,b_i)=(c_i,c_{i+1}).
```

The digits are in range, $`-p\lt c_i\lt q`$, and differences give the vertical equation. The last row can choose an unused next slope. All choices in the rule itself are from fixed finite sets.

This use of endpoints and a condition excluding closed grids is related to [Kopczyński, Theorem 3.2](https://arxiv.org/pdf/1912.09797#page=4), which already gives a connected grid with named directions and extra unary fields. The tests here use a square, the explicit finite rules above and the first-point encoding into a single adjacency relation.

## Machine and exact cost

Use the [transition conventions and payload](../logic-clock-squares/squares.md#transition-counts-including-zero) at the same pinned CLOCK revision. A finite table controls finitely many initially blank tapes. Each head starts at zero. A simultaneous read, choice of indexed joint instruction, write, unit moves or stays and state update costs one tick. A left exit on a one-sided tape is illegal. A legal accepting stop is recorded at the current time, including zero, without spending a further tick. A forced halt has no continuation. At a state permitting both a stop and genuine instructions, each is a distinct allowed choice. Infinite histories and nonaccepting stops add no times.

Put the initial configuration in the first row. Each cell records the symbols and head bits at that column and the common row tag, constant along horizontal edges. Use one indexed instruction for the entire nonlast row, including all reads and moves. Check reads at the heads, writes or unchanged symbols in every column, new state, legal boundary moves, and exact arrivals of the next head bits from the two neighbors or the same position. Never take a bit from past a missing edge. Initialize blank symbols and a unique head per tape at the first column. Require a legal stop exactly in the last row. On a singleton both initial and last conditions apply. Two-sided tapes can use paired tracks for positive and negative positions in the column of their absolute value, a single origin symbol and a head-side field checked at the head. Changing sides requires passing through zero.

Induction gives a genuine $w$-tick computation. Conversely by time $t$ no head can have gone farther than $t$ from zero, including the final move. The $t+1$ rows of the computation fit exactly on side $t+1$. The graph for this square is connected. The product alphabet and the complete formula are computable before the query, with any unused letters forbidden. For alphabet size $Q$ choose $`k\ge Q+10`$ and $`c=3+8(k+1)`$. This proves (1), including rejection of every other size. Without external connectedness the very same sentence gives precisely the nonempty finite sums of these sizes.

The description construction and writing are charged as a finite cost depending on $M$. On every unary input $t$ the map $`F_M(t)=2c(t+1)^2`$ starts at $2c$ and increases by $2c(2t+3)$. Two tapes of $t+1$ marks, sweeping one and returning for each mark of the other, output $2c$ symbols per pair in $`O_M((t+1)^2)`$ time. The full unary output is charged. No clock for an unknown inspector is used.

For planarity place a small disk at every grid point. The ports going right and up are consecutive on its boundary, as are those coming from left and below. Draw the tree of hubs with these two pairs separated, inserting all free arms, side leaves and the tail in small unused sectors. Route the joined arms in the grid corridors. For bipartiteness give the roots alternating colours by grid parity, their other two hubs the opposite colour, and alternate along every chain. The chains between hubs have odd length $2k+1$ and their endpoints have opposite colours.
