# A jump through distinct occupied levels on one projection

The [second NATIVE control](https://github.com/amcnamara/research-complexity/blob/f3691831e66719323ca2eb97ddf28b868ff70fe5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/contrast.md#an-invariant-of-one-layer-that-separates-game-equivalent-graphs) supplies the separation used below. NATIVE's [shift (37)](https://github.com/amcnamara/research-complexity/blob/5039ec5a0d62d2402cd43ac465238d469bd20393/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/lift.md#retaining-the-level-tests) already preserves every level test while violating an **averaged** requirement across many array indices, conditional on valid ranks. This note addresses a separate objection to the pointwise implication (31). Can it be repaired by disallowing empty levels, forcing the cuts to differ even on one projected layer, and keeping the exact capacity?

**Answer.** Let $`V=2048n`$ for all sufficiently large multiples $n$ of three, $`N=\binom V2`$, $`K=\lfloor N/\log_2 N\rfloor`$ and $`k=\lfloor V/16384000\rfloor`$. Use the [native projection and price](https://github.com/amcnamara/research-complexity/blob/893853d0de62dc2b4362f1def547c0143717b939/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/rank.md), counting every pin and repeated coordinate among the $N$ edges.

1. Given the control, there is an increasing invariant rank with polynomial positive binary cuts attaining every value from zero to $`K-1`$ on a **single** projected layer. Every value occurs with **both** signs of HALF-CLIQUE at a common flag weight. A game-equivalent opposite-sign pair there differs in mean by $`K-1`$. This assertion alone imposes no tests of HALF-CLIQUE at other inputs of the levels.
2. Given a common rank with $`L\le\lfloor K/4\rfloor`$ available levels and all its projected tests, there is another valid common rank, with **exactly** $K$ occupied levels. A consecutive interval of at least $`K/2`$ levels has the same two-sign property on that one projected layer, with an orbit-mean difference of at least $`K/2-1`$ there. Its interior cuts are invariant on the entire cube. Invariance of the whole starting rank, if present, is also preserved. For starting capacity $`L=O(K)`$ one may instead allow at most $`2L+K`$ occupied levels and keep a full $`K-1`$ jump.

This is a failure for **a given witness**. The construction supplies neither a starting common rank nor evidence against choosing one with the desired stability. It does not test an average over a sweep.

## What is used from the control

Use the two option graphs from the cited control with the markers removed. The following are inputs from that result, with the vertex counts from its [eight-position parts](https://github.com/amcnamara/research-complexity/blob/893853d0de62dc2b4362f1def547c0143717b939/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/controls.md#the-rows-and-their-parity).

* There are $`2n`$ corresponding independent parts, each of size 128 or 256, with $`256n\le a\le512n`$ option vertices in total. The two graphs have equal edge count and identical part sizes. A clique of size $`2n`$ occurs on the plus side only.
* The winning bijections with $`k=\lfloor n/8000\rfloor`$ pairs respect the individual parts. They therefore remain legal when we attach the same external vertices according to part, with identical external edges.
* From an option graph with its part numbers one can put back the original marks and isolates, then use the control's polynomial ordinary invariant test to return the sign on all relabellings.

We change the marks and add a projection. We use no array or new comparison of parity systems.

## One projection, including all mixed assignments

Take any integer $`2\le B\le K`$. Set $`l=\lceil\log_2(K+1)\rceil`$ independently of $B$ and $`f=1022n`$. The bipartite matching host is the disjoint union of $`l+2`$ four-cycles. In each cycle name the two pairs of opposite edges $`(u,v)`$ and $`(w,z)`$. Its perfect matching bit is
```math
P(u,v,w,z)=(u\land v)\lor(w\land z). \qquad (7)
```
All $`4(l+2)`$ flags are essential. Each native edge is one constant or one flag, with repetitions allowed.

**Fillers.** Take $f$ parts forming a complete multipartite graph, subject to the deletions below. Of these, $`l+1`$ parts consist of two choices each, all others are singletons. Designate three singleton anchors. The clique capacity is $f$. To reach it a choice in every double part must see all anchors.

* For each of $l$ code parts, control the edges from the first choice to the first two anchors by $u,v$ of its own cycle, and those from the second choice by $w,z$. Both see the third anchor. Attach distinct positive numbers of pendant leaves, from 1 to $`2l`$ in a fixed order, to the $`2l`$ code choices. They identify the choices.
* In the balancing part the lists of three edges to the anchors are $`(u,u,v)`$ and $`(w,z,1)`$, using its own cycle. The condition is again (7).

**Option blocks.** Use two disjoint sets of $a$ vertices, one per sign. To encode the part numbers from 0 through $`2n-1`$, use $`d=\lceil\log_2(2n)\rceil`$ binary digits. In each block take $`2d`$ mark vertices for digit positions and values. Give these distinct pendant counts from 2 through $`2d+1`$. Each option sees the $d$ marks of its number. The marks and all their leaves have no other edges. The edge prescriptions for the final cycle are as follows.

* In the plus block use $u$ on all its option edges, option-to-mark edges and pendant edges. Use $v$ on every edge from its options to every filler vertex.
* In the minus block use $w$ on the corresponding internal, mark, pendant and filler edges. Choose exactly one option from each of its $`2n`$ parts. Use $z$ to fill precisely the missing edges inside that subset. There is at least one missing edge.

Use zero on all unmentioned edges. In particular there are no edges between the two blocks. The total number of vertices used is at most
```math
f+l+1+l(2l+1)+2\big(a+2d+d(2d+3)\big)\le2046n+o(n)\lt V.
```
Isolate every remaining vertex. This accounts for all $N$ edge positions by the above disjoint prescriptions.

A clique meeting a leaf has size at most two. A clique meeting an option mark cannot meet a filler and has size at most $`a+1`$. Without fillers neither option block alone reaches $`V/2=1024n`$. With fillers, at most $f$ of them can occur. **Extra options cannot compensate for a missing filler.** The edges for $z$ respect the part partition since the chosen vertices come from distinct parts. Even at all ones each block has clique capacity at most $`2n`$.

Hence a half clique requires all $f$ filler parts and $`2n`$ options in one block. The former requires exactly (7) on each filler cycle. The plus block works exactly at $`u=v=1`$. The minus block cannot join fillers at $`w=0`$, lacks the transversal at $`w=1,z=0`$, and works at $`w=z=1`$. All required edges to any successful choice of fillers are present. This proves the matching identity on the whole flag cube.

## Equal weights, opposite answers and paired labellings

Use words in the order $`u,v,w,z`$ within each cycle. In the option cycle take $1100$ for plus and $0010$ for minus. In the balancing cycle take $1100$ for plus and $0111$ for minus. Its anchor patterns are $`(111,001)`$ and $`(001,111)`$, exchanged by swapping the two choices. In each code cycle take $1100$ or $0011$ independently to encode the corresponding digit of a binary integer $j$ from zero to $B$. Use the same code for both signs. The two flag weights are both $`4+2l`$. The plus graph is a yes and the minus graph a no.

At each code the two graphs are game-equivalent. Match the active options according to the supplied strategy. Exchange the roles of the active blocks, matching marks and leaves correspondingly, swap the two balancing choices and fix the other fillers with their leaves. The inactive blocks are isolated, with the same number of vertices. Moves outside the active options use the fixed pairing. On moves inside, simulate the game there with at most the allowed number of pebbles, forgetting an option position when its pebble is removed. External adjacencies agree by part identity. This argument applies in particular to code zero.

All signs and codes have the **same physical weight** $W$. The option counts, active internal edge counts, incidences to marks, pendant counts, edges to fillers and numbers of present anchor edges are fixed. In fact
```math
W=\binom f2+fa+e+o(n^2),\qquad 0\le e\le\binom a2,
```
where $e$ counts active option edges. The leading coefficient is between $`1022^2/2+1022\cdot256`$ and $`(1022+512)^2/2`$, so $`N/3\lt W\lt2N/3`$ eventually.

## An invariant code on this layer

An ordinary polynomial-size circuit reads a score $`D\in\{0,\ldots,B-1\}`$ on this layer as follows.

* On the specified inputs the vertices of degree at least $`800n`$ are precisely all fillers and the active options. The code choices are the high-degree vertices with the specified positive numbers of degree-one neighbours. Subtract the leaf counts from their degrees. Within each choice pair the larger adjusted degree belongs to the selected choice, by a difference of two. Read $j$.
* At $`1\le j\le B`$ set $`D=j-1`$ for both answers. At $`j=0`$ distinguish the two signs using the control. The high-degree vertices seeing exactly $d$ neighbours of degrees between 2 and $`600n`$ are exactly the options. On those neighbours read the mark identities by their leaf counts, giving the part numbers. Apply the supplied test after restoring the original marks. Set $`D=0`$ for plus and $`D=B-1`$ for minus.

Use invariant defaults on invalid parses, including ties, invalid counts or too many options. To be precise, require unique high vertices with each prescribed leaf count, valid digits on options, and the prescribed part sizes for reconstruction. Keep the option-induced graph. Use any ordering of the remaining vertices for the original $`514n`$ markers and isolates, joining each part to the prescribed initial segment of markers from the supplied control. These lengths are fixed nonuniform data, the same on both sides. Two orderings give isomorphic reconstructions. The control's invariant test therefore gives a well-defined invariant answer on arbitrary successful parses too. Counts, comparisons and ordered assignment of marker slots use ordinary polynomial size.

On layer $W$ a negative input literal equals the positive threshold of $W$ ones on the other $`N-1`$ edge positions. Use both polarities of each ordinary gate and these input replacements to obtain a positive version $`D_t^+`$ of $`[D\ge t]`$ on the layer. No off-layer property of this version is needed. For every $`1\le t\lt B`$ use the full cut
```math
[|x|\ge W+1]\ \lor\ \left([|x|\ge W]\land D_t^+(x)\right). \qquad (8)
```
Each is invariant and increasing on the whole cube. Thresholds can be implemented by binary prefix counts, even computing all input complements separately at total cost $`O(N^3)`$. For $`B=K`$ these are the cuts of the first claimed rank. On the projection both signs occur at every value by codes 1 through $B$. The two graphs at code zero give the entire variation on every relabelling. In particular **the cuts are all different even when restricted to the yes inputs of this layer**, and likewise on the no inputs.

## Substitution into any valid rank

Suppose $r$ works for every projection with common polynomial price $p$ and $L$ available values. Order and compress the distinct old values attained strictly below $W$ into $`0,\ldots,L_- -1`$, and those strictly above it into $`0,\ldots,L_+ -1`$, separately. Use nondecreasing extensions $`i(r),j(r)`$ taking values in the respective ranges elsewhere. Both ranges are nonempty. Put
```math
r'(x)=
\begin{cases}
i(r(x)) & |x|\lt W, \\[0pt]
L_-+D(x) & |x|=W, \\[0pt]
L_-+B+j(r(x)) & |x|\gt W .
\end{cases} \qquad (9)
```
The lower cuts OR an old cut with $`[|x|\ge W]`$. Middle cuts are (8), including the boundary at offset zero with constant one as the inner bit. Upper cuts AND an old cut with $`[|x|\ge W+1]`$. Use constant cuts as needed. Every lower and upper value determines a unique old level on its region, hence inherits that projected test.

For a middle level fix **any** legal projection $`\pi`$. With $`C_{\pi,a}`$ the old positive level tests form the ordinary circuit
```math
\bigvee_{a=0}^{L-1}\left([r\ge a]\land\neg[r\ge a+1]\land C_{\pi,a}\right).
```
It is correct on that whole image. Convert to positive gates on weight $W$ by the same two-polarity substitution. One circuit of size $`O(L(p+1)+N^3)`$ suffices for all the middle levels **for this projection**. No circuit jointly over all projections has been charged or obtained. The cuts are common to every projection and all constructions have a uniform polynomial bound. The list of attained levels is nonuniform and of polynomial length.

With $`L\le\lfloor K/4\rfloor`$ choose $`B=K-L_--L_+`$. It is at least $`K/2`$. Here $W$ is fixed before counting the old levels because the number $l$ of code cycles depends only on $K$. Codes above $B$ can take a default value. Every value of (9) is occupied and the code-zero difference is $`B-1`$. For the relaxed capacity choose $`B=K`$ directly.

For an asymptotic premise of existence at some $`O(K)`$ capacity, obtaining the smaller starting capacity uses additional NATIVE candidate results. [Rank cuts (25)](https://github.com/amcnamara/research-complexity/blob/893853d0de62dc2b4362f1def547c0143717b939/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/rank.md#ranks-exclude-lists-at-the-same-length) exclude lists at a fixed multiple of the target length. [Change of scale (24)](https://github.com/amcnamara/research-complexity/blob/893853d0de62dc2b4362f1def547c0143717b939/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/scale.md#changing-scale-once) transfers the exclusion to any fixed positive multiple, for example $`\lfloor K/4\rfloor`$ with a fixed rounding margin, at altered polynomial exponents. [The converse minimax construction](https://github.com/amcnamara/research-complexity/blob/893853d0de62dc2b4362f1def547c0143717b939/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/rank.md#from-absence-of-a-list-to-one-rank) then supplies the smaller rank. This use requires the regime at **all sufficiently large orders**. It does not compress an individual given rank in place or establish invariance of the new smaller rank. Off the indicated subsequence one may keep the smaller ranks. If occupancy everywhere is wanted, use (9) at weight $`\lfloor N/2\rfloor`$ with the count on a fixed set of $`B-1`$ edge positions as $D$. All counts are possible there and this last optional choice uses labels.

[Cycles.lean](Cycles.lean) checks the balancing truth table, weight identities and the three cut formulas of (9). It assumes numerical inputs for the indices and does not formalize the graph, control, or minimax arguments.

[The finite interface check](switches.py), run with `python3 -B switches.py`, exercises all 4096 assignments of three cycles with a toy option block of three independent parts, two choices each. The plus block allows equal choices on each pair, the minus block reverses the equality on one pair and adds just the missing cross edge on the designated all-zero choice at $z$. This tests the mixed switch identity only. The script also checks 64 codes for equal weights and verifies conservative vertex and edge slack at seven sizes $`n=3\cdot10^j`$ for $`3\le j\le9`$. A preliminary three-digit encoding exceeded the slack in the smallest conservative check. The binary marks above reduce the overhead to $`O(\log^2 n)`$. These tests assume no small instances of the game theorem.

The host here has only $`4(l+2)=O(\log V)`$ flags. The polynomial price is in the native length $N$, with arbitrarily repeated inputs. No hardness for this easy host or polynomial transfer in its number of flags follows. The point is the quantifier over **every** projection in the rank definition.
