# Relative votes under signed box promises

**Candidate for the alternative obligation.** The side of one box matters even when the whole board is given succinctly. For polynomial box side, replacing the graph by one that cancels opposite incidences within each box gives the [common first bit](../../../../../../CONTROL.md) at locality 12. Every surviving endpoint reports the same bit. A supplied triangle helps directly when its guaranteed neighborhood has polynomial perimeter. With unrestricted box side, both occupied boxes can be charged while the vote encodes a postselected count.

| Side of one box | No address, $`R=0`$ | No address, any legal $R$ | Supplied address, $`R=0`$ | Supplied address, any legal $R$ |
|---|---|---|---|---|
| Binary, uncapped | Promise-PostBPP-complete | Promise-PostBPP-complete | Promise-PostBPP-complete | Promise-PostBPP-complete |
| $`S\le N^c`$ | Equivalent to common first bit | Equivalent to common first bit | Deterministic polynomial time | Equivalent to common first bit |

Use a fixed positive integer $c$. All polynomial-side hardness results already use $`S=36`$. Both unrestricted-radius columns hold also for the **restriction** $`R=t-1`$. Conversely the polynomial-time entry extends to $`S(2R+1)`$ bounded by any fixed polynomial in $N$. Equivalence and completeness are by uniform deterministic polynomial-time many-one maps on both promised sides. The polynomial-time entry asserts an upper bound, with no claim of separation.

## Problem

Use [this geometry and coverage rule](coverage.md) and [this circuit format](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions). In brief, $`S=36m`$ with $`m\ge1`$, $`W=tS`$ with $`t\ge2`$, and $`0\le R\le t-1`$. The $`2W`$ by $W$ grid has southwest-to-northeast diagonals and fixed exterior, all $2$ except $`0,1`$ at the two bottom vertices $`W-1,W`$. Count each triangle with all three labels, positively for cyclic order $`012`$ counterclockwise and negatively for the opposite. The sum in a box of $S$ by $S$ cells is its charge. Require

* agreement in sign of all **nonzero box charges within each literal half**, and
* for every box containing any full triangle, a box of nonzero charge in its own half within Chebyshev distance $R$ in box indices.

