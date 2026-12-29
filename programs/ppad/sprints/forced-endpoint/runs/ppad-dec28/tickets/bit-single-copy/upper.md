# Keeping a single occurrence at greater printed length

The [lower bound](lower.md) at `6704c86879e734123f46904cbf50c5ebce8b7200` rules out the requested linear length. Here is a candidate positive bound if we relax length alone. This uses the [earlier transfer](../bit-map-cost/transfer.md) at `ac81f0bd320c741d73f37078f42ad467de25d822`, in particular its two graph constructions. I give the modifications and the separate arguments they require. This is an extension by the same author.

**Claim.** Fix the joint ordered format with $`n\ge1`$ input bits, $`s=2^k\ge3n`$ total wires and $L=(s-n)(2k+4)$ source bits. Assume $G(0)=0$, $`F(0)\ne0`$ and $G(F(0))=0$. There is a log-space uniform positive projection to explicit two-input records with

```math
m=O(s\log^2 s)=O(L\log L),\qquad
N=2m(2\lceil\log_2 m\rceil+4)=O(L\log^2 L).
```

Every one of the $L$ positions occurs **exactly once**. All target names are fixed. The physical zero is a valid source. The other endpoints correspond bijectively in both directions of incidence and in first bit, including when their colours disagree. The map uses no instance analysis or random coins.

There are two costs to account for. First, using the name bits as data requires a circuit that retrieves many addressed bits at once. Second, that circuit must be available at both ends of a local edge although its program is printed only once.

## 1. A graph with fixed wiring and a program as data

Let $D$ be the ordered source string. For clarity, let $T(s)$ bound the number of binary gates for a fixed, log-space uniformly ordered circuit which, given $s$ bits and $2s$ arbitrary $k$-bit addresses, returns the $2s$ addressed bits. Queries need not be distinct. Take $T$ polynomially bounded.

