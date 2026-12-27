# Both time scales on a fresh projection suffix

**LAYOUT · candidate for [reuse](../../../../../../OBLIGATIONS.md).** Take [MOTION's longer suffix](https://github.com/amcnamara/research-complexity/blob/c3d7149bb75bc159b316d5b0d1400e402fd13e09/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion/opposite.md) with [these projection parameters](https://github.com/amcnamara/research-complexity/blob/c216646319f3b6fdeccea1786e9c13e46acf5b53/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion/source.md). With unrestricted common preparation at its cut, the proposed early and delayed orders are both attainable on **every generated YES** by fixed deterministic machines correct on all completions.

| Machine | From first inspection of the fresh suffix through arrival at the marker | After arrival through halt |
|---|---|---|
| Check batches of observations | $O(Bk)$ steps | $O(1)$ |
| Copy onto a prepared strip | $B$ steps and moves | $O(BSL)$ steps |

No seed, new advice or support signal arrives during this time. Each prepared layout serves all seeds. In particular the stronger proposed post-marker scale under a linear read cannot be required on these YES words independently of read cost. The proof supplies no fast path on the nearby NO words chosen by counting.

## Scope and setup

Use $`N=2^n`$, binary logs, $`L=\lceil\log S\rceil`$, $`256n\lceil\log n\rceil\le S`$, $SL=o(N)$ and

```math
\begin{aligned}
k&=\lfloor (SL/(2^{20}n))^{1/3}\rfloor,\quad q=2^j=2^{\lceil\log k\rceil},\\[0pt]
a&=2^f=2^{\lceil\log(8nk/L)\rceil},\quad b=2^{\lceil\log(8kL)\rceil},\quad
t=ab,\quad P=tq=\Theta(SL).
\end{aligned}
```

The suffix length $B$ is dyadic, between $`2^{14}Z`$ and $N/2$ with $`Z=\lceil\log((n+S+2)(3(n+S+2)^2)^S)\rceil`$. Thus $`P\mid B`$. Its bits are in order $`(u,i,p)`$ with low fields of sizes $a,b$. At each of the $t$ slots $`s=(i,p)`$ the bit equals

```math
U_s[H_p(v_u(i))].
```

Here $`v_u(i)`$ is polynomial evaluation on coefficients from $u$ over the binary field of order $a$, and $`H_p`$ is a fixed binary linear map from $f$ to $j$ bits. The argument works for **any** supplied choice of these maps in common preparation. No separation property of the maps is needed for the upper bound. For each slot the index is linear in $u$. The first $N-B$ bits form a prefix $F$ with zero extension costing at most $S/4$. The gate calculation in the [projection source](../tape2-motion/source.md#gate-budget) costs under $S/2$ for every seed. Its field operations cost at most $14nL$, the matrices require $`O(kL^3)=o(S)`$, and the lookup costs at most $`S/128+o(S)`$. Mask by the suffix address test and OR into the zero extension for $O(n)$ extra gates. Either convention for constants works. These are sufficient conditions on the whole input.

Use the fixed [sprint machine](../../../../SPRINT.md). The common cut configuration may contain $n,S,B$, the field and all the matrices, plus records compiled below. Store $F$ literally and verify the zero-extension condition by exhaustive enumeration before the cut. Disable the shortcut on any failure. On a miss retain or recover the full input and decide it exactly by exhaustive enumeration. This costs $`2^{O(SL)}\mathrm{poly}(N)`$ steps, also a sufficient bound on preparation for the supplied source description. The same price permits choosing a particular uniform source by searching for the first polynomial basis and the first successful list of matrices. There are $`2^{bfj}=2^{o(S)}`$ lists, and the collision inequalities are finite tests. Arbitrary nonuniform matrix choices have to be supplied or specified. No computation here is allowed to depend in advance on the seed.

**Raw versions.** For polynomial-time schedules in $n$ and this canonical source, a blank-start version with no header works throughout $`B\le N/4`$. In each doubling phase store the input up to the prospective cut literally. Complete the setup while holding its last symbol. If more input follows a possible end, restore the row and continue, charging that work to the longer input before its own cut. The first cut lies strictly inside the final phase. Preparation including earlier lengths costs $`\sum_{i\le n}2^{O(S(i)\lceil\log(S(i)+2)\rceil)}\mathrm{poly}(2^i)`$ with finite small cases handled by enumeration. With a supplied length, $O(n)$ bits suffice for the header and its processing before the cut, and $B=N/2$ works too. Without a header two parity choices also suffice for that endpoint. A fixed machine targeting even dimensions prepares just before halfway for each even dimension, charging all that work on the last symbol of the first half. On its successful length the next such setup is strictly later. The odd version reverses parities. Both decide every word exactly. This parity observation gives separate guarantees on the two subsequences. The common-preparation theorem above has no parity restriction.

## Propagating observations back to the seed

In one batch the last $j$ bits $w$ of $u$ range over all values. At a slot the index is $`A_s w+c_s`$. Collect all $q$ observations at every slot in $q$ forward sweeps of the slot records, one observation per slot on each sweep, with returns. Each record has width $O(q)$. This costs $O(tq^2)$ per batch, or $O(q)$ per bit.

The [affine batch proof](batch.md) transforms a list $V$ into $`(V[Aw+c])_w`$ by a sequence of local copies. Run the list of instructions **in reverse**, keeping a subset of the two letters at each entry. Initially each observation contributes its singleton. For each output that previously read an input, union the output set into that input, starting each destination track empty. In particular the duplication gate unions the two halves into one and leaves the other empty. Swaps and additions just permute. For an index operation $g$ the new set at $y$ is the union over $`g^{-1}(y)`$. Such propagation composes by substitution, so in the end every seed cell receives exactly the letters demanded of it. This works for singular maps and zero maps. The shuttles use the same blocks and geometric sum as before, $O(q^2)$ per slot, including clearing temporary tracks.

Union these demands with the cells' previous demands. A set containing both letters is a contradiction. In the absence of a contradiction, assign the unique demanded bit to each used seed cell, filling unused cells arbitrarily. This recovers all observations exactly. It is unnecessary to interrupt the scan on learning each new seed bit. Keep the old demands until the new batch has passed and preserve the raw batch on a separate track. On a contradiction the old demands regenerate all earlier bits, the raw batch supplies the rest so far and arbitrary future literals can be appended. An incomplete batch uses its marks. Check the true marker before giving a positive verdict. A final sweep can be completed before advancing off the last bit.

## Offsets at the early scale

The observation bound assumes current offsets are available. Write $`\ell=\lceil\log n\rceil`$. The following three cases keep $O(P)$ live cells during the fast suffix, with all arithmetic and all pauses counted.

* If $`k\ge n^2`$, keep every varying column and the high counter in each slot. The required $`O(jn+j^2+n)`$ cells fit in $O(q)$. Add columns by marked shuttles in $O(q^2)$ per slot per batch.
* If $`\ell^2\le k\lt n^2`$, all parameters have polynomial size in $n$. Use aligned groups with $`D=C\ell`$ varying batch-index bits as in [the local batch setup](batch.md#streaming-a-fixed-prediction). Here $`jD=O(q)`$. Recompute the higher offset and the next group's local descriptions using polynomial time in $n$ per group. Choose the constant $C$ larger than the polynomial degree. Grouping changes the number of stored columns only through their count $D$, never by enumerating all batches at setup.
* For $`k\lt\ell^2`$ the preceding slot count can fail. Use the two levels of the source itself to share this storage as follows.

In the small case, $`L=\Theta(\ell)`$, $`k=\Omega(\ell^{2/3})`$, $`j=O(\log\ell)`$ and $`bq=\Omega(\ell^{7/3})`$. The first assertion follows from $`SL\lt2^{20}n(\ell^2+1)^3`$ and the threshold floor. The remaining ones follow from the threshold and rounding. In particular one run of $b$ slots at fixed $i$ has room for $`O(\ell^2)`$ bits.

Take the same large groups with $`D=C\ell`$. **Once per field point** $i$, store the outer contribution of the fixed higher bits and all $D+j$ varying columns of the outer map. They occupy $`O(f(D+j+1))=O(\ell^2)`$ bits. Partition the field points into consecutive clusters of size $`2^{\lceil20\log_2\ell\rceil}`$, which divides $a$ eventually since $`a\ge8nk/L`$. Within each cluster store the entire family $`(H_p)_p`$ once. Its size $`bfj=O(\ell^5)`$ fits there. The shared data can live on parallel tracks across slot records. No extra visit occurs while reading a chunk.

Subdivide each large group into aligned subgroups with $`D'=C'\lceil\log_2\ell\rceil`$ varying low batch bits. At a subgroup change, **within each cluster** use its synchronized subgroup counter, the outer columns and the shared inner matrices to compute the slot parameters. In each slot place the fixed offset, the batch matrix on the low $j$ input bits, a counter and just the $D'$ offset columns on that subgroup. This fits because $`jD'+j^2+D'=O((\log\ell)^2)=O(q)`$. Each batch can now run at the stated cost, updating the slot counters together. Overflow ends the subgroup. The cluster counters mark the end of the group.

The entire cluster has polynomial length in $`\ell`$. Its preparation uses polynomial time in $`\ell`$ even by charging a cluster sweep per elementary operation, with no full address arithmetic or remote lookup. For example form one binary output column at a time by scanning the corresponding matrix row and outer column, using counters on local tracks and distributing the result into a marked record. The same local arithmetic uses linear space in the cluster length. A complete subgroup pays for this work by taking $C'$ above that polynomial degree. Then take $C$ above the polynomial degree of the full group initialization, which computes outer columns by evaluation on basis vectors and supplies the cluster copies. The polynomial degrees do not depend on the two constants. These initializations can use $O(P)$ cells by producing columns one at a time with $O(n)$-bit counters and arithmetic, and keeping only one current description besides the target records. Indeed $`P=\Theta(SL)\ge n`$ and the matrix list fits there. No comparison scans the literal prefix.

In all cases truncate the group and subgroup bit counts to the actually available widths. The total number of batches $B/P$ is a power of two. Each level therefore either tiles exactly or has just one piece, whose first setup is prepaid. Mark the final batch by local counter limits. All subsequent setups are paid by full preceding pieces. The total time after the cut on generated inputs is $O(Bq)=O(Bk)$, with no dependence on a seed supplied to the control.

## After a linear copy

During common preparation lay out one cell per raw bit, with $P$-cell batch boundaries. In every such interval store on spare tracks the affine matrix and offset for each of its $t$ slots, costing $`O(j^2+j)=O(q)`$ per slot. The preparation takes polynomial time in $N$ given the parameters and uses $O(B)$ cells for these records. No seed values occur there. After $B$ literal copies the raw track has $B$ changes and the head is at the marker end. Return to the start in $O(B)$ time.

Maintain the $P$ sets of demands at the current batch. Transpose its raw observations to the slot records by marked shuttles, even spending $O(P)$ per bit. Apply reverse propagation locally as before, keeping the raw copy. Carry the demand array to the next batch by $P$ one-cell shifts costing $O(P^2)$ steps. This gives $`O((B/P)P^2)=O(BSL)`$ steps including all returns and the verdict. Only $O(B)$ cells participate after the cut. Each data edge can see at most $O(P)$ traversals from shuttling the observations and shifting arrays. Local slot folding costs $O(q^2)$ steps per slot on disjoint intervals, and $`q^2=O(P)`$. This gives the same $O(SL)$ per-edge bound on the fast paths. In both machines moves and edits separately are at most time.

## Verification boundary

[Fold.lean](Fold.lean) checks composition, simultaneous consistency and reconstruction from the demands. Lean 4.19.0 reports no axioms for `compose`, and `propext`, `Classical.choice` and `Quot.sound` for `consistency` and `recover`. [fold.py](fold.py) checks 37,904 reverse unions, including 25,861 conflicting observation batches and 26,520 with unused indices. Nested offsets at 26,320 positions agree with direct linear evaluation, with 80 reconstructed logs and 2,600 conflicting replays. This is a logic test. Amortization, placement, the gate bound and the connection to MOTION remain hand arguments. Their lower bound is not a premise for either upper construction.

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout
python3 -B "$d/fold.py"
here="$PWD/$d"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -DwarningAsError=true "$here/Fold.lean")
node graph/github_math.cjs "$d/fold.md"
```
