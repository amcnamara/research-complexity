# What does a one-bit oracle reply save in work-head motion?

**Claim.** For a deterministic exact decision by sequential, erased, write-only queries, even unrestricted use of negative answers does not require paying for a catalogue of negative words. Small total log size of the **positive sets**, counting a query each time it is issued, suffices for the same $`\Omega(NS)`$ final-quarter movement obstruction as for a single short-image output. The negative answer still requires a condition at a splice. The useful local condition concerns the positive words that agree with the scattered coordinates supplied by one donor.

## Input, oracle and costs

Fix rational $`1/2\lt\mu\lt1`$, $`N=2^n`$, $`S=\lfloor N^\mu\rfloor`$. All logs are binary. Let $`Y_j(u)`$ be the truth tables in increasing binary address order computed by at most $`u`$ gates. Binary AND and OR and unary NOT cost one each, with free input and constant wires, free output choice and unbounded fan-out. Put $`A=Y_n(S)`$. The machine decides $`A`$ on **every** raw table with one final bit. No length header or reset is needed.

Use a fixed finite state set of size $`q`$, a pausable one-way read-only input with permanent end marker, and one initially blank two-way work tape of alphabet size $`a\ge2`$. At each transition read the current input and work symbols, write the old work cell, move at most one work cell, and advance or pause the input. Use one additional invisible buffer. A transition may append a bit, submit the pending word for one bit of reply and erase it, or do neither. A reply may determine the transition's update. Nothing reads back the pending string or its length. There is only one unfinished query at a time. A fixed bounded number of writes per instruction can be expanded at constant cost. A query starts with its first bit and the last one can finish after the input ends. An unused final partial word can be submitted with both answers taking the same transition. A silent scan can consume any unread input after deciding with no extra work moves.

For each length $`M`$ fix a set $`B_M\subseteq\{0,1\}^M`$. The oracle returns its membership bit. The principal example is $`M=2^m`$, $`B_M=Y_m(s_m)`$ with a fixed integer schedule. Other lengths may have a fixed rejecting answer. This is one stateless oracle. Call numbers, history or private length information are not extra arguments. Adaptive choices of words and lengths are allowed. Any threshold field sent as data must be included in the length and the appropriate positive catalogue.

A run of $`R`$ queries of lengths $`M_i`$ has actual elapsed time at least $`R+\sum_i M_i`$ under the unit convention, and at least its work-head displacements. We never add overlapping charges without justification. Initially suppose every submitted length is at most $`N^C`$ for some fixed $`C`$. **There is no bound on the number of rounds** beyond halting. In fact we need the length cap only on the paths being counted, with correctness on all paths of the actual oracle. A longer query already costs its length. No upper bound on the running time of an assembled path will be assumed.

## The source and the event

Take $`L=N/4`$. Use the common prefix $`fff`$ and variable last quarter $`z`$ from [the previous cut construction](../tape-scale-stream/cut.md) and [row source](../tape-scale-stream/travel.md), both at `f8d6801feb03ac658231f08659784d708477d615`. Fix $`0\lt\delta\le1/3`$ and $`U=\lfloor\delta S\rfloor`$. Any one of the indicated $`f`$ works, or just take $`f=0^L`$. Each $`z`$ is in $`Y_{n-2}(U)`$, so every donor is YES by a five-gate selector on the two high address bits. The law of $`z`$ is uniform on any fixed set of at most $`J_0=\Theta_{\mu,\delta}(S)`$ rows of width $`b=2^{\lceil\log n\rceil}`$. In particular the law precedes the reduction. The seed count includes multiplicities.

