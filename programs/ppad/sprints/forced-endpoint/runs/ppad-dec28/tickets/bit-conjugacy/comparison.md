# Which choice of wiring or order is shared?

**SYMMETRY · scope and comparisons.** [The universal cap](conjugacy.md) fixes one change of names before choosing the pair. [The order counterexample](orders.md) gives two presentations of the same graph, allowing the order to be chosen separately for each presentation. The following converse for a class of unary pairs chooses the change of names after fixing the pair.

## Removing copy constraints when a phase separates the tests

Suppose each proposal row is constant or a literal, the source is valid, and some coordinate $d$ other than colour is zero throughout $`U=\mathrm{Fix}(PS)`$ and one throughout $`W=\mathrm{Fix}(SP)`$. No colour promise is needed. There is a zero- and colour-preserving involution of locality at most four that takes **both** sets to coordinate faces. Hence the endpoint predicate excluding zero has residual width at most eight in **every** order after this change of names. The exact conjugated proposals have locality at most sixteen.

To see this, each of the two systems of equations consists of pins and relations $`x_i\oplus x_j=e`$ for constant bits $e$. Both systems are consistent by the source edge. In each system separately, propagate pins along the relations. In any unpinned component choose a root, choosing the colour coordinate if present. Every member equals the root bit plus a fixed offset modulo two. Every choice of the root is possible, since toggling the entire unpinned component preserves the equations.

Use the rule for $U$ when $`x_d=0`$ and the rule for $W$ when $`x_d=1`$. A pinned bit or root stays as it is. At each nonroot of an unpinned component XOR in its root. A row uses at most its own bit, the phase, and one possible root for each phase. The phase is pinned in both descriptions. Thus the second application uses the same rule and unchanged roots, giving an involution on the entire cube. No fixed offsets are added, so the origin stays fixed. Colour is pinned or a root.

The transformed equations pin the previously pinned bits and the offsets of all nonroots. All root bits are free. The two images are disjoint by phase and the distinguished zero must still be removed. Tracking compatibility with each face and with the single zero word takes three flags in any order. On a tree over any field the same indicator is the sum of two products of unary pins minus one point indicator, so bond dimension three suffices on any tree by propagating the term index. For an ordered scan in a **chosen** order, normalizing just $W$ already suffices at relabelling locality three. Leave the other phase unchanged and group each free component of $U$ together. Check its root value against its offsets with one remembered bit, alongside the three flags. This gives at most sixteen states.

This is a conditional structural statement about a supplied phase. To price the construction, compose the unary rows by following one name twice. The two systems each have at most $m$ equations and component traversal needs linear many indexed word operations including consistency checks. One can also use polynomially many sequential scans. Print the two rules and the new tables as in [the cap calculation](conjugacy.md), using at most $`4\cdot 1\cdot 4`$ names per rewritten row, at total $`O(m\log(m+1))`$ bits for fixed caps. This gives no unchanged-cap claim in general. A pair with an internal vertex or a loop cannot satisfy the phase hypothesis.

[Faces.lean](Faces.lean) checks a supplied pair of representative rules with unchanged roots. It proves preservation of zero and any designated unchanged bit, involutivity and the exact equivalence from a layer of pins and signed copies to a layer of pins. The extraction from unary equations and the width and time bounds are hand proofs. Run from the root.

```sh
p=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-conjugacy
(cd lean && "$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true "../$p/Faces.lean")
```

Lean 4.19.0 reports `propext` and `Quot.sound` for origin and involution, and `propext` for the fixed-bit and layer equivalences.

### Application to the concurrent WIDTH control

