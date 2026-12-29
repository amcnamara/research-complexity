# A supplied triangle with a quasipolynomial radius bound

**Candidate for the alternative obligation.** The signed vote with polynomial box side, an arbitrary supplied face, an inverse-polynomial relative margin and the radius cap

```math
 R\le 2^{(\log_2\log_2 t)^2}
```

is equivalent to **two descriptions of the same bit**. One is an unrestricted [common first bit](../../../../../../CONTROL.md) instance at locality 12. The other is a polynomial-time verifier with a nonempty set of accepted words of length $`O(\log^2 n)`$ and unanimous answer tags, for input length $n$. There is no requirement to supply an accepted word. All logarithms below are binary.

Consequently a deterministic polynomial-time many-one reduction from the unrestricted common first bit to this supplied problem exists **if and only if the common first bit itself admits such short certificates on both sides**. The implication to short certificates applies to arbitrary maps reading the entire input. No such certificates for unrestricted common bit are assumed here.

| Hypothesis or access | Consequence |
|---|---|
| Printed capped board of length $N$ | Deterministic time $`2^{(\log N)^2+O(\log N)}`$ |
| Common bit maps to the capped board with length $`O(n^d)`$ in polynomial time | Common bit has a separator in time $`2^{d^2(\log n)^2+O(\log n)}`$ |
| A polynomial-time separator for the capped board alone | Common bit of width $a$ and length $n$ has a separator in $`2^{O(\sqrt a)}\mathrm{poly}(n)`$ time |
| Only pointer access to arbitrary source tables, with polynomial setup and label probe cost in $`a+N`$ | [A reverse map requires](queries.md) $`\log N\ge\sqrt a-O(1)`$ and can attain $`\log N\le\sqrt a+O(\log(a+2))`$ |

The last row uses a separate oracle model. It gives no lower bound on arbitrary separators of printed descriptions. The third row uses a larger construction and does not imply a polynomial reduction.

## Promise and length

