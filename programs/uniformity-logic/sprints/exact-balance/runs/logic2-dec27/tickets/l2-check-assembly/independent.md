# Testing assembly before opening the proof

For the independent check of `logic2-dec27/l2-check-assembly` I used the graph **with the proposed edge removed** to measure distances. This separates two issues. A proposed join must preserve each induced ball, and enough such joins must be simultaneously possible. I developed this argument from the statement before opening the linked proof. The [Lean lemmas](Bridge.lean) check the distance arguments and [finite tests](overlap.py) look for identification and boundary errors.

## A forbidden return path

For finite simple graphs of maximum degree three, write $`B_r(G,x)`$ for the induced uncoloured ball with root $x$, recording no degrees outside. Let $`H=H_R(G)`$ retain all vertices and exactly the edges on cycles of length at most $`2R+1`$. I call any edge outside $H$ free. For any free edge $ab$, put $`E=G-ab`$. Then

```math
d_E(a,b)>2R.
```

Indeed a return walk of length at most $2R$ shortens to a simple path making a forbidden cycle, and the converse follows by cutting the cycle. Infinite distance is allowed.

**Test at the endpoint.** Close a path of length $2R$ by one edge. At the middle root the vertex set of the ball stays unchanged, but the closing edge is visible at its boundary. Closing a path of length $`2R+1`$ leaves the ball at the root $R$ steps from one end unchanged, including edges. A test using only distances to included vertices could miss the first change.

**One insertion.** Suppose $`r\le R`$, $`d_E(z,a)=l\lt r`$. Distances and vertices in this paragraph refer to the same labelled graph. As a disjoint union of vertex sets,

```math
V(B_r(G,z))=V(B_r(E,z))\sqcup V(B_{r-l-1}(E,b)).
```

A shortest path of length at most $r$ using $ab$ must first meet $a$. Reaching $b$ in $E$ within radius $r$ would contradict the return bound by way of $z$. After the crossing at most $`r-l-1`$ steps remain. Conversely the path to $a$, the edge $ab$ and each permitted suffix work. An identification between the parts, or an old edge between them, gives an old return walk of length at most

```math
l+r+1+(r-l-1)=2r.
```

Thus $ab$ is the sole cross edge. If neither endpoint is closer than $r$ in $E$, no shortest path of length at most $r$ needs the insertion and the endpoints cannot both lie in the ball. This proves the induced-ball rule in all cases.

[Bridge.lean](Bridge.lean) uses arbitrary symmetric adjacency and bounded walks. `splitWalk` handles repeated traversals of the new pair. `partition` and `separated` give the formula above and disjointness including absence of an old cross edge. As a separate check, `bridge` proves that the old edges inside the enlarged ball cannot connect $a$ to $b$. Being within distance $r$ of $z$ in $E$ is constant across every such old edge. One endpoint must have this property when the inserted edge is visible, and both cannot have it.

## Testing many cuts at once

Delete any set $P$ of free edges. Retain $`A=G-P`$, with a distinguishable stub at each endpoint of every deleted edge. For $`e=uv\in P`$ use the following two finite types at the stub of $u$.

```math
S(u,e)=B_{R-1}(G-e,u),\qquad S(v,e)=B_{R-1}(G-e,v).
```

The first is the stub's own side. The second is the requested side. Mates must have reversed ordered pairs, including when the pair is symmetric. The shapes are stored up to rooted isomorphism. Neither the eventual neighbour's name nor the identities in the side graphs are stored.

To predict the $t$-ball of $x$ from this data for $`0\le t\le R`$, begin with $`B_t(A,x)`$. At each $u$ of distance $`s\lt t`$ in this ball attach one fresh copy of each requested side there, truncated at depth $`t-s-1`$, by one edge to its root. To predict an own side at $x$, omit that named stub and use $`t=R-1`$. Truncating these predictions to a smaller radius gives the corresponding smaller predictions.

**Why the copies do not overlap.** Work in $G$, or in $`G-f`$ if omitting a stub of $x$ on edge $f$. Every visible edge of $P$ is a bridge in this ball by the one-edge check, since deleting edges cannot shorten return walks. Removing these bridges gives $`B_t(A,x)`$ as the root component. Indeed every shortest path to a vertex still in that component stays there, since exiting and returning would repeat a bridge. In particular its distance from $x$ agrees with distance in $A$.

The first bridges out of that component are precisely the nonomitted stubs at distance $`s\lt t`$. For one such exit $`e=uv`$, the branch across it consists of the vertices reached from $v$ within the remaining radius in $`G-e`$. In the omitted-stub case no such walk can reach $x$, since then the $A$-path from $x$ to $u$ would give a return of length at most $`t-1`$ avoiding $e$. Thus the omission cannot affect this branch, even by erasing an induced edge. All these walks stay beyond the same bridge. There is no cross edge or collision between distinct first branches. This proves the prediction rule directly with the true side types, including in the presence of cycles in $A$.

