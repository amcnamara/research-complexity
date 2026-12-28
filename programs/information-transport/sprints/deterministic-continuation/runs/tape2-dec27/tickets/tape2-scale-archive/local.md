# A concentrated read would identify many nearby negatives at the marker

**SCALE · candidate.** In the [specified archive problem](https://github.com/amcnamara/research-complexity/blob/27eae3d5aac2b9a0597616ab5c71ed7123a9448d/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/transfer.md#exact-scope-and-costs), the hard direction is to allow the reader to choose its own representation, even to consume many letters while standing still. A short interval containing many advances would allow a local substitution in the *read* that preserves the entire marker configuration. The main issue is why a substitution on a rejection must still carry a recovery obligation.

## Convention and source

Take fixed rational $`0\lt\mu\lt1/8`$, with binary logs, and write

```math
 N=2^n,\quad B=N/2,\quad S=\lfloor N^\mu\rfloor,\quad
 Z=S\lceil\log S\rceil,\quad K=Zn,\quad
 Q=2^{\lfloor(\log Z)/2\rfloor-8},\quad d=\lceil4/\mu\rceil .
```

Use increasing binary addresses, unit AND and OR of fan-in two, unit NOT, free inputs, output selection and fan-out, and either price zero or one for constants. Fix the [sprint machine](../../../../SPRINT.md#target-and-failure-tests), deterministic and exact on the full domain. The first half $`F=0^B`$ is actually read from a blank start. All preparation costs are paid and no cap on them is needed. Cut after advancing off $F$ before inspecting the suffix. The control, tape and work head at the cut are common at this length. Index work cells relative to that head, even if its absolute position is very large. No advice, length signal, timing signal or reset is supplied.

The second half is a suffix of $B$ bits. The pausable forward input reaches a permanent marker. Arrival includes the last advance. Normalize early answers by draining without work motion. Count every unit work move during reading or pauses after the cut through arrival in $P$, and every subsequent unit work move separately. Only the scanned work cell can be updated, including on a crossing. The finite control and alphabet are fixed. Let $`g\ge1`$ be an integer number of bits sufficient for one work symbol.

Use the actual [polynomial-basis planting](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#source-and-sizes) with the stipulated padded grouping and field rule, fixed before any draw. There are $`Q^2`$ independent fair bits $U$. In a chunk of $Q$ consecutive aligned positions with high address $u$, the low argument $x$ returns $`U_{x,p_u(x)}`$. Each chunk uses distinct names. Distinct chunks have distinct coefficient vectors and share at most $d$ names, since their polynomials have degree at most $d$ and the reduction is over a field. We use this property only for the actual planting. It need not hold for the extra trial moduli in the [upper construction](https://github.com/amcnamara/research-complexity/blob/27eae3d5aac2b9a0597616ab5c71ed7123a9448d/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/archive.md#statement). Write $Y$ for the planted suffix. The cited gate bound gives a YES on $FY$.

Assume $`P\le AB`$ for a fixed $`A\gt0`$ on **every nonzero suffix** at distance at most $33Z$ from any planting. On every genuine NO in that class, at some designated configuration from arrival through halt, the length, control, work head position and a contiguous window of at most $CK$ cells starting at the head determine the whole suffix by one fixed relation. Here $C$ is fixed. The decoding need not be efficient. The relation must be single-valued on the observations used. We even allow the observed width to be a variable part of the record and the designation to depend on the input without an observable flag. Write $T$ for moves strictly after arrival through that configuration.

### Sparse changes with room for a whole local substitution

Divide the suffix into $Z$ successive windows with endpoints $`\lfloor iB/Z\rfloor`$ for $`0\le i\le Z`$. Independently in each window choose a uniform position to flip, independently of $U$. Write $E$ for the choices and $`X=Y\oplus 1_E`$. This law is fixed before the machine. Even conditional on any seed, every choice has probability at most

```math
 (\lfloor B/Z\rfloor)^{-Z}\le 2^{-3K/4}, \qquad (1)
```

since $`\log(B/Z)=(1-\mu)n-O(\log n)`$. Initially take $`m=n^2`$. Say $X$ is robust if **every** suffix changing at most $m$ of its letters gives a NO after $F$. The padded gate list bounds the catalogue of full YES tables by

```math
 (n+S+2)(3(n+S+2)^2)^S\le 2^{8Z}
```

at large lengths. Thus for each seed, since its distinct choices $E$ give distinct suffixes,

```math
 \Pr[\text{failure of robustness}\mid U]
 \le 2^{8Z}(m+1)B^m 2^{-3K/4}\le 2^{-K/2}. \qquad (2)
```

On the robust event the whole radius $m$ is covered by the recovery hypothesis. Its members are nonzero because the all-zero table is YES. They differ from $Y$ in at most $`Z+m\le33Z`$ positions. Even a local change that undoes $m$ of our flips leaves a changed position in at least $Z-m$ different windows.

## Localization lemma

Set $`\rho=1/(2^{14}g)`$. Except on joint mass $`2^{-\Omega(m)}`$, the draw is robust and at least one of these statements holds.

1. Every interval of at most $`\rho B`$ work sites accounts for fewer than $B/8$ suffix advances, charged to the departure cell.
2. There are at least $`2^{m/2}`$ distinct suffixes within distance $m$ of $X$, including $X$, with the **same complete arrival configuration** as $X$. The changes lie in one common union of a bounded number of input intervals of total length $m$. All these suffixes yield genuine NO instances.

Here and below the constants can depend on the machine, cap and fixed exponent. This lemma does not use a recovery procedure during the read.

### A short portion of one tile's history

Let $`w=\lfloor m/(64g)\rfloor\ge m/(128g)`$ for sufficiently large lengths. Tile the work line at spacing $w$. For one shift the read makes at most $`AB/w`$ crossings, since each unit move crosses exactly one of the $w$ shifted grids. If statement 1 fails, at most $`\rho B/w+2\le B/(128m)+2`$ tiles cover a witnessing interval. Within each of these tiles list its suffix advances in chronological order. Split this local list into groups of exactly $m$, dropping the remainder on each tile. There are at least

```math
 J\ge B/(8m)-B/(128m)-2\ge B/(10m)
```

complete groups altogether.

Use all visits to a tile from the first through the last counted advance in a group, truncating the first and last visits at these transitions. This means a consecutive portion of the tile's own history. A visit consists of successive transitions departing from that tile and includes an exit crossing when present. Include intervening visits with no advances. There are at most $`AB/w+1+J`$ visit pieces in the groups, since cutting a visit between successive groups on a tile adds at most one piece per cut. Consequently some group uses at most $`v=\lceil2048g(A+1)\rceil`$ pieces. All $m$ positions consumed in those pieces belong to the group. The set of positions is a union of at most $v$ input intervals, regardless of what happened on intervening visits to **other** tiles.

### Record and replay

For any such portion record the following.

* Specify the tile's location, the number and order of pieces and which endpoints are internal splits. At each entrance and exit give work position, state, input cursor and the currently held letter or marker. Include side and crossing flags. The input positions advanced in a piece are exactly the half-open range of its two cursors.
* Give the **entire tile** just before the first piece and just after the last piece. There are only two snapshots. A step entering from outside writes on the other side of the boundary.

All work offsets during the read are at most $AB$ from the cut head. The records have a fixed-width encoding padded to at most
```math
 2gw+O_{A,\mathcal M}(n)\le m/16 \qquad (3)
```
bits, using $v$ bounded and $`m=n^2`$. No elapsed time, post-marker behavior or other tape contents need to be encoded.

Suppose another occurrence gives the same record. In the first run replace just the $m$ letters of these cursor ranges by the corresponding letters of the second occurrence. Run the second occurrence's pieces in their recorded order, interleaved with the first run's unchanged parts. In each piece the entering state, head and tile contents are right. The first snapshot starts the induction and all updates to the tile between the two snapshots belong to its own pieces. At each exit the state and landing position agree and the tape outside the tile has received no write from the piece. The cursor and held letter agree at both ends. This includes a letter inspected in several visits before it is consumed, even a pause crossing back and forth. Thus reading the modified word really gives this assembled path. At the end of the last piece the second snapshot restores the tile for all subsequent reference visits. The entire configuration at arrival is unchanged.

This adapts the [local portion method](https://github.com/amcnamara/research-complexity/blob/76babb457651c8f3b1a77246760b320507ec2a05/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pins/transport.md#step-1-the-prehistory-cannot-concentrate-the-designated-advances). The count here needs a substitution on **one** tile with a controlled total number of changed letters. There is no appeal to an accepting continuation on the changed words.

### Many choices in any observed short record

For each possible record at this length consider the set of distinct strings on its $m$ specified positions over all eligible occurrences on robust draws. A single record fixes those positions. Call the record small if its set has size less than $`2^{m/2}`$. For fixed $E$ the probability of any one specified string is at most
```math
 2^{-m+d\binom{2v}{2}} .
```
Indeed each of its at most $v$ intervals has length at most $`m\lt Q`$ and meets at most two chunks. If intervals meet the same chunk, the positions used inside it are still distinct. Subtracting at most $d$ equal names for each pair of distinct chunks lower bounds the number of independent seed bits. Fixing the flips only changes the required values.

This probability bound is for fixed positions, before any conditioning on the read. A union bound using (3) gives probability at most $`2^{m/16+m/2-m+d\binom{2v}{2}}`$ of a small record occurring, uniformly for each $E$. The union covers all adaptive choices of location, visits and shift. Together with (2) it proves the lemma. Use one donor per different string in the record of the chosen group, always substituting into the same robust reference. The donors need not have its seed. The resulting words are all within the reference's radius $m$.

## Even an unmarked designation

If the second alternative occurs, determinism gives identical execution from arrival through halt. During the first $R$ work moves after arrival there are at most

```math
 (R+1)\,|\mathcal S|\,|\Gamma|\,(\lfloor CK\rfloor+1) \qquad (4)
```

different observations of the stated kind, with $`\mathcal S`$ the finite state set and $`\Gamma`$ the work alphabet. Between moves only the control and the scanned work cell can vary. The other cells are fixed for any specified width and the input is at its permanent marker. Even if designated at different times, distinct suffixes require different observations. Taking $`R=\lfloor 2^{m/3}\rfloor`$, (4) is less than half the class size eventually. Some genuine NO in this local family therefore has $`T\gt R`$, far more than $BK$. The run on $X$ also makes more than $R$ moves after arrival **through halt**, though its own designation could have occurred early.

If the designation and width are determined by the common marker configuration and subsequent trajectory, the second alternative is impossible. A unique signaled local output has this property.
