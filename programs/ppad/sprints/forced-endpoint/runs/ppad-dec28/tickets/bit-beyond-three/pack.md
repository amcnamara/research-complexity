# A joint implementation at three gates per data bit

Use the one-based explicit locality-two [print and layout](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/lists.md#common-data-pins). Set

```math
\ell=\lceil\log_2(m+1)\rceil,\quad N=2m(6+2\ell),\quad
r=\ell-2\lceil\log_2\ell\rceil,\quad D=2^r .
```

Reserve coordinates one through 80 and eleven aligned blocks of size $D$, starting at $`D,2D,\ldots,11D`$. This fits at every sufficiently large width. Each remaining coordinate is a data row with two name fields on each map. Write

```math
B=4(m-80-11D),\qquad M=Br=N-o(N).
```

The data are the low $r$ digits of all $B$ names. All other pins, including all records at reserved coordinates, are controls. Keep the original name order and arity and truth-table padding. Use any binary truth table at each physical gate, free signs, constants and reuse, and unrestricted nonuniform redesign.

## How many controls the circuit covers

For either the unique or the [common-colour promise](../../../../../../CONTROL.md), restrict attention to prints satisfying these additional conditions.

1. Both names in each data record point into the eleven blocks. The arity is two. The truth tables and the choice of blocks may vary from row to row. All rows can be active.
2. Within each block, regard the pair of **printed records** at offset $u$ as a function of $`u\in\{0,1\}^r`$. Let $J$ be the union over blocks of the essential digit positions of these functions. Require $`|J|\le k`$. The circuit must determine $J$ from the print.
3. The mutual path starting at zero has at most $T$ edges. The promise can allow arbitrary other components.

Take for instance

```math
k=\left\lfloor\frac{\log_2 r}{10\log_2\log_2 r}\right\rfloor,\qquad
T=\lfloor\sqrt r\rfloor .
```

Both bounds grow. For all large widths one Boolean circuit giving the correct answer on **all** these prints has size at most $`3(M-1)+o(N)`$. The little-oh term is uniform over the legal controls, data assignments and later choices of deletions. No accuracy is required on mixed or invalid inputs. The construction makes no test of those promises.

In particular a single circuit handles the following settings simultaneously on this layout, without a family label or an address oracle.

* [All joint signed triples](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/triples.md), [the predecessor lists of length at most five](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/lists.md) and projections. Each allocated block records the first failure of the tests on one field. Its records depend only on their requested digits. At most five positions are used in all, with at most six edges.
* [The successor pair and three-bit settings](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/sections.md). Offset dependence enters through the early and late masks, with at most three positions. Feedback blocks have constant records across offsets.
* [The switched conjunction settings](https://github.com/amcnamara/research-complexity/blob/7fe83ce03f6b447a8bce4c8ccb583846b592e4ac/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gate-attribution/switched.md). Each programmed block has a fixed row rule determined by the indicated low digits and the choice of test. Again at most three positions are used.

For the last two constructions use the common enlarged reserve. Extra data rows of a smaller reserve can be fixed to their unused zero-valued settings. The only free data then are the same $M$ digits. No active row or offset rule uses those removed rows. All of the lower-bound settings on this common layout remain available. This says nothing about arbitrary alternative layouts or about the entire promised input set.

## A sparse binary encoding

Fix a simple undirected graph with $r$ edges labelled by digit positions, with $v$ vertices, no cycle of length at most $k$, and $`kv=o(r)`$. One such graph works for all the fields and all control settings. For completeness take

```math
v=\lceil r/(\log_2 r)^2\rceil,\qquad p=2r/\binom v2 .
```

For large $r$, choose each edge independently with probability $p$. The expected number of edges is $`2r`$. The expected number of cycles of length at most $k$ is at most

```math
\sum_{j=3}^k (vp)^j
\ \le\ k\big(8(\log_2 r)^2\big)^k=o(r).
```

Here $`vp=4r/(v-1)`$ and the base-two logarithm of the right-hand bound is $`(1/5+o(1))\log_2 r`$. Some graph therefore has more than $r$ edges in excess of the short-cycle count. Delete one edge per remaining short cycle and trim to $r$ edges. Choose and wire this graph once per width. Execution is deterministic.

Write $`a_j=[j\in J]`$. For each digit $`x_{fj}`$ in field $f$ form the gate $`x_{fj}\land a_j`$, then XOR it into the sums at the two ends of edge $j$ in that field. Start the sums with a common bit $`x_*`$ chosen from one distinguished data position. Omit that position from the gated inputs, supplying its raw value separately. Each other position incurs **one AND and two binary XORs**. An XOR chain for a vertex with no inputs simply gives $`x_*`$. Reuse each accumulated result as often as desired.

Cancel the initial bit at each vertex for $`O(Bv)`$ more gates. For each field this gives the incidence parities of the retained digits on $J$, with the omitted digit treated as zero. Those edges form a forest. Each edge bit is the XOR of the parities on one side of that edge after cutting it in its tree. All other incident edges cancel in pairs. Equivalently a nonempty set of changed edges in a forest has a vertex of odd degree. Recover the omitted digit directly if it is selected. This permits retrieving all the indicated bits even when several occur in one and the same name. The XORs across many incidences are charged in full.

## Pay for the whole readout

The following gate counts implement the circuit on the printed pins. Choices based on a control word are implemented as Boolean computations.

* **Detect the mask.** For each digit compare the paired records at offset pairs differing only in that digit, taking OR over pairs and blocks. This costs $`O(rD\ell)=O(m)`$. It gives exactly $J$. Flipping inessential digits one at a time proves equality of both records whenever the selected digits agree.
* **Select the parity formulas.** In increasing order list the selected digit positions, padding to $k$ slots. For each slot output the subset of vertices specifying its decoding XOR and a validity indicator. These are functions of the $r$ mask bits. Even tabulating all $D$ masks costs $`O(D(r+kv+k\ell))=o(N)`$ gates, including positions and all mask tests. Use arbitrary values for oversized masks. These controls are shared between all fields. Applying the subset masks and XORs costs $`O(Bkv)=o(N)`$ in total, including the initial-bit cancellations and any correction at the distinguished position. Pad absent slots with zeros.
* **Represent the state.** Keep the first 80 coordinates, all individual data rows, and $`2^k`$ classes per aligned block, indexed by the selected digits of the offset. Use only indices with zero padding. Starting at zero this representation is exact. Either map writes the same bit on every coordinate in a class because both printed rules agree. Compare represented vertices for equality by testing all the represented bits with valid indices. Computing one representative rule per class is enough. Choose offset zero outside the selected digits, taking the remaining digits from the class index. Compute these offsets by the mask table or by position comparisons. Fetch both representative records with binary multiplexer trees for $`O(2^k D\ell+\mathrm{poly}(\ell)2^k)=o(N)`$ gates.
* **Compute a map value.** At each data row, the $`\ell-r`$ high name bits identify the blocks and the recovered digits give the class indices. Each of the two reads uses $`O(\ell-r+2^k)`$ gates, including high-bit comparisons and a multiplexer. Apply the printed truth table at constant cost. For each rule in the first 80 positions or at a representative, its arbitrary printed names can be read against the whole represented state in $`O(m+\mathrm{poly}(\ell))`$ gates per name. In detail use a length-$m$ multiplexer with zeros in all reserved positions and handle block addresses separately. Use high bits to test membership in each block and take the selected digits of the input name by the shared position controls. Handle coordinates 1 through 80 by direct comparisons. This avoids materializing the expansion. A binary multiplexer on $m$ bits costs $`O(m)`$ gates even for a variable address. Pad to the next power of two and charge a constant number of binary gates per internal node, using the one-based address convention.
* **Obtain the answer.** Unroll $`T+1`$ candidate steps starting at zero. At $w$ compute $`u=S(w)`$ and compare $`P(u)`$ with $w$. Retain $w$ on a failed comparison and advance otherwise. A valid source path cannot repeat since every vertex has at most one predecessor and zero has none. Its first failed step therefore identifies its nonzero terminal endpoint. The first bit there is required under either promise. The total step budget, including state selection and comparison, is

```math
O\big((T+1)\big[m(\ell-r+2^k)+2^k\mathrm{poly}(\ell)\big]\big)=o(N)
```

because $`2^k=r^{o(1)}`$, $`\ell-r=O(\log\ell)`$ and $`r\sim\ell`$. Together these costs leave only the stated three binary gates per nondistinguished data digit in the leading term. There are no unpriced data-dependent probes. In particular the step calculation is only for the restricted short-path family.

## A sequence with one survivor

Set any nondistinguished data bit to zero. Delete its masking gate and bypass its two XORs with their other arguments. Both of these arguments are available, even when an XOR is first or last at its vertex. No other gate has the raw bit as input. This is the single AND with two successors case of [the deletion rule](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/local.md#direct-reductions). It costs no reconstruction gates.

Do this in **any** order down to $`x_*`$. The remainder still has precisely the same construction on the remaining incidences, and each step erases exactly three physical gates if we keep the other gates. At every stage the circuit is correct for the original printed settings with the removed digits set to zero, including all tests omitting them. Correctness uses the same choice of control word as before. The mask and all its decoding functions stay intact, with erased contributions equal to zero. More generally the composed circuit agrees with the original circuit on the entire restricted cube. No new promise need be inferred after substitution.

The common initial bit is convenient for the last few deletions. It does not explain the linear part of the cost. Without it one may retain at most one incident edge per nonisolated vertex per field, at most $`Bv=o(N)`$ positions in all. Delete any of the other digits first. Each still has two nontrivial XOR contributions to remove since another incident edge remains at both ends, with an ordinary unseeded XOR sum at each vertex. One can place reserved terms first in the chains. This already gives a run of $`M-o(N)`$ three-gate deletions without using an initial bit.

**Minimum versus an exhibited circuit.** The exact-three sequence describes a particular simplification. Further cancellations, trimming and re-minimization can reduce the size. Let $R$ be any remaining set including the distinguished bit. Retain just the original projections and signed triples on $R$, or also require any of the above obligations restricted by the same zero assignments. Write $`L_R`$ for the optimal size under either choice. Under the [previous candidate lower bound](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-cuts/projection.md), using the same proof on $`|R|`$ digits,

```math
3|R|-13\le L_R\le 3(|R|-1)+h_m,\qquad h_m=o(N).
```

The previous counting proof needs only the projections and all ordered signed triples on the surviving inputs. Its first term is three times their number and the same constant loss applies. The upper bound and the explicit sequence are unconditional and use one overhead $`h_m`$ for all $R$. Thus even allowing arbitrary redesign at every step, one cannot force a **net** linear surplus over three per digit on these settings. This includes an amortization mixing these deletions with a more expensive terminal estimate. It does not identify exact differences of consecutive minima.

Any argument for $`G\ge(3+\delta)N`$ with fixed positive $`\delta`$ on the full promise needs an additional obligation that the shared implementation does not meet, or information about the original circuit that cannot be inferred from these settings alone.

## Checks and dependencies

[Incidence.lean](Incidence.lean) proves recovery over the two-element field given the stated cut parity, bypass under erasure, three charges and telescoping. The forest argument supplying each cut and the full circuit and asymptotic counts are by hand. The graph matrix is the standard [cycle-code incidence matrix](https://who.paris.inria.fr/Jean-Pierre.Tillich/publications_COCQ/surface.pdf#page=3). The calculation here includes the cost of obtaining the relevant columns and using their parities.

[incidence.py](incidence.py) checks 112,128 small patterns, 1,000 samples with 27 edges on 18 vertices, and 1,984 deletions through the final survivor on lists of mask and XOR cells. It recovers the same paired records at the original and reconstructed offsets on 2,688 signed triple settings, 41 list settings, 960 earlier settings and 480 switched settings with sampled data. These use the available scaled layouts of the respective source programs, with the last group concentrated on one switch position. They test the representation of the printed queries. The argument for one joint layout, simultaneous evaluation, and arbitrary large widths is separate.
