# How much can one unlabelled transition hide?

**BARRIERS · retrospective candidate for the barrier obligation.** There is a family of total decisions where even the full matrices at every ordered cut, compatible from each end, and every transition label outside one level leave the optimal costs undetermined. One missing level can hide a factor $`\Theta(\sqrt m/\log m)`$ in binary gate count and $`\Theta(\sqrt m)`$ in one-work-tape movement. Here $m$ is proportional to input length. The same two decisions give both gaps. No intermediate answer is required.

More precisely, let $`m=b^2`$ for integers $`b\ge2`$, $`N=mb`$ and use binary logarithms. One can pay to expose individual orientations at the missing level. With $`0\le s\le N`$ such probes, the largest costs that the observations can force, up to constants, are

```math
\begin{aligned}
\text{gates} &\quad m+s/\log m,\\[0pt]
\text{work-head moves} &\quad m+s. \qquad (1)
\end{aligned}
```

For **every** transcript, one completion attains both upper bounds. For **one** sequence of decisions and **every** budget, disclosing the first $s$ entries in a fixed order forces both lower bounds on every completion. This includes $s=N$, where the decision is fully specified. The proof charges reuse and permits every fixed permutation of the physical input, even one selected after seeing the whole decision. The machine optimum concerns movement **after arbitrary common preparation**. The gates are nonuniform. The hard sequence comes from counting.

## Observation rule and costs

The initial test allowed full per-request tables up to separate data permutations. Before constructing the example I strengthened it to compatible prefix and suffix renamings, full ordered cuts and labelled projections. Here is the specific restricted group and the extra access analyzed below.

Use words of length $`n=5m+4b`$ in the public layout $I,J,y,K,L$ of lengths $`2m,2b,m,2b,2m`$. Mark the first bit of $y$ as the pivot. The observer knows all fields and physical cost rules.

1. Give every prefix versus suffix Boolean answer matrix. Permit one common tree automorphism on prefixes and one on reversed suffixes. Each may only toggle the pivot, only when it is present, by a fixed function of the two complete address fields on its own side. Shortening from the cut commutes with the renaming. At each cut take the product of these two maps. This is more restrictive than unrelated row and column permutations.
2. Also give the entire layered graph of residual functions in that order with both terminals distinguished. A state represents all prefixes having identical sets of accepting suffixes. Retain every edge label except at the transition consuming the pivot. Give the full answer table in $y$ for every setting of the four outer fields, up to the same left-address toggle. The data are equivalence classes. Revealing the renaming maps themselves would reveal additional information.
3. Give separately all **labelled counts** of each verdict conditional on fixing any set of coordinates that omits a payload bit, or omits both copies of one address field. This includes every set of at most $`m+1`$ coordinates. These counts have no anonymized names.
4. A probe can recover the orientation of the two pivot edges for one specified live prefix. Equivalently it can choose an address and learn the corresponding bit of the table below. Allow arbitrary adaptive choices and unrestricted computation. A universally valid conclusion must hold for all decisions consistent with what was observed. This rules out uncharged advice chosen from the unknown table. We even tell the observer that the decision belongs to the family below.

Use the same observations in both models. The cut order describes the observations. It does not constrain a circuit or limit the physical layouts among which the implementation may choose.

* Circuits decide the bit on every word, with binary AND and OR, unary NOT, paid constants, free input and output selection and free fan-out. Count each physical gate once. Arbitrary rewiring is allowed.
* A deterministic fixed finite control has a pausable one-way input with permanent end marker, and one two-way work tape with one head and a fixed finite alphabet. It sees the current symbols, writes its current cell and moves at most one cell per step. There is no clock, coordinate, reset or oracle. It may start in **any** state, head position and work contents depending on the decision and length parameter, common to all queries. Count actual work-head moves through halt, including moves after the end marker. The computation must halt with one exact bit. Require rejection of wrong lengths for this same preparation. A layout permutes the $n$ slots once for all queries. A malformed length is rejected in any order. For pointwise minima fix sufficiently large constant bounds on state and alphabet counts before varying $b$. The lower bounds apply to every such pair of bounds, with machine-dependent constants. A single finite control suffices for all upper bounds.

In each model take the minimum worst-case cost over all correct implementations of a completion. The strongest forced lower bound on a transcript is the minimum of that cost over its completions. The upper bounds below cover all transcripts even when the observer could choose which labels it probes. Only the observation procedure may complete unknown entries. An implementation of a given total decision must answer that actual decision everywhere.

## Family and equivalence

