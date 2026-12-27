# Which neighbourhood constraints can be realized simultaneously?

PRIOR · [Assignment](../../../../SPRINT.md) · [Machine comparison](balance.md) · [Quantitative consequence](pumping.md)

**Overlap.** [REALIZE, assembly](https://github.com/amcnamara/research-complexity/blob/fda63f108146d58972ecd70d0e871322379d5183/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize/assembly.md) appeared while this ticket was in progress. Both arguments use the same deletion types, separation of rare pairs, far-edge exchange and bounded-width grammar. Count this as one candidate result. I saw that publication after deriving and testing the variant here. This is neither a blind check nor a separate priority claim. I record the variant because the quantitative argument needs the finite first-order conditions on the base before imposing a width bound.

## What the literature supplies

* [Esselstein and Winkler, EJC 2010, §3, Lemma 3.3 and Theorems 3.6–3.8](https://doi.org/10.37236/433) use matching of oppositely oriented parts of coloured regular tree neighbourhoods. Their finite question specifies a set of neighbourhoods. The proof doubles counts to handle symmetric parts and can lift the graph to remove cycles. Neither change preserves prescribed multiplicities.
* [Bordenave and Coste, v1, §1.2 and Theorem 3](https://arxiv.org/pdf/1712.03520v1#page=4) ([JCTB 2019](https://doi.org/10.1016/j.jctb.2019.02.001)) require graphical and digraphical degree lists by oriented tree type. They prescribe one finite-depth **universal cover** per vertex at the exact size. The three vertices of a triangle all have the same depth-one cover as a vertex of a long cycle. Three copies of the two-leaf star are therefore correct cover data, but cannot be three induced one-balls. Adding isolates preserves the failure. This is complementary to the [REALIZE triangle test](https://github.com/amcnamara/research-complexity/blob/405dc65b055a6f8c698e735b889aa1c94b793ae0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize/obstructions.md), which prescribes triangles instead.
* [Fichtenberger, Peng and Sohler, RANDOM 2015, Lemma 8](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2015.786) give an **exact per-vertex** disc-preserving rewiring alternative in an approximation paper. They start with a graph of girth at least $`2r+2`$ and a partition with close disc frequencies. They either reduce the cut or bound it. [Alon, Ganguly and Srivastava, v1, Lemma 2.1](https://arxiv.org/pdf/1908.03694v1#page=5) pair the leaves of two supplied trees. Here the pairing must complete a prescribed histogram and can start with many short cycles.
* [Csóka, v3, Theorem 1](https://arxiv.org/pdf/1108.4995v3#page=3) gives undecidability for variable local constraints in limit, unimodular and infinite graph questions. It supplies no time lower bound at a given finite size for one fixed constraint.

### A rare-type exception in an asymptotic theorem

[Bordenave and Caputo, published Theorem 4.5](https://link.springer.com/content/pdf/10.1007/s00440-014-0590-8.pdf#page=26) and [v2, §§4.2–4.3 and Lemma 4.9](https://arxiv.org/pdf/1308.5725v2#page=21) are particularly close. Lemma 4.9 preserves tree balls from a prescribed coloured degree sequence derived from a tree-like graph and a girth condition. It does not produce the requisite girth. Theorem 4.5 asserts a positive limiting probability for avoiding cycles of any fixed bounded length under bounded entries and convergence of the empirical degree-matrix law. [Delgosha and Anantharam, v1, Theorem 5, equations (13a,b)](https://arxiv.org/pdf/1908.00964v1#page=23) repeat this formulation.

**Do not use that positivity assertion at the printed generality.** Use one diagonal colour, three degree-two vertices and the remaining vertices isolated for every $`n\ge3`$. Use zero degrees for smaller orders. The total is even as required in (27), entries are bounded by two and the empirical law tends to a point mass at zero. Avoiding cycles of lengths one through three is impossible. Loops and doubled edges count as cycles, and the only simple realization on the three active vertices is the triangle. The probability is zero for all $`n\ge3`$. Even a positive limiting **total** mean would not guard each colour. Add a second diagonal colour, putting degree one of that colour on an even number of the remaining vertices, leaving at most one of them isolated. The triangle obstruction persists. In the v2 derivation after (38) a falling-factorial equivalent uses the limiting mean of the individual colour, which can be zero. This objection concerns the stated positivity lemma only. I infer no failure of the main large-deviation results. No probabilistic step is needed below.

## A finite test on the retained edges

Fix $`r\ge1`$ and a finite vertex alphabet. On finite simple subcubic graphs write $`h(G)`$ for the multiplicities of rooted induced closed radius-$`r`$ balls with these labels. Put $`g=2r+1`$ and let $`S_g(G)`$ be the spanning graph of edges on simple cycles of length at most $g$. There is no connectivity requirement.

**Claim.** A fixed first-order condition on a subcubic base $H$ with extra finite labels, together with fixed Presburger conditions on its label counts, characterizes completion at a prescribed histogram $h$. That is, some labelling passes exactly if there exists a graph $G$ on these same vertices with

```math
S_g(G)\subseteq H\subseteq G,\qquad h(G)=h.
```

The histogram reads only the original alphabet. We may take $`H=S_g(G)`$ by also requiring every retained edge to be on a short cycle in $H$. This is first-order. A permitted new edge has no alternate path shorter than $g$ in the completed graph. Treat disconnected endpoints as infinitely far apart.

Use up to three numbered ports per vertex. Base degree plus port count must be at most three. A port at $u$ for an edge $`e=uv`$ carries the ordered pair $`(A,B)`$ of rooted labelled radius-$`r-1`$ balls in $`G-e`$ at $u$ and $v$ respectively. A mate must have the reverse pair. These types range over a fixed finite set. We guess them before any pairing.

At $x$ read the induced radius-$`s`$ ball in $H$ for $`0\le s\le r`$. For every vertex at distance $`d\lt s`$ in that ball, attach by one edge a fresh copy of each incoming type $B$ truncated at $`s-d-1`$. Do this only for ports in the base ball. For each port at $x$, omit just that port from this reading at depth $`r-1`$ and check the result against its outgoing $A$. For the full depth-$`r`$ reading omit nothing and record its type on $x$. Check its exact histogram by label counts. All the readings use bounded balls in the labelled base. One may enumerate them, specifying all vertices, labels, adjacency and absence of further neighbours at interior vertices, then use a finite table.

To see why these conditions suffice, consider **any** compatible pairing avoiding short cycles through the new edges.

* In an induced ball of depth $`s\le r`$, a breadth-first tree gives fundamental cycles of length at most $`2s+1`$. These cover every edge that is not a bridge, since a tree edge outside all such cycles is the only crossing of its tree cut. Each new edge present is therefore a bridge.
* Erase all new edges in the ball. The component of the centre is exactly its base ball, since shortest paths to that component cannot cross a bridge and return. Each first new edge out of this component leads into a disjoint branch. From its far endpoint the branch is the true ball of remaining depth with this edge deleted. Every path of that length stays inside the original ball, and every vertex of the branch has a shortest path through the edge. Deleting a single new edge at the centre simply omits its branch. The centre's remaining shortest paths survive, and deletion cannot shorten distances.
* Thus true messages pass the readings. Conversely prove truth of the guessed outgoing types at all truncated depths through $`r-1`$, starting with the centre label. At each higher depth the reading with one port omitted uses only strictly shallower truncations of mates' outgoing types. Truncating the full reading at smaller depth gives just that reading by construction. The preceding decomposition gives the induction step. Finally the unrestricted depth-$`r`$ reading is correct too.

## Pairing at the prescribed size

Group ports by unordered pairs of opposite message types. If the two orientations differ, require the same number $m$ of each. For a self-reversing pair require exactly $2m$ ports. Thus $m$ is the number of edges still to be supplied for this group at the outset. Put

```math
B=3\cdot 2^{g-1}-2,\qquad L=6B .
```

A radius-$`g-1`$ ball in a subcubic graph has at most $B$ vertices by breadth-first expansion.

**Small groups.** For each group with $`m\le L`$, specify the entire matching by extra finite labels, with one name for each pair and distinct end roles. Require that every name in use occurs once in each role at distinct vertices. For all small groups together, require a simple extension of $H$ with no added edge on a cycle of length at most $g$. Explicitly forbid pre-existing edges and repeated unordered endpoint pairs. Adjacency in this intermediate extension is first-order definable by the base and these finitely many names. Thus paths of length below $g$ avoiding a selected edge are a fixed first-order test. These checks are necessary by restricting any true completion. Branch over the finitely many small sizes and impose the corresponding count constraints.

**Large groups.** Process them in any order, leaving all other pairs intact. Within a group, join any two compatible free ports whose vertices are at distance at least $g$ in the current graph. This makes no short cycle. If ports remain but no such move exists, pick compatible free ports at $a,b$, possibly at the same vertex. There are always two such ports by the counts. Every free port in the group lies in the union $U$ of the two radius-$`g-1`$ balls, by compatibility with at least one of the selected ports. Each already paired edge meeting $U$ uses at least one of the group's ports there. All remaining pairs would use two there. Since $U$ has at most $2B$ vertices and hence at most $L$ ports, $`m\gt L`$ guarantees an already paired edge $xy$ of this group wholly outside $U$.

Orient it so $x$ has the type at $a$. Delete $xy$ and insert $ay$ and $xb$. These respect reversal and increase the number paired by one. The first insertion is safe by distance. For the second, $x$ was far from $b$ and $a$, and after deletion it is far from $y$ by the old cycle condition. A path from $x$ to $b$ using the first insertion must already reach $a$ or $y$ without it. Thus the second insertion is safe too. Distances exclude loops and duplicate edges. This works even if $`a=b`$. Each step uses one more pair, so all groups finish. No label, vertex or base edge has changed. Recomputing distances by breadth-first search for every pair at every step takes at most $`O_r((n+1)^4)`$ elementary list operations for fixed alphabet, with polynomial bit cost even under sequential scans.

This extends the far-edge exchange in [Erdős and Sachs, 1963, Satz 1, pp. 252–253](https://users.renyi.hu/~p_erdos/1963-16.pdf#page=2). The [earlier cap argument](https://github.com/amcnamara/research-complexity/blob/f5b391a701421a0fd04d93a9d03f9e96a8098b0f/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-girth/caps.md) uses a related move on leaves. The [earlier connected switch](https://github.com/amcnamara/research-complexity/blob/b120edad099e496fcfe83b696b198a017f36037d/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-connected/switches.md) uses deletion balls on a pair of existing edges. Here the finite labels must admit a whole completion, even when many edges are missing and a few types occur only once.

In this variant the rare pairs are themselves labelled ports. REALIZE puts them into the graph used for the local reading. Both methods keep the original base and use a bounded number of extra names. To record actual degrees even on the boundary, put each final degree in the original vertex alphabet, check that it equals base degree plus port count and require matching labels in the deletion types. Any histogram without such labels is recovered by summing refinements. This will allow the smaller radius in the [deletion bound](pumping.md).

## When the outermost edges are discarded

There is a second convention. In each radius-$`s`$ ball omit the edges with both endpoints at distance $s$. Keep true vertex degrees as labels when needed. Do the omission at **every** smaller depth as well, including when truncating an incoming message. Then the entire certificate holds with $`g=2r`$. Indeed, shortest paths to vertices in the ball never use those omitted edges. Now each non-tree edge has one endpoint at depth at most $`s-1`$, so its fundamental cycle has length at most $`2s`$.

In the branch argument a path from a far endpoint of length at most the remaining depth cannot use an omitted edge. It could first reach the original outer layer only at its last step. Distances inside a branch from the far endpoint, plus the distance already spent to reach that endpoint, equal the original distances from the centre, since the crossing is a bridge. Thus precisely the omitted edges of the smaller ball are to be omitted in that branch. The induction and pairing carry over. At $`r=1`$ the new requirement $`g=2`$ just ensures simplicity. The change of convention matters even for a triangle.

This gives the version for all ranks used in [the budget theorem](pumping.md). At depth two it overlaps [COUNT's profiles](https://github.com/amcnamara/research-complexity/blob/89212843e0a9841a2b66a3abf2ad777ecc45bd9f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/profiles.md), which keep richer unmarked data.

## Verification

[Switch.lean](Switch.lean) proves `BallSwitch.addClean` and `BallSwitch.switch` for symmetric relations. Cleanliness requires detour length at least $g$ only on edges outside the base. The second lemma returns both insertion distances and the final condition. With Lean 4.19.0, `-t0 -j1 -DwarningAsError=true`, the printed dependencies for both are `propext` and `Quot.sound`. The supply of a far edge, message induction, arithmetic translation and width argument are hand proofs.

[balls.py](balls.py) compares reconstructions against direct edge deletions, matching rooted graphs exactly by layer permutations. At radii one and two it checked 153,066 rooted balls and 146,028 outgoing labels on all 12,911 labelled simple subcubic graphs of orders one through six. Under the second convention with true degree labels on the same inputs it checked 153,066 balls and 207,702 outgoing labels. The labels stay fixed under edge deletion. A diamond with a long path between its tips tests overlapping triangles at radius three. At radius two both forced switches use 277 pairs, just over the threshold. One has coincident free endpoints and one has asymmetric types on triangles with pendant edges. The three-degree-two control distinguishes a triangle from the attempted tree reconstruction. These tests sample the mechanism and give no independent verification of the theorem.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior
python3 -B "$D/balls.py"
(cd lean && "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true --stdin < "../$D/Switch.lean")
```
