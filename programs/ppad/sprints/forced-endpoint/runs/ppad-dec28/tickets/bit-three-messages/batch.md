# One reply selects the interval

**Candidate.** Give the first message to the successor holder. On the full unique domain the worst-case deterministic cost in three messages is at most $`O(m\sqrt{\log(m+1)})=o(N)`$. The middle message uses only $`O(1+\log\log(m+2))`$ bits. The final receiver decides the colour privately.

## Observations

Use the [mutual-edge convention](https://github.com/amcnamara/research-complexity/blob/ff306f978c022f1e65fe49d45e64eeb0fb2772e1/programs/ppad/CONTROL.md). The holders see the entire respective prints of $S$ and $P$. Every row has two arity bits, two one-based names of width $`\lceil\log_2(m+1)\rceil`$ and four table bits, with zero padding. Therefore $`N=2m(6+2\lceil\log_2(m+1)\rceil)`$. Arity is at most two. Identify repeated arguments locally if necessary. The known source is $`0^m`$ with $P(0)=0$, $`S(0)\ne0`$ and $P(S(0))=0$. There is exactly one other endpoint, meaning a vertex with precisely one of the incoming and outgoing mutual incidences. Output its first bit. Loops, cycles and isolated vertices are allowed. Every answer elsewhere, including on a mixed print, is free.

Let $`x_i=S^i(0)`$. Write $t$ for the length of the true path, with a public upper bound $`1\le t\le T\le2^m-1`$. The full choice $`T=2^m-1`$ always works because there is no incoming edge to zero and a path cannot merge into a cycle. Put $`H=T+1`$ so the first false step is present. All logarithms below are binary.

As in [the earlier exact test](https://github.com/amcnamara/research-complexity/blob/feeaa95a05955faec618b5bef4e2cda3d7f782c1/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-interaction-gap/paths.md#a-test-which-certifies-another-starting-point), the triple $`(j,x_{j-1},x_j)`$ lets the predecessor holder test $`j\le t`$ for $`1\le j\le H`$. Require that the first visit to zero under $P$ from $`x_j`$ occurs at step $j$, and also that $`P(x_j)=x_{j-1}`$. Every true prefix passes. Conversely a pass supplies an incoming mutual edge and a finite first hitting time. Each subsequent mutual step increases that time by one. The graph is finite so these steps end at a sink, which must be the unique sink, of hitting time $t$. Thus $`j\le t`$. Iterating $P$ from a passing vertex recovers the actual prefix. This argument uses both checks and uniqueness.

## Widening the intervals

In [the earlier simulation](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/simulation.md#the-transcript) the parties repeatedly queried the middle of a list of drops by a factor of $`2^m`$. We change the factor and send **all** the tests together. This lets the second message determine the only interval that needs an address.

Let $`a=N/2`$, choose an integer $`1\le b\le a`$ and write

```math
 B=2^b,\qquad K=\lfloor a/b\rfloor,\qquad
 u=\lceil\log(H+2)\rceil,\qquad d=\lceil\log(K+1)\rceil.
```

Use the public catalogue of successor prints, with distinct ordered live names. Let $`C_i`$ be the number with the same orbit through $i$. The actual map has a representative. Starting at $i=0$, mark the first later $`j\le H`$ with $`BC_j\le C_i`$, then restart at $j$. Stop when there is no such $j$. Include zero and $`H+1`$ as implicit sentinels. Since $`1\le C_i\le2^a`$, there are at most $K$ real marks. Consecutive marks $`i,j`$ including sentinels satisfy $`BC_{j-1}\gt C_i`$.

1. **Successor to predecessor.** Send the number of real marks in $d$ bits, then $K$ padded triples in increasing order of marked index. Each costs $`u+2m`$ bits.
2. **Predecessor to successor.** Test all real triples locally. Return the number passing in $d$ bits. The first tests pass and the rest fail. Both parties know the consecutive marks $`i\le t\lt j`$ and their triples, using zero as the initial passing index and the final sentinel as a failure.
3. **Successor to predecessor.** Send just $b$ bits identifying the extension from $`i+1`$ through $`j-1`$, conditional on the prefix through $i$. The predecessor holder knows this prefix, decodes the extension and appends $`x_j`$ from the first message if $`j\le H`$. The first failure $`P(x_{k+1})\ne x_k`$ starting at $`k=i`$ occurs at $k=t$. Even at the sentinel we have the step to $`x_{t+1}`$. Return the first bit of $`x_t`$ locally.

For the last address use the [integer interval rule](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/simulation.md#integer-addressing-without-a-public-list). In lexicographic order of extensions inside the $`M=C_i`$ descriptions, the actual extension occupies ranks $`[l,l+w)`$ with $`w=C_{j-1}`$. Transmit $`z=\lceil lB/M\rceil`$. Then

```math
 lB\le zM\lt lB+M\lt (l+w)B\le MB.
```

Hence $`0\le z\lt B`$ and rank $`\lfloor zM/B\rfloor`$ belongs to the correct extension. This also covers an empty extension.

The three fields cost in total

```math
        K(u+2m)+2d+b. \qquad (1)
```

Taking $`b=\min\{a,\lceil\sqrt{a(u+2m)}\rceil\}`$ proves the stated bound. All lengths include the count, addresses, vertex names, tests' input data and feedback. Nothing needs to be returned after the third message.

## Physical work

In a fan-in-two circuit with fixed gate placement and free fan-out, add identity gates as needed so each field bit has one sender and feeds any number of opposite consumers. This uses at most (1) distinct crossing producers, with $`O(K(u+2m)+2d+b)`$ gates for the interface. A fixed three-block crossing order with the final receiver deciding also simulates a protocol by transmitting each producer once, even if the circuit is redesigned.

A direct bound including local work is $`O((T+1)N^6)`$ physical gates. To see this, retain a flag for each possible record of each successor row. There are $`2+4m+16m(m-1)`$ records per row. Each observed transition eliminates inconsistent records separately by row. The product of the surviving counts gives each conditional count, including part way through a next symbol. The input vertex is already known at that point. The successor holder can compute $l$ by summing the counts of skipped zero branches, and the receiver can unrank by comparing with those counts and subtracting on one branches. The receiver obtains the initial flags by reverse traversal because the constraints are intersections.

There are $`O(m^3)`$ flags and $`O(N)`$ bits per arithmetic register, even after scaling. Filtering, counting, computing the products by binary multiplication and updating the rank take $`O(m^3 N+mN^2)`$ gates per processed bit. Allow $`O(N^5)`$ per vertex for these operations across all its bits, map evaluation by multiplexers, counters and storing the marked triples. The two forward passes, the $K$ reverse tests, the prefix recovery and the extension decoding take $`O(N)`$ passes of length at most $H$. Pad all loops, handle malformed prints or inconsistent ranks by defaults and charge every selector, state update and bit of decoding. These bounds allow extensive local reuse. Polynomial horizons therefore suffice unconditionally for polynomial gate count.

For the full horizon every indexed local bit here uses polynomial space. The counts, flags, triples and loop indices are polynomially many bits. Thus $`\mathsf{PSPACE}\subseteq\mathsf{P/poly}`$ suffices for polynomial total physical size by copying a circuit per requested message bit and for the output. For **these literal fields**, the [previous position result](https://github.com/amcnamara/research-complexity/blob/4499abe35113483844e37647a9618fc7164e4b99/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-efficient-cut/cover.md#why-the-earlier-rule-is-included) gives the converse as a candidate dependency. The left index is recoverable from the first two messages and at most $`2^b`$ continuations through $t$ can each have mass greater than $`2^{-b}`$ given the prefix, with $b=o(N)$ at the chosen scale. The argument even applies if only one among the polynomially many proposed indices works. An arbitrary protocol for the bit has no requirement to expose those indices. The premise for implementing this particular protocol does not settle what an ordinary polynomial separator alone implies.

## First adverse test

On the [old tagged union](https://github.com/amcnamara/research-complexity/blob/20f92a45bda3a1d33e77c70d97682fd66a769936/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-message-cut/gates.md#a-single-family-with-a-cheap-bypass) the tag is locally visible on both sides. On the pair family the predecessor holder sends the index and the other sends back that letter. On the order family the successor holder sends the subset order and every $`h=\lceil\sqrt p\rceil`$-th letter in that order. The other holder finds an interval between sampled equality and inequality, using the sentinels, and sends its index and at most $h$ missing letters. A change inside gives the colour. The cost is $`O(m(p/h+h)+p\log(p+1))`$ with $`p=\Theta(\log m)`$. For either fixed starter use a leading dummy when necessary, otherwise send the decided bit as the third message. Both schedules have polynomial local gate count by decoding the names and multiplexing the letters, and $`O(m\sqrt{\log m})`$ crossing producers with fixed padded slots. Consequently this union cannot rule out either three-message direction. The new protocol needs no tag or inspection for family membership.

## Checks

[Batch.lean](Batch.lean) proves the bound on the number of real marks and correct interval selection from one count, assuming the gap inequalities and the exact test. The earlier [graph proof](https://github.com/amcnamara/research-complexity/blob/feeaa95a05955faec618b5bef4e2cda3d7f782c1/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-interaction-gap/Restarts.lean) and [interval proof](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/Interval.lean) concern those interfaces. The circuit and asymptotic costs are hand arguments.

[batch.py](batch.py) tests all 65,536 pairs of maps on two-bit vertices with all 42 ordered padded records per output represented with their multiplicities. It finds 2,736 unique inputs, including 372 with a loop and 2,664 with an isolate. It skips 62,464 invalid sources and 336 other valid-source pairs. All 32,832 tests of budgets one through twelve recover the correct endpoint and colour. The loop and isolate counts can overlap.