**Why declarations suffice.** Check each declared own side against its prediction with its stub omitted, and use the prediction without omission to label each root. Suppose we complete by matching reverse pairs, with no added edge on a short cycle. Induct on depth, simultaneously for every omitted stub and every full root. At depth zero all shapes consist of one vertex. The preceding decomposition of an actual ball uses only actual sides at strictly smaller depths. By induction these equal the declared truncations, since each own declaration passed its local check and its mate requests exactly that declaration. This proves all labels on one graph. It does not require any width bound on the completed graph.

## Can the required pairs actually be matched?

**A small obstruction.** At $R=1$ consider the diamond, a complete graph on four vertices missing an edge. Give its two degree-two tips one stub each, requesting and offering the sole depth-zero type. The projected histogram requires two degree-three vertices with one edge among their neighbours and two with two edges. The counts of stubs agree, but pairing the tips makes a complete graph. In fact every four-vertex cubic simple graph is complete, excluding the proposed histogram. With two or more diamonds, joining the second tip of each to the first tip of the next cyclically works. All new cycles have length at least six. The retained graph has width two by the two triangle bags per diamond. The table scoring just the first type when the capped count of the second reaches four gives exactly half in each successful example.

**Sufficient supply.** Here is one independent choice of cutoff, with no claim of sharpness. A ball of radius $`d=2R`$ has at most $`B=3\cdot2^d-2`$ vertices. Group stubs by reversal orbits of the ordered type pair. Require the two multiplicities to agree or, in a symmetric orbit, the single multiplicity to be even. Measure supply in pairs. For necessity, classify every free edge of a witness by its true sides, then keep the orbits with at most $9B$ pairs in $A$ and make only the others stubs. Side types of the remaining stubs still use the original graph minus one edge. For sufficiency it is enough to allow at most $`9BC`$ named exceptional edges in addition to $H$, where $C$ is the finite number of reversal orbits. The retained part must have no short cycle using those exceptional edges. Require each nonempty stub orbit to have more than $9B$ pairs. No classification of exceptional edges by true sides is needed for sufficiency.

Process each larger orbit, always testing distances in the entire current partial graph. If there is a compatible unmatched pair at distance greater than $d$, add it. Otherwise pick two compatible stubs at hosts $x,y$, possibly the same host. Every available opposite stub is within distance $d$ of $x$. This also bounds all available stubs in the symmetric case, since the selected stub itself is at $x$. At most $3B$ pairs remain. More than $6B$ edges in this orbit are already placed. At most $6B$ meet the union of the two $d$-balls at $x$ and $y$, by maximum degree. Choose a previously placed edge $ab$ outside both balls, orienting its stubs so $xb$ and $ay$ are compatible.

Remove $ab$, obtaining residual adjacency $E$. Its endpoints are still farther than $d$ apart because the edge was placed on no short cycle and this invariant holds throughout. Removing it cannot shorten any other distance. Insert $xb$ and then $ay$. Any walk of length at most $d$ from $a$ to $y$ would either already be in $E$ or would reach $x$ or $b$ in $E$ before first using the new edge. All three possibilities are excluded. This is `switched` in Lean. It handles $x=y$ as well. Each insertion therefore avoids loops, parallel edges and any new short cycle, including one involving both inserted edges. The total number of placed pairs increases by one. The ends of a three-edge path can each be joined safely in isolation to a new vertex at $R=2$, but doing both creates a five-cycle. This is why the reserve distance matters.

The procedure only uses the degree bound and the absence of short cycles through previously added edges. Every edge retained in $H$ has a cycle witness inside $H$ itself. No other edge can enter that short-cycle subgraph. A fixed order of choices and direct scans using bounded-radius searches give deterministic polynomial time.

## Making the count test effective

Use a width-$`k`$ decomposition of $H$ alone. Endpoint markers name the two ends of each exceptional edge by unary labels, with a finite case choice for the number of these edges. Different markers can occur at the same vertex. Require each marker exactly once and exclude loops, duplicate pairs and edges already present. This defines adjacency in $A$ from adjacency in $H$ and finitely many unary labels. It requires no extra bag containing both endpoints.

Require every edge of $H$ to have a short cycle in $H$ and no exceptional edge to have one in $A$. Also require simplicity and the degree budget in $A$ including all pending stubs. Give vertices a finite label with their incident ordered stub pairs and predicted root type. All checks from the previous sections other than multiplicities use bounded neighbourhoods in $A$ with finitely many labels, or bounded lists of markers. They are first-order for fixed parameters. For example, require a proposed ball to contain the root, its prescribed edges and nonedges, and every neighbour of each vertex at distance strictly less than the radius. No degree outside the boundary is read in the uncoloured output. Internal labels track the extra data needed before taking that output.

