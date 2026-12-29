# What an interleaved inspection can distinguish

Consider a deterministic adaptive tree. It may compute arbitrarily between probes. Its goal here is only to leave few possible values of a particular table at every transcript. It need never output that table. Logarithms are binary.

## The two blocks

Let $`[m]=\{0,\ldots,m-1\}`$. There are $a$ bands of $m$ rows each and $k$ steps, with $`L=am`$. In each band at each step take two independently variable permutations $`\pi_d,\beta_d`$ of $`[m]`$, where $`1\le d\le k`$. Omit the band index locally. Call the two complete arrays of permutations $X$ and $Y$, respectively. Each ranges over

```math
 U=(m!)^{ak}
```

possibilities. The row at start position $r$ has a word of $k$ letters from $`[m]`$. Write $`\sigma_0`$ for the identity. The words in the band are given by

```math
 \sigma_d=\pi_d^{-1}\circ\sigma_{d-1},
 \qquad f_d(r)=\beta_d(\sigma_d(r)).
```

The **table** $f$ collects these words for all $L$ rows. If $X$ is fixed, the columns of the table recover $Y$ because each $`\sigma_d`$ is bijective. If $Y$ is fixed, the columns give the $`\sigma_d`$, hence all $`\pi_d=\sigma_{d-1}\circ\sigma_d^{-1}`$. Thus there are just $U$ tables. Each occurs on exactly $U$ different pairs. In particular merely counting the printed pairs overstates the logarithm of the answer by a factor of two.

This has a one-gate implementation per step and row, once equality indicators are available. For a test of row $i$ and word $w$, let the initial bits mark just row $i$ in the entire array. In parallel for each band, with no edges between bands, use

```math
 G_d(z) = G_{d-1}(\pi_d(z)) \wedge [w_d=\beta_d(z)] .
```

Until the first mismatch the unique active row is in the original band at position $`\sigma_d(r)`$. After a mismatch none is active. An OR of the last layer is exactly the membership bit $`[w=f(i)]`$. The two variable wire indices of the AND gate can therefore be read as functions of separate blocks.

## Adaptive reads of both kinds

Suppose a print probe returns a bit of a function of $X$ alone or $Y$ alone. A query can choose its function and block from the transcript. In addition allow membership tests $`[w=f(i)]`$, and arbitrary known postprocessing of such a reply at the same cost. Public constants give no information. More generally suppose that, in addition to the two private bit streams, the rest of the replies can be replayed with a tag having at most $K$ possible values. The tag may depend jointly on the two blocks and the run. For memberships in at most $p$ total probes it suffices to take

```math
 K=(p+1)^L.
```

Record for each row the time of its first successful membership test, or zero if there was none. Before that time the answer is negative. At that time the queried word becomes known, so all later tests of this row are answerable exactly. Query addresses are recomputed, including on repeated tests and on branches where the real observer sees only a vertex label. This record is for the counting argument alone.

Take any subset $D$ of printed pairs. Suppose a list at each transcript contains the true table for every pair in $D$ reaching it. If all these lists have size at most $M$, then

```math
 |D|\le 2 U K\,2^{\lfloor p/2\rfloor} M .                     \qquad (1)
```

**Proof.** For each run select the block with fewer reads, using a fixed tie rule. Record which block this is, the entire **other** block, the tag, the answers read from the selected block in chronological order padded to $`\lfloor p/2\rfloor`$ bits, and the rank of the table in the list at the final transcript. A replay knows which stream the next query consults. It consumes another recorded bit only for the selected block. The length of that stream and the stopping time therefore need no separate fields. Once the same transcript is reached, the rank gives the same table. The known block and this table determine both blocks. Counting possible records gives (1).

With all pairs present put $`H=\log U`$. The largest log list at depth at most $p$ is at least

```math
 H-\lfloor p/2\rfloor-1-L\log(p+1).                         \qquad (2)
```

Increasing the tag range by a factor $V$ costs at most $`\log V`$ more. This includes supplying, before any reads, an arbitrary function of the two blocks with range size at most $V$.

The estimate can hold along **one branch at every depth**. For a fixed tree and uniform independent blocks, apply (1) only to inputs whose lists at depth $p$ have log size below (2) minus $c$. The probability is at most $`2^{-c}`$. A union bound through depth $q$ costs an extra $`c=\lceil\log(q+1)\rceil+1`$ bits and leaves at least half the inputs. Pad an early stop by public queries. The same probability estimate holds after conditioning on any fixed random tape of the tree.

## Cost of reading complete permutation pairs

Suppose $`m=2^e`$ and each array entry occupies $e$ addressable bits at known positions. For $`p\le 2kLe`$ inspect both fields in the first $`\lfloor p/(2me)\rfloor`$ band and step pairs, in increasing step order. All earlier steps of a read band are known, so every corresponding column of $f$ is known. With $r$ complete pairs read, the maximum remaining log list is

```math
 H-r\log(m!)\le H-p/2+me+2kL .
```

Indeed $`\log(m!)\ge m(e-2)`$ by integrating $`\log x`$ from one to $m$. The incomplete last pair loses less than $`me`$ bits of saving. Every assignment of the unread permutation columns is possible by choosing the unread second block entries. Thus for these costs, most of the loss of a half bit per probe can really happen. By contrast an oracle for arbitrary **joint** functions could reveal the rank of the table in $`\lceil H\rceil`$ binary queries. Such replies need not admit the short membership record.

## Comparison and verification

The classical transcript partition is in [Rao and Yehudayoff, draft, proof of Theorem 1.7](https://yehudayoff.net.technion.ac.il/files/2016/03/book.pdf#page=19). Here a fixed table is a permutation relation between the blocks. A protocol leaf with joint membership reads need not be a rectangle. The proof counts a separate tag and a list rank. For the growth of binary membership trees compare [Bhaskar, v4, 9 April 2020, Theorem 4.1](https://arxiv.org/pdf/1702.03956v4#page=5) and [the later Corollary 1.10](https://arxiv.org/pdf/2203.12211v2#page=3). The simple first-hit record works directly even when the schedule depends on the private readings. These are comparisons. The count above is self-contained.

[Inspection.lean](Inspection.lean) proves recovery from either block in the cumulative permutation coordinates, the single gate step, the tape bound, adaptive replay and (1) for a supplied list ranking with the stated uniqueness. In the formal tree public computations can be carried out in the choice of child. A joint probe consults a function of the tag chosen at that node. The application still has to supply the membership record, the permutation recurrence and the map from physical ports to the table. All six axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`.

[inspection.py](inspection.py) exhausts three small parameter sets, including two bands and a nonbinary alphabet. It compares the individual gate evaluations with following the permutation paths, checks both directions of recovery, and verifies 8,080 encodings, replays and rank counts for fixed adaptive tests. The final checks contrast complete layer reads with direct access to joint output bits.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-ports
python3 -B "$ticket/inspection.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --threads=1 "../$ticket/Inspection.lean"
)
```
