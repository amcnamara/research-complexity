# Matching both time scales on the positive diagonal

**SCALE · deterministic upper controls for [the crossing calculation](https://github.com/amcnamara/research-complexity/blob/433714846563795d56a6ec797a863a6516b18706/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-144842-crossings.md).** Fix a rational $`0\lt\mu\lt1/8`$ in the [raw model](suffix.md) and take the report's polynomial coefficients in order from the least significant group, constant term first. The choice of irreducible polynomial in the polynomial basis can be arbitrary at each length. Neither it nor the length is supplied.

There are two fixed deterministic exact MCSP deciders with these guarantees **for every seed and every repeated tag**, on $`Faa`$. Both charge all work through the one verdict. Cut after $`Fa`$, before the first bit of the second tag.

| Machine | Work before the cut | Time from the cut | Total time |
|---|---|---|---|
| Copy first | At most $N$ work moves | $`O(NS)`$ | $`O(NS)`$ |
| Predict while reading | $`O(N\sqrt S)`$ steps | $`O(m)`$ | $`O(N\sqrt S)`$ |

The second machine even has $`O(L+1)`$ time left throughout the last $`L\le m`$ symbols. Its prefix cost holds on $`Fab`$ for arbitrary $b$. **Neither machine has a fast rejection guarantee** on $`Fab`$ with unequal tags. On a miss it can fall back to exhaustive exact decision. The diagonal includes every YES in the report's crossed square. The machines need no description of the independent set of tags.

Thus the two powers in the supervisor's inequality are both attained as upper bounds on that positive law. If the proposed inequality holds, on typical seeds its first term is necessary for the predictor and its second term is necessary for the copier. This is a comparison with a candidate lower bound, without an independent review of that bound. The upper bounds stand on their own.

## What can be recognized safely

Write $`N=2^n`$, $`S=\lfloor N^\mu\rfloor`$, $`l=\lfloor\log_2 S\rfloor`$, $`f=\lfloor l/2\rfloor-4`$, $`q=2^f`$, $`R=q^2=\Theta(S)`$. The tag length is the report's

```math
J=\lceil\log_2 l\rceil,\qquad w=2^{3J},\qquad
m=w\left\lfloor\frac{3Sl}{4w}\right\rfloor .
```

A block of $R$ consecutive addresses has high index $z$. Inside it the next $f$ bits are $s$ and the low $f$ bits are $x$. With a fixed monic irreducible polynomial $p$ of degree $f$ over the binary field, the body before truncation is

```math
G(z,s,x)=V_x(s\oplus B_{p,x}(z)).
```

Here $`B_{p,x}`$ evaluates the nonconstant terms at $x$, splitting $z$ into successive groups of $f$ bits with high zero padding. In a polynomial basis it is binary linear in $z$ for each $x$. The seed consists of the $q$ separate binary lists $`V_x`$ of length $q$ each. The first block gives the entire seed, in order of $s$ then $x$. Take $F$ to be the first $`N-2m`$ bits of $G$.

The positive shortcut is sound for **all** repeated tags, even outside the square. To recall the gate budget, Horner evaluation costs $`O_\mu(n^2)`$ gates by convolution and fixed linear reduction. A selector costs at most $`3R+O(n)`$ gates including shared negations, and $`R\le S/256`$. On the last two intervals use a shared lookup of $a$ by offset, with comparisons, subtraction and switching costing $`O(n)`$ gates. Split the $w$ low indicators into groups of width at most $`v=l-6J`$. Form every subset OR per group once. Each high offset selects one row of those ORs. The lookup uses at most

```math
m/v+\lceil w/v\rceil 2^v+O(w+m/w+n)=(3/4+o(1))S
```

gates. Indeed each of $`m/w`$ rows combines at most $`\lceil w/v\rceil`$ terms, and a rounded binary tree decodes all high offsets in $`O(m/w+n)`$ gates. The shared zero can be charged. Thus the shortcut works under either constant convention for all sufficiently large rows. Install a fixed lower cutoff on $n$ also ensuring $`N/2+R\lt N-2m`$. Use exact fallback at shorter lengths.

## How to handle an unknown basis

Block zero is the anchor. Test the blocks $`z=2^i`$ within the word. All are complete inside the body. If two bases predict identical probe blocks for all powers present in the binary expansion of $z$, they predict the same entire block $z$. Indeed for each $x$ a probe gives

```math
V_x(s\oplus b_i)=V_x(s\oplus b'_i)\qquad\text{for every }s,
```

where $`b_i,b'_i`$ are the respective translations for that probe. Replace one summand at a time in the translation for $z$, treating all other summands as part of $s$. This proves the claim even for a constant or periodic $`V_x`$. Uniqueness of the basis is unnecessary. At any nonzero **nonpower** block every needed probe comes strictly earlier. Hence the online test need only filter compatible bases at probe blocks. At other blocks a mismatch with one survivor excludes all.

## Comparing predicted blocks on a single tape

Keep $q$ records in order of $x$, each with its $q$ seed bits and local scratch. For a given $z$ form a temporary list at each record in order of $s$, with the specified translation. This is the translation case of [LAYOUT's batch argument](https://github.com/amcnamara/research-complexity/blob/f524af50350c5f44a5797f93aecacef2a0dd522f/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout/batch.md). Here $q$ is exponential in $n$ and no amortization across groups of high addresses is required.

For a set translation bit at depth $i$ from the most significant end, exchange halves of each of $`2^i`$ contiguous groups of size $`q/2^i`$ on a spare track. Local marked cursors shuttle each bit within its group. Summing $`O(q^2/2^i)`$ over depths gives $`O(q^2)`$ per record. A moving counter marks the group boundaries in $`q\,\mathrm{poly}(n)`$ extra steps. Carry the block parameters and the slot number across each record and compute the translation there by ordinary finite field arithmetic. This costs $`q\,\mathrm{poly}_\mu(n)`$ steps per record, also $`O_\mu(q^2)`$ eventually. Fixed tracks, local sweeps and signed counters suffice. Keep the current generator and scratch in $`O(R)`$ cells, apart from a separate dormant archive.

For the live input, make $q$ sweeps through the records, one for each $s$. On each sweep compare the next input bit with the marked bit in each record and move that mark one place. Return to the start between sweeps. This costs $`O(q^3)`$ per complete block of $R$ bits. Store counters locally or carry $`O(n)`$ bits between successive records at cost $`O(q\,\mathrm{poly}(n))`$ per record during setup. During the comparison the pointers are marks, with no numerical address carried per bit. Recover a stopping index from the marks or a sweep count on an interruption. A partial final block can use the same preparations.

## Copy first

Write each raw bit and move right once, advancing in the same step. At the marker count and return using a moving binary counter for $`O(N(n+1))`$ steps. Read the anchor and probe blocks into a separate archive beside the origin. Fetch a block by going to its known start with a counter, duplicating its $R$ bits on a track and shifting the duplicate back one position per $`O(R)`$ sweep. A stop flag one block length from the origin can signal the last shift, or carry a counter in the shifted frame. Starts are $`R,2R,4R,\ldots,N/2`$, with sum below $N$. Thus the transports take $`O(NR)`$ time in total, including $`O(n)`$-bit counters and polynomial-in-$`n,S`$ local setup as bounded below. The data track is unchanged. Test all bases locally against the archive and choose any survivor.

Move a frame of $`O(R)`$ cells along the raw track one block at a time. Form the translated lists and now shuttle each predicted bit to the next marked raw bit within the frame. The two cursors are physical marks with at most $`O(R)`$ travel per bit. Reset and shift the frame by $R$ cells with $R$ sweeps. Thus $`O(R^2)`$ time per block suffices, or $`O(NR)`$ overall. Test equality of the tags by ordinary shuttling in $`O(m^2)`$. At a failed test use the full raw track to decide exactly. On $`Faa`$ a survivor exists and all checks pass. For any smaller fixed positive linear move cap, pack a sufficiently large fixed number of raw bits per work symbol, then simulate the logical tracks at constant overhead.

## Predict without an advance length

Guessing the right length would change the model. Instead try successive candidate lengths $`2^j`$ starting at the fixed cutoff. A trial that fails will leave an exact description of everything consumed, even if that history has exponential length. Write $`S_j,q_j,R_j,m_j`$ for its parameters. Subscripts are suppressed inside a trial.

**History invariant.** Store a prefix of some earlier body by one seed, basis, length and stopping position, followed by raw bits. An empty prefix is allowed. At trial entry the consumed length is at most $`2^{j-1}`$. The raw portion has length $`O(j S_j)`$, as verified below. It can be read in full and a specified symbol of the compressed part can be evaluated in time polynomial in $`S_j,j`$. The first trial starts empty.

1. Extend by raw bits to a positive multiple of $R$, using at most $R$ new bits. Obtain the new anchor from the resulting history, evaluating its first $R$ symbols if necessary. Test each possible basis against the entire history by the compressed comparison below. If none qualifies, keep the extended history and try the next length.
2. Use all surviving bases. At each new probe read one block literally and filter survivors. If none remain, save the previously matched body by any survivor from before that probe, with the failed block as raw data. At any other block compare in live order with a current survivor. On a mismatch save its matched prefix and the single mismatching bit. In either failure case continue with the next length. Probe agreement proves that no valid generator at this trial was lost. All survivors describe the entire matched history even after a change of basis.
3. On reaching the tags, store the body by a surviving generator. Read the first tag into a premarked interval and return to its start before the last advance of the first tag. Read the second tag in parallel with the stored first, recording it too. Enter the marker check ready to answer immediately on equality. If there is more input, retain the two raw tags and try the next length without consuming the extra symbol. The only work from the indicated cut on the successful row is one pass over the second tag and the marker check.

Every premature marker or failed final test at a marker uses exact fallback on the decoded history. Buffer any partial probe or tag, and record exactly the matched length of a partial prediction. A continuation beyond a failed trial enters the next trial with at most $`2^j`$ bits consumed. A skipped trial appends at most $R$ raw bits, and a new descriptor resets the raw portion to at most $`\max(R,2m)`$. Monotonicity of $`S_j`$ proves the raw bound. Even on an arbitrary finite input, eventually the anchor alone would exceed its length, so there is no infinite chain of trials. An input $`Faa`$ cannot be discarded at its true row and never needs fallback.

**Compressed comparison.** To compare the saved prefix with a new prediction, decompose its address interval into $`O(j)`$ aligned dyadic intervals. On each interval some high bits are fixed and the low bits are free. Pad earlier addresses with high zeros. Fix all free argument bits of the larger field, at most $`q_j`$ possibilities. This fixes the smaller argument as well. The two ordinate indices are now affine maps of the **same** remaining free bits. Enumerate the at most $`q_j^2`$ possible pairs and use binary linear elimination to check which pairs are attained. For each attainable pair compare the two seed bits. This tests equality everywhere on the interval without expanding the history. Independent choices of ordinates could incorrectly reject a true match. Compare the remaining raw part literally.

The [concurrent historical layout](https://github.com/amcnamara/research-complexity/blob/c89de60c286406b50d4c2b3a4cd2728862156210/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout/layout.md) also compares compressed histories by simultaneous linear constraints on aligned intervals. I found this overlap after developing the comparison and replay here. Its two-level source has field orders polynomial in the address width. The present trial uses exponentially large fields, with one generator at a time between probes. The probe substitution is what avoids trying a fresh long stream for each possible modulus.

**Costs.** In a trial there are at most $`q_j`$ monic polynomial choices. Test irreducibility by division through the monic candidates of degree at most $`\lfloor f/2\rfloor`$. This small search and the arithmetic on $j$-bit data have generous room. In the compressed comparison there are at most $`q_j^4\,\mathrm{poly}(j)`$ iterations including all candidate bases. The raw history and probes need only $`q_j\,S_j\,\mathrm{poly}(j)`$ tests. Work beside the live frame, including seed transposition, changes of basis at probes, archive updates and truncation, fits within $`O_\mu(S_j^5\,\mathrm{poly}(j))`$ steps per trial. In detail the archive, seeds and lists occupy $`O_\mu(S_j\,\mathrm{poly}(j))`$ cells, storing a single new seed shared by the candidate list. A test can even copy that many cells by quadratic shuttling, then perform polynomial-in-$j$ arithmetic on the selected entries. The $`O(j)`$ interruptions fit the same estimate. Thresholds are constructed by [exact roots](suffix.md). The number of control states is fixed.

Uninterrupted full blocks take $`O_\mu(2^j q_j)`$ time altogether per trial. The live loop has no reason to traverse the archive between probes. Precompute the final partial block boundary and use the counter for the next block. Since $`5\mu\lt1`$, the local polynomial term is $`o(2^j)`$ and the sum through $`j=n`$ costs $`O_\mu(N\sqrt S)`$. The same local work bound more than covers the copy-first archive tests. There is no requirement to issue a verdict on a shorter row before the marker is seen.

## Checks and limits

[Probes.lean](Probes.lean) proves substitution of probe translations and the paired column recurrence. Both printed declarations use only `propext` and `Quot.sound` under Lean 4.19.0 with warnings fatal. The recurrence describes a set by membership, without an efficiency claim for its list expansion. The implementation uses elimination in the time argument. [probes.py](probes.py) checks the set by deduplicated sums, compares against direct expansion and tests interrupted trials. In 1,728 perturbed, truncated, extended and random examples it agreed with direct recognition of the positive subfamily. It also checked 72 generated positives separately, exercised both kinds of mismatch and found 48 cases of distinct shifts with identical translated binary rows at width four. Toy lengths and tiny fields test logic only. These are hand bounds on tape time and gates, pending independent checking.

```sh
dir=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-scale
python3 -B "$dir/probes.py"
here="$PWD/$dir"
(cd lean && "$HOME/.elan/bin/lean" -t0 -j2 -DwarningAsError=true "$here/Probes.lean")
```

[Thistlethwaite's research note, failed extension 3](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/RESEARCH_NOTE.md#L45-L47) already distinguishes a fast recognizer for a planted family from a decider for all tables. Here the shortcut is embedded in an exact decider and priced only on the specified positives. The result says nothing about the worst case outside them. A larger lower bound needs different hard inputs, a charge on rejections, or a restriction on the off-family computation. Priority remains open.