[WIDTH at its first published revision](https://github.com/amcnamara/research-complexity/blob/765b3e12a8ce6266c588da40b6cbd50809ba5f18/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/width.md) gives two layers with the same centre register $a$. Its phase is $t$. At edge $`e=(i,j)`$ the predecessor writes $`a_i`$ and the successor writes $`a_j`$ into $`z_e`$. Both preserve $a$ and ignore input copies. In this case the three-input involution

```math
z_e\longmapsto z_e\oplus t a_j
```

leaves the predecessor unchanged and replaces every successor copy by zero. Other bits are untouched. Both proposals stay unary. Group copies by their tail centres to obtain constant ordered width. This preserves the renamed graph exactly while changing the endpoint support in the original coordinates. WIDTH's lower bound allows arbitrary trees on the original labelled support, so there is no conflict. [The replay](orders.py) checks this rewrite on a directed triangle.

The unary red bound and the use of incompatible source and sink copy tests overlap directly with WIDTH. I found that published record after testing the two-register construction. The distinguishing point here is a costed conjugation from an easy presentation of the **same** graph and its converse on phase-separated unary pairs. [TENSOR's common tree test](https://github.com/amcnamara/research-complexity/blob/b895100b6fab00e7692619db3c9d92bd36090fbc/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-common-trees/matching.md) uses leaves for the printed description bits and quantifies over all completions. Our vertex orders say nothing against that claim. Neither comparison is an independent review.

### The selector example on both colours

The [second WIDTH construction](https://github.com/amcnamara/research-complexity/blob/04106c903d0859e1dc4d8dc566244ee858b9d841/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/selectors.md) appeared during delivery. There even the individual layers have expensive labelled supports. Yet a four-input involution makes each single-word support a union of at most three disjoint coordinate faces. This comparison changes the cap from two to at most eight and allows the phase to be used at every edge.

Use that construction's notation. For $`e=(i,j)`$ put $`L=\neg d_e\land a_i`$, $`R=d_e\land a_j`$ and $`M(d_e,a_i,a_j)=L\lor R`$. In both directions keep all controls and data, changing only

```math
(z_e,f_e,g_e)\longmapsto (z_e\oplus M,\ f_e\oplus (t\land L),\ g_e\oplus (t\land R)).
```

The masks use only unchanged coordinates and vanish at the origin. This proves involutivity and preservation of source and colour. On the original successor the phase becomes one, data and selectors stay put, $`z_e`$ is copied and the two auxiliary outputs are $L,R$. Thus the conjugated successor copies $`z_e`$ and zeros both auxiliaries. On predecessor output the phase is zero and both auxiliaries are zero. In the new predecessor the only changed rule is

```math
z'_e=\big((f_e\oplus(t\land L))\lor(g_e\oplus(t\land R))\big)\oplus M(h_i\land d_e,h_i\land a_i,h_j\land a_j).
```

This uses at most the eight names $`f_e,g_e,t,d_e,a_i,a_j,h_i,h_j`$. The overall cost is still $`O(m\log(m+1))`$ printed bits by fixed-slot accounting. There is one phase occurrence per edge in these predecessor rows and two per edge in the involution. A bound requiring constant total input occurrence would need a separate argument.

On a mutual pair the parent equations force all enables equal, and all transformed auxiliaries vanish. With enables on, both words have the same arbitrary data and selectors. In the predecessor row the two copies of $M$ cancel, forcing every $`z_e`$ to zero. The phase goes from zero to one and both colours are $b$. With enables off, predecessor gating forces zero data and selectors, so all $`z_e`$ vanish as well. This gives only the distinguished edge from zero. Conversely substitution verifies every displayed choice.

Enabled tails and heads each form a face, and together form a single face with phase free. At most two disabled points are added, with zero omitted for the allowed predicate. This gives at most eight residuals in any vertex order, and at most three product terms on any tree. The edge predicate itself is a disjoint sum of a point and a product of pins and equalities between corresponding bits of the two words. Group each corresponding pair to get constant width. These descriptions also give smooth decomposable circuits with $`O(m)`$ gates by taking disjoint products over groups and summing across the same scope. For the uniform law on any one of these supports, use uniform assignments within each term with mixture weights proportional to term cardinalities. All counts need $`O(m)`$ bits. No approximation is needed. Replacing labelled variables by functions of overlapping groups need not preserve decomposability when going back.

[The same Lean file](Faces.lean) checks the involution, both rewritten proposals on one edge and enabled cancellation, treating new parent enables as parameters. The `SelectorCell` predecessor theorem uses no axioms and the other three report `propext`. The global component argument and representation costs are on paper. [Finite replay](orders.py) checks both colours on every ten-bit word of the one-edge graph of centres, including the observed eight essential predecessor inputs.

## A common target pattern can overcharge a row

The closest universal comparison found is [Mo and Bassler, *State-space symmetry in Boolean network ensembles*, v2, 19 December 2026, Appendix B, Theorem 4 and equations B4–B5](https://arxiv.org/pdf/2611.19639v2#page=13). This external preprint gives the Boolean product bound on dependencies and tests a fixed source wiring against a **common** relabelled target wiring over all its truth tables. Its proof realizes each possible dependency on some table choice. The directed ring and distinct equal-size input sets are treated in Theorem 3 and the discussion on pages 11–12. Credit the product rule, single-input probes and rigidity comparison to that work. The distinction here is that different allowed output tables can name different supports even for the same original names.

Take three coordinates and the involution $`h(x)=(x_1,x_1\oplus x_2,x_1\oplus x_3)`$. Set $`P=0`$ and $`S=(f(x_2),g(x_3),1)`$ for arbitrary unary Boolean functions. These are legal one-edge probes with the same printed name slots throughout. The second transformed row on $y$ is

```math
f(y_1\oplus y_2)\oplus g(y_1\oplus y_3).
```

Its possible essential supports are exactly $`\varnothing,\{1,2\},\{1,3\},\{2,3\}`$. Their union has size three. Every individual row uses at most two names. The union bound for a shared pattern would miss the sharp cap here. [The replay](orders.py) checks all sixteen choices. The general sharp jump and converse in [the locality proof](conjugacy.md) use individually tested rows, including probes placed on the predecessor side when zero would otherwise fail.

## Earlier results and coverage

* [Picard Marchetto and Richard, v1, 5 May 2021, Theorem 1](https://arxiv.org/pdf/2105.01914v1#page=2) and [Bridoux et al., v1, 5 January 2023, Theorems 1–2](https://arxiv.org/pdf/2301.01958v1#page=3) range over arbitrary state bijections for a fixed automata network. A bound on the minimum in-degree of some representative concerns a single simple row. The cap here controls all rows, both proposals, origin and colour. The latter has a [journal edition](https://doi.org/10.1016/j.jcss.2023.05.003). I used the preprint numbering.
* [Liao, Sotiraki and Zampetakis, v1, 8 December 2026, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=10) use the same exact source and exclusive endpoint tests. Their fixed-locality completeness statement concerns unrestricted endpoint search. No common colour follows from it.
* [Günther and Drechsler, *Information Processing Letters* 75 (2000), 119–125](https://www.sciencedirect.com/science/article/pii/S0020019000000831) already report exponential diagram size savings by linear transformations. I checked the publisher abstract only. [Bova and Slivovsky, v1, 20 November 2014, Section 4, Lemma 5 and Theorems 6–7](https://arxiv.org/pdf/1411.5494v1#page=11) use expander matchings for lower bounds in every order for graph CNFs, also [published](https://doi.org/10.1007/s00224-016-9715-z). The copy-layer test tracks a single involution with two inputs per row in both directions, applied simultaneously to the two proposals while keeping locality one or two on the displayed families. No priority claim for linear transformations, matching bounds or the exact combination.
* The [prior one-tape argument](https://github.com/amcnamara/research-complexity/blob/76a66bce8b3664a6714ee823c2746c92bfbcd58b/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-bit/bit.md#routing-the-two-matchings) also uses shift-and-append routing, there for actual head motion and a late selector. Here it bounds crossings for one static vertex order. We use no tape lower bound.

I checked program and history terms for conjugation, orders, matching width and OBDDs, semantic paper results for isomorphic Boolean networks and OBDD expanders, and the academic graph for interaction graphs and low-depth total search. The archived local search warned it was stale. The academic cache reports S2AG CS v2 through 10 November 2026, arXiv release 316 with changes through 25 December, and July 2026 Crossref-to-arXiv. I inspected reference and citation samples by arXiv identifiers 2105.01914, 2301.01958, 2409.08041, 2611.19639, 2612.13413 and 1411.5494 and the journal DOIs for Bridoux et al., Günther–Drechsler and Bova–Slivovsky. The two recent preprints and the Bridoux journal DOI had no resolved S2AG corpus ID there. Web checks recovered the December revision of Mo–Bassler beyond the focused local record. Coverage, edition equivalence and priority remain open. The proofs here have no external mathematical premise beyond the stated definitions.

**Decision.** Retire a lower-bound transfer charging the full endpoint predicate solely because one layout, or every order on one labelling, is costly. A distinct test would minimize width over bounded two-sided relabellings for unary pairs whose mutuality loci have no separating phase. The first issue is simultaneous simplification of intersecting copy systems without a selector. Even a positive lower bound there would still need a conversion from an arbitrary separator of the promised descriptions.
