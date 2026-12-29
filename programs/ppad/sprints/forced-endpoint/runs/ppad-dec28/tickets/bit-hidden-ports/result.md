# Hidden minority ports and the signed decision

TOPOLOGY · [Alternative obligation](../../../../../../OBLIGATIONS.md) · Candidate

**With a supplied full triangle and port parity, the exact comparison is a graph with one possible correction per endpoint together with a majority of one or three tagged words.** Both must describe the same bit. The correction is a polynomial-time check of a proposed witness, with at most one successful witness per endpoint. There need be no efficient way to tell whether it exists. The majority may have a dissenting word. Allowing opposite ports changes **both** parts of the [earlier representation](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/result.md).

[Reverse layout](seam.md) · [Cost of a minority](minority.md) · [Independence with few probes](access.md) · [Evidence and prior work](evidence.md)

## Problem and comparison

Use the [printed gate list and binary geometry](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions). Put $W=tS$ for $t\ge2$ and $S$ a positive multiple of $36$. Split every unit cell of $`[0,2W]\times[0,W]`$ along the southwest to northeast diagonal. The right half starts at $x=W$. Exterior labels are $2$ except at $`(W-1,0),(W,0)`$, labelled $0,1$. A triangle using all three colours is full, with sign positive for cyclic $012$ counterclockwise, negative for cyclic $102$. A box of $S$ by $S$ cells has charge equal to its signed sum. An entrance reads $01$ and an exit $10$ in counterclockwise box traversal. These perimeter edges are the ports.

Each box has at most three actual ports **including exterior ports**, with no supplied positions or directions. Every box with a full face is charged (radius zero). All nonzero charges within a half agree in sign. Ports within a box can point in opposite directions. The requested bit is $`[d\gt0]`$ for the right total $d$. The supplied datum is the address of **any** full triangle, including a detached one, and the parity of its box's port count.

Use deterministic polynomial-time many-one reductions, uniform in the full printed descriptions. Require correctness on every promised input, on both sides. No promise test, advice, randomness or error is assumed. The following symbols specify the comparison problems.

* $G$ is [common first bit](../../../../../../CONTROL.md) with locality at most $12$. Proposals are mutual, the all-zero source is valid, and only other vertices with exactly one incidence are answers. A loop has both incidences.
* $F$ uses the **graph syntax and source condition** of $G$. Its input includes a Boolean circuit $C(v,j)$ on a vertex and a fixed-width witness. For each answer $v$ at most one word $j$ works. Every answer must give the same **corrected** bit $`v_1\mathbin{\oplus}[\exists j\ C(v,j)]`$. The raw first bits need not agree. Locality applies to the graph, and the separately charged verifier may be a general circuit.
* $M$ is a printed activity and tag circuit with one or three distinct active words and decision the majority of their tags. $U$ is the case of exactly one active word. $T$ permits one or three words with **unanimous** tags.
* A joint problem supplies both descriptions with equal decision bits. No pairing of their witnesses is required.

| Supplied information, with succinct side | Equivalent decision |
|---|---|
| No triangle | $F$ |
| Full triangle and parity, including just the odd branch | $F$ jointly with $M$ |
| Even parity, known exact count, or any prescribed count of one, two or three | $U$ alone |

This table classifies promise reductions in either direction. A decision maps to a joint problem exactly when it maps to each part separately. [The access theorem](access.md) shows why neither part in the odd row can simply be discarded with few probes. It makes no separation claim for ordinary printed reductions.

## From the grid

Every full triangle has one binary edge bearing $0,1$, contributing its sign. A nonfull triangle has either none or two with opposite contributions. Thus interior edges cancel and the charge is entrances minus exits. The two half totals are $1-d,d$ because only the prescribed exterior edge contributes. At any charged box the sign of its charge equals the sign of its half total. With half bit $h$ (one for right), the vote

```math
h\mathbin{\oplus}[\text{net charge negative}]
```

is exactly the decision. On the left a negative charge means $1-d\lt0$. The left total cannot vanish there, so this gives the right threshold by integrality. This reasoning allows a full triangle of either sign inside the box.

### Giving every endpoint a named port

