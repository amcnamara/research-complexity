# Local information at the first row hit

This is a necessary condition on **every** exact implementation in the [signed model](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md#exact-model-and-profile). It localizes the [earlier recovery by physical probes](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md#what-a-short-part-of-the-tape-determines) to a region of the work tape visited at a specified event. The starting head can be anywhere. Visits to both exterior half-tapes, even during input, are allowed. The description will give information bounds only. Its decoding time is unrestricted.

Let $`m=2^a`$, $`w=a^2`$, $`c=a+1+w`$, $`N=5m+4c`$. The input has a pair of physical slots for each signed row and each signed column, with a further $m$ payload slots, all permuted arbitrarily. Acceptance requires length $N$, one complete row pair $`(x,\alpha)`$ and one complete column pair $`(z,\beta)`$ set, all remaining selectors zero and payload parity $`B_z(x)\oplus\alpha\oplus\beta`$. In particular every accepted word of weight four consists of just these pairs. Each row and base column has a unique positive at each fixed row sign and payload zero. Its column sign gives the entry after adding the row sign modulo two.

Take fixed deterministic control with $Q$ states, one pausable one-way input with permanent marker and one two-way locally writable tape of alphabet size $g$. Require an exact decision on every finite input, common initial preparation and the work cost through halt. Count a boundary crossing for each unit work move across that boundary. Use write before motion and a terminal state to represent a halt on a move.

## Exact recovery in a window

For a finite work interval $I$ and budget $`s\ge0`$ let $`\mathcal P(I,s)`$ be the set of four-position tuples of accepted words of weight four on which

* the work head lies in $I$ **on first arrival** at the earlier of the two row ones, before the symbol is used, and
* the entire run crosses the two boundaries of $I$ at most $s$ times in total.

Use zero-based physical input positions in increasing order. The following bound includes arbitrarily many stationary pauses and arbitrary changes to work symbols. For some absolute constant $C$, a description of length at most
```math
 \lceil |I|\log_2 g\rceil+O(\log_2(2+|I|))+
 \mathrm{poly}(a,Q,g,s)\big(C(Q+2)\big)^{Cs+C} \qquad (1)
```
bits recovers **exactly** $`\mathcal P(I,s)`$, plus the positions of all signed columns with their names. No row order, row matching, payload mask or exterior tape is given to the decoder. Take $`Q,g\ge2`$ by padding.

The proof uses a marked event and a count vector. The [unary-tail argument](https://github.com/amcnamara/research-complexity/blob/b681e04a050a302e7a4c9d8df8ec89e16e7f1d24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-profile-access/tail.md#exact-length-permits-erasing-the-count) only needed to know that the exterior visits could be realized. Here the output includes the positions of the ones. Two exterior histories with the same state transitions can have different counts.

### Recording the exterior

Separate a computation into visits to $I$ and to its complement, retaining the persistent tape on each side between visits. The exterior consists of the two disjoint rays treated together. A crossing step belongs to the departing side. Its entry state and input symbol on the receiving side are recorded. Include a flag for a fresh symbol, so a held one produces only one marked arrival, even if several crossings intervene. An arrival on a crossing belongs to the receiving side. If the initial state is outside $I$, the exterior owns its initial visit. If inside, print its offset. The offset costs $`O(\log(2+|I|))`$ bits, including a length field for the interval.

For the positions before the first marker, count one unit per fresh arrival of a bit, including the initial one. Never count a repeated marker. An accepting path has to inspect the marker or it accepts an extension. Partition this count into five categories, the zeros before the first one, between successive ones and after the fourth one. The ones themselves always occupy four positions and are not included in these five counts. Equivalently use a constant-size automaton which stores the number of ones seen, rejects a fifth and requires four upon reaching the marker. Its state travels at crossings. We additionally designate one of the four fresh ones as the earlier row hit. The designation in the recording is from the actual positive, including which visit contains the hit. A finite trace specifies the initial and terminal sides, the successive edges crossed and their directions, entry states and symbols, fresh flags, automaton states, and this designation. Record the signed column name in the key as well. The number of keys has the form of the last term of (1). In particular we do not include a physical input position at each crossing.

For each key used by an actual member of $`\mathcal P(I,s)`$, keep the distinct five-vectors of exterior zero counts, summed by category across **all** its exterior visits. Use only vectors actually realized with that key. Each costs $`O(\log N)`$ bits. Print no vectors for unused keys.

### Why each list is short

Fix such a key and a witnessing interior. Any recorded exterior for this key can be spliced with that same interior. Crossings restore exactly the entry state, symbol, freshness and phase required by the next visit. Within each part every earlier write is preserved. A pause keeps the same symbol even across a crossing. When the input advances, concatenate the actual successive symbols in order and respect the permanent marker. There is no position test. This constructs a single finite accepted input of weight four. Its zero counts are the componentwise sum of the two count vectors. Exact rejection forces its length to be $N$.

We also need the **position** of the designated one to stay fixed. The signed column in the key determines a physical dummy input of length $N$ with just that column pair and no row or payload ones. Every witnessing run follows this very same path up to its first row one, before using the bit there. In particular all its exterior visits **before** the designated interior visit are a fixed initial list of exterior visits of that path. The number of these visits is specified in the key. Their fresh arrivals and zero counts agree. This is true even if a crossing delivers the first row one, since the crossing itself uses only the preceding symbol. The current interior visit then supplies the same prefix up to and including the designated one. Hence the spliced word has precisely the same first row hit, at the same physical position.

That hit pins the entire signed row and its mate. An accepted weight-four word containing it has at most $`2c`$ possible completions, one for each signed column. The spliced column need not equal the one in the key. Distinct exterior count vectors give distinct total zero vectors against our fixed interior, hence distinct words. There are at most $`2c`$ recorded vectors per key. Only this polynomial loss is needed.

### Decoding

Print the machine, the initial state, the initial interior contents, the relative start information, the named column pairs and the lists above. For each key enumerate possible interior histories with that trace by finite reachability. Let fresh bits vary, maintaining pauses, phases and the marker, remembering which one is designated and bounding each interior zero count by $N$. The tape is finite inside, and crossing states supply all returns. Even on a fictitious description, reachability terminates. For each successful interior and each listed vector, add the counts. Require total length $N$, the printed signed column pair from the key and designation of the earlier of the two remaining ones. Emit the corresponding four positions.

Every desired word has its own witnesses. Conversely any emitted tuple is accepted by splicing the interior with an actual exterior realizing its vector. An output at a printed column slot other than the given pair would violate exact acceptance. The other two ones must therefore be a matched signed row pair. The trace puts the earlier of them in $I$ with at most $s$ crossings. This proves both inclusions. The start information when outside specifies just which ray. Its actual exterior offset is already accounted for by the realizable exterior lists.

## Simultaneous consequence

Fix a bound $T$ on through-halt movement and a width $L$. Partition the work line periodically into length-$L$ intervals with a uniformly shifted origin. For a fixed positive the mean number of crossings of all partition boundaries is at most $`T/L`$ by linearity, since each unit edge belongs to one of the $L$ shifts. The interval containing its first row hit has no more crossings than this total. Consequently some shift puts all but a fraction
```math
 \frac{T}{L(s+1)} \qquad (2)
```
of the weight-four positives in the union of the recovered sets. The same averaging works for any distribution on positives fixed before the shift. All first row hits lie within radius $T$ of the common origin, so at most $`2+2T/L`$ intervals are needed. The individual lists report the physical row pair as well as its answer for the given signed column. There is no layout-dependent permutation term in (1).

For fixed control and $`T\le ma^2`$, choose $`s=\lfloor\epsilon a\rfloor`$ with $`\epsilon\gt0`$ sufficiently small depending only on the control. Then (1) costs $`L\log_2 g+o(m/a^D)`$ for any fixed $D$ and $`1\le L\le ma^2`$. Taking $`L=\lceil T/(\eta(s+1))\rceil`$ for any fixed $`0\lt\eta\lt1`$ loses at most an $`\eta`$ fraction. Thus at the proposed scale $`T=O(m(\log a)^d)`$ for fixed $d$, the physical test tuples admit descriptions of this type with windows of order $`m(\log a)^d/a`$. The window statement does not give a fast algorithm for these descriptions or a guarantee for every entry at one fixed shift.

### Order along the input

The spatial labels have another constraint. Fix a signed column, and consider the earlier physical row positions on positives for that signed column. Each first hit follows the column-only dummy path up to that arrival. The interval indices of these hits in increasing input order form a subsequence of the corresponding dummy walk. For a random shift their total variation is at most $`T/L`$ in expectation. This follows by summing over dummy moves, even if the dummy halts early after the last required arrival. One can bound the **sum** over all signed columns and the lost fraction simultaneously by twice their respective expectations for one shift, by averaging the sum of the normalized quantities (omit zero terms). This constrains the physical ordering common to all columns. It does not assume the target retains a prescribed permutation.
