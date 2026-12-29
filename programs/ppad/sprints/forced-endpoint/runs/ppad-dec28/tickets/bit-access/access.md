# One forced bit under three kinds of access

**Candidate for lift.** Fix locality $K=6$. Take integers $h\ge 2$ and $r\ge 1$, and put $`n=2^h`$. On the following synthetic family every graph has one nontrivial component, a directed path from zero. The answer is the first bit of its other endpoint. These are deterministic, adaptive, exact worst-case query depths, with free computation between queries.

| Public layout of the same family | Whole reply $W$ | Pointer bit $B$ when $2rh\le n$ | Printed bit $D$ |
|---|---:|---:|---:|
| Contiguous groups | $h$ | $rh$ | $r$ |
| Groups interleaved by parity | $h$ | $rh$ | $rh$ |

Only the column for $B$ needs the displayed restriction. In both layouts, for every $r$,

```math
B=\Theta\bigl(\min\{rh,n+r\}\bigr).
```

In particular $r=1$ makes a **single bit of an essential wire name** worth exactly $h$ whole replies in the first layout. At $`r=\lfloor n/(2h)\rfloor`$ the three costs there are logarithmic, linear and linear divided by a logarithm in vertex length. The second layout with $r=n$ requires a constant fraction of **all printed bits**.

## What a query sees

Fix the family parameters and layout before choosing a tree. No advice about the individual instance, random coins, preprocessing of its contents or transcript from another input is supplied. At a node the tree may address any vertex $v$, including an inconsistent computation state. A whole reply returns both $S(v)$ and $P(v)$. Even restricting it to one chosen map per query gives the same $W$ here. A pointer-bit reply gives one named coordinate of one of these two vectors. A printed query gives any one bit of the entire binary description. All leaves must give the common colour on the family. A tree for the full promise must work here too, regardless of how it completes mixed inputs.

Use the [mutual edges and source conventions](../../../../../../CONTROL.md) at `0f325eaa7ad7e8675514cfd78627ced9a66aa3bd`. Write $m$ for vertex length. Name coordinates from zero, so coordinate zero is the first bit. Use $`w=\lceil\log_2 m\rceil`$ bits per name and $`\ell=\lfloor\log_2 m\rfloor+1`$ bits for the binary expansion of $m$. Write $\ell$ ones, a zero and this expansion. In map order $S,P$ and increasing output order, write the arity in three bits, six name slots and 64 truth bits. Use increasing essential names, a lexicographic table on these names and zero fill for all spare slots and entries. Thus

```math
N=2\ell+1+2m(3+6w+64)=\Theta(m\log m).
```

No order of equivalent names, inessential argument, spare entry or variable-length field carries information. The tree cost counts reads. An address need not be free to compute in a time model.

## The path and every possible stray edge

Number the gates of an acyclic list from $1$ to $g$. Each $`f_i`$ is a constant, a copy of an earlier data bit, or the XOR of two distinct earlier data bits. Let $a$ be its evaluated vector. A vertex has data $d$, clock $c$ and checks $z$, each of length $g$, so $m=3g$. Put $`d_g`$ first. Use clock sentinels $`c_0=1`$ and $`c_{g+1}=0`$ at the input of either map. With juxtaposition for AND, define

```math
\begin{aligned}
S(c)_i &= c_{i-1}, & P(c)_i &= c_{i+1},\\[0pt]
S(d)_i &= \begin{cases}d_i & c_i=1,\\[0pt]
c_{i-1} f_i(d) & c_i=0.\end{cases} & P(d)_i &= c_{i+1}d_i,\\[0pt]
e_i &= c_i\land\bigl(\neg c_{i-1}\lor (d_i\ne f_i(d))\bigr),\\[0pt]
S(z)_i &= e_i\land\neg z_i, & P(z)_i &= z_i .
\end{aligned}
```