Use the [subset copies](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/copies.md#what-generalizes) up to the point of assigning colours. This part uses no purity assumption. Here are the details to distinguish the new vote from the old one.

Direct each internal binary edge from the triangle reading $10$ to the one reading $01$. At a boundary of a box introduce a separate port vertex inside it, sending to the incident triangle at an entrance and receiving at an exit. In the cut graph of a box every vertex has at most one incoming and one outgoing incidence. Its one-incidence vertices are its full faces and its ports.

For every nonempty sorted subset of actual ports take a copy of the entire cut graph, including all port vertices. Reverse every even-sized copy. At a port $p$ in its singleton copy join to the corresponding singleton across the wall, from outgoing to incoming, or receive from a special source at the exterior port. In each other copy toggle $p$ in the subset and join at the same port between those two copies. Toggling stays nonempty and within the cap and is involutive. It reverses which incidence is missing. Thus all joins are reciprocal. No port vertex is now an answer. Every other endpoint apart from the source is exactly a pair consisting of a full face and one of the nonempty subsets in its box. Portless boxes have no copies and by coverage no full faces. The number of copies of each full face is one, three or seven. Pairing by a fixed port, apart from its singleton, shows the net signed multiplicity is one.

### A unique correction

At each such endpoint take the first port $p$ named in its subset. The initial label is

```math
h\mathbin{\oplus}[p\text{ is an exit in the original box}].
```

Use two fixed-width indices in strictly increasing order for the correction word. Accept if both are actual ports of the same box pointing **opposite** to $p$. Ignore the reversal of the copy. There are at most two opposing ports, hence at most one witness. If $s$ counts ports of the named direction and $o$ the others, then $s\ge1$, $s+o\le3$ and $s\ne o$. Consequently

```math
s\lt o\quad\Longleftrightarrow\quad o=2.
```

The named sign is wrong exactly when a witness exists. This works for every subset size, every minority location and every full face irrespective of its own sign. In particular the neutral through boxes never have to report which end is correct. [The arithmetic lemma](Switch.lean) checks the equivalence with the nonzero-charge hypothesis.

For the graph before locality conversion use [canonical binary addresses](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/copies.md#from-binary-addresses-to-fixed-tables) with two subset-size bits and three perimeter fields of $`\lceil\log_2(4S)\rceil`$ bits. Zero padding and strict order remove aliases. Invalid codes loop and missing proposals point to self. Code zero has itself as predecessor, sending to the singleton port at position $S-1$ in box $`(t-1,0)`$ whose predecessor is zero. This gives the exact valid source.

One graph word needs at most nine vertex labels for subset, site, proposals and initial bit. With $a$ the bit length of $2W$ and $g$ the number of binary label gates, the width plus gates is $`r=O(a^2+g)`$ by schoolbook box-coordinate products and fixed-width comparisons. Apply the [labelled trace map](https://github.com/amcnamara/research-complexity/blob/b0788d5989d3f34732c4eefdc782c913de70b683/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/traces.md) at its [reviewed locality bound](https://github.com/amcnamara/research-complexity/blob/1ab26ca31db20960d262f325e7ac7810cec5323b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-agreement/review.md). This internal premise gives a source-valid graph of width $O(r)$ and locality at most $12$ with a bijection on answers, initial label as first bit and the original word recovered by projection. Use that projection in $C$. It suffices to read the named port and the two proposed positions, at most six vertex labels on answers. Out-of-range candidates reject. The promise is per answer, so invalid nonanswers cause no obligation. The graph, verifier and all wiring occupy $`O(r\log(r+1))`$ bits. The constant label-query counts describe the circuits **before** replacing graph gates by fixed tables.

### What the supplied face gives

For odd parity activate exactly the port positions on the supplied perimeter, one canonical word per position. Tag each by the initial vote above. A direct index test uses two vertex labels. The charged-box vote is precisely the majority, including the case of one minority among three. For even parity the count must be two, since the box is charged and has at most three ports. Activate only a strictly increasing pair of present positions. It is unique and both ports agree. A selector and fixed padding permit a common circuit width. Each test takes $`O(a^2+g)`$ gates.

For a known exact count $c$ use the strictly increasing tuple of $c$ ports, checking at most six vertex labels. This tuple is unique. Return the net vote on its entries, also for a mixed triple. This gives $U$ without finding the tuple. A unique tagged word by itself supplies $F$. Use the graph with only the edge $00\to01$ and loops on the two other vertices, and flip its single blue answer on an active word of tag one. Then $U$ also supplies the majority description. This explains why **no additional graph hypothesis** is needed in the last row.

### Converse and scale

[The seam construction](seam.md) assigns each possible endpoint a separate upper row. An initial terminal on its predicted half uses a single port of sign $e$. An accepted correction word adds two remote crossings, leaving charge $-e$ there and $2e$ in the formerly blank opposite box. This preserves the total and makes every charged box vote for the corrected bit. The last row realizes $M$ independently by one crossing per active word and a fixed detached pair supplying the triangle. Parity there is always odd. For $U$ one can instead replicate its unique slot any prescribed number of times through three. These maps need no lists, use polynomially many printed bits and account for the exterior contribution even when the answer is supplied outside its component.

With polynomial box side $S$, a supplied face suffices for a polynomial-time decision by reading the $4S$ edges of its box. This holds even when $t$ is exponential. With no face the polynomial-side problem is equivalent to $G$ by [rank pairing](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/boxes.md#pair-crossings-in-each-box) and the [one-port terminal converse](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/refinement.md) at $S=36$. If $W$ itself is polynomial, reading the ordered seam suffices with or without a face. The right sum counts upward $10$ edges minus upward $01$ edges. The exterior is fixed throughout. Counts in a single occupied box can give uniqueness without giving its direction or the locations to read.

The result concerns the **literal geometric halves** and **net box signs**. If one separately promises that the southwest colour of every full triangle is the answer, a supplied face gives it in one label read. Merely knowing that one face, its label word, its sign and even its detached component does not do this, as the [hidden pair](minority.md#one-inlet-and-two-optional-edges) demonstrates.

Even imposing **southwest colour zero on every full triangle** independently of the decision preserves all the succinct equivalences. In this refinement use $r$ and $n$ for the correction and activity word widths of the reverse construction. Isolate each ordinary terminal's original far-wall port in a square of side $36$ flush with that wall, centered along the wall. Use the [fixed-colour terminal rule](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/result.md#literal-colours-and-scale) inside. Replace each seam slot $p$ by two facing squares of side $36$ starting at relative height $36p$. Keep the upward ordering on their centered seam port. Use the same fixed-colour rule in each square. The correction slots are $2j,2j+1$ and the other slots are as in the [top row](seam.md#independently-supplying-a-face). These squares have disjoint interiors, agree on shared walls and fit the given scale since $`36\cdot3\cdot2^{\max(r,n)}\lt S`$. They miss the detached diagonal, whose two faces already have southwest colour zero. No through fill changes. Each small terminal uses the outer ring of nine subsquares to reach a center subsquare from the bottom for a sink or via its west edge for a source. The only full triangle then starts with zero. This preserves the exterior and all box charges, counts and budget bounds. These are changes to the reverse constructions. The forward maps did not inspect the southwest colour as a vote.

## Exact criterion for the earlier representation

Let $Z$ ask if a circuit with at most one accepting word has an accepting word. Let $D$ denote the supplied parity decision above. Let $P_0$ denote the [earlier supplied pure-port problem](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/result.md), equivalently $G$ jointly with $T$. All arrows in the table are uniform deterministic polynomial-time many-one reductions of promises.

| Target $X$ | Criterion |
|---|---|
| $G$, $T$, $U$ or $P_0$ | $`D\le_m X\ \Longleftrightarrow\ Z\le_m X`$ |

Necessity follows from [two optional crossings](minority.md#one-inlet-and-two-optional-edges), which give $`Z\le_m D`$ with fixed odd parity. For sufficiency use the following arguments separately.

**Graph.** Suppose $`Z\le_m G`$. For an $F$ instance, keep its base graph as a spine with an extra register initially zero. At every nonzero endpoint $v$ attach the graph returned by the hypothesized map on the circuit $`j\mapsto C(v,j)`$. Identify its source with $v$ on the spine. Keep the attachment forward at a sink, reverse it at a source. This fills the unique missing incidence at the joint. All other endpoints are precisely pairs of a base answer and a nonzero answer of its attachment. Return their first bits XORed. The attachment answers all give the existence flag, so the result is common.

There is one uniform circuit for the attachment proposals, with $v$ as input. Simulate the polynomial-time printer, validate syntax and source, and use padded zero suffixes in a fixed maximum width, making unused words loop. Replace a malformed output by a fixed valid graph. At a genuine answer the input to the printer is promised. At a nonanswer attach nothing. For reversal and the joint use the actual mutual edges. Missing incidences can propose self. A polynomial-size circuit can evaluate a table selected from the simulated description by multiplexing. The original source remains valid. The trace conversion gives fixed locality. This is the endpoint product operation with the second factor depending on the first answer. It also follows from the [more general sparse criterion](https://github.com/amcnamara/research-complexity/blob/3c8bf59bd99097072b3e9ad8b53e4ed66f026135/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-sparse-ports/comparison.md).

**Tagged words.** Suppose $`Z\le_m T`$ or $`Z\le_m U`$, using the desired target. From $M$ form the circuit accepting a strictly increasing triple of active words. It has either zero or one answer. Map this test by the hypothesis. In the output accept a canonically typed word of either of the following forms.

1. A sorted active triple with its majority tag.
2. One active word together with an active word of the mapped test tagged **zero**. Give this pair the first word's original tag.

Use disjoint type bits and canonical padding. At three only the first type works, uniquely. At one only the second works, with exactly the multiplicity of the zero certificate. Every accepted tag is correct. This gives the target, with deterministic polynomial overhead and no query on an ambiguous circuit. Project and combine the two maps for $P_0$. In particular $D$ always contains $P_0$ by restriction. Equivalence with it has exactly the criterion above.

A deterministic polynomial-time separator for $D$ also exists exactly when one exists for $Z$. For the reverse implication test for the sorted triple and recover it one bit at a time by restricting its unique witness to a prefix. If absent, recover the unique active word the same way. This is a decision implication, with polynomially many adaptive promised tests. [The cost and hierarchy consequences](minority.md) distinguish these unrestricted statements from access lower bounds.
