# What a change of request order can force

Keep the [model and fixed pair](transport.md), including both full closures. I give one common tie rule for the two sorts. For this pair the constant order blowup in the transfer can be reduced only so far if the substitution is local in either of two precise senses. Independently, both sorts admit the same **fixed** saving of sixteen at the literal eighth-power cap.

## A general constraint on substitutions

Let the source $G$ have $v$ vertices and the target $H$ have $V$ vertices. Both are simple, connected and four-regular. Let $`T(G),T(H)`$ count triangles. A substitution must send every source positive to a target positive and every source negative to a target negative. It may do anything else. Here are two separate bounds.

1. If the substitution adds $t$ physical gates, even allowing charged NOTs, then
   $`|T(H)-T(G)|\le192\max(V-v,0)+24t`$.
2. Allow any function at a target port. Let its scope be a set of **source vertices** whose rows of sixteen inputs determine that function. Write $`e=\sum_{i\in H}(\max_a|\mathrm{scope}(i,a)|-1)_+`$, taking the maximum over the sixteen ports at $i$. Then
   $`|T(H)-T(G)|\le384\max(V-v,0)+576e`$.
   In particular $`e=0`$ allows unlimited work per port on a whole source row, with a different row permitted at each port.

In either class, zero cost ($`t=0`$ or $`e=0`$) at equal order requires graph isomorphism. Conversely an isomorphism permits a port permutation, since any difference of two odd charges can be absorbed in the table offsets. These are constraints on a map into the promise, without any restriction on how the receiving solver uses its gates.

### Find distinct ports that identify source tuples

A row means all sixteen ports at a vertex. On words with exactly one tuple enabled per source row, coherence is equivalent to positivity. Incoherence gives a negative. Indeed choose a disagreeing edge, put slope one there and zero elsewhere. Its two entries contribute odd total, so the remaining demands are realized by offsets on a spanning tree.

Call a target port marked with $`(w,t)`$ if, on all such single-tuple words, it tests precisely that vertex $w$ has tuple $t$. We select at most one port per label, with distinct labels throughout. Let $b$ count target rows with at least one unmarked port.

**Gate cost.** Each source port matters. Extend it to a coherent word and erase that port. The resulting empty row allows a Bob cover by constant tables, meeting the given charges elsewhere and flipping the demand there to get even total. Hence the substitution must depend on the port. At most $`2t`$ distinct raw inputs directly feed any gate. Each remaining input must occur on some output wire. Mark one such output for each. Thus

```math
b+16v\le16V+2t .
```

**Scope cost.** For each coherent source assignment choose one coherent target witness. Look at its $V$ selected ports, one per row. Their scopes must cover every source vertex. Otherwise changing the missing tuple alone to any different tuple would create a negative while leaving that witness intact. The scopes contain at most $`V+e`$ occurrences in total. At most $`V+e-v`$ vertices can occur twice or more. At most $`2e`$ occurrences belong to scopes of size at least two. Thus at least $`2v-V-3e`$ vertices occur just once, in a singleton scope. That port tests exactly the given tuple on single-tuple words. Every change at this source vertex must disable it, since all the other selected ports stay enabled.

Across uniform assignments any such label has frequency $`1/16`$. Sum the number of these uniquely identified vertices over all assignments. At least $`16(2v-V-3e)`$ distinct labels must occur, each admitting a distinct marking port. Consequently

```math
b+32v\le32V+48e .
```

### Embed the fully marked rows

Take a uniform independent bit on every source edge. Every fully marked target row has at least one enabled tuple and expectation exactly one. Hence it has precisely one on **each** assignment. For adjacent fully marked rows the selected pair must agree on the common bit. Of the 256 pairs exactly 128 agree. Any two distinct source labels occur jointly with probability

* zero at the same vertex or for a disagreement across an edge,
* $`1/128`$ for agreement across an edge,
* $`1/256`$ for nonadjacent source vertices.

The 128 compatible pairs already have total probability one, so all attain the cap $`1/128`$. The incompatible pairs have probability zero. Thus **every** choice of represented source vertices across the two rows gives equal or adjacent vertices. A nonadjacent pair would have a forbidden intermediate probability.

