# Four rank-five votes at fixed centres

LOCAL · [realization](../../../../../../OBLIGATIONS.md) · [replay](controls.py) · 28 December 2026 UTC

On a finite uncoloured simple undirected subcubic graph, interpret $F$ by a single vertex $r$, varying $r$ for each vote. Use equality, adjacency and $F$ with two reusable names and ordinary quantifiers. Let $b$ count successful marks without clipping. **Even with the earlier rank-four record fixed at every matched vertex, splitting a pair of paths at a degree-three vertex with an edge to spare can change whether $`2b=n`$.** This happens with no simple seven- or eight-cycle on either side. Additional pairs isolate a lateral edge at distance three, coverage at distance four and saturation at distance four.

The [common record](https://github.com/amcnamara/research-complexity/blob/315f4a8bfc2818c5d9633d9d0b3993ed5a604a38/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-split/replacement.md#which-returns-to-keep) is the induced rooted two-ball with true degrees and a **set** of rows. Write $`A,B,C,D`$ for exact layers one through four. From $B$ take those with a neighbour outside $A$. Partition them into $U$ covering all nonleaves of $A$ and $P$ missing at least one such vertex. A row at $`x\in C`$ says for each class whether $x$ touches it and whether $x$ misses a member, then whether $x$ has an edge outside $B$. We use this definition and the direct type calculation. An [independent review](https://github.com/amcnamara/research-complexity/blob/7f5d9ba96ac45f5bcff195d31a95ff7aee554ac7/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-split/review.md) subsequently confirmed bounded replacement at that rank and revision. Its verdict covers rank four only.

## Sentences

Write $`L_i(x)`$ for exact distance $i$ from $F$. For distance at most $i$ start with $F$ and iterate the disjunction of the preceding test and existence of a neighbour satisfying it. Exclude the preceding test for exact distance. Thus $`L_i`$ has rank $i$. With $`H(x)=L_3(x)\land\exists y\,(E(x,y)\land\neg L_2(y))`$, consider

```math
\begin{aligned}
\phi_6 &=(\exists x\, H(x))\land
 \exists x\,(L_2(x)\land\forall y\,(H(y)\to E(x,y))),\\[0pt]
\phi_7 &=\exists x\,(L_3(x)\land\exists y\,(E(x,y)\land L_3(y))),\\[0pt]
\phi_{8c}&=\exists x\,(L_4(x)\land\forall y\,(L_3(y)\to E(x,y))),\\[0pt]
\phi_{8s}&=\exists x\,(L_4(x)\land\forall y\,(E(x,y)\to L_3(y))).
\end{aligned}
```

Inside each unary test shadow the other name. In particular $H$ has rank three and the two tests of depth four in each last line are parallel. Every sentence has rank five. The subscripts are comparison lengths. The sentences can also hold off cycles.

## Paired graphs

Take two copies of one cycle with a pendant path of the indicated length at each site in cyclic order starting at site zero. Length zero means no path. Compare with one cycle of twice the length carrying the pattern twice. Pair by corresponding positions and offsets, marking site zero in the first copy for the fixed-centre test.

| Vote | Pendant lengths | Order | Two copies, successes | Doubled, successes |
|---|---|---:|---:|---:|
| $`\phi_6`$ | 2, 2, 1, 3, 1, 2 | 34 | 12 | 10 |
| $`\phi_7`$ | Seven zeros | 14 | 14 | 0 |
| $`\phi_{8c}`$ | 0, 0, 0, 0, 1, 0, 0, 0 | 18 | 12 | 0 |
| $`\phi_{8s}`$ | 5, 0, 0, 0, 0, 0, 0, 0 | 26 | 16 | 2 |

Both sides cover the same base by the elementary [two-lift construction of Bilu and Linial, p. 5](https://arxiv.org/pdf/math/0312022v3#page=5). In particular the **exact** degree totals, all unmarked neighbour-multiset types to arbitrary depth and all port walks with base numberings agree pointwise. Return tests through one less than the base cycle length agree even on subwalks. A shorter closed walk in the base reduces by retracing. Every return in the doubled graph projects to a return in the two copies. For the last two pairs even the entire induced three-ball with true degrees agrees at every paired mark. Compare two paths of lengths at most three with an optional intervening edge and reverse the second path. These tests have length at most seven.

For lengths seven and eight the third-layer contacts with $B$ agree individually by the same argument through six. For length six the only possible change through six is a traversal of the cycle itself. Thus only marks on the cycle can see a change, at the common endpoint of the two three-step arcs. All six sites are cubic. Around the cycle the sizes of $P$ in order are $`4,3,4,3,4,3`$, counting the two second sites, first vertices on pendant paths of length at least two at neighbouring sites and the second vertex on the mark's own path if it has length at least three. Both arc parents are in $P$. Their joint endpoint and the separate endpoints have identical rows, touching just $P$, missing a member and having an edge to spare. In particular **none** of the disconnected contacts from these six-cycles is exceptional in the [rank-four rule](https://github.com/amcnamara/research-complexity/blob/315f4a8bfc2818c5d9633d9d0b3993ed5a604a38/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-split/shorten.md#what-must-cancel).

In all four comparisons every mark also has at least five live vertices outside its two-ball and a live vertex beyond distance three, by the displayed constructions. Thus the [rank-four support calculation](https://github.com/amcnamara/research-complexity/blob/2086085ed6e667a05002b1e92a001d5284cb2837/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-four/contacts.md#at-least-five-exterior-live-vertices) applies even to the small examples. The common records and actual votes through four agree simultaneously.

## Why the scores differ

**Six.** At site zero on the short cycle the opposite site is the only point of $H$. The four other points of $C$ are leaves. On the doubled cycle the two directions reach different points of $H$, with distinct and disjoint sets of parents in $B$. Thus a *missing* neighbour in a formerly singleton class changes the answer. At every other site of the short cycle there are extra points of $H$ with different parents. At sites one, three and five use the two pendant paths two sites away. At sites two and four use the path at site zero and the second vertex on the path at site three. On the long cycle the two directions always suffice for failure. At distance one out a pendant path, both cycle directions again give distinct parents. At distance two out the two cycle directions have the same parent. At distance three out the attachment site is the only third-layer point. Hence each pattern contributes five successful pendant marks, and only the short cycle adds site zero.

**Seven.** At every short-cycle mark the two points of $C$ are adjacent. On the doubled cycle they are separated. This is the lateral test related to the [earlier seven-step control](https://github.com/amcnamara/research-complexity/blob/89212843e0a9841a2b66a3abf2ad777ecc45bd9f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/boundary.md#a-nonzero-large-support-at-rank-five). We use only ordinary votes on the given graphs, with no signed sum.

**Eight, coverage.** At site zero the only point of $D$ on the short cycle is cubic, with an edge to spare. It covers the two members of $C$. After splitting, both points of $D$ still have edges to spare, and each misses a member of this single row class. At a short-cycle mark only sites two and six fail, since there the pendant leaf is also in $C$. Marking the leaf gives two third-layer sites with no common fourth-layer neighbour. The doubled cycle never supplies a common neighbour.

**Eight, saturation.** At site zero, $C$ has three members of the same row, two on the cycle and one on the path. Neither version has any fourth-layer point covering this class. In the short version the opposite site uses up its two edges reaching $C$, while the path continues past distance four. At other sites on the short cycle only the mark opposite the attachment fails. On the long cycle no cycle mark succeeds. On either graph a pendant mark succeeds just at offset one, when the pendant tip is at distance four. From a more distant pendant mark a fourth-layer cycle point has a continuation or is the attachment with both cycle neighbours outside $C$.

## Exact half and arbitrary fixed caps

Choose any number of isolates, independently of any desired cap on counts of rooted ball types. Add them to both sides. Add enough identical copies of **each** varying component to both sides to meet all the chosen finite caps. Any type that might otherwise have different counts now has at least its cap in both graphs. Other types have equal counts. The padding can be taken large enough to have at least 47 live vertices. It leaves the changed marks and exact score difference intact, since each displayed vote depends only on the component of its mark.

On the side with two copies, increase $`2b-n`$ to at least two using components with every mark successful. Use an eight-vertex path for the first test, a seven-cycle for the second and an eight-cycle for either last test. Every mark on the path has exactly one direction with at least four edges available. Now subtract the entire positive surplus using disjoint paths of orders two and three, all of whose marks fail. Every integer at least two is a sum of twos and threes. Make **identical** additions on the other side. Thus exactly one side balances, with matched order, exact degree totals and the prescribed isolates. The number of all-success components can grow arbitrarily. This distinguishes votes and balance on supplied graphs. It does not distinguish the existential spectrum at a common size, or force any particular construction of a replacement to break these contacts.

Run `python3 -B controls.py` from this directory. The script checks local bijectivity, induced balls, the rank-four rows and full ordinary types by neighbour and distinct non-neighbour sets, using a common type dictionary at each paired mark. It compares the four counts above, and repeats after common padding with cap two and isolate counts 0, 1, 2, 3 and 8. All 2,824 pairs agreed through rank four. At zero isolates the four padded comparisons gave 100 against 98 at order 200, 35 against 21 at 70, 56 against 44 at 112 and 76 against 62 at 152.
