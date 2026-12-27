# When the constant can stay fixed

**Additional pair law for the same planted marginal.** Under the conventions of [the growing-list proof](joint.md), one law gives the full $`\Omega(BSL)`$ post-marker charge on both labels for any fixed decider with a cheap read and **little reuse of the same tape across successive input intervals**. A literal sequential copy, in either direction, passes this test even with arbitrary pauses and an unrestricted algorithm afterwards. There is a geometric alternative for arbitrary layouts. The final section tests why a different simple intersection rule loses its scale on actual folded reads.

## The alternative

Put $Z=SL$ and use the same $B,Q,d$ as in [joint.md](joint.md#quantifiers). Fix once for all

```math
H=Q\lfloor Q/(64d)\rfloor = \Theta_\mu(Z).
```

Split the fresh input into consecutive periods of $H$ letters with a possible last shorter one. Every period consists of full field chunks. Start and end each reading period at the advance cuts, before inspecting the next letter. Include the landing positions in the work spans.

Fix a decider and a positive integer cap multiplier $a$. Observe the YES read until marker arrival or $aB$ moves, with the read stop taking precedence. A truncated period includes the observed part only. Let $`I_j`$ be the interval of work cells visited in observed period $j$ and define

```math
R=\sum_j\left|I_j\cap\bigcup_{l\ne j} I_l\right| .
```

A cell used in three periods counts three times. The old common preparation is absent from this statistic. We charge the **entire actual preparation** in the run's total as in [the model](joint.md#quantifiers).

For one law fixed before a particular uniform machine, every fixed machine and $a$ have positive constants $`\epsilon,c`$ such that, for all large $n$ except on seed mass $`2^{-\Omega_\mu(Z)}`$, one of the following holds.

* $`R\gt\epsilon B`$ on the stopped YES read.
* $`P^+\ge aB`$ and $`P^-\ge aB`$.
* $`P^+=P^-\lt aB`$ and $`\min\{T^+,T^-\}\ge cBZ`$.

Each choice of a fixed real cap $A$ is served by an integer $`a\gt A`$. For $`P^+\le AB`$ and monotone work-head movement throughout that read, only the last alternative is available off the exceptional set. Indeed different periods can then meet only at endpoints and $`R\le 2\lceil B/H\rceil`$. The case of a stationary read also obeys this estimate. The same holds whenever $R=o(B)$ on the cheap paths considered. The real execution can keep the whole input.

The first alternative is a substantive restriction on geometry even for a head that changes direction inside periods. All overlaps here are measured in work cells. For any cell visited in $b$ periods with $`b\ge2`$, one has $`b\le 2(b-1)`$. Hence

```math
R \le 2\left(\sum_j |I_j|-\left|\bigcup_j I_j\right|\right)
\le 2\left(P_{\rm obs}+J-\left|\bigcup_j I_j\right|\right),
```

where $J$ is the number of observed periods and $`P_{\rm obs}`$ the observed moves. The first alternative consumes a linear surplus over walking the span once. Also, if we ignore intersections with earlier and later spans of fewer than $`\epsilon H/16`$ cells on each side per period, this removes at most $`2J\epsilon H/16`$ from the sum. A linear total of overlap remains in long stretches, with multiplicities. This does not yet give a superlinear time bill in this case.

## Giving each machine a fixed budget

Enumerate descriptions paired with positive integer cap multipliers. Pad with blanks or repeat entries so each fixed pair occurs at an index $i$ with $`a\le i`$ and at most $`2^i`$ states and work symbols after normalization. At length $N$ include eligible exact machines among indices $`1\le i\le n`$. As before the selection is only an existence argument. Choose a sufficiently large absolute constant $C$ for the record encoding and take

```math
\epsilon_i=\frac1{Ci^4},\qquad W_i=\lfloor\epsilon_i H\rfloor,\qquad
D_i=\lfloor\epsilon_i BW_i\rfloor .
```

Omit an index on this reference if $`R\gt\epsilon_i B`$. For each other index use the shifts, observed visits and stopping rule in [the first proof](joint.md#stop-each-reference-run), now with read limit $aB$, tile width $`W_i`$ and post-marker limit $`D_i`$. There are at most $`2aB/W_i`$ early and $`2D_i/W_i`$ later boundary crossings. The estimates hold jointly because each machine is free to use a different shift. Even the smallest width dominates any fixed polynomial in $n$.

The record unit is now **one input period**. For each included index split every tile's local reading history at the period cuts, with at most one nonempty portion for that tile and period. Keep the ports, move counts, tile and period descriptors. When a tile has visits in different periods, send a full snapshot at each local join to both incident portions. A join across a gap of many periods needs only the two snapshots. The contents are constant between those visits. It is harmless to count a landing in both periods. Give all later visits of each tile with reading work to the period with its final reading portion. Store that tile's post-marker move sum just once. Tiles used only after the marker remain on the reference. Give flags to ignore an index or skip an unread period, as appropriate.

Here is the bound on the total size of the snapshots. For period $j$ the earlier periods' spans together form an interval and so do the later ones, since successive periods meet. Use the empty set at either extreme. A tile meeting $`I_j`$ and the earlier interval is contained in the enlargement of their intersection by at most $`W_i`$ cells at each end. Indeed the intervals meet at their common cut, and a tile meeting both intervals meets their intersection. The same is true on the later side. All tiles shared by period $j$ thus occupy at most

```math
\left|I_j\cap\bigcup_{l\ne j}I_l\right|+4W_i
```

cells in total. Charge at most two snapshots on each such tile to its portion in this period. The total for this index costs at most $`2i(R+4JW_i)=O(i\epsilon_i B)`$ bits.

For reading, the number of visits and portions is $`O(J+1+aB/W_i)`$. Indeed one splits the actual walk once per period boundary and tile crossing. The later visits need $O(i)$ bits each apart from the tile headers, by the stationary marker. Even for tiles entered only later the total number of visits is at most $`1+2D_i/W_i`$. The cost of all joint records summed over periods is therefore

```math
O\left(\sum_{i=1}^n
 \big[n(1+\lceil B/H\rceil+iB/W_i)+ i(1+D_i/W_i)+i\epsilon_i B\big]
\right)
=o(B)+O(B/C).
```

Flags per index and period are included. The little-oh may depend on $C$, fixed before $n$. Counts, identities and offsets use bounded fields. Recording a sum per tile avoids multiplying every later crossing price by $n$.

### One supply for every retained index

Use complete periods only. For each index at a read stop, protect the period containing the exposed but unread letter if it exists. At most $n+1$ periods are lost including the short remainder. Also discard records longer than $H/16$. For large $C$ and then large $n$ at least $`B/(2H)`$ periods remain.

Any period's positions see at least $`H-d\binom{H/Q}2\ge 3H/4`$ different seed coordinates. A record includes the period index. The unconditional chance of any fixed pattern there is at most $`2^{-3H/4}`$. Summing over all binary records of length at most $H/16$ excludes probability at most $`2^{1-3H/16}`$ on which a remaining record has fewer than $`2^{H/2}`$ possible patterns. This also prices the flags for omitted indices chosen after seeing the seed.

Use $`\lceil32 Z/H\rceil`$ distinct remaining periods. A matching donor for one period supplies **all** that period's reading actions in each retained machine that consumed the period. A stop earlier than this period is unaffected. Different periods can use different seeds. At every local tile join the snapshot agrees, including a join between two different donors. The marker contents of a tile with replaced final portion are followed by that donor's later visits. All other contents and later visits can stay on the reference. The port replay and both move counts are exactly as in [the exchange rule](joint.md#exchange-rule). In particular a pause on a held letter from the next period has the recorded boundary letter. A true accepting halt below its required post-marker budget would accept every mixture. There are at least $`2^{16Z}`$ words at distance at most $33Z$, against a catalogue of size at most $`2^{8Z}`$. Select one genuine NO by a fixed order with the same exceptional fallback as before. This proves the alternative. For each fixed $i$ we have $`D_i=\Omega_{i,\mu}(BZ)`$.

Thus the two laws can also be used in a single fair mixture. All machines have the near-scale guarantee on one common half up to a vanishing exception. The other common half gives the full alternative above. The YES marginal is unchanged in either half. This mixture splits by **two proof regimes** and has no machine-specific selection weights.

## Why one donor per large interval can be too restrictive

Here is a quantitative obstruction for the **whole-tile rule** in [joint.md](joint.md#side-inputs-of-different-machines). It applies to matching whole read histories with one planted donor per input interval, at arbitrary tile widths and shifts. For a given interval the other inputs consumed by those tiles must agree with the reference. It also applies if we impose just these weaker symbol equalities.

* Whenever an advance position is changed, a donating cell supplies it from the new planted seed. Require **all the advance cells of the interval** to use that same seed, including at positions left unchanged.
* Outside the interval every other input advance using one of these cells must see the original bit. Intervals are tested separately against the original reference, with the option to combine the changes afterwards.

These requirements follow, for instance, if one whole tile contains the interval and all its reading visits use a matching witness. They also hold when several whole tiles covering it use one common witness with the same consumed positions on those tiles. For that multi-tile interpretation the advance sets must refer to the cells of the **reference** trajectory. A visit replay can move differently inside a tile, but still supplies all letters consumed by that tile, which include the indicated positions.

For each fixed integer $`k\ge 1`$ there are two fixed ordinary full-domain deciders such that, at every sufficiently large $n$, one of them has the following reading layout on **every** suffix. Each uses fewer than $2B$ moves in its relevant fresh read. Put

```math
w=Q^2/2^k,\qquad M=2^{k+25},\qquad b=M Q^2 .
```

Divide the suffix into aligned slabs of length $b$, with $b$ dividing $B$ eventually and $`b\gt 33Z`$. Each slab uses its own strip of $w$ work cells. Write its consecutive runs of $w$ letters onto successive tracks of this strip, always left to right and returning to the start in between. The number of tracks $`b/w=M2^k`$ is a machine constant. Each input position corresponds to one cell of the strip in the same cyclic order.

In any slab each field seed coordinate appearing there occurs at least $M$ times. Indeed, fix the low argument $x$. The free high-address bits of the slab give $`\log_2 M+\log_2 Q`$ variables. Evaluation at $x$ is an affine map of those binary bits into $`\log_2 Q`$ bits, since the padded coefficients depend linearly on the address and the evaluation uses fixed field multipliers. Each nonempty fiber has size at least $M$ by rank and nullity. This argument does not require a particular order of coefficient blocks.

Now take any interval of length $`l\le33 Z`$. It intersects at most two slabs. In a slab where the intersection has at least $w$ letters, it touches **every** strip cell. All the slab's other input positions must therefore match. Only coordinates with all their slab occurrences in the interval can vary. Their number is at most the intersection length divided by $M$. In a shorter intersection even counting every letter costs less than $w$. Thus the log number of possible interval patterns is at most $`l/M+2w`$. This bound uses the actual repeated data, even if tests of machine state and post-marker movement are dropped.

For at most $m$ intervals of total length at most $33Z$, the log of the product is consequently at most

```math
33Z/M+2mw . \qquad (2)
```

For every fixed $m$ this is an arbitrarily small fraction of $Z$ by taking $k$ large but fixed. Even selecting the intervals after seeing the input adds at most $`O(mn)=o(Z)`$ to the log for fixed $m$. In particular a common positive rate for a bounded number of such replacements over an increasing machine list is impossible. This defeats a direct constant-scale version of the product count. It does not exclude changes certified by different donors within one interval or a proof not based on this product. The size bound alone does not say whether any of these words are NO.

### Realizing the folded scan

To avoid a free length parameter, one machine targets even $n$, the other odd $n$. Treat the stream after its first letter as successive batches of lengths $1,2,4,8,\ldots$. A batch of length $`2^{j-1}`$ ends at total length $`2^j`$. In the batch **preceding** a targeted batch, store its letters by ordinary finite-tape bookkeeping. On its last letter, while holding the input, prepare blank tracks for the next batch with strip endpoints marked. Save this last letter first. Compute all parameters from the batch count and the fixed rational exponent, leaving the head at the first strip cell when advancing onto the target. For small lengths use ordinary storage. At the end of a targeted batch advance directly, with no next preparation until the new input symbol is seen. A marker is then already visible at the required cut. If more input remains, the next batch is an unrestricted preparation batch. Handle the finitely many initial cases separately.

Each targeted scan needs one right move per letter at most, and a return of $w-1$ moves between runs of the same slab. On the last letter of a run the machine can advance the input and hold the next letter while returning. A finite track counter and the endpoint marks suffice. Between slabs it just moves right. It writes each letter on a fresh data track and preserves earlier tracks. All preparation steps count. For example, retain the previous batches in disjoint segments and allocate the next segment of linear length with a counter on a scratch track. Scanning the whole used area a bounded number of times per allocated cell or stored letter and using polynomial work in the batch index on a separate counter suffices within $`O_{k,\mu}(N^3)`$ steps through $F$. No linear budget on $F$ is presumed. At a marker the decider can reconstruct the stream and perform an exhaustive exact test, paying for all of it through halt. A marker inside a batch can be handled using the current track and filled-cell tags on the partial copy. On lengths outside the input convention return the fixed malformed-input verdict.

The folding control restricts the choice of witness in an argument. Its final decision can be very expensive. A method could certify that machine's cost separately, without matching these records.
