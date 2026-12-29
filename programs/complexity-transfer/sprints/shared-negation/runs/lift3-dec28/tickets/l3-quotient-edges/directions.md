# Read parity on differences after matching whole blocks

**WINDOW · circuit · candidate.** Fix the [ordered split comparison](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md#one-fixed-comparison) at every sufficiently large order, with its four-regular labelled graph, trees, requests, matching, fillers and first-core-vertex singleton. Keep $`P=16v`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$. The full positive set $U$ is the upward closure of coherent rows and the full negative set $V$ is the downward closure of common two-entry parity columns. Charge every physical binary AND, binary OR and unary NOT once, including input complements. Inputs, constants, fan-out, wires and depth are free. All circuits below are deterministic nonuniform, with zero error on their stated promises.

## The system on which we count

Use a fixed graph of bounded degree with $`O(P)`$ sites and edges. Give each edge a block of a bounded number of binary coordinates and every site a list of allowed local points with positive membership tests. Use the affine hulls. Iterate support on **affine points** in parallel until the two projections to each block agree, rejecting any empty list. At each round retain a point just when it is present and each neighboring list contains a point matching its entire shared block. Intersecting with inverse images of affine projections preserves affinity, and the operation preserves all global assignments. All possible local truth tables have constant size. The total number of possible points is linear so this costs $`O(P^2)`$ positive gates including the initial hulls.

Write $A_v$ for the resulting local sets, $B_e$ for the common projections, $S_v=A_v-A_v$ and $D_e=B_e-B_e$. Work over the binary field. The relative codimension is
```math
               r_v=\sum_{e\ni v}\dim D_e-\dim S_v .
```
No direction basis is supplied. Use the presence of two points with a specified difference to test any individual direction. These tests are increasing. The two applications are as follows.

* For physical ports use one bit per edge. A coherent row gives an assignment. Feasibility implies exclusion from $V$ by [the affine cancellation argument](https://github.com/amcnamara/research-complexity/blob/e19221cea2f5b9a84a12e56f9555f32cd008740c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md#what-the-raw-ports-certify).
* On the fixed all-owner socket graph use the [positive normalization and guard](https://github.com/amcnamara/research-complexity/blob/642400602e5a2a795358e39a32d0083dcc0ced0f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-mixed-excess/sockets.md#decision-and-price), deleting a fixed one-hot coordinate per edge on $`Q=2^{32784}`$ labels. Affine combinations are exactly sums of an **odd** number of allowed tuples, with equal marginals on every label because the omitted coordinate is determined. This preserves the whole linear permission test even without any coherent logical row. Taking support on tuples before the hull could lose such positives. Use the conflict and core OR of that normalization on raw inputs. If both fail on a coherent physical row, a marked request forces odd sum at one socket, and then everywhere by matching. Thus the socket test must pass. On failed whole installations those two bypasses fail. These are [actual residual words](https://github.com/amcnamara/research-complexity/blob/642400602e5a2a795358e39a32d0083dcc0ced0f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-mixed-excess/installation.md#no-intermediate-site-is-needed). Include one NOT for the core guard.

The two applications share only the budget and the final output. Neither infers a placement from a public membership bit.

## A graph of short directions

Include a node $`(e,u)`$ for **every** possible nonzero block difference $u$, and ground. Call a node live when $`u\in D_e`$. Join the node to ground if at either endpoint the direction supported only there with value $u$ belongs to $S_v$. At each site join two nodes on distinct incident blocks if the direction equal to their specified values on those blocks and zero elsewhere is in $S_v$. All links are increasing. Inactive nodes are isolated. Call the graph $J$.

Suppose a connected region of sites under the links $`\dim D_e\gt0`$ has $`r_v\le1`$ throughout. Crossing blocks are pinned. It is enough to take a single such region since restrictions on opposite sides already agree on pins. At relative codimension zero all live incident nodes are grounded. Otherwise $S_v$ is the kernel in the product of one nonzero functional with summands $\lambda_{ve}$ on $D_e$. At least two block summands are nonzero by equality of projections. Every live node where its summand vanishes has a unit direction. Every node where it evaluates to one is connected to every such node on every other block by a pair direction. Even on the same block two such nodes communicate using a second effective block. All the ones thus lie in one class, which can itself reach ground elsewhere.

Fix any ungrounded live component $C$ there. Put
```math
   \chi_{C,e}(u)=[(e,u)\in C]\quad(u\in D_e),\qquad \chi_{C,e}(0)=0.
```
At every site the resulting list of functions is either the zero list or exactly the local summands on the projected spaces. In particular each function is linear, and together they annihilate $S_v$. Interpret the functions as zero outside the region. Given arbitrary origins $`b_e\in B_e`$ and $`a_v\in A_v`$ put
```math
             p_C=\sum_v\sum_{e\ni v}\chi_{C,e}(a_{ve}+b_e)\pmod2 .
```
This is independent of the local points by annihilation. Changing an origin changes two equal contributions. Every agreement gives zero.

Conversely if all these parities in the region vanish, make a token at $`(e,a_{ve}+b_e)`$ for each nonzero difference. Pair tokens in each ungrounded class and send unpaired tokens in the grounded class to ground. For each path add its link directions at the sites providing them. At intermediate nodes the added block vectors cancel in pairs. Thus the sum of the original two endpoint values on every block is cancelled, since the two origins cancel as well. These additions stay within the local hulls, giving an agreement. No relation among different tokens of the same block is needed for this direction.

For $`|C|\lt w`$ with odd parity the sites incident to nodes of $C$ form a connected set of at most $`2w`$ sites. All terms of the parity outside it vanish and each contributing edge has both ends inside. The local sets there have no agreement even with free outgoing labels. Test every such connected set with free boundary by OR of all common assignments and AND of their local tests. Double tree traversal gives $`O(P)D^{4w}`$ sets at degree bound $D$, with $`2^{O(w)}`$ cost each. These tests always pass on feasible inputs. Take $`2\le w\le c\ell`$ for a sufficiently small fixed $c$ throughout.

## One increasing count distinguishes separated large classes

For a graph on $N$ fixed nodes with increasing links take
```math
               J_w=\sum_{X\text{ component}} (|X|-w)_+ .
```
Compute reachability by positive transitive closure. Order the nodes publicly and count those connected to at least $w$ earlier nodes. This gives exactly $J_w$ by counting within each class. All cuts of the count are positive. Repeat on the graph with the additional link $rt$, obtaining $`J_w^{rt}`$. For $`i=\lfloor J_w/w\rfloor`$ put
```math
          Y_r(t)=[r\sim t],\qquad N_r(t)=[J_w^{rt}\ge (i+1)w].
```
Inside a class the score is unchanged. Two different classes of sizes at least $w$ merge with gain exactly $w$. Thus $N$ never lies about separation, and it always detects it for two large classes. For sizes $`a\ge w`$ and $`b\lt w`$ the gain is just $b$. This is the first missing implication for small classes. At a bin boundary even an isolated node distinct from a large root need not give a zero sign.

Use these signals at roots of size at least $w$, passing grounded roots separately. Include $`[t\sim\mathrm{ground}]`$ as another way to assert $N$ for ungrounded roots. Give a zero difference just the zero sign. A single selected index serves all roots, including all temporary joins. For each pair all cuts cost $`O(P^3)`$ gates by transitive closure and unary threshold tables. They can be shared across the indices by forming the cuts first. The total is $`O(P^5)`$ positive gates before selection. This calculation never asks for a signed test of liveness.