For precision, the row source uses $`t=\lfloor\sqrt{\mu U/2^{18}}\rfloor`$, $`J_0=t^2`$, polynomial evaluation on distinct field row arguments and the matrix circuit from [Thistlethwaite, source paragraph](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L215-L243) as adapted in the previous proof. It uses [Ballet et al., Corollary 8.10](https://arxiv.org/pdf/1906.07456v2#page=31) as an external asymptotic bilinear rank bound. The elementary alternative in the previous proof has $`J_0 b=\Theta(S)`$ instead of $`\Theta(Sn)`$. In either case $`b\le2n`$. Circuit counting gives $`\log |A|=O(Sn)=o(L)`$.

Cut just before inspecting the first bit of $`z`$. Determinism gives the same state, work head, entire old tape and unfinished query prefix for every continuation. The machine may have used arbitrary time and tape before this cut. Let $`D`$ count **unit work displacements from here until halt**, including returns and post-marker motion. For the following finite argument restrict to $`D\le N^2`$. Choose

```math
k=\lfloor J_0 b/4\rfloor,\qquad
g=\lceil\log a\rceil,\qquad W=\lfloor k/(16g)\rfloor,\qquad
d=\lfloor k/16\rfloor .
```

Use sufficiently large lengths, so $`1\le W\le k\le L`$. We define a nonnegative query charge $`H`$ below. For a constant $`F=O_{q,C}(n)`$ specified by the record fields, the following event has probability at most $`2^{-d}`$ under the original source law.

```math
D\le N^2,\quad
\log |A|+F(1+D/W+L/k)+2gWL/k+(1+L/k)d+H\lt L . \qquad (1)
```

Include the query length cap in the event if it is not global. The quantities $`D`$ and $`H`$ belong to the **same run**. This statement permits data-dependent numbers and lengths of queries.

## Group visits as in the single-output proof

Use a shift of the width-$`W`$ tiling of the work tape with at most $`D/W`$ crossings. Each displacement crosses for one shift. Break ties by the least shift. Assign a step to the slab of its old head position. In the local order of each slab split just after each $`k`$-th consumption of a bit there. A piece is one resulting subsequence, possibly disconnected in time. A visit is a maximal consecutive interval of steps of the same piece, including any stationary or post-marker steps. Put whole pieces in first-visit order into packets, closing a packet once it reaches $`k`$ consumptions, keeping any remainder. Each packet has at most $`2k`$ consumptions. Write $`V`$ for the visit count and $`P`$ for the packet count. Then

```math
V\le1+D/W+L/k,\qquad P\le1+L/k.
```

For each packet record its visits in order. Record slab, shift, piece number, entry and exit states, relative work heads, input cursors and **current symbols**, and flags for adjacent piece snapshots and record termination. Use the slab contents after an earlier piece and before its successor as a snapshot in both pieces. The total number of snapshot copies is at most $`2L/k`$. The first visit in a slab uses its common starting contents. There are no times in the code. A packet fixes its consumed positions $`J`$ as the union of half-open input cursor intervals.

## What crosses a visit boundary?

An empty buffer at a boundary needs one flag. Otherwise record the name of the still unfinished query, its current bit count and its eventual total length. Name the cut's initially unfinished query zero, if present. Every other query that straddles a boundary is named by the ordinal of the visit that wrote its first bit. At most one such new query leaves a visit. Also record the ordinal of this visit. If a pending query on entry gets a reply in this visit, record **that bit**. The name on exit then differs or the buffer is empty. If the same name persists, there was no submission in between.

There is no need to report the number or contents of queries completed entirely within one visit. Starting at the empty buffer, each can use its donor's own word and actual reply. Even a very long sequence of these queries between two boundary events has no external state. The common oracle cannot see a changed absolute query ordinal.

For every named query $`i`$, the entry and exit fields determine all positions written in this visit for that query.

* When the name persists, these are the positions from the entry count up to, but excluding, the exit count.
* When the old name ends, take the interval from its entry count to its total length. This may be empty if submission was delayed.
* For a new name on exit, take its initial positions up to the exit count. The old and new cases may both occur in a single visit.

For packet $`p`$ let $`U_{ip}`$ be the union of its intervals for $`i`$. These sets can be scattered across the query. Across packets they partition the post-cut positions of that query. The remaining initial positions are common to every donor. The boundary data determine each $`U_{ip}`$ locally, even if other visits come from donors with different numbers of rounds.

For a nonempty $`U=U_{ip}`$, let $`\pi_U`$ project onto these coordinates in increasing order and put $`C_U=\pi_U(B_{M_i})`$. Give the actual projection of word $`y_i`$ the label

```math
\lambda_U(y_i)=
\begin{cases}
\pi_U(y_i) & \pi_U(y_i)\in C_U,\\[0pt]
\bot & \pi_U(y_i)\notin C_U .
\end{cases}
```

There are exactly $`|C_U|+\mathbf 1_{\{|C_U|\lt2^{|U|}\}}`$ possible labels over all words. Use a fixed enumeration for this projection and the ceiling log of this number of bits. Denote this price by $`h_{ip}`$, with zero for an empty set. Constant predicates and replies with identical local transitions for either bit can omit the label. For the latter omission mark the query at both ports by whether that equality holds at the submission in the donor. This is a retrospective record field like the final length. The recorded answer at that submission may then be ignored. It is always safe to keep the label.

**Preservation.** On a positive word every projected value is listed. Equal labels on the selected packets reproduce the entire word. On a negative word with a $`\bot`$ label, the corresponding donor supplies a fragment that cannot occur in **any** positive word. The assembled word is therefore negative. On a negative word with no such label the fragments are all unchanged, so the assembled word is again the reference word. This covers an initially pending query whose entire word was already written. Its reply can be paid after the cut with no remaining positions. In all cases the reference reply agrees with the transition of the donor that submits, by the recorded bit or by the explicit indifference test.

Set $`H=\sum_{i,p}h_{ip}`$. With $`K_i=|B_{M_i}|`$, $`h_i=\lceil\log(K_i+1)\rceil`$, $`w_i`$ post-cut bits of named query $`i`$ and $`p_i`$ packets supplying at least one such bit, we have

```math
H\le\sum_{i\ \mathrm{named}}\min\{w_i,p_i h_i\},
\qquad p_i\le P,\qquad \sum_i p_i\le 2V . \qquad (2)
```

Each visit writes into at most two named queries. The cap by $`w_i`$ holds because the label takes at most the literal bit width. The projection is charged once per packet and query even for many disconnected visits. The code is an existence argument with fixed public enumerations. The machine need not compute these sets.

## Replay and count

A concrete fixed allowance per visit, apart from snapshots and projection bits, is

```math
F=256\big((\lceil C\rceil+4)(n+1)+\lceil\log(q+1)\rceil\big).
```

Fewer than forty fixed fields suffice. Relative positions have magnitude at most $`N^2`$, visit names at most $`1+N^2+L`$, length fields at most $`N^C`$, and flags, states and cursors fit. Pad fixed fields to $`F`$. The last-visit and snapshot flags delimit the visit list and its snapshots. The decoded list determines the sizes of all projection codes, appended in query name order. This is a prefix-free packet record, including the case of a packet with no consumption. Only local information is used in decoding a record, with the oracle and the initial configuration fixed.

For the seeds in (1) let $`T_p`$ be the set of distinct tuples consumed on $`J_p`$ by paths with that packet record. Use the subscript for a packet occurrence on a chosen reference, with all realizing seeds in the event eligible as donors. Select any tuple per packet and a realizing donor for it. Execute the visits in reference order with that donor for the entire packet.

1. Entry and exit control, head and input cursor match. The shared starting tape and the two copies of each successive-piece snapshot let every slab follow its donor. Between two visits of the same piece no other piece touches its slab. Different durations cause no discrepancy.
2. Each visit reads bits it consumes and possibly the bit at its exit cursor. If that bit is pending through several visits, its recorded symbol agrees with the entry symbol of the eventual consuming visit. The marker is permanent. Thus the assembled input, specified by the disjoint tuples, provides every bit that is read.
3. Use the word assembled from the listed fragments as the history of each crossing query. Every local transition until the reply sees only append operations on the invisible buffer. At submission the preservation argument gives the required effect. Internal queries start from empty and use their donor's actual words. Induction through the visits therefore gives an actual computation with the stateless oracle, including all adaptive branches. Even a newly repeated word must receive its true bit. No oracle is asked to honor inconsistent guesses.

This gives an accepting path for every tuple choice, possibly longer than the reference. Correctness on every input gives

```math
\prod_p |T_p|\le |\{z:fffz\in A\}|\le |A| .
```

The remaining counting argument is included to make the order of conditioning explicit. A packet of length $`\ell_p`$ is deficient when $`|T_p|2^{\ell_p+d}\lt 2^{|J_p|}`$. A realized deficient record satisfies $`Fv_p\le\ell_p\lt |J_p|`$ for its visit count $`v_p`$. Each visit consumes an interval, so these positions meet at most

```math
|J_p|/b+2v_p\le2|J_p|/b\le4k/b\le J_0
```

rows. For the original law the chance of observing this fixed record on a seed in the event is at most $`|T_p|2^{-|J_p|}\lt2^{-\ell_p-d}`$. This uses uniformity on a fixed set **before** conditioning. Prefix-freeness bounds the union over all deficient records by $`2^{-d}`$.

If the event had larger mass, choose one of its paths with no deficient packet. Its product bound yields

```math
L\le\log |A|+\sum_p\ell_p+Pd
\le\log |A|+FV+2gWL/k+H+Pd .
```

This contradicts (1). The [previous finite counting proof](../tape-scale-stream/Packets.lean) applies with these longer records, taking the total integral cost bound from the strict inequality in (1). No term corresponding to a negative catalogue is used.

## Consequence for a small total catalogue

Here $`k=\Theta(Sn)`$, $`F=O(n)`$, $`L=N/4`$, $`2gWL/k\le L/8`$ and $`(1+L/k)d\le L/16+o(L)`$. Also $`F(1+L/k)+\log |A|=o(L)`$. By (2), if $`\sum_i h_i=o(S\log S)`$ on the paths of interest, then $`H\le(1+L/k)\sum_i h_i=o(L)`$. Thus, for some constant $`c\gt0`$, the probability of that regime **and** fewer than $`c NS`$ moves after the three-quarter cut is at most $`2^{-\Omega(Sn)}`$. Formally fix any envelope $`r_n=o(S\log S)`$ and test the paths with sum at most $`r_n`$. With this hypothesis on every donor, some YES run requires $`\Omega(NS)`$ actual moves. The same conclusion holds with a sufficiently small constant multiple of $`S\log S`$ in place of little-oh.

One can instead require just $`\sum_i\log\max(1,K_i)=o(S\log S)`$. Empty catalogues require no bits and for $`K_i\ge2`$ we have $`h_i\le3\log K_i`$. Every singleton requires at most one bit per incident packet, at most $`2V`$ bits altogether. Absorb these in $`F`$. The sum is over queries, including negative replies, even though only the cardinalities of the positive sets are used. Summing over named queries alone suffices. This is stronger than counting all writes, but gives no general license to sum only the catalogues on positively answered calls.