Use the states and guaranteed transitions of [Section 1 of the earlier transfer](../bit-map-cost/transfer.md#1-a-graph-with-local-legality-tests). Each candidate label $X$ holds two arrays $A,B$, a prefix mask and phase data. An array can hold a trace $H(x)$ on $x,F(x),G(x)$ together with comparison chains for the incoming, outgoing and zero tests. The two extra evaluations read from the stored output of the first. There is a zero origin $O$, a chain building $H(0)$, a principal label $Z(x)$ with $A=H(x)$, and two chains per mutual edge. One chain extends $B$ by a wire at a time from the outgoing label. The other truncates $A$ a wire at a time on the way to the incoming label. The two full arrays agree at their join exactly because the edge is mutual.

The legal labels have inverse enabled moves. The chain from $O$ makes $Z(0)$ internal. Every other principal label keeps the two original incidence flags, and each legal intermediate has both. Put the first input position of $A$ first. The tests check the mask, phase, required direction, inputs and present gates. They also require zeros in every absent position. Sufficiency uses induction in wire order on each present prefix, including on detached components.

Build an ordered circuit on $X$ with parameter bits $D$. It returns the forward or backward proposal of that graph when legal and enabled in the chosen direction. Otherwise it returns $O$ in that direction. All wiring of this circuit is fixed by $s,n$.

* For each of the six array blocks (three evaluations in each of $A,B$), apply the retrieval circuit to the **current stored bits** of the block with the two names per original gate as addresses from $D$. Pad unused queries with zeros. Selecting the corresponding entry from the four table bits in $D$ now takes a fixed multiplexer per gate.
* Use these candidate values in all present-gate tests and one-wire extensions in either direction. In a legal extension both parents of the next noninput gate are already present. Fixed copying into new input positions, chain comparisons and all other boundary and mask rules cost $O(s)$ total gates. A single conjunction of the tests and final output gates to suppress missing or illegal proposals also cost $O(s)$.

The circuit never needs to compute $H(x)$ from scratch. All gate evaluations just described are on **candidate** arrays, including when entire blocks are absent. This distinction permits six retrievals regardless of the original circuit depth.

This is an ordinary ordered pair on all $X$. No incorrect label acquires a mutual edge by the default $O$. The reverse proposal at $O$ is $O$, and the forward proposal there goes to the first legal chain label, whose reverse move is enabled and returns $O$. All enabled moves on legal labels already have legal inverses. Consequently the change leaves the legal graph intact, with extra isolated labels. This also proves the three source conditions at $O$.

Realize each parameter by a *virtual* constant gate with four equal entries $`D_i`$ and fixed earlier arguments. Supply a fixed zero gate first to serve as an argument. Include fixed copies to arrange outputs last and pad to a power of two with at least three times the input width. The total wire count is

```math
a=O(s+L+T(s)).
```

This ordered pair is an intermediate mathematical object. Its many uses of a parameter have to be implemented below before we can assert any projection bound.

### Paying for retrieval

One may take $`T(s)=O(s\log^2 s)`$. Use [Holmgren and Rothblum, CCC 2024, Lemma 8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol300-ccc2024/LIPIcs.CCC.2024.11/LIPIcs.CCC.2024.11.pdf#page=6) for a log-space uniform sorting network with $`O(s\log s)`$ comparators and $`O(\log s)`$ depth on $O(s)$ items.

Make one data record for each location and one request record for each query. Sort by address with the data before requests at an equal address, carrying the data bit or a query number. Ties can be broken by the number. In sequence, refresh a running bit on data records and copy it to each request. The most recent data record has exactly the required address, even with repeated queries. Sort requests first in query order to deliver all outputs. The data records can be ordered by their location. Each compare and exchange on these $`O(\log s)`$-bit records has a linear number of binary gates in the record width, using a prefix comparison and bitwise switches. The scan costs $O(s)$ gates. The scan need not be shallow.

If the network is given without topological numbering, a log-space printer can compute each comparator's level by enumerating all backwards paths from it. A path description uses $`O(\log s)`$ bits by the depth bound and binary fan-in. Recompute each visited index from the network description as needed. Print in level order and number gates by repeated enumeration. The rest consists of fixed blocks, gate chains and copies with counter-based indices. This gives the ordered uniformity used here. The paper already describes the sorting bound in its introduction. Its main linear-size range for sparse queries is unnecessary for this use.

## 2. A parameterized core

Apply [Sections 1–3 of the earlier transfer](../bit-map-cost/transfer.md#1-a-graph-with-local-legality-tests) to this new $a$-wire ordered pair. This is a **second** use of the legal-state construction. Now even the large sorting and scan circuits are viewed as ordered arrays, so their depth does not affect the depth of the simultaneous local updates. Write $O'$ for the new intermediate origin, $p$ for its nonorigin test bit, and $J$ for the constant-depth local circuit. It has $O(a)$ wires, including the separate failure outputs. The usual guarded realization is especially simple here.

* For each use of a virtual constant gate in $J$, use $`p\land d_i`$ with a parameter $`d_i`$. This computes the guarded gate on arbitrary arguments. All argument names, other gates and tests are fixed. The parameter vector $d$ is external to the stored traces.
* Every wire of $J$ has a fixed value at $O'$ because each such parameter gate outputs zero there. Shift each ordinary wire by its value at $O'$. Each parameter gate is still $`p\land d_i`$, now with $p$ read from the sending trace. Treat the parameter gate as a positive-level gate with $p$ below it. It contributes zero from a zero sending trace for **any** $d$.
* Use the [two-input slot rules](../bit-map-cost/transfer.md#3-two-input-records) before the final change of origin. Each recomputation of a parameter gate takes the parameter as its second argument. The earlier slot proof for a fixed $d=D$ applies verbatim at a level boundary because $p$ is already present if the gate is present, and the same parameter is available on both ends. No other gate needs the parameter as an extra argument.

Call the resulting core proposals $`S_d,P_d`$ on core labels $x$. For $d=D$ their mutual edges give the earlier construction on the $a$-wire graph. In particular every answer there is still represented once, with first bit and direction unchanged. The width is $O(a)$ by the constant number of slots and linear number of tests. Parameters will be physical inputs to local tables, and the core uses zero literal occurrences of $D$ after this substitution.

We need more than correctness when both ends see $D$. Let $u$ be the activity of the special start slot $U$ and $b$ the arrival tag of the principal slot. Use $U$ also for the vector with just this one activity bit set. The rules give, on arbitrary core labels,

```math
u(S_d(x))=0,\qquad b(S_d(x))=u(x).
```

They also give $`P_d(U)=U`$, $b(U)=0$, and $`S_d(U)=C(O')`$, a principal state with tag one and zero trace. The reverse direction is disabled at $O'$, so $`P_d(C(O'))=U`$. These identities are independent of $d$.

**Clean start property.** If $`S_e(x)=y`$, $`P_h(y)=x`$ and $u(x)=1$, even with unrelated $e,h$, then $`S_d(x)=y`$ for every $d$. To see this, each event triple still has the update

```math
(\alpha,\beta,\gamma)\longmapsto(B,\alpha\land\neg\gamma,\beta).
```

Returning after two updates forces both event bits and both triples to vanish. Indeed a first event bit of one would give $`\beta=\neg\beta`$ after two updates, and the other endpoint obeys the same argument. With both bits zero, first $`\alpha`$, then $`\beta`$, then $`\gamma`$ vanish at both ends. Hence there is at most one active slot, all inactive data vanish and the start slot has no data. Any unused alignment positions are zero by the reverse proposal. This forces $x=U$. In particular every recomputation of a parameter gate reads a zero $p$. This proves the property without assuming a consistent program on a putative edge.

## 3. Printing each bit at one place

Add an $L$-bit register $R$ and two padding bits. Both proposals set both pads to zero. Use $R$ as the parameters of the core at the sending end. For each $i$ set

```math
S_{R_i}=\begin{cases}D_i&\text{on pad pair }00,\\[0pt]
0&\text{otherwise},\end{cases}
\qquad
P_{R_i}=R_i\land\neg b.
```

Thus the entire use of $`D_i`$ is the first table entry of a single forward record with fixed distinct names. Every other use of a parameter in the core is a two-input gate on $p$ and the corresponding physical register bit. No predicate on arbitrarily many register positions was added.

Embed a core label $x$ with zero pads and register

```math
\rho(x)=\begin{cases}0^L&u(x)=1,\\[0pt]D&u(x)=0.\end{cases}
```

**Exact relation.** The new mutual edges are precisely the embeddings of the mutual edges of $`S_D,P_D`$. Indeed any mutual edge has zero pads on both sides. Write $x,y$ for the two core parts in that order. The receiving register is $D$, the tag is $b(y)=u(x)$ and $u(y)=0$. The reverse rule now forces the sending register to be $`\rho(x)`$. The core backward move uses $D$. The forward move uses $D$ unless $u(x)=1$, when the clean start property lets us replace the blank program by $D$. Conversely, for any core mutual pair at $D$, the same property lets us use a blank program at the active start. All resulting tag, register and padding equations agree. This proves both directions, including forged tags, disabled launches, empty-slot loops and detached components. Every label outside the embedding is isolated.

The embedded $U$ has blank register, is its own predecessor proposal and moves to the embedded $C(O')$, which returns it. Conjugate by flipping the $U$ activity to put this start at physical zero. This only alters fixed tables, since the only variable entries are on pad names and register outputs. As in the earlier transfer, put the preserved first bit of the ordered pair first at each application. It is never flipped. Chaining the incidence bijections proves the claim on all components.

## 4. Cost, checks and remaining question

The final width is $O(a+L)$, charging even the two padding positions and every register and event bit. All records have two names and four entries with fixed locations. Enumerate the layout with the [earlier uniform printer](../bit-map-cost/transfer.md#4-cost-on-the-printed-input) using the ordered circuit enumeration of Section 1 for its virtual input. All zero shifts of $J$ require only expansion of constant-depth fixed templates with parameter gates set to zero. Recomputing indices in a constant number of nested log-space printers still uses logarithmic work space and polynomial time. This charges generation of all wiring, including both sorting networks per retrieval. Arrange register records in source order. With length supplied, the input tape can even advance once in order, since each printed literal is known by position. The output tape costs $N$ bits if stored. There is no advice computed from $D$.

Thus restricting a separator on these target lengths substitutes constants and distinct inputs, with no identification of two target variables. For a decision tree prune constant probes and relabel literal probes. For a circuit hardwire constants and relabel input nodes. This preserves exact correctness on both promise sides. Inspections of all helpers, names and tables are covered. Neither construction restricts computation on the target vertices themselves.

* [Memory.lean](Memory.lean) proves `Core.exact_edges` and `Core.source_reverse` for abstract core functions, including arbitrary incoming programs and padding. It assumes the two unconditional activity/tag rules and clean start property, proved above for the intended core. Run `lean ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-single-copy/Memory.lean` from `lean/` with Lean 4.19.0. Both declarations report only `propext`.
* Run `python3 -B register.py` here. This separate 13-bit layout uses two payload bits, the start and tag, two event triples, one program bit and two pads. The one program bit is read twice forward and once backward. It changes just offset 128 of 312 printed bits from zero to one. For both values the script checks all 8,192 senders after conjugation against a specified edge list. The known edge and a loop survive, and the program adds one detached red-to-blue edge precisely at one. Omitting the reset breaks source validity. Always resetting loses the detached edge.
* These are structural checks by the author. The batch construction, the two uses of the earlier graph proof and the specific slot hypotheses are handwritten. The example checks the register mechanism, without building the large sorting or nested arrays. No independent verification is claimed.

### Trading length against repetition

On the [three-input family](lower.md#4-consequences-for-the-full-string) let $U$ now count source positions used at most once. Even $`N=o(L\log L)`$ implies $m=o(L)$, so $`U\le192m+o(L)=o(L)`$. Then $N$ must contain at least $2(L-U)$ literal positions. At linear length this costs $`\Omega(L)`$ extra occurrences, with $O(L)$ sufficient in the earlier construction.

More generally if $`U\ge\delta L`$ for any fixed $`0<\delta\le1`$, then $`m\ge(\delta/192-o(1))L`$. This also holds trivially in the large-width case $`m\gt sk`$ of the negative proof. Thus

```math
N\ge(\delta/48-o(1))L\log_2 L.
```

At **one** occurrence the remaining printed-length gap is a single logarithm. A log-space uniformly ordered retrieval circuit with $`T(s)=O(s\log s)`$ would give $`O(L\log L)`$ printed bits here. This is sufficient. No converse from projections to retrieval circuits is proved. Neither bound resolves the complexity of unrestricted separators.

The search record in [the lower bound](lower.md#comparison-and-provenance) applies also here. For the additional ingredient I checked the [CCC 2024 version](https://doi.org/10.4230/LIPIcs.CCC.2024.11), including the introduction and Lemma 8, searched multiselection and Boolean sorting, and checked the local S2AG references and citing entries (22 and four). The title search gave the conference identifier. The linked [ECCC TR23-113](https://eccc.weizmann.ac.il/report/2023/113/) was unavailable on the external check. Priority and the best possible retrieval cost remain open in this comparison.