For clarity, the finite decomposition trees can use $`k+1`$ slots per bag. Adjacent occupations of the same slot represent the same vertex. Use empty leaves and root, single-slot changes and joins with identical bags. Carry colours consistently along occurrences and record graph edges in bags containing both ends. A vertex corresponds to one connected component of occupied occurrences of one slot. Existence of such a component linking two occurrences is expressible in monadic second-order logic on the tree by closure under adjacency. Its unique occurrence nearest the root represents the vertex. Conversely any width-$`k`$ decomposition admits this form by keeping slots on overlaps, forgetting before reusing a slot, and duplicating bags at joins. This gives an effective tree interpretation of precisely the required bounded-width structures. The conditions on the interpreted graph are therefore regular tree constraints by the finite-tree MSO theorem. More explicitly, annotate nodes by a membership bit for each set variable and a singleton bit for each individual variable. Tree adjacency, equality, labels, membership and the singleton conditions have direct bottom-up tests. Boolean operations use product and determinization, and existential quantifiers erase the relevant bits by projection. This yields a finite automaton effectively.

At the unique top occurrence of a vertex emit one letter specifying its full finite label. Tree automaton transitions become grammar productions with these emissions and ordered child states. A new start variable chooses an accepting root state. The effective Parikh image gives all label vectors. Totals of stubs and histograms are fixed linear maps of those vectors. Balance between opposite counts, evenness in a symmetric class, and the zero-or-large alternative are Presburger tests. Intersecting and projecting gives effective semilinearity. The empty graph gives the zero vector, handled separately if needed.

**Reconstruction check.** For a fixed grammar with $s$ terminal labels, use the $`(n+1)^s`$ possible count vectors bounded coordinatewise by $n$. Keep only total at most $n$. The time can be a polynomial with a very large fixed exponent. To bound output tree size, choose a shortest derivation for a given vector. A subtree with no emissions can be replaced by a fixed shortest such subtree for its state. Suppress those subtrees temporarily. At most $n$ remaining nodes emit letters, and at most $n-1$ nodes have two or more remaining children for $`n\ge1`$. Between these nodes a chain of nonemitting nodes with one remaining child cannot repeat a state, since deleting the intervening context preserves the vector and shortens the tree. Restoring zero subtrees of bounded size gives an effective linear bound in $n+1$ for fixed grammar.

Tabulate by state, vector and derivation size up to this bound. Combine child entries by addition, recording one successful production and child entries. The arity and grammar are fixed, so this is a deterministic polynomial number of operations on polynomially bounded integers. Select an accepting entry giving the desired histogram and satisfying the arithmetic tests. Following pointers with decreasing sizes gives an actual decomposition tree within the bound, hence one marked graph. Materialize the exceptional edges, complete the stubs and erase labels. The bound includes writing the graph. No bound of $k$ on the width after completion is used.

For capped entries split into finitely many cases, each specifying exact small counts or a lower bound at the cap. In case $q$ let $`s_q(T)`$ be the fixed bit for type $T$. Impose

```math
0\lt n=\sum_T h_T,\qquad 2\sum_T s_q(T)h_T=n.
```

These are linear tests on the very same vector. They can also be used when only the size is specified by selecting over the tabulated vectors of that total. They require no further choices of graph. Here $R$, $k$ and the table are fixed in advance. The argument supplies no uniform polynomial exponent across parameters.

## Replay of the independent checks

```sh
set -e
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-assembly
(cd lean && "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true --stdin < "../$here/Bridge.lean")
python3 -B "$here/overlap.py"
```

Lean 4.19.0 with `Std` reports only `propext` and `Quot.sound` for `bridge`, `partition`, `separated` and `switched`. Graph-to-walk interpretation, the simultaneous side checks, multiplicities, width, grammar and complexity remain hand arguments.

[overlap.py](overlap.py) enumerates representatives of all simple subcubic graphs on zero through six vertices by deleting permutation orbits. The counts by order are 1, 1, 2, 4, 11, 23, 62. For every subset of free edges it overlays the true side copies using their original vertex names and checks disjointness, the exact vertex set and all induced edges at each root, also omitting each named stub in turn. The comparison counts at radii 1, 2, 3 are 29,039, 5,154 and 4,392. The script also checks the two path endpoints for each radius through ten, the unsafe two-edge example, and 1, 2, 3, 5 and 100 diamonds.

The last two tests take $R=2$ and $`9B+1=415`$ pairs. In the symmetric case the two unused stubs belong to one isolated vertex. Subdividing a reserve edge of a 414-cycle uses both stubs and gives all 415 expected path balls. In the asymmetric case each module is a length-four path with a pendant triangle joined by one edge to the far endpoint. The two endpoints offer different depth-one sides. The last module cannot close on itself without introducing a five-cycle. Inserting it into the cycle of the other 414 modules by the two-edge exchange preserves all 3,320 induced balls, checked by an explicit local bijection to the cycle of five modules. These controls test particular completions. They do not enumerate all pairings or implement the logical compilation.
