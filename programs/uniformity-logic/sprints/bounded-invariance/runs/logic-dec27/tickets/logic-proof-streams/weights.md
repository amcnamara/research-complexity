# How much can different emitting sweeps carry?

**Candidate threshold.** Use the [original host, writers and oracle convention](order.md#common-conventions). Keep all $W$ checks. For successful custom outputs number only the sweeps that print bits, in chronological order. As in the [upper bound](order.md#applying-this-to-actual-sweeps), charge at a cut just after a bit

```math
 \#\text{live names}+\#\text{variable slots already supplied to the unfinished atom}.
```

The second term counts with multiplicity. In the ordinary language it vanishes. The host's squared arity cap counts **all** arguments, including constants, separately from this additional statistic.

For each length $m$ let $`a=L(m)`$. Use a list of $`r(m)\le c a`$ nonnegative integers $`h_j(m)\le a^2`$. Assume the list is obtainable from the binary length in deterministic polynomial time in $m+2$ and squared work. It can be arbitrary across lengths. Write $W[h]$ for the subclass with at most $r(m)$ emitting sweeps and the above charge at most $`h_j(m)`$ throughout emitting sweep $j$ on every successful custom run. This is a promise on competitors. No filter enforcing it is added. Put

```math
 H(m)=\sum_{j=1}^{r(m)} h_j(m).
```

1. If $`H=O(a^2)`$, then $`P(Q)\Rightarrow P(W[h])`$ and $`E(Q)\Rightarrow E(W[h])`$ ordinarily and at every common charged oracle. The [schedule proof](order.md#applying-this-to-actual-sweeps) even allows the sums of realized maxima to be bounded per machine, with no computable list.
2. If $`H/a^2`$ is unbounded, there is a **recursive** common charged oracle $O$, possibly depending on the list rule, with
```math
 P^O(Q)\qquad\text{and}\qquad \neg E^O(W[h]).
```
The positive side even allows one writer with a computable polynomial per code on the sound competitors. On the negative side we may restrict to forward emitting sweeps, silent returns, **pairwise disjoint name sets** in the different sweeps and no literal crossing between sweeps. A recursive jump into this subclass witnesses failure against unclocked polynomial-time targets. See the [common timeline bound](layers.md) and the [oracle stages](gap.md).

Thus the test for validity at **all** common charged oracles is exact. In the equal case it is $`r(m)h_1(m)=O(a^2)`$ (zero at an empty list). In particular with $`h_j=a^2`$ even unboundedly many emitting sweeps along a very sparse subsequence suffice for failure, although the total number of sweeps is always logarithmically bounded. This gives $`P^O(Q)\land\neg E^O(W)`$ in the original classes, so also failure of both like-for-like implications. It does not distinguish existence of short proofs from computability of writers **within one class**. It does not claim a charged upper bound using only recurring names while ignoring unfinished atoms, or an ordinary separation.

## Parameters for the hard case

Choose lengths along which $`H/a^2`$ tends to infinity. Set $`v=a^2`$ and $`b=\lfloor\sqrt H\rfloor`$. Call sweep $j$ heavy if $`h_j\ge b`$. The remaining sum is at most $`ca b=o(H)`$. For each heavy sweep give a lane of weight

```math
 s_j=\lfloor h_j/32\rfloor,\qquad
 u=\min_{\rm heavy} s_j,\qquad S=\sum_{\rm heavy} s_j .
```

Along the chosen lengths,

```math
 u/a\longrightarrow\infty,\qquad S/a^2\longrightarrow\infty,\qquad
 u\le s_j\le v .
```

Use only lengths with $`a\ge 2`$, $`b\ge 32`$, at least one heavy sweep and enough room for the input below. Other lengths can return the fallback. All these tests and the sums are elementary in the stated resources. Write $g$ for the number of heavy lanes and $t=a$ for the number of rounds.

### Two local tables

Use one bank per pair (round, heavy lane) ordered first by round and then by lane in increasing sweep order. Each bank has $a$ consecutive key coordinates. A key label includes its coordinate and an $8v$-bit value. In each lane order the $ta$ keys first by round and then by offset within the bank. Between consecutive keys in this order put a vertex, and add a start and an end vertex. Each vertex label includes its lane, position and an $`8s_j`$-bit value. No vertex belongs to two lanes.

- $G$ gives one bit for each pair of labels from distinct key coordinates of the same or neighboring banks, in increasing coordinate order.
- $R$ gives one bit for each triple comprising a key label and labels for its adjacent left and right vertices in its own lane.

A joint witness chooses one value at every key and vertex coordinate with all specified edges and triples present. Write $`G_x`$ for exactly the edges from one key vector $x$, and $`R_{x,y}`$ for exactly the triples from $x$ and one vertex vector $y$. All other entries of these respective tables are zero. We also use completely arbitrary bit tables of these formats. A safe pair of tables means one without a joint witness.

Use separate raw words for each transducer index $i$ and $m$. For example start with a zero and a type bit followed by $`1^i0`$ and the length-framed canonical binary $m$. Use $`L(tga)`$ bits per key coordinate index, starting at one. For $G$ append two ordered indices then both values. For $R$ append one index then the key, left and right values in order. Check lengths and ranges exactly. All raw words have length between $8v$ and $`O_i(a^2)`$. Two vertex labels in one lane at consecutive positions specify a single key coordinate. This will control the number of extra bits needed in the second sampling.

## Direct sweeping source

For each transducer index $i$ the same source $`D_i`$ works for all clock and expansion exponents. A custom proof supplies a key vector $x$ in **bank order**, $8v$ bits per key, then zeros to length $m$. This fits at all sufficiently large selected lengths since $`8vtga=O(a^5)`$. Use the actual length, with no change of scale or history padding. This matters for irregular lists.

**Validation.** In forward scan $`e=1,\ldots,a`$ use the key at offset $e$ as anchor in every bank. Test it against all later keys within its bank, and against **all** keys of the next bank. Keep the previous bank's anchor until reaching the end of the current bank, also saving the current anchor when encountered. Query while stationary, checking the full immutable format and padding. Use silent returns. Hence every required edge is tested, using only a constant number of key words and squared query space. A bad proof returns $`\tau`$.

**Printing.** After validation make $r(m)$ forward emitting sweeps with silent returns as needed. Emit the negation of one conjunction of nonempty clauses. In each heavy lane emit, in lane order, one unit clause per key. Its positive atom requests the $R$ bit with the true coordinate and key as constants, and two rows of $`8s_j`$ Boolean variables as the left and right values. Use one fresh consecutive row per vertex, repeating the right row as the next left row. Use disjoint increasing ranges over the lanes. The two endpoints are free. For each omitted light lane position in the list emit instead a single constant-argument tautological clause, for example $`O(0)\lor\neg O(0)`$. This keeps sweep numbering exact even at zero budget. Place punctuation in these same traversals. In particular no partial atom or live name remains at a sweep end.

At any bit there are at most $`16s_j`$ live names and at most $`16s_j`$ variable slots pending, so the charge is at most $`32s_j\le h_j`$. The small-budget dummy clauses cost zero. Total arity, including the full key and prefix, fits $`O_i(a^2)`$. Name retreat fits two adjacent rows. Use large fixed coefficients for all indices, coding, extents, charges, sweeps, movements and printing. One can store the list itself in squared work. All invalid cases and small lengths respect the original host. There are only $`O(a)`$ sweeps altogether.

For every $x$ denote this supplied full proof by $`z_x`$ and the specified text by $`F_x`$. On $`G_x`$ the output is always $`F_x`$, independent of $R$. On arbitrary tables **some** custom proof at this length gives a false output exactly when there is a joint witness. A successful proof supplies the keys. Falsifying its negation supplies one value per vertex satisfying all the triples. In the other direction these same choices give the proof and falsifying assignment. This argument needs literal equality of neighboring rows only within each lane. On a planting $`G_x,R_{x,y}`$ the very same $`F_x`$ is false.
