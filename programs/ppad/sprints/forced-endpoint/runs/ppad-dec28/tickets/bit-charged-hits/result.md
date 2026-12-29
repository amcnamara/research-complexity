# A large hitting list after shared inspection

**Candidate for the alternative obligation.** On either fixed decision side there is a family of signed grid prints with one fixed full face in a neutral box such that **every** shared adaptive tree of at most $`\lfloor N/2\rfloor-4S`$ combined printed-bit and vertex-label probes has a transcript with at least $`R^2/N^8`$ **pairwise disjoint nonempty sets of charged boxes**. Consequently a list meeting every surviving set must have at least that many boxes. This uses the [signed printed problem](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions) with **polylogarithmic box side**, variable crossing positions and neutral occupied boxes. The side is not fixed at 36 and one vertex does not in general reveal a side current. The [previous example](https://github.com/amcnamara/research-complexity/blob/5cb0f9a23d957397ac05a9931fcca9f16fcb2e76/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-ports/result.md) loses its hitting number as soon as its offsets are read.

There is a further candidate consequence for the **bit itself**. Allow a common inspection followed by a different adaptive tree for each word, including arbitrary printed-bit reads in that second tree. With the shared budget above and $`4S`$ probes per word after it, the length of the word must be at least $`2\log R-O(\log N)`$ even if acceptance need never exhibit a box. The proof below allows more probes in both stages. It does not put the choice of word before the first tree. This distinction is essential.

## Parameters and quantifiers

Use binary logarithms and sufficiently large integers $s$. Put

```math
\begin{aligned}
 j&=2^s,\quad n=2^j,\quad t=2^n,\quad R=2^{j^2},\quad S=36j^{22},\quad W=tS,\\[0pt]
 b&=n/j^{18},\quad Q=4b,\quad K=32Q^2,\quad B=8K,\quad D=8B,\\[0pt]
 r&=R/(Dn^2),\qquad J=t/(2R).
\end{aligned}
```

All divisions displayed here are exact. The resulting length is $`N=(4+o(1))nj^2`$. Thus $`R=2^{(\log\log t)^2}\lt t`$ and $`\log R/\log N\to\infty`$. The post-inspection budget $b$ eventually exceeds $`4S`$.

A proposed bit is fixed. The first tree sees no word. Its branch can depend arbitrarily on the previous replies. Each word then specifies an unrestricted second tree, given the entire first transcript. Count every read including preprocessing. Reuse and local computation are free. On each promised input on the proposed side at least one word must accept. On every opposite promised input all words must reject. No answers are required on mixed endpoint inputs. In the argument a common first transcript is possible on both signed sides, even when the first tree is designed for just one proposed side.

## Filling a partly observed print

We first give a way to realize any short control string after the direct reads of the first tree have been answered. These replies are fixed in advance. The completion can depend on the final transcript. In particular a single distribution on completions for each string will make all projections of up to $b$ additional printed bits independent of that string.

### An XOR forest

Set

```math
 G=nj,\qquad F=n/j^6,\qquad e=\log F=j-6s,\qquad A=2G-F .
```

Use a bank of $F$ constant gates whose values are the parities of their zero-based positions. Align its start to a multiple of $F$ with fewer than $F$ padding gates. Follow it by layers of $`G,G/2,\ldots,F`$ consecutive XOR gates, hence $A$ gates in all. Every layer is aligned. In the reference print, every layer also evaluates to the parities of its positions. In layer one select bank positions zero and the desired parity. In later layers use every wire of the previous layer exactly once. For a layer of width $w$, give the $`w/2`$ odd outputs mixed pairs of predecessor values. Give half the remaining outputs pairs of zeros and half pairs of ones. There are exactly $w$ available inputs of each value and all widths are divisible by four. Here odd refers to the parity value.

Answer every read of the print from this fixed template, including all the logic after the forest, the dimensions and the supply. The reference print need not itself obey the geometric promises. The only positions subsequently allowed to change are the low $e$ bits of **both** wire indices of each forest gate. Flipping one such bit stays in the same aligned group of earlier wires. On unchanged earlier layers it reverses the value of the selected input.

Allow the first tree up to

```math
 p_*=\lfloor(1-1/j)2eA\rfloor
```

probes of both kinds combined. At least a fraction $`1/j`$ of these index bits remain unread. Some single layer has at least this unread fraction. Within it every root has equally many ancestors and each ancestor belongs to exactly one root. Thus at least $`F/j`$ roots have a free index bit in that layer. Choose one such bit for each of those roots. All choices can be toggled independently. Earlier values are fixed, and the later XOR paths to different roots are disjoint. We do not change any other layer. This last restriction avoids interference between reroutings.

### From free roots to controls

The following two maps are fixed parts of the printed labeller. Their construction uses no knowledge of the tree. Partition the roots into $`M=F/j^8=n/j^{14}`$ groups of $`j^8`$ bits. At least $`M/(2j)`$ groups have at least $`j^7/2`$ free bits, by bounding the contribution of all other groups by half the guaranteed total.

Within each group make $`j^3`$ subgroups of $`j^5`$ bits. A group meeting the last threshold has at least $j$ subgroups with at least $`j^3`$ free bits. Otherwise it has at most $`j\cdot j^5+j^3\cdot j^3\lt j^7/2`$ free bits eventually. Take each subgroup's Hamming weight modulo $`j^3`$. The free bits can realize every residue in each of those subgroups by adding from zero through $`j^3-1`$ ones to the fixed weight. View the residue as a symbol in the binary field of size $`j^3`$ by its bits.

For distinct field points $`a_i`$ define the first $d$ moments of symbols $`x_i`$ as

```math
 \left(\sum_i a_i^h x_i\right)_{0\le h\lt d}.
```

Any $d$ columns are invertible by the Vandermonde determinant. Use all $`j^3`$ field elements as points and $`d=j`$. Retain one fixed basis bit from each of the $j$ outputs. In each good group these $j$ bits can be set arbitrarily with the other groups unchanged. Choose a fixed realization for each possible symbol in each good group, after the first tree. Leave other groups at reference values.

Regard those $M$ group outputs as symbols of the field of size $`2^j`$. Use distinct points forming a binary subspace of size $M$ and take the first $`m=M/(4j)`$ moments. The $`mj`$ output bits are the controls, padding unused bits by zeros. There are at least $`2m`$ good groups. For any desired controls, sample the good symbols uniformly among all solutions, with the bad symbols fixed. On any set of at most $`b\le m`$ good groups the marginal is independent uniform. Indeed, after fixing those values at least $m$ free columns remain, and every right side has exactly the same number of completions. In particular **every** choice on such a set extends.

Each variable printed bit is now a fixed function of one group symbol or constant. Thus for any fixed control the post-tree direct reads can be simulated by an independent uniform symbol per good group with consistent reuse. The law of every adaptive path is the same, since on that path all label responses at fixed control are deterministic and at most $b$ symbols are used. Conversely any simulated path can occur at that control if its labels agree. The simulator's entire random tape need not encode a legal print. The actual source distribution on completions is fixed once per control, independently of every word.

### Size of the maps

Computing subgroup weights costs $`O(F\log j)`$ binary gates by ripple addition. The first moments cost $`O(Mj^4(\log j)^2)`$ by direct multiplication by constants and addition in a binary basis. Both are $`o(n)`$.

For the outer moments transpose a linear evaluation circuit for polynomials of degree below $m$, padded to $M$. Here is the cost argument. A binary subspace of dimension $h$ has a monic vanishing polynomial that is a sum of powers $`X^{2^i}`$ for $`0\le i\le h`$. Start with $X$. On adding a basis vector $v$ replace $P$ by $`P(X)(P(X)+P(v))`$, which preserves this form by squaring in characteristic two. On a coset only the constant term changes. Split the evaluation domain into the two child cosets recursively. Reduce the current polynomial modulo each child's vanishing polynomial by monic long division. At a node of size $u$ this takes $`O(uj)`$ field additions and constant multiplications by sparsity. Leaves give the desired values. The whole tree costs $`O(Mj^2)`$ field operations. Reverse each scalar edge preserving its coefficient and sum incoming contributions, with zero for unused inputs. Expansion into weighted paths gives the transposed matrix, precisely the moment map on retaining the first $m$ coordinates. Its cost is linear in the number of original edges, also with fan-out. A fixed field multiplier is a binary linear map of cost $`O(j^2)`$. Thus $`O(Mj^4)=o(n)`$ gates suffice. All constants and all wiring are included. This is the elementary additive evaluation construction. No efficient method of finding free roots is required of the labeller.

## A common transcript of label probes

Use box coordinates $`(x,y)`$ with $`-t\le x\lt t`$, $`0\le y\lt t`$, lower left vertex $`((t+x)S,yS)`$. Keep all southwest to northeast diagonals. The exterior is $`2`$ except at $`(W-1,0),(W,0)`$ marked $`0,1`$. In box $`(2,0)`$ mark just the local vertices $`(16,16),(17,17)`$ by $`0,1`$ and supply the lower of the two full faces along their diagonal. This pair is neutral and independent of everything else.

### Sparse crossings in the bottom strip

The first part of a path carries the single incoming exterior unit to the array described below. In this part use interior labels $`2`$. On a used shared side mark just two consecutive vertices, in order $`01`$ counterclockwise at the receiving box and $`10`$ at the departing box. Allow $`L=j^{22}`$ disjoint candidate pairs, at offsets $`4+3i,5+3i`$ in increasing order along the side for $`0\le i\lt L`$. Each is far from the corners. Each vertex examines at most one candidate on one edge. Each mark creates exactly one full triangle on each side of that edge, with opposite signs. There are no others from these marks since no triangle can meet two distinct pairs. The exterior edge creates one positive face in box $`(-1,0)`$. Its endpoint at a corner does not create another full face. Each path box has one entering and one leaving port, hence zero charge. At the very end the last outgoing pair will have a fixed middle position matching an ordinary array tile. Its receiving side uses that tile's fill.

For the bottom path use $b$ successive vertical and horizontal legs in pairs. Starting at $`(-1,0)`$ go up to $`y_1`$, left to $`x_1`$, up to $`y_2`$, left to $`x_2`$, and so on up to $`y_b`$, left to $`x_b`$. For index $i$ from one to $b$ choose $`y_i`$ and $`-x_i`$ independently in the integer interval $`[4bi,4bi+2b)`$. The strict growth makes the path simple. All these coordinates have magnitude $`O(b^2)\ll R`$. The next vertical leg goes up to row $`Y-1`$ where $Y$ will be selected in $`[R/4,R/2)`$. Finish horizontally to column $`1-D`$ in that row and exit north into the array. Omit a zero-length horizontal segment. This final row lies above all previous bends. All path boxes are in the left half.

### Exposure rule

Always answer the public exterior and pair correctly. Reserve rows from $`R/4-1`$ upwards for the final connector and arrays, except that the last vertical leg can extend there. Treat every candidate port vertex on that vertical leg's possible columns by the same rule as any other bottom path vertex. More precisely apply the following rule to horizontal box sides (northward steps) in columns from $`-4b^2-2b`$ through $`-1`$ below row $`R/2`$, and to vertical sides (westward steps) in the bottom bend area up to row $`4b^2+2b`$. All other unassigned queries receive $`2`$. The final row, its exit and all array vertices will be placed away from every probe of the first tree. For a horizontal side at height $`yS`$, the edge being queried would run from box row $`y-1`$ to row $y$.

For each such edge record distinct tested candidate positions. Answer $`2`$ through the first $`L/2`$ distinct positions. On attaining that threshold call the edge heavy. Choose one still untested position and settle whether that edge is actually traversed, as described next. All subsequent answers there are the corresponding two marks if used and $`2`$ otherwise. The number of heavy edges is at most $`2N/L=o(b)`$.

When an edge becomes heavy, finalize **one more** of the $`2b`$ initial legs in order, even if it is unrelated. The newly chosen endpoint coordinate becomes the transverse line of the next leg. Choose it different from the transverse coordinates of all heavy edges of that next orientation so far, including the current query. There are fewer than $b$ exclusions in an interval of size $`2b`$. Membership of the heavy edge is now determined by the already finalized legs. Indeed the immediately next leg avoids this edge by the choice just made, and every later line, including the final vertical line, will also be chosen subject to this exclusion. The last horizontal connector is placed in an untouched row. Earlier decisions cannot be disturbed. Finish the remaining legs after the transcript with the same exclusions.

For every light edge fewer than half the positions are forbidden. Choose a default position minimizing the number of light edges on which it is forbidden. There are at most $`N/L`$ such edges by summing the sizes of the forbidden sets. On these exceptions choose any still available position. Store only the default, those exceptions and the heavy positions in the controls. This deals even with adaptive repeated reads of one vertex and queries of both members of a pair. No independently sampled label values are being assumed.

### An untouched array region

In each strip indexed by $`0\le h\lt J`$ use an array whose lower left box is $`(-Dr,Y+hR)`$, with width $`2Dr`$ and height $`Dr=R/n^2`$. Use the same $Y$ everywhere. Allow $`Y=R/4+4Dr\,i`$ for $`0\le i\lt n^2/16`$. Reserve rows $`Y-1`$ through $`Y+Dr`$ inclusive in each period, including all incident boundary vertices. A queried vertex belongs to the reserved rows of at most one choice, even allowing either incident box. Since $`N\lt n^2/16`$ eventually, one choice has no probe. Choose it now. The last vertical line, already kept away from all heavy edge tests of its orientation, can end at that height. Any earlier light probes on this line are avoided by the position rule. The final row can run in either horizontal direction. No labels on its exit or the arrays have yet been read.

The construction fixes the entire bottom path and its marks before choosing any array data. Each first reply therefore holds on **every** completion below. The use of a reference print together with deferred choices for labels is valid by induction along the transcript. It does not give an oracle inconsistent with a final legal input.

## Installing the hidden charges

Use the [two current fields](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/currents.md#fields) and [block routing](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/tiles.md#a-block-with-four-signed-port-counts) with the parameters above. The first field is used in strip zero. All later strips are identical copies of the second field. Each site of the $`2r`$ by $r$ current grid occupies a $D$ by $D$ block of boxes. The exterior inlet of site $`(r-1,0)`$ enters its first south lane in column $`1-D`$, exactly the end of our path. This is the only connection outside the arrays.

For clarity, for each $`z=(i,l)\in[r]^2`$ use sites $`(r-1-i,l)`$ and $`(r+i,l)`$, one per half. Here $`[r]=\{0,\ldots,r-1\}`$. With bit $`\beta`$ send one unit from the site in half $`1-\beta`$ to the site in half $`\beta`$. In the first field also send the inlet unit from its inlet site to the same destination. Take horizontal then vertical routes. Add the oriented difference of two dual corner heights on each internal edge, zero boundary heights, as in the cited table. These differences telescope and preserve charges. Heights in $`[0,4K)`$ give magnitude at most $`4K+1\le B`$.

The block routing pairs incoming and outgoing lanes by rank and terminates only the excess lanes. Read just the four incident currents for a block. The fixed tile calculation extends to side $S$ by using offsets $`S/2-1,S/2`$ and for a crossing the middle third on each side with subtiles of side $`S/3`$. At a transit carry the last binary perimeter color to the adjacent inner layer by projection, filling deeper vertices with zero. At a corner the projections agree. A boundary cell with a $`2`$ sees no change of the carried color away from ports, and inner cells are binary. At a crossing the two turns in disjoint corners use the same transit fill. At an end all interior labels are $`2`$ and its port gives one full face. Thus no internal wire gives a full face in these arrays. The unchanged [lane calculation](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/tiles.md#a-block-with-four-signed-port-counts) gives two positive terminals in half $`\beta`$ and one negative in the other half in the first array, and one of each in all others.

The oriented step $`[01]-[10]`$ sums to the signed contribution on each triangle. Interior edges cancel. The right total $d$ and left total $`1-d`$ give vote excess $`2d-1`$ when the vote is right-half membership XOR negative sign. Here every array terminal votes for $`\beta`$, all nonzero charges have one sign per literal half, and every other occupied box is neutral. The latter boxes, including the supplied pair, have a same-half charged terminal in the first array within distance $R$ in the maximum norm. Indeed all their coordinates in box units and those of the first terminals lie between $`-R/4`$ and $`R/4`$ horizontally and between zero and $`3R/4`$ vertically for large sizes. For $`T_0`$ neutral occupied boxes the full population is $`2J+1+2T_0`$ and the margin is $`(2J+1)/(2J+1+2T_0)`$. Since $`T_0=O(R+b^2)`$, the deficit is below $`2^{-N^\alpha}`$ eventually for every fixed $`0\lt\alpha\lt1`$. Exact unanimity is not used. This placement of the supplied face is allowed by the arbitrary-answer quantifier.

For two different addresses the distinguished blocks in each half are disjoint, in every strip. Only these blocks contain charges. Therefore **at the same first leaf** there are at least $`r^2=R^2/(D^2n^4)\ge R^2/N^8`$ disjoint charged sets on each side. This proves the hitting-list assertion independently of any post-inspection probability estimate.

## Charging the labeller

The controls encode the path coordinates, a padded list of at most $b$ exceptional edge records including heavy ones, a default position, translation, address, bit, mode and height coefficients. All bottom edge keys use coordinates relative to the seam or bottom with $`O(j^2)`$ bits. For the two height arrays use distinct keys including the type, and one polynomial of degree less than $`2Q`$ over a binary field of dimension $`2j^2+5`$. This fits all corner keys. Its independent uniform coefficients give independent uniform evaluations at any $`2Q`$ distinct keys by interpolation. Take low bits to give either the interval $`[K,2K)`$ after adding $K$, or the full range $`[0,4K)`$ in the other mode. Every prescription of at most $`2Q`$ interior heights in the full mode extends. Boundary heights remain zero.

This takes $`O(bj^2)=o(mj)`$ bits. Every bit is a forest decoder output, including the mode and address. There is no duplicate printed control field. Hardwire a single layout for all choices. Check the bottom segments and dictionary by parallel equality and interval tests and ORs on the short coordinates. Division of vertex coordinates by $S$ uses division by 36 with a constant size remainder circuit per input bit and a power of two shift. Full-width subtraction, comparison, clipping and exterior tests cost $`O(n+\log S)`$ gates. Strip selection and block indices use shifts and masks. Only the low $`O(j^2)`$ bits are needed thereafter. For block routing, a column identifies a possible vertical lane, an initial row a horizontal lane and a joining row its rank. The four side counts give the corresponding tracks by constant many prefix sums and interval tests as in the pinned construction. Tile labels use comparisons with the corners, ports and inner ring or a constant number of subtile tests. No loop of length $D$ or $R$ is needed. At an incident boundary choose one box by a fixed tie rule, with the inlet and its crossing prescribed consistently. Horner evaluation at constantly many corners costs $`O(bj^4)=o(n)`$ gates by schoolbook binary field arithmetic. Entries, padding, fixed coefficients, all decoder logic and both label outputs are charged.

With $`I=\ell(2W)+\ell(W)`$ coordinate wires, ordinary binary length $`\ell`$, gate count $`g=A+O(n)`$ and $`\lambda=\lceil\log(I+g+2)\rceil`$, the print is exactly

```math
 N=2(\ell(S)+\ell(t)+\ell(R))+3+I+g+2+g(4+2\lambda)+2\lambda+(I+1).
```

This includes the geometry, both unary counts, every truth table and both index fields even on constant gates, both output references, and the cell and triangle index. Wires zero and one are constants. We have $`\lambda=j+O(\log j)`$ and $`p_*/N=1-O((\log j)/j)`$. In particular the requested budget fits, even allowing $`\lfloor N/2\rfloor`$ shared reads and $b$ more per word. There is no assertion about reading the entire print.

## From a common tree to bit certificates

The hitting bound alone forces a long word if it must index a candidate box at a leaf followed by its actual perimeter check. A full audit costs $`4S`$ requested vertex labels. Reject zero charge and use the half XOR negative charge otherwise. The sign promise and the integral totals $`d,1-d`$ make this sound. Two offsets relative to the supplied box always suffice by coverage. This upper test works regardless of which eligible face was supplied.

For arbitrary second trees an additional argument is needed. Fix the common transcript constructed above, and for each address and proposed side sample the height coefficients in the first mode. Conditional on those controls use the uniform completion from the forest construction. This is **one source law per address shared by every word**. Replace each word's direct reads by the independent group simulation conditional on the control. A label outside the arrays is known from the common construction. Inside, at most four full current queries suffice. Thus a word gives a randomized current tree of at most $Q$ probes. Fixing its direct simulation tape gives a deterministic tree. Any path of the fixed tree on a possible opposite field can be realized by a legal opposite print, since at most $b$ group values are needed in addition to those controls. This preserves soundness. Completeness is used only after averaging over tapes.

Here is the [current comparison](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/currents.md#count-a-prefix-before-it-hits) applied to that tree. A probe hits an address if one of its sites is within $Q$ of either endpoint of the queried edge. A trace hits at most $`H=4Q(2Q+1)^2`$ addresses. For a prefix avoiding the source address, compare with a uniform reference address on the opposite side and independent heights in $`[K-4Q,2K+4Q)`$. At least half the reference addresses avoid the prefix. For each such address the [integral correction](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/currents.md#a-change-invisible-on-given-edges) shifts at most $`2Q`$ touched heights by at most $`4Q`$ in absolute value. In brief, deleting the queried edges leaves the hidden sites connected via intact rows and a column. Route the charge difference there. The residual is a circulation with a dual potential. On queried edges the potential differences have magnitude at most four, so in each queried dual component anchor at zero at a boundary point if present or at an arbitrary point otherwise. This gives the bounded translation and preserves queried currents.

The injection of the touched height assignments costs a likelihood ratio at most $`(1+8Q/K)^{2Q}\le2`$. The reference can use full independence because each individual queried prescription extends in the full mode. Thus the source probability of any avoiding prefix is at most four times its reference probability. Acceptance without a hit contradicts soundness. Summing the disjoint prefixes immediately **before** the first hit bounds the acceptance probability at address $z$ by four times the probability a reference trace hits $z$. This comparison holds for each fixed tape. Average, then sum over addresses. Each word covers total probability at most $`4H`$. With $`M_w`$ words, completeness on the actual source laws gives

```math
 r^2\le 4H M_w,\qquad
 M_w\ge\frac{R^2}{4H D^2 n^4}\ge\frac{R^2}{N^{11}}
```

eventually. Hence the length is at least $`2\log R-11\log N`$ for fixed length words, losing at most one bit for variable lengths. Either side can be the proposed one.

**Remaining implication.** The shared inspection can be chosen for each proposed side. If the word itself selects the preliminary tree, the chosen heavy edges, unused rows and free index positions can all change. The argument gives no common source law across those preliminary trees, and summing their separate completeness conditions would be invalid. No lower bound for that full half-inspection model or unrestricted polynomial time follows. In particular the direct-read projection guarantee is local to the selected common leaf, unlike an exact global projection through half the print.

## Prior work and coverage at wind-down

I wrote the [previous port count](https://github.com/amcnamara/research-complexity/blob/5cb0f9a23d957397ac05a9931fcca9f16fcb2e76/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-ports/result.md), the [constant fraction construction](https://github.com/amcnamara/research-complexity/blob/978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/result.md) and the earlier current argument. Before comparison I expected dispersed shifts and turns to be needed and identified a direct read of the final turn as a likely shortcut. Here the unresolved controls are selected after a **shared** transcript. The smaller constant-fraction result allowed a separate first tree per word. The supervisor's restart refinement concerns known single-label port tests. The present variable positions change that hypothesis. The [prior projection obstruction](https://github.com/amcnamara/research-complexity/blob/736660f28172d48deabb3f76dd17027d1d4e1188/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-majority-inspection/projection.md) does not apply to the conditional distribution after choosing a common leaf.

[Gerbner et al., v2, proof of Theorem 1.2](https://arxiv.org/pdf/1211.3000v2#page=8) use a path adversary. Here many light observations are avoided by one default position and a list of exceptions. Compare the block and cycle arguments of [Kamp and Zuckerman, Section 3](https://www.cs.utexas.edu/~diz/pubs/erf.pdf#page=6). Only exact attainability of residues is required here. The sparse polynomial calculation uses standard [additive evaluation](https://doi.org/10.1109/TIT.2010.2079016), with the needed cost derived above. [Friedl et al., Definition 8](https://arxiv.org/pdf/quant-ph/0505185v1#page=5) give signed boundary flow. [Kontogiannis et al., v3, Section 4](https://arxiv.org/pdf/2609.23879v3#page=19) and [Lemma 4.5](https://arxiv.org/pdf/2609.23879v3#page=28) are prior for broad signed endpoint correspondence. The vote calculation is discrete. No withdrawn analytic degree claim is used.

I checked program, semantic and history matches and the [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) with arXiv 316 through 25 December 2026, July Crossref links and S2AG computer science from 10 November 2026 with citing years from 2020. In both directions the additive transform DOI had 52 S2AG citing papers and zero references. The conference cycle comparison had 20 and zero, with no journal corpus ID found. No S2AG edges appeared for the path preprint, signed flow preprint or journal entry, or signed correspondence preprint. The path journal DOI had no linked corpus ID. The transform manuscript was inaccessible in the primary retrieval. Priority and edition coverage remain open.

[Flex.lean](Flex.lean) verifies layer averaging, root counts, group abundance, attainment of residues and adaptive transport of a transcript event given projection-preserving bijections. The seven axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. For the transport hypothesis, on each set of up to $b$ groups translate the good symbols by a solution of the difference of right sides supported off that set. Vandermonde surjectivity supplies it. This application and the physical circuit remain hand arguments. [storage.py](storage.py) checks 90,707 simultaneous low-index settings, 64 moment targets with the same 323 adaptive transcripts, a failure without surplus, and 256 evaluation and transpose tests.

At early wind-down the geometric adversary, general gate budget, composition with the pinned current proof and resulting word bound have only hand proofs. No end-to-end printed board test or independent review was completed. These are candidate results, with no claim for a constant side or fixed port locations. Replay the checks that were completed with

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-charged-hits
python3 -B "$ticket/storage.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --threads=1 "../$ticket/Flex.lean"
)
```