Use [the signed box problem](https://github.com/amcnamara/research-complexity/blob/84410d92d6aa57ff6c74a4feb996102fef47bfd8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin/result.md#problem) with integers $`S=36m_0\ge36`$, $`t\ge2`$, $`W=tS`$. The grid has $`2W`$ by $W$ unit cells with southwest-to-northeast diagonals. Give the boundary label $2$ except for $`0,1`$ at $`(W-1,0),(W,0)`$ respectively. A full face has three distinct labels. Give it sign $`+1`$ for cyclic order $`012`$ counterclockwise, and $`-1`$ otherwise. A box of $S$ by $S$ cells has charge equal to its sum of signs. Nonzero charges must agree in sign within each half. Every box containing any full face must have a nonzero charge within Chebyshev distance $R$ in box indices in the **same half**, possibly in itself. Impose the displayed cap and $`0\le R\le t-1`$. Require $`S\le N^c`$ for a fixed positive integer $c$.

Each full face votes by its right-half bit XOR the indicator of negative sign. A supplied address names **any** full triangle, possibly on a detached component and possibly voting against the answer. No list, sign count, sample or chosen-path information accompanies it. Write $d$ for right charge, $T$ for the actual number of full faces, and $`V_1,V_0`$ for the two vote counts. The signed incidence of an oriented edge is $1$ for $`01`$, $`-1`$ for $`10`$, zero otherwise. Its sum around a face gives the sign on full faces and zero elsewhere. Opposite traversals cancel in the interior and the exterior contributes one. Thus

```math
 d_{\rm left}=1-d,\qquad V_1-V_0=2d-1,\qquad
 A=|2d-1|=\sum_B|z_B|,\qquad b=[d\gt0],
```

where $`z_B`$ is box charge. The absolute sum uses sign agreement in each half and integrality of $d$. The target is $b$. Require relative margin $`\mu=A/T\ge1/P(N)`$ for a fixed known positive integer-valued polynomial $P$ eventually at least two, or $`\mu\ge\gamma`$ for a fixed rational $`0\lt\gamma\lt1`$. The equivalence also holds for $`\mu\ge1-2^{-N^\alpha}`$ for any fixed rational $`0\lt\alpha\lt1`$. Exact unanimity is treated separately.

Use [the binary dimensions and gate list](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions). For $`\ell`$ the usual binary length including $`\ell(0)=1`$, set $`p=\ell(2W)`$, $`q=\ell(W)`$, $`i=p+q`$. A two-output labeller with $g$ binary truth tables receives these coordinates low bit first within each. High output one means $2$, otherwise use the low bit. With two constant wires and indices of width $`w=\lceil\log(i+g+2)\rceil`$ the length is

```math
 N=2(\ell(S)+\ell(t)+\ell(R))+3
   +i+g+2+g(4+2w)+2w+(i+1).
```

The last term counts the supplied address. All maps are uniform and deterministic and preserve both promise sides. Time bounds cover every input. Incorrect syntax may be rejected. Neither circuit advice nor a test of the semantic promise is available. Mixed inputs outside a promise can be answered arbitrarily.

## From a board to two descriptions

**Global comparison.** Use [rank pairing in each box](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/boxes.md#pair-crossings-in-each-box). There are $`8t^2S`$ possible perimeter steps and one special source. Keep the $`01`$ steps as incoming ports and $`10`$ as outgoing, in counterclockwise order. Across a shared edge join outgoing to incoming, with the source feeding the sole exterior port. Inside a box pair equal ranks of incoming and outgoing ports, from incoming to outgoing. Use self proposals for missing incidences, including the predecessor at zero. Loop unused codes.

All actual edges are mutual. Each port has its external incidence and at most one internal one. Box $B$ has $`|z_B|`$ unmatched ports, sinks for positive and sources for negative charge. Label by half XOR source status. A charged right box is positive exactly for $`b=1`$. A charged left box is negative exactly for $`b=1`$, since $`1-d=0`$ precludes any such charge there. This holds on every component, including those missed by the supplied face. The graph has exactly $A$ nonzero endpoints.

Schoolbook address conversion and two scans of a perimeter, with label copies, counters and selection by rank, take $`r=O(p^2+S(g+p))`$ combined input bits and binary gates. The [trace reduction](https://github.com/amcnamara/research-complexity/blob/b0788d5989d3f34732c4eefdc782c913de70b683/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/traces.md) with its [reviewed bound](https://github.com/amcnamara/research-complexity/blob/1ab26ca31db20960d262f325e7ac7810cec5323b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-agreement/review.md#cost-including-wiring) preserves every nonzero endpoint and its label as the first bit. It uses width $`O(r)`$, locality at most 12 and $`O(r\log(r+1))`$ printed bits. This step uses no radius or margin promise.

**Short certificates.** Name a box relative to the supplied box by two integers from zero to $`2R`$, subtracting $R$ from each to obtain offsets. Use

```math
 m=2\lceil\log(2R+1)\rceil\le2(\log N)^2+6
```

bits, including zero bits for radius zero. Reject out-of-range encodings and boxes outside the given half. Compute the named box's charge by a counterclockwise sum of its $`4S`$ boundary steps. Activate the word exactly for a nonzero sum. Tag it by side XOR negative charge. This is the same valid test as for an unmatched port. Coverage gives at least one active word. The circuit uses $`O(r)`$ gates by the same address arithmetic and perimeter scan, even if the supplied triangle votes incorrectly. Each active word names a different charged box. No certificate contains a full absolute coordinate.

**A single perimeter.** The entire clipped square of candidate boxes is a rectangle with one or more charges, all of the same sign. Its boundary has at most $`4S(2R+1)`$ steps. Its signed sum therefore gives the sign directly. This [earlier perimeter test](https://github.com/amcnamara/research-complexity/blob/2a0932b4734483f486e215e0be9581e65cfb017a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-neutral-patches/result.md#an-observable-valid-on-every-component) also bounds the number of active words by $`4S(2R+1)`$, since their absolute charges sum to the magnitude of the perimeter sum. Hence the deterministic test pays for a perimeter even though the two-offset certificate ranges over an area.

The perimeter time is $`O((1+S(2R+1))\,\mathrm{poly}(N))`$, including all labeller evaluations and counters. The geometry field implies $`\log t\le N`$, giving the first row of the table. To bound time off promise, cap the scan with integer comparisons $`S\le N^c`$, $`R\le2^{\lceil\log N\rceil^2}`$ after checking syntax. They hold on every promised input and need no exact test of the real-valued radius cap. Use the same checks before unrolling the verifier or graph. Composition with a length bound $`O(n^d)`$ proves the second row.

## Converse and exact criterion

One fixed **joint problem** makes the quantifiers explicit. Take a locality-12 common first bit instance and a gate list on $m$ input bits returning an activity flag and one tag bit. Use combined printed length $n$, including all wires. Require $`m\le\lceil\log(n+2)\rceil^2`$. The graph has a valid source, some word is active, and every nonzero endpoint and every active word report the same $b$. Output $b$. The forward map above fits this fixed coefficient by padding with unused gates if necessary. For instance adding $`(N+2)^4`$ gates suffices with the displayed bound on $m$. This is polynomial padding. In the reverse direction check the explicit length and arity bound before generating the image, returning a fixed description on failure. This keeps printing polynomial even on malformed inputs with too many free bits.

**Joint problem to capped grid.** The [row construction](band.md) takes the original graph with $E$ answers, uses $`J=2^h-1`$ alternating copies, and places the two faces of each active word along the seam in its own otherwise blank box row. A fixed pair in the preceding row supplies the requested address. The row at distance $`1+j`$ is charged precisely for an active word $j$. For $L$ active words the full population, margin and geometric fields are

```math
 \begin{aligned}
 T'&=JE+2L+2,& \mu'&=\frac{JE+2L}{JE+2L+2},\\[0pt]
 S'&=36,& t'&=2^{a+h+1}+2,\qquad R'=2^m ,
 \end{aligned}
```

where $a$ is the graph width. Neither the charged box nor an endpoint must be located by the writer. In particular $`h\ge2^{\lceil\sqrt m\rceil}`$ suffices for the cap and costs $`O(n+1)`$ bits of tag width under the joint bound. [The gate and address count](band.md#radius-and-printed-cost) gives output length $`O((n+1)\log(n+2))`$ with the stated margin. Membership in the joint promise guarantees correctness for the public pair and every other allowable supplied address. The pair costs **two actual faces**. Its contribution to the signed difference is zero.

The two maps may be composed. From a board the graph has $`E=A`$ answers, and the auxiliary circuit has $L$ active words equal to the charged boxes in the clipped rectangle. With $r$ as above choose $h$ of order $`\max(r+m+2,2^{\lceil\sqrt m\rceil})`$ up to the fixed threshold constant, using the direct construction on the two outputs without padding. The locality-12 trace expands to $`O(r)`$ binary gates. The resulting length is $`O((r+h)\log(r+h+2))`$ and $`T'=JA+2L+2`$. The original $T$ need not be preserved. This operation need not select or even identify the supplied component on the old board.

**For arbitrary promise problems.** Let $X$ have two promised sides. Then $X$ reduces to the capped problem precisely when both statements hold.

1. $X$ reduces to the common first bit at locality 12.
2. On length $n$ there are uniform polynomial-time tests $`D_b(x,y)`$ for $`b\in\{0,1\}`$ with $`|y|=O(\log^2(n+2))`$. On each promised input the correct test has some accepting word and the other has none.

For necessity project the two descriptions, noting that polynomial length changes preserve the order of the logarithmic budget. For sufficiency fix $x$ and unroll the two tests on their free witness bits. A selector bit chooses the test and is the tag. Use a fixed witness length with a length field and padding if necessary. A bounded tape updated by local rules and frozen after halt yields a polynomial-time circuit writer. The first reduction supplies the graph. The two outputs may be produced separately. A larger constant on the squared logarithm can always be absorbed by polynomial padding of this joint print, or use [the variable coefficient bound](band.md#radius-and-printed-cost) directly. Outside the two sides, the tests may both accept or both reject. The proof never calls a separator on mixed outputs to infer anything on a promised input.

In particular take $X$ to be unrestricted common first bit. The first condition then holds by identity. For **total languages** the second condition is membership in $`\beta_2\cap\mathrm{co}\text{-}\beta_2`$ in the [bounded nondeterminism convention](https://doi.org/10.1007/BF02090764) of Díaz and Torán. For promise problems these are tests on the two promised sides, with no assertion that they recognize complementary languages everywhere. The graph requirement is separate in either formulation.

## Equivalent endpoint placement

There is a version of the joint comparison with one labelled circuit graph. Keep the valid source and common output at every nonzero endpoint, with a **separate label circuit**. Additionally require a nonzero endpoint among the first $`2^m`$ numerical addresses, for $`m=O(\log^2 n)`$ given as a field no larger than the vertex width. For a fixed syntax use the same coefficient and padding rule as for the joint problem. Guess the short address, check mutuality and endpoint status, and output its label. This gives the second description. The trace gives the first.

Conversely start from the joint problem. Take $`w=\max(a,m+2)`$ and $`w+1`$ address bits. Leave zero at zero and rename every other old vertex $v$ as $`2^w+v`$, translating all proposals and labels. In the lower range add the edge

```math
 2j+1\longrightarrow 2j+2
```

for every active word $j$. Give both vertices its tag. Loop all unused addresses including the two vertices of every inactive word. The added pairs are distinct, exclude zero and fit strictly below $`2^{m+2}`$. Thus there are $`E+2L`$ nonzero endpoints and the new prefix promise holds with $`m+2`$ bits. Addition, parity, range tests and evaluation of the original circuits cost polynomial size. Use a fixed polynomial amount of padding to accommodate the extra two prefix bits if necessary. This formulation keeps the label separate because the first address bit of a short prefix can be constant. No claim is made that trace encoding preserves small numerical addresses.

## When short words are unavailable

The unrestricted comparison can always take $`m=a`$, activating every nonzero endpoint of the original graph with its actual first bit. At fixed locality this costs $`O(a)`$ gates by two compositions and equality tests. It gives a valid [larger image](band.md#radius-and-printed-cost) of length $`O((1+\sqrt a)2^{\sqrt a})`$. Printing it takes $`2^{O(\sqrt a)}\mathrm{poly}(n)`$ time. A polynomial-time separator for the capped problem therefore yields the third row of the table. In the fully padded fixed-width format $`n=\Theta(a\log(a+2))`$, this is $`2^{O(\sqrt{n/\log n})}`$ time for growing $n$. More generally for arbitrary polynomial reduction lengths $`N(n)`$ the perimeter test pays $`2^{(\log N(n))^2+O(\log N(n))}`$ plus the time to generate the image. At no point is $`2^{\sqrt a}`$ itself treated as a polynomial in $a$.

[The pointer bound](queries.md) explains why a method using only local queries to arbitrary tables faces this cost. The table allows arbitrary permutations whose complete local descriptions at fixed locality may not exist. Consequently the obstruction cannot rule out a polynomial reduction on the actual explicit inputs.

**Boundary cases.** For $`S(2R+1)`$ polynomial in $N$, in particular radius zero here, the perimeter test is polynomial. With no supplied triangle the [unanimous routing layout](https://github.com/amcnamara/research-complexity/blob/84410d92d6aa57ff6c74a4feb996102fef47bfd8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin/layout.md#graph-and-placement) already gives the unrestricted common-bit equivalence at radius zero. With an address and exact unanimity $`\mu=1`$, the literal half and sign of that very face give the answer with two label evaluations, since validity determines the third label. Supplying a fixed cancelling pair would violate that promise. If all full faces lie in one literal half, the address's half suffices even when the votes disagree. In general $`\mu`$ near one does not make either simplification valid. In the hard images exactly one face dissents and both halves contain full triangles.

## Prior work and verification

I wrote the previous [margin comparison](https://github.com/amcnamara/research-complexity/blob/84410d92d6aa57ff6c74a4feb996102fef47bfd8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin/result.md) and knew the signed seam and trace arguments. Before comparing this case with other results I recorded a prediction of the prefix criterion and a quasipolynomial consequence for the full reverse. I expected to move the early copies close to the spare pair. The construction above uses an independent certificate circuit instead.

* [The two-port result](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/witness.md#an-exact-classification) already gives a joint comparison and inserts active seam pairs in an enlarged box. Here activity may have arbitrary multiplicity among short words. Distributing the words over distinct constant-size rows and measuring their distance from a neutral supplied component gives the new reverse. The [earlier copied layout](https://github.com/amcnamara/research-complexity/blob/84410d92d6aa57ff6c74a4feb996102fef47bfd8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-box-margin/layout.md#length-and-radius-together) used a radius sufficient for any endpoint, which at the present cap can require superpolynomial length.
* [Díaz and Torán, December 1990](https://doi.org/10.1007/BF02090764) treat bounded nondeterminism. Compare the [definition](https://scispace.com/pdf/classes-of-bounded-nondeterminism-1v7rt583k2.pdf#page=3) and [Theorem 2 on circuit value](https://scispace.com/pdf/classes-of-bounded-nondeterminism-1v7rt583k2.pdf#page=5) in the indexed manuscript. The class and its circuit interpretation are prior. We directly unroll the two verifiers and retain a separate graph requirement.
* [Babichenko and Rubinstein, v2, Definitions 4.1 and 4.3 and Lemma 4.2](https://arxiv.org/pdf/1608.06580v2#page=12) provide earlier first-bit path and agreement questions. [The query calculation](queries.md) uses its own whole-pointer adversary. [Goldberg, v1, Definition 1.7](https://arxiv.org/pdf/1506.04882v1#page=4) gives an oriented Sperner path. [Friedl, Ivanyos, Santha and Verhoeven, v1, Definition 8 and Theorems 1–2](https://arxiv.org/pdf/quant-ph/0505185v1#page=5) give signed boundary flow. The broader signed correspondence of [Kontogiannis, Panageas, Pollatos and Yan, v3, 26 October 2026, Section 4, Theorem 4.2 and Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=28) is prior. No withdrawn analytic degree assertion is used.

I searched the programs index, history, papers, [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) and current external sources on short witnesses, bounded nondeterminism, the endpoint bit, signed boxes and query bounds. Local history was marked stale. The snapshot used arXiv release 316 through 25 December 2026, S2AG computer science dated 10 November 2026 with citing years from 2020, and July 2026 Crossref links. Citation and reference checks found three S2AG citing records and no references for Díaz–Torán. The Babichenko–Rubinstein preprint and [STOC identifier](https://doi.org/10.1145/3055399.3055407) shared a record with six S2AG citing records and seven Crossref references. Their [journal DOI](https://doi.org/10.1016/j.geb.2020.07.005) did not resolve locally. The flow paper, its [journal record](https://doi.org/10.1007/s00224-008-9121-2), Goldberg and the recent correspondence preprint had no local citation edges. Locators refer to the indicated versions. Edition equivalence and priority for the new comparisons remain open.

**Verification.** Run from the repository root with the pinned Git objects, Lean 4.19.0 and built sibling Mathlib.

```sh
sh programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-radius-margin/check.sh
```

[Band.lean](Band.lean) and [Pointer.lean](Pointer.lean) check five declarations each for the [row arithmetic](band.md#verification) and [query obstruction](queries.md#an-exact-path-test). [band.py](band.py) tests 3,588 layouts. [prefix.py](prefix.py) checks 347,136 combinations on all 3,072 valid raw proposal pairs at width two, including 204,720 mixed and 9,216 empty-active cases. It checks endpoint accounting there without prescribing a decision. The uniform maps, asymptotics, label rules and composition are hand proofs. The prior linked review concerns only the trace dependency. This ticket has no independent review.

**Remaining gap.** The existence of two short tests for unrestricted common bit is open here. A more local next decision is whether the charged-box certificate can always be shortened from two offsets to $`\lceil\log(2R+1)\rceil+O(\log N)`$ bits with polynomial verification. The perimeter bounds the number of active words but does not provide their ranks. [The label-access lower bound](queries.md#consequence-for-the-capped-radius) has leading coefficient one for the squared logarithm. It leaves a factor of two in the bit budget and leaves arbitrary inspection of the printed labeller free.
