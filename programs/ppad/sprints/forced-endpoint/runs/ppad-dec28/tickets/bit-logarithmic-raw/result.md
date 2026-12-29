# Logarithmic access still forces superlinear correction population

TOPOLOGY · [Alternative obligation](../../../../../../OBLIGATIONS.md) · Candidate

**No graph with only $`O(S)`$ corrected answers suffices.** Let $p$ bound common setup plus a complete raw answer or source check, and $r$ bound the additional verification of a proposed flip. With $`p=O(\log S)`$ and $`r=O(1)`$ in vertex-label probes, the worst-case number $e$ of distinct answers requiring correction satisfies

```math
e=\Omega\!\left(\frac{S^2}{(\log S)^2}\right).
```

The bound holds for arbitrary graph redesign, even allowing a different unique word at each answer. A [construction](bounds.md#perimeter-pairing) with a single shared word achieves $`O(S^2/\log S)`$ at this probe scale. The remaining gap is logarithmic.

The lower bound holds with a separate pure supplied face and without a supply. The named box can contain the exterior inlet. Every full triangle can have southwest colour zero independently of the decision. The same order holds even if one discloses [either global count separately](bounds.md#two-separate-global-reports) and even for [short label circuits](bounds.md#short-label-circuits) with access through labels. Guaranteed occupation instead gives at most one correction.

[Physical router](routing.md) · [Coupling](thinning.md) · [Variants](bounds.md) · [Evidence and scope](evidence.md)

## Promise and accounting

Keep the [named candidate model](https://github.com/amcnamara/research-complexity/blob/7e8f08f8cc78cff5452dce7d0e92332558a20bee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-correction-count/result.md#exact-claim).

* Divide a $`2tS\times tS`$ grid of unit squares into aligned boxes of side $S$, a multiple of $`36`$, with $`t\ge 2`$. Use southwest to northeast diagonals. Label exterior vertices $2$ except at $`(tS-1,0),(tS,0)`$ with labels $`0,1`$. Full triangles have all three colours. Count them positively for cyclic $`012`$ counterclockwise and negatively for cyclic $`102`$.
* Count at most three ports per box, including the exterior. Read entrances $`01`$ and exits $`10`$ counterclockwise. Interior edges cancel, so the signed full-triangle count in a box equals entrances minus exits. A box with any full triangle must have nonzero charge. Nonzero charges agree in sign within each half. Only one **named** box $X$ may have a mixed triple. It can instead be neutral with one entrance, one exit and no full triangles.
* The right and left signed totals are $z$ and $`1-z`$. The bit is $`[z\gt 0]`$, called red for one and blue for zero. In the supplied version give a full triangle and its box's port parity. No lists of ports or participation flags are given.
* Allow any finite [source-valid mutual proposal graph](../../../../../../CONTROL.md). The source names itself as predecessor and has a distinct mutual successor. A loop contributes both incidences. Every other vertex of exactly one incidence is an answer, including in detached components. At **each** answer $v$ require an initial bit $`a(v)`$ and at most one successful flip word, with

```math
a(v)\mathbin{\oplus}[\exists w\ C(v,w)]=[z\gt0].
```

Bound by $e$ the number of physical answer vertices where such a word succeeds on any board with an actual mixed triple. Correctness and uniqueness also hold on boards where the triple is absent.

Procedures are deterministic, adaptive, exact and unrestricted in finite widths, computation on observations and advice fixed by size. Charge all input dependence apart from public fields. If setup costs $u$ and the subsequent source or raw check costs $q$, put $`p=\max(1,u+q)`$. Include retained information, width choices, the actual proposal evaluations for mutual incidences and the initial vote. Four complete proposal pairs and the vote suffice for an answer check. Multiply per-output-bit proposal costs by the full width of both maps. At a specified answer a proposed correction can also use that transcript, with at most $`r\ge 1`$ extra reads, rounding up if necessary. No charge for finding an answer is used. These are worst-case bounds across the entire promise.

## Quantitative construction

Use $t=2$. Set

```math
\begin{aligned}
d&=64p,&m&=4d,&U&=8m+16,\\[0pt]
L&=\lfloor S/(108U)\rfloor,& n&=4r+3,& M&=\lfloor (L-2)/3\rfloor .
\end{aligned}
```

Suppose $`M\ge 4(p+r+1)`$ and $`L\ge 1+(p+1)(n+2)`$. We prove

```math
(L-2)^2\le 2e . \qquad (1)
```

In particular for fixed $r$ and $`p=o(\sqrt S)`$ this gives $`e=\Omega(S^2/p^2)`$ and rules out a linear budget. The [earlier estimate](https://github.com/amcnamara/research-complexity/blob/7e8f08f8cc78cff5452dce7d0e92332558a20bee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-correction-count/result.md#exact-claim) lost an exponential factor in $p$. In the old straight-path controls, probing for the turn and the last occupied height by binary search could identify a site in $`O(\log S)`$ probes. The new controls hide the extra path among many active lanes. The proof will hold even for a transcript selected with knowledge of the entire control.

### Interior lanes

Write $`X,Y`$ for the bottom seam boxes from west to east, $`A,B`$ for their upper neighbors. All other boxes are blank. Place $L$ by $L$ [router cells](routing.md) in each lower box, anchored at the seam and bottom. Pad unused space by $2$. Cell coordinates start from zero, increasing east and north. The inlet cell in $X$ is $`(L-1,0)`$. Its extra input is called the pin. Use the matching special corner in $Y$. The restricted perimeters are those of the **boxes**.

On every internal adjacency in $X$ reserve $`2d`$ slots per direction, first bank east or north and second bank west or south. A lane is one slot with this fixed direction, used simultaneously at both ends. In a control activate $d$ lanes in each direction plus one extra lane on each directed step of a simple path from the pin cell to a site

```math
i=(x,y),\qquad 1\le x,y\le L-2 .
```

For example, go north to row $y$ then west to column $x$. The extra unit specifies **counts**. It has no marked lane. Match incoming to outgoing terminals in each cell in any way saturating all outputs. At the pin cell include the extra input. At the site there is one unmatched input. Everywhere else all active terminals are matched. Thus exactly one lower full face exists, positive in $X$. All choices of active sets and matchings satisfying these rules are controls. The graph being tested need not use the routing or retain any control component.

### Changing the decision away from a transcript

Use $M$ switches below. Switch $k$, for $`0\le k\lt M`$, inserts two eastward seam crossings in slot zero of rows $`2+3k,3+3k`$. Make each a new unmatched output in the seam cell of $X$ and a new unmatched input in $Y$. Leave every internal matching alone. There were no seam records present here. The switch changes only the four incident cells. The closed supports for different switches are disjoint, and the first row avoids the inlet. On a switched control the charges are $`-1,+2`$ with a mixed triple only in $X$. The decision changes from blue to red.

Without the supply leave $`A,B`$ blank. With a supply use [the detached diagonal and the upper slots](https://github.com/amcnamara/research-complexity/blob/7e8f08f8cc78cff5452dce7d0e92332558a20bee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-correction-count/geometry.md#with-and-without-a-supply). In background $2$ put labels $`0,1`$ at $`(2S-S/2,S+S/2)`$ and the next vertex northeast, supplying the lower of the two opposite-sign faces there. For each slot $k$ use a pair of side-$`108`$ terminal tiles meeting across the upper seam in tile row $`2+3k`$ relative to the top boxes' lower edge. There is room since $`108L\le S`$. Activate one or three slots, directed east for red and west for blue. The positive upper charge is then in the right or left half respectively. Upper boxes are pure, the supply is in $A$ with odd port parity, and each upper slot has disjoint support away from the diagonal. Adding the matching upper slots preserves the lower decision. The zero-slot version retaining the diagonal is auxiliary and violates coverage.

On each lower layout considered here use the **empty top** first. The following facts are the [empty-top argument](https://github.com/amcnamara/research-complexity/blob/7e8f08f8cc78cff5452dce7d0e92332558a20bee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-correction-count/result.md#auxiliary-inputs-with-a-supply) with these parameters.

1. Extend bounded procedures arbitrarily on impossible transcripts, normalizing malformed proposals to self. A failed setup or source check would persist on a legal singleton in an untouched slot. The finite graph on empty therefore has a valid source, hence an answer by following its unique outgoing path. No extra endpoint is needed on the source component for the argument.
2. At each raw answer on empty there is exactly one accepting flip if the initial bit differs from the lower decision, none otherwise. A spurious acceptance or two acceptances would replay together with the raw check on a fresh legal singleton. Conversely, if a required acceptance is missing on empty, take a successful word on each singleton avoiding the raw transcript. Each test must read its own slot or succeed on empty. Among $`b\ge M-p\gt 2r+2`$ available slots, two tests miss one another since $`\binom b2\gt br`$. Their words differ, since a common word would have to replay two distinct transcripts on the doubleton. Add a third slot missed by both and both accept at the same answer on a legal triple. This is impossible. The doubleton needs no promise.
3. Every control answer initially votes **blue**. If it voted red, the preceding fact would supply a flip. The raw check with setup and this word uses at most $`p+r`$ labels, leaving a lower switch and an upper red singleton untouched. On that switched board the answer would still give blue after correction.

With no supply, the first two facts are immediate on legal inputs and the third uses just the switch.

## The compulsory record

Fix any site, any control at that site and any raw answer on empty. Log setup and the raw test. For each label expand its fixed potential record reads in $X$, including the absent candidates. This is a proof device. The algorithm receives only the physical label. There are at most $`4p`$ logged records.

**The log contains the unique unmatched input record.** Suppose it does not. Among $`p+1`$ strips of $`n+1`$ rows starting at $`j=1+c(n+2)`$ for $`0\le c\le p`$, take one avoiding the transcript in both lower boxes. The strips are closed and separated by guard rows. Our size conditions also give room for $`2n-1`$ columns in $Y$.

Extend the unmatched input along a new walk. Go vertically in column $x$ of $X$ to row $j$, then east across the seam. A zero-length vertical part is allowed. On each internal step choose a currently inactive lane avoiding the log **at both ends**. At least $`d-1\gt 4p`$ were inactive in the needed direction. This simple walk can meet earlier routes. Pair the old unmatched input with the first new output, and thereafter pair only the new inputs and outputs to one another, ending with the new seam exit in slot zero. No other old record changes. The only change to an existing active record is at the assumed missed input. In particular one need not find a blank column or assume that the setup missed the site's entire neighborhood.

### The inner test

Place [the permutation test](https://github.com/amcnamara/research-complexity/blob/7e8f08f8cc78cff5452dce7d0e92332558a20bee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-correction-count/geometry.md#testing-a-return-in-the-band) in the free strip using one router cell per previous tile. Use slot zero for each step. The inner table is a permutation $F$ of $`0,\ldots,n-1`$ with inverse $`P(k)`$ for each ordinary symbol $`1\le k\lt n`$. Delete a symbol by changing $`F(P(k))`$ to zero and $`P(k)`$ to $n$. Alternatively, return from an original permutation by changing its sole zero to $n$ and no inverse.

For completeness, on the bottom row put $`a_0`$ at column zero receiving from $X$, and $`a_i,b_i`$ at $`2i-1,2i`$ with a permanent step $`b_i`$ to $`a_i`$ for $`1\le i\lt n`$. A zero stops at $`a_i`$. Otherwise go up $`i+1`$ rows from $`a_i`$, across to column $`2F(i)`$ and down to $`b_{F(i)}`$. For value $n$ instead go west across the seam and stop at a new unmatched input in $X$, strictly above the exit. Use through matches for transits, two matches at crossings and unmatched records at ends. This adds no other changes in $X$.

Each label requires at most two table reads. In $Y$ the vertical leg uses the column's $F$ or $P$ record and the horizontal leg uses the row's $F$ record. These determine the whole cell, even at crossings. In $X$ only the potential return input varies, read from that row's $F$ record. All changed data in the strip are invisible to the frozen raw transcript.

| Lower case | Ports of $X$ in, out | Ports of $Y$ in, out | Full signs in $X$ | Full signs in $Y$ | Bit |
|---|---|---|---|---|---|
| Control | $`1,0`$ | $`0,0`$ | $+$ | none | Blue |
| Switched control | $`1,2`$ | $`2,0`$ | $`+,-,-`$ | $`+,+`$ | Red |
| Permutation | $`1,1`$ | $`1,0`$ | none | $+$ | Red |
| Deletion | $`1,1`$ | $`1,0`$ | none | $`+,+,-`$ | Red |
| Return | $`2,1`$ | $`1,1`$ | $+$ | none | Blue |

Every neutral box is actually empty by the matching construction. This is stronger than the vanishing of its signed sum.

### Exchange

On empty, the preserved answer votes blue for every inner table. It needs a unique flip on each permutation and deletion, and none on a return. Apply [the deletion exchange](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/exchange.md#exchange-among-several-controls) to the resulting deterministic word tests with at most $`2r`$ table reads.

On a permutation the accepted word reads the forward zero position, since otherwise it replays on a return. Swap zero and $k$. Deleting $k$ before or after this swap gives identical tables. If neither acceptance touches its own $k$ position or the inverse entry for $k$, both survive the deletion. The words differ because their deterministic transcripts on the common deletion read different singletons among the two exchanged forward positions. This contradicts uniqueness. At most $`2r`$ ordinary symbols are touched per permutation. The swap is bijective for fixed $k$, so counting required hits from both sides gives $`(n-1)n!\le 4r n!`$, contrary to $`n=4r+3`$. This proves the compulsory record claim.

## Counting actual answers

Now randomize the controls separately for each site. The [common distribution argument](thinning.md) turns each of these experiments into the **same** distribution of red mixed layouts. Conditional on the entire original control, the chosen answer retains its setup and raw transcript including the expanded records with probability at least one half. Those retained records identify its unique site even if the output graph has replaced every original component. Summing over the $`(L-2)^2`$ sites gives at least $`(L-2)^2/2`$ distinct raw blue answers in expectation on this common distribution. Every such answer requires correction. This proves (1).
