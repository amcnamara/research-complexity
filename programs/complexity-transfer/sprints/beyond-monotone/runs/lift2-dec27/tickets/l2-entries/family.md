# Losing one entry can make local repair superpolynomial

**Yes, even with arbitrary re-covering.** There is an explicit sequence of simple four-regular expanders with one charged vertex and correct circuits having one physical NOT. On the closed two-address promise let $W$ be the pairs forced to that NOT under **every** valid gate traversal. Let $`R_k`$ be the minimum total vertex count of a binary forward rectangle DAG with at most $k$ entries covering $W$. On this sequence, for a growing $t$ and all sufficiently large orders in the sequence,

```math
R_t=t,\qquad R_{t-1}\ge 2^t,\qquad
R_{\lfloor t/2\rfloor}\ge R_{t-1}.
\qquad (4)
```

The main construction uses published external inputs. The strengthened linear choice of $t$ uses the separate preprint premise below. In both versions the graph order is $v$, the port count is $P=16v$, and the edge expansion is at least $1/80$.

| External inputs | Number of entries at the jump | Lower bound on $`\log_2 R_{t-1}`$ |
|---|---|---|
| Published spectrum and CCC 2025 lifting | $`t=\Theta(v^{1/4}/(\log v)^{3/2})`$ | $`\Omega(t\log\log t)`$ |
| Same spectrum and the fixed-range degree and lifting statements | $`t=\Theta(v)`$ | $`\Omega(v)`$ |

An entry may include pairs outside $W$. Its descendants may be shared with any other entry. Any fixed forward port valid throughout a sink suffices. All vertices count once, even designated entries and sinks. There is no entry selector to pay for in $`R_k`$. Inputs to the circuit are the vertex ports. It accepts every word above a raw row and rejects every word below a raw column. The positive row selects one binary address per edge, and the negative column gives two table bits per edge. Each star has sixteen ports. A port records tuple selection on the row and parity satisfaction at that tuple on the column.

## Why one fewer matters

