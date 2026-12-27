# The leading list size at an affine interface

## Verdict on the square slice

**Lower bound confirmed.** For every fixed $`0<\delta<1`$, if $`W\le(4-\delta)N`$, then $`b_0\ge(8-o(1))n\log^2 n`$. There is no depth bound. The crucial step is to find a common base separately for each even support. Internal gates need not be affine.

**Upper bound confirmed.** One family has $`\max_{z\in Y} b_z\le(8+o(1))n\log^2 n`$, at most $`(3+o(1))L`$ calls, arity at most $B$, at most $`(3+o(1))N`$ total pins and paths of at most $`(2+o(1))n/\log B`$ calls. This includes repeated, internal and tag pins, one language for the family and two shared constants. The only required output is the decision bit.

The [post-freeze authorization](https://github.com/amcnamara/research-complexity/blob/0e637d59a9c7d5cb0ee843598af2e59ab4a6cbae/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-103944-readers.md#L84) specifies the single `mag-synth-lists` pin `9ba1a87a3be04e6cdc96c05f2bfed920a771eba4`. I checked all three file hashes. The verdict covers the fixed-deficit implication of [coefficient.md](https://github.com/amcnamara/research-complexity/blob/9ba1a87a3be04e6cdc96c05f2bfed920a771eba4/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-lists/coefficient.md#L1-L14) and the square specialization of [upper.md](https://github.com/amcnamara/research-complexity/blob/9ba1a87a3be04e6cdc96c05f2bfed920a771eba4/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-lists/upper.md#L1-L17). It uses [lower.md](https://github.com/amcnamara/research-complexity/blob/9ba1a87a3be04e6cdc96c05f2bfed920a771eba4/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-lists/lower.md#L25-L79) and the [cited decision construction](https://github.com/amcnamara/research-complexity/blob/062e28b934dbd979a349f8a0d1d680cd782620d6/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-100944-lists.md#L20-L66) at `062e28b934dbd979a349f8a0d1d680cd782620d6`. This review excludes later changes, varying deficits, general catalogs and priority.

The coefficient concerns the largest list under an affine record. The proof gives no reason that an arbitrary decision circuit admits this interface or that such a circuit would need a smaller list. The upper count includes lower-order terms and allows arbitrary functions inside calls.

## Scope and advance knowledge

This is `mag-check-leading` under `cost` in `mag-dec27`. I froze the following test and exposure at 10:43:22 UTC on 2026-12-27.

> For the lower bound stress two-reader sites in a high-girth graph whose nonlinear gates reuse earlier answers. A simple cycle can be read injectively by projecting onto different incident bits. Try to force a sitewise alternative between many cheap invisible changes and a large class with an exact parity rule, testing that rule at the same history even under adversarial offsets, parallel edges and repeated pins. Count many distinct small supports directly rather than relying on the factor-three path packing. For the upper bound try to break the uniform bound using an off-center fiber, overlapping supports and far-apart positives. Independently count the surviving supports, check all exceptional probabilities over the whole catalog and test negative inputs with the same affine label. Audit arity, rounding, repeated internal and constant pins, language consistency across lengths and the longest dependency path at fixed slack.

> Prior exposure is material. I checked the earlier two bounds in mag-check-lists at d50aaf055e5e00b76cee37dda6ba41dac735e5aa, including the sparse ball, suffix charge and disjoint reader sets. I also reviewed the previous affine, incidence, mixing and cost assignments in this run. While locating the prior pin I saw the hour-seven report summarize the proposed coefficient eight, later reserve edges and common bases for sink histories, and an upper idea using diameter extremes and a weighted coset comparison. It named coefficient.md and upper.md at 9ba1a87a3be04e6cdc96c05f2bfed920a771eba4. I saw a search snippet about parity buckets, short cycles and raw flags. I have not opened the two later proof files. This is an independent test with advance knowledge of the claims and these ideas, not a blind first exposure.

I developed the following two checks before opening the new parent proofs. The lower test averages sensitivities over input assignments and counts walks with few repeated visits. The upper test averages counts over random subsets of coordinates, then distinguishes changes by the blocks they touch. Prior exposure limits the independence claim.

## Common conventions

All logarithms are binary. Put $`a=\log n`$, $`N=2^n`$, $`s=n^2`$, $`H=s\log s=2n^2a`$, $`B=\Theta(n^4a)`$ integral and $`L=N/B`$. Let $Y$ consist of exactly the tables computed on the address with at most $s$ paid gates. AND and OR are binary, NOT is unary and constants cost one. Input, wire, fanout and output choices are free. A fixed nonuniform DAG of $`O(L)`$ arbitrary one-bit gates decides membership on every table. The record $f$ consists of selected prefix answers and $`\tau=o(N)`$ raw taps, jointly affine on all tables. The suffix can also read raw bits. The log number of positives with record $`f(z)`$ is $`b_z`$. A **kernel support** is the set of positions of a vector with record $`f(0)`$. By affinity these supports are closed under symmetric difference.

Two elementary size estimates are used here.

1. $`\log |Y|\le H+O(s)`$. Starting at the output, recursively name reachable gates in order of discovery. With $m$ reachable gates at most $`2m`$ argument slots exist and $`m-1`$ introduce new gates. The other at most $`m+1`$ slots use $`\lceil\log(n+m)\rceil`$ bits each. Gate types, slot markers and the count cost $`O(s)`$ bits in all. Designating an input as output is cheaper.
2. Every support of size at most $`T=\lfloor 2na(1-a^{-1/2})\rfloor`$ belongs to $Y$ for large $n$. See the [independent address-gate count](https://github.com/amcnamara/research-complexity/blob/e7645145950e6bb8a6b37d190aa625b305b7aa43/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-lists/review.md#gate-budget-for-arbitrary-scattered-changes). A separating label selects a row and column, shared subset ORs recover all address bits and the final equality test rejects false matches. The full cost is at most $`n^2(1-a^{-1/2}+O(\log(a)/a))`$.

## Lower check using a random input

Fix $`0<\delta<1`$ and $`W\le(4-\delta)N`$, counting every raw occurrence in either stage with the named tap transmission optionally free. Write $`q=O(L)`$ for the prefix gate count. If the suffix misses $u$ untapped positions, setting all other bits to zero and fixing the record to that of zero leaves dimension at least $`u-q`$. All those points are accepted since the suffix sees exactly the same inputs as on zero. Thus the suffix spends at least $`N-\tau-q-\log |Y|=N-o(N)`$ raw pins. At least $`(\delta/3-o(1))N`$ untapped positions have at most two distinct direct prefix readers. Indeed the other untapped positions cost at least three prefix pins each. Repeated pins can only raise the charge.

Greedily remove disjoint nonempty kernel supports of size at most three on these positions. If there are at least $`N/n`$ such removals, choosing $`\lfloor T/3\rfloor`$ of them gives $`\Omega(n^2a)`$ bits of distinct positive tables over zero. Indeed the log of the number of choices is at least the number chosen times the log of the ratio of available to chosen sets. Otherwise $`\Omega(N)`$ sites remain and there is no such kernel support left. A site with no reader is impossible. At most one single-reader site per reader remains and at most two sites share any pair of readers. More sites than direct readers give a collision on the supported subcube by topological induction and then a kernel support by affinity.

Drop single-reader sites and keep one edge per reader pair. Independently color gates source or sink with equal probabilities, keeping an edge if its earlier endpoint is a source and its later one a sink. Some choice retains $`m=\Omega(N)`$ edges in a simple bipartite graph. Every retained raw site is read directly just at its two endpoints, possibly repeatedly there. The chronological order may interleave the two sides. All other raw sites can be held fixed.

### How often can a reader ignore a change?

Choose the $m$ edge bits independently and uniformly to form $x$. For edge $`e=uv`$ from source $u$ to sink $v$, let $`A_e(x),B_e(x)`$ be the indicators that the respective reader's answer is unchanged by complementing all its raw occurrences of $e$, **holding its earlier answers at their values on** $x$. This is a local gate test even if the mixed inputs could not occur in a real execution. Write $`x^e`$ for the actual assignment with edge $e$ flipped.

* At most one incident edge per sink can have $`A_e(x)=1`$. If two did, their sources would be distinct. All four combinations of changes leave the history up to the sink fixed. Two combinations give the same sink answer, and all later gates agree since they have no direct access to the changed bits. This contradicts the absence of kernel supports of weight one or two.
* Suppose two distinct edges $`e,j`$ of the same source have $`B_e(x)=B_j(x)=1`$. Flipping just $e$ must change the source answer, or the whole record would agree. Flipping both must also change the source answer, since otherwise each of the two distinct sinks would ignore its single change with the original history. A one-bit gate has only one other answer. Consequently its outputs at $`x^e`$ and at $`x^{\{e,j\}}`$ coincide. Its predecessors never read these two sites directly, so $`A_j(x^e)=1`$.

Let $`d_u`$ be the positive degree of a source and $`z_u=\sum_{e\ni u} B_e(x)`$. Counting ordered pairs in the second test and using uniformity of each $`x^e`$ gives

```math
\mathbb E[z_u(z_u-1)]\le(d_u-1)\sum_{j\ni u}\mathbb E A_j.
```

Since $`z_u\le d_u`$, summing after division by $`d_u`$ gives $`\sum_u\mathbb E[z_u^2]/d_u\le 2q`$. Cauchy–Schwarz now gives

```math
\sum_e\mathbb E(A_e+B_e)\le q+\sqrt{2mq}.
```

Discard edges with $`\mathbb E(A_e+B_e)>n^{-3/2}`$. There are $`o(m)`$ such edges since $`q/m=O(1/(n^4a))`$. The random input still ranges over all original $m$ edges. At each nonempty source set aside its surviving edge of latest sink time as a reserve, losing at most $q$ further edges. Retain the other edges for counting.

### Transport at a common history

Fix any even edge set $E$ of size at most $T$ among retained edges. Even means that every incident vertex has even degree in $E$. The following tests all refer to **one** random input $x$ and predetermined translates of it.

1. At each source order its incident edges of $E$ and test each successive single flip for sensitivity after the preceding flips at this source. The source history is unaffected by these raw sites. If all tests pass, the answer returns to its initial value after the even number of flips.
2. For each edge $e$ in $E$ also test sensitivity at its source on $x$ for the flip of $e$, and on $`x^e`$ for the flip of that source's reserve. Thus the pair preserves the source answer with its original history.
3. At a sink $v$, order its incident edges of $E$. For each prefix of that order form the translate of $x$ flipping those edges and their corresponding reserves. Each source appears at most once in this translate. Its reserve ends strictly after $v$. By step 2 and topological induction all answers before $v$ on this translate equal those on $x$. At $v$ only the edges of the prefix have changed. Test sensitivity of the next edge at the sink on this translate. If all such tests pass, the even number of changes preserves the sink answer with its original history.

Each single-edge test fails with probability at most $`n^{-3/2}`$, because its translate is fixed before $x$ is chosen. A union bound costs at most $`4Tn^{-3/2}=o(1)`$. No conditioning on preceding tests is needed. At a successful $x$, compare $x$ with the assignment changing exactly $E$, **without reserves**. Topological induction applies the two even local changes above to every affected gate. All records coincide. Affinity moves this difference to zero. The successful input can depend on $E$.

### Counting distinct even sets

Delete vertices of current degree below $`D=n^4`$, which removes fewer than $`Dq=o(N)`$ edges. On the remaining graph with $`v\le q`$ vertices, start simple random walk at a uniform vertex and take $`t=2\lfloor T/2\rfloor`$ steps. The return probability is at least $`1/v`$. The transition matrix is similar to the symmetric normalized adjacency matrix, so the trace of its even power is at least one from the eigenvalue one.

Put $`h=\lceil n/\sqrt a\rceil`$. A step hits a previously visited vertex with conditional probability at most $`t/D`$. The probability of at least $h$ such steps is at most

```math
\binom th(t/D)^h\le (\mathrm e\, t^2/(hD))^h=o(1/N).
```

Thus walks returning with fewer than $h$ repeats have probability at least $`1/(2v)`$. Map each to the set of edges used an odd number of times. This set is even and has size at most $t$. To bound the mass assigned to one fixed set $F$, there are at least $`t+1-h`$ distinct visited vertices. At most $h$ vertices occur more than once in the vertex sequence, with at most $`2h`$ occurrences altogether. Except for steps touching such a vertex, each traversed edge occurs once and its starting vertex has degree at most two in $F$. Indeed a unique vertex occurrence has at most two incident traversal steps, and repeating an edge by immediate reversal would repeat its other endpoint. Therefore at least $`t-4h`$ steps choose one of at most two neighbors specified by $F$. At any prescribed such step the conditional probability of going along $F$ from a vertex of $F$-degree at most two is at most $`2/D`$. Union over the choices of steps bounds the mass by $`2^t(2/D)^{t-4h}`$.

Every resulting $F$ is a kernel support, and its weight makes it positive. Consequently

```math
b_0\ge (t-4h)\log(D/2)-t-\log(2v)\ge (8-o(1))na^2.
```

The return cost is only $`O(n)`$ bits and $`h=o(t)`$. This is why no disjointness or girth assumption on the retained graph is needed.

## Upper check by an independent existence argument

This check takes all full records to be linear. Put $`K=\lceil(4+a^{-1/2})na\rceil`$, $`g=\lfloor n/(16a)\rfloor`$ and $`\rho=1/(4B)`$. Reserve $`n^3`$ inputs of a call for labels and tags. Write $`b=B-n^3`$ and $`M=\lceil(1+1/n)N/b\rceil=(1+o(1))L`$. Independently put each position in one of $M$ buckets uniformly in each of two parts. Each position is thus an edge. Use the $`2M`$ bucket parities. The maximum load is at most $b$ with probability tending to one by the binomial tail bound and a union bound, since $`b/n^2\gg n`$.

### A single choice works for all positives

For a fixed set of $w$ positions, being even in both parts has probability at most $`(w/M)^w`$. Odd $w$ is impossible. For even $w$ the hits in each part can be paired. There are at most $`w^{w/2}`$ pairings per part and any pairing costs $`M^{-w/2}`$. Hence if $`C_w`$ counts even sets of size $w$,

```math
\mathbb E C_w\le\binom Nw(w/M)^w\le(eB)^w,\qquad \mathbb E\sum_{w=0}^N C_w\rho^w\le (1-e/4)^{-1}.
```

Here $`C_0=1`$ and $`e`$ in the counting estimates denotes the base of the natural logarithm. Require the weighted sum to be at most $n$. This fails with probability $`O(1/n)`$.

For $`w>K`$ expose the first $`w-r`$ edges for $`r=2\lfloor K/2\rfloor`$. For the remaining edges, any prescribed parity vector is at most as probable as zero. Split the $r$ edges into two independent equal halves. If one half has parity law $p$, the probability at $h$ is $`\sum_z p(z)p(z+h)\le\sum_zp(z)^2`$ by Cauchy–Schwarz. Thus the chance of any fixed large difference being even is bounded by $`(r/M)^r`$ even at weight close to $N$. A union bound over **all** positive pairs costs at most

```math
|Y|^2(r/M)^r\le 2^{4n^2a+O(n^2)-r(n-O(a))}=o(1).
```

Fix a choice with these three properties. Also transmit each site lying in any nonempty even support of size at most $g$, using a one-bit identity call per such site. There are at most $`gn\rho^{-g}=2^{(1/4+o(1))n}=o(L)`$ sites. These bits can all be charged. The resulting $f$ has positive fibers of diameter at most $K$. Its family of kernel supports $`\mathcal K`$ contains no nonempty member of weight at most $g$, and

```math
Z=\sum_{F\in\mathcal K}\rho^{|F|}\le n.
```

### All records, including those away from zero

Translate the positives in any nonempty fiber by one endpoint of a diameter pair. Let $D$ be the support of the difference of the two endpoints, $`d=|D|`$, and $`\mathcal A`$ the translated family. For every $`X\in\mathcal A`$,

```math
d+2|X\setminus D|=|X|+|X\triangle D|\le 2d.
```

Independently retain each coordinate with probability $`\rho`$ to form $S$. Keep $X$ if $`X\setminus D\subseteq S`$. Each survives with probability at least $`\rho^{\lfloor d/2\rfloor}`$. Among survivors with a given intersection with $D$, fix one survivor as a reference. Differences with it inject that class into members of $`\mathcal K`$ contained in $S$. There are at most $`2^d`$ intersections. Taking expectations gives

```math
|\mathcal A|\rho^{\lfloor d/2\rfloor}\le 2^d Z,\qquad \max_{z\in Y} b_z\le K+(K/2)\log(4B)+\log n=(8+o(1))na^2.
```

Only the within-class differences must be kernel supports. No assumption on the weight of a positive table, or on the record attaining the largest list, enters here.

### Why block flags can certify exact membership

Independently assign each site to one of $M$ new blocks uniformly. The same load estimate applies. For a support let its flags name precisely the blocks it touches. We need uniqueness for **arbitrary** kernel supports touching at most $K$ blocks. A bound just for positive pairs could accept a negative input.

* For $`w\ge 2K`$, at most $`n\rho^{-w}`$ kernel supports have size $w$. The probability any of them touch at most $K$ blocks, summed over these sizes, is bounded by $`n\binom MK\sum_{w\ge2K}(K/(M\rho))^w=o(1)`$. The ratio is $`2^{-n+O(a)}`$ and the binomial factor is at most $`M^K`$.
* Take distinct kernel supports of size below $`2K`$ with the same flags. Every site of their symmetric difference must lie in a block containing another site of the union. That difference has size greater than $g$. Among the at most $`4K`$ sites of the union at least $`g/2`$ assignments must therefore repeat an earlier block, since a block with $`j\ge2`$ sites contributes $`j-1\ge j/2`$ repeats. For a fixed pair this costs at most $`2^{4K}(4K/M)^{g/2}`$. There are at most $`(n\rho^{-2K})^2`$ ordered pairs. The positive exponent is $`O(na^2)`$ while the loss is $`\Omega(n^2/a)`$.

Fix good blocks. For a record occurring on positives choose a canonical positive with that record. Flag the blocks where the input differs from it. A positive input has at most $K$ flags because the difference from the canonical positive has weight at most $K$. Once the full record is verified, any input passing that count test differs from the reference by a kernel support. The flags identify this support uniquely. Therefore one Boolean function of the record name and the sparse flag pattern suffices to decide membership, with invalid names or excess counts rejected.

### Arity, language, path length and all pins

A linear name of $`O(H)`$ bits can isolate the positive records from one another. A second linear name of $`O(Kn)=O(H)`$ bits distinguishes **all** flag vectors of weight at most $K$. For each finite set of size $J$ a random binary matrix with $`\lceil2\log J\rceil+1`$ rows has expected collision count below one. The maps chosen nonuniformly are fixed for the whole length. The construction computes these names only in the suffix.

1. The parity and identity calls contribute $`2M+o(L)`$ calls. Compute the first name by parallel XOR trees on the transmitted bits, one tree per output bit. For $`O(L)`$ leaves per tree and fan-in $b$, the total is $`O(H(L/b+1))=o(L)`$ calls by summing geometric level widths. Use a constant or omit unused inputs at short levels.
2. Reject a name outside the positive record dictionary. For each group of at most $b$ record bits verify agreement with the record indicated by the name. This prevents an invalid record with a valid compressed name from passing. Combine these checks by an AND tree. In parallel, one gate per new block reads its raw sites and the name to compute the disagreement flag relative to the canonical table. Functions on invalid names can be filled in arbitrarily when rejection is independently enforced. The blocks cost $M$ calls and the record check costs $`O(L/b+1)`$.
3. Compute the second name by the same parallel trees. In parallel count the flags up to saturation at $`K+1`$, using $`c=\lceil\log(K+2)\rceil`$ bits per partial count and branching $`\lfloor b/c\rfloor`$. A group of counts costs $c$ bit calls on the same inputs. Summing levels costs $`O(c(M/\lfloor b/c\rfloor+1))=o(L)`$. A final gate checks validity, overflow and membership from the two names. The count, validity bit and both names together fit in $`O(H)=o(n^3)`$ pins.

Each tree has height at most $`(1+o(1))n/\log B`$ because $`\log(b/c)\sim\log B`$. The validity and flag computations follow the first name in parallel, so the longest path has at most two such heights plus a constant. Total calls are $`3M+o(L)=(3+o(1))L`$.

For sufficiently large $n$, give each call a tag consisting of $n$ ones, a zero and its index in $`n+2`$ bits, using two shared constant wires. There are fewer than $`4N`$ calls. Tags delimit the length and gate uniquely. One language contains precisely the tagged data words on which the designated gate returns one. No computability condition on the language is used. The $`n^3`$ slack covers tags and any name inputs in addition to $b$ data bits. All arities are at most $B$. Thus even charging every internal, repeated, raw and tag pin costs at most $`B(3M+o(L))=(3+o(1))N`$. This also works with zero free taps, and meets the raw cap eventually for every fixed $`0<\delta<1`$.

## Checks specific to the pinned proofs

The proofs above used the same model. The following checks use the notation local to each source.

### Pinned lower bound

* The `lower.md` bytes agree with the earlier reviewed version. Its equations (2)–(5) supply the sparse radius, suffix charge, low-degree count and disjoint selections. If $`b_0\le10n\log^2 n`$, a disjoint family of $p$ changes of weight at most three has $`p\le r2^{b_0/r}`$ when $`p\ge r=\lfloor t/3\rfloor`$, which is polynomial. With larger $`b_0`$ the assigned conclusion holds already.
* In `coefficient.md` (3)–(5), using the earliest half of the edges at each source as candidates both leaves a strictly later reserve and makes its multiplicity affordable. There are at least as many eligible reserves as candidates. The least first-reader miss probability pays for all repeated uses by the sum over those reserves. If two candidates at the same source each cancel at that source and leave their own sink unchanged, compare the two executions that also flip the same reserve. Up to its second reader both transcripts agree with the original one. At that reader both see identical inputs, including the same changed reserve. No remaining gate reads a differing site. This contradicts distinct columns. The summed probability of these exceptions is at most $q$, making the total failure bound $`2q`$ after the first-reader charges.
* Removing probabilities above $`1/(2t)`$ discards at most $`6tq=o(N)`$ edges in the assigned regime. For (6), every test input is a predetermined translate of the same base for a fixed support. Their total failure probability is at most one half. The final induction uses only the actual support. This is where imposing different favorable histories at different gates would fail.
* For the final count, the density parameter $`D=m_2 B/N`$ is $`\Theta(B)`$. Some consecutive ball sizes have ratio at most two within $`n+1`$ steps. Inside the larger ball there are at least $`cD/4`$ edges per vertex, so removing a spanning breadth-first tree and pruning below $`cD/8`$ leaves edges. A path of length $`t-2(n+1)`$ has at least $`cD/8-t`$ choices per step. Its closure uses only reserved tree edges. Removing them recovers the simple path with its fixed start, even if the tree portion visits other path vertices. Both the lost length $`O(n)`$ and the constant factor in degree preserve the coefficient eight.

### Pinned upper bound and its dependency

* In `upper.md`, $`h=2n^2\log n+O(n^2)`$ can be rounded upward to bound the log catalog size. At the cutoff $`K=\lceil(2+1/\log n)h/n\rceil`$, the margin in $`K\log(m/K)-2h`$ is at least $`h/\log n-O(h\log n/n)`$. This pays for the union over pairs. For larger distances the two-half argument above also works with the parent's $m$ and $K$. In the report's one-side sign bound, pairing the terms indexed by $d$ and $`m-d`$ and using $`1-2d/m\le\exp(-2d/m)`$ up to the midpoint gives an exponentially small bound for $`j>m/2`$.
* The moment in (3) has expectation at most $`1/(1-e/4)<4`$. Markov gives probability at least one half for the cutoff eight, enough alongside all high-probability events. Removing one edge per short cycle and transmitting its value refines the record. Old parities are recovered by adding removed incidences back, so both diameter and moment bounds persist. The short-cycle expectation summed through $`g=\lfloor n/(10\log B)\rfloor`$ is at most $`2gB^g=o(N^{1/3})`$, including parallel pairs.
* The products in (4) have nonnegative factors even with dependent rows. Restricting to outside columns embeds the zero class by zero extension. Each inside pattern therefore contributes at most $`8(4B)^{d/2}`$. The factor $`2^d`$ for all patterns contributes $`d=O(n\log n)`$ bits, lower order. The estimate for the maximum also covers singleton lists.
* In the report's permutation partition with $`k=\lceil16h/n\rceil`$, one of two distinct small supports has at least $`g/2`$ sites outside the other by the girth condition. Expose the other support first and charge those new sites to its occupied blocks. This gives $`(2kB/(N-4k))^{g/2}`$ per pair. For $`j>2k`$, the weighted bound alone gives at most $`8(4B)^j`$ possibilities at weight $j$. The block bound then has log at most $`-(j-k)n+O(j\log n)`$ through $`j\le kB`$. No larger support fits in $k$ blocks. This verifies the negative-input test with the actual constants of the dependency.
* For the report's padded length $`M'=\Theta(L)`$, the short-distance bound for three partitions has ratio at most $`O(\sqrt{(M')^{1/5}(M')^{3/10}/M'})=O((M')^{-1/4})`$. The far-pair sample has size $`O(h (M')^{4/5})=o((M')^{9/10})`$, so the bucket trees and subsequent dense forms have combined height $`\log_{B-c}((M')^{1/10}O((M')^{9/10}))+O(1)`$. The corresponding calls are $`O(M'/B+h((M')^{9/10}/B+1))=o(L)`$. Only the identifier has to separate positive records. The raw comparisons and full-record checks run in parallel after it becomes available. The saturation tree has branching $`\Theta(B/\log n)`$ and $`O(\log n)`$ bits per node. The $`3kn`$ flag measurements separate all supports of weight at most $k$ since $`(k+1)^2N^{2k}2^{-3kn}=o(1)`$. The last gate has $`O(h)`$ data pins and fits with its header. Thus no third full aggregation depth or unpriced correction on invalid identifiers is needed.

## Verification and comparison

[Pairs.lean](Pairs.lean) proves `miss_bound`, a sufficient version of the row estimate. Given the local implication for a pair of missed changes and a permutation of the input space for each flip, it gives $`\mathbb E[z_u^2]\le d_u(1+\sum_{j\ni u}\mathbb E A_j)`$. The circuit reasoning that supplies the pair implication and the walk count are hand proofs.

[Diameter.lean](Diameter.lean) proves the finite upper estimate `diameter_moment`, including the Bernoulli retention identity. Its hypotheses use finite supports, a family containing all pairwise differences and both distance bounds relative to the chosen endpoints after translation. The proof covers all records at once and uses $`0\le\rho\le1`$. For empty lists the bound is automatic. The circuit model, probabilistic existence of the maps, cost analysis and asymptotic estimates remain hand arguments.

The weighted inequality for a binary linear subspace and its cosets is classical. See [Sullivan (1967)](https://doi.org/10.1109/TIT.1967.1053953) and the [CSLib statement and attribution](https://www.cslib.io/cslib-frontier/CslibFrontier/Foundations/Data/Code/CosetWeight.html) at `sum_pow_hammingNorm_add_le`. I checked the CSLib statement. The original journal text was unavailable through the web reader. The survivor argument here proves the list bound directly. [Grimmett and Janson, Theorem 3.1](https://arxiv.org/pdf/0709.3039#page=7) relates random even subgraphs to random-cluster sampling. Our walk count needs a lower bound on the number of distinct small supports in a graph with growing minimum degree.

The program obligation search selected `cost`. Local and public semantic searches on even subgraphs and coset weights used stale local vectors. Title and citation checks included DOI 10.1109/TIT.1967.1053953, arXiv 0709.3039 and DOI 10.37236/135. The offline S2AG CS snapshot is partial as of 2026-11-10 with citing years from 2020, Crossref to arXiv is from July 2026 and arXiv changes extend to 2026-12-25. Reference coverage was incomplete, with no outgoing S2AG references returned on these two works. No priority judgment follows.

Replay with the project Lean 4.19.0 toolchain. The reported axioms are `propext`, `Classical.choice` and `Quot.sound` only.

```sh
dir=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-leading
root="$PWD/$dir"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
for file in Pairs.lean Diameter.lean
do
  (cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true "$root/$file") || exit 1
done
node graph/github_math.cjs "$dir/review.md"
```
