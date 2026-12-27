# Independent tests at the two edit thresholds

I worked out the following checks from the statement before opening the ESCAPE proof. I already knew the full-closure [projection and NOT argument](https://github.com/amcnamara/research-complexity/blob/467830140a56f863779f8974894887f7a23b3aee/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-global/projection.md) and had checked its external inputs. The local promise here differs at just one side at a time. This file records my independent calculations. See the separate review for the verdict on the published parent.

## A row with at most two choices

Treat each enabled tuple as a choice. Keep a Boolean table on pairs of choices from the remaining vertices. Initially require both ports, agreement on every shared edge and identical tuples at a repeated vertex. Delete one vertex $z$ at a time, keeping the last vertex. For each surviving pair $i,j$ use the update

```math
T'(i,j)=T(i,j)\land\bigvee_{p\text{ at }z}\big(T(i,p)\land T(p,j)\big).
```

Read the disjunction of final diagonal entries. AND this result with the negation of a single signal saying that some vertex has three enabled ports. All tests before the negation are monotone. The guard uses constant work per vertex and a binary OR tree.

Any Alice witness survives every update using its own deleted choices. Conversely, when the guard passes, any pairwise compatible selection on the surviving vertices extends through the last deletion. The allowed sets for the deleted vertex pairwise intersect by the update, including on the diagonal, and are subsets of its at most two originally enabled ports. They have a common element. Indeed, if one set excludes the first of two ports then every set contains the second. The empty domain cannot pass a surviving diagonal. A chosen port also has its own diagonal since the update preserves symmetry and every true pair implies both diagonals, by induction with the same witness. Reverse all deletions to obtain a full Alice choice. This is impossible under a Bob column by odd total charge. Every stage costs $`O(v^2)`$ binary gates, with the local alphabet fixed at sixteen.

The frozen adverse test matters here. Over three choices the three two-element subsets pairwise intersect and have empty total intersection. Their three distinct binary tuples also span a fourth point. Neither observation alone proves the lower bound.

## A Bob row after up to three deletions

A Bob row is empty, full or one affine hyperplane in $`\mathbb F_2^4`$. Distinct proper hyperplanes meet in at most four points. Require every row nonempty by a monotone AND of ORs. With **one** NOT, accept such a word immediately if the signal “every row has at least five points” is false. The signal uses ORs of five-port conjunctions. A negative word with nonempty rows never uses this exception.

On the remaining inputs call a row free if it spans the whole space. Otherwise it determines a unique equation $`m_u\cdot x=b_u`$ with nonzero normal. To test any literal about the equation, require a point outside each of the thirty possible hyperplanes that violates the literal. This is a monotone AND of ORs. On a free row both literals for each bit are available. Requiring a point outside every hyperplane detects freedom.

Use directed edges out of $u$ for each available coefficient one. Write $`E_{uw}`$ for this signal and $`F_{uw}`$ for the coefficient-zero signal. Mark a row flexible if it is free or if for some neighbor $w$ both $`E_{uw}`$ and $`F_{wu}`$ hold. For each target $t$ compute a positive and a negative reachability signal. Initialize with the constants for equality and inequality of $u,t$. Unroll the following updates for $v-1$ steps.

```math
\begin{aligned}
Y'_{ut}&=[u=t]\lor\bigvee_{w\sim u}(E_{uw}\land Y_{wt}),\\[0pt]
N'_{ut}&=[u\ne t]\land\bigwedge_{w\sim u}(F_{uw}\lor N_{wt}).
\end{aligned}
```

For **each** start $u$ require either a reachable flexible vertex or even parity of the right sides over the reachable set. Use the two signals $`Y_{ut}\land[b_t=1]`$ and $`N_{ut}\lor[b_t=0]`$ for a summand being one and zero. Fold parity with two outputs per step using just AND and OR on the four possible pairs of bits. Conjoin the answers over starts. The bounded degree makes one step per ordered pair constant cost, so the binary size is $`O(v^3)`$. No local complement gates are needed.

* On a positive word, if no flexible vertex is reachable from $u$, every reachable row is forced and every active coefficient is reciprocated. All selected incidences stay in the reachable set and pair off. Summing its equations on the witnessing Alice addresses gives even parity.
* On a nonempty negative word, each surviving proper row still determines the original hyperplane. Each full row still spans the whole space. The true coefficients are shared across each edge, and the true right sides sum to one modulo two because each edge's first data bit is counted twice. Full rows have zero right side. Some connected component of the nonzero coefficients therefore has odd right-side sum. Its vertices are forced, with all active incidences paired inside and no flexible vertex. From any of them the reachability test sees exactly that component and the parity test fails.

In both arguments, whenever no flexible row is reachable, $F$ is the complement of $E$ on the reachable set. The two reachability signals are then complementary there even for targets outside. This is why contradictory local answers on free rows cannot cause a false acceptance. A four-point plane shared by two different hyperplanes defeats the local inference at the next budget.

## Tests of the two hard promises

Start with the [binary guest for a disjunction of blocks](https://github.com/amcnamara/research-complexity/blob/467830140a56f863779f8974894887f7a23b3aee/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-global/projection.md#projecting-the-blocks). Write $`r=2^k`$ for the number of blocks and $`q=2^{32784}`$ for the fixed source alphabet. Each source is connected, cubic on $t$ old vertices with a single subdivided edge and the new vertex charged. There are $`C=r(tq^3+q^2)`$ centers, one per input port. Each center has three wires, one for each data entry selected by its tuple and, at the subdividing vertex, a third for charge. Occurrences of one data entry at the two endpoints attach to opposite trees joined at their roots. The charge tree is shared across all blocks. Its root alone is charged.

A positive block supplies a selection of centers. Unused blocks can be arbitrary. In the data trees mark the paths between selected occurrences, in the charge tree the path to the selected charged occurrence. For negative blocks choose arbitrary independent dominating columns. Give each data wire the derivative of its label, namely the source table entry, and each charge wire derivative one. Before transport an edge of derivative $d$ has entries $`(0,d)`$. Thus if a center is enabled its three derivatives sum to zero. A disabled center can have either sum.

### Two additions

In every binary tree orient forks away from the root. Use the root link as the incoming edge for a data root. At an ordinary fork keep only zero and the two turns from the incoming edge to one outgoing edge. The charged root allows either one of its two edges. Ordinary two-edge relays copy, centers allow zero and, if enabled, all ones. A marked path never turns from one child to another. Its two ends lie on opposite sides of a root link or one end is the charge root. All retained tuples still satisfy the negative equations above. Under subdivision, repeat path addresses and derivatives, forcing all unused addresses and derivatives to zero. A row has at most three ports even if the other blocks are all ones. Hence a positive has at most two additions, and an all-negative input still lies below one column.

### Four deletions

The unmodified even-parity fork can lose eight ports if every incident derivative vanishes. To ensure a full row or at least four of eight at every vertex, I used the following independent construction.

1. Replace each center by two ternary equality constraints sharing one link. Attach original wires one and two to the first, wire three and a new leaf to the second. The leaf forces zero when disabled and admits both addresses when enabled. At an equality, all three addresses agree. For the negative witness set the link derivative to the sum of the first two derivatives and the leaf derivative to the sum of all three. The latter is zero whenever enabled.
2. Replace **each** ternary equality by a triangle of ternary equalities, one incoming wire per vertex. It still propagates one address. Every even external derivative triple extends so every vertex sees exactly two ones. For $000$ use the whole cycle. For a pair of ones use the two-edge path between their attachment vertices through the third. Thus every equality now has a nonzero even derivative vector. Leave all data and charge trees unchanged, with the entire even relation except at the charged root.
3. To control spare wires, take a subdivision in which all degree-three vertices of this guest are pairwise at host distance at least three. The size argument below supplies it. On host edges used by this subdivision repeat each corresponding derivative. On every other edge put derivative zero if it touches a triangle representative, one otherwise. These choices are fixed independently of all source inputs. Each ordinary degree-three representative has a spare one. Every path interior or degree-two representative has at least one spare one, because it cannot neighbor two different triangle representatives and the host is simple. A leaf has at least two spare ones.

Let $L$ be the sum modulo two of the addresses on spare edges that have derivative one. Use the following projected rows on the four incident host edges. The table gives the equations **before** moving the charge.

| Vertex | Projected addresses | Size and Bob coverage |
|---|---|---|
| Triangle representative | Its three used addresses agree. The spare address is arbitrary. | Four of eight. Nonzero even derivatives annihilate the common address. |
| Tree vertex or path interior | Require $L=0$ and sum of used addresses equal to its charge. | Four of eight. The two constraints are independent. Used derivatives are equal and at the charged root they are one. |
| Switched leaf | Require $L=0$. Require used address zero unless enabled. | Four of eight if disabled. All eight if enabled because its used derivative is then zero. |
| Outside the subdivision | Require $L=0$. | Exact, including all sixteen if $L$ vanishes identically. |

These are constants or direct input copies per projected port. The marked paths extend through both triangles and the leaf by copying the selected center bit. Choose zero on spare edges, so positive inputs are above a whole Alice image. Each negative equation has a single globally defined derivative per edge, including shared spare edges. The displayed coverage holds simultaneously even for disabled centers with odd incident derivative sum. In either construction move the lone charge to the specified odd public charges by a fixed edge mask with the prescribed even boundary, obtainable by pairing and joining vertices in the connected host. Flip both data entries on each masked edge. This changes the right parity at each vertex, preserving the **entire** satisfying set there.

### Separation of degree-three representatives

Replace each degree-three vertex by three disjoint paths of length 63 edges. At each of their 64 positions add a new hub adjacent to the corresponding vertex on all three paths. Connect one old external edge to the start of each path. The graph is still simple and subcubic. In a minor model, take the median of the at most three attachments in each branch tree, with repetitions allowed. This gives a subdivision with distinct representatives and disjoint path interiors.

Choose one representative hub in each group of 64. Distinct groups conflict only for hub pairs at distance at most two **in the actual host**. Each hub has at most $`4+12=16`$ potential conflicts. Let $T(S)$ count independent choices for a subset of groups. Induct on its size to prove $`T(S)\ge32T(S\setminus\{i\})`$ for any member $i$. There are initially $`64T(S\setminus\{i\})`$ extensions. A forbidden pair involving group $j$ spoils at most $`T(S\setminus\{i,j\})\le T(S\setminus\{i\})/32`$. There are at most $`64\cdot16`$ such pairs, proving the induction from the empty choice. Route from each chosen hub along its three spokes and path prefixes to the old external edges. Discard all unused branches. This gives the required distances with no additional embedding assumption.

Before enlarging the groups there are at most $7C$ replacement vertices and at most $6C$ tree vertices. The enlargement costs at most a factor of 256 in vertices. Vertices plus edges therefore cost at most $`(5/2)256\cdot13C\le16640rtq^3`$. The same bound covers the sparse case. This is a constant-factor change to the [uniform gate inequality](https://github.com/amcnamara/research-complexity/blob/412aac754b4b12c3178fad13e1deec8530644a1c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-circuit/review.md#constants-and-graph-quantifiers). The external minor theorem is used once. The constant-factor cost does not depend on $k$.

## Reproduction and limits

From the checkout root run

```sh
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-edits
python3 -B "$d/rows.py"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Isolation.lean")
```

[rows.py](rows.py) checked all 65,536 port masks. Of those with five or more points, 2,790 determine a hyperplane and 60,229 are free. Exactly 140 four-point sets arise from two different hyperplanes by four deletions. The script checks the triangle, fork, leaf and unused-vertex counts above. On the complete graph of order five it checks an odd triangle with two full rows for 4,096 combinations of right sides and erasure counts, using one erased subset per count. It tests two coefficient patterns for all 1,024 Alice assignments, also shrinking one row to a singleton, and rejects an empty-row case. These fixtures test the reachable component and use ordinary parity once its two signals agree.

[Isolation.lean](Isolation.lean) proves the two-choice intersection step and the reachability isolation lemma by induction for arbitrary targets and path lengths. Missing graph edges take constant false and true on the respective signals. Both declarations report only `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0. The complete circuits, geometric construction and size estimates are mathematical arguments. The finite tests and the two Lean lemmas have narrower scope.