Take any binary $`m\times b`$ array $A$, with indices starting at zero. Require $I$ and $J$ to have exactly one set bit, at positions $`2i+\alpha`$ and $`2j+\beta`$ respectively, with $`\alpha,\beta\in\{0,1\}`$. Require $K$ to be $J$ reversed and $L$ to be $I$ reversed. Reject if any check fails. Otherwise accept exactly when

```math
\bigoplus_{a=0}^{m-1} y_a=A_{ij}\oplus\alpha\oplus\beta. \qquad (2)
```

Call this decision $`F_A`$. Compare it to $`F_0`$ for the all-zero array.

On the prefix tree flip the pivot by $`A_{ij}`$ decoded from $I,J$. On the other tree use the reversed copies in $K,L$. For invalid local addresses use zero. Each map is an involution. At any cut exactly one side contains the pivot and has that side's addresses. Invalid outer fields still force rejection. On valid fields the two possible toggles agree. Thus the maps identify all the matrices simultaneously. The prefix maps preserve row equality since each cut also has a column bijection. They induce a bijection on the residual states preserving both children with their labels outside the pivot and preserving the unordered pair there. The same left toggle identifies the full per-address tables.

For labelled counts, if a payload position is free, toggle **that** position instead. If one whole address and its reverse are free, pair the two signs of that address for each fixed base index. On valid settings exactly one sign passes for each payload, independently of $A$. Invalid settings contribute no positives. Subtract from the total for rejection counts. These are separate counts, with no common name for their summands. Conversely, fixing all $m$ payload bits and one specified 1 in each address tests any chosen entry by the positive count. This gives the exact first distinguishing projection size $`m+2`$ for any distinct pair.

After a valid $I,J$, the live state identifies that address by the required reversed copies. Its two pivot children differ, as the all-zero remaining payload and correct copies witness. Thus one orientation probe reads one array bit after undoing the signs. The four sign choices give redundant queries. The orientations on invalid addresses are irrelevant. Identifying an arbitrary array takes exactly $N$ probes, since the family has $`2^N`$ members. Distinguishing a **specified** different pair can take just one. Certifying a large optimum is the intermediate question in (1).

## A shared completion for arbitrary probes

