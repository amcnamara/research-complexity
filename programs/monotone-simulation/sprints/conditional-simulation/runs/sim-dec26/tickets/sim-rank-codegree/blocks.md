# Making the deleted edge attain minimum codegree

Let $`n=\binom v2`$, $`h=\lceil v/2\rceil`$, and let $`T_t(G)`$ retain exactly the present edges with at least $t$ common neighbors in $G$. The counts use open neighborhoods and are computed simultaneously before removing anything. Write $`\lambda_G(e)`$ for this codegree.

## Starting graph

Use the [previous graph (1)–(5)](https://github.com/amcnamara/research-complexity/blob/130336b17eb41dca57a89066423c218affb3a764/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-recompute/graphs.md), changing just the scale and then attaching the blocks below. In particular use

```math
d=24\left\lfloor\frac{v}{24\cdot32768}\right\rfloor\ge48,\quad
H=66d,\quad s=h-H,\quad
d/4\le r\le7d/24,\quad W=d+1+2r .
\qquad (1)
```

Here $r$ indexes the original schedule, with one further synchronization at the end. There is a joined clique $S$ of size $s$ and an old active set of size $`3304d`$. Residual counts will exclude $S$. The old active set consists of the following.

* In the core are the two main sides of size $d$ and four remainder groups of $`16d`$ each forming the clique $C$ of size $H$, plus prefixes and cyclic helpers.
* In the matching component are sides $P,Q$ of size $d$ with moving partner edges. Both see a set $Z$ of size $`H-2`$ containing four stationary groups of size $`16d`$ and two dummy sides. It is complete except for one missing dummy edge. This component also has prefixes, private cyclic lists and two single private vertices.
* There are four low and four high private sets and the two supply sides of size $`512d`$ each. Every old active label other than a main, a member of $P,Q$ or a supply label has at least $`166d`$ supply neighbors. On each supply side these neighborhoods are initial segments. In particular all prefixes use the same supply side.

Call the first main side and $P$ side zero, the second main side and $Q$ side one. The word **endpoint** means one of these four sets' members. A step on an old yes $X$ advances the prescribed triples on both main sides and in matching, then deletes one edge $ab$ between two fresh eligible main centers. Here $a,b$ denote vertices. Write $Y$ for this heavier no. The two main rows each gain eight prefix boundaries and nine cyclic neighbors, called candidates, before losing the central edge. The construction below does not depend on any choices of advances.

## Twenty fixed blocks

Each block is complete tripartite, with $`80d`$ labels per part. Distinct blocks have no edges between them. Every block sees all of $S$ and both supply sides. Its other neighbors are specified below, the same for every vertex in that block.

There are eight blocks for each side $`i\in\{0,1\}`$, one per independent choice of three bits $`\alpha,\beta,\gamma`$. Use group indices $`g=0,1,2,3`$, cyclic list indices starting at zero, and prefix directions zero for left and one for right.

| Old labels seen by a side block | Choice |
| --- | --- |
| Endpoints | Both sets of side $i$ only |
| Prefixes in both components on both sides | The entire list in direction $`\alpha\mathbin{\mathrm{xor}}(g\bmod2)`$ in each group |
| Core cyclic lists | Side $i$ only, lists whose index $j$ has $`\lfloor j/4\rfloor\bmod 2=\beta`$ |
| Remainder and stationary groups | Those with $`g\bmod2=\gamma`$ |
| All other old nonsupply labels | Include all for $`\gamma=0`$, none for $`\gamma=1`$ |

There are four more blocks, each seeing **all** core cyclic lists and no other old active vertices except the supplies. These are neutral blocks.

Every old nonsupply active vertex sees exactly eight blocks. For core cyclic labels four are on their own side and four are neutral. All supplies see twenty. The common residual degree increment for old nonsupply labels is

```math
\delta=8\cdot240d=1920d .
\qquad (2)
```

The two sides' blocks of identical bit choices have equal degrees. In particular there are exactly $`2d`$ endpoint neighbors on either choice of side and the same number of cyclic labels. Block degrees are constant throughout the construction. The new active size is $`8104d`$, leaving at least $`8346d`$ isolated spares at (1).

### Clique and weights

In a clique using a new block, at most three vertices come from the blocks. Its old active members form an old clique. They miss at least two entire remainder and stationary groups. With a private low or high vertex the old clique has at most $`5d+2`$ members. With neither, a clique of more than two old vertices meets at most one of the two components besides supply and can use at most one supply label. In the core allow $`32d`$ remainder, $`2d`$ mains, $`8d`$ prefixes and one cyclic helper. In matching allow $`32d`$ stationary, fewer than $`2d`$ dummies, $`2d`$ endpoints, $`8d`$ prefixes and one private cyclic or single label. The prefix bound uses the [old list joins](https://github.com/amcnamara/research-complexity/blob/130336b17eb41dca57a89066423c218affb3a764/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-recompute/graphs.md#clique-and-weight-checks). Even with the supply and three extra vertices these bounds are below $H$. Thus $`S\cup C`$ is still the unique half-clique on an intact example. Each deletion in the schedule destroys it.

All new edges are fixed. Add their number to every original weight at the new scale. The old synchronization increments and the within-step increase $`3423b-1`$ for certificate budget $b$ are unchanged.

## Minimum and preservation

At the start of every step put

```math
c=H-2+8W,\qquad \tau=s+c .
\qquad (3)
```

The deleted edge has exactly $`\tau`$ common neighbors. Its active common set is the remaining core clique and the four own segments on each side, just as in [the old reference table](https://github.com/amcnamara/research-complexity/blob/130336b17eb41dca57a89066423c218affb3a764/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-recompute/profiles.md#matching-the-reference-pairs). The same holds for a fresh matching position before insertion, with $Z$ in place of the other core vertices. No block sees opposite endpoints. We have $`c\lt80d`$, even at the final synchronization.

**Every edge** of $X$ and $Y$ has codegree at least $`\tau`$. For $Y$ use the original $r$ of this step.

1. An edge inside a block has at least its third part in common besides $S$. An edge to a block from an old active vertex sees two parts and $S$. An edge from $S$ to an active vertex has $`s-1`$ common vertices in $S$ and at least $`160d`$ in the active set. Edges inside $S$ have the entire active set.
2. Every pair of opposite main endpoints has at least $`H-2+8W`$ active common neighbors before deletion. The analogous count for opposite matching endpoints uses all of $Z$ and the two rows of segments. Advances only enlarge these sets. For a surviving main edge that could lose a common neighbor by the deletion, the endpoint participating in the deletion gains at least four new prefix neighbors seen by the other main. This also follows from the row argument below.
3. For all other old active edges use a common block or an old supply segment. A supply sees every block. A same-side endpoint pair sees eight common blocks. For an edge from an endpoint to a nonendpoint choose its side, then the required bit for the other end. Core cyclic lists are incident only to mains on their own side among endpoints. Between nonendpoints, two labels controlled by different bits allow both choices. Core cyclic labels share the neutral blocks. Two labels controlled by $`\gamma`$ both use the second supply side, so even incompatible choices share at least $`166d`$ old supply neighbors. The possible exception of incompatible prefix directions is covered by the first supply side in exactly this way. This argument includes all new helper and supply incidences of the step.

For **every** old edge other than $ab$ there is also the stronger comparison $`\lambda_X(e)\le\lambda_Y(e)`$. Only an edge $az$ or $bz$ with $z$ seeing both endpoints can lose a common neighbor. No block, supply, matching or private label sees both. For $az$, if $z$ is a main on the side of $a$, it sees one of the new prefix boundaries in every group by the opposite slopes of the two segment lengths. An opposite main sees all eight. A remainder sees the boundaries in three groups, a prefix sees the new cyclic helpers, a cyclic helper sees all new prefixes, and a vertex of $S$ sees everything active. Thus at least one new common neighbor replaces $b$. Interchange sides for $bz$.

Consequently the **same position-dependent comparison** applies to any fixed cutoff chosen before the history.

```math
\begin{aligned}
t\le\tau&\ \Longrightarrow\ T_t(X)=X,\quad T_t(Y)=Y,\\[0pt]
t\gt\tau&\ \Longrightarrow\ T_t(X)\subseteq T_t(Y).
\end{aligned}
\qquad (4)
```

The second line uses loss of the central edge from the old filtered graph and preservation of all its other threshold tests. No claim about a uniform set of surviving vertices is needed.
