# A shortest description with local access

The [real rank](trace.md) charges emitting each new bit numerically. How much does a replacement that answers one requested bit actually need? Fix the strip and order. The sender sees the assignment and writes a fixed-length binary message **before** a query selecting one of the distinct new bits. A decoder knows the strip, order and query, with no raw readings or other assignment-dependent data. It must answer exactly. A probe is a single addressed message bit. Addresses are chosen from the public data and query alone. Both maps may be nonlinear. There is no randomness.

For the [blocks in (5)](result.md#even-a-priced-test-of-the-new-bits-can-be-cheap), define

```math
f(0)=f(1)=0,\qquad f(2)=1,\qquad f(s)=s\ \text{for }s\ge3.
```

**Claim.** The exact minimum message length is $\ell=\sum_J f(\lvert J\rvert)$. Three nonadaptive probes suffice at this minimum for every order. Two suffice at an order minimizing the [number of maxima](trace.md#sharp-minimum) for each given side-pivot budget. For one six-triangle order three probes are necessary even with an arbitrary encoding at minimum length.

## Information and retrieval

On a block of length $s$, the new answers are a binary linear map of the $s$ side bits. Formula (5) determines its kernel, since the OR vanishes exactly when all answers vanish. The rank is precisely $f(s)$. Different blocks have independent side labels, so the image of the full answer tuple has size $2^\ell$. Distinguish any two tuples by a query on which they differ. This proves the lower bound without a probe restriction.

For a block of length two store its one pair parity. Shorter blocks require no bits. For a longer exterior arm store all nonempty prefix parities in arm order. For a longer gap block store its pivot bit and the nonempty prefix parities of each of the two arms separately, starting at the gap. A missing prefix means zero. This uses exactly $\ell$ bits. An interval inside an arm takes two prefix reads. A gap query uses the XOR of two prefixes, plus the pivot bit when the gap is included. This suffices for three reads even for highly interleaved arms.

For fixed pivot locations and directions choose an order finishing the longer arm at each gap before starting the other. These choices simultaneously minimize the real rank, as in [the trace proof](trace.md). For each long gap block store the pivot bit and the nonempty prefix parities of the concatenation of the two arms in that order. An interval inside either arm is still an interval. Both growing arm segments together always form one prefix of this concatenation. Each query therefore needs at most two reads, including the possible pivot. This applies in particular to the optimal locations and directions.

All these messages can be written with linear work in the strip length. The public addressing rule takes interval endpoints and a possible missing index as the query. A list of block offsets and arm directions needs linear entries. A reader starting from stage and mark instead may store a public move order and compute those indices by replay, or pay for a separate index. The probe count excludes computation on public data. Arbitrary simultaneous decoding is not charged to a single query.

## An order where two probes fail

Take $m=6$ and remove $T_4$ by its side $b_4$. Remove the remaining triangles in order $3,5,2,6,1$ by the crossing nearest the gap. This is one block of size six. Put $h=b_4$, and write $X_k$ for the parity of the first $k$ moved sides after the gap. The crossing and side reports for the gap include the four pairs

```math
X_k,\qquad X_k\oplus h,\qquad k=2,3,4,5 .
```

All eight are distinct new bits. The left arm also reports the last two left links together, giving another new bit

```math
b_2\oplus b_1=X_2\oplus X_3\oplus X_4\oplus X_5 .
```

Suppose six message bits and at most two nonadaptive probes suffice. All $64$ answer tuples must have distinct messages, so under uniform side bits every message occurs equally often. Each queried nonzero parity is balanced. Every balanced Boolean function of at most two uniform independent bits is one of the two literals or their XOR, up to complement. The answers as functions of the message are therefore affine over the binary field, even for a nonlinear encoder.

Represent each linear part by a two-element set, adding a common dummy index to singleton supports. This is a linear embedding on supports, appending their size modulo two. Addition is symmetric difference. Distinct nonzero side parities give distinct edges since they cannot agree or be complements on all side assignments.

Each of the four edge pairs above has the same nonempty symmetric difference, the linear part for $h$. A four-element difference has only three partitions into two edges. Hence the difference has size two. Each pair must join the two fixed difference indices to one common third index, different for each pair. Consequently the symmetric sum of the four edges for the $X_k$ contains all four third indices. It cannot represent the edge required for $b_2\oplus b_1$. This proves the lower bound. The argument leaves adaptive access and additional storage open.

[blocks.py](blocks.py) checks the binary ranks against direct spans on all orders through six triangles and checks the specified nine queries within the thirteen new bits on this example. The proof concerns a different resource from simultaneous maxima. It gives no scalar lower bound. For comparison, Dhamapurkar, Pawar and Radhakrishnan study [static set membership, Section 1](https://arxiv.org/pdf/2112.14954v1#page=1) and [ICALP 2022](https://doi.org/10.4230/LIPIcs.ICALP.2022.52). Their sparse subsets and probe models do not impose a uniform full message space for the parity tuples here. We use no set membership lower bound. Novelty of this particular access separation is unresolved.