Let $`S_i`$ be the probed base columns of row $i$, $`k_i=|S_i|`$ and $`\sum_i k_i\le s`$. Repeated probes can be dropped. This is a static retrieval problem in the sense of [Dietzfelbinger and Pagh, v1, Section 2](https://arxiv.org/pdf/0803.3693v1#page=5). The linear equations and circuit counting are classical. Here one choice of the completed array must permit both short movement on a line and cheap shared circuit operations.

**Prefix lengths in one matrix.** There is a binary word $D$ of length $`3b-1`$ and a coefficient string $`c_i`$ of length $`\ell_i\le2b`$ for each row such that

```math
\widehat A_{ij}=\bigoplus_{h=0}^{\ell_i-1} c_{ih}D_{j+h},\qquad
\widehat A_{ij}=A_{ij}\quad(j\in S_i),\qquad
\sum_i \ell_i\le s+4m. \qquad (3)
```

To see this, take independent fair bits for $D$ and form the binary Hankel matrix $`H_{jh}=D_{j+h}`$ with $b$ rows and $`2b`$ columns. For a nonempty subset of rows with largest index $v$, the XOR of the first $t$ columns of those rows is a uniform $t$-bit vector. At step $h$ the fresh bit $`D_{v+h}`$ determines the next parity given the earlier bits. A union bound over nonempty subsets of any fixed $k$ rows gives probability at most $`(2^k-1)2^{-t}`$ of failing full row rank on those columns.

For each $i$, use the smallest leading length of full rank on $`S_i`$, capping at $`2b`$ on failure. The expected excess over $`k_i`$ is at most $`\sum_{u\ge0}2^{-u}=2`$ by the tail bound at $`t=k_i+u`$ up to the cap. Empty sets need length zero. The whole matrix has full row rank with probability at least $`1-2^{-b}`$. Conditional on this event the expected **sum** of the nonnegative excesses is at most $`2m/(1-2^{-b})\le4m`$. Choose one such word with this bound. Every prescribed row system is now onto. Choose coefficients yielding its observed bits. This proves (3) without independent words for different rows. The completed decision produces exactly the transcript, by induction on probe choices.

**Gates.** Check the one-hot fields by tracking whether a 1 and whether a second 1 have occurred. Check the reversed copies, parity and signs in $O(m)$ gates. XORs cost a constant number of gates. From $J$ form the $b$ indicators of the base column. Compute all $`2b`$ bits $`D_{j+h}`$ in parallel as ORs of the appropriate indicators for $`O(b^2)=O(m)`$ gates. Divide those bits into consecutive chunks of width $`w=\lfloor\log_2 b\rfloor`$, shortening the last. Build every subset XOR in each chunk by adding one bit to an earlier subset. This costs $`O(\lceil 2b/w\rceil 2^w)=O(m)`$ gates including shared zero. Row $i$ selects and combines at most $`\lceil\ell_i/w\rceil`$ of these values. Gate the row results by the base row indicators and OR. The total is $`O(m+s/\log m)`$. All shared values are built once. Invalid addresses are rejected regardless of these auxiliary values.

**Motion.** Use one delimiter and $`\ell_i`$ coefficient cells per row in increasing order. Group consecutive records until their total length first reaches $b$, allowing a shorter final group. A group has at most $`3b`$ cells before its header. Give every group a header containing a copy of $D$, marking its first $b$ cells as the column positions. Use constant-size boundary marks. There are at most $`1+(s+5m)/b`$ groups, so the total length, including **all** copies, is $O(m+s)$. A constant number of tracks here means a fixed product alphabet under one head.

1. Sweep the records in order, consuming two bits of $I$ at each row delimiter. Store that pair there. Check the one-hot requirement and remember its sign. Return to the selected group by scanning for the selected delimiter.
2. At its first $b$ header cells consume two bits of $J$ per cell, storing the pairs, checking the one-hot condition and retaining the sign. Mark the selected header position $j$. With input paused, shuttle between the selected record and the successive header cells starting there. Use two movable marks for the next coefficient and header bit. Advance each by one after use and stop at the record boundary. The original address marks stay put. There are at most $`2b`$ products, each within $O(b)$ cells, and $`j+\ell_i-1\le3b-2`$ when nonempty. Compute the parity in the control. This costs $`O(b^2)=O(m)`$ moves on this run.
3. Rewind and take one payload bit per row delimiter, accumulating parity. Return to the selected header, check $K$ against the saved pairs in reverse cell and bit order, then start at the last row and check $L$ likewise. Check the marker and (2). A missing or surplus bit, invalid field or mismatch permits immediate rejection.

All searches outside the selected group use a constant number of full or partial sweeps. Inside the group the two marked sites can be found by rescanning from its boundary on each shuttle. These instructions use finite control without a length counter. They give $O(m+s)$ total moves and steps on well-sized queries. Preparation is free, including the choice of coefficients. No construction-time bound is being used.

## A single array forcing both prices at every budget

Order the base entries row by row. Choose their values independently and uniformly for the existence argument. For each $s$ consider the first $s$ values. We will lower-bound every implementation consistent with them, regardless of what it does on the other addresses within the family.

**Base costs.** Each payload bit is essential. A one-output binary DAG needs at least $`m-1`$ gates by expanding the output cone backwards, charging each distinct gate once. For motion, take any positive word. It has to reach the marker, since acceptance before then accepts some extension of wrong length. While stationary at one work position, the pair of control and scanned work symbol has at most $Qg$ possibilities for $Q$ states and alphabet size $g$. More than $Qg$ input advances within one stationary stretch repeat a pair at distinct input offsets. Take the configurations on **arrival** immediately after such advances, before any step on the new letter. A repeated pair there copies a nonempty string between arrivals, including pauses, with all work contents unchanged at the endpoints. This would accept a longer word. Hence with $T$ moves there are at most $`(T+1)Qg+T`$ advances, counting moving steps separately. The result is $`\Omega_{Q,g}(m)`$ even under rearrangement. This baseline uses rejection of wrong lengths. The large-table lower bound below only needs exactness at length $n$.

**Circuit counting.** On the query with signs zero, correct copies and zero payload, the verdict gives the complement of the corresponding entry. For $`u\le N`$ gates there are at most
```math
(u+1)(n+u+2)\big(5(n+u+2)^2\big)^u
```
ordered descriptions of circuits of size at most $u$, by listing gate types and predecessors and naming the output. This permits arbitrary access to the raw coordinates. For $`s\ge m`$, $`u=\lfloor c s/\log m\rfloor`$ and a sufficiently small absolute $c$, the log count is below $`s/2`$ eventually. Each description fixes all $s$ tested bits if correct. The failure probability for the proposed lower bound is at most $`2^{-s/2}`$.

**Travel, including layouts selected from the array.** For each of the $s$ addresses take two queries, with signs zero, correct copies, and payload zero or a single 1 at the pivot. Exactly one must be accepted. Let $R$ be an integer radius about the starting work position. For any fixed control table, initial state, local contents on the $`2R+1`$ cells, and layout of the tested input positions, list queries that accept without leaving this interval. The list is determined even with unbounded pauses. One may stop simulation on first exit or repetition of a complete local configuration with input position. An exterior choice cannot change any listed acceptance.

At most $`r=\lceil s/b\rceil`$ base rows and $b$ columns occur. All but $`2r+2b+1`$ slots are fixed zeros across these queries, accounting also for the duplicate addresses. Therefore the number of lists is at most
```math
Q g^{2R+1}\, n^{2r+2b+1} \qquad (4)
```
per transition table. This upper bound includes every fixed permutation, without needing to encode where one zero went among other zeros. The last factor costs $o(s)$ bits uniformly in $`m\le s\le N`$ because $`m=b^2`$.

Discard lists accepting both queries of any pair. Each remaining list of at least $`s/2`$ acceptances fixes at least $`s/2`$ specific independent entries. There is no extra choice of those entries. With $`R=\lfloor s/(32\log_2 g)\rfloor`$ for $`g\ge2`$, the log of (4) is eventually below $`s/4`$. Thus except with probability at most $`2^{-s/4}`$ per control, **more than half** of the $s$ required accepting queries leave that interval for every exact preparation and layout. Each of those runs pays at least $`R+1`$ moves. This counts actual displacement once on one run. No assumption about writing the answer, retrieving a row or returning to the starting point enters the proof.

The bounds sum to $`2^{-\Omega(m)}`$ over all $`m\le s\le N`$ for fixed state and alphabet bounds. To choose one array sequence against **every** fixed machine, include all controls with $`Q,g\le\lfloor\log_2 m\rfloor`$ for sufficiently large $m$. The log number of their transition tables is $`O((\log m)^2\log\log m)=o(m)`$, by listing the actions on each state and symbol pair including the input letter. The estimates still hold with an exponentially small total exception. Fix any surviving array at each length. For $s\lt m$ the base costs suffice. This proves (1). The choices could be made by finite enumeration using the truncated simulations. No efficient uniform construction of a hard family is claimed.

At $s=N$ one can strengthen the motion statement to the uniform distribution on **all positives**. Fix any two signs and any common values of the $`m-1`$ other payload bits, and vary just the pivot in each pair. Count at most $`n!`$ layouts and all $`4\cdot 2^{m-1}`$ such choices. Their joint log is $`O(m\log m)=o(N)`$, so the same union bound applies. Require this too when selecting the array. The resulting blocks of $N$ positives have equal size and cover the positives disjointly. On every block more than half leave the stated radius.

## Boundary of the method

For $`F_0`$ both optima are linear. For the selected $`F_A`$ they are $`\Theta(N/\log m)`$ gates and $`\Theta(N)`$ moves. Any sound lower bound from the unrefined data is capped by the linear control, even with all its small labelled projections. Probing $o(N)$ local orientations still cannot certify either full scale. An arbitrary global property of the orientations, a different family of cuts or access to the actual labelled decision table is outside this probe bound.

For example, reorder to expose $J,K$ together on one side of a cut and $I,y,L$ on the other. The nonempty rows are determined by columns of $A$ up to the sign. The zero array gives two distinct nonempty rows. A uniform array has all $b$ columns distinct up to complementation except with probability at most $`\binom b2 2^{1-m}`$, giving $`2b`$ such rows. Include this condition in the same selection. A single extra cut can distinguish this pair. No lower bound of the full scale follows just from having $`2b`$ rows. Physical reordering alone was already allowed in (4). A free request-indexed choice of layout would be a new advice channel.

A concrete test of witness removal uses the **same cheap decision** $`F_0`$. Ask additionally for the physical bit $`A_{ij}`$ on its positives. Even restricting to zero signs and zero payload now requires the full hard scales by the two description counts, reading the designated bit instead of the verdict. For travel, a short completed run on that input fixes the bit by its returned value. Use the same local list with returned bits. The upper constructions in (3) supply it. Discarding this output saves the entire gap. Equivalently a supplied computation could use the bit twice in cancelling XORs, or compute it once and share it. Its presence is never forced by $`F_0`$. With arbitrary **free external decoding** of several circuit outputs, one can instead expose binary address indices from the one-hot words with $O(m)$ gates and $O(\log m)$ bits. In a balanced OR tree, OR the right-child activities at each depth to obtain the corresponding index bit, padding by zeros. The sum of the level sizes is linear. A free table lookup then returns the witness. The physical bit and the free decoder have different prices.

This is a restriction on what a proof observes about the **task**. The [supplied-wire result](https://github.com/amcnamara/research-complexity/blob/0f8e761ee84675de94cf8b64d84a50d9cb20b12d/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-prune/pinning.md) and [actual-movement result](https://github.com/amcnamara/research-complexity/blob/0f8e761ee84675de94cf8b64d84a50d9cb20b12d/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse/separation.md) motivating it use other information. Neither is contradicted, and no inference about an unrestricted class problem follows.
