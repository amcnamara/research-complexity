# One fixed edge per data bit across all enabled prefixes

**Confirmed.** For every integer $`u\ge2`$, $`j\ge1`$, $`L=\lceil\sqrt j\rceil`$ and $`v\ge80Lu`$, the required simultaneous projections exist. They use zero gates and are exact on every input. With $`\mathrm{HC}_a`$ denoting a clique of order $`\lceil a/2\rceil`$ on $a$ labelled vertices, one sequence satisfies

```math
|G_i|=C+\sum_{q=0}^{j-1}|x_q|+i,\qquad
\mathrm{HC}_v(G_i)=\bigvee_{q=0}^{i}\mathrm{HC}_u(x_q)
\quad (0\le i\lt j).
```

The data positions and $C$ are fixed across stages. The nonisolated vertices lie in the specified multipartite core and joined clique.

**Scope.** I verified the 15 default pin hashes for `sim-band-interior` at `b4568f3ae41cb877f97d1876fcbdb9859b3e0bb2` using `git show`. This verdict covers [placement.md, (12)–(13)](https://github.com/amcnamara/research-complexity/blob/b4568f3ae41cb877f97d1876fcbdb9859b3e0bb2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior/placement.md) and the dependencies of that placement, including the host size, edge inventory and simultaneous changes. It excludes rank transfers, subsequent padding arguments and later extensions.

**Prior exposure.** I had checked related placements, padding and HC transfers through `sim-check-widths` and had seen material by Kardeş and Cslib Frontier on compatibility and packing. I may have encountered related hints in earlier reading or searches. I had not deliberately verified this exact sequence. My exposure and first test were frozen before disclosure or deferred reading. I tried to combine incomplete enabled copies with each other and with complete disabled copies, then tested a unique first accepting stage, holes, repeated vertex roles, the smallest orders and both parities.

## What one transversal can require

Use zero-based indices. Fix an injection $`q\mapsto (a_q,d_q)`$ into $`\{0,\ldots,L-1\}^2`$, for example quotient and remainder modulo $L$. A cell outside the image has zero enable and zero data. Write $`k=\lceil u/2\rceil`$, $`B=\lceil v/2\rceil`$.

Track the **positions required by a choice of one vertex in each core part**, before assigning any data values. Temporarily treat even the first enable as a named position $`e_0`$. For every choice passing the fixed constraints, the full list of required nonconstant or enable positions has the form

```math
\{e_q\}\ \cup\space
\{(q,x,y): x,y\in S,\ x\lt y\},
\qquad
q\in\{0,\ldots,j-1\},\quad S\subseteq\{0,\ldots,u-1\},\quad |S|=k.
```

Every such list occurs.

* There are no edges within a part. Two selector parts choose a row $a$ and a column $d$. Their edge is the enable of the corresponding cell. A hole loses this edge regardless of the other choices.
* Each name $x$ has a left and a right part. Each has one zero record. Its one records carry respectively a row or a column. A left one must match $a$, a right one must match $d$, and the two records for $x$ must agree on membership. Consequently there is one set $S$ of names. A name cannot occur twice in this count. The binary count records below force $`|S|=k`$.
* For $`x\lt y`$ the left one at $`(x,a)`$ paired with the right one at $`(y,d)`$ requires exactly $`x_q(x,y)`$ at the selected cell. If either name is absent, this pair of one records is absent. The reverse pairing between left $y$ and right $x$ is constant. The equal-name pairs enforce agreement and carry no data.
* Conversely choose the selectors of $q$ and the indicated one or zero records for $S$. They pass all fixed comparisons and extend through the counter. The only remaining requirements are exactly the displayed positions.

The position argument works for every combination of the input graphs, even when different cells have complementary sets of missing edges. With $`e_q=[q\le i]`$ fixed separately at each stage, a transversal exists precisely when an enabled graph has all edges on some $k$ distinct names. In particular, for $`u=2`$ the list consists solely of $`e_q`$. Its single data edge still occurs in the graph inventory.

## Exact count with only linearly many records

Let $`p=\lceil\log_2 u\rceil`$ and $`P=2^p`$. Use one membership wire per name and pad to $P$ leaves by constants zero. At level $`1\le h\le p`$ each pair of $h$-bit words is added by $h$ full adders, starting with carry zero and retaining the last carry. Each adder is an independent part, with one vertex per legal triple of inputs recording its sum and carry. There are at most eight. The adder is a description of constant adjacencies, so no addition gate is evaluated on a graph input.

Give different internal wires different names, using the same name whenever an output feeds a later record. Remove records inconsistent with constants or the prescribed root word for $k$. Between different parts reject incompatible assignments to any common wire. The two membership parts for a name and the adder consuming that name all refer to the same bit. Pairwise consistency suffices because every occurrence of a given wire then has the same value.

For input bits $`a_r,b_r`$, carry $`c_r`$ and output $`s_r`$, each record obeys

```math
a_r+b_r+c_r=s_r+2c_{r+1}.
```

Weight by $`2^r`$ and sum. Internal carries cancel, and $`c_0=0`$ leaves the sum of the two words in the output including its final carry. Induction gives the membership count at the root with no overflow, since a subtree of $`2^h`$ leaves has $`h+1`$ output bits. Conversely every membership word determines legal triples throughout the unfiltered tree. If its count is $k$, uniqueness of the fixed-width binary expansion means none of its chosen records is removed. This also proves every adder part is nonempty, by taking any $k$ names.

For $`A_p`$ adder parts the recurrence $`A_0=0`$, $`A_p=2A_{p-1}+p`$ gives

```math
A_p=\sum_{h=1}^p hP/2^h=2P-p-2\lt4u .
```

## Host vertices and edge weights

The $b$ parts comprise two selectors, two membership parts per name and one part per adder. If $z$ is the number of core vertices, the exact part count and an upper bound on $z$ are

```math
\begin{aligned}
b &= 2+2u+A_p,\\[0pt]
2\le b\le z &\le 2L+2u(1+L)+8A_p\\[0pt]
&\le 3Lu+2Lu+32Lu\le 40Lu\le v/2 .
\end{aligned}
```

Here $`2L\le Lu`$ and $`u\le Lu`$. Put $`J=B-b`$. Then $`J\ge0`$ and $`z\le\lfloor v/2\rfloor`$ gives $`z+J\le v`$, including odd $v$. Add a clique on $J$ vertices, join it completely to the core and isolate all $`v-z-J`$ remaining vertices. Because $`B\ge2`$, a clique reaching $B$ avoids every isolate. It takes at most one vertex per core part and at most $J$ joined vertices. Equality forces a transversal and all $J$ joined vertices. The converse follows from the complete join.

The position map in (13) is injective even for **undirected** edges. The two part tags recover the left and right endpoints in that order. They recover $x$, $y$, the row and the column, hence the unique copy $q$. Different-name left and right records have no conflicting fixed wire values, so no data position is lost to a constant consistency test. In particular even a diagonal cell uses distinct selector parts and distinct endpoint parts. No selector edge can be a data edge.

Let $F$ be the number of constant one edges in the core with all enable positions temporarily excluded and with no data edges counted. At stage zero exactly one enable is high. Thus a valid choice of offset is

```math
C=F+1+zJ+\binom J2.
```

Every one of the $`j\binom u2`$ data coordinates contributes once, even in disabled copies. The only change from $i$ to $`i+1\lt j`$ is that $`e_{i+1}`$ becomes one. The stage parameter is fixed in the projection and is never computed from input bits. Every host coordinate is a wire, zero or one. The same data wires feed all stages using free fan-out and zero gates. For a fixed input the data edges never move, and the enable edges form a nested sequence. When $`j=1`$ there is no transition to check.

The selector comparisons alone force common row and column values on all selected one records. One may also forbid pairs of different row labels on two left ones and pairs of different column labels on two right ones. Restoring all those same-side edges changes $F$ by exactly $`2\binom u2 L(L-1)`$. Each added pair already conflicts with at least one required selector edge. This distinction changes neither transversal requirements nor increments. I tested both conventions.

## Adverse examples and verification

**Mixing copies.** Use $`u=5`$, $`j=4`$, a row-major grid and stage one. The two enabled graphs have edges only among the first three names. Graph zero lacks just $`\{1,2\}`$ there, graph one lacks just $`\{0,1\}`$. Both disabled graphs are complete. Each enabled graph falls one edge short of a triangle. Starting with cell zero, changing only the right choice for name two to column one would obtain the missing edge from graph one. Changing only the left choice for name one to row one instead borrows it from disabled graph two. In both attempts the data and enable requirements pass but a fixed selector comparison fails. A disabled graph on its own loses the selector edge. The argument by required positions handles arbitrary mixtures.

[labels.py](labels.py) constructs every core edge position and identifies its label. [selector_edges.py](selector_edges.py) repeats the checks with all same-side cross edges present. Each run used all $`2\le u\le10`$ and $`j\in\{1,2,3,4,5,8,9,10\}`$. For each membership word, follow the prescribed local records and check that precisely words of weight $k$ extend. For every extending word and grid cell compare the full set of required labels with the displayed list, or check rejection at a hole. No graph decision procedure is used.

| Check per convention | Passed |
| --- | ---: |
| Layouts | 72 |
| Unordered core positions | 466,910 |
| Membership words | 16,352 |
| Occupied cell and set pairs | 22,008 |
| Unused cell and set pairs | 7,336 |
| Stage edge inventories | 7,068 |
| Prescribed activation checks | 41,256 |
| Blocked mixtures | 2 |

The stage tests use host orders $`80Lu`$ and $`80Lu+1`$. They compare whole core edge sets and count the constant joined edges separately. Inputs include empty, full and alternating patterns. For $`k\ge2`$ they place a unique first accepting graph at each possible index by using a fixed $k$-set, deleting one required pair in each earlier graph and keeping all later graphs complete. At $`k=1`$ the empty data requirement passes exactly when the cell is enabled.

The [pinned Python tests](https://github.com/amcnamara/research-complexity/blob/b4568f3ae41cb877f97d1876fcbdb9859b3e0bb2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior/placement.py) reproduced 32,764 count trees, 14,040 dimension checks and the four ablation counts 2,072, 2,072, 2,465 and 2,465. These are checks of finite relations. The quantified conclusion uses the proof above.

**Formal coverage.** [Cells.lean](Cells.lean) proves the selector and membership equivalence for arbitrary enable masks on an injectively labelled grid, position injectivity with ordered part tags, full slot coverage, weight and a single fresh insertion under disjointness assumptions. [Counter.lean](Counter.lean) proves the carry-chain identity and extension, binary uniqueness and the equivalence of the count condition with realizability of a prescribed root word. The [pinned Placement.lean](https://github.com/amcnamara/research-complexity/blob/b4568f3ae41cb877f97d1876fcbdb9859b3e0bb2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior/Placement.lean) covers the individual adder identity, number of adders, host fit and the pair test. All 15 declarations passed Lean 4.19.0 with trust zero and warnings fatal. Their axiom lists use only subsets of `propext`, `Classical.choice` and `Quot.sound`. Instantiating the abstract slots by the full undirected graph, interpreting wire consistency as the count relation, and combining the size and disjointness checks remain hand arguments.

## Replay and attribution

Run from the repository root. The [Lean runner](check-lean.sh) uses a built project with Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Here that is the sibling project.

```sh
tickets=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets
rev=b4568f3ae41cb877f97d1876fcbdb9859b3e0bb2
git show "$rev:$tickets/sim-band-interior/placement.py" | python3 -B -
python3 -B "$tickets/sim-check-enabled/labels.py"
python3 -B "$tickets/sim-check-enabled/selector_edges.py"
sh "$tickets/sim-check-enabled/check-lean.sh" ../math
```

I inspected the [earlier ballot placement](https://github.com/amcnamara/research-complexity/blob/ee229cfda766d6b5f10630000506730fa223fc6d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local/windows.md#a-graph-for-many-ballots-with-one-edge-per-data-bit) at the revision cited in the pin. Its separate part for each data bit would already cost quadratically many parts in $u$ for a native graph. The construction here puts the two vertex names at opposite ends of a single edge. Counting selected names then costs only linearly many adder records.

[Sheshadri v2, Lemma 18, p. 31](https://arxiv.org/pdf/2608.07611v2#page=31) places disjoint copies of a growing increasing test with polynomial circuit size and polylogarithmic input length relative to graph order. Those hypotheses are unavailable in general here. The local indexed copy of [Thompson, 13 December 2026, Lemma 6, p. 4](https://zenodo.org/records/25165298/files/Negation_Bounds_for_CLIQUE_via_Edge_Packing.pdf#page=4) uses two selectors for a disjunction of clique inputs and explicitly permits repeated variable labels. The [Cslib Frontier packing specification](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/PackedNegations.lean#L67-L72) also permits repeats. These specifications alone do not supply a fixed single occurrence for each data edge and the resulting weight formula.

I searched programs, history and public semantic matches for data edge placements, disjoint copies, monotone projection and clique packing. I checked title matches, references and citations for Sheshadri and Kardeş using both arXiv and DOI identifiers and for Thompson using the version and concept identifiers. Coverage included S2AG CS v2 dated 2026-11-10 with citing years from 2020, arXiv 316 through 2026-12-25 and the July 2026 Crossref to arXiv snapshot. The local history and some vectors were stale. The S2AG entry returned for Sheshadri had an unrelated title, so I excluded its neighbors and checked the 16 December v2 PDF directly. Kardeş and Thompson lacked resolved S2AG entries. The live Thompson PDF was unavailable and my comparison uses the indexed primary text. Priority remains open.

**Decision for `partition`.** Accept this simultaneous placement at the stated dimensions. I found no failed premise. A downstream use must separately establish its own hypotheses. This verdict certifies only the placement.
