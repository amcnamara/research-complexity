# A lower bound even with unrestricted feedback

On the full unique domain the successor-first cost in three messages is at least $`\Omega(m(\log m)^{1/3})`$. This improves on using only the [unrestricted-interaction lower bound](https://github.com/amcnamara/research-complexity/blob/feeaa95a05955faec618b5bef4e2cda3d7f782c1/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-interaction-gap/decision.md). It leaves a gap to the [square-root upper bound](batch.md).

Here we use the [earlier equality restriction](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/wiring.md), with its ordinary fixed order. In this restriction the answer on pairs of arrays of $p$ letters, each letter of $n$ bits, is the parity of the number of initial agreements, provided all later letters differ. Both inputs range independently over all arrays before imposing that promise. The print has width $`4n+L+2^L`$ with $`L=2p+1`$. The clock and both literal tests on every entry and exit make the two edges of a comparison present precisely on equality. A public bit marks odd boundary indices. Thus every pair used below forces the specified colour with a unique other endpoint.

Take $`p=\lfloor(\log m)/3\rfloor`$, $`n=\lfloor(m-L-2^L)/4\rfloor`$, zero padding and sufficiently large $m$. Put $`Q=2^n`$. For any fixed number $`r\ge1`$ of alternating messages, either fixed starter and the last receiver deciding, this restriction has worst-case cost $`\Theta(n p^{1/r})`$. All messages may have freely signalled lengths. In fact a capped three-message protocol of total cost $D$ must satisfy

```math
             p\lt \left(3+\frac{16D}{3n}\right)^3. \qquad (9)
```

## Restricting a whole message

This is an adaptation of the [Grigni–Sipser restriction, Lemmas 5.3, 6.1 and 6.2](https://www.cs.emory.edu/~mic/papers/2b.pdf#page=8) and the [previous differing-bit record](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/prefix.md#a-deterministic-restriction-argument). An entire next message can consume much more than $n$ bits. We prepare several possible interval lengths **before** restricting its sender. Crucially, the other holder can still use the original class to avoid all later matches.

At a fixed transcript keep a consecutive interval of length $k$ and a set $C$ of its words with

```math
                       |C|\ge Q^k 2^{-n/4}.
```

For each $`z\in C`$ there is an input on each side showing $z$ in that interval. The two collections lie on the respective sides of the transcript rectangle. All earlier positions have one common fixed prefix. At every later position the two sides have disjoint sets of letters. Initially take all words with $k=p$. In particular all diagonal pairs are promised. A partial protocol can be extended arbitrarily away from reachable inputs. All communication charges below use actual promised runs.

**Trim only the next sender.** For each boundary after $j$ letters in the interval, discard as potential senders the words with no mate in $C$ agreeing through $j$ and differing everywhere afterward. If a prefix has any bad word, all its $C$-suffixes agree with that bad word somewhere. For $j\lt k$ this covers at most $`(k-j)Q^{k-j-1}`$ suffixes per prefix. For $j=k$ the empty suffix always works. Over all boundaries at most $`k(k+1)Q^{k-1}`$ words are lost. At least half remain by the displayed size bound since $`p=O(\log n)`$. Mates are chosen in the original $C$.

Assume $`D\le np`$, since larger budgets already satisfy the claimed lower bound. Choose the most frequent next length $a$ among the remaining senders and then a most frequent message of that length. The retained set $R$ satisfies

```math
              |R|\ge Q^k 2^{-n/4-1-a}/(D+1).
```

Its length and content are fixed by the sender's private input and the previous transcript. No restriction by this message has been placed on the other holder.

**Choose a block.** Set $`g=2+\lceil16a/n\rceil`$. If $g\gt k$, stop and charge the resulting loss of length below. Otherwise let $`h=\lfloor k/g\rfloor`$. Split the first $gh$ positions into $g$ consecutive blocks of length $h$. In the tree of these blocks for $R$, some node has at least

```math
             Q^h 2^{-(n/4+1+a+\log(D+1))/g}
```

children. Otherwise multiplying the branching bounds and $`Q^{k-gh}`$ choices of leftover letters contradicts the size of $R$. Fix the prefix at this node. For each distinct child choose one word in $R$ and a mate from $C$ at the boundary immediately after the block. Use the chosen word on the sending side and the mate on the other side.

For each remaining suffix position record a bit where these two letters differ and the sender's value there. At most $`(2n)^p`$ records arise. Keep a largest common record. Now **every** retained sender and **every** retained opposite input differ at all those positions. Earlier fixed and disjoint positions persist. The block words index a new diagonal for the extended transcript. Its density loss in bits is at most

```math
 \frac{n/4+1+a+\log(D+1)}{g}+p\log(2n)
 \le n/8+o(n) \lt n/4.
```

Here $`n/4+a\le gn/8`$ and the overhead is uniform in $`D\le np`$. This proves the invariant with $k$ replaced by $h$. Discarding non-mates *after* taking a long message class could instead lose that entire class.

## Finishing with a private output

After the last message even one remaining position is too many. If $`k\ge1`$ then $`|C|\gt Q^{k-1}`$. Two words share the first $`k-1`$ positions and differ at the last. Fix the receiver's input from one word. Using the two respective sender inputs gives initial agreement lengths differing by one, with complete disagreement later. These are both promised and have the same transcript and receiver input. This proves a contradiction for a single output bit.

Thus at some message the block length would drop to zero. Nested integer division gives $`p\lt\prod_i g_i`$ through that message. The chosen lengths have sum at most $D$ since even the stopping message is reached on a promised diagonal. Pad any missing lengths with zero. Bounding each factor by $`3+16a_i/n`$ and applying the arithmetic-geometric mean inequality gives $`p\lt(3+16D/(rn))^r`$, including (9).

In particular if the second message has at most $b$ bits and there are three messages, we have the stronger inequality

```math
           p\lt(3+16D/n)^2(3+16b/n).
```

It follows directly from the three individual factor estimates, including a possible early stop. For $`b=O(m)`$ and $`n=\Theta(m)`$ this forces $`D=\Omega(m\sqrt{\log m})`$. More generally for $`b\le m(\log m)^{1/3}`$ the same inference gives $`D=\Omega(m\sqrt{(\log m)/(1+b/m)})`$. Thus reaching the cube-root scale would require middle messages of that same order on some pairs.

For the upper bound put $`h=\lceil(p+1)^{1/r}\rceil`$. Partition the possible boundary locations into at most $h$ consecutive intervals as evenly as possible. A sender provides the letters at the separating comparisons and, after the first time, the index of the interval just found. The receiver locates the next interval using its own samples. After $r$ steps the interval has at most one possibility. This takes $`O(r(nh+\log(p+1)))`$ bits and polynomial gates for fixed $r$ by direct name decoding and multiplexing. The price is tight on this restriction. On the new [private matching family](ordered.md), prior disclosure of order and sampled exit letters by the successor holder also allows the three levels of sampling. The predecessor can sample additional full letters in its reply, and the successor can send the remaining interval in the third message. The predecessor then tests entry at the first failed exit itself. This explains why the new linear lower bound for the opposite starter need not extend to the fast direction.
