# Four cases for the signed grid with polynomial box side

**Confirmed for the alternative obligation.** This checks the [polynomial-side argument](https://github.com/amcnamara/research-complexity/blob/84410d92d6aa57ff6c74a4feb996102fef47bfd8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin/result.md#polynomial-side) and [layout](https://github.com/amcnamara/research-complexity/blob/84410d92d6aa57ff6c74a4feb996102fef47bfd8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin/layout.md) in `bit-box-margin` at `84410d92d6aa57ff6c74a4feb996102fef47bfd8`. Fix a positive integer $c$, require $`S\le N^c`$ and $`|2d-1|/T\ge 1/2`$, and impose both same-half box promises in the question. The comparison is to the [common first bit](../../../../../../CONTROL.md) of all nonzero exact endpoints at locality at most $12$.

| Supplied full triangle | Radius | Verdict | Decisive check |
|---|---|---|---|
| None | $R=0$ | **Equivalent** | Each occupied box in the layout has a single full face. |
| None | $R=t-1$ | **Equivalent** | The same layout satisfies coverage with this header too. |
| Any | $R=t-1$ | **Equivalent** | Three copies and two public faces give margin at least $3/5$. The other direction ignores the address. |
| Any | $R=0$ | **In deterministic polynomial time** | The named box is charged. Its perimeter determines the answer even if the face votes incorrectly. |

Equivalence means uniform deterministic polynomial-time many-one maps preserving each promised side in both directions. The last entry is an upper bound. There is no separation claim. The algorithms get the entire print, with no randomness, error or promise recognizer. Any supplied face can be selected after the labels are fixed. No path or component is privileged.

**Independence.** The recorded freeze predates disclosure. I had reviewed the signed seam, relative margin and labelled trace arguments, among other earlier work listed in the freeze. I knew their basic constructions and had seen a related search lead. I used a new falsification test with that exposure. I checked the cell signs by telescoping, tested the perimeter matching by physical edges, and checked the two proposal compositions for all tags, including nonmutual proposals to zero.

## The common decoder

In counterclockwise order put $`e(0,1)=1`$, $`e(1,0)=-1`$ and set all other steps to zero. Summing around a triangle gives its signed contribution by direct inspection, including zero for repeated labels. Let $`h(x,y),v(x,y)`$ be the eastward and northward steps starting at a grid vertex. The two faces at a cell contribute

```math
 v(x+1,y)-v(x,y)-h(x,y+1)+h(x,y).
```

The southwest-to-northeast diagonal cancels. Summing over either dimension telescopes, leaving only the oriented perimeter of any rectangle. On the board the sole nonzero outer step runs east at the bottom from $`(W-1,0)`$ to $`(W,0)`$. Thus the left and right totals are $`1-d,d`$. In particular $T$ is odd. Equality at the stated margin would require $`T=2|2d-1|`$, which is even.

For any box of nonzero charge $z$, let $s$ be its right-half indicator. Sign agreement implies its entire half has the sign of $z$. Therefore

```math
 s\oplus[z\lt0]=[d\gt0].
```

On the right this follows immediately. On the left the test is $`1-d\lt0`$. The only positive integer missed by that test is $d=1$, which would make a charged left box impossible. Similarly at $d=0$ there can be no charged right box.

**Supplied face at zero radius.** Use its **cell** to find its unique box, even at a seam vertex. The box is occupied and coverage at $R=0$ forces a nonzero charge in that very box. At most $4S$ label evaluations suffice by the identity above. The right-half test with that charge works for every legal supplied address in $`O(S\,\mathrm{poly}(N))`$ time. This argument needs no margin.

For example take $`t=2,S=36`$, default interior $2$, and place upward label pairs $`1,0`$ on the seam at heights $`2,3`$ and $`6,7`$. Each gives a positive right face and negative left face. The exterior adds a positive left face. These are all faces, since the three listed binary edges are the only ones joining different binary labels. The charges are $`-1,2`$ in the two occupied boxes and the margin is $3/5$. Supplying the positive exterior face gives the wrong individual vote and the correct box vote.

## From every grid in the table to the common bit

Use the [pinned perimeter construction](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/boxes.md#pair-crossings-in-each-box). Reserve zero and $`8t^2S`$ positions, one per perimeter edge per box. A positive step receives an arc, a negative step sends one. Opposite traversals across a shared edge are paired externally, and zero sends the only exterior arc. Within a box link the $j$-th positive step to the $j$-th negative step whenever both exist, counting separately from the southwest corner counterclockwise.

Each supported position has exactly one external incidence. Internal links use the complementary incidence. If there are $I$ positive and $O$ negative steps, the surviving ranks exceed $`\min(I,O)`$ in the larger list. They are $`|I-O|`$ sinks for $`z=I-O\gt0`$ or sources for $`z\lt0`$. A neutral occupied box has no surviving rank. Put self proposals on missing incidences, blank positions and excess codes. A one-sided self proposal cannot become mutual at a supported position. Two self proposals make a loop. Zero has predecessor zero and a distinct reciprocal successor. Hence the complete set of other exact endpoints, across all components, has size

```math
 \sum_B |z_B|=|1-d|+|d|=|2d-1|\ge1.
```

Give each such endpoint the box side XOR its source indicator. They agree by the common decoder. This direction uses neither the supplied address nor the coverage or margin promises.

**Locality audit.** The [trace construction](https://github.com/amcnamara/research-complexity/blob/b0788d5989d3f34732c4eefdc782c913de70b683/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/traces.md) with its [support count](https://github.com/amcnamara/research-complexity/blob/1ab26ca31db20960d262f325e7ac7810cec5323b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-agreement/review.md#cost-including-wiring) applies to those explicit maps and the decoder. The full gate trace contains the two mutuality flags, zero test and label masked to zero at the source. Replace each mutual arc by a chain between full-trace hubs. A unary clock grows a prefix of the head trace beside the tail, switches at two full traces, then erases the tail prefix. Gate checks, absent-bit zeros and the opposite full register's output pins determine each prefix by induction. The full register and direction determine the underlying arc, even for an empty prefix. Interiors have both incidences and loops give cycles.

For each failed-test bit $b$ the added triple updates in either direction by $`(a,u,v)\mapsto(b,a\land\neg v,u)`$. Composing across an incident mutual pair forces $`u=b\land\neg u`$, hence $`u=b=0`$. Applying this at both ends forces both triples to vanish. Illegal words have no mutual edge. Missing hub proposals can only close a loop if both are missing. Moving the masked label to the first coordinate and XOR-translating the known hub to zero preserves that coordinate, all endpoints and the three source tests.

Count the union of inputs over branches per data output. Two tag bits, two clock ends, three clock neighbors, one directional hub flag, two corresponding register bits and two rule inputs total at most $12$. A present input uses one opposite pin in place of the parents. Clock, tag, failed-test and remaining triple outputs fit as well. The linear number of bits and explicit tables are priced below.

## From the common bit to three grid cases

Take $m$ input bits, $`V=2^m`$ vertices and only mutual arcs. Write $p$ for the number of sinks and $n$ for the number of sources other than zero. Each arc contributes equally to total indegree and outdegree. The known source accounts for one, so $`p=n+1`$ and $`E=p+n\ge1`$. Isolated words and loops are harmless. Let $b$ be the common first bit.

**All faces in the layout.** Use $`S=36,t=2V+2`$. For each nonzero vertex $v$, use the half $s$ given by its label XOR its source status. Its incoming and outgoing columns are $`2v+s(t+2)`$ and the next column. The last possible left column for a pair is $`2V-1=t-3`$. Right pairs start at $`t+4`$ or later and end by $`2t-1`$. This leaves the bottom inlet in columns $`t-1,t`$ and a spare right site at $`t+2`$. Zero sends up column $`t-1`$. A mutual arc from $u$ runs up its outgoing column, along row $`u+1\le V\lt t`$, then down its head's incoming column. Join the bottom tracks of a vertex with both incidences. A vertex with neither uses no port.

Distinct tails have distinct rows. Every vertical column has at most one route. At a turn both the row and column belong to that arc, so only two through routes can cross. Their two entrances are adjacent and can each turn to the adjacent exit. Switching paths need not preserve connectivity. The following local checks ensure it preserves the entire set of full faces.

* The middle edge at side offsets $`17,18`$ is $01$ for entry and $10$ for exit in counterclockwise order. Adjacent tiles agree at every shared vertex by reversal. A blank tile has no binary labels. A single port with interior $2$ gives exactly the one incident full triangle, positive for entry and negative for exit.
* With one entry and one exit, the auxiliary carried perimeter label changes only across those edges. On the first inner ring use its nearest-side projection. Corner ties agree. Fill the rest of the interior with zero. Any face containing a $2$ must touch the boundary. In a noncorner boundary cell containing a $2$ the boundary step is outside the two changes, so every binary vertex in that cell has the same label. A corner cell has three boundary labels $2$. The same argument covers the $`72\times36`$ inlet with bottom offsets $`35,36`$ and top offsets $`17,18`$, both $01$ left to right. Its bottom edge is exactly the required exterior pair. Neither side of the internal seam gains a face.
* A crossing consists of two disjoint three-square turns in a $`3\times3`$ array of squares of side $12$. They use opposite corners and separate side middles. The outer offsets are $`12+5,12+6`$. All six used squares are two-port tiles. The other three are blank. Unit cells respect every subdivision, so the local checks account for every triangle.

**No address, each radius separately.** Exactly the $p$ sinks contribute positive faces in half $b$, and the $n$ other sources contribute negative faces in half $`1-b`$. They occupy distinct boxes. The right sum $d_0$ is $p$ for $b=1$ and $-n$ for $b=0$. Thus $`|2d_0-1|=E=T`$, even with additional disconnected paths. Each occupied box covers itself for $R=0$. For $R=t-1$ print that field instead, with all charges and the population unchanged.

**Supplied address, maximum radius.** Use two tag bits. Keep one forward copy, one reversed copy, a second forward copy and an idle tag of loops. Retain the low word's first bit as the label. Join the reversed zero to the second forward zero by overriding exactly the reversed successor and the second forward predecessor. Those incidences previously proposed self without being mutual. A nonzero word proposing zero cannot acquire a new reciprocal edge, since the new references cross tags only between zeros. The two joined zeros become transit vertices. Only the first zero remains distinguished. Every other original endpoint has two copies of its original orientation and one of the opposite orientation. No other word becomes an endpoint.

Recompute the half after reversal. The new sink and other-source counts are $`2p+n,2n+p`$, both positive. The two halves therefore both have charge of the required sign. For $`t'=8V+2`$ the spare box in column $`t'+2`$, row zero is blank before the patch. Give local vertices $`(16,16),(17,17)`$ labels $0,1$. The only new full faces are the two at their common diagonal, with counterclockwise words $021$ and $012$. Both are in the right half. Supply the lower triangle in cell $`(36(t'+2)+16,16)`$. Its address and labels are independent of $b$. The patch is neutral and the charged right box guaranteed above is at most $`t'-1`$ boxes away in the same half. The new radius field is exactly $`R=t'-1`$.

```math
 d'=3d_0-1,\qquad
 |2d'-1|=3E,\qquad T'=3E+2,\qquad
 \frac{|2d'-1|}{T'}=\frac{3E}{3E+2}\ge\frac35.
```

This preserves the decision including $`d_0=0,1`$. Two extra faces with just one copy would give $1/3$ when $E=1$. Three copies also ensure a nonzero right box for both bits. The public pair fails coverage at zero radius. It supplies no converse for that row.

## Whole-print accounting

Let $`\ell`$ be binary length with $`\ell(0)=1`$. Write $`P=\ell(2W),Q=\ell(W),i=P+Q`$, let $g$ count binary gates and $a$ indicate the presence of the address. Including two available constants gives

```math
\begin{aligned}
 w &= \lceil\log_2(i+g+2)\rceil,\\[0pt]
 N &= 2(\ell(S)+\ell(t)+\ell(R))+3+i+g+2\\[0pt]
   &\quad +g(2w+4)+2w+a(i+1).
\end{aligned}
```

This charges all length prefixes, unary counts with terminators, names, tables, output indices and the optional cell with triangle bit. Test syntax and the side cap before any side-length loop, even off promise. The output pairs $00,01,10,11$ encode $0,1,2,2$ respectively. The boundary override uses the coordinates directly.

* **Grid to tables.** The port width is $`\lceil\log_2(1+8t^2S)\rceil=O(P)`$. A constant number of schoolbook products and divisions for address conversion cost $`O(P^2)`$ gates. Two unrolled scans of $4S$ steps compute the selected rank and find the opposite rank. Each position needs $`O(g+P)`$ gates for coordinates, label evaluation, counts, comparison and selection. External mates reverse the within-side offset $j$ to $`S-1-j`$. Thus input width plus binary gates is $`r=O(P^2+S(g+P))=O(N^{c+1})`$. The trace has $`O(r)`$ wires, clock bits and constant-size checks, with unrestricted wire reuse. For both maps, tabulate at most $`2^{12}`$ patterns per output and write at most $12$ names of $`O(\log(r+1))`$ bits each. Total output is $`O(r\log(r+1))`$ bits. The number of boxes never enters as an enumeration cost.
* **Tables to grid.** Both explicit maps have a constant truth table bound per output. Expanding them costs $`O(m)`$ gates. Testing mutuality and the tag overrides uses constantly many evaluations and $`O(m)`$ further gates. A coordinate picks a box by division by $36$ with a bounded remainder. Subtract the half offset, check the candidate owner and its orientation, and use the incoming or outgoing neighbor to find the vertical interval. A positive row has just one possible horizontal tail, its row number minus one. All comparisons, additions and shifts cost $`O(m)`$ gates in total. The label at an offset is a fixed finite tile lookup, including the inlet and patch exceptions. Either incident tile can be used at a shared vertex. The two coordinate widths and binary header use $`O(m+1)`$ bits, and $`g=O(m)`$. Hence the entire output including the optional address uses $`O(m\log(m+1))`$ bits. The input already lists $2m$ outputs and their wiring. Even at $m=1$, $`t\ge6`$ gives $`i\ge17`$ and a header of at least $23$ bits, so $`N\ge42\gt36`$ before counting gate and output fields. The smallest exponent $c=1$ needs no padding.

All descriptions are produced uniformly from the printed lists in polynomial time. Syntax errors may use fixed outputs and mixed instances require no correctness test.

## What was verified

[Flux.lean](Flux.lean) checks all label triples, the rectangle identity for arbitrary dimensions and labels, and the sign decoder for a nonzero box in a finite sign-consistent half given its total. [Tags.lean](Tags.lean) checks the known source, both mutuality flags for every word, the joined zeros and the arithmetic conditional on the endpoint balance and per-endpoint face counts. The seven printed declarations use at most `propext`, `Classical.choice` and `Quot.sound`. The incidence construction, tile proof, full trace conversion and time and print bounds above are hand arguments.

* [fixtures.py](fixtures.py) varies five cut edges, including one ending at a box junction, and three optional diagonal pairs on $`t=2,S=36`$. Unused vertices have label $2$. The exceptional labels can be printed by equality tests for the marked vertices. The test uses the signed product of the three label differences divided by two and matches external ports by physical edge, then checks both mutuality compositions on the padded code space. Of $1,944$ fixtures, $928$ have conflicting signs within a half and yield both bits among the surviving ports. For the legal cases, $114$ zero-radius fixtures give $966$ addresses, including $159$ with a sign opposite to the box. At maximum radius $251$ fixtures give $2,361$ addresses, including $320$ in neutral boxes. Both bits occur for each adverse case. Both radii and both answers occur with $`2|2d-1|-T=\pm1`$ when testing the threshold from either side.
* [tiles.py](tiles.py) uses the [cited generator](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/routing.py) as the object under test. It checks every side label and counts triangles independently by inversion parity on all $25$ tile states, the inlet and the public patch. Separately drawing the routes edge by edge agrees with the local state rule on ten layouts with $249$ crossings and $62$ faces including patches. These include a single answer, detached endpoints, cycles, a loop, isolation and a mixed control. The pinned parent's [copy replay](https://github.com/amcnamara/research-complexity/blob/84410d92d6aa57ff6c74a4feb996102fef47bfd8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin/copies.py) also passed on $3,072$ raw proposal pairs and $156$ layouts. All numerical tests are finite.

Run from the checkout root in Bash with the named Git objects and the built sibling Mathlib. The parent replay is restricted to its copy and layout checks.

```sh
set -eo pipefail
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-box-side
parent=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin
pin=84410d92d6aa57ff6c74a4feb996102fef47bfd8
pkgs=$HOME/Workspace/math/.lake/packages
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
check_lean_file() {
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$@"
}
unset PYTHONOPTIMIZE
git show "$pin:$parent/Copies.lean" | check_lean_file --stdin
git show "$pin:$parent/copies.py" | python3 -B -
check_lean_file "$here/Flux.lean"
check_lean_file "$here/Tags.lean"
python3 -B "$here/fixtures.py"
python3 -B "$here/tiles.py"
```

## Comparison and limits

[Friedl, Ivanyos, Santha and Verhoeven, v1, Definition 8 and Theorems 1–2](https://arxiv.org/pdf/quant-ph/0505185v1#page=5) give signed simplicial flow and boundary cancellation. [Goldberg, v1, Definition 1.7](https://arxiv.org/pdf/1506.04882v1#page=4) orients a path across bichromatic edges. [Kontogiannis, Panageas, Pollatos and Yan, v3, Section 4, Theorem 4.2 and Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=19) already give a circuit-specified routing and signed endpoint correspondence. I checked the literal halves, perimeter matching, spare faces, coverage and explicit costs separately. The [earlier seam comparison](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/boxes.md) already has the basic placements and triple construction. This check attributes those ingredients to their sources.

Program and history searches used signed boxes, margin, Sperner boundary and common endpoint terms. The local history index reported staleness and the DOI search fell back to lexical matches. The academic graph used arXiv release 316 through 25 December 2026, S2AG CS 10 November 2026 with citing years from 2020, and Crossref links from July 2026. Reference and citation checks gave no usable edges for the three preprints, the [signed-flow journal identifier](https://doi.org/10.1007/s00224-008-9121-2) or the indexed DOI of the signed correspondence preprint. I did not reconcile the journal text with the preprint. Priority is open.

This confirms only the four rows above. A change of radius can leave a supplied box neutral. A change of side bound can make the two scans too expensive. No verdict here covers other margins or parameter ranges. The equivalences transport a separator if one exists. They do not establish the complexity of unrestricted common-bit separation, nor preserve a chosen search path.
