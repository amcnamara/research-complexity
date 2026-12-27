# Why the late rows need few changes

This tests the exact [late-row experiment](../tape-update/motion.md) at `e734494c45afdea9f450269a8e95bd4110ac87fe`. [CHECK's verdict](../tape-check-suffix/review.md) at `62e6fa176bf3bf2739bbb1c297d37994e877b299` covers the sampled YES property and the suffix **movement** tail only. The deterministic starting view of each request is the same for incompatible futures. The construction below is a separate hand argument.

## Bound on the original samples

Use the same $`N=2^n`$, $`S\ge n^2`$, $`S\log S=o(N)`$, $`L=\lfloor\log_2 S\rfloor`$, $`H=\lceil\log_2 L\rceil`$, $`R=2^{\lceil\log_2(1024SH)\rceil}`$, $`w=2^{3H}`$, $`u=L-6H`$ and

```math
D=w\left\lfloor\frac{S(L-10H)}w\right\rfloor,\quad
d=\lfloor D/R\rfloor,\quad
1\le k\le\min\left\{\frac{SH}{64L},\frac{N}{2R}\right\}.
```

A uniform $D$-bit payload $X$ has $d$ complete rows $`X_j`$ and a possible remainder. The free prefix is $`P_X=X0^{N-kR-D}`$. Each new row is a hidden choice of one complete row, and all $k$ choices may repeat. For fixed $X$ every splice at **row boundaries** among the samples is still YES. In particular, requiring different answers on such cross-splices gives no separation among these histories. Exact residuals may still differ on other continuations.

**Positive control.** For all sufficiently large parameters there is a fixed finite-control implementation with free prefix preparation, exact on **all** suffixes of the prescribed length, with the following costs. Except on a set of payloads of probability at most $`1/(2d^2)`$, it has, simultaneously on **all** sampled choices from the given payload,

```math
T=O(kdR)=O(kSL),\qquad E=O(kd\log d)=O(kL)=O(SH).
```

Here $T$ counts unit work-head moves and $E$ counts distinct work cells with any change through the single decision. On these paths all edits can set fresh blank cells once. The construction uses no time bound on the other continuations. It preserves the option of running any exact fallback there. In particular a claim of forced $`\Omega(SL)`$ edits with high probability on the late-row law would be false, even with polynomial travel on the tested paths. For growing $k$ the movement scale coincides with the earlier lower bound on most samples.

## A short prefix of each row can be arbitrary

Put $`a=\lceil5\log_2 d\rceil`$ and $`s=da`$. Since $`d\le L/(1024H)`$, eventually $`a\le6H`$ and $`s\le u`$. Allow any first $s$ bits of each requested row, provided all remaining positions of that row equal a single selected $`X_j`$. Every such table is still YES for the **original** threshold.

Indeed use the packed circuit in the [parent construction](../tape-update/motion.md#a-prefix-and-its-possible-continuations), with the first group containing exactly the first $u$ column indicators. Their subset ORs already supply arbitrary replacements on the initial $s$ positions of the first subrow. A common mask selects that subrow and those columns. It uses its existing indicators and a subset OR. Above the row wires, three gates per requested row multiplex its replacement and the old wire using the mask and its shared negation. Keep the entire original payload including the independent remainder. With free input and output wires, binary AND and OR, unary NOT, unrestricted fan-out and either treatment of constants, the count is at most

```math
D/u+\lceil w/u\rceil 2^u+6(d+1+k)+3k+O(n+w+R/w+D/w)\ \le\ S .
```

The gap $`S-D/u\ge4SH/u`$ covers $`9k\le9SH/(64L)`$ and all remaining overhead, which is $`o(SH/L)`$. The shared zero may be synthesized if necessary. The proof uses only the exact threshold's existing slack.

## The walk

For each $`j=1,\ldots,d`$ call positions $`(j-1)a,\ldots,ja-1`$ of a row band $j$, with positions numbered from zero. Prepare $d$ consecutive records. Record $j$ contains

* a log of $k$ empty slots, each with a static copy of band $j$ of $`X_j`$, $a$ blank cells for raw data and a blank cell for the comparison result,
* the static tail of $`X_j`$ from position $`ja`$ to its end.

Use separate cells for immutable data, flags delimiting records, slots and bands, and the blank fields. The whole layout depends on the common past alone. The free preparation may keep the prefix itself, parameters for the fallback and a left boundary. A record costs $`O(R+ka)=O(R)`$ cells. All traversal, including the return, is by ordinary unit moves.

At the start of a request go to record one. At record $j$ find the first unused slot in order. Consume the next $a$ bits, writing a nonblank code for each bit at the given slots as it is compared to the adjacent static bit. Keep equality so far in the control. Write the result in this slot and traverse the remaining slots without consuming.

* On inequality, skip the static tail with input paused and try the next record. If the last test has failed, switch to the fallback.
* On equality, compare the remaining $`R-ja`$ bits to this record's static tail. On the first mismatch stop **before** advancing past the bad bit. Otherwise return to the start for the next request or accept at the marker.

Exactly one band has been consumed at each preceding record. Hence this test uses the correct band regardless of prior results. The index of the record and the distance into its tail are physical positions. Finding the empty slot and completing a comparison require only fixed markers and finite flags. Unused cells of the log stay blank. There is no call to a table on an unvisited region.

At the end of a successful request, the row has an arbitrary prefix of length $`ja\le s`$, then precisely the tail of the selected row. The enlarged YES test above justifies accepting any sequence of successful requests, including a sequence of inconsistent early bands. No NO table is accepted by this shortcut.

**Lossless fallback.** The logs are queues in request order. Take the first unused logged slot of record one, then of record two if the first test failed, and so on up to a match. Concatenate those raw bands and the known tail at the match, repeating for subsequent requests. This recovers all earlier completed rows. For a failure of all tests the last request contributed exactly the logged bands. For a failed tail, mark the point of failure at entry to the fallback and use just the successfully compared portion of that known tail. The mismatching symbol is still under the input head. The last logged request is identifiable from the record-one log. Thus the full input can be recovered, including the unread portion by an ordinary forward copy. A fixed simulation can supply this stored stream to the original exact decider. One work tape suffices by interleaving tracks and walking between marked positions. This is a preservation argument for an arbitrary exact continuation, with no efficiency claim on fallback paths.

**Probability and costs.** For every band $j$ ask that the $d$ rows have distinct strings in that band. Failure for any band has probability at most

```math
d\binom d2 2^{-a}\ \le\ 1/(2d^2).
```

On a good payload a request for row $i$ fails each earlier band test and matches at $i$, with the entire remaining tail correct. The argument is simultaneous for all sequences, including repetitions. Each trip touches at most $`O(d(R+ka))`$ cells counting its moves. It changes at most $`d(a+1)`$ fresh cells for that request and never changes them again. This proves the bounds.

The sample law supplies at most $`k\log_2 d`$ bits of new entropy given the prefix. The construction does not claim that its larger log is optimal. It shows why even many long compulsory trips do not force a comparable footprint of changed cells. The next test needs a different source of incompatible continuations.