Here $S(d)$ denotes the data block of $S(c,d,z)$, and likewise for the other blocks. The check output uses at most two clocks, the current data bit, two earlier bits and its own check bit. The fixed-point test on $z$ is the one in [Liao, Sotiraki and Zampetakis, v1, Lemma 3.12](https://arxiv.org/pdf/2612.13413v1#page=11).

A vertex has an outgoing edge exactly when $P(S(v))=v$. On the clock this says $`c_g=0`$. On data it requires precisely zeros in the positions whose clocks are zero, given that last clock condition. For checks it requires $`z_i=e_i\land\neg z_i`$ for every $i$, hence $`e_i=z_i=0`$. Thus the clock ones form an initial segment and the data there satisfy their gate equations. Induction in gate order forces the evaluated prefix of $a$.

Conversely let $`v_t`$ have $t$ initial clock ones, the first $t$ evaluated bits followed by zeros, and zero checks. Exactly $`v_0,\ldots,v_{g-1}`$ pass the outgoing test. Each maps to $`v_{t+1}`$ because the next gate only uses earlier bits. This enumerates **all** edges, so all other vertices outside the path are isolated. In particular $`P(v_0)=v_0=0^m`$, $`S(v_0)=v_1\ne v_0`$ and $`P(v_1)=v_0`$. The only other endpoint is $`v_g`$ and its colour is $`a_g`$.

The formulas also determine exactly what can leak. At any probe the only instance-dependent observations are functions of the individual values $`f_i(d)`$, one per gate on a common freely chosen string $d$. Each single output bit uses at most one such value. Conversely one $S$ query with arbitrary $d$, all clocks one and all checks zero returns $`d_i\oplus f_i(d)`$ in each check position. A single check-bit query recovers any one of those gate values. The predecessor is fixed. This equivalence holds on **all** probe strings.

## Family and two presentations

1. Start with layer zero consisting of constants zero and one. For each $`1\le j\le h-2`$ make $`2^{j+1}`$ copies, each with an independently chosen parent in layer $j-1$. Layer $h-1$ has two groups of $n$ copies each, using the same parent rule. A parent can be used arbitrarily often.
2. Make $r$ pair gates. Pair $k$ takes the XOR of two distinct positions in **one** last-layer group $`b_k\in\{0,1\}`$. Require the evaluated XOR to equal $`b_k`$. This is an extra family restriction. The graph construction already gives a unique endpoint for every gate list. Repeated pairs are allowed.
3. Take the parity of the pair gates by a fixed chain of $r-1$ further XORs, empty when $r=1$. Then $`a_g=\bigoplus_{k=1}^r b_k`$, and

```math
g=2+(n-4)+2n+r+(r-1)=3n+2r-3.
```

Give the last-layer data positions the consecutive physical names $`2n,\ldots,4n-1`$. Both groups have $n$ names. Write the offset as a bit $s$ followed by an $h$-bit string $u$. In the first layout the group is $s$. In the second it is the parity of $u$. Fix once and for all a bijection within each group, for example list the assigned names increasingly. Keep $`d_g`$ at physical name zero and fill the remaining names in fixed block and gate order. There is room since $m=3g\ge 4n$. Switching layouts is conjugation of both maps by a known coordinate permutation fixing zero and the colour coordinate. It transports whole and bit probes in both directions at unit cost, including probes at invalid states.

## Exact printed depths

Read the group of either argument of each pair from the name fields in its successor data row. Both arguments are essential, as seen by choosing the clocks to write that gate. The two names in the designated range are consecutive among the sorted arguments and their slots are fixed. Only $s$ is needed in layout one, and the $h$ bits of $u$ suffice in layout two.

For the first lower bound, fix the copies so one available group-zero pair evaluates to zero and one group-one pair evaluates to one. This is possible by keeping both values alive in every previous layer. Choose between those two pairs independently at each gate. Each printed bit now depends on at most one of $r$ free bits, and their parity is required. An unexamined choice can be flipped.

In layout two, fix the copies to give zero on every $0u$ and the parity of $u$ on $1u$. At pair $k$ choose the positions $`0u_k,1u_k`$ for an arbitrary $h$-bit string $`u_k`$. Both positions have the required group, and the resulting colour is the parity of all $rh$ free bits. In every printed occurrence the two parents are in fixed slots, ordered as written. The remaining names lie outside their range. The truth tables and arities are constant because only the names change. Hence each printed bit reads at most one free bit. Flipping any unexamined bit proves the matching $rh$ lower bound.

## Exact whole-reply depth

For the upper bound, use $h$ data masks. Assign all group-zero positions the all-zero code and group-one positions distinct $h$-bit codes. The $j$-th mask reads the $j$-th code bits simultaneously. Each pair returns the XOR of its codes over the $h$ probes. This is nonzero exactly for a group-one pair. Reading all pairs costs $h$ whole replies, or $rh$ individual bits.

For the lower bound answer even the stronger probes giving every $`f_i(d)`$ at once. An adaptive tree cannot distinguish the colours in $h-1$ rounds. A position's signature is its sequence of data bits in the masks so far.

* Initially both values are available among the two constants. In each future copy layer keep a set of positions of one signature, starting with the entire layer. In the last layer keep one set **per group**.
* At round $t$ for $`1\le t\le h-1`$, the mask is chosen before the replies. In every layer $`j\ge t`$ retain a larger half of each maintained set according to this mask, breaking ties arbitrarily. Each set in layer $t$ has at least two positions left, since it began with $`2^{t+1}`$ and has been halved at most $t$ times.
* Fix all parents of layer $t$ now. Choose them among the previously retained positions of layer $t-1$, which include both evaluated values, using the constants at $t=1$. This permits any prescribed vector in layer $t$. For an intermediate layer assign both values within the newly retained set. For the final layer assign two retained group-zero positions equal values and two retained group-one positions opposite values.
* Reply for all fixed layers by their actual parents. For each still later copy layer, reply at every position by the common current mask bit on the just retained set of its parent layer. No such later layer uses the last layer as copy parents. These answers stay valid when choosing those parents later, because the retained sets are nested and homogeneous on every mask already asked. Answer zero at every pair gate. The fixed parity chain is evaluated on the **probe** data, so it discloses no evaluated pair.

After round $h-1$, either of the two retained pairs realizes all the zero replies to any pair gate, as its positions have identical signatures within its group. They have the required different evaluated XORs. Choosing all group-zero pairs or changing just the first pair to group one gives opposite promised answers on one transcript. A shorter strategy could be padded, so $W=h$.

## Individual pointer bits

Assume $2rh\le n$. Give the tree access to any one gate value on any mask per probe. Fix the earlier copy layers publicly to keep both values available up to layer $h-2$. Each final copy can independently select a fixed zero parent or a fixed one parent. Whenever asked about a final copy, return the reply for the zero parent on that mask. Mark the copy as touched. This need not be a zero reply.

At each pair gate separately, answer zero for its first $h-1$ tests, retaining a larger half of its group-zero positions on each test by the mask bit. There are still at least two such positions. If the gate receives a further test, commit to two of those positions and use their actual mask XOR thereafter. All other gate queries are fixed.

Consider any transcript of fewer than $rh$ tests. It admits an all-zero-group completion by choosing all final copies from zero parents and completing each uncommitted pair from its retained positions. For a second completion take a pair with at most $h-1$ tests. Its tests divide the $n$ group-one positions into at most $`2^{h-1}=n/2`$ signatures. More than $n/2$ positions are untouched, so two untouched positions share a signature. Choose this pair instead, and give just one of those copies the one parent. This changes no observed response. Every other pair uses group zero, and the answer flips. This proves $B=rh$ in the stated range.

For the all-parameter estimate, one probe per gate in list order also suffices by supplying already evaluated parent bits. Thus $`B\le\min\{rh,g\}`$. Restricting to $`\min\{r,\lfloor n/(2h)\rfloor\}`$ variable pair gates gives $`\Omega(\min\{rh,n\})`$ by the same proof, fixing extras to a public group-zero pair of equal copies. Independently, the first printed lower-bound family requires $r$ pointer-bit queries since each probe depends on at most one pair choice. Combining gives the claimed order.

## Consequences for the full promise

At every sufficiently large $m$, take $r=n$ and the largest power of two $n$ with $`15n-9\le m`$. Use the second layout and append positions mapped to zero by both maps until the length is $m$. A mutual edge then requires zero in every appended position at both ends. Queries on nonzero padding give no extra information. The name range stays in place, with any new leading bits fixed. Thus $n=\Theta(m)$, and these lower bounds apply to the entire promised problem at this length, even with just one other endpoint.

* Whole replies require $`\Omega(\log m)`$, matching the upper bound below.
* Printed queries require $`\Omega(m\log m)=\Omega(N)`$, matched by reading everything.
* Pointer bits require $`\Omega(m)`$. The upper bound below gives $`O(m\log m)`$ by simulating whole replies. This leaves a logarithmic gap on the full promise.

Here the lower bounds use only the padded family. Its cheap printed strategy in the first layout is specific to that family. If a vertex oracle additionally reports incoming and outgoing mutuality, three raw whole queries simulate it at the vertex and its two proposals. This preserves the orders for whole queries, without asserting the same exact depths for this stronger convention.

## The change of model

For any fixed family and the same required answer, $`W\le B\le 2mW`$ by simulating queries. Reading a pointer bit from a printed instance takes at most its row width when the length is known. To push a lower bound on $W$ **to** $D$ one needs the reverse simulation or another argument. The examples rule out $`W=O(D)`$ even with one other endpoint and essential names in canonical order. The $r=1$ case also rules out simulating that one name bit with a bounded number of whole replies.

There is a general logarithmic limit. For fixed $K$ a set of $`O_K(\log(m+1))`$ masks distinguishes every pair of distinct Boolean functions each depending on at most $K$ coordinates. Indeed, cover every assignment on every set of at most $2K$ coordinates. A fixed pattern is missed by $q$ independent uniform masks with probability at most $`(1-2^{-2K})^q`$, and there are at most $`\sum_{j=0}^{2K}\binom mj2^j`$ patterns. A union bound gives a single deterministic set, fixed before input. Disagreement on the union of two supports is witnessed on some mask. This is the usual universal-set argument, as in [Bshouty and Costa, v1, Section 2.1, Lemma 2](https://arxiv.org/pdf/1706.06934v1#page=6).

Consequently all semantic maps, hence any forced colour, are determined by that many whole replies in parallel, allowing free leaf computation. For canonical rows the same argument on one output gives $`B\le O_K(\log(m+1))D`$, by reconstructing each requested row's function and hence its printed form. The first layout attains the logarithmic loss. With noncanonical syntax an arbitrary printed slot need not even be a function of the maps. On a full domain allowing canonical representatives one may still run a printed tree on the canonical representative. On a restricted image this needs a separate closure argument.

A search lower bound would first need a reason that the colour still costs as much as finding an endpoint. Here the lower bounds concern the colour directly. For a lower bound already about this decision, the failed step is cost-preserving recovery of printed information. The query ceiling also shows why paying for inspection alone cannot separate polynomial time. Determining the maps leaves unrestricted computation on their descriptions unpriced. A stronger transfer must charge that computation, including preprocessing and reuse, for every separator on the promise.
