# Adding a correction to a running reader

**Restricted transfer.** Keep the exact [comparison](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md#exact-model-and-profile) and [local bound](local.md). Let $`m=2^a`$, $`w=a^2`$, $`k=\lfloor a/2\rfloor`$, $`c=a+1+w`$. Suppose $A,B$ agree in profile and all but at most $a$ named data columns. Given a linear-movement reader for $A$ satisfying the two conditions below, a fixed control for $B$ uses
```math
 O\big(m\kappa a^{3/4}(\log a)^4\big) \qquad (3)
```
work moves on every finite input. In particular the **optimum over all layouts** for $B$ is $`o(ma)`$ if one such source has $`\kappa=o(a^{1/4}/(\log a)^4)`$. The circuit hypotheses in the question can be retained. The conversion needs neither circuit.

* **Order.** All $`4m`$ row bits come first, then all $`4c`$ column bits, then the $m$ payload bits. Both copies of both signs are included in these totals. Column order can be arbitrary. For each of the $`2m`$ signed rows, consider the **earlier** of its two physical slots. In increasing order of those slots, require the underlying addresses to be in lexicographic order, two signs per address in either order. The later copies can be interleaved arbitrarily subject to being later. A common permutation of digit positions and complements in this address enumeration works too.
* **Distribution of requests before the hit.** Split the work line into intervals of $`L=2^{a-\lceil24\log_2 a\rceil}`$ cells for large $a$. Follow the source on zeros up to the request at the last of the earlier slots, inclusive. For each interval count the earlier slots whose **first request** occurs with work head there. Let $`\kappa`$ be the larger of one and the maximum of these counts divided by $L$. No condition is imposed on movements during pauses or on the number of visits to an individual cell. There is no restriction on the trajectory after the first one except the source cost.

The order condition can be realized by ordinary adjacent mirror pairs or separate front and mirror sweeps. The second condition measures a property of one run of the supplied implementation. Even inside an interval all $L$ requests could take place at one cell. The argument does not require that every linear implementation have these properties.

## Model and intent

In logical order the fields are $`I,J,y,K,L_{\rm row}`$. The signed selectors have lengths $`2m,2c`$, the payload length is $m$, and $`K,L_{\rm row}`$ must reverse $`J,I`$. Each selector has exactly one hit. With signed row $`(x,\alpha)`$ and column $`(z,\beta)`$ the verdict requires
```math
 \bigoplus_i y_i=B_z(x)\oplus\alpha\oplus\beta .
```
All other finite words reject. We preserve every observation including the named joint counts on digits and data, complements and doubled versions, the cut and residual identifications and the labelled counts and recovery bits. Only the joint base counts are used to obtain (1).

The source has fixed finite control, a pausable one-way input with permanent marker and one unit-step local read-write head with fixed finite alphabet. Count work moves through halt on **every** finite input, including wrong lengths. Initial state, position, contents and layout are free but common to all inputs at this size. The target shares these conventions and uses the same input permutation as the source, with a new fixed control for each fixed source control. Extra tracks have a constant alphabet and use the **same** head. All counters below are tape operations. There is no clock or coordinate readout.

The target supplies the source the actual stream with at most its last bit changed. On proper selectors this changes the payload parity by the XOR of the two table entries. The last physical payload bit can be used regardless of the pivot convention for comparing observations. This is an internal simulation. Wrong lengths or invalid selectors cannot be repaired by this change.

## Where to put the records

Index new source bit requests from zero, once per fresh bit, before supplying its value. Write $`J_*`$ for the last earlier row slot. The zero path through $`J_*`$ exists. An accepting word selects that signed row and has no preceding ones. In particular no prefix used here needs a promise about a machine run on an infinite word.

Take the blocks from (1) with $`b=\lceil60\log_2 a\rceil`$ and size $`h=2^{a-b}`$. Each block is contiguous in the **earlier-slot list**. In every work interval visited at those slots install a local copy of the block description. Also store the global block name and a list of the two earlier slot positions per address in that block. Storing positions literally would cost order $a$ per address. Use the increasing order to compress this list.

For a block call its span the number of physical input indices from its first through last earlier slot, inclusive. These spans are disjoint and sum to at most $`4m`$. Store the first position in binary and each positive gap $g$ by its binary expansion prefixed by its length in unary. For a span of length $s$ the cost is $`O(a+h\log(2+s/h))`$ by concavity of the logarithm. When $`s\le h a^2`$ this fits in (1). A very long span needs a separate accounting.

Here is the full accounting, also allowing long pauses. Call a block exceptional if the source makes at least $L$ moves between the first and last earlier requests of the block. There are $`O(m/L)`$ such blocks by the source bound. Even putting every exceptional block with a literal position list into every interval costs $`O((m/L)ha)=o(L)`$ cells **per interval**. Among other blocks touching an interval, all their earlier requests lie in that interval or its two neighbors. Consequently at most $`3\kappa L/(2h)`$ such blocks touch it. Over any $p$ of them their position lists cost
```math
 O\big(pa+ph\log(2+4m/(ph))\big)
 = O(\kappa L\log a).
```
For $`ph\ge L`$ use $`m/L=O(a^{24})`$. For $`0\lt ph\lt L`$ use monotonicity of $`u\log(2+4m/u)`$ for $`u\gt0`$ at $`u=L`$. The empty case costs zero. Hence the total space in any one interval, including correction records, is $`O(\kappa L R)`$ with $`R=a^{3/4}(\log a)^3`$.

Replace each source cell by a segment of $`D=\lceil C\kappa R\rceil`$ cells for a sufficiently large constant $C$. There is one distinguished site per segment for the source symbol. The other tracks across the entire expanded interval can hold the descriptions just counted. They also hold the directories below. Marks suffice for every boundary, including the two ends of an $`O(m)`$ source region with margin for the auxiliary work. The region can be prepared using the source cost bound, which also covers virtual trials on zeros. No bound has to be estimated during an input.

## Locating the first hit without carrying its address

A row index takes order $a$ bits. Carrying it across the expanded tape would lose (3). We show how to obtain it locally **once**, even if requests at a single site have very different ordinal numbers.

Divide the zero path into phases. A phase starting in interval $r$ continues while the head stays in intervals $`r-1,r,r+1`$. A move leaving this triple starts the next phase. Each completed phase uses at least $L$ moves. Thus the phase number has $`O(\log a)`$ bits. The wrapper can track it by incrementing on exits and keeping the relative interval in finite state using boundary marks. The first request following a move out is in the new phase. Count requests at the moment the fresh symbol is supplied, once even if the source subsequently pauses.

Put $`P=2^{\lceil32\log_2 a\rceil}`$. Carry the number of requests already supplied modulo $P$ and keep $`J_*\bmod P`$ available too. On the zero path through $`J_*`$, sample just before every request whose index is congruent to $`J_*`$ modulo $P$. Include $`J_*`$ itself. Store for each sample its phase number, index and a short code for its local configuration. For each phase ending before the final sample store the exact number of supplied bits at its exit. Each source interval gets the entire directory. It costs
```math
 O\big((1+m/P+m/L)a\big)=o(L)
```
cells per interval.

**Separating the samples.** At two distinct sample requests in one phase the state, head location and entire triple of work intervals cannot agree. The exterior has not been touched during the phase. If the configurations agreed, a suffix completing the later prefix to an accepting word would also work from the earlier one, contradicting exact length. There is such a suffix even at $`J_*`$, and the requests have not yet been supplied their bits.

Encode the triple with the head location and state marked, in a constant number of bits per source cell, as a binary string $u$ of length $`F=O(L)`$. For $`s=5a`$ choose a fixed string $v$ of length $`F+s-1`$ and use the $s$ parities
```math
 \sigma_j(u)=\bigoplus_{i=0}^{F-1} u_i v_{i+j},\qquad 0\le j\lt s. \qquad (4)
```
For any two different strings the probability of equality of all these bits under independent fair $v$ is $`2^{-s}`$. At the largest position of disagreement, successive equations determine successive fresh bits of $v$ given the earlier bits. There are fewer than $`(4m)^2`$ pairs to consider. Choose one $v$ separating all distinct samples in the same phase, by a union bound. Only these comparisons are required. The preparation can supply the aligned copies for the three possible roles of an interval, with the extra $s$ bits at the end. A constant number of tracks suffices. This argument chooses a deterministic tape valid simultaneously for all words.

**Recover the ordinal.** At the first actual one, just before supplying it to the source, pause the input and mark the work site. All preceding bits were zero. Save the simulated state and make a scratch copy of the triple on parallel tracks. Continue the scratch execution on zeros up to the first of the following events, testing the sample condition also at the initial request.

1. The next unsupplied request has the sample residue. Compute (4) on the scratch configuration and find the directory entry for its phase and code. Take its index.
2. The scratch head exits the triple. Take the stored count at this phase exit, including all requests supplied before the exit.

Subtract the number of fresh zero bits supplied on the scratch execution. This number is less than $P$ since the next sample residue would stop the trial. On a structurally valid input the resulting value is exactly the ordinal of the first one. Indeed it is at most $`J_*`$ at the start of the trial and the next sample is at most $`J_*`$ as well. If an exit intervenes, it is the exit on the prepared path. No assumption on whether the actual word should be accepted has been used.

Use this ordinal in the installed position lists of the marked interval. The matching address can be found by scanning the ordered blocks with a local running sum of the gaps and counting paired earlier slots. Keep it in that interval, including a mark for the block. The sign is unnecessary for an XOR. Restore the suspended work site and state. Neither the real input nor the principal source tape has advanced during the trial.

**Cost of the trial.** The zero simulation until the event makes at most the source movement bound since all its prefixes have finite zero completions. There is just one such trial. Copying the triple and computing (4) cost $`O(a^2 L D)`$ moves. One can sweep for each parity and shift the seed by one bit on scratch between sweeps, with a bounded carry for the constant number of bits per cell. Compare the resulting local code against all directory records one bit at a time, marking failed records. A moving register of $`O(a)`$ bits suffices during the local gap scan. Moving it by one physical site is a sweep and return of its length. Each encoded gap has length $`O(a)`$, so one can even copy and add it by repeated shuttles of length $`O(a)`$ at the current record. These scans, directory extraction and the block lookup in (1) cost at most $`O(a^8 L D)`$ moves together. No per-record trip to the start of a long list is used.

On a malformed input a first one after $`J_*`$ can miss the directory or give an irrelevant match. Use zero correction if a trial halts, a lookup fails or a count is inconsistent. All the searches have marked ends. The trial is a continuation of an actual blank prefix, hence also on a malformed word it must stop by the next congruent request, a phase exit or a source halt. Infinite work before that bounded number of requests would contradict halting on a finite zero extension. This gives the same cost bound.

## Delivering the right last bit

The wrapper keeps one bit of lookahead. For each source request for an input bit, hold the current bit and read one place ahead to see if the current bit is last. A paused source continues to see its supplied symbol. Reject empty input. Supply the marker permanently once there are no bits left. Until the last bit, supply the actual input unchanged.

On proper selectors, the third one is the first column hit. Its ordinal modulo $P$ identifies its position in the column part, since this part starts at $`4m`$ and has length $`4c\lt P`$. Save that residue with the small registers. At the last bit, mark the paused head site, visit the interval marked at the first hit and look up the column name using the residue. A local directory of polynomial length suffices for this map. Read the XOR at the saved row and column by (1), or zero on the other columns. Return with one bit, XOR it into the held bit and continue the source through halt, requiring an actual marker before accepting. On failed lookups or missing markers for work sites take the correction to be zero. One may simply record success of the row lookup in finite control, so there is no unbounded search for a missing work mark. To return to a marked site, sweep between the two prepared end flags.

On a word of the right length with proper selectors and copies the correction is ready, since the first and third ones precede the last payload bit. If execution reaches that bit then the simulated source sees exactly the required parity adjustment. Early rejection cannot lose a positive, since its prefix agrees with an accepting source word up to the adjustment. A wrong-length word still has wrong length after any such adjustment. At the right length changing the last bit cannot change selector or copy validity. Hence a false match in the directory on any invalid word cannot create an acceptance. The argument never deduces validity from a source rejection.

For the cost on arbitrary lengths, reject if more than a fixed $`Qg+1`$ fresh bits are supplied without an intervening **source** work move, where $Q$ counts source states and $g$ source work symbols. Among that many requests with a stationary work head, two pre-read states with their local symbols would coincide. All other work symbols agree. Repeating the intervening positive-length input segment would contradict exact length on any accepting source run. This is the [stationary argument](https://github.com/amcnamara/research-complexity/blob/371839b4e7835ecc85c5ae3eebe6d137b396c701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-live-copy/transfer.md) applied to the virtual input. The wrapper does not need to repeat. Thus there are $`O(m)`$ fresh supplies, regardless of physical input length. Ordinary stationary source steps without a fresh supply need no auxiliary head moves. All source prefixes extend to finite words, and the main simulation is on a single finite word if it runs to completion. Source halting and the bounded trial and sweeps give halting of the wrapper.

The registers carried throughout hold a constant number of quantities with $`O(\log a)`$ bits each, including the phase, residue and column position. Each work displacement traverses $`O(D)`$ physical sites and shifts the registers by sweeps of length $`O(\log a)`$ per site. Updates such as increment, copy and comparison can use $`O((\log a)^2)`$ motion per fresh request or boundary crossing. Boundary detection uses the marks on the source track. The return trips with a residue cost $`O(mD\log a)`$ as well. The local term $`O(a^8 L D)`$ is smaller. This proves (3). All parameter lengths and finite lists can be marked in preparation. Finitely many small sizes can use literal tables with adjusted constants.

## What the restriction buys

For $`\kappa=O(1)`$ (3) is $`O(m a^{3/4}(\log a)^4)`$. Thus a proposed pair with an $`\Omega(ma)`$ optimum for the target must prevent every such dispersed linear source, even one whose behavior after the first hit is completely irregular. The source may implement the common columns in any way. No storage of their $`m(a^2-a)`$ potential entries is needed.

The condition on the source is genuine. A binary countdown can read the whole initial row field while making every request in a region of polynomial length. That implementation can have $`\kappa`$ of order $`m/L`$ even though it pays only linear movement. The joint code still exists in this case. Replicating the whole code at the one busy interval would no longer give the bound sought. Failure for that schedule leaves open whether another source schedule works or whether there is a different conversion. There is no assertion that a small gate count or a cheap optimum in an arbitrary layout implies either condition.
