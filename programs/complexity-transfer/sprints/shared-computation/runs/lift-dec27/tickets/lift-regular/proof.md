# Two addresses suffice on the original four-occurrence family

**Conditional hand proof.** For every sufficiently large multiple of three $N$, the [previously fixed formula](https://github.com/amcnamara/research-complexity/blob/b17b22d8af279e640c0116c137e3d3ed8b77ec4f/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-width/width.md) $`R(N)`$ has $N$ variables, $`4N/3`$ distinct clauses, three distinct variables in each clause and four occurrences of every variable. Its subcube width is at least $`N/6480`$. On the full two-address product, any exact binary rectangle DAG finding any falsified clause has $`2^{\Omega(N)}`$ physical vertices. The size conclusion uses an external polynomial calculus lifting theorem. The width conclusion is independent of that import.

| Formula at length $N$ | Subcube width | Two-address rectangle vertices |
|---|---:|---:|
| Original $`R(N)`$ | $`\Theta(N)`$ | $`2^{\Theta(N)}`$ |
| Directly regularized routed graph $`T(N)`$ | $`\Theta(N)`$ | $`2^{\Theta(N)}`$ |
| [Full archived control](https://github.com/amcnamara/research-complexity/blob/b013d5cfb2037c12dfa4676bfb46210b08a179e0/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-twelve/review.md) at its own lengths | $`\le 6`$ | $`O(N^{2/3})`$ |

The first two rows work at **every** sufficiently large admissible length, including each sufficiently large length of the last row. The direct family gives the conclusion without a host embedding. The [cell construction](minor.md) proves the stronger comparison on the unchanged first family. All three rows count the entire formula. The ranges where the exponential lower bounds become useful are extremely large.

## Resource and outputs

A subcube DAG has a full root on Boolean assignments. Each internal cube is contained in the union of its two children. Count the maximum number of coordinates fixed at one node, including sinks. On the lifted task Alice knows only the address word $`x\in\{0,1\}^N`$, Bob only the tables $`y\in(\{0,1\}^2)^N`$. Thus the inputs cost $N$ and $`2N`$ bits. They are independently unrestricted, including for every helper, copy and pad. The indexed assignment is $`z_i=y_i[x_i]`$. Nodes are arbitrary rectangles, the root is full and the same binary cover condition applies. There is no distribution, randomization or error. The two children may overlap or extend outside their parent. Each physical node, including each sink, costs one however many times it is reused. In either model the output at a sink is one input clause false everywhere on that node. All false clauses are allowed.

We use two different pullbacks.

* For width, every target bit will be constant or one possibly complemented source bit. The inverse of each cube is empty or a cube with at most as many fixed bits, even for repeated coordinates.
* For size, maps on Alice and Bob separately pull every rectangle back to a rectangle. There is no requirement that the resulting Boolean assignment map be a cube projection when Alice varies.

In both cases the full root and covers survive inverse image. Place **one** inverse image at each original vertex, preserving sharing. A fixed decoder must turn every surviving sink label into a valid common answer. Empty nodes can be left in the rectangle convention or deleted, bypassing steps with just one surviving child by redirecting to that child. Its set covers the parent. The same deletion works for cubes. The constructions below specify the decoders, including the cases where a label cannot survive. The generic upper bounds are width $N$ by full splitting, and at most $`2(4N/3)2^N-1`$ rectangle vertices by splitting all Alice words, then splitting Bob by a choice of one false clause for the fixed word.

## Starting certificates on the same cubic graph

Use the eight-port graph $`H_k`$ of [lift-width](https://github.com/amcnamara/research-complexity/blob/b17b22d8af279e640c0116c137e3d3ed8b77ec4f/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-width/width.md#the-explicit-cubic-graph) on $`t=8k^2`$ vertices and $`n=12k^2`$ edges. At each pair modulo $k$ use an eight-cycle numbered from zero. Join the first four ports to ports four through seven respectively at the images of the four moves $`U_0,U_1,V_0,V_1`$ in [the grid lemma](minor.md). The source charge is one at the zeroth port of the origin and zero elsewhere. Call that vertex $o$. Require parity of incident edge bits to equal charge. A wrong word gives one clause on the star, positive for a zero and negative for a one. XOR of all rows is inconsistent. Write $`F_k`$ for these clauses and $`D_k`$ for the relation returning any defective **vertex**.

The graph is simple and connected. Each middle cut, with both shores of size at least $`t/3`$, has at least $`4k^2/45`$ edges. We use the pinned rounding argument from the spectral estimate of [Hoory–Linial–Wigderson, Construction 8.1 and Theorem 8.2, p. 503](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65). It gives $`|\delta(S)|\ge (|S|/20)(1-|S|/t)`$.

**Width.** The [support proof](https://github.com/amcnamara/research-complexity/blob/b17b22d8af279e640c0116c137e3d3ed8b77ec4f/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-width/width.md#the-contradiction-and-the-width-witness) gives $`w(S_{F_k})\ge4k^2/45`$. A proper subset of rows is satisfiable by rooting a spanning tree at an omitted vertex. Measure a cube by the minimum number of rows with no common solution in it. This is $t$ at the root, at most one at sinks and subadditive under a cover. The first node of measure at least $`t/3`$ in children-first order has measure less than $`2t/3`$. Every crossing edge of a minimum blocking set is fixed there. Otherwise take a solution after dropping its inside endpoint and flip the free crossing bit to repair that endpoint.

**Size.** Import the following declarations from [the December 23 extension in McGuire's repository](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/AllDegrees.md), as analyzed in [lift-synth](https://github.com/amcnamara/research-complexity/blob/6b5e21f7b80b54b636632b5aa284497023334d20/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/degree.md). The pin is `1c9f5388130f439e65dc1f7cbf900ff4863ad0df`. I checked the statements without rebuilding the external package. This is preprint and external Lean evidence.

1. [Basic](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Basic.lean#L25-L37) and [Lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/Lifting.lean#L16-L17) give the full product and the binary rectangle model above, with arbitrary common outputs for the relation. Use the [syntactic polynomial calculus](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PolySyntax.lean#L57-L68) over the rationals. It derives one from literal products of all subcubes admitting a common answer, with addition, scaling and multiplication by a variable subject to the degree bound. It includes zero and has no Boolean reduction rule.
2. Let $`d=\lceil4k^2/135\rceil`$. Since $`3(d-1)\lt4k^2/45`$, the [shore condition](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinSigns.lean#L22-L28) holds at $`3(d-1)`$. Odd-incidence cuts are exactly edge boundaries. Only the empty and full sets have empty boundary and $`t\ge4`$. Therefore [`tseitin_pc_connected`](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83) excludes degree $`d-1`$ for $`D_k`$, hence every smaller degree by monotonicity.
3. Set $`M=2\cdot32768\cdot 2^{32768}=2^{32784}`$ once and for all. At this explicit alphabet [`PCAll.all_degrees`](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L23-L30), with [the API conversion](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L10-L19), turns a size $s$ rectangle DAG on the $M$-address lift of $`D_k`$ into a derivation of degree at most $`256\lceil\log_2(2s)\rceil`$. Consequently

```math
\log_2 s\gt d/256-2\ge k^2/8640-2. \qquad (1)
```

Here Alice and Bob on the source side have $`32784n`$ and $`Mn`$ bits. **Only the raw cubic source** receives this polynomial calculus premise. Width supplies a separate certificate. We make no degree assumption on the four-occurrence version, the routed graph, the pads or the enlarged host.

## A cubic graph that carries the addresses

For construction and testing let $`M\ge2`$ be any integer. For (1) take exactly the fixed value above. Subdivide the first cycle edge at $o$ by a vertex $r$ and put the only charge at $r$. Both halves receive the original address. On the half next to $o$, Bob complements the whole original table. On the other half he copies it. At $r$ the incident data now always differ. At $o$ both the charge and one incident bit have changed. Every old defect is preserved. For unlifted assignments perform the same split on the bit. To undo this step at a wrong old star, complement that incidence back at $o$.

Call the subdivided graph $G$. Construct $`J=J_{k,M}`$ as follows. Order all incidences and tuples lexicographically, and split ordered lists of leaves into floor and ceiling halves whenever making a full binary tree.

* For each vertex $v$ of $G$ make a vertex for each tuple $`\alpha\in[M]^{\deg(v)}`$ of incident addresses, using $`[M]=\{0,\ldots,M-1\}`$.
* For each incidence $`(v,e)`$ and address $j$, form a full binary tree whose $`M^{\deg(v)-1}\ge2`$ leaves **are** the tuple vertices with $`\alpha_e=j`$. Use fresh internal vertices for each tree. For every edge $e$ join the two corresponding roots at each $j$ by a link.
* At $r$ give the $`M^2`$ tuple vertices a third incidence using an extra tree. Join a new center to the roots of three groups of leaves, the first singleton, the next singleton and the remainder. Use a full binary tree in each group, with a singleton serving as its own root. Put the only charge of $J$ at this center.

Every tuple has degree three. A data root has two children and one link. Other internal vertices also have degree three. There are no loops or parallel edges since the internal vertices are private, each tuple appears at most once per tree, and every data tree has an internal root. Tuples at a fixed $v$ are connected by changing one coordinate at a time, since each such step preserves another coordinate and hence membership in one tree. The root links give connectivity across $G$.

Count tuples, internal data vertices and internal charge vertices separately. The result is

```math
\begin{aligned}
V&=tM^3+M^2+3tM(M^2-1)+2M(M-1)+M^2-2\\[0pt]
 &=8k^2(4M^3-3M)+4M^2-2M-2,\qquad |E(J)|=3V/2.
\end{aligned}
```

This uses the address routing of the [startup report](https://github.com/amcnamara/research-complexity/blob/5818c8aaf823d0ac52c7f7093bc221a891c0adf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/2026-12-27-032445-startup.md). Identifying the leaves with tuples and using three children at the charge center makes the result cubic directly.

### Two different maps on this graph

**Rectangles.** Alice selects exactly one tuple per vertex of $G$ from her actual addresses. For every edge $e$ she enables the path from one selected tuple to the other in the trees and link for its chosen address. She also enables the unique path from the charged center to the selected tuple at $r$. Her target address is one on enabled edges, zero elsewhere. Bob, independently, supplies table $`(0,y_e[j])`$ on every edge of both data trees and the link for $`(e,j)`$, using the split tables. On every charge-tree edge he gives $`(0,1)`$.

The data paths meet only at tuple endpoints. An internal data vertex sees either zeros or two equal active values. Exactly one active one leaves the charged center and all other internal charge vertices have even parity. Unselected tuples see zeros. At a selected tuple the incident data bits are precisely the indexed star of $G$, with an extra one at $r$. Thus the defect is exactly that of the corresponding vertex of $G$. In particular no tuple at $r$ can fail on the split image.

**Sinks.** A wrong star surviving on the image identifies an original vertex by its tuple label. This is a fixed label map, requiring no input-dependent choice. More strongly, read the forbidden word from the clause in the fixed order of its incident data trees and undo the complemented half at $o$. This specifies a single wrong source word. For (1) output just its vertex. Internal vertices, the charged center and tuples at $r$ have empty preimage for any wrong pattern. Labels on empty sets can be chosen arbitrarily.

**Width.** Fix the original addresses to zero and use constant tables for the original bits before splitting. The very same paths are now fixed independently of the bits. Each edge of $J$ is zero, one, a source bit or its complement. The same clause decoder works, so pulling cubes back gives width at least $`4k^2/45`$. This argument places no width charge on the number of copies of one bit.

## Exact occurrences and prescribed lengths

Use [the four-copy conversion](https://github.com/amcnamara/research-complexity/blob/b17b22d8af279e640c0116c137e3d3ed8b77ec4f/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-width/width.md#preserving-the-exact-width-with-four-occurrences) on the wrong-star clauses of **any** of the simple cubic graphs here. Write $p$ for its number of edges. Each bit appears eight times. In the ordered occurrences give each of four copies two uses. For each directed step $`u\to v`$ around the cycle of copies introduce five fresh bits $`t,a,b,c,d`$ and seven clauses

```math
\begin{aligned}
&(\neg u\lor v\lor\neg t),\quad(t\lor a\lor\neg b),\quad(a\lor b\lor\neg c),\\[0pt]
&(b\lor c\lor\neg d),\quad(b\lor c\lor d),\quad
(t\lor\neg a\lor\neg d),\quad(t\lor\neg a\lor d).
\end{aligned}
```

The last six are the [Berman–Karpinski–Scott enforcer, §2.1](https://theory.cs.uni-bonn.de/ftp/reports/cs-reports/2003/85249-CS.pdf#page=3). They imply $`b\lor c`$, then $`a\lor b`$, then $`t\lor a`$, and also $`t\lor\neg a`$, forcing $t$. Hence all implications hold in any putative satisfying assignment, all copies agree and the original parity contradiction follows. This covers arbitrary private assignments.

Each copy has two further uses. The private counts are $`4,4,4,3,4`$. Group the $`4p`$ distinct bits in the role of $c$ in positive triples, possible since $`3\mid p`$. Every bit now has four uses. All triples have distinct variables and are distinct as clauses, by their projected star, private variables or three distinct enforcers. This gives $`24p`$ variables and $`32p`$ clauses.

For a residual $`3l\ge6`$ variables use three disjoint lists $`A_i,B_i,C_i`$ indexed modulo $l$. Include $`A_i\lor B_{i+j}\lor C_{i+h}`$ for $`j,h\in\{0,1\}`$ and every $i$. The $`4l`$ clauses are distinct and use each new bit four times.

For cubes copy each bit four times and set all private and padding bits to one. For rectangles copy addresses on Alice's side and whole tables on Bob's. For all other coordinates use address zero and table $`(1,1)`$. Every auxiliary, filler and padding clause holds. Only copied stars can fail and each names the same underlying star and word. This is a map into the full problem. The target DAG must still be correct on every inconsistent copy assignment and all auxiliary inputs.

**Direct family.** The unpadded version on $J$ has $`36V=Ak^2+B`$ variables. Put

```math
A=288(4M^3-3M),\quad B=36(4M^2-2M-2),\quad C=4A+B+6.
```

For $`3\mid N`$, $`N\ge A+B+6`$, take $`k=\lfloor\sqrt{(N-B-6)/A}\rfloor`$ and pad to length $N$ to obtain $`T(N)`$. The residual is a multiple of three at least six, and $`N\lt A(k+1)^2+B+6\le Ck^2`$. Thus

```math
w(S_{T(N)})\ge 4N/(45C),\qquad \log_2 s\gt N/(8640C)-2.
```

The construction is deterministic and polynomial in its output length. The enormous fixed alphabet is a sufficient witness, with no practical threshold claim.

## The earlier formula also has the full exponent

Take the original $`R(N)`$ with $`q=\lfloor\sqrt{(N-6)/288}\rfloor`$, obtained from $`H_q`$ by the same conversion and padding. For $`N\ge2598`$ one has $`N\le576q^2`$ and the original width bound $`4q^2/45\ge N/6480`$. No rerouting is necessary for that width. To lower bound the rectangle size set

```math
L_0=100000M^3,\qquad k=\lfloor q/L_0\rfloor,\qquad q\ge L_0.
```

**Apply the cell lemma.** Group $`J_{k,M}`$ by the coarse pair of its underlying $`H_k`$ vertex. Put $r$ and its charge tree in the origin cell. Each tuple and each data-tree internal vertex belongs to the cell of the corresponding incidence vertex. Each ordinary cell has $`8(4M^3-3M)`$ vertices. The origin adds $`4M^2-2M-2`$. Thus each has at most $`34M^3`$ vertices, hence at most $`51M^3`$ internal edges by cubicity. The split edge was a cycle edge. The links corresponding to matching edges are the only designated external edges. Each forward move gives exactly $M$ such links, and their ends are distinct roots even for coincident coarse neighbors. The [lemma](minor.md) supplies a subdivision of $J$ in $`H_q`$ for all these $q$, including those not divisible by $k$.

**Transfer to the host.** Use the [startup path and charge transfer](https://github.com/amcnamara/research-complexity/blob/5818c8aaf823d0ac52c7f7093bc221a891c0adf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/2026-12-27-032445-startup.md). Copy each address and table of $J$ along its whole subdivided edge. Give every unused edge address zero and table $`(0,0)`$. Internal path vertices now see two equal bits and every vertex outside the subdivision sees only zeros. With the charge placed at the center representing the charged vertex of $J$, defects are exactly those at centers of defective vertices of $J$.

The charge of $`H_q`$ was prescribed in advance. Take a fixed path between the two charge locations, empty if they coincide. Bob complements **both** cells of each table on this path, including any previously unused edges it traverses. This toggles precisely the two endpoint parities and moves the charge without changing defects. At a surviving host sink the vertex must be a subdivision center. Undo all known flips on its star. Its three incidences are the first edges of the three paths of the represented cubic vertex, in a fixed order. They recover the wrong word at that vertex of $J$. Apply the tuple decoder and forget the word for $`D_k`$. After the copy and pad map this decodes every possible surviving final label with no extra rectangle.

Since $`k\ge q/(2L_0)`$, (1) gives the promised explicit estimate

```math
\log_2 s\gt \frac{N}{576\cdot 4\cdot8640\,L_0^2}-2. \qquad (2)
```

The universal minor theorem used at launch would give an exponent of order $`N/\log N`$ on bounded-degree expander hosts. Equation (2) uses the particular affine shear geometry. It says nothing stronger for an arbitrary expander.

## Matched control

At the [archived lengths](https://github.com/amcnamara/research-complexity/blob/b013d5cfb2037c12dfa4676bfb46210b08a179e0/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-twelve/review.md) $`N=\Theta(u^3)`$, $`u\ge512`$, the three-component control has the same number of variables, occurrences, clauses, legal output labels and input bits. Its pyramid alone gives a width-six refutation with $`O(u^2)`$ binary inferences. Restrict to ancestors of the empty clause. Each used axiom has an outgoing use, so the entire proof has $`O(u^2)`$ nodes. A derived clause of width $`w\le6`$ in the full two-address case costs $`2\cdot2^{w+1}-2^w\le192`$ vertices by the [baseline](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/programs/complexity-transfer/BASELINE.md) and [its checked statement](https://github.com/amcnamara/research-complexity/blob/0e1e260bc135f65c08cc0b1313c2f02e3d499c5e/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/results/lift-check.json). An axiom costs at most $`2^6`$. Hence $`O(N^{2/3})`$ vertices suffice. The proof works for arbitrary values in the ignored components. The review of the baseline does not review either new lower bound.

If a narrow comparison is wanted also **between** archived lengths, use the checked side-two pyramid component on 3,120 variables with 4,160 clauses, and the same positive padding. This gives width at most six and a constant number of rectangle vertices for every multiple of three from 3,126 on. This padded comparison omits the other archived components and makes no assertion about any of their signed measures.

## Evidence boundary

* The first source, width method, regularization and padding are from [lift-width](https://github.com/amcnamara/research-complexity/blob/b17b22d8af279e640c0116c137e3d3ed8b77ec4f/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-width/width.md). The PC theorem and the degree certificate come from the cited external package. The consequence for small addresses uses [lift-synth](https://github.com/amcnamara/research-complexity/blob/6b5e21f7b80b54b636632b5aa284497023334d20/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-synth/degree.md) and [the startup composition](https://github.com/amcnamara/research-complexity/blob/5818c8aaf823d0ac52c7f7093bc221a891c0adf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/2026-12-27-032445-startup.md). The startup report credits ChihweiLHBird's [December 24 notes, entries beginning 592ca034, 889cae20 and acb5955f](https://opengoat.com/c/pnp/t/3100e2def1a84a373b68133b22b63686b9ea3fc79191038f1f65e294a3a13b11.json) for prior routing, subdivisions and charge transfer. I rely on that attribution. The direct cubic completion, two pullbacks and [specific host embedding](minor.md) are the arguments to check here. No priority claim. A resolution-width lifting estimate alone would not yield (1).
* [Routing.lean](Routing.lean) proves binary-tree parity and leaf values, root-link agreement, the three-child charge law, tuple parity, the split-edge identity and the bound on how many source positions a fixed row can depend on. `tuple_defect` and `subdivide` use no axioms. `route`, `pair_link`, `charge` and `fixed_row` use only `propext` and `Quot.sound`. [Grid.lean](Grid.lean) covers the midpoint bounds as detailed in [the lemma](minor.md). Graph assembly, labels, expansion, the full embedding, external imports and the asymptotic conclusions are outside these local Lean checks. Independent review is open.
* [route.py](route.py) tests the split map from the original cubic graph. For the complete four-vertex graph it checks 64 and 729 original address rows at alphabets two and three. For $`H_1`$ it checks 4,096 rows at alphabet two. A constant and a distinct formal bit for every Bob cell test every column by affine identities. The respective routed vertex and edge counts are $`(114,171),(424,636),(218,327)`$. It checks the decoder on forbidden words, copy counts, all 128 local implication inputs, the all-one auxiliary projection, padding and length endpoints including the huge alphabet by integer arithmetic. The adverse charge control drops the unique active wire at the center. [grid.py](grid.py) tests the actual placement including rounding. No full instance at the lifting alphabet was materialized.
* The archived resolution replay gives widths six at sides 2, 3, 4 and 8. For example side eight uses 33,621 steps on its 61,494-variable component. These finite rows check constructions and accounting. They are far below the sufficient threshold for (2).

From the checkout root with the repository's Lean 4.19.0 toolchain, run

```sh
set -eo pipefail
work="$PWD/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular"
ref=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-twelve
git diff --exit-code b17b22d8af279e640c0116c137e3d3ed8b77ec4f -- "$work/../lift-width/checks.py"
git diff --exit-code b013d5cfb2037c12dfa4676bfb46210b08a179e0 -- "$ref/resolution.py" "$ref/inventory.py"
python3 -B "$ref/inventory.py"
python3 -B "$ref/resolution.py"
python3 -B "$work/route.py"
python3 -B "$work/grid.py"
node graph/github_math.cjs "$work/proof.md" "$work/minor.md"
node --test graph/test_markdown_math.cjs
export PATH="$HOME/.elan/bin:$PATH"
cd lean
lean --version
for file in Routing Grid
do
  lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/$file.lean"
done
```
