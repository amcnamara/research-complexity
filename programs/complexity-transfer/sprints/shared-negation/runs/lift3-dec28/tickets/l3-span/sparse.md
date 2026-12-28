# The fixed sparse basis test resists dimension reduction

**Candidate for `compare`.** At the two endpoints of [Lift2's fixed test](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-windows/bases.md), an AND of polynomially many binary span tests must retain all but $`O(\log n)`$ dimensions in some test. This holds even with **new labels** in each test, one vector per input bit. The same bound applies to arbitrary decisions based on adaptive projections of the original span. We prove it by constructing many different legal hyperplanes whose normals have exponentially small mass in every subspace of large codimension. This is a restriction on how to build the decision. The cost of an unrestricted monotone circuit for the test remains open.

## Exact problem and conclusions

Use $m=2n$ and $M=2m(2m-1)$. There are $m$ outgoing binary trees indexed by $i$ and $m$ incoming binary trees indexed by $j$, each on $m$ leaves with the ordered halving rule. Direct edges away from outgoing roots and towards incoming roots. Add a directed edge from outgoing leaf $j$ of tree $i$ to incoming leaf $i$ of tree $j$. With tail-first adjacency $D$, use the binary matrix $`A_*=[I_M\mid U]`$, $`U=I_M+D`$. The target $`\tau`$ is the unit at the first outgoing root. The $2M$ bits independently enable columns. For $`1\le g\lt n`$, accept all bases at weight $M$. Reject all words at weight $M+g$ spanning a hyperplane missing $`\tau`$. Other answers are free.

There is an absolute $`0\lt q\lt 1`$ such that, for all sufficiently large $n$ and every such $g$, the following hold.

1. Give each receiver an arbitrary fixed vector for each bit, in its own binary space of dimension $`r_i`$, and an arbitrary fixed target. Always-on vectors are allowed. A passing receiver spans its target on enabled vectors. If all pass on every basis and some receiver fails on each specified negative, then
```math
 \sum_i q^{M-r_i}\ge1 . \qquad (1)
```
The decision can use any readout accepting all-pass, provided the individual positive guarantee holds. For $L$ receivers of dimension at most $M-t$, this requires $`L\ge q^{-t}`$. One can discard duplicates with identical output bits. In a circuit exposing these bits the number needed is at most total physical gates plus $2M+2$, even if all computations are shared.

2. For adaptive observations of the original enabled span as in [the host argument](images.md), equation (1) there holds with $M$ replacing the ambient dimension and the present constant $q$. Supply no weight here, since it distinguishes the endpoints by itself. If weight is supplied, the **deterministic** result (1) here still holds for any fixed list of observations with a monotone final readout of weight and projected rank, nullity or other statistics increasing with weight at fixed image. Indeed equality of all images makes the top word dominate the basis for such a readout. The increasing condition is only used for this last extension.

3. Conversely $`2^t`$ quotients of dimension $M-t$ suffice in both models for $`0\le t\lt M`$ by [the shifted kernels](images.md#what-the-bound-leaves-possible). In particular the possible dimension drop with polynomially many receivers is of logarithmic order. No polynomial gate bound for evaluating those near-full-dimensional tests is assumed.

### From normals to the two tests

We will give a law of binary normals $f$ with $`f(\tau)=1`$, such that at least $M+g$ columns evaluate to zero, these columns span $`\ker f`$, and

```math
 \Pr[f\in Z]\le q^t
 \quad\text{for every linear subspace } Z\text{ of codimension }t
 \text{ in the dual}. \qquad (2)
```

Take all identity columns with zero evaluation. They are independent, so extend them to a basis of the hyperplane among the zero columns, then pad to $M+g$ with more zero columns. On this legal negative any failing receiver has a form taking one on its own target and zero on all its enabled and always-on vectors. At identity position $i$ this form evaluates its new label to exactly $`f_i`$. The zero positions were included. For a one position, adding just that original identity column gives full rank, hence contains a basis. By positive soundness and monotonicity the receiver must pass the enlarged word, forcing evaluation one. Thus $f$ belongs to the image of the receiver's dual on its identity labels, of dimension at most $`r_i`$ for the receiver in question. Union bound proves (1). This step needs one label on each identity bit. Other bits could even enable multiple labels.

For projected spans compare the same negative with an original basis. A map of rank $r$ can distinguish their images only for normals in its dual row space of dimension $r$. Use (2) on the path taken by the basis, coupling the coins as in [the full-image argument](images.md#a-bound-on-the-full-image-path). Here and below estimates with negative exponents in (1) may simply be replaced by the trivial bound one.

## Building legal normals

Identify $f$ with the set of vertices whose bits are one, called active. Each column of $U$ contains a vertex and its immediate predecessors, at most three vertices. Make an undirected graph on the active vertices. Each column containing exactly two active vertices joins them. With all zero-evaluation identities present, any annihilator of the zero columns vanishes off the active set. The remaining equations just equate endpoints of these joins. So a nonempty connected active set in this graph gives exactly the required hyperplane. The number of zero columns is

```math
 2M-|f|-|U^\top f| .
```

Use the same two tree shapes for all copies. In the incoming shape split recursively while the current subtree has at least $16$ leaves. The resulting row groups have sizes $8$ through $15$. In the outgoing shape split while there are at least $2048$ leaves. The column groups have sizes $1024$ through $2047$. Denote the numbers of groups by $R,C$. The **upper** trees stop at the group roots, including these roots. A cell is the rectangle of a row group and a column group. It contains the lower outgoing subtrees on those columns for each of its rows and the lower incoming subtrees on those rows for each of its columns. Its boundary bits are their roots, already assigned by the upper trees. All other bits in the cell are private.

### Upper trees

**Outgoing.** Within each row group and at each outgoing upper node, take all rows active except possibly one hole. At the root choose uniformly among no hole and all single holes, excluding the target position. For each sibling pair choose uniformly among no hole and all single holes across the pair of nodes and all rows of this group. These choices are independent across pairs, roots and groups. An active parent in a row joins an active child in that row, with at least one such child. Some row is active at the parent and both children because at most two rows are excluded. Thus once all active boundary vertices of each cell are connected inside it, induction from the column groups up connects the whole row group, including all its cells.

**Incoming.** For each column group independently, treat its columns as colors. At each incoming upper node record the subset of colors active there. The root is uniform over subsets of size at most four. Given a parent's set $A$, choose the ordered pair of child sets $B,C'$ uniformly among the following possibilities, independently at separate branches conditional on their root sets.

```math
 |B|,|C'|\le4,\qquad |B\cap C'|=1,\qquad A\subseteq B\mathbin{\triangle} C'.
```

A split of $A$ into balanced halves with one fresh common color always works. Each active color continues to exactly one child, joined by that parent's column of $U$. The common color is absent at the parent, so its two children are joined by the corresponding column. Once each row group is connected, induction from the row groups up therefore joins them all and attaches every active upper incoming vertex. These arguments use only columns above the cells.

### Lower trees in a cell

Independently given the upper choices, choose uniformly among assignments satisfying all of the following.

* All active vertices in the cell including active boundary vertices are connected by the joins inside the cell. Use the outgoing nonroot columns of its subtrees and the incoming columns including their roots.
* At most one **lower** outgoing nonleaf is inactive, at most $50$ outgoing leaves are active, and at most $1000$ incoming vertices are active including incoming boundary ones.

Here is the local construction proving existence and the stronger property needed later. A column with active incoming boundary bit is called requested. There are at most four. **For any chosen private bit, there is a set of at most four columns determined before the requests so that if none of these is requested, two legal assignments differ only at that bit.** For an outgoing nonleaf this set may use the outgoing root holes. It never depends on the incoming upper choices.

Start with all outgoing nonleaves active except the prescribed boundary hole, if any. If the chosen bit is a private outgoing nonleaf, turn it off initially. All leaves start off. Choose a hub row with neither hole. For a chosen outgoing leaf also avoid its row when choosing the hub. The active outgoing nonleaves form at most $15+1+2=18$ components, counting the hub. Each component can reach some leaf position by an edge from its active parent. In the row of a chosen nonleaf, removal of that node leaves at most four components in that row. Below it, every remaining child subtree with internal vertices has leaves. The part above it, if present, can use a sibling branch at its parent. A branch separated by a root hole still has its own leaves. Reserve one such leaf column per component in this special row as the set to avoid for requests. These columns are distinct since the leaf parents belong to different components. For a chosen outgoing leaf or incoming vertex, reserve just its column instead. With no chosen bit use no reservations.

Connect each nonhub component to the hub in a different unrequested column. Use its reserved column in the special nonleaf row. Avoid all reservations elsewhere. Other components have at least $512$ available leaf positions before exclusions, even below a root hole. The greedy choices therefore fit. To connect row $i$ to the hub in column $j$, activate both outgoing leaves and in incoming tree $j$ activate both paths from the corresponding leaves up to **but excluding** their least common ancestor. At this ancestor the two children are joined. The paths join down to the outgoing leaves via the crossing columns. All other incoming bits in that column within the cell are zero.

For each requested column, activate the incoming path from its group root to the hub leaf and the corresponding outgoing leaf. With no chosen bit this completes the construction. For an outgoing leaf in a reserved unused column, either value attaches any new active leaf to its parent. For an outgoing nonleaf, turning it back on attaches to its parent or an active internal child. If the parent was a root hole, the children are internal because the subtrees are large. No previous connection between active vertices is lost. For a private incoming bit, choose a descendant leaf, possibly itself. Activate the corresponding outgoing leaf and the path from this incoming leaf up to but excluding the chosen vertex. Either choice for that vertex now works. Its column had no request and no other path. At most $`2\cdot17+4+1`$ outgoing leaves and at most $`(17+4+1)29`$ incoming vertices are used. This proves the local property.

### Column count

The construction gives a connected active set containing the target. The number of outgoing nonleaf holes is at most $`2mC+RC`$, counting even all upper entries as potential holes. There are $`X\le50RC`$ active outgoing leaves. The number $Y$ of active incoming vertices is at most $`(8+1000)RC`$ by the four-color cap at fewer than $2R$ upper nodes per column group. Outgoing nonleaves contribute at most $m(m-1)$ to $`|f|`$. On their $U$ columns there are at most $m$ root evaluations and three more nonzero evaluations per hole, counting the hole and both children. Outgoing leaf columns contribute at most $`m^2`$ to the evaluation weight. Incoming evaluations cost at most $2Y+X$ since each incoming vertex occurs in at most two incoming columns and each outgoing leaf in one. Thus

```math
 |f|+|U^\top f|\le 2m^2+3(2mC+RC)+2X+3Y
 \le (2+6/1024+3127/8192)m^2\lt 3m^2 .
```

This leaves at least $M+g$ zero columns for every allowed $g$ at large orders.

## Why every large system of equations loses probability

Inside the slice $`f(\tau)=1`$ discard the first root bit. A linear subspace of codimension $t$ either misses this slice or still cuts out $t$ independent affine equations there. We prove an exponential upper bound for the probability of satisfying any such system.

**Independent coordinates in the equations.** Mark positions whose columns in the equation matrix are linearly independent. Suppose the sampling can sometimes leave a fair coin at each of several marked positions, changing only that position. More precisely, generate a bounded group of local choices together, conditional on the history so far. If two particular outcomes have probability at least $`\eta`$ each, we may sample them with total probability $`2\eta`$ using a fair bit and sample the residual law otherwise. If those outcomes differ only at the marked position and every future sampling rule is identical between them, defer the fair bit to the end. For $k$ disjoint such opportunities each available with conditional probability at least $`\delta`$ of leaving a fair bit, the chance of satisfying the system is at most

```math
 \mathbb E\,2^{-J}\le(1-\delta/2)^k ,
```

where $J$ counts deferred bits. Conditional on everything else, independence of the corresponding **equation columns** allows at most one assignment. The expectation bound follows by conditioning one step at a time, since a new deferred bit halves the running factor. This argument does not condition on success of the equations. All probabilities below can use fixed positive minima because the local alphabets and the number of choices in a single opportunity are absolutely bounded.

### Systems on upper positions only

For a system of rank $a$ on upper bits, choose $a$ independent positions. At least half lie in one of the two orientations. If outgoing, select one per independent group of root or sibling choices, losing a factor at most $30$. No hole and a hole at the marked bit give the two outcomes. We need only meet upper equations here, so all lower choices can be ignored.

If incoming, work in the upper incoming tree of each column group. Thin the marks so their nodes in any one such tree have mutual distance at least eight, keeping a constant fraction. A radius-seven ball has bounded size and each node has at most $2047$ colors. We describe one opportunity at a marked node $x$ of color $j$.

* If $x$ has a grandparent, condition on that grandparent's set. At its split, send $j$ away from the parent of $x$ if present, balance the remaining load so the parent receives at most two inherited colors, and add a common fresh color different from $j$. At the parent's split use another balanced split with a fresh common color different from $j$. Thus $x$ has at most three colors and neither $x$ nor its sibling has $j$.
* Toggle $j$ at $x$. Both choices are allowed by the parent's rule. If $x$ has children, split the original at most three colors evenly, add a common fresh color different from $j$, and include $j$ in exactly one child **in both outcomes**. No set exceeds four. With $j$ absent at $x$ this is an allowed extra child color. With $j$ present it continues the path.
* For depth one begin with empty root set and use the parent's split and toggle. At depth zero start with the root empty or with just $j$, with the same child choices as above.

Sample the indicated transitions together, including the split at $x$ when present. They leave every label used by later transitions identical in the two outcomes. The sampled regions are disjoint by the spacing. They can be taken from the top down, generating intervening labels normally. Thus a constant fraction of $a$ opportunities gives an exponential bound in $a$.

### Equations involving the cells

Let $b$ be the rank of the columns on private bits. If $`b\lt t/2`$, eliminate those columns. There remain $t-b$ independent upper equations, covered above. Otherwise choose $b$ independent private positions. Keep one per cell, losing at most the fixed number of private positions in a cell. In each column group thin once more to distance at least eight between the corresponding row-group roots in the upper incoming tree. This again loses at most a constant factor, leaving $`k\ge c b`$ marks for an absolute $`c\gt0`$.

Generate the outgoing upper labels first. For each retained cell fix the at most four forbidden colors $F$ of its local construction. Conditional on the incoming grandparent set, the chance that the boundary of this cell avoids $F$ is bounded below by an absolute $`\gamma\gt0`$. Indeed split the grandparent colors evenly and use a fresh common color outside $F$. At the parent there are now at most three colors, of which at most two are forbidden. Send every forbidden color to the sibling. Split the rest so neither child inherits more than two colors, and add a fresh common color outside $F$. All marks are deep enough for these two levels for sufficiently large $n$. These opportunities again use disjoint transitions in top-down order.

After the upper choices, each successful cell independently allows a fair bit with probability at least $`2\eta\gt0`$ from the legal pair of assignments in that cell. The lower bound is uniform because the cell sizes are bounded. With $H$ successful cells the conditional chance of meeting the equations is at most $`(1-\eta)^H`$ by the independent columns. Averaging in the order of the upper opportunities gives $`\mathbb E(1-\eta)^H\le(1-\gamma\eta)^k`$. This controls arbitrary mixtures of upper and private bits. Taking the weaker of the resulting exponential rates proves (2).

## Limit and checks

The argument distinguishes a polynomial number of receivers that each pass every basis from a general circuit that can use the original bits. It also distinguishes adaptive linear images from arbitrary resampling of column labels followed by unrestricted logic. For example a fresh rank-one label test can read a single port by itself. Giving all such answers to an arbitrary decoder removes the observation restriction entirely. The result leaves the [reviewed window reduction](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-bases/review.md) intact and provides no lower bound on all circuits implementing its factor $B(n,g)$.

Run from the repository root with the same pinned Lean environment as [the host check](images.md#coverage).

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-span
python3 -B "$d/cells.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Switches.lean")
```

[The finite controls](cells.py) check fifteen size and overlap cases for local transitions, both toggle values at all $944$ and $1104$ private positions in cells of sizes $`8\times32`$ and $`9\times33`$ with sampled admissible boundaries, and eight sampled positions each at $`8\times1024`$ and $`15\times2047`$. With the column grouping threshold scaled to $32$ leaves per minimum block, the three assembled examples at $m=64,68,96$ have $23548,26626,53697$ zero columns respectively. Direct binary elimination gives deficiency one in each case. These are controls on the construction, with smaller constants for the assembled examples. None enumerates all boundaries.

[Switches.lean](Switches.lean) verifies uniqueness of the free bits under injectivity of their coefficient map and the one-step conditional estimate on finite rational masses. Both axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. [Images.lean](Images.lean) also checks the forced identity values given vanishing and extension. The distribution, connectivity, independent-column selection, mass lower bounds and iteration are hand proofs. Priority and independent review are open.
