# What two complementary matchings can actually exchange

**Local obstruction for COPY.** On a bipartite graph of maximum degree three implementing an AND of $m$ two-way ORs, every word can have a **unique** lift, forced to use **both** occurrences of each chosen name. Yet for **any** two complementary words, paths inside the union of their witnesses can join different names of the same group for at most $2J$ groups at vertex congestion $J$. The whole graph has disjoint joins for all $m$ groups. Thus a direct exchange on those two witnesses loses an unbounded factor.

## What the primary exchange result supplies

Use a high pin as an available edge and drop all low pins. Remove the variable edges to form the pin graph. A disjoint set of marked edges extends to a perfect matching exactly when deleting its endpoints leaves a perfect matching of the pin graph. This is the vertex deletion relation of [Kazda, Kolmogorov and Rolínek v6, Definition 18](https://arxiv.org/pdf/1602.03124v6#page=7), a matching-realizable even delta-matroid. See also [the journal record](https://doi.org/10.1145/3230649). Its coordinates are **vertices**. A repeated Boolean name can supply four distinct endpoint coordinates in one witness.

[Lemma 59 and its proof](https://arxiv.org/pdf/1602.03124v6#page=29) pair the symmetric difference of two feasible deletions by alternating paths in the two pin matchings. In fact, switching any subcollection of these disjoint paths simultaneously gives feasible deletions on both sides. This last observation follows directly from the path decomposition. In the [site test](https://github.com/amcnamara/research-complexity/blob/ee87275d6e43edf51ee59f56dbf752923962e2aa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md#independent-disjunctions-on-local-groups), a useful join must connect **different names within one group** and reach left anchors. The lemma supplies no such pairing constraint. A switch of two endpoints need not even represent a consistent choice of whole marked edges.

## Construction

Use one label $r$ and labels $`u_{i,b},w_{i,b},v_{i,b}`$ for $`1\le i\le m`$, $`b\in\{0,1\}`$. An arc $`s\to t`$ denotes the physical edge $`s_L t_R`$. Every label except $r$ has a high loop. Use these further high pins.

* From $r$ go to both first $u$ labels.
* From each $`v_{i,b}`$ for $i\lt m$ go to both $`u_{i+1,c}`$.
* From each last $v$ go to $r$.

For each $i,b$, put the same name $`z_{i,b}`$ on both arcs

```math
u_{i,b}\longrightarrow w_{i,b}\longrightarrow v_{i,b}.
```

There are no other edges. The physical graph is simple with $6m+1$ vertices on each shore, and the maximum incoming and outgoing arc counts are three including loops. In a perfect matching the chosen arcs give a cycle cover. The root must be covered by a nonloop cycle. Apart from loops, every cycle visits the root and chooses exactly one of the two channels at each layer. All unused labels take loops. Hence the Boolean identity on the entire cube is

```math
\bigwedge_{i=1}^{m}(z_{i,0}\lor z_{i,1}).
```

With just one enabled name per group the witness is unique. Both occurrences of that name are used.

## The wrong endpoints

Take any word $x$ and its bitwise complement. Delete the two root vertices $r_L,r_R$ from their witness union. Every remaining edge preserves the bit $`b\mathbin{\mathrm{xor}}x_i`$ attached to each label in channel $b$ at layer $i$, on both shores. The only transitions present between layers follow $x$ or follow its complement. Every choice of endpoints belonging to different names in a group has opposite bits. Therefore every such path visits at least one of the two root vertices. At most $2J$ paths fit, even if allowed to use the marked edges in both witnesses.

The actual pin exchange is more explicit. There are $4m$ paths. The $2m$ middle loops pair the two $w$ terminals of a **single** name. At each of the $m-1$ interior boundaries two paths go from the right terminal of a last marked edge to the left terminal of a first marked edge **in the next group**. The two paths through the root are the only ones connecting distinct names in the same group. They concern the first and last groups, possibly the same group. All terminal sets here are disjoint between complementary words. The pin completions are unique as well, by restoring their marked edges.

For comparison, there is a different abstract exchange pairing. At each interior boundary pair the two right terminals of the preceding group and separately the two left terminals of the following group. The complete set of four high transitions makes either remaining right choice compatible with either remaining left choice. Use the previous pairing at the root and at the middle loops. Arbitrary subcollections still exchange feasible deletions. Some such partial exchanges break the marked-edge constraints. For example exchanging just the first left pair leaves the old middle deletions unchanged and fails to delete the new required middle terminal. The ability to exchange abstract pairs is distinct from routing them in the original two witnesses.

## What the full graph supplies

Write $a=r$ for the first group and $`a=v_{i-1,0}`$ for group $`i\gt1`$. Use the physical pin path

```math
(u_{i,0})_L,\ (u_{i,0})_R,\ a_L,\ (u_{i,1})_R,\ (u_{i,1})_L .
```

These $m$ paths are disjoint and have the precise left anchors requested in [the path condition](https://github.com/amcnamara/research-complexity/blob/ee87275d6e43edf51ee59f56dbf752923962e2aa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/assembly.md#why-a-choice-between-two-locations-does-not-remove-the-area-loss). Their extra transitions appear on mixed words. The same construction works with a larger fixed number of channels if higher degree is allowed. The degree-three example above concerns the binary choices **after** narrowing. It is a local control, without a claim of embedding it into the designated host or of failing the full path condition.

## Checks

[lanes.py](lanes.py) exhausts the 4, 16 and 4 terminal masks on the start, interior and end pin blocks. Their sums of completion counts are 2, 7 and 2. It constructs all 2,046 ordered complementary pairs through ten layers and checks degree, both witnesses, the alternating pairing, the two-vertex cut and all the disjoint left joins. [Lanes.lean](Lanes.lean) proves the walk obstruction and the congestion bound given preservation of the lane bit away from the two roots. Its two declarations passed at trust zero with at most `propext`, `Classical.choice` and `Quot.sound`. The representation by the directed labels and the transfer comparison are hand proofs.

Run here with Lean 4.19.0 in the existing sibling checkout pinned to [Mathlib c44e0c8](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b).

```sh
python3 -B lanes.py
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
(cd "$root/../math" && lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Lanes.lean")
```
