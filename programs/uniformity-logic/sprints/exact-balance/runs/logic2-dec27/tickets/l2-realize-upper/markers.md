# An even count readable in the given radius

The [existence proof](square.md) leaves a question about attaining a **specified** integer histogram. Here is a restriction on every possible realization of certain supports. It works inside the digit fields already present in the [square rule](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md#no-unmarked-finite-orbit). All coordinate notation in this proof refers to the structure of an actual balanced graph. The extra tests will be enforced solely by absence of types, without changing the sentence.

## Writing marks in a legal square

Take any accepting history on a sufficiently large side $s$. Keep its entire machine part, the usual sign of column minus row and both cut flags. Index columns by $i$ and rows by $y$, starting at zero. Use the [standard slopes](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#why-a-corner-exists-before-balance-is-used) with $`\alpha_0=1`$, doubling for $`\alpha_y\le3`$ and dividing by three otherwise. Write $`\alpha_{y+1}=p_y\alpha_y/q_y`$ with the prescribed multiplier pair. Include an unused successor to the final row. Start with
```math
\begin{aligned}
 F_{y,i}&=\lfloor i\alpha_y\rfloor\quad(0\le i\le s),&
 D_{y,i}&=F_{y,i+1}-F_{y,i},\\[0pt]
 C_{y,i}&=p_yF_{y,i}-q_yF_{y+1,i},&
 (A_{y,i},B_{y,i})&=(C_{y,i},C_{y,i+1}).
\end{aligned}
```
The equations on every uncut edge are identities of differences, even after changes to $F$. We only need to stay in the allowed digit and carry ranges.

Call a cell a **marker** if its pair is $`(1,3)`$ and $`A=-1`$. Initially none occurs. The carry at a division is the floor of three times the fractional part of $`i\alpha_{y+1}`$, hence in $`\{0,1,2\}`$. At a doubling it is zero or minus one.

A usable row $y$ is a division with $`\beta=\alpha_{y+1}\in[9/8,4/3]`$. In every eight consecutive columns there is an $i$ with $`D_{y+1,i}=2`$, since these digits are ones and twos summing to at least nine. There the fractional part of $`i\beta`$ is at least $`2-\beta\ge2/3`$. Consequently $`C_{y,i}=2`$ and $`C_{y+1,i}=-1`$, since the next row doubles. For such an interior $i$ increase just $`F_{y+1,i}`$ by one.

* The two carries become $-1$ and $1$, respectively.
* Digit $`D_{y+1,i}`$ goes from two to one and its predecessor increases from at most two to at most three.
* Exactly one marker appears, at $`(i,y)`$. Only columns $`i-1,i`$ in rows $`y,y+1`$ can change letters.

We can make any such choices simultaneously at nonadjacent columns of one usable row, and on all usable rows in the interior. No two divisions are consecutive.

## Spacing of usable rows

Continue the slopes indefinitely for this estimate. Division outputs lie in $`(1,2]`$. Each succeeding division comes after one or two doublings. Thus their base-two logarithms advance modulo one by $`\lambda=\log_2(4/3)`$. In every five consecutive division outputs at least one lies in the usable interval. Indeed $`2/5\lt\lambda\lt1/2`$ by taking powers, so the ordered offsets on the unit circle are
```math
 0,\quad 3\lambda-1,\quad \lambda,\quad 4\lambda-1,\quad 2\lambda .
```
The largest gap is $`3\lambda-1=\log_2(32/27)`$, exactly the logarithmic length of the closed interval. Over five successive division-to-division steps with $d$ doublings, the ratio of the outputs is $`2^d/3^5\lt2`$. Hence $`d\le8`$, so those steps take at most thirteen rows. It follows that consecutive usable rows are at distance at most thirteen. All later selections take place far from the first and last row of the square.

## Paths and their vertical links

These definitions on any balanced graph only inspect local letters and the two directions and their inverses. East means $h$, forward in height means $v$.

* An **anchor** is a marker with no other marker in the preceding sixteen horizontal positions. Its bit is one if there is a marker in the next sixteen horizontal positions, zero otherwise.
* The east link of an anchor goes to an anchor between 26 and 40 steps east, inclusive, if any. Define west links similarly. First means no west link, last means no east link.
* Search the next 26 rows for an anchor within horizontal displacement seven of the source. A vertical successor is an anchor in the first such row, if any. Similarly search backwards for a predecessor. A successor gap is long if its height is at least fourteen.

Use the following tests at each anchor.

1. No $X$ within fifty horizontal steps in either direction, and no $Y$ within thirty vertical steps in either direction, including distance zero. All defined links must be unique (for a vertical search, unique in the nearest qualifying row), with reciprocal reverse links.
2. On an east link require agreement on the presence of vertical successors, and if present, equal successor heights and an east link between the two targets in the same order. On a vertical link require first and last status to be preserved.
3. First anchors without a predecessor or without a successor have bit zero. On a vertical link between first anchors toggle the bit for a long gap and preserve it otherwise. On every other vertical link preserve the bit.

Horizontal links form disjoint finite paths because they avoid the cut and strictly advance. A path with any successors maps onto a whole path, in order. Indeed the first maps to a first, consecutive positions map to consecutive positions and the last maps to a last. Reciprocal links give at most one predecessor path. Successors strictly advance in height without wrapping. Thus the paths form finite stacks, each with a common sequence of gaps along its columns. Every stack has an even number of long gaps by the bits on first anchors. Each nonfirst position has constant bit down the stack. Consequently the statistic
```math
 S=\#\{\text{nonfirst anchors with bit one and a long successor gap}\}
```
is **even** whenever these tests hold. This reasoning permits arbitrary numbers of stacks, singletons, and markers that play no role.

## Seeing the tests

All checks are made at the source anchor. They need letters at grid walk length at most 89 from there. Anchor recognition or reading a bit costs sixteen. A horizontal link costs a displacement of at most forty, a vertical link at most $`26+7`$. Checking the target of an east link for successors or the target of a vertical link for its east and west neighbours uses at most
```math
 40+26+7+16=89 .
```
To check adjacency of the two successors compare these two searches. The reverse tests use at most $`2\cdot40+16`$ by a crude path count, but for the horizontal return all candidate displacements from the original source are between $-14$ and $14$. Alternatively reciprocity of the horizontal links follows already from uniqueness at all sources and the symmetric distance ranges. A vertical return search uses at most $`2(26+7)+16`$. Checking a target's bit does not require repeating its own tests there.

In the [port geometry](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md#intended-graph) write $P$ for arm length and $`L=2P+1`$ for the distance along one hub connection. Then $`c=4L+7`$. In an actual balanced graph a root hub is recognizable among degree-three vertices without leaf neighbours by its two codes $2$ and $`9+j`$ and tail. The codes also recover the letter $j$, the other hub roles and each oriented port. The terminal layers needed at a hub lie within $P$ steps. Each grid move from root to root takes $`3L`$ steps. Even allowing $`2L`$ extra for recognizing arms and seeing the leaves and their neighbours, all required information fits, since $`W\ge2`$ for the commuting walks and
```math
 89\cdot3L+2L\lt280L\lt70c\le R=10c(W+5).
```
Thus in balanced graphs the failing centres and the centres counted by $S$ are each unions of **unlabelled** induced types at the specified radius. Only cell roots are used. One may define the tests arbitrarily on types that never occur in such graphs. Write $`S(h)`$ for the resulting sum of histogram coordinates.

## Realizing the tests with spare choices

In an interior interval of columns take bases $x$ spaced exactly 33 apart. In any selected usable row introduce a marker at the first available column of each $`[x,x+7]`$, where available means having digit two in the original next row as above. To write bit one introduce another marker in the first available column of $`[x+9,x+16]`$. Make no other changes. The separation within a pair is from two to sixteen. Even the last possible auxiliary marker is at least seventeen before the next base. Thus exactly the first markers are anchors, the bits read correctly, and the horizontal links follow the bases in order. Anchor displacements on one row are from 26 to 40 between consecutive bases and at least 59 for nonconsecutive bases.

Use the same bases on every selected row. The displacement across rows for a given base is at most seven, and for different bases at least 26. Hence selected rows with successive gaps at most 26 form a stack if separated from the others by more than 26. Stay far from both cuts. Any pattern with an even number of long gaps per stack works by propagating the first bits from zero and choosing one arbitrary bit at every other base per stack. These choices only change the digit and carry fields. They work even with every machine symbol, head, instruction and state fixed.
