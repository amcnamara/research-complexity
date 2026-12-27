# What sparse balance spectra force across a cut

LOCAL · consequence of the [histogram rule](radius.md) for [realization](../../../../../../OBLIGATIONS.md) · candidate hand proof

Fix one two-name sentence as in (1), with rank bound $`q\ge2`$. Let $S$ be the **whole** set of positive sizes with a balanced simple subcubic graph. Use $K$ and $`V_j`$ from that rule. The live part of a graph is the induced graph on its $M$ nonisolated vertices.

**Consequences for every witness.**

1. Suppose $S$ contains no infinite arithmetic progression of positive step. At every balanced size $`n\ge2K`$ there are one or two isolates. The live part has at most that many components. Each of their diameters is $`O_q(n\log\log n/\log n)`$ as $n$ grows.
2. Suppose further that for each fixed $`d\gt0`$ only finitely many pairs $`s,s+d`$ belong to $S$. Then every sufficiently large witness has a connected live part. For each fixed $k$ the smaller side of **every** cut with at most $k$ crossing edges has size bounded in terms of $`\theta,k`$ alone. The proof of this last bound need not give a computable threshold.

Thus the conclusions apply if the entire spectrum is contained in $`\{Cz^2:z\ge1\}`$ for a fixed positive integer $C$, since gaps between successive such squares diverge. They require no knowledge of how a square might be encoded. A guarantee only on selected input sizes would not suffice.

## The signed sum on components

For $`n\ge2K`$ a balanced graph has $`M\ge K`$. Disjoint copies preserve the capped isolate data if the isolate count is zero or at least three. Then all copies together stay balanced by (1). This would give all positive multiples of $n$, as in the earlier [isolate split](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/boundary.md).

Fix an isolate count $`i\in\{1,2\}`$ occurring in such a witness. Freeze the large-regime scores at that count. Every isolate has the same bit $`e_i`$. Give a live vertex weight $+1$ if its local bit differs from $`e_i`$ and $-1$ otherwise. For **any** finite simple subcubic graph $H$ without isolates, sum these weights over the rooted types in $H$ and call the result $`Q_i(H)`$. Even tiny components are scored under the frozen rule, as if put into a large live part with $i$ isolates. Every type used this way can occur there by padding with disjoint edges. We have

```math
Q_i(H\sqcup J)=Q_i(H)+Q_i(J),\qquad
H\sqcup iP_1\text{ is balanced }\ \Longleftrightarrow\ Q_i(H)=i\quad (|H|\ge K).
```

The equivalence follows by counting vertices opposite the isolates. Additivity requires no lower bound on the sizes.

**Strict positivity.** For every nonempty such $J$, $`Q_i(J)\ge1`$. A zero sum could be adjoined to the original live witness any number of times, giving a forbidden progression. If $`Q_i(J)=-d\lt0`$, take $i$ copies of $J$ together with $d$ copies of the original live part, adding **no** isolates to this collection. Their frozen sum is zero. This proves positivity and the component bound.

When $i=2$, a disconnected live witness has two components of weight one. Let $D$ be the set of sizes of all connected simple subcubic graphs without isolates of frozen weight one. If $D$ were infinite, choose two distinct members $`a\lt b`$. For every sufficiently large $`z\in D`$, both $`a+z+2`$ and $`b+z+2`$ would be in $S$. Under the fixed-difference hypothesis this is impossible. Hence disconnected examples occur at bounded sizes. For $i=1$ the component bound already gives connectedness.

## Bounded scores on both sides

Split the live part $H$ into $X,Y$ with $`t\le k`$ crossing edges. Let $`c(X)`$ sum the weights at roots of $X$ **in the original graph**, and similarly for $Y$. Then

```math
 -2kV_{q-1}\le c(X)\le i+2kV_{q-1}. \qquad (5)
```

Delete the crossing edges and remove the newly isolated vertices of $X$. The remaining graph has frozen sum nonnegative, even if empty. Only roots within internal distance $`q-1`$ of an endpoint in $X$ can see a change. Indeed a path to the opposite side must first reach such an endpoint and then cross. Newly isolated vertices are endpoints and deleting them after the cut cannot affect the others. At most $`kV_{q-1}`$ roots each change by at most two, using zero for removed roots. This proves the lower bound. Apply it also to $Y$ and use $`c(X)+c(Y)=i`$.

### Exactly what a join must retain