Represent each fully marked row by one of its source vertices, all distinct. This is possible by [Hall's theorem](https://doi.org/10.1112/jlms/s1-10.37.26). Any set of $j$ rows uses $`16j`$ distinct labels, with only sixteen per source vertex. The representatives embed the entire graph induced by those rows as a subgraph of $G$. At equal order with no spoiled rows the edge counts force an isomorphism.

Removing $b$ rows loses at most $`6b`$ triangles of $H$ and at most $`4b`$ edges. At most $`2v-2V+4b`$ edges of $G$ lie outside the embedded edge set. Each lies on at most three triangles. It follows that

```math
T(H)-T(G)\le6b,\qquad T(G)-T(H)\le6(v-V)+12b .
```

Substitution of the two separate bounds on $b$ proves both assertions, including for $`V\lt v`$.

## Fix the common order to give a gap

Use the construction in [the transfer](transport.md#fix-one-pair-before-the-budgets) at order $V$. Now $e$ denotes the number of independent filler edges. Choose a fixed even $`64\le d\le q`$ with $`d\ge d_0+6`$. For example $`d=2^{36}`$ suffices with the [packing construction](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/packing.md). Its four repeated graphs have total degree at most forty, the added spanning expander at most seventeen, and clustering by at most $`2^{28}+1`$ gives degree below $`58(2^{28}+1)`$.

Every triangle consists of a requester and two adjacent core positions. The guest has no triangles, since tree interiors are private and no two leaves are adjacent. In the core each vertex has just one non-cycle edge, and internal chords have cyclic distance greater than three. Each core vertex takes just one request. Only anchors and fillers have multiple requests, consecutive by vertex under the rule below. Among at most four consecutive positions the only adjacent pairs are successive positions within a cycle. The link slots are all at the start of a cycle, so a link between cycles cannot join positions that close in the list.

Make **one** master list in $W$ blocks. Inside each block call the requests staying with this owner in both sorts common, and the requests from interiors of the far halves remote. All guest requests are singletons except the three at each anchor. Under stable sorting for $S$, incoming remote requests from earlier blocks precede all common ones in the recipient block. Their counts are known before choosing any internal orders.

* Except in the last block choose two remote requests on a link to a later neighbour. There is such a neighbour by the skeleton labelling. Put $`h\in\{0,1,2\}`$ of the two first, then a prefix of common singletons, the three anchor requests, the remaining common requests and finally all remaining remote requests grouped by far endpoint. Use fixed tie breaking, for example by the vertex labels.
* Choose the prefix length first, so the anchor begins at the **last** position of a core cycle in $S$. The start after the incoming requests is fixed, and at most $`J_0+2`$ common singletons suffice. The socket-cycle cell interiors alone supply at least $`Lq(2q-2)`$. Changing $h$ does not affect this placement. In $W$ the three possible starts are consecutive. At most two would straddle a boundary, so take the least $h$ avoiding this.
* In the last block take the first of prefix lengths zero through four avoiding a straddle in both layouts. Each layout rules out at most two lengths. Use the same filler list in both.

This rule uses only already fixed data at one order. It is compatible with the recursion defining the skeletons. In $S$ the anchors contribute $`n+1`$ triangles. In $W$ they contribute $`2n`$. The other contributions coincide. At the same order,

```math
T(W_V)-T(S_V)=n-1,\qquad n=\lfloor V/(10A)\rfloor .
```

In particular an equal-order substitution in **either** direction requires at least $`(n-1)/24`$ added gates. Every substitution with one source row per port is ruled out at equal orders once $`n\ge2`$.

### Even a small change in order

For nearby orders it is necessary to control filler fluctuations. The $i$ isolates give $`3i`$ triangles less one per internal cycle boundary in their $`4i`$ slots that falls inside a four-slot block. The guest request count $r$ is even. Apart from $`O(J)`$ exceptions the cycle lengths alternate between $`J_0+2`$ and $`J_0`$. Indeed the number of enlargements is $`(\ell+(r'\bmod J))/2`$ and the odd indices are taken first. Thus in any interval of $`4i`$ slots there are $`4i/J+O(J)`$ boundaries. Their offsets from the start of the list are even. Residues zero and two modulo four occur equally up to $`O(J)`$, because $`4\mid J_0`$ and the alternating lengths give two of each residue per four boundaries. Exactly one of the two residues straddles an isolate. The independent edges contribute only $`O(1)`$ more triangles.

Consequently $`T(S_V)=n+(3-2/J)i+O(J)`$ and $`T(W_V)=2n+(3-2/J)i+O(J)`$. Since $`5i=V-(5\nu-2\mu)n-8e`$, the two triangle densities converge to constants differing by $`1/(10A)`$. At $`V=v+o(v)`$ the absolute gap in either direction is $`v/(10A)+o(v)`$. Hence both $`t=o(v)`$ and, separately, $`e_{\rm scope}=o(v)`$ are impossible there. This leaves linear or more expensive global preprocessing and reductions using the internal structure of a particular solver open. The large-order [wire substitution](transport.md) is consistent with this obstruction.

## A common direct upper bound at the literal cap

The obstruction does not imply different circuit budgets. [ESCAPE's tuple-first argument](https://github.com/amcnamara/research-complexity/blob/e65fb2052ffddf22fae70a893133cbfd0eb7abcf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/ordered.md#keep-the-original-requests-and-move-the-far-side) also saves sixteen by counting runs after a split, for another ordering where adjacency lists force the tree shape. I found this concurrent comparison on checking the latest results. Credit the same numerical saving and run argument there. Here the split is specified and the run count must accommodate the anchor placements in both sorts. Use the [grouped rank method](https://github.com/amcnamara/research-complexity/blob/52da50d3059db28908fdd0e65b20b7160a72b097/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.md) with the [cost calculation](https://github.com/amcnamara/research-complexity/blob/e0b873fdfa455122e08e43bb92f1775770b38df8/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-attribution/comparison.md#count-the-two-recursions). Group guest vertices by **side** in both graphs, even when matching by earlier endpoint. There are at most $`dnq/2`$ crossing guest edges, one per cell at a split. In $S$ the guest request list has at most $n$ runs by side. In $W$ each block contributes at most two exceptional initial requests, one common run and at most $d$ remote runs. Both lists have at most $`(d+5)n`$ runs.

Merge each core cycle lying wholly in such a run into its side group. Leave the other cycles separate. At most $`(d+5)n`$ cycles receiving guest requests fail to merge, charging each to a run end. Place each filler vertex with its first cycle. These groups are bounded independently of $V$, since a guest owner has bounded size and each core slot serves once. Splitting disconnected groups into components does not increase crossing counts. There are at most $`d\ell/2`$ links between cycles, at most three missed edges per straddling isolate and at most five per independent filler edge including itself. Thus twice the crossing count $D$ satisfies

```math
D+1\le dnq+2(1000d+3)(d+5)n+(d+6)\ell+41 .
```

Use $`n\le V/(40dq^3)`$, $`d\le q`$ and $`\ell\le4V/(5J)`$. The first two terms together are at most $`102 V/q^2`$. The third is at most $`0.000875 V`$ for $`d\ge64`$. Hence eventually $`D+1\le V/1024`$. The estimate uses the actual core order and large true degree, with $`B=d`$ throughout.

For clarity, list the boundary strings admitting an internal extension in each group. These constant-size local tests are monotone. A coherent input extends through the lists. On a Bob word the internal contributions cancel, so the summed equation for each group holds even on its affine hull. Agreement of all boundary bits through nonempty hulls is impossible by odd total charge. The [rank recursion](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md) uses the sum of hull dimensions as score, at most $D$. With width $w$ its shared selector takes $`\lceil\log_2\lceil(D+1)/w\rceil\rceil`$ NOTs and total physical size $`O_w(P^{w+2})`$ for $`P=16V`$. This is the earlier recursion, with the run and incidence bounds just derived for the pair.

At $`P^8`$ take $`w=4`$. Then $`2^{16}(D+1)\le 4P`$ and the size is $`O(P^6)`$. Both layouts save at least **sixteen** at every sufficiently large order. For any fixed degree $a$ and positive integer $`w\lt a-2`$, the same calculation saves $`14+\lfloor\log_2 w\rfloor`$. The bounds concern this fixed pair. Arbitrary internal ordering in $W$ need not have this run count. None of these direct upper bounds gives a growing saving.

## Verification boundary

[Rigidity.lean](Rigidity.lean) checks the probability saturation as finite counts, the conditional [Hall step](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/Combinatorics/Hall/Finite.lean#L249-L253), decoding inequalities and gate-cost arithmetic. [rigidity.py](rigidity.py) checks all pairs of tuples on two small graphs and constructs actual scaled host pairs with $`q=2`$ and shorter core cycles. It counts triangles directly through neighbours. The asymptotic construction, the bridge from words to those hypotheses and the rank application are hand arguments. These results have no independent verdict.
