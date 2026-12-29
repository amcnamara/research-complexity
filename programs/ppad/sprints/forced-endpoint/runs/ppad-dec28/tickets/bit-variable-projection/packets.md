# An upper bound allowing all requests to collide

This is a sufficient condition on a **restricted** set of old prints. It uses the physical read construction from [the bank criterion](banks.md). It shows why the number of occurrences of the most popular old name by itself is a poor predictor of the necessary width.

## Hypotheses known at template construction

Use the binary format of that criterion with a fixed set of active argument positions. Write $`b=\lceil\log_2(m+1)\rceil`$. In each proposal separately, partition the argument positions by length alone into packets, each assigned to one of $t$ groups. Fix $`B=2^l`$ with $`0\le l\le b`$. A packet has $`r\ge B`$ requests. The following conditions must hold for the supplied print.

* Within a packet the high $b-l$ bits of the old names coincide. The prefix value is unknown to the printer. All the low $l$-bit parts can vary independently subject to valid names.
* In each group at most three packets have any given prefix. This is a bound on packets, regardless of the number of requests within them.

The partition and group assignment are polynomial-time uniform. No testing or rearrangement of packets by the printer is allowed. Keep the source conditions and allow arbitrary old truth tables. In particular there can be a single packet in each map with a linear number of requests all to the very same coordinate.

**Claim.** With $a$ denoting the total number of active old arguments and $f$ the number of packets in the two maps together, the width can be taken to be

```math
       M=O\left(m(1+t)+a(1+l)^2\right).
```

The physical occurrence cap is three across both maps and the locality is two. The mutual graph is a uniform subdivision plus isolates and the blank loop, with zero and the first $m$ label positions preserved. At $`t=O(\log(m+1))`$ and $`l=O(\sqrt{\log(m+1)})`$, this gives the target width and $`O(m\log^2(m+1))`$ total printed bits. When both are bounded the width is linear and the print costs $`O(m\log(m+1))`$.

## Accounting

Pad the current data to $`2^b`$ bits. Make one separate copy per group with fixed binary buffering. These are segments of a single bank at each evaluation, rounded up to a power of two number of segments. Preparing it takes $O(m(1+t))$ wires and gates, and all fan-outs before the bank are fixed. For each packet read the entire block by the following $B$ addresses, in order. At position $i$ use its constant group number, then the **literal high bits of member $i$ of the packet**, then the constant $l$-bit ordinal $i$, for $`0\le i\lt B`$. Prefix agreement implies that the returned array is exactly the selected block, including zeros in padded positions. Each packet reads any coordinate of this bank at most once. Hence every segment coordinate is read at most three times by its group.

In each packet use a succession of fixed circuits in parallel on chunks of at most $B$ requests, sharing the selected block by ordinary buffers. Use the [fixed sort and scan](upper.md) at scale $B$ on the low parts, padding the last chunk with repeats of address zero if needed. There are at most $2r/B$ chunks. Including the copies of the array this costs $`O(r(1+l)^2)`$ gates per packet. This step also covers $l=0$ by ordinary broadcasting. Ignored real arguments are still counted. All padding, permutations, levels and fan-outs outside the bank are determined before receiving the old bits.

Use these evaluations directly in [the physical compiler](upper.md) with [regeneration of the shared bank bits](banks.md). The only source parameters needed as ordinary gate data are the old truth positions and the low parts, since the high parts enter exclusively as bank selectors. Thus the number of parameter trees is at most $8m+al$. The arrays supplied to the reads use the usual nonzero masking. At zero none of the reads can affect an offset. Reserve the activity, clock and flag copies for the displayed size bound. The old first step at zero still uses only the old entry-zero bits. This proves the stated width and every physical use claim.

For clarity, let $Q=O(1)$ denote the number of outer slots. A high bit at one of the first $B$ positions of a packet is a name literal once in that evaluation. Each old map is evaluated twice in the first trace. Each read wire has at most four occurrences in the local computation, checking both registers and growing each once in its respective direction. Each such occurrence has at most two refresh rows per link in the outer compiler. Thus an individual old high bit occurs at most $16Q$ times **jointly** and at most $16Q$ times in either proposal. It never appears in a parameter tree. Other high bits need no copies. The low name bits and old truth positions use at most one positive forward copy each and zero backward. Keep the active set fixed, so arities and header padding need no copies.

Write $U=16QfB(b-l)$ and $V=8m+al$. The numbers of variable positions in the forward and backward lists are bounded by $U+V$ and $U$, respectively, with **joint** bound $U+V$. There are at most $3M$ genuine input positions and $8M$ truth bits. With all name slots reserved the full print takes $`4M\lceil\log_2(M+1)\rceil+12M`$ bits plus logarithmic framing. These figures do not charge a computed regrouping of the addresses.

## Controls and failure on the unrestricted cube

Run `python3 -B packets.py`. The three packets have five, three and four members for a block of length two. All 4,096 synthetic choices tested give the correct bits with at most three reads per bank coordinate, even with twelve requests to one old coordinate. This is a control of the lookup part alone.

A fourth packet in that group with the same prefix consumes a fourth read, even on identical inputs. A packet with unrelated high bits can give the wrong answer. For instance with data $0,0,1,1$ and names $0,3,2$ the two fetched positions are $0,3$, so the last low index returns zero where it should return one. Neither counterexample precludes a different design. In particular the packet assumption is absent in the full ticket.