Order the crossing edges, orienting each from $X$ to $Y$. On each side retain the induced subgraph on the union of its **internal** radius-$`2q`$ balls about its endpoints, with the ordered endpoint tuple, including repetitions. The record is the two rooted isomorphism types with these tuples, $t$ and $`c(X)`$, for fixed $i$. No global vertex names remain.

If two such records agree, pair the first left side and the second right side by the numbered edges, using disjoint vertex sets. The patterns of equalities within the endpoint tuples agree, hence no duplicate edges arise. Endpoint incidences and degrees are preserved. There are no new isolates. Every vertex has its original induced radius-$`q`$ ball up to rooted isomorphism.

To see the last claim, a root farther than $`q-1`$ internally from every endpoint on its side cannot see a crossing. For a closer root, a path of length at most $q$ before its first crossing stays within internal distance $`2q-1`$ of some endpoint. Each subsequent segment starts at an endpoint. Thus the two recorded neighbourhoods together with the crossing edges determine every such path and **all** edges induced on the reached vertices. This applies to paths that cross more than once. On the retained root's own side use the identity, and on the other use the tuple isomorphism. The frozen sum in the join is $`c(X)+i-c(X)=i`$. With $i$ isolates restored it is balanced whenever the new live size reaches $K$.

For fixed $`q,k,i`$ put $`A=kV_{2q}`$. The number of records is bounded by

```math
 P_q(k)=(k+1)(3+4kV_{q-1})(A+1)^{2(3A+k+1)}. \qquad (6)
```

Use up to $A$ local indices per side, one size entry, three padded neighbour indices per vertex and at most $k$ tuple indices. Include $t$ and use (5) for the remaining factor. This gives $`O_q((k+1)\log(k+2))`$ bits. No efficient test for which records occur is assumed.

### A consequence across different witnesses

Under the fixed-difference hypothesis, suppose both side sizes could tend to infinity for fixed $k$. Pass to one isolate count and one record, by finiteness. Choose two left sides of different sizes from that sequence. Each joins to every sufficiently large right side of the sequence, giving infinitely many pairs in $S$ of the same positive difference. This contradiction bounds the smaller side. Returning the isolates adds at most two vertices. The finite initial segment $`n\lt2K`$ is harmless.

In particular if a separator of at most $k$ vertices leaves two sets with no edges between them, put the separator on the first side. There are at most $`3k`$ crossing edges. Thus one of the two separated sets has bounded size. This is unbreakability for each fixed separator order.

## A quantitative argument within one witness

Assume only the absence of infinite progressions. Take a live component of diameter $D$ and form distance layers from one end of a diameter path. For $`0\le j\lt D`$ let $`X_j`$ consist of the first layers through $j$, with the rest of the live graph on the right, including other components. Only edges between layers $j$ and $`j+1`$ cross. The sum of all crossing counts is at most $`3M/2`$. At least $`D/2`$ cuts therefore have at most $`k=\lceil3M/D\rceil`$ crossing edges.

Two such cuts at $`j\lt l`$ having the same record and $`l-j\ge2q+2`$ are impossible. Otherwise let $`Z=X_l\setminus X_j`$. Keep the prefix through $j$ and suffix after $l$, and insert $u$ copies of $Z$ in order, for any $`u\ge1`$. At each new join use the numbered edges of the common record. In particular the last layer of one copy supplies the left tuple and the first layer of the next supplies the right tuple.

On the strip side of each end, the entire recorded radius-$`2q`$ neighbourhood fits inside $Z$, since the two endpoint layers there differ by at least $`2q+1`$. Give successive copies layer indices shifted by multiples of $`l-j`$, and shift the suffix accordingly. Each edge changes layer by at most one in that component's chain. No radius-$`q`$ ball can reach both ends of the same strip. The join proof therefore preserves the type at each retained or copied vertex. The sum on one copy of $Z$ is $`c(X_l)-c(X_j)=0`$. Restoring the original isolates gives a balanced graph of size $`n+(u-1)|Z|`$ for every $u$, with $`|Z|\gt0`$.

Consequently each record occurs among these cuts at most $`2q+2`$ times, and

```math
 D\le 2(2q+2)P_q(\lceil3M/D\rceil). \qquad (7)
```

