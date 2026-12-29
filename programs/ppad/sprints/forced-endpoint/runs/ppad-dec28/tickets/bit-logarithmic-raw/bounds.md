# Upper construction, boundary information and access costs

Use the [signed promise and budgets](result.md#promise-and-accounting). At any occupied box the decision is the right-half indicator XOR the negative-charge indicator. Indeed a nonzero box charge has the sign of its half's total. The two integral totals add to one, so this rule also handles zero total on the opposite side.

## Perimeter pairing

For any $`1\le b\le S`$ divide each box into at most $`\lceil S/b\rceil^2`$ rectangular blocks, cutting at multiples of $b$ from its southwest corner and including final short intervals. At each binary edge of a block perimeter create one terminal on the block side. Order the incoming and outgoing lists counterclockwise from a fixed start. Pair by equal rank up to the shorter length and run an arc from the incoming to the outgoing terminal in each pair. Across an internal block wall put the matching arc from the exit to the entrance.

Before joining the box perimeter, every block terminal thus has one local or missing external incidence and at most one incidence from its pairing. The number left unpaired in each block is the absolute difference of its two port counts. Cancellation identifies this with the absolute signed full-face count in the block. A neutral box is empty, so **every** block in it is balanced. Conversely if the box has nonzero charge, some block has nonzero difference. This replaces the triangle graph inside each box.

Use [subset copies](https://github.com/amcnamara/research-complexity/blob/270cf7a2ce46cf1dcf2308bf9dbb163a1d57979b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-hidden-ports/result.md#giving-every-endpoint-a-named-port) at the **original** box boundaries. Take one copy for each nonempty strictly ordered subset of actual box ports, reversing all internal arcs for even subsets. At a port in the singleton copy naming it, make the external join to its counterpart or to the source, respecting orientation. At any other box port toggle that port in the subset to identify the partner copy. Toggling is involutive, stays nonempty and reverses the missing incidence. Thus every used terminal has exactly one across-wall or across-copy incidence. Every one-incidence answer is exactly an unpaired block terminal in a copy. A portless box needs no copy and has no unpaired block terminal. This accounts for every component.

Vote by the half bit XOR the exit indicator of the first named box port. Flip only if the word names the strictly sorted mixed triple at $X$ and this answer names its minority port as first port there. Verifying the positions and signs of three distinct ports is enough by the cap. There is at most one such word on the whole input. At all unpaired terminals in pure occupied boxes, the initial vote already agrees. Only $X$ can require corrections. Hence

```math
e\le 7\cdot4b\left\lceil S/b\right\rceil^2=O(S^2/b).
```

Use padded fixed-width codes for a box, subset, block and terminal, reserving zero for the source. Invalid codes loop, and missing proposals use self. The source can name the inlet singleton from public geometry and receives no arc. To evaluate proposals, validate the code and named ports and read the specified block's perimeter, at most $`4b`$ labels. This determines the rank mate, absence of a mate and the other incident arc. Its partner applies the same matching rule, including after reversal. Even the complete mutuality and vote test costs $`O(b)`$ probes. Setup needs no labels. A proposed flip still costs $`O(1)`$ labels at a given raw answer. Set $`b=\lceil\log_2 S\rceil`$ for the stated upper bound. The [finite audit](cuts.py) checks incidence and votes on both the source path and detached components.

### Other boundary information

* If $X$ is guaranteed occupied, omit its internal copies and leave its ports with just the external incidence, [as in the earlier graph](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/flow.md#two-ways-to-count-answers). At most one exposed port requires correction, even when the supplied face is elsewhere. A disclosed occupation bit suffices by using the ordinary graph in the empty case. An unconditionally exposed neutral pair would give opposite votes without a valid flip word.
* A guaranteed mixed triple or an exact positive port count in the supplied box gives a unique verifiable sorted list. A single source edge to a blue answer suffices, accepting a flip only for a verified list giving red. This does not require finding the list during setup. With just odd parity the supplied pure family in the proof uses both one and three.
* If no cancellation occurs within boxes, every full face's sign is the charge sign of its box. The ordinary triangle graph needs no flips. Likewise a literal southwest colour promised **equal to the answer** labels that graph correctly, or gives the decision in one read at a supplied face. A fixed literal colour independent of the answer is compatible with the lower bound.
* Reading the supplied box perimeter uses $`4S`$ labels and gives the decision by net charge. Without a supply the entire seam suffices at cost $`O(tS)`$. Alternatively each triangle answer can scan its own box at cost $`O(S)`$ and use the net sign. Polynomial side permits local perimeter scans at polynomial cost. For exponential side in coordinate width, even logarithmic probe access leaves an exponential population bound.

## Two separate global reports

The [earlier exact-count construction](https://github.com/amcnamara/research-complexity/blob/7e8f08f8cc78cff5452dce7d0e92332558a20bee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-correction-count/exact.md) can be made compatible with the new matching law. Preserve the parameters of [the lower bound](result.md#quantitative-construction). Call the number of lower full triangles $F$, and the sum of cancellation counts in lower boxes $f$. A box with $a$ positive and $b$ negative faces contributes $`\min(a,b)`$ cancellations. For $`J=L^2`$ we have the following exact costs.

| Lower case | $F$ | $f$ | $`(F-1)/2`$ |
|---|---|---|---|
| Control, permutation or return | $1$ | $0$ | $0$ |
| Deletion | $3$ | $1$ | $1$ |
| Switched control | $5$ | $1$ | $2$ |
| [Final mixed distribution](thinning.md#legality-and-exact-charges) | $`2J+5`$ | $`J+1`$ | $`J+2`$ |

Use the supplied construction. Let $`D_0`$ be the greatest power of two at most $`S/16`$. In $A$ keep the supplied pair and add $`R=D_0^2`$ further diagonal pairs of the same colours in background $2$. In coordinates relative to the southwest corner of $A$ their southwest vertices are

```math
(4+4(i\bmod D_0),4+4\lfloor i/D_0\rfloor),\qquad 0\le i\lt R .
```

They are disjoint and at most $`S/4`$ in both coordinates, well separated from the supplied diagonal and the seam terminals. Each contributes a single opposite-sign pair and no ports. Erasing sets both labels to $2$. Choose **one** report.

1. For the exact global cancellation count $`R+1`$, erase $f$ extra pairs.
2. For the exact global full-triangle count $`2R+3`$, reserve the first $M$ pairs for the upper slots and erase one precisely when its slot is active. Enlarge that slot support by the two positions. Erase another $`(F-1)/2`$ unreserved pairs. With $g$ active slots the resulting total is
```math
F+2g+2\left(1+R-g-\frac{F-1}{2}\right)=2R+3 .
```

Both reports stay fixed through legal singleton and triple comparisons. On the auxiliary empty top the same formulas give the announced values. In either case set aside the first $M$ indices for convenience. There is room since

```math
R\ge S^2/1024,\qquad S\ge108UL,\qquad
R-M\ge 4p(J+2) .
```

For the last inequality use $`U\ge 64p`$, $`M\le L`$ and $`L\ge 2`$. On a switched control choose the required one or two unreserved pairs outside the $`p+r`$ observed positions. For the inner test give each ordinary column a distinct unreserved pair missed by the raw transcript and erase it exactly if its inverse entry equals $n$. A query here uses one inverse record. The two paths to a common deletion still give identical boards, and a return still changes only its forward entry.

In the final distribution split the unreserved pairs into $`4p`$ disjoint consecutive blocks of length $`\lfloor(R-M)/(4p)\rfloor`$, ignoring the remainder. Choose one independent uniform block and erase the prescribed number from its beginning. This number is fixed for the chosen report. The law stays common to all sites. The switch supports, enlarged upper slots and entire erasure blocks are disjoint across the three kinds. Each of the $p$ original probes therefore forbids at most a $`1/(4p)`$ fraction of the joint choices. The [quarter bound](thinning.md#conditional-survival) holds unchanged.

An algorithm without the supply can ignore the supplied data on these same boards. Thus both separate lower bounds apply also without a supplied face. The argument does not keep both global reports fixed at once or disclose the counts per box.

## Short label circuits

For $`p=O(\log S)`$ and $`r=O(1)`$ the lower bound persists for grids with label circuits of polynomial size in $`a=\lceil\log_2(4S+1)\rceil`$, **when only labels are accessible**. Merely describing one dense table by an exponential circuit would not show this. We address the controls and the final distribution separately. Use a common padded circuit format at each size for all modes. Public counts in the two variants are fixed as above.

### Transferring exact validity to dense controls

Fix any legal control, switched control or inner layout with any legal upper completion. Hold its geometry, edge multiplicities, any report and the upper data fixed. Use independent Boolean override variables of two kinds.

* For each internal cell wall in $X$ one variable selects either the prescribed dense active subsets for **both** directions or the first required number of slots in each bank.
* For each cell one variable selects either its dense matching in **rank coordinates** or the default matching in rank order. List active inputs and outputs in fixed order. Store the injection of output ranks into input ranks. On a switched control exclude the two new seam outputs from pairing. In the inner comparison include the new seam exit, excluding just the possible unmatched return input. A site control leaves one input unmatched. The input and output counts for these injections do not change when wall subsets change.

All settings are legal. The all-ones mask gives the fixed dense input. One label reads at most five variables, four incident walls and its own cell. The other boxes and the seam modifications are fixed. Every setting with at most $`5(p+r)`$ overrides has a short circuit using a list of those exceptions. Queries to any cell can look up its table and incident wall choices and decode the ranks.

Extend bounded computations on impossible transcripts as before. Source validity on the dense input follows by preserving its at most $`5p`$ observed variables on a sparse mask. For each actual raw answer on the dense input fix to one all variables used in its setup and raw test, at most $`5p`$. On the remaining variables the raw answer, vote and word domain are fixed.

A failure of **existence** of a required word has no single verifier transcript to replay. Instead, consider the number of accepted words, an integer sum over the finite domain. Each acceptance indicator is computed by a decision tree of depth at most $`5r`$ in the remaining variables. It is a multilinear polynomial of degree at most $`5r`$ on Boolean masks, by summing products of literals along accepting paths and reducing powers. The number of accepted words therefore has that same degree bound regardless of how many words there are. Subtract the required value, zero or one. The difference vanishes on all remaining masks of weight at most $`5r`$ by correctness and uniqueness on the short circuits. It vanishes identically. In increasing order of size, evaluation on a subset gives its monomial coefficient once the coefficients of proper subsets have vanished. Above the degree bound there are no coefficients.

This proves the required statement on the dense input for each answer, with no assumption that a fixed word works on many sparse masks. Apply it separately to every promised comparison. The argument on empty top now uses singleton and triple completions on the **same** dense lower table. It never invokes a correctness promise on empty with the detached supply.

### Transferring the population bound in the other direction

The upper bound on the population is an inequality. The preceding interpolation is insufficient here. Use instead the [common marginal law](thinning.md#a-common-final-law). It has independent parameters per internal wall (the two uniform subsets) and per cell (a uniform size-$`(D-1)`$ partial matching in rank coordinates). The parameter law depends only on the type, namely wall or cell with a specified degree and pin status. Keep switch, upper and report choices as before. The number of erasures in the final family is fixed regardless of parameter values.

Hash the tagged addresses of these parameters, encoded by distinct strings of length $`O(a)`$, using a uniform binary matrix with $h$ rows where $h$ is least with $`2^h\ge (5p)^2`$. For each type and bucket choose a fresh independent parameter from its exact law. Use it at every address of that type mapping to that bucket. This always makes a legal final board since the wall choices are shared and the ranks have fixed ranges.

For each fixed answer name and each complete raw decision-tree transcript giving blue on a dense final input, at most $`5p`$ parameter addresses suffice to determine that transcript. Here a label's cell and walls are known from the query coordinates. For any two distinct addresses each matrix row separates them with probability one half, by toggling a coefficient at a differing position. Thus the probability of separation of the entire fixed set is at least

```math
1-\binom{5p}{2}2^{-h}\ge \frac12 .
```

Conditional on that separation the joint law on those addresses is unchanged. The event of taking the specified adaptive transcript uses only the parameters on this fixed list and the unchanged auxiliary choices. Its probability under the short distribution is therefore at least half its probability under the dense law. Distinct transcripts for one name are disjoint. Use all possible codes, treating invalid codes under the actual setup as inactive. The union of possible domains at fixed size is finite. Summing first over transcripts, then over names, gives at least half the dense expected blue population. There is no need to make the hash injective for all answers at once.

On dense final inputs only the bounded raw computation and replay were needed to lower-bound this expectation. On every short final input the counted names are genuine answers requiring correction. Consequently even under the short circuit restriction

```math
(L-2)^2\le 4e .
```

### What is charged

The coordinate width is $a$, the number of slots per cell is $`O(a)`$ and the inner table size is constant for fixed $r$. Both formats use polynomially many explicit gates. For clarity, an allowance of $`O(a^6)`$ binary gates and $`O(a^6\log(a+1))`$ bits including wire names is sufficient under the stated budgets.

* For sparse overrides store $`O(p+r)`$ exception entries and the explicit site, path turns, inner tables, slots and coordinates of deleted pairs. Control multiplicities and the one appended walk use a constant number of axis-aligned segment tests. For queried ranks one may sum all preceding presence indicators and select by comparisons.
* For hashed instances the matrix has $`O(a\log(a+1))`$ entries. There are $`O(a^2)`$ buckets per type, each storing $`O(a)`$ positions of at most $`O(a)`$ bits apiece. A constant number of full table multiplexers and polynomially many rank comparisons suffice. For example, even $`O(a)`$ separate scans of all bucket fields and $`O(a^2)`$ sums of $`O(a)`$ binary indicators with $`O(a)`$-bit counters fit this allowance. A fixed tile template takes constant size. Coordinate arithmetic, including division by a prescribed $`O(a)`$-bit number by long division, uses $`O(a^2)`$ gates per operation. Extra pair indices use stride four and a power-of-two row width. In the final family the erased interval is hardwired.
* Charge constant data, input and output gates and padding. These are actual finite Boolean circuit descriptions for witness boards. No procedure is given their variable fields for free.

Reading the whole gate list can reveal the chosen mode and final switch directly. In particular an observation of the mode need not survive thinning or the sparse-mask simulation. The proof supplies no analogous bound when a procedure may inspect those bits, and makes no unrestricted separation claim.