The [fixed circuit](circuit.md#the-circuit-and-its-complete-set-of-forced-pairs) has $t$ distinct parents using the same NOT. Its forced pairs form exactly $t$ disjoint products with a dedicated correct input port for each. On each cross of two different products, the same search problem of cost $D$ survives. A **single** full-root search graph for this problem can be reconstructed from any re-covering with fewer entries. The [reduction](dispatch.md#a-binary-graph-for-arbitrary-splitting) selects an omitted row representative and uses a binary graph for the remaining choices. In particular for $`t\ge2`$,

```math
R_t\le t,\qquad D\le t(R_{t-1}+2^t).
```

Here the exponential term is additive inside the parenthesis, so an exponential cost in $t$ with no coefficient specified would need care. Choose parameters with $`D\ge2^{2t}`$. Since $`2t\le2^t`$, this gives $`D\le2tR_{t-1}`$ and $`R_{t-1}\ge 2^t`$. Any graph with fewer than $t$ vertices has fewer than $t$ entries, so $`R_t=t`$. Allowing fewer entries cannot decrease the minimum. This proves (4) once the source and host are supplied.

## Explicit source

All logarithms are binary. For a positive integer $p$ take the cubic graph $`H_p`$ on $`N=8p^2`$ vertices from [the earlier width argument](https://github.com/amcnamara/research-complexity/blob/b17b22d8af279e640c0116c137e3d3ed8b77ec4f/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-width/width.md#the-explicit-cubic-graph). At each point modulo $p$ put a cycle with ports zero through seven. Match ports zero through three to the respective opposite ports at the images under

```math
(x+2y,y),\qquad(x+2y+1,y),\qquad(x,y+2x),\qquad(x,y+2x+1).
```

These are permutations, and even a loop of the base graph joins distinct nonadjacent cycle ports. Thus the graph is simple cubic. The external published input is [Hoory, Linial and Wigderson, 2006, Construction 8.1 and Theorem 8.2](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65), stating the Gabber–Galil bound $`5\sqrt2`$ on the nonconstant spectrum of the degree-eight base with inverses and multiplicity.

Here is the expansion calculation for clarity. For $u$ base points let $`b(u)=u(1-u/p^2)`$. The centered indicator gives boundary at least $`(8-5\sqrt2)b(u)\ge(8/9)b(u)`$. Round any $s$-vertex subset of the cubic graph to a majority on each cycle. With $a$ cycle crossings and $c$ matching crossings, at most $`d\le2a`$ vertices move. The rounded base size differs from $s/8$ by at most $d/8$ and the rounded boundary is at most $c+d$. Since $b$ is 1-Lipschitz, $`(8/9)b(s/8)\le c+10d/9\le c+20a/9`$. Hence the boundary is at least $(s/20)(1-s/N)$. In particular the graph is connected, has expansion at least $1/40$, and every cut with both sides of size at least $N/3$ has at least $N/90$ crossing edges.

Charge only port zero of the origin. On the $m=3N/2$ edge bits require an answer naming any vertex with wrong incident parity. The Boolean subcube-DAG width $w$ of this relation lies between $N/90$ and $m$. Indeed, assign each nonempty subcube the minimum number of vertex equations already inconsistent on it, assigning value zero to the empty set. The full cube has value $N$, since any proper subset can be solved toward an omitted vertex on a spanning tree. A nonempty sink has value one. The value at a parent is at most the sum at its two children, by taking the union of the two inconsistent sets of equations. Thus a node has value between $N/3$ and $2N/3$, by following the larger child until first reaching at most $2N/3$. Every edge leaving a minimum inconsistent set there must be fixed. Otherwise drop its inside endpoint, satisfy the remaining equations in the cube, and flip that free edge if needed to restore the dropped equation. The middle cut proves the lower bound. Revealing all bits proves the upper bound.

## Embedding the source and making the host expand

For any integer $`M\ge2`$ let $`D_M`$ be the full-root binary rectangle cost when each source edge has an arbitrary address in a set of size $M$ and an independent unrestricted table of $M$ bits. Let $J$ be the [cubic tuple construction](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/proof.md#a-cubic-graph-that-carries-the-addresses) for this graph, of order

```math
u=N(4M^3-3M)+4M^2-2M-2.
```

We use only the following part of that earlier construction.

1. Subdivide the first cycle edge from the charged vertex, moving the charge to the new vertex $r$. Copy the address to both halves. Complement the table on the half touching the old charge and copy it on the other. This preserves all old defects and makes $r$ pass.
2. Make one vertex per possible address tuple at each star. For each incidence and each address, use the tuples with that address as leaves of a full binary tree with private internal vertices. Join the corresponding roots along each edge at each address. At $r$ give the $`M^2`$ tuples an extra tree with a charged center of degree three and binary branches on groups of sizes $`1,1,M^2-2`$. No other vertex is charged. Use lexicographic order and split ordinary leaf lists into floor and ceiling halves. All degree-three vertices are distinct except for the deliberate identifications at tuple leaves. Counting tuples, internal data vertices and internal charge vertices gives $`NM^3+M^2`$, $`3NM(M^2-1)+2M(M-1)`$ and $`M^2-2`$, respectively.
3. On this cubic graph Alice's two-address row enables the paths joining the selected tuples through their trees and links and the path from the charge to the chosen tuple at $r$. Bob gives each data wire the table $(0,b)$ with $b$ the corresponding source cell after subdivision. Charge wires get $(0,1)$. Internal vertices pass by equal paired values or the single charged exit. Unselected tuples pass with zeros. The selected tuple at $r$ passes using the charge path. Any defect is a selected old tuple, so its vertex label alone decodes the source answer.

Take $q$ least with $`n=8q^2\ge u+4`$. Pad $J$ to $n$ vertices by a disjoint cycle with opposite pairs matched on the remaining even number of vertices. Call the resulting cubic graph $L$. Set all pad addresses and tables to zero in the reduction. This gives $`D\ge D_M`$ for the full two-address vertex problem on $L$. Every copy, pullback and decoder above uses separate maps and preserves each physical merge. In particular, the charge is in the active component.

Use $`B=H_q`$, and match corresponding vertices of $L$ and $B$ in their construction order. The resulting simple four-regular graph has $`v=2n=\Theta(NM^3)`$ vertices. For a set of size at most $n$ with $a$ vertices in $L$ and $b$ in $B$, its boundary is at least

```math
|a-b|+\frac{\min(b,n-b)}{40}\ \ge\ \frac{a+b}{80}.
```

For $`b\le n/2`$ use $`a+b\le2b+|a-b|`$. For larger $b$ use $`a\le n-b`$ and $`a+b\le2a+|a-b|`$. The first half needs **no** expansion. For the [circuit](circuit.md#marker-coordinates) choose the breadth-first tree of $B$ from vertex zero with sorted neighbors and use the first $t$ non-tree edges in lexicographic order, taking the lower endpoint at each. This specifies all tags. The chosen budgets are at most $n/2+1$.

## Published-input conclusion

Use [de Rezende and Vinyals, Lifting with Colourful Sunflowers, CCC 2025, Theorem 11, equation (5)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.pdf#page=6), with the actual width $w$ above, Boolean alphabet, all tables and all addresses. The theorem is for triangle DAGs and includes binary rectangle DAGs. The [author version, Theorem 2.1 and pp. 25–27](https://derezende.github.io/index_files/colourful-sunflowers.pdf#page=25) makes the root extraction explicit. For an absolute $A$,

```math
D\ge D_M\ge\left(\frac{M}{2Aw\log(Mm)}\right)^w.
```

Set $`M=N\lceil\log N\rceil^2`$ and $t=N$. The base is at least $`\log N/(12A)`$ eventually since $`\log(Mm)\le4\log N`$ and $`w\le3N/2`$. Therefore $`\log D=\Omega(N\log\log N)`$, eventually at least $2t$. The reduction loses at most $`\log(2t)`$ in this exponent. Here $`v=\Theta(N^4\log^6 N)`$ and $`\log v=\Theta(\log N)`$. These estimates give the first line of the table, in particular superpolynomial cost in $P$ with one fewer entry. The growing table length occurs only at the source. Every edge in the final instance still has **two** addresses.

## Optional linear number of entries

Independently of the CCC lifting input, take $`M=2^{32784}`$ and $`t=\lfloor N/200000\rfloor`$. Use the external preprint with formal sources at [McGuire's December 26 revision](https://github.com/shmcg/lifting/tree/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG), following [the earlier source calculation](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/proof.md#resource-and-outputs) and [the project review of the external inputs](https://github.com/amcnamara/research-complexity/blob/d665c663fbb7d70e0d6fa2c5ed9d319e316110c4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-product/review.md#external-inputs-actually-used).

* The [lifting declaration and explicit witness](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L10-L19) give a rational polynomial calculus derivation of one at degree at most $`256\lceil\log(2D_M)\rceil`$ for the source, using literal products of subcubes with common answers.
* The [connected degree statement](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L84) excludes such a derivation at degree $d$ when every middle cut has more than $3d$ edges. The simple connected source has odd charge and $`N\ge4`$. Thus $`768\lceil\log(2D_M)\rceil\ge N/90`$, so $`\log D\gt N/69120-2`$.

This exceeds $2t$ eventually. With constant $M$ we obtain $`t=\Theta(v)`$, giving the second line. The constants are extremely small as fractions of the final graph order. This line depends on those external statements, whose proofs were not rebuilt here.

## Original circuit, evidence and next decision

The [full accounting](circuit.md#original-circuit-bill) starts with an increasing separator $f$ for the **whole** closed instance and charges at most $32v+25t-35$ more gates, including the single NOT. Taking the disjunction of raw-row conjunctions gives an explicit $f$ of size $`v2^{2v}-1`$. An optimal increasing separator also works. Every such $f$ costs at least $(D-1)/2$ gates. Thus the separation concerns the number of repair entries. It gives no incremental lower bound if old gates may be reused. In fact the individual parents can substitute the corresponding marker input directly. The [separate circuit review](https://github.com/amcnamara/research-complexity/blob/412aac754b4b12c3178fad13e1deec8530644a1c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-circuit/review.md) concerns arbitrary redesign. The new candidate here is the jump for freely reassigned **forced** visits. A distinct next test is whether such a jump is possible for a circuit of minimum size under the one-NOT budget. The present witness keeps a full increasing separator as a subcircuit and can be simplified.

[Price.lean](Price.lean) checks the matching expansion arithmetic, loss after dropping an entry and exact cost at the threshold. Lean 4.19.0 with trust zero reports at most `propext`, `Classical.choice` and `Quot.sound`. See also the [dispatch checks](dispatch.md#evidence-and-comparison) and [circuit checks](circuit.md#checks-and-scope). The graph construction, source hardness, complete DAG accounting and asymptotics are hand arguments.

[family.py](family.py) verifies the digests of [the earlier route code](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/route.py) and [its graph dependency](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-width/checks.py) and runs their affine checks for all columns on 64, 729 and 4,096 rows. It extends these small constructions to orders 256, 1,024 and 576, checks simplicity, degree, the tree, markers and all part-size pairs in the expansion estimate. It checks twelve parameter settings without building the large graphs. The small tests do not establish asymptotic hardness.

```sh
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-entries
for f in dispatch circuit family; do python3 -B -Werror "$d/$f.py"; done
for f in Dispatch Guard Price; do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$f.lean")
done
node graph/github_math.cjs "$d/dispatch.md" "$d/circuit.md" "$d/family.md"
```

The antecedents are the cited width and cubic routing constructions and [the two-entry obstruction](https://github.com/amcnamara/research-complexity/blob/ba3ae859766e640d9483033bbc25248fee767cb2/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-reverse/parents.md). The [classical crossing comparison](dispatch.md#evidence-and-comparison) addresses monochromatic covers. The new reduction pays explicitly for routing through arbitrary entries with overlapping descendants. Search terms included entry rectangles, multiple sources, rectangle DAGs, fooling sets and directional covers. I checked the program and historical collections, public texts, semantic paper search and offline academic references and citations. Local vectors were stale. S2AG CS is from 2026-11-10 with citing years from 2020 and abstracts from 2018, Crossref links through July 2026 and arXiv updates through December 25. Probes included the STOC 2018 and 2020 journal records for Garg et al., CCC 2025, the expander survey and [Direct Sum Theorems From Fortification](https://arxiv.org/abs/2208.07730). The journal DOI lacked a resolved S2AG ID. One broad academic query exceeded temporary storage and was narrowed to title and citation lookups. Earlier work, other editions and later updates may be missing. Independent review and priority remain open.
