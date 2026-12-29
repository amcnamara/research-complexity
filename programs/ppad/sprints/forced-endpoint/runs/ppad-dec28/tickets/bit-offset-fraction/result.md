# Two offsets survive a constant fraction of the print

**Candidate for the alternative obligation.** In the [signed box problem](https://github.com/amcnamara/research-complexity/blob/0891b35777fbaeb0070ab46fb7572ec47b7efce5/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-radius-margin/result.md#promise-and-length), set

```math
 c=2^{-68}.
```

For infinitely many total print lengths $N$, a deterministic adaptive verifier with at most $`\lfloor cN\rfloor`$ observations needs at least $`2\log R-O(\log N)`$ guessed bits. An observation is one chosen bit of the entire explicit print or one requested vertex label. Either proposed answer alone has this lower bound. The test can know the whole family, use a different strategy for every word, perform unbounded computation between probes, and rearrange all information it has actually read. Its guesses need not specify locations. Count every observation including preprocessing.

This raises the [preceding bound](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/result.md) from a budget of order $`N/\log^6 N`$ to a fixed fraction of $N$. The construction uses side $`36`$, a fixed supplied face in a neutral box and just one dissenting vote. The fraction is deliberately small. The argument gives **no time lower bound** for a verifier with access to the whole print. On this family a uniform polynomial-time reader of the entire print needs no word at all.

## Question and conventions

All logarithms are binary. Give a board of $`2W`$ by $W$ unit cells with $`W=tS`$, southwest-to-northeast diagonals, $`t\ge2`$ and $S$ a positive multiple of $`36`$ bounded by a fixed positive integer power of $N$. Outside the interior override all labels to $2$ except $`0,1`$ respectively at $`(W-1,0),(W,0)`$. Supply a two-output gate list and **any** full triangular face. High output one means label $2$, otherwise take the low output. Full means three distinct labels. The sign is $`+1`$ for cyclic order $`012`$ counterclockwise and $`-1`$ otherwise. The face's vote is the right-half indicator XOR the negative-sign indicator.

A box of $S$ by $S$ cells has charge equal to its signed sum over full faces. On each literal half all nonzero charges agree in sign. Every box containing a full face has a nonzero charge in the same half within Chebyshev distance $R$ in box indices, possibly in itself. Require

```math
 0\le R\le t-1,\qquad R\le 2^{(\log\log t)^2}.
```

Write $d$ for right charge and $T$ for the number of full faces. The oriented step weight $`[01]-[10]`$ sums around a triangle to its signed contribution. Interior edges cancel in pairs. The exterior contributes one, so left charge is $`1-d`$ and the excess of one votes is $`2d-1`$. The answer is $`b=[d\gt0]`$. The required relative margin $`|2d-1|/T`$ is at least $`1/P(N)`$ for a fixed positive integer-valued polynomial eventually at least two, or at least a fixed rational strictly between zero and one. The lower bound also works for $`1-2^{-N^\alpha}`$ at any fixed rational $`0\lt\alpha\lt1`$. With exact unanimity the supplied vote would suffice.

For each proposed bit at least one word must accept on every promised instance of that bit, with **no** accepting word on any opposite promised instance. The word may depend on all the printed data. Outside the promise the tests are unconstrained apart from the stated resource bounds. No inference here requires an answer on a mixed print.

For comparison, $`k=\lceil\log(2R+1)\rceil`$ bits per offset suffice to name a charged box relative to the supplied box. Two offsets and a scan of $`4S`$ perimeter labels give a uniform polynomial test. Reject if the indicated box is out of range or in the other half, or if the charge vanishes. A nonzero charge gives the answer by its half XOR its negative-sign bit, including when the supplied vote is wrong. Coverage supplies at least one such box. The clipped rectangle can contain at most $`4S(2R+1)`$ charged boxes by cancellation and sign agreement. This permits a short rank. The count alone gives no way to verify that rank cheaply.

## Construction and exact cost

Take $j$ tending to infinity through powers of two. Use

```math
 \begin{aligned}
 n&=2^j,\qquad m=n^{1/4},\qquad L=n^{3/4},\qquad q=2^{-16}nj,\\[0pt]
 t&=2^n,\qquad R=2^{j^2},\qquad S=36,\qquad J=t/(2R).
 \end{aligned}
```

The radius attains the cap. The [stretched layout](layout.md) has $`T=2J+3`$ full faces and margin $`1-2/T`$. All routed faces agree in vote and are individually charged. The remaining two have opposite votes and cancel within the supplied box. Every choice of supplied face is allowed by the original problem. We give the same address of one of that pair on both sides. This subset already tests the universal supply requirement.

The two older ingredients are the [current comparison](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/currents.md) and the [four-side routing](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/tiles.md#a-block-with-four-signed-port-counts). The original current sites form a grid of size $`2r`$ by $r$. Two mirrored hidden positions vary in two coordinates, with $`r^2`$ choices. Each current site becomes a block of logical sites. The [new spacing](layout.md#what-stays-public-and-what-varies) gives

```math
 Q=4m,\qquad D=2^{15}m^2,\qquad U=8Ln^{16},
 \qquad r=\frac{R}{2DU}=\frac{R}{2^{19}n^{69/4}} .
```

Every logical site is represented by a hub within its square of side $U$ physical boxes. The hub state costs at most four current observations. The role of the random turns in the connecting corridors is to keep the total number of hubs accessed small. Storing these turns efficiently is essential, since the observation budget grows with the print.

### Gate count

Let $`\ell(x)`$ denote binary length, including $`\ell(0)=1`$. In the [ordinary binary format](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions) let $`i=\ell(2W)+\ell(W)`$, let $g$ be the gate count and let $`\lambda=\lceil\log(i+g+2)\rceil`$. Include both constant wires, unary input and gate counts, every truth table and both indices per gate, the two output indices and the supplied triangle. The length is exactly

```math
 N=2(\ell(S)+\ell(t)+\ell(R))+3+i+g+2+g(4+2\lambda)+2\lambda+(i+1).
```

Here are conservative constants for one implementation. They are included to make $c$ independent of an unspecified circuit-size constant.

* The [control circuit](storage.md#control-data) places the parity bank at index $`4n`$. The bank, alignment and $n$ selectors use at most $`6n`$ gates. Its untransposed linear circuit needs at most $`n+o(n)`$ XOR gates for subset sums and evaluations. Reversing every wire uses at most the number of incoming references plus outputs in additional XOR gates. Including copies, $`32n`$ gates suffice for this entire part for large $j$.
* Use one lookup of a logical table entry per vertex. The public tie rule selects a single box and hence at most one corridor. The [raw table](storage.md#table-lookup-with-variable-wires) has $`H=2^{16}m`$ rows of $`384La`$ bits, with $`a=16j`$. For $`p=j/8`$ low-index bits, there are $`H\cdot384La/p=3\cdot 2^{30}n`$ projection gates. Selecting high address bits takes at most four gates per projection by binary multiplexing. The bank of all low-address functions and the transpose on one selected entry cost $`o(n)`$ gates. Thus $`2^{35}n`$ gates suffice for lookup and decoding.
* The only coordinates of order $n$ bits are the two original coordinates and the long geometry calculations. Divide each by 36 with a six-bit remainder and a one-bit input per step. Each of seven next bits is a Boolean function on seven inputs, implementable by a binary multiplexer tree of fewer than $`2^{10}`$ gates. Subtract the seam and first strip offsets, check bounds for the public pair, inlet and translated rectangles, and select the type by shifted strip index. Only the low $`O(j^2)`$ bits of relative coordinates continue to the local logic. In detail, comparing the horizontal coordinate to the two array limits and subtracting the left limit suffices. For vertical placement subtract two, split at $`\log R`$, compare the high part with zero and $J$, and check the low part against $`R/2`$. The inlet, exterior overrides and spare pair use comparisons to the board limits and to the two special rows, columns and offsets in [the layout](layout.md#what-stays-public-and-what-varies). The one variable inlet column is obtained by adding a local offset to its fixed base. This uses fewer than 256 long additions, subtractions, comparisons or selections in addition to the two divisions. Each can use fewer than 64 binary gates per bit by ripple carry and selectors, on at most $`2n`$ bits for large $j$. A budget of $`2^{24}n`$ covers all these operations.
* Every remaining operation has size $`o(n)`$ by [the seed and address counts](layout.md#seeds-and-address-cost), including the $`O(Lj)`$ parallel tests and the logical states and finite tiles. Give the last gate a fixed projection from the reconstructed answer bit among the controls, leaving the two labeller outputs as before. This adds one gate with public indices and table. The internal signal is available to a reader evaluating the list. It is not an extra output of a vertex probe.

In particular $`n\le g\le 2^{48}n`$, $`\lambda\le2j`$ and $`N\le2^{52}nj`$ for large $j$, and $`N=\Theta(nj)`$. It follows that $`\lfloor cN\rfloor\le q`$. All lengths, bank locations and field bases can be public. All data-dependent bits in the list are low bits of wire indices. The test may address any of them. The construction prices the cost of implementing the labeller itself. No writer for the family need solve a search problem.

## The adaptive lower bound

Fix one proposed bit and let $M$ be the number of possible words. We explain the combination of two probability arguments because interchanging their quantifiers would miss tests directed by a certificate.

**One common source law.** For each hidden address $z$ on the proposed side use the [source heights](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/currents.md#count-a-prefix-before-it-hits) generated from the short polynomial seed. Sample the geometry polynomial, table and conditional selector indices as specified in [storage](storage.md#exposure-during-a-run-of-the-test) and [layout](layout.md#seeds-and-address-cost). These are distributions on actual legal printed inputs. They are the same for all the words. Let $`p_{w,z}`$ be the probability of real acceptance for word $w$ at $z$. Completeness gives $`\sum_w p_{w,z}\ge1`$ separately for every $z$.

**One tree at a time.** Simulate its direct control reads by a fixed array of independent fair bits and draw the ordinary raw table and geometry polynomial. Conditional on all logical control data the projection property gives the correct adaptive transcript distribution upon averaging over the simulated bits. The raw table is used both for labelling and for direct reads, including repeated copies of a printed bit. Apply [the observation bound](observations.md). Stopping costs at most $`\epsilon=2^{-3j^2}`$ in acceptance probability **per word and address**, even conditional on the current field.

Fix the simulated control replies, raw table and geometry polynomial. What remains is a deterministic tree of at most $Q$ current probes. This fixing is independent of $z$ and of the original current field. In particular the fixed control replies contain no evaluation of an internal gate. The simulation may compute all potential geometric matches, but it uses only the logical states paid for on exposure. It returns rejection on overflow.

**Soundness for each fixing.** Every reference transcript of the current tree on the opposite side extends to a legal opposite **print** with all observed data. First fit the touched heights by the opposite polynomial mode, retaining the reference hidden positions. Keep the geometry polynomial and the whole raw table. Now choose the control encoding by the projection property, matching the at most $q$ observed bits with the newly specified logical controls. These choices reproduce all actual observations by induction on their order. There is no demand that unused simulated control bits be consistent with the new instance. Each accepting opposite transcript would therefore contradict soundness. The opposite print may depend on the word and the individual transcript.

**First nearby query.** For precision, let $`H_0=4Q(2Q+1)^2`$. The [current lemma](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/currents.md#a-change-invisible-on-given-edges) compares a tree to a common reference law with opposite bit and uniform hidden address. One trace can come within distance $Q$ of sites for at most $`H_0`$ candidate addresses $z$. For a prefix avoiding $z$, at least half of the reference addresses also avoid that prefix. On each such comparison the change of base current can be absorbed on the queried edges by integer shifts of size at most $`4Q`$ at at most $`2Q`$ touched dual heights. Routing the charge difference in the unqueried component and integrating the remaining divergence-free current gives the shifts. The source interval of width $`K=32Q^2`$ fits into the widened reference interval under translation, with ratio of assignment counts at most two. The source prefix probability is therefore at most four times the reference prefix probability. Source independence on $`2Q`$ heights suffices. Reference soundness only needs the individual extensions just proved.

Apply this estimate immediately **before** the first nearby query. A leaf that never comes near cannot accept with positive source probability by opposite soundness. The first-query prefixes for one address are disjoint. Average the resulting inequality over the fixings. With $`h_{w,z}`$ the averaged probability that the reference trace for this word comes near the specified $z$, we get

```math
 p_{w,z}\le 4h_{w,z}+\epsilon,
 \qquad \sum_z h_{w,z}\le H_0.
```

Different words may use completely different trees and fixings. We need no joint completeness of the simulated trees. Summing the **original** completeness inequalities and using $`r^2\epsilon\le1`$ yields

```math
 \begin{aligned}
 r^2&\le M(4H_0+r^2\epsilon)
       \le M\big(16Q(2Q+1)^2+1\big)
       \le 2^{13}m^3 M,\\[0pt]
 R^2&\le 2^{51}n^{141/4} M.
 \end{aligned}
```

For words of fixed length $f$ this gives

```math
 f\ge 2j^2-\tfrac{141}{4}j-51 .
```

Allowing all lengths up to $f$ subtracts at most one more bit from the bound. Since $`k=j^2+1`$ and $`\log N=j+O(\log j)`$, this excludes $`k+O(\log N)`$ bits and matches $`2k`$ up to an additive $`O(\log N)`$. Either bit can be the proposed side of the comparison.

## Boundary of the result

The scale of the observation bound is sharp up to constant factors.

* A complete reader can evaluate the fixed final internal projection on zero input coordinates to recover the answer on these examples. For arbitrary legal descriptions unlimited computation can use all $N$ bits to recover the entire board. Even with the list hidden, [plurality prediction](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/result.md#why-arbitrary-label-trees-do-not-settle-the-printed-question) needs only $`4S(2N+1)`$ label probes with unlimited computation. At side $`36`$ this is linear.
* A probe to a **whole gate record** instead of one printed bit is a different unit. The lower bound still allows $`(c/2)g`$ whole gate reads and $`(c/2)N`$ labels together, since $`g(4+2\lambda)\le N`$. Conversely any fixed positive fraction of $N$ whole gate reads covers the entire $`g=o(N)`$ list eventually on this family. Geometry, dimensions and the supplied address are public constants here.
* The [one-offset test with efficient interval sums](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/result.md#when-one-offset-works-with-full-inspection) and the [equivalence with a graph and a current square](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/result.md#an-equivalent-question-with-arbitrary-print-access) are unaffected. Whether the full printed promise has general uniform polynomial-time tests with one offset and logarithmic overhead remains open. An unrestricted negative answer would separate $`\mathrm P`$ from $`\mathrm{NP}`$ by the two-offset existential language. There is no such conclusion from this probe theorem.

A separate quantitative decision is whether the same lower bound can handle **half** of the entire print in individual probes. The present templates expose all control selectors long before then. One would need new storage or an obstruction that survives reading them. The proof here does not optimize the fraction.

## Comparison and verification

**Exposure.** I wrote [the preceding result](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/result.md) and the related radius and margin records and proposed this quantitative test. Before new comparisons I expected the old family to lose to reading its variable pin values and thought a shared bank using the parity of a whole wire address might protect the control data. The difficulty was how to answer a linear number of label probes without printing the corresponding number of independent heights. The solution proposed here spends polynomial geometric spacing to reduce that number, with a separate lookup that supplies each corridor's many short coordinates.

**Closest sources.**

* [Friedl, Ivanyos, Santha and Verhoeven, v1, 24 May 2005, Definition 8 and Theorems 1–2](https://arxiv.org/pdf/quant-ph/0505185v1#page=5) give signed boundary flow. [Kontogiannis, Panageas, Pollatos and Yan, v3, 26 October 2026, Section 4, Theorem 4.2](https://arxiv.org/pdf/2609.23879v3#page=19) and [Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=28) are prior for broad signed correspondence. No withdrawn analytic degree claim is used. Here the vote count follows from the physical terminals and the two actual cancelling faces.
* [Gerbner et al., v2, 1 September 2016, proof of Theorem 1.2](https://arxiv.org/pdf/1211.3000v2#page=8) give a path adversary. [Brânzei and Li, v3, 12 December 2025, Section 5.1.2](https://arxiv.org/pdf/2101.00061v3#page=12) and [the 2026 journal account, pp. 12–13](https://ems.press/content/serial-article-files/52518#page=12) use random folded segments and prefix counting in rounds. Here the test is fully adaptive, sees bits of the generator itself and can use a different tree per word. A bound on the probability of discovering distant segments must pay for repeated entries and for every word.
* The [lookup, product and concatenated codes](storage.md) use standard constructions. The projection calculation is the linear case of the orthogonal-array property in [Hedayat, Sloane and Stufken, Theorem 4.9, restated in Proposition 2.5 here](https://arxiv.org/pdf/1002.4088v2#page=2). The relevant distance for a bank of selectors counts every low address bit. These tools by themselves would leave the label observations uncontrolled.

**Search scope.** Program, semantic, local history and paper searches used printed probes, short certificates, limited independence, linear circuits, codes, planar paths and search in rounds. The [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) had arXiv 316 with updates through 25 December 2026, July Crossref links and the 10 November 2026 S2AG computer science subset with citing years from 2020. Two broad abstract searches ran out of temporary space. Title and identifier searches and online primary statements were used for those leads. Under the preprint and [journal](https://doi.org/10.1002/rsa.20120) IDs the product-code comparison had 30 S2AG citing entries and no references. The orthogonal-array restatement had 25 citing entries and no references under both IDs. The Brânzei and Li preprint had five citing entries and 40 references. The [journal DOI](https://doi.org/10.4171/MSL/56) and [Gerbner et al. journal DOI](https://doi.org/10.26493/1855-3974.788.89a) lacked linked corpus IDs. There were no S2AG edges under the path adversary preprint, the signed flow preprint and [journal](https://doi.org/10.1007/s00224-008-9121-2), or the recent signed correspondence preprint. Historical synthesis and book records have incomplete coverage. These searches leave priority and some edition comparisons open.

**Coverage.** This is a candidate without independent review. [Coordinates.lean](Coordinates.lean) proves two linear projection statements. [Progress.lean](Progress.lean) checks the filled prefix, repeated-index count, threshold for complete traversals, summation with a stopping allowance and the change of radius. In its final lemma $`V=Ln^{16}`$ and $W$ is the number of words. All seven axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. Geometry, circuit sizes, conditional probability arguments and their interface with the [earlier current proof](https://github.com/amcnamara/research-complexity/blob/d030919b801bcfaf2156fb84c785a5257fbc0c10/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-offsets/currents.md) remain hand derivations.

* [Storage controls](storage.py) check 6,885 unread spans, 512 adaptive fibers, 256 small product inputs, 352 address and output pairs and six parameter choices.
* [Binary format controls](indices.py) vary each of 192 data bits separately and verify its exact location in a 5,611-bit toy print. An independent parser checks 4,096 evaluations and both possible values of the final internal gate. These are syntax and circuit controls only, with no geometric promise on the toy gate lists. Six additional widths check the total length at the worst allowed gate count.
* [Routing controls](routes.py) check 98,304 single-box queries and 24 stretched instances with 185,534 used boxes and 184 full faces including the public pairs.
* [Observation controls](exposure.py) check 150 two-discovery schedules on 625 adaptive runs, 76,992 conditional jump tests and the growth inequalities at six widths. The small controls test individual steps. They do not enumerate the asymptotic family.

Replay from the repository root with the pinned Lean environment and the linked routing commits available.

```sh
sh programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/check.sh
```
