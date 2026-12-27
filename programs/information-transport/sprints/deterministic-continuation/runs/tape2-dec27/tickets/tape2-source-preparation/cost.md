# Charging the schedule from blank

**SOURCE · sufficient condition for joint replay to fail.** Use the [field source, constants and machine](https://github.com/amcnamara/research-complexity/blob/e9e397f574b6a8619ce056768e677591fc1ca4a2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-coupled/readers.md#quantifiers-and-costs) at the pinned coupled result. This reduction charges the **whole** history. It needs local instructions for sites. They can be regenerated at each copy of the group. It also reduces the graph test from about $`Q^2`$ edges to about $Q$ vertices times a polynomial in $n$. Graph selection is a separate hypothesis.

## Parameters and observations

Take fixed rational $`0\lt\mu\lt1/8`$, large even $n$, binary logs and

```math
\begin{aligned}
N&=2^n,\qquad B=N/2,\qquad F=0^B,\qquad S=\lfloor N^\mu\rfloor,\qquad Z=S\lceil\log_2 S\rceil,\\[0pt]
q&=\lfloor(\log_2 Z)/2\rfloor-8,\qquad Q=2^q,\qquad D=Q^2,\qquad 2^{16}D\le Z\lt2^{18}D .
\end{aligned}
```

The reference suffix is the [same function of the original fair seed](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#source-and-sizes). Each chunk of $Q$ positions takes the seed bits indexed by the graph of the address polynomial over the field of size $Q$. Its degree is at most $`d=\lceil4/\mu\rceil`$. The YES circuit has at most $`S/4096+o(S)`$ gates with free inputs, free fan-out, free output choice, binary AND and OR, unary NOT and free or unit-cost constants. There are at most $`2^{8Z}`$ YES words in total. We keep the distribution unchanged. The exclusion below works for every reference.

Compare two actual executions of the same reader on $`Fy,Fz`$. Partition the work line identically for the two executions into intervals of at most $`w_iD`$ cells, separately per reader. Partitions may depend on both inputs. Retain only

1. the tile of the work cell **departed** on each suffix advance, including work stays, and
2. at each tile boundary, the ordered list of marker-phase rightward crossing states filtered to two dedicated states.

All bounds through these observations count **steps** since blank, including every preparation, hold and input advance. The records can continue through any later stop or halt. Only the prescribed reports use the two states. No reader sees the records, stopping rule, length or width. We use the [sprint model](../../../../SPRINT.md) with one final verdict, even on words outside the source.

## What would suffice

Let $A$ be a fixed power of two at least $64d$. Put

```math
\begin{aligned}
m&=\lfloor\log_2 q\rfloor,\quad
g=2^{\lfloor(\log_2 m)/8\rfloor},\quad s=g^2,\quad H=Qs,\quad U=D/A,\quad K=U/H,\\[0pt]
b&=\min\{j\ge0:m\,2^{2j}\ge q^2\},\quad p=64\cdot 2^b,\quad
a=\lfloor Q/q^{12}\rfloor,\quad V=\lfloor 66Z/(a+1)\rfloor .
\end{aligned}
```

Here $b$ is integral. Eventually $`p\le q`$, $K$ is an integral power of two much larger than $p$, and $`V=O(Qq^{12})`$. Parameters are obtained by integer operations. For fixed rational $`\mu`$ take the floor by exact powering and integer root.

Use a fixed number $`r\ge2`$ of layouts. In a group take $K$ traversals, each of $M$ consecutive rows of $H$ input bits. Here $M$ is a power of two in $`[Q^3,Q^9]`$. A group has length $T=MU$. In each layout, a traversal sends its $M$ rows injectively to at most $2M$ possible sites **in that layout**, taking a bounded number of forward passes over the sites from left to right. Each site's mask says on which passes to take a row. A row belongs to one site per layout. The same masks are used in every group. Assume the following.

* The dimensions are evaluable in polynomial time in $n$. A fixed one-work-tape procedure given the parameters, layout and site index, with blank scratch, produces that site's full mask at its starting position in at most $`C Q^{3-\epsilon}`$ steps, for fixed $`C,\epsilon\gt0`$. It can work to the right only. Two-way scratch can be folded. This includes all needed graph construction. A common parameter string of polynomial length in $n$ can be produced once in $`O(Q^6\,\mathrm{poly}(n))`$ steps. Uniformly bounded attempts on all earlier predictions are required too.
* For two layouts, the required combinatorics are just that **no nonempty selection of rows using at most $V$ sites in total has more than $p$ selected rows at every used site**. Multiplicity counts. For $r$ layouts replace $66$ in $V$ by $33r$. One need only test selections of at most $`(p+1)V`$ rows. From a violation choose $p+1$ incident rows at each used site and take the union. Every site remains used with degree at least $p+1$.

The quantitative conclusion holds whenever the schedules at the target lengths meet the combinatorial test. The earlier length attempts need to meet the cost and validity requirements for the machines, regardless of expansion. Masks must actually implement the injections whenever used, even if the combinatorial bound fails there. One can restrict use to an efficiently recognized set of lengths and use plain copies elsewhere.

**Conclusion under these hypotheses.** There are $2r$ fixed readers, chosen before all fixed $`c_i\gt0`$ and bounded $`w_i\ge1`$. On all sufficiently large target lengths and all suffixes they reach the controlling observations in $`o(BQ)`$ steps from the start, hence within $`c_iBQ`$ each. For $`0\lt\mathrm{dist}(y,z)\le33Z`$ agreement of both records for all readers is impossible. The conclusion permits an arbitrary number of changed tiles and even completely unrestricted replacements. Extending the list preserves the obstruction. A common law with individual replay failures tending to zero would give joint success for this fixed sublist by a union bound, contrary to pointwise exclusion.

## Pricing the whole batch

Use one reader per layout and group parity. Groups are numbered from zero. There are eventually an even number of groups because $T$ is a power of two at most $`Q^{11}`$ and $`Q^{16}\mathrm{poly}(n)=o(B)`$ for each fixed polynomial. The work strip of each checked group has one zone of $`O((g+1)D)`$ cells per site, including a separating gap of at least $gD$ cells. Raw rows of that site, activity masks, arithmetic, near buffers and marks fit near one end. Put the far deposits beyond its own gap. All zones are disjoint and arranged in the order of the passes.

**Generating the field data.** For arithmetic use fields of sizes $Q$ and $`Q^2`$. Enumeration of monic binary polynomials and possible monic factors through half the degree costs $`O(Q^3\,\mathrm{poly}(n))`$ steps once per prediction, by direct sequential trials on registers of length $`O(n)`$. Take the first irreducible in each degree. Only the two polynomials need copying. The chosen bases need not coincide with those of the source.

**Placement.** Use a frontier of polynomially many cells at the edge of the fresh strip. Keep length, site index, current pass and instruction counters, field data and target offsets there. Binary counters and shifting the whole register one cell after emitting a cell cost polynomially many steps in $n$ per emitted cell on a fixed collection of tracks. Generate a site's mask once, beside its eventual location, move the parameters past it and continue laying out the zone. At the mask call move or copy the short parameters as needed. Scratch on the unused side can be erased by marking the furthest cell and sweeping back within twice the running time plus the mask length. No full table is carried from one zone to the next.

In particular this procedure places local copies of both field polynomials, constants, padding, end flags and row counters beside every slot. It emits one activity bit per pass at each site, with a moving pointer. Slot and gap lengths are constructed by counting out cells. The $`O(K)`$ mask bits can be left on a track in place. The parameters can cross the mask one bit at a time. The polynomial overhead is per emitted cell, never per crossing of the entire work strip to retrieve an instruction. Separate strips store the initial unchecked group if present and the unused tails of message groups. Use a full return sweep to start the read. The resulting expenditure, including all repeated groups, is at most

```math
O_\mu\!\left(Q^6\,\mathrm{poly}(n)
 + B(g+1)\,\mathrm{poly}(n)
 + (B/U)Q^{3-\epsilon}\right)=o(BQ). \qquad (1)
```

Indeed the number of site calls per reader is at most $`2(B/T)M=2B/U`$. A uniform mask computable by testing activity individually in polynomial time in $n$ per pass meets this bound. Even $K$ tests of cost $`O(K\,\mathrm{poly}(n))`$ each per site suffice.

**Sequence from blank.** Keep the first letter and then batches of lengths $`1,2,4,\ldots`$. A target batch would end at length $`2^n`$ with even $n$. Prepare while holding the last letter of the preceding ordinary batch. Finish that ordinary letter's storage before starting the return to the predicted batch. Advance it only after the new head position and program have been prepared. A target batch does not start another preparation at its own last letter. If further letters exist, continue with an ordinary batch after retaining everything. On the intended input the entire prefix through advancing off $F$ is independent of the suffix, including the costs of earlier false predictions.

Allow ordinary copies to use a moving binary counter on separate tracks, at polynomial cost in the current exponent per step of input. Keep the short schedule on the frontier, or transmit it by sweeps at a polynomial factor per cell across the batch. Store old strips behind the new strip. The spent lengths of all earlier strips are $`O_\mu((g+1)B)`$ in total, allowing polynomially many bits at stage boundaries. Even a complete traversal to find and copy a stage header bit costs only the current total span. After the prescribed reports keep the original input recoverable by stage flags, mask order, fill marks and the stored window portions, as in the [full-domain extension](https://github.com/amcnamara/research-complexity/blob/e9e397f574b6a8619ce056768e677591fc1ca4a2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-coupled/readers.md#uniformity-preparation-and-decision). Finish local storage for any last advance, including on an early marker. Use the fixed malformed-length rule and a general exact fallback once the real marker is reached and the reports, if applicable, are complete. No verdict is taken on a predicted length alone.

## Exposing two kinds of checks

**Rows during the read.** A traversal has index $`0\le t\lt K`$. Pad missing rows at each site with zeros. Split each row into $`J_0=\lceil H/q\rceil`$ symbols in the field of size $Q$ using final zero padding. At each site accumulate the first $p$ moments of every column on distinct evaluation points indexed by $t$, starting with the zeroth power. Each pass consumes a row just at active sites. Boundedly many passes, with returns, implement each traversal. No graph computation remains during these passes.

Use the [slot implementation and report windows](https://github.com/amcnamara/research-complexity/blob/e9e397f574b6a8619ce056768e677591fc1ca4a2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-coupled/readers.md#turning-checks-into-observations). Each of $`J_0`$ consecutive slots reserves $`O(Kq)`$ cells for raw symbols and local computation, enough for the near buffers since $`Kq\gg p\,2^{q/4}+\mathrm{poly}(n)`$. The total is $`O(U)`$, with a bounded number of tracks. Each active row costs $`O(U+J_0\,\mathrm{poly}(n))=O(U)`$ steps inside the slots including the trips to the next raw locations. Crossing the zone on a processing, return or skip pass costs $`O((g+1)D)`$ including these operations.

For a nonfinal checked group, report on the following group. Encode pieces of $`\ell=\lfloor q/4\rfloor`$ bits with one window of length $`2^\ell`$ per piece. Advance only the position given by the piece on the far side of the gap, counting from zero. All other positions in its fixed window advance on the near side. Store every letter in order within its portion, with the piece and fill marks. The number of windows per site is $`O(pQs/q)`$, hence they take $`o(U)`$ input bits per site and fit in the next group. Copy the rest of that group. Each window costs $`O((g+1)D)`$ steps even with full scans of the near buffers, trips across the gap, and local arithmetic. Each far offset is recovered from record 1, since eventually $`g\gt w_i+2`$. The initial unchecked group of an odd reader is simply copied.

The final group has odd index. Its checkers use the marker to report **all** its row moments, bit by bit, with one rightward trip in the corresponding dedicated state across their site's gap followed by a neutral return per bit. Make these trips before the next kind of report. Each gap contains an internal tile boundary, where record 2 gives exactly the bits from the trips, in fixed order. For each reader the costs for the checked traversals, the nonterminal reports and the one possible terminal row report, including repositioning, are bounded respectively by

```math
\begin{aligned}
&O_\mu(B+(B/U)K(g+1)D)=O_\mu(BQ(g+1)/s),\\[0pt]
&O_\mu((B/U)(pQs/q)(g+1)D)=O_\mu(BQ(g+1)ps/q),\\[0pt]
&O_\mu(M(g+1)D(1+pJ_0q))=O_\mu(Q^{12}\,\mathrm{poly}(n)).
\end{aligned}
```

Each is $`o(BQ)`$ since $`g\to\infty`$ and $`(g+1)s\,p/q=O(m^{-1/8})`$. The estimates include the message-group copies and spacing between groups.

**Bits after the read.** Now visit every checked site on a return sweep. Use only the raw row bits there. Each of its $U$ possible bit positions, including zeros at missing rows, has a distinct index $`\beta`$ in the field of size $D$. In physical order compute

```math
L_j=\sum_{\beta} x_\beta \beta^j,\qquad 0\le j\lt a,\qquad \beta^0=1. \qquad (2)
```

These extra reports use the same two marker states. The split from any terminal row report has a prescribed length, with all other crossings in neutral states. Equality of record 2 at one internal boundary of a gap gives equality of (2) there.

Here it matters that the arithmetic can move with the raw-data scan. On scratch tracks keep the $a$ accumulators as an array, starting at the current raw cell. Sweep down the array once for a bit, carrying the current power, index, bit and modulus in a moving $`O(n)`$-cell register. At each accumulator add the selected power and multiply it by $`\beta`$ for the next. Return and slide the array by one cell, keeping the raw track unchanged. Use the same slide through padding, updating the index only at a raw position. Mark each raw location during placement. With a separate track the array may overlie other data while it travels. There is enough padding at the end of the array's path since $`an=o(D)`$. Initialize the registers once, by a counted scan. No random access to a column is needed.

For an explicit upper bound, binary polynomial multiplication can loop over $`O(n^2)`$ pairs with $`O(n^2)`$ steps per pair for scans, offsets and updates on $`O(n)`$-bit registers. Long division by the monic modulus uses at most the same order. Sliding a short register and one accumulator across their combined length by repeated copying fits $`O(n^2)`$ steps. The computation therefore fits $`O(D(a+1)n^6)`$ steps per site, counting visits to holes and local counters. Reporting the $2qa$ bits separately costs $`O((g+1)Dqa)`$ more, including finding the next bit on return. Over at most $2B/U$ sites the total new cost is

```math
O_\mu(B((a+1)n^6+(g+1)qa+g+1))=o(BQ), \qquad (3)
```

using $`q=\Theta_\mu(n)`$. The scratch is erased or retained separately from the original bits.

**Earlier guesses and halt.** At exponent $j$ use the same charges at its own parameters. Finitely many failing size tests can use ordinary copies. All sufficiently large predicted batches cost $`o(2^j Q_j)`$ each through their required work, where $`Q_j`$ is the corresponding value of $Q$. Earlier complete target batches have no terminal reports on the actual long input. Even including those upper bounds works. For any fixed $`\delta\gt0`$ the tail of the preparation and reading sum is bounded by $`\delta\sum_{j\le n}2^j Q_j\le 2\delta NQ`$ once the finitely many initial terms are separated, by monotonicity. They contribute a fixed constant. This proves the claimed little-oh **from blank**. The same bounds dominate work moves and symbol changes separately. Permanent layouts occupy $`O_\mu((g+1)B)`$ cells, including originals and gaps. Temporary space for the one-time computation and mask scratch can add $`O(Q^6\,\mathrm{poly}(n)+Q^{3-\epsilon})=o(B)`$ cells. One can keep the general fallback cost through halt within $`2^{O_\mu(Z)}\mathrm{poly}_\mu(N)`$ on these target lengths by reconstruction scans and exhaustive enumeration. There is no fast decision claim.

## Why the smaller graph test works

An equal moment list of length $h$ on distinct field points has no nonzero difference on at most $h$ positions. Restrict to those positions and invert the square Vandermonde matrix of the first that many powers. See the [pinned Lean statement](https://github.com/amcnamara/research-complexity/blob/b415faa927c32b52cf0daea514b0f783e55312d8/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-balance/Rows.lean) for the column version. Apply it to each row column with $h=p$ and to (2) with $h=a$. In any changed group, each affected site has **at least** $p+1$ changed rows and $a+1$ changed actual bits. The number of affected sites summed over the layouts is at most $`33rZ/(a+1)`$ because each bit belongs to just one site in each layout. This is precisely the forbidden configuration.

Both reports are necessary to this deduction. The bit argument bounds the number of sites, whereas the row argument forces high incidence at each affected site. They concern one word, independent of how donors might have been selected. The earlier [large pools of choices](https://github.com/amcnamara/research-complexity/blob/e9e397f574b6a8619ce056768e677591fc1ca4a2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-coupled/choices.md) are separate controls, not hypotheses here. In particular this computation does not sum transition costs on distinct runs.
