# A matching exponent using only the positive count

ONLINE · Candidate structural comparison · [Prior time bound](../tape-online-replies/scale.md#length-movement-and-time-on-the-same-input)

## Quantifiers and cost

Fix a rational $`0\lt\nu\lt1`$. There is one fixed family of stateless Boolean predicates $`P_m`$ with

```math
|\{w\in\{0,1\}^m:P_m(w)=1\}|\le 2^{m^\nu}
\qquad (1)
```

and one uniform deterministic finite-control machine using at most $`O_\nu(n^{2-\nu}\,\mathrm{polylog}(n))`$ transitions on **every** input of $n$ pairs. It returns only

```math
F=\bigoplus_{i=0}^{n-1}z_i
\left(\bigoplus_{e\ge0,\ 2^e\le i}x_{i-2^e}\right)
\qquad (2)
```

at halt. The dyadic kernel comes from [Clifford, Jalsenius and Sach, §4.2](https://theoryofcomputing.org/articles/v015a002/v015a002.pdf#page=15). Their online output requirement is absent.

Use precisely the [erased-buffer model](../tape-online-replies/visits.md#computation) at `c5d406f07184d9442e08a01a52454af20279c827`. The input is one way and pausable with a permanent end marker. The only work tape is initially blank, two way, one head, fixed finite alphabet. Each transition reads at the current heads, can change the old work cell and move by at most one, and can append one query bit, submit and erase for one reply, or do neither. No part of the pending word or its length is readable. No reset or clock is used. We pay elapsed time including **all** work motion, stalls, duplication, writes and submissions. The predicate itself is an abstract oracle with unit-cost reply.

The [earlier (15) and its proof](../tape-online-replies/scale.md#proof-by-charging-submitted-lengths-once), at the same revision, use only $`\log_2 G_m=O(m^\nu\log n)`$ for $`1\le m\le n^2`$ in the count application. Under (1) the [two indicator bounds](../tape-online-replies/prices.md#counting-positive-words) give $`\log_2 G_m\le1+m^\nu/4`$ for **all** lengths. Thus the same argument, including nonpowers of two in the length sum and ignoring empty submissions, gives

```math
\max\!\left(\text{work moves},\sum_i m_i\right)
  =\Omega_\nu(n^{2-\nu}/(\log n)^{3/2})
\qquad (3)
```

off mass $`2^{-\Omega(n/\sqrt{\log n})}`$ under the independent fair law. Either a length or movement above the quadratic cutoff already suffices. The upper comparison below takes (3) as a candidate lower bound, with no new factorization claim. In particular the **upper bound alone** precludes any fixed positive improvement of that exponent valid for every family obeying (1).

## Query format

For $`n\ge2`$ take

```math
h=\lceil\log_2 n\rceil,\quad m=2^h,\quad
b=2^{\lfloor\nu h\rfloor-2\lceil\log_2 h\rceil},\quad
D=1+b,\quad k=m/b .
\qquad (4)
```

Use sufficiently large $h$ so that $b$ is a positive integer dividing $m$, $`D\le m/2`$, and $`2b\le m^\nu`$. We have $`b=\Theta_\nu(m^\nu/h^2)`$. Smaller input lengths are finitely many and can be handled in fixed control after reading them, retaining only the bounded initial segment until the length case is known. All nonpower query lengths and unused small lengths reject in the count example.

A word at a used length $m$ consists of two halves. In each, the first $D$ positions are variable and the remaining $`m/2-D`$ are the fixed tail for that half. For the count example use two zero tails. On prefixes $`0u,0v`$ with $`u,v\in\{0,1\}^b`$ and correct tails, the reply is

```math
\bigoplus_{j=0}^{b-1} u_j v_j .
\qquad (5)
```

Reject all other addresses in this example. At most $`2^{2b}`$ words can be positive. In fact the count is $`(2^b-1)2^{b-1}`$, by pairing opposite values in a coordinate selected by a nonzero $u$. Thus (1) holds. The first bit leaves space for a separate use in the **different** comparison with circuit restrictions. Nothing in the sweep schedule requires the particular zero tails if the correct ones are available on the work tape.

## Exact schedule on one physical head

Extend both data tracks by zero from position $n$ through $`2m-1`$. For each $`0\le e\lt h`$ and $`0\le q\lt k`$ ask (5) with

```math
u_j=x_{qb+j},\qquad v_j=z_{qb+2^e+j},\qquad 0\le j\lt b .
\qquad (6)
```

Take the XOR of the replies in finite control. For every term in (2), $`i-2^e`$ has a unique quotient $q$ and remainder $j$ modulo $b$. Conversely (6) with $`qb+2^e+j\lt n`$ gives just that term, and every other lane is zero. This works for lags smaller than $b$ as well. A request interval straddling two blocks still occupies a single interval of the stored tape. The schedule uses no data-dependent addressing.

Here are implementation details to fix the physical price.

1. **Copy and measure.** Store one pair per successive cell, with a left delimiter and a binary length counter on another track beside the advancing copy position. Pause the input while incrementing and shifting the counter one cell. The counter grows to $`O(h)`$ bits. At the marker compute (4) by ordinary integer arithmetic on $`O(h)`$ bits, with the numerator and denominator of $`\nu`$ fixed in control. In particular $`\lfloor\nu h\rfloor`$ needs no oracle. Extend the tracks with the indicated zeros. Provide a template track of $m$ cells with both tails at their absolute offsets, zero here. Reserve a right delimiter at $`2m`$. The input stays on its marker thereafter.
2. **A moving work area.** A constant number of tracks is a product alphabet on the same tape. At any current data cell the active indices, endpoints and counters occupy a delimited interval of polynomial length in $h$ on scratch tracks, with a mark at the data cell. A binary comparison or update can be made by polynomially many traversals of this interval, returning to the mark. To shift it one cell, copy from the far end toward the near end when shifting right and in the reverse order when shifting left. Clear the vacated endpoint. A carried symbol and bounded local moves suffice at each copied cell. Other tracks stay put. Thus a unit advance of the marked position, with local arithmetic, takes $`\mathrm{poly}(h)`$ actual head steps. The same device works for the initial counter and through the returns. No fixed alphabet symbol is asked to hold an unbounded index.
3. **Four forward passes per query.** Use fresh scans of the $`2m`$ stored positions, each followed by a full physical return. In order, append the first tag zero and the selected $x$ interval, the first tail at offsets $`[D,m/2)`$, the second tag zero and the selected $z$ interval, then the second tail at offsets $`[m/2+D,m)`$. The largest data offset used is at most $`m-1+m/2`$. Intervals are tested against the current scan counter. Tags can be written at stationary steps. At each selected position return from the counter to the marked work cell to append the bit. Repeated use of a cell in another call is paid again. Submit only after all $m$ appends, erase, incorporate the actual bit and increment the loop indices. No nested call is required.

The moving area may extend beyond a delimiter on separate tracks. Copying, padding and preparing the zero tails cost $`O(m\,\mathrm{poly}(h))`$. The $`hk`$ calls each have exactly $m$ appends and one submission. The four passes and returns traverse $`16m`$ unit intervals of the data layout per call before local overhead. This charges even empty parts of a scan and every return to the start. Total time is bounded by

```math
O_\nu\!\left((m+h\,m^2/b)\,\mathrm{poly}(h)\right)
=O_\nu(n^{2-\nu}\,\mathrm{polylog}(n)).
\qquad (7)
```

For these sweeps both repeated movement and actual writes already cost $`\Omega(hm^2/b)`$. The comparison is at the exponent level. The same clock covers a replacement of template initialization by $`O(m\,\mathrm{poly}(h))`$ sequential work.

## Checks and scope

[Blocks.lean](Blocks.lean) proves `partition_blocks`, `padded_shift` and `delayed_blocks` over an additive commutative monoid. In the last lemma take binary addition and let $`f(e,i)`$ vanish before lag $`2^e`$ or at and beyond $n$, and otherwise be $`z_i x_{i-2^e}`$. The reindexing is exact. The file also checks `common_template`, a separate finite pigeonhole result for the circuit comparison. All four axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. With Lean 4.19.0 and the built adjacent Mathlib checkout `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run from the repository root

```sh
F="$PWD/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-price/Blocks.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
 "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F")
```

Run `python3 -B layout.py` here. [The layout audit](layout.py) enumerates every input length within $`2\le h\le6`$ and every dyadic block width through $`m/4`$. For the 258 layouts it checks 29,664 query shapes, 1,692,864 append slots and 27,085,824 unit intervals at the scan level. Exactly 43,284 valid lag edges are counted, once each, with 30,140 additional zero lanes. This test checks positions independently of data. Neither the finite enumeration nor Lean certifies the finite-control implementation, the earlier lower bound or the asymptotic cost.
