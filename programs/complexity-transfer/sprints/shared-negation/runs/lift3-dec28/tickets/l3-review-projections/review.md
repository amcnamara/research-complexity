# Independent check of the two projected decisions

**Confirmed for both assigned questions.** At each sufficiently large order, one deterministic nonuniform circuit on the raw ports has the following guarantees, with zero error.

| Output | Must accept | Must reject |
|---|---|---|
| All regions pass with free boundary | $U$ | $`V_*`$ |
| Every vertex has a response with zero boundary | $`U_*`$ | $V$ |

Together they use $`O_C(P^{7/2})`$ gates and at most $`\ell-\log_2\ell+O_C(1)`$ NOTs. The upper bound uses the given host and the geometric conditions on included pieces. At size $`P^8`$ the same NOT count is necessary up to an additive constant even for one output just on $`(U_*,V_*)`$, assuming the three stated lower premises. Whether **one** output can satisfy both full sides at this saving remains open.

**Review boundary.** I recorded prior exposure and tests for erased markers and superposed layouts before opening the parent. Earlier reviews included the pair construction, short scores, windows, alternating cover, whole blocks and socket faces. I knew the direct installation, table transport, comparison with the top word, and related supervisor summaries. The [supervisor's designation](https://github.com/amcnamara/research-complexity/blob/a9e01311c2e7f2aadceb44e8ae19500b9fde751d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-004629-pruning.md#L111) followed that freeze. I checked the [five parent files](https://github.com/amcnamara/research-complexity/tree/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget) and [result](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/results/l3-projected-budget.json) by Git object and SHA-256. The verdict covers the [fixed upper scale and matching lower comparison](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md). It excludes varying upper scales, larger-piece examples and subsequent reductions.

## What the raw ports certify

Keep the [ordered split experiment](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) with its labels, split trees, requests, fillers, matching and singleton charge fixed before the circuit. Write $P=16v$ and $`\ell=\log_2 P`$. Let $U$ contain all supersets of coherent rows and $V$ all subsets of common two-entry table columns. Let $Q$ be the union of all specified direct images, with mixed piece sizes between $`T_0`$ and $`C\ell`$, arbitrary marked sockets of the allowed kind, and independent permission bits. Use the full-cube closures $`U_*=\uparrow(Q\cap U)`$ and $`V_*=\downarrow(Q\cap V)`$.

I tested the two implications with a single matrix. Over the binary field take one coordinate per vertex and per edge. The column for an enabled star $s$ at $u$ is

```math
 c(u,s)=e_u+\sum_{e\ni u}s_e e_e,\qquad b=\sum_u e_u .
```

Denote the span of columns based in region $B$ by $`G_B`$ and the full span by $G$. A row proves $`b\in G`$ by summing its columns. A covering table with entries $`p_e+s'_e j`$ on address $j$ gives a linear functional with edge coefficients $`s'_e`$ and vertex coefficients $`\tau_u+\sum_{e\ni u}p_e`$, where $`\tau`$ is the charge. It vanishes on every present column and is one on $b$. This excludes $`b\in G`$ even with empty lists.

Let $`H_B`$ retain just the vertices in $B$ and edges with both ends in $B$, zeroing everything else. Fix a list of regions containing every singleton and a superset of every possible physical piece.

1. Require $`H_B b\in H_B G_B`$ for every $B$. This follows from full membership since columns outside $B$ project to zero. At a word of $Q$, partition the vertices into its pieces and the unused singletons. For any part $D$ take one covering $B$. Applying $`H_D`$ to the passing equation gives $`\sum_{u\in D}e_u\in G_D`$. Indeed $`H_D H_B=H_D`$, and each column based in $D$ has zero on every crossing incidence. Sum over the partition. Full membership follows, impossible on $`Q\cap V`$.
2. Require for each vertex $a$ that $`e_a\in G_B`$ for some $`B\ni a`$. Adding the individual representations gives full membership, even if different trials use the same edges. Now suppose a word in $Q$ contains a row. As above, full membership gives the target sum on each part $D$. Every vertex of that part except possibly its one chosen anchor has its zero star, hence its unit column. Subtract all these units to obtain the missing one. Every required unit belongs to the span on any containing region.

A vertex coordinate of one requires an odd selection of its stars. Their possible edge sums form the affine hull. A vertex coordinate of zero permits even selections. Their possible edge sums form the span of differences, which contains zero even for an empty list. Thus these are the pinned tests. The first drops boundary rows. The second keeps them at zero, with homogeneous requirements at every other vertex. Extra anchors in an overlapping region need no enabled zero star for a homogeneous response.

Both tests are increasing on the entire raw cube. This extends rejection downwards and acceptance upwards without recovering a single marker from a modified word. Adjacency across pieces has no effect because both halves of an omitted link are unused. The empty packing gives singleton parts.

## How many regions are needed?

I used the owner graph to count covering regions. In each eligible owner set take a maximal collection of centers at pairwise distance greater than $2r$ in its induced graph. The radius $r$ balls are disjoint. Except possibly one, they each contain at least $`(1+h/\Delta)^r`$ owners by counting new neighbors until half the graph is reached. The centers cover at radius $2r$. Assign every owner to a covering center, each center to itself. Edges of a spanning tree of the quotient give walks of length at most $4r+1$ between their centers. Their union with the centers is connected, of order at most

```math
 1+(4r+1)C\ell/(1+h/\Delta)^r.
```

Choose a constant $`\epsilon\gt0`$ with $`2\epsilon\log_2\Delta\lt1/8`$, then fix $r$ so the last bound is at most $`\epsilon\ell`$ eventually. There are at most $`n\Delta^{2(j-1)}`$ connected skeleton sets of size $j$ by a doubled tree traversal. List the ambient radius $2r$ neighborhoods of all those sets through $`\lfloor\epsilon\ell\rfloor`$. Expand each neighborhood to all its tuple and anchor vertices, cycle and unit trees and internal link trees. Fixed degree and alphabet bound its ports by $`H\ell`$ for a fixed $H$. This covers every piece, including arbitrary shapes and repeated owner choices in different layouts. Adding singletons and counting one free test and at most one unit test per vertex per region gives at most $`P^{5/4}`$ local predicates eventually.

The pinned proof counts in the physical graph. Its rounding step also works. Each owner group is connected through the two cycle coordinates, even when a link is absent. Assign an internal link tree's interiors to one endpoint. The group still connects and each skeleton edge retains a distinct physical crossing. A cut of size $d$ splits at most $d$ groups. For group size bound $D$ and smaller shore $a$, each rounded side has at least $`a/D-d`$ groups and the new crossing count is at most $`(1+\Delta)d`$. This proves the claimed positive physical expansion. Its looser total of $`P^{3/2}`$ predicates suffices.

## Paying for the two outputs together

A test with $t$ ports is membership in a span with $O(t)$ coordinates and columns, replacing disabled columns by zero. A signed circuit of size $`O((t+1)^3)`$ suffices. At each pivot slot a stored row can be used to cancel the next leading bit or replaced if vacant. The updates take linear work per slot per incoming row. Include the augmented bit when testing inconsistency. Only the ordinary circuit is used at this point. Both input polarities of its simulation must still be supplied.

Take $`w=\lfloor c\ell\rfloor`$ and $`h_0=\lceil H\ell\rceil`$. Choose $c$ positive and small enough that $`c\lt H/2`$ and $`c\log_2(eH/c)\lt1/8`$. For large orders

```math
 \sum_{i=0}^w\binom{h_0}{i}
 \le (eh_0/w)^w \le P^{1/8}.
```

The first inequality follows by weighting the binomial expansion with $`w/h_0`$. Strict slack handles rounding. The pin uses $`1/2`$ in place of $`1/8`$ and its choice suffices for its implementation.

For a local increasing answer $f$, let $`R(x,y)`$ be the signed circuit with separate positive and negative input wires. Build both polarities of each gate with binary AND and OR, swapping wires at a NOT. Thus $R$ increases with $y$ and $`R(x,\bar x)=f(x)`$. For fixed base $a$ and exterior mass $`b'`$ write $`z=b'+|x|`$. Define the zero-width test by $`J_0(x)=[z\ge a]`$ and use

```math
 J_{r+1}(x)=[z\ge a+r+1]\lor
 \left([z\ge a]\land
 R\left(x,\big(J_r(x\setminus\{i\})\big)_i\right)\right).
```

Here a deletion sets one local bit to zero. In the active interval, when $f$ is true each absent bit gets a true negative wire, possibly from the high guard. When $f$ is false, deleting a present bit keeps $f$ false and drops the weight below the child's high guard. Thus the simulated literals dominate the correct ones on true inputs and are dominated on false inputs. Induction gives

```math
 J_r(x)=[z\ge a+r]\lor([z\ge a]\land f(x)).
```

This allows repeated deletions. A previously deleted bit can also have its correct negative literal wired directly to one.

**In the pinned circuit**, for cut $j$ take $a=j$, $`b'=w`$ and $r=w$. This computes the cut at $j$ of $`|x|+wf(x)`$, even for $`j\lt w`$. Share by deleted set and recurse only on live literals. All cuts together cost $`O((h_0+w+1)(h_0+1)^3 P^{1/2})`$ per test with the pin's constants. Append every exterior port once to that test's unary cuts. Write $Z$ for the full raw weight. The new count is $`Z+wf(x)`$, even if another test reads some of these same ports. At $`q_0=\lfloor Z/w\rfloor`$ its cut at $`(q_0+1)w`$ gives exactly $f$. The threshold array costs $`O((P+w)^2)`$ per test by the binary recurrence for appending one input.

One padded tree selects among $`m=1+\lfloor P/w\rfloor`$ ranks. Build raw weight thresholds once. At each depth OR the comparisons for the upper halves masked by the parent flags. Only one parent is live. Use that bit for all right children and its single complement for all left children, masking each by its parent. Positions beyond the last rank never activate. The selector costs $`O(P^2+m)`$ gates with exactly $`\lceil\log_2 m\rceil=\ell-\log_2\ell+O_C(1)`$ NOTs. Selecting each response costs $O(m)$ binary gates. With at most $`P^{3/2}`$ local answers and linear outer ANDs and ORs the total is $`O_C(P^{7/2})`$. This charges physical binary gates, shared producers and input signs. Wires, fan-out, inputs, constants and depth are free.

**In my independent circuit**, set the base to $`wq_0`$ by the same flags, and keep the true exterior count fixed in every recursive call. A guard of offset $r$ ORs the rank flags masked by raw counts outside the deleted set at thresholds $`wj+r`$ for rank $j$. These counts cost $`O(P^2)`$ at each pair of a set and a remaining width. This also follows from the shifted threshold lemma using prefix ORs of flags. With the skeleton count above and the smaller choice of $c$, the total is $`O_C(P^{5/4}P^{1/8}(w+1)P^2)`$, within the requested size. This construction shares the same NOTs without using the local unary correction.

## Lower check entirely inside the projected sets

Use the simultaneous packing assumption with the [exact direct-map parameters](https://github.com/amcnamara/research-complexity/blob/86682b0a0c758623998ecc4f32f4378a58c4789a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-product/product.md#the-map-and-constants). Write

```math
\begin{aligned}
 L&=\Delta+1,\quad q=2^{32784},\quad A=(4L+2)q^3,\quad n=\lfloor v/(10A)\rfloor,\\[0pt]
 \lambda&=h/(3(1+(\Delta+h)/2)),\qquad B_0=768\lceil\log_2(4P^8+2)\rceil,\\[0pt]
 T_0&=\max\{4,\lceil\log_2 n\rceil,1+\lfloor B_0/\lambda\rfloor\}.
\end{aligned}
```

At the single size $`T_0=\Theta(\ell)`$, eventually in range, take $`M\ge\rho n/T_0=\Omega(P/\ell)`$ disjoint pieces. Each socket graph is simple and connected. If an inclusive middle cut has $d$ boundary edges, at most $d/2$ owner cycles split. Rounding to representatives gives smaller owner count $`b_0`$ with $`hb_0\le d+\Delta d/2`$ and $`T_0/3\le b_0+d/2`$. Consequently $`d\ge\lambda T_0\gt B_0`$, strictly even at an integer ratio.

Use just the following logical words at each piece.

* For a coherent choice of one $q$-ary label per edge, permit its tuple at every socket. Pad missing links with zero. Route the two selected leaves of each selected cell along their tree path and the marked tuple to its anchor. Unused edges are zero and every interior parity is even. This gives a row, also at all permissions high. All such simultaneous completions are in $`Q\cap U`$.
* For an arbitrary independent $q$-entry table per edge, permit exactly tuples of table parity one at the marked socket and zero elsewhere. On its physical cell trees use each table entry as the common slope on all edges of its tree. Put slope one on the chosen unit tree and zero on all remaining edges, including every other piece. Give offset one to edges of a host path from this anchor to the charged core vertex and zero elsewhere. Each binary table has entries offset and offset plus slope. The offsets move the required slope parity to the anchor. Cell and unit slopes cancel on every permitted tuple and at tree interiors. The anchor supplies the one. This covers **all** enabled ports simultaneously, including unrelated blocks, giving a word in $`Q\cap V`$ at the original charge.

A monotone separator of these logical rows and columns with $`g\le P^8`$ binary gates would yield at most $2g+1$ rectangle nodes including sinks. In its connected cone count the two incoming wires per gate. At each node take rows evaluating to one times columns evaluating to zero. OR children cover on rows and AND children on columns. A differing permission identifies a violated socket, and the root uses the full product. The assumed [Index theorem](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L9-L19) with [this alphabet](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L23-L29) gives rational degree at most $`B_0/3`$. The assumed [connected Tseitin exclusion](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L65-L80) with [inclusive shores](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinSigns.lean#L23-L28) rules this out at the odd singleton and order at least four.

Finally take any proposed separator of size $`s\le P^8`$ on the projected pair. Read its $k$ NOT inputs in topological order. Their word is lexicographically nondecreasing on comparable raw inputs, since before a first difference the earlier NOT outputs agree. Start with all permissions high. At each fresh piece choose a coherent row minimizing the word, retaining earlier choices and leaving later pieces high. If there is no strict decrease, every row ties the pre-step word. Every column lies below that pre-step **input**, so its word is at most the guess.

Freeze the NOT outputs to complements of those guessed bits. AND the frozen decision with just the producers of guessed ones. A tie passes the actual output. At the first smaller difference the actual producer is correctly computed and zero, so the guard rejects independently of later errors. This simpler guard costs at most $`(s-k)+k=s`$ and the port substitution uses only wires and constants. It would give the forbidden monotone separator. Hence all $M$ steps strictly decrease, so $`2^k\ge M+1`$. No correctness at a word outside the projected pair entered this comparison.

## Replay, prior work and limits

Run from the checkout root.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections
python3 -B "$d/verify.py"
python3 -B "$d/ports.py"
python3 -B "$d/joint.py"
```

* [Boundary.lean](Boundary.lean) checks the four span implications assuming the local projections, block cuts and unit availability. For each generator the cut either fixes it or kills it. This is the reason the hypotheses hold on a direct image. [Windows.lean](Windows.lean) checks the clipping induction for an arbitrary exact circuit monotone in the substitute literals, exactness on the active interval and the threshold shift. [Replay](verify.py) used Lean 4.19.0 at trust zero with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. All printed axioms are among `propext`, `Classical.choice` and `Quot.sound`. Geometry, the physical maps, asymptotic cost and the lower comparison here are hand arguments.
* [Path control](ports.py) checks all 65,536 raw words on a five-vertex path with all overlapping triples as regions. It allows arbitrary lists inside contiguous pieces of sizes one to three subject to zero crossings and at most one missing zero star per piece. There were 3,806 supported words, 8,312 projected positives after upward closure, and 7,042 projected negatives after downward closure. The tests passed even for neighboring pieces of sizes two and three. The free test accepted 128 full negatives and the unit test missed 4,505 full positives. Allowing two missing zero stars in a part breaks the unit implication already for the row selecting just the first edge.
* [Joint gate control](joint.py) evaluates all twelve local predicates on the entire path cube with one six-way selector padded to eight leaves. Redundant literal contradictions and tautologies make incorrect signs consequential. The network used 111,169 AND, 83,111 OR and three NOT gates. Every local bit agreed with independent subset sums. Small positive formulas implement the toy truth tables only. The asymptotic implementation uses the cubic signed circuit above.
* From the six pinned objects I replayed `finite.py` and `Responses.lean`. The parent checked 4,096 triangle words, 16 socket profiles and 112,896 clipping comparisons. Lean checked addition of responses and rejection under cancellation and odd total, with the same axiom list. No finite test certifies the asymptotic premises.

[Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) treat clipped weight intervals and a fixed saving. The direct global estimate there grows in degree with the width. [Lift2 bands](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/bands.md), [covering sets](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/nets.md) and [regional tests](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/messages.md) supply the shared count and first output. The [earlier paired outputs](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-coupled-groups/sides.md) use compatibility at special roots. Here the second output combines individual units even for incompatible candidate layouts. [Sheshadri v2, Theorem 17](https://arxiv.org/pdf/2608.07611v2#page=30) uses a directed distributional comparison for disjoint OR. The lower proof here uses a hard monotone separation on a single varying block with a fixed exterior.

I searched the program and historical indexes lexically and semantically for inversion complexity, weight windows, projections and lifted Tseitin, and searched academic titles and primary statements. I checked references and citations for `2612.00464` and `2608.07611` and their arXiv DOIs. S2AG CS v2 of 10 November 2026 covers citing years from 2020. Crossref to arXiv dates to July, arXiv metadata to 25 December and relevant selected OpenAlex updates to 26 December 2026. OpenAlex returned five and two citations respectively. S2AG had no resolved identifier for the former and a mismatched title for the latter. The historical graph warned of staleness. Edition links, references and recent coverage are incomplete. Priority remains open.

**Next decision.** Either restricted pair alone admits the stated saving. Test whether a single continuation can decide the remaining disagreement on both full sides while retaining the shared inversion saving and the same physical cap.