Neither condition specifies the sign of an individual full triangle in a charged box. Let $d$ be the right charge. The left charge is $`1-d`$. Vote by the right-half bit XOR the negative-sign bit. With $T$ full triangles and counts $`V_1,V_0`$ of the two votes, [cancellation](https://github.com/amcnamara/research-complexity/blob/e71d3d57dbaef663bfa9eed7e290b913542a1a67/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary/decision.md#when-every-answer-works) gives

```math
 V_1-V_0=2d-1,\qquad A=|2d-1|,\qquad
 \mu=\frac{A}{T},\qquad b=[d\gt0].
```

The task is to decide $b$. Require $`\mu\ge1/P(N)`$ for a fixed known positive integer-valued polynomial $P$ eventually at least two, or $`\mu\ge\gamma`$ for a fixed rational $`0\lt\gamma\lt1`$. These are alternative promises with the same table. The table even holds for $`\mu\ge1-2^{-N^\alpha}`$ at any fixed rational $`0\lt\alpha\lt1`$. Exact unanimity is considered below. A supplied address can be **any** full triangle chosen after the labeller is fixed, including on a detached component. There is no other advice, count, access to a sample or promise test. Mixed inputs outside the stated promises allow arbitrary answers. Reductions never use responses there.

**Length.** Write $`\ell`$ for binary length with $`\ell(0)=1`$, $`p=\ell(2W)`$, $`q=\ell(W)`$, $`i=p+q`$. The inputs are horizontal then vertical, low bit first per coordinate. The two outputs give label $2$ if the high bit is one, otherwise the low bit. Override exterior labels. Give $`i,g`$ in unary with terminators, then $g$ two-input truth tables with two earlier-wire indices each, with two constant wires available, then two output indices. Prefix each of $`S,t,R`$ by its unary bit length and a zero. Thus for address flag $`u\in\{0,1\}`$ the total length is

```math
 \begin{aligned}
 w&=\lceil\log_2(i+g+2)\rceil,\\[0pt]
 H&=2(\ell(S)+\ell(t)+\ell(R))+3,\\[0pt]
 N&=H+i+g+2+g(4+2w)+2w+u(i+1).
 \end{aligned}
```

The optional address gives a cell and one triangle bit. All construction costs below include wiring and the relevant header. Finite small lengths may use fixed extra gates or copies to meet a promised cap. Syntactically invalid descriptions may be sent to a fixed no instance.

## Population and access

The [cover estimate and examples](coverage.md) give

```math
 A=\sum_B |z_B|,\qquad
 A\le T\le 2S^2\min(t,2R+1)^2 A,
```

where $`z_B`$ is the charge of box $B$. The upper bound can be attained within a factor tending to one as $S$ grows, on either side of the decision, **even with every answer in the same literal half**. Such literal agreement gives $`d\in\{0,1\}`$, hence $`\mu=1/T`$ and $`T\le P(N)`$ under the inverse-polynomial promise. The supplied half alone then suffices. In contrast, there are unanimous **votes** at $`S=36,R=0`$ with $`1+W/3`$ full faces across both halves, or one full face and a connection through at least $`2W-3`$ triangles. Thus neither few endpoints nor short connections follow from even the strongest vote margin.

The three outer sides of the right half contribute zero. Reading the $`W-1`$ interior seam labels computes $d$ by signed edge counts in deterministic polynomial time when $W$ is polynomial. Also $`|d|\le W`$. If the density $`T/(4W^2)`$ is at least $`1/Q(N)`$, then

```math
 4W^2\le Q(N)T\le Q(N)P(N)(2W+1).
```

Thus a polynomial density guarantee with the relative margin forces polynomial scale here. The [narrow-strip comparison](https://github.com/amcnamara/research-complexity/blob/5bf8f43cb9dffb4d47a81bd7e34ef2726935e955/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-margin/controls.md) allows a different aspect ratio.

## Uncapped side

The [signed-margin proof](https://github.com/amcnamara/research-complexity/blob/5bf8f43cb9dffb4d47a81bd7e34ef2726935e955/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-margin/result.md#hardness-with-a-fixed-pair) already establishes that its two occupied boxes are charged. We use that result directly and check the cost in the present encoding.

**Upper bound.** A postselected polynomial-time test uses uniform coin bits and returns a keep flag and answer. On promised inputs the keep event has positive probability and conditional success is at least $`2/3`$. For $`i+1`$ random bits, keep exactly the in-range full faces and return their votes. This costs $`O(g+i)`$ gates. Each address appears once, the keep probability is $`T/2^{i+1}`$, and the larger and smaller counts $`D,F`$ satisfy $`D+F\le l(D-F)`$ with $`l=P(N)`$ or a suitable integer constant. Take $l$ independent words and keep only all-kept, unanimous tuples. The counts become $`D^l,F^l`$. If $`F\gt0`$, then $`D/F\ge1+2/l`$, hence $`D^l/F^l\ge3`$. If $`F=0`$ success is certain upon retention. This uses polynomially many gates and coins, with no resampling cost assumption and no need to use the supplied face.

**Hardness.** A two-output circuit on $n$ random bits with $f$ gates, positive keep count and the above conditional gap represents a complete promise problem. Fix an input and unroll the polynomial-time coin test, padding unused coins, to get a uniform polynomial-size circuit. The two retained counts have ratio at least two in the correct direction when both are positive.

Take $`3h`$ copies with $`h\ge3`$ and again retain only all-kept, unanimous tuples. There are $`n'=3hn`$ input bits and a gate budget of $`f'=3hf+3(3h-1)`$, using one agreement check and two conjunctions per extra copy. Put $`C=2^h`$. For the resulting counts $`a_1,a_0`$ define $`D=\max(a_1,a_0)`$ and $`F=\min(a_1,a_0)`$. Then $`D\ge1`$ and $`D\ge CF`$. Apply [the following placement](https://github.com/amcnamara/research-complexity/blob/5bf8f43cb9dffb4d47a81bd7e34ef2726935e955/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-margin/slots.md#placement) with $`M=C2^{n'}`$, $`S=36M`$, $`t=2`$, $`W=72M`$ and $`R=0`$ or $1$.

* Default to $2$ inside. The exterior alone gives a positive left triangle voting zero. Mark $`(W+2,2),(W+3,3)`$ by $`0,1`$ to give the two right triangles with words $`021,012`$ around that diagonal. They vote zero and one. The first address is available on both promise sides.
* For $`0\le j\lt M`$ run the tuple circuit on $`j\bmod 2^{n'}`$. A discard contributes **no** markings. On retention with answer $z$, mark $`(W,4j+2),(W,4j+3)`$ by $`z,1-z`$. This adds one triangle per half with opposite signs, both voting $z$. Only the displayed edges have endpoints of both binary labels since adjacent slots are separated, the initial height is two and the fixed diagonal lies at least two columns away. Every full triangle must contain such an edge.

Consequently

```math
 \begin{aligned}
 d&=C(a_1-a_0),& T&=2C(a_1+a_0)+3,\\[0pt]
 V_1&=2Ca_1+1,& V_0&=2Ca_0+2.
 \end{aligned}
```

The highest slot reaches $`4M-1\lt S`$. Boxes $`(1,0),(2,0)`$ contain **all** the faces and have respective charges $`1-d,d`$, both nonzero since $`|d|\ge C`$. Coverage holds at radius zero. The right charge tests the source bit, and at most $`2CF+2`$ votes disagree. Thus $`1-\mu\le(4CF+4)/T\le4/C`$. For a single kept tuple the population is only $`2C+3`$ even when the number of discarded tuples is exponential. Giving each discard two cancelling faces could destroy the margin. A supplied triangle can be wrong even in a charged box.

**Printed labeller.** Here $`p=n'+h+8`$ and $`q=n'+h+7`$. Use bits $2$ through $`n'+1`$ of $y$ as the tuple input. Let its outputs be $`k,z`$. Define $`U,V`$ as the equality flags for the first and second diagonal vertices, respectively. Use

```math
 L=[x=W]\land y_1\land [y\lt4M]\land k,\qquad
 \mathrm{high}=\neg(U\lor V\lor L),\qquad
 \mathrm{low}=(L\land(z\oplus y_0))\lor V.
```

As in the [gate count](https://github.com/amcnamara/research-complexity/blob/5bf8f43cb9dffb4d47a81bd7e34ef2726935e955/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-margin/slots.md#printing-the-labeller), three equalities use $`3p+2q`$ gates, comparison by successive bits uses $q$, and the remaining logic takes eight. Thus $`g\le f'+3p+3q+8`$. For either radius the header costs $`2(\ell(S)+2+1)+3`$ bits. With $`s=n+f+2`$ the total length is $`O(hs\log(hs+2))`$ even with the address. Constant $h$ suffices for the fixed and inverse-polynomial cases. For the stronger rate take $h$ at least $`s^k`$ for an integer $`k\gt\alpha(k+1)`$, with fixed extra padding for small sizes. Then $`N^\alpha=o(h)`$ and $`4/C\le2^{-N^\alpha}`$.

This gives Promise-PostBPP completeness. The **total languages** reducing to these promises are exactly PostBPP by composition. The [deterministic consequence](https://github.com/amcnamara/research-complexity/blob/5bf8f43cb9dffb4d47a81bd7e34ef2726935e955/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-margin/controls.md#deterministic-consequence-for-the-printed-decision) therefore also transfers. A deterministic polynomial-time separator in this row is equivalent to $`\mathrm P=\mathrm{NP}`$. For necessity keep four accepting copies per valid NP witness versus one fixed rejection. For sufficiency use the cited small-set estimate under $`\mathrm P=\mathrm{NP}`$ on Cartesian powers of the retained sets. Likewise a reduction from this row to common colour would give $`\mathrm{NP}=\mathrm{coNP}`$ by guessing a valid endpoint for the complementary decision. No collapse is assumed.

## Polynomial side

**Using a supplied triangle directly.** Locate its box. Clip the square of radius $R$ about that box to its own half. This rectangle contains a charged box, and all its charged boxes have the same sign, so its signed sum is nonzero with the sign of the half. Cancel all interior edges. At most $`4S(2R+1)`$ perimeter labels determine that sign by the difference of the numbers of $`01`$ and $`10`$ steps counterclockwise. Return the side bit XOR the negative-sign bit of the **rectangle**. The right half, when charged, is positive exactly for $`d\gt0`$. The left half, when charged, is negative exactly for $`d\gt0`$, since $`d=1`$ makes it uncharged. This [neighborhood test](https://github.com/amcnamara/research-complexity/blob/2a0932b4734483f486e215e0be9581e65cfb017a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-neutral-patches/result.md#an-observable-valid-on-every-component) works for every supplied answer and costs $`O((1+S(2R+1))\,\mathrm{poly}(N))`$ time including label evaluations. Charge agreement and coverage are sufficient for it without a margin.

**Removing local cancellation.** Without a usable neighborhood, apply [perimeter pairing](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/boxes.md#pair-crossings-in-each-box). Allocate code zero and $`8t^2S`$ positions, one per directed perimeter step per box. Keep $`01`$ steps as incoming ports and $`10`$ as outgoing, and loop all blanks and unused codes. Join opposite traversals of a shared edge from outgoing to incoming. Give the unique incoming exterior port a predecessor at zero. Internally pair incoming to outgoing of equal rank in the separate counterclockwise orders starting at the southwest corner. Use self proposals for missing incidences, including the predecessor of zero.

Every port has one external incidence. Its other incidence exists exactly if paired. All actual arcs are mutual, zero is a valid source, and the unmatched ports in box $B$ are precisely $`|z_B|`$ sinks if positive or sources if negative. Label by side XOR source status. Every one of these endpoints reports the decision by the same half-sign test as above. All components are included. The new answer population is exactly $A$, even if the original $T$ was much larger. This also gives polynomial certificates of both decisions just by naming a charged box.

Use $`\lceil\log_2(1+8t^2S)\rceil`$ address bits. A constant number of products and divisions implement address conversion. Two scans of the $`4S`$ positions with copies of the labeller, running counts, rank comparison and selection give combined input width plus gate count

```math
 r=O(p^2+S(g+p)).
```

The [trace conversion](https://github.com/amcnamara/research-complexity/blob/b0788d5989d3f34732c4eefdc782c913de70b683/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/traces.md) with [reviewed cost](https://github.com/amcnamara/research-complexity/blob/1ab26ca31db20960d262f325e7ac7810cec5323b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-agreement/review.md#cost-including-wiring) takes these explicit binary circuits with valid zero to the common first bit, preserving all other endpoints, orientations and labels. It uses locality at most 12, width $`O(r)`$ and $`O(r\log(r+1))`$ printed bits. None of these operations enumerates the boxes or assumes anything about the arbitrary decoded triangle. This upper map uses just sign agreement and polynomial side.

**Converse and accumulated cost.** Start with a locality-12 instance of width $a$. It has $`V=2^a`$ vertices and $`E\ge1`$ other endpoints. The [constant-side layout](layout.md#graph-and-placement) at $`S=36,t=2V+2`$ puts sinks in their labelled half and other sources in the opposite half. Each contributes one triangle. The inlet, wires, turns and crossings contribute **zero**. Thus $`T=E`$, every occupied box is charged and $`\mu=1`$. This handles both no-address columns, including $`R=0`$.

With a supplied answer, use [the tagged copies](layout.md#replication-with-a-single-external-source) at $`t'=2^{h+1}V+2`$ for $`h\ge2`$. There are $`J=2^h-1`$ active copies with alternating orientations and all excess distinguished vertices joined in pairs. Recompute placement after reversal. A blank right box gets one fixed diagonal pair of opposite votes and we supply the first face. If $`d_0`$ is the old right sum then the new sum, population and margin are

```math
 d'=Jd_0-(J-1)/2,\qquad T'=JE+2,\qquad
 \mu'=\frac{JE}{JE+2}.
```

Both charged halves survive. The extra occupied box is neutral. Its distance to a charged box on the right is at most $`4V-1`$ by using the first two tags of any old endpoint. This proves coverage for $`R=t'-1`$ and even permits $`R\le (t')^\beta`$ for every fixed $`\beta\gt0`$ by choosing $`R=4V-1`$ and $h$ a large enough multiple of $`a+2`$. The images do not satisfy radius zero. Width $`h=2`$ gives a margin of at least $`3/5`$. Any fixed threshold less than one costs constant $h$, and $`h=O(a+1)`$ suffices for the stronger rate since the [entire output](layout.md#length-and-radius-together) costs $`O((a+h)\log(a+h+2))`$ bits.

In particular, starting with any polynomial-side input, the forward map followed by the layout gives $`E=A`$ before copying. The rebuilt board has $A$ full faces without the supplied pair, or $`JA+2`$ with it. It costs $`O((r+h)\log(r+h+2))`$ printed bits with $`h=O(r)`$ sufficient. This transformation replaces the table of answers. It does not identify an original charged triangle, preserve a chosen component or force mixed cases to use an extension of the signed formula.

## Exact unanimity

For $`\mu=1`$, a supplied face gives the answer at any scale by two of its labels and its half. Without an address the problem is equivalent to common first bit even at uncapped side. For the upper map, use the [oriented triangle graph](https://github.com/amcnamara/research-complexity/blob/e71d3d57dbaef663bfa9eed7e290b913542a1a67/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary/decision.md#implication-to-ordinary-directed-search) on $`4W^2`$ faces plus zero. Traverse from a $`10`$ incidence to the opposite $`01`$ incidence, adding the sole exterior arc from zero. A nonfull triangle with both binary labels has one incidence of each type and a full triangle has just one. Loop unused codes and faces with neither incidence, and set missing proposals to self. The genuine nonzero endpoints are precisely the full triangles. Their labels are the common vote. Address conversion and a constant number of label evaluations cost $`O(p^2+g)`$ gates plus inputs. Apply the same trace conversion. The converse is the unanimous constant-side layout.

[The two-gate test](slabs.md) finds the sharp exponential rate at which a supplied vote is forced to agree by length alone in the main format. This is a statement about dissent. It does not classify intermediate high-margin decision problems. At the other end, removing the gap entirely leaves [PP completeness at uncapped side](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#from-a-circuit-to-two-occupied-boxes), including a supplied face, by the earlier biased seam construction which keeps both boxes charged at ties.

## Attribution and verification

I worked on the signed-margin result and had read the earlier seam and box comparisons. Before comparing the proofs for this task I recorded the predicted table and the risk of uncounted faces on connections or public patches. The uncapped row is inherited. The basic box graph, routing, three-copy comparison and neighborhood test are also prior in this run. The contributions here are the [near-tight coverage bound and stress tests](coverage.md), the [general copy count and radius bound](layout.md), the accumulated description and population costs, and the [encoded unanimity threshold](slabs.md).

* [Friedl, Ivanyos, Santha and Verhoeven, v1, 24 May 2005, Definition 8 and Theorems 1–2](https://arxiv.org/pdf/quant-ph/0505185v1#page=5) give the signed flow framework. [Kontogiannis, Panageas, Pollatos and Yan, v3, 26 October 2026, Section 4, Theorem 4.2](https://arxiv.org/pdf/2609.23879v3#page=19) and [Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=28) are prior for broad signed endpoint correspondence. A correspondence alone gives no bound on the number of extra cancelling faces. No withdrawn analytic degree claim is used.
* Compare the oriented path in [Goldberg, v1, Definition 1.7](https://arxiv.org/pdf/1506.04882v1#page=4) and planar routing in [Chen and Deng, TR06-037, Lemmas 3–4](https://eccc.weizmann.ac.il/report/2006/037/download/#page=7). The latter comparison uses indexed excerpts and the [earlier routing record](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/boxes.md#attribution-and-replay). Report access was intermittent. I have not reconciled lemma numbers in the [journal version](https://doi.org/10.1016/j.tcs.2009.07.052).
* [Hayakawa, v1, 18 December 2026, Section 2.2](https://arxiv.org/pdf/2612.31234v1#page=7) supplies the postselection formulation. [Proposition 1](https://arxiv.org/pdf/2612.31234v1#page=2) counts two ground states per retained word in a different model. Our use of agreement amplification with the geometric public pair is inherited from [the earlier count](https://github.com/amcnamara/research-complexity/blob/5bf8f43cb9dffb4d47a81bd7e34ef2726935e955/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-margin/result.md#a-conditional-count-test).

Searches covered the program index, history, the [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) and external sources for signed Sperner counts, endpoint correspondence, planar routing and postselection. The history index reported staleness. The academic snapshot had arXiv release 316 through 25 December 2026, S2AG computer science dated 10 November 2026 with citing years from 2020 and July 2026 Crossref links. Reference and citation coverage was missing or empty for recent preprints and the signed-flow preprint and [journal record](https://doi.org/10.1007/s00224-008-9121-2). The Chen–Deng publication identifiers did not resolve locally. Priority for the quantitative refinements remains open.

Run from the root with the pinned Git objects, Lean 4.19.0 and built sibling Mathlib.

```sh
sh programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin/check.sh
```

The nine Lean declarations in [Cover.lean](Cover.lean) and [Copies.lean](Copies.lean) check the arithmetic and finite cover steps described in the linked proofs. They use at most `propext`, `Classical.choice` and `Quot.sound`. The replay checks small grids, proposal tables, layouts, slab lengths and the [earlier slot circuit](https://github.com/amcnamara/research-complexity/blob/5bf8f43cb9dffb4d47a81bd7e34ef2726935e955/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-margin/slots.py) at its pinned revision. The general embeddings, gates, complexity and compositions are hand arguments. Only the cited trace conversion carries its own linked independent review. This intersection has no independent verification yet.

**Remaining decision.** Could an unrestricted polynomial-time separator of the common first bit be ruled out even with arbitrary shared computations and free answers off promise? These reductions supply no such necessity and no lower bound for ordinary search. A narrower next test is whether the supplied-face reduction can meet $`R\le 2^{(\log_2\log_2 t)^2}`$ at polynomial box side. The [tag bound](layout.md#length-and-radius-together) already handles $`R\le 2^{(\log_2 t)^\delta}`$ for every fixed $`\delta\gt0`$. But fitting the present choice $`R=4V-1`$ under the narrower cap would require $`\log_2 t`$ exponential in $`\sqrt a`$, beyond polynomial printing in the old address width $a$.
