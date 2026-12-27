# Input positions at the balancing scale

**SOURCE · candidate obstruction under [source](../../../../../../OBLIGATIONS.md).** The factor from input positions in [the paired tradeoff](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/trade.md#duplicating-a-record-has-a-price) has a physical realization. The same reader can put order $n$ bits into the **relative** number of input advances between visits, even when the visits are sorted, the work excursions have prescribed lengths and the entire intervening input has been given. Three fixed readers suffice to make the independent changes used in that argument impossible as soon as the move target grows faster than $`B\sqrt S`$. This tests a particular transfer to both verdicts. It does not disprove the proposed lower bound on actual movement.

## Setup

Keep exactly the [field law and gates](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#source-and-sizes). Use binary AND, OR and unary NOT, free inputs, fan-out and output selection. For fixed rational $`0\lt\mu\lt1/8`$, set

```math
\begin{aligned}
&N=2^n,\quad B=N/2,\quad F=0^B,\quad S=\lfloor N^\mu\rfloor,\quad L=\lceil\log_2 S\rceil,\quad Z=SL,\\[0pt]
&q=\lfloor(\log_2 Z)/2\rfloor-8,\quad Q=2^q,\quad D=Q^2,\quad d=\lceil4/\mu\rceil .
\end{aligned}
```

The suffix is in address order, with $Q$ letters per chunk. Its low argument $x$ and the field value of the chunk polynomial at $x$ select one of $D$ independent fair bits. Each chunk uses $Q$ distinct bits. Distinct chunks have at most $d$ shared coordinates. Every such $Fy$ is YES by the cited lookup bound $`S/4096+o(S)`$, evaluation in $`O_\mu(n^2)`$ gates and one high-bit gate for $F$. The free or unit-cost conventions for constants agree here by propagation on nonconstant outputs and direct construction of either constant.

All readers are deterministic, uniform and exact on the full domain in the [sprint model](../../../../SPRINT.md). They use one local work head from blank and one pausable one-way input with a permanent marker. Each step writes only at the scanned work cell and moves either head by at most one. There is one verdict, no supplied length, signal, clock, reset or coordinate access. For each reader the actual history and whole configuration upon advancing off $F$ are common to both inputs. We charge all preparation separately. For the adverse lengths the bounds below apply to **all suffixes**. In particular there is no restriction on either verdict's read.

Choose a power of two $`a\ge64d`$ fixed once. The following lengths are integers for large $n$.

```math
s=2^{\lfloor(\log_2 q)/2\rfloor},\qquad
H=Qs,\qquad U=D/a,\qquad K=U/H=Q/(as).
```

A *slab* comprises $U$ consecutive suffix positions and consists of $K$ rows of $H$ letters. All divisions start at the beginning of the suffix. Write $`K=\Theta_\mu(Q/\sqrt n)=\Theta_\mu(\sqrt S)`$. We use $`D=\Theta(Z)`$ as the work-tile scale. Notice $`H/K=as^2=\Theta_\mu(n)`$.

## Which transfer is tested

In [the joint construction](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#combine-enough-changes-to-force-genuine-no), a replacement for one selected interval works by itself while other inputs of its tiles agree with the reference. Distinct chosen intervals occupy disjoint tiles within each machine. The product permits keeping the reference choice in all but one factor. The following weaker requirements are therefore necessary for any **single factor** of that product. They also make sense for factors with many donors.

* In one designated reader, all positions that change must be advanced in at most $b$ reference tiles. They need not be contiguous in the input. In particular this includes a factor consisting of any number of disconnected pieces consumed by those tiles.
* In two other readers, preserve the input cursors at the read crossings of tile boundaries and the crossing states. It suffices to preserve the ordered **numbers of advances per visit**, since these determine the successive cursors starting from the cut. The proof even allows a version that keeps just which tile advances each position, plus one final state list as specified below.

Take arbitrary grids or partitions into work intervals, with every tile at most $wD$ cells, $`w\ge1`$. The choices can be different across readers and depend on both words. Donors need not come from the field law. The indicated conditions concern actual deterministic trajectories. Matching full records also fixes the held letters during read pauses. Dropping their equality here permits more candidates.

The observation may continue after the marker. It only needs to include the whole read. In particular an observer with a separate fixed positive multiple of $Bt$ as the move horizon **from the cut** for each reader sees the whole read whenever that read costs $o(Bt)$. A read stop before marker arrival then gives no escape.

## Two conclusions

For any integer $`g\ge 4`$ and $`1\le p\le K`$ use the three readers below with those parameters. Admissible schedules and exact bounds on their costs are given below. Their common obstruction is pointwise.

**Locality bound.** If $`g\ge w+2`$ and $z$ satisfies the two crossing tests, then in every slab on which it differs from the reference $y$ it differs in **more than $p$ rows**. In particular if $`b(\lceil w\rceil+2)\le p`$ the two transfer conditions force $z=y$. The claim is independent of the number of bit changes, and applies in particular to a proposed $33Z$-position product.

**Balancing consequence.** For every $`t=t(n)`$ with $`t/K\to\infty`$, there is a fixed three-reader test for which any fixed $b,w$ are excluded on infinitely many lengths with $o(Bt)$ actual read moves. The same three readers can be used for every such $t$ and every choice of fixed positive budget coefficients. Even a single nontrivial independent factor of that width fails. Taking any growing padded list that eventually contains the readers does not help.

At the requested $t=Q$, one may instead use three fixed readers for which at all sufficiently large even exponents the read costs are $o(BQ)$ and a factor must occupy more than

```math
\frac{\lfloor \sqrt q/\lceil\log_2 q\rceil^2\rfloor}{\lceil w\rceil+2}
```

tiles in the designated reader for any fixed $w$. The order nearly reaches the factor $`\sqrt n`$ lost by the earlier balancing argument. These are bounds on the **number of tiles per separately realizable change**. A joint change using more tiles and not admitting such individual variations is outside this test.

## Why the three readers suffice

### A reader that separates rows

Arrange consecutive groups of $K$ slabs in separate work regions. In each region allocate $K$ consecutive zones of $D$ cells, one for each row index. During a slab, sweep this region to the right once. Its row of index $j$ goes in the next free row slot of zone $j$. The $K$ slots there fit since $KH=U$. Return without advancing the input after each slab except the last one of the group. Each suffix letter is advanced at its actual storage cell. Full groups fit by divisibility for large lengths.

For each **one slab**, a work interval of at most $wD$ cells sees at most $`\lceil w\rceil+2`$ of its rows. A zone may hold rows of many different slabs. This is why the result will require a lower bound on changes *within* at least one slab. The read costs $`O(BD/H)=O_\mu(BK)`$ steps. The layout uses $aB$ work cells in total up to ordinary bookkeeping.

### Two readers that check alternate slabs

Number slabs from zero. One reader checks all even slabs and the other all odd slabs. Each uses a checked slab as data and the following one for its message. Keep every letter of both. Any unmatched initial slab is simply copied. The terminal checked slab without a following one is handled separately. This partition leaves no unchecked final portion.

In each data slab split every row into $`J=\lceil H/q\rceil`$ consecutive symbols of $q$ bits, zero padding on the right at the end of each row. Identify symbols with elements of a binary field of size $Q$, using any computable polynomial basis for **these checks**, independent of the basis of the planted source. For distinct elements $`\alpha_0,\ldots,\alpha_{K-1}`$ form

```math
P_{e,j}=\sum_{i=0}^{K-1}\alpha_i^e\, X_{i,j},
\qquad 0\le e\lt p,\quad 0\le j\lt J . \qquad (1)
```

Use $`\alpha_i^0=1`$. If every value in (1) agrees and only $`h\le p`$ rows change, the first $h$ equations per column are a square Vandermonde system on the changed indices. Its determinant is a product of nonzero differences. Hence the column differences are zero for every $j$, including the padded column. This proves equality.

### Turning a field symbol into relative input counts

Split a symbol of (1) into pieces of $`l=\lfloor q/4\rfloor`$ bits, padding the last piece canonically. Treat a piece as $`0\le v\lt R=2^l`$. There are

```math
m=pJ\lceil q/l\rceil=\Theta_\mu(pK)
```

pieces. Use successive windows of $R$ positions in the following slab. For our schedules $`mR=o(U)`$. The following are the three portions of a window.

1. At the near side of a reserved work gap consume and store $v$ letters.
2. Walk to the far side and there consume and store exactly one letter, of offset $v$ in the window.
3. Walk back, consume and store the remaining $R-1-v$ letters on the near side.

The gap alone contains $gD$ work cells. The outward and return paths cross the same gap in that order. Use no input advances in the gap. The window ends at the same cursor for all values. Both empty portions are allowed. The rest of the slab is copied. On a gap edge the successive outward crossings expose the window start plus $v$ as input cursor. There is a boundary there for every permitted tiling. Consequently matching cursors forces identical messages. With no cursor records, preserving the departure tile of each input advance suffices instead. Each window has exactly one position advanced on the far side, and no tile contains both a near and a far site.

On a terminal checked slab, keep the last letter held after storing it and incorporating it in (1). Report each bit of (1) in the state while crossing the gap, with a return between bits. Two dedicated outward states suffice. Then advance off the last letter. Here equality of the outward state list alone is used. No endmarker lookahead occurs.

Thus for every changed slab the corresponding reader forces equality in (1), which proves the locality bound by the row separation. A nontrivial product would allow one changed factor with all remaining choices fixed at the reference, contradicting that bound. No pooling of time from different executions enters this conclusion.

## Realizing the costs on a single work tape

The key restriction is that a single work head cannot freely exchange one $q$-bit symbol between distant locations. The variable count above is observed **by a proof recording the cursors**. The machine has no instruction for reading the cursor. It need only use a local symbol to decide when to advance.

### Preparation and full input handling

Use a fixed finite product alphabet with distinct tracks for data, marks and scratch. After the first input position, batches of sizes $`1,2,4,\ldots`$ end at lengths $`2^n`$. Target the even exponents. In the preceding batch keep the batch counter and all letters, and prepare the *possible* next batch on the last held letter of the preceding one. This does not detect length. If there is another letter, the next batch starts with the head already at the chosen location. The schedule and the full configuration just before the first inspection of that letter have used no part of the new batch. No preparation for the following batch is done on the last advance of the target. This is the [alternating batch convention](https://github.com/amcnamara/research-complexity/blob/9052aef181ea0b6a82273c66452fa5a5f94412b2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-folds/ports.md#the-machines-are-uniform).

Preparation computes the parameters of the predicted length by integer arithmetic including exact powering and roots for rational $\mu$. A field for (1) can be obtained by trying monic binary polynomials of degree $q$ and testing all possible monic divisors of degrees through $`q/2`$. This takes $`O(Q^{3/2}\mathrm{poly}(n))=o(B)`$ steps using repeated scans of polynomial-size counters. Use the standard existence of a field of each such order. The small local programs for arithmetic throughout the strip are the same for all inputs of the given length.

All strips, gaps and scratch spaces below have total length $`O_\mu(B\,\mathrm{poly}(n))`$ for the prescribed schedules. To lay out cells in order one may carry the parameter and index counters on a separate track immediately around the position being initialized. Moving a packet of polynomially many bits one place takes a bounded number of scans of the packet. Computing the marks or the local instructions for the next cell uses polynomial time in $n$. These operations use ordinary symbol tests, writes, stays and unit moves. The smaller batches and the initial storage likewise fit a total of $`O_\mu(B\,\mathrm{poly}(n))=o(BK)`$ steps through the common prefix. In particular the space needed for the preparation is also charged. The finite number of initial lengths with insufficient space or failing any size test can use ordinary storage.

All input bits are retained with filled-slot tags. For a completed window its value $v$ and the known window start specify the order of its near and far portions. Retain $v$ locally as well. A premature marker can be handled using the current stage, the filled tags and the counters, including whether the last stored bit has already been advanced. The next batch after a target is unrestricted. Preserve the previous layouts, so arbitrary additional letters present no difficulty. One may decode by repeated full scans at the end, decide malformed lengths by the fixed convention and perform exhaustive circuit enumeration at the actual threshold on well-formed lengths. A direct fallback fits $`2^{O_\mu(Z)}\mathrm{poly}(N)`$ steps through halt at the target lengths. The obstruction makes no claim of fast rejection. Every step of this fallback counts. No branch of a guessed computation is used.

### Storing the data and computing (1)

For the separating reader mark zone boundaries, row slots and first free slots. On the sweep of one slab, advance the input along the indicated slot of each zone and update its next-slot mark. Other movements in the sweep and return are on holds. On the last advance of a targeted batch one may finish any outstanding sweep while holding the saved letter first. The number of occupied data positions is $B$.

For a checker, assign each data slab its own region and give each of the $J$ columns a consecutive slot. Provide room per slot for $Kq$ data bits, polynomially many scratch and accumulator bits in $n$, and $`O(pR)`$ additional positions for storing near portions. We use $`p,g\le q`$ eventually. Then $`Kq\gg pR+\mathrm{poly}(n)`$ and $`J Kq=O(U)`$. The near array takes $O(U)$ cells. Beyond the $gD$ gap, give each window a dedicated position, advancing a frontier for the successive one-letter deposits. There is also linear space for the unused tail of the following slab.

In a sweep of the near array take the next row in order, one column per slot. The row index and accumulator data are local to each slot. Temporarily store the symbol in the scratch area. Update the $p$ field values by binary polynomial arithmetic before continuing. Keep the data by filling successive raw positions on a dedicated track. Finding and filling the next marked space and returning to the scratch area takes $`O(Kq)`$ steps plus polynomial local overhead. Fixed padding on the last column does not use real advances. The sweep costs $`O(U+J\,\mathrm{poly}(n))=O(U)`$ steps, with a return of the same order. This bounds all row work by $O(UK)$ per slab.

### Exposing the counts at the stated cost

When the data have been stored, visit columns in order. Each piece is already in the slot that uses it. Reserve a buffer of length $R$ there for the corresponding window. A local pass over the buffer can consume its near prefix of $v$ letters, marking unused places. After the trip across the gap with one far advance, a second pass can acquire the remaining near letters. One may use binary counters traveling across the buffer, with $`O(R\,\mathrm{poly}(n))=o(D)`$ steps per piece. The head can mark its departure slot and return to that mark. No message value has to travel in the finite control. The order of the trips, the turns at the far frontier and the start and end cursors of every window are independent of the data.

For later use one can even fix the entire sequence of work-head displacements during these trips. In each pass visit every potential offset in order. Take the input advance at that offset precisely if the offset is in the required portion, performing dummy operations otherwise. Offset comparisons use fixed-length scans of local registers. Carry the registers one cell per iteration. Similarly, in the data sweeps use padded arithmetic with fixed bit widths. For example, a bit loop always accesses the same two operand positions and destination by the same scans and writes the resulting bit. Conditional assignments compute both results and use a selector bit. Linear scans for the storage frontiers have input-independent stopping positions on the full length. The head walks inside the gap between the same fixed endpoints. Stays and updates are counted whether or not an input advance occurs. This implementation uses a data-independent head path on each completed targeted read. The state and input chronology can still change.

Each trip takes $`O_\mu((g+1)D)`$ steps. Over unsplit data-following pairs, the trips therefore cost $`O_\mu(B(g+1)pK)`$ in total. The one unmatched final slab can take $`O_\mu((g+1)D pJq)=o(BK)`$ steps to report its bits, since $D$ times every fixed polynomial in $n$ is $o(B)$. This last charge is incurred only once. The read costs through first marker arrival, in **steps** and hence also as upper bounds in **moves**, are

```math
O_\mu(BK)\quad\text{and}\quad O_\mu(B(g+1)pK) \qquad (2)
```

for the separating and checking readers respectively. The gap traversals alone cost $`\Omega_\mu(BgpK)`$ moves on each checker. The repeated zone sweeps cost $`\Omega_\mu(BK)`$ moves. There are $B$ advances and $B$ letters retained on each reader, with updates at most the step count. Work during the common prefix and after the marker is extra. The observed lower and upper costs are on each actual run separately.

## Choosing parameters before the machines are tested

For the first assertion use $`g=4+\nu_2(n/2)`$ on even exponents, with $`p=g^2`$, where $`\nu_2`$ counts factors of two. Use ordinary storage if $`p\gt q`$ or any requisite size test fails. Each fixed $g$ occurs on infinitely many large even exponents. Once $b,w$ have been specified take a sufficiently large fixed $g$ so that $`g\ge w+2`$ and $`p\ge b(\lceil w\rceil+2)`$. On that progression (2) is $`O_{\mu,g}(BK)=o(Bt)`$ for any $`t/K\to\infty`$. This choice of subsequence does not change any reader. A fixed list of these readers suffices. In a padded enumeration each of their indices, state bounds and alphabet bounds is fixed, so arbitrarily small positive constants for those indices are eventually defeated as well.

For the second assertion take $`g=\lceil\log_2 q\rceil`$ and $`p=\lfloor\sqrt q/g^2\rfloor`$, using integer comparisons. Then $`(g+1)pK=O_\mu(Q/\log q)`$ and $g$ eventually exceeds every fixed $w+2$. This proves the asserted growing lower bound on the number of affected tiles with the same rounding.

Finally, the loss in [the previous proof](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/trade.md) came from a duplicated reading charge of order $`nBt^2/Q^2`$ before fixed list factors. That proof works at $`t=\lfloor Q/\sqrt n\rfloor`$, of order $K$. At the same order a sufficiently small movement coefficient may stop before the revealing trips. At **every** asymptotically larger order the cycling readers require only a vanishing fraction of the budget on the selected lengths. This locates the threshold for independent exchanges on bounded numbers of tiles. Arbitrary negative selection remains open.