For $`D\le\sqrt M`$ the claimed asymptotic estimate follows immediately. Otherwise (6) and (7) give $`\log M\le O_q(k\log(k+2))`$. If $`k\ge\log M`$ the desired bound already follows from $`k\le4M/D`$. In the other case $`\log(k+2)=O(\log\log M)`$ and the same inequality for $k$ gives $`D=O_q(M\log\log M/\log M)`$. Here $`M=n-i`$.

## Formal coverage

[Cut arithmetic](Cuts.lean) checks the following implications with the pinned Lean 4.19.0 toolchain. From the repository root run

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 --stdin) < "$here/Cuts.lean"
python3 -B "$here/seams.py"
```

In `LocalCuts`, `gapsExcludeProgression` derives the weaker hypothesis from the stronger one. `Weights.positive` proves strict positivity for any collection of attainable pairs of size and signed sum containing the empty pair and closed under addition, given one large base pair with positive target, acceptance above the cutoff at that target, and no infinite progression. `singleRecord` and `finiteRecords` prove the size bound from the fixed-difference hypothesis and the rule permitting all sufficiently large joins within each record. Fix $i$ when instantiating the list, then take the maximum over the two possibilities. Printed axioms were subsets of `propext`, `Quot.sound` and `Classical.choice`. The graph interpretation, bound (5), joint neighbourhoods, counting of records and diameter argument remain hand proofs.

## Controls, reuse and limits

Run `python3 -B seams.py` here with the [same pinned prerequisite](verification.md). These are finite checks of the mechanism.

* For a path of 56 spine vertices attach one leaf at each spine vertex, an extra leaf at the first and one isolate. The sentence accepts precisely leaves. Test that the neighbours of the mark form a singleton by existence and pairwise equality, defining adjacency to the mark by rebinding the other variable. This uses rank three. Along the spine each interior cut well away from both ends has the same record, with left sum one. For three pairs of such cuts the script installs one, two, three and seven copies of the intervening section. All 2,394 rooted radius-three balls across 12 graphs agreed with their originals and balance persisted. This family really does contain progressions.
* Each side of a second test is two disjoint edges with one crossing per endpoint. The four **individual** endpoint views on a side agree, but changing the matching across the cut can give two four-cycles or one eight-cycle. A rank-four sentence tests for two distinct points at distance exactly two from the mark. Using three copies and twelve additional disjoint edges on each side of the comparison gives zero versus 24 successes at size 48. The joint endpoint record distinguishes the joins.

[REALIZE's published interface](https://github.com/amcnamara/research-complexity/blob/405dc65b055a6f8c698e735b889aa1c94b793ae0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize/obstructions.md) agrees with (2). That work already gives the general Hanf subtraction observation and a distinct failure of pairwise incidence. The [earlier switch](https://github.com/amcnamara/research-complexity/blob/f7531c6fe49f247d65cfa2838e578a4c18265f39/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-connected/switches.md) relies on a nonbridge outside short cycles. The record here permits arbitrary internal overlap and retains the signed sum across all crossing edges. The [vertex deletion work](https://github.com/amcnamara/research-complexity/blob/9ed5d5bad5f7fce282ec3e9c4e947e3edb7df12d/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-cuts/finite.md) imposes connectivity as a promise in a different minority problem.

Compare [Lokshtanov, Ramanujan, Saurabh and Zehavi, Theorem 1 and section 2.5](https://arxiv.org/pdf/1802.01453#page=2) ([ICALP 2018](https://doi.org/10.4230/LIPIcs.ICALP.2018.135)) for unbreakability and finite equivalence under gluing. They address model checking a CMSO sentence on a given graph. Here exact half is external and we derive the bounded range of a signed sum from a restriction on the whole spectrum. There is no invocation of their algorithm or claim of effective representatives. The [2026 noncomputability result](https://doi.org/10.4230/LIPIcs.ESA.2026.91) concerns the general CMSO reduction. I draw no threshold conclusion here from it. The [search](sources.md) was supplemented with bounded cuts, diameter, unbreakability and boundaried graphs. The local citation graph found citing items for arXiv 1802.01453 but no reference list or match to the ICALP DOI. Priority is unresolved.

The [specific one-isolate square construction](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) already has a connected live part. [WIDTH](https://github.com/amcnamara/research-complexity/blob/34b4e349b1fab01a12cef41b51733c407165734f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width/rows.md) studies that particular geometry. The statements here apply to any encoding with the stated spectral restrictions. Easy scaled squares also satisfy them. They constrain realization, supply no obstruction to arithmetic recognition and do not establish the cost of decision from size alone. Independent review remains open.
