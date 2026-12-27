# What remains when the same bits can be reordered?

REDESIGN · Separate hand deduction on the [same family](order.md). The [probe converse](probes.md) charges all information sent from the reader. A single machine can consult the address wires directly. Here is the loss in a bit model, including an adaptive schedule that uses no idle layers.

## Model and bounds

Use $`h=2^n`$, $`n\ge2`$, $`t=h`$. The input length is $`N=2tn+h+4n`$. The supplier has two $n$-bit addresses per row. The observer has an $n$-bit row and $h$ table bits. The reader has an $n$-bit row and two $n$-bit addresses. Use ordinary binary encodings, starting at zero. Require the same Boolean output on the same legal triples, with arbitrary completions.

Exactly one bit is read per layer, each named bit once on every path. Deterministic transitions and the layer number are free as in the [bit-level control](../../../../../../TRANSFER.md#from-atomic-messages-to-individual-bits) at `e3855738b24139821134c4b77542ee2ee8f9bb3c`. The state includes all retained data and control. Space $w$ is the ceiling of the binary log of peak reachable width $W$. In the adaptive version the state and layer determine the next wire, with no other access to the past.

| Permitted schedules | Storage in bits |
|---|---|
| Supplier, then observer, then reader | $`\Theta(h)`$ |
| Best single permutation of all bits | Between $`2n-4\log_2 n-O(1)`$ and $`2n-2\log_2 n+O(1)`$ |
| Order may depend on bits read | At most $`\lceil\log_2(2(2n+3)^2)\rceil`$ |

In particular forcing one common order can inflate required **bits of state** by a factor $`\Omega(n/\log n)`$, even after optimizing that order. No optimality is claimed for the adaptive construction.

## Phase order

The states at the two boundaries give a supplier message and a report, each of at most $w$ bits. Fix a largest supplier cell and then a row as in [the projection argument](order.md#why-arbitrary-codes-and-later-turns-cannot-help). At least one of the two address projections has size at least $`h2^{-w/(2t)}`$. Restrict the table parity to select that projection. Arbitrary patterns are possible on any proper subset, so $`w\ge\min(h-1,h2^{-w/(2t)})`$. This rules out $`w\lt h/2`$. Storing the table plus parity and addresses takes $`h+O(n)`$ bits.

## Every fixed permutation

Fix both row fields to zero and the other supplier rows to constants. Leave both addresses in row zero variable, copied in the reader fields as the promise requires. There are $`4n`$ address-bit occurrences, counting the copies. Among the first $`h-1`$ table reads, some interval without any such occurrence contains at least

```math
g=\left\lceil\frac{h-1}{4n+1}\right\rceil
```

table bits. Fixed fields in that interval do no harm. Set all table bits outside the interval to zero except the last table bit, which is still unread. Inside the interval reserve one position to give the interval even parity. Use $`g-1`$ other positions as a set $S$, fixing any extras to zero.

Group all ordered pairs from $`S^2`$ by their state just before the interval. For any nonempty group let $U$ be the union of addresses used in either position. All assignments on $U$ are possible, using the reserve bit, with the same entering state. The exit state depends only on that entering state and the interval bits. If two assignments on $U$ differ, choose a pair in the group using a differing position and set the last table bit to select that coordinate. This gives identical remaining input for the two assignments and different required answers. Thus the exit states distinguish all $`2^{|U|}`$ assignments, giving $`|U|\le w`$. Each group has at most $`w^2`$ pairs. Hence

```math
(g-1)^2\le Ww^2\le 2^w w^2.
```

Taking logs gives the stated lower bound for large $n$ by considering $`w\le2n`$, with the other case immediate. The argument allows every permutation of the redundant copies and arbitrary behavior off the promise.

**Upper bound.** Ignore the supplier and row fields. Let $B$ be the largest power of two at most $`n/2`$. Read the high bits specifying the block of $B$ entries for each address, scan the table in order, then read both low offsets. For each address store either a pending block number or the contents of the desired block collected so far, including a mode flag. This uses at most $`h/B+2^{B+1}`$ possible states per address since partial blocks form binary strings of lengths up to $B$. The layer determines the current table position. Maintain parity, keep the selected block and use each successive offset bit to discard the wrong half. The number of states is $`O((h/n)^2)`$. This adapts the familiar split of a multiplexer address into high and low parts. Compare Bollig, [ECCC TR14-167, Section 3, Definition 4 and discussion](https://eccc.weizmann.ac.il/report/2014/167/download/#page=5), [journal publication](https://doi.org/10.1007/s00224-015-9657-x). That example concerns one address and fixed orders.

## Adaptive order with all layers occupied

Scan the table in index order. Read the bits of each reader address from most significant to least significant, interleaved with the scan. The machine reads the next bit of an address precisely when the scan reaches the start of the block specified by the bits of that address already read. Thus it never needs to store the whole prefix.

For each address keep one of $`2n+3`$ states.

* Initial, with zero bits read.
* A depth $`1\le k\le n`$ and the last address bit $b$ read.
* Finished, with the saved answer bit. Count $n$ address bits read in this state.

Also keep one parity bit. If the layer has consumed $l$ bits of the addresses and table together, the next table index $j$ equals $l$ minus the two consumed address counts. Thus $j$ is computed from the layer and state. Initial tracks are due at $`j=0`$. A depth state is due at

```math
j\bmod (2\cdot 2^{n-k})=b\,2^{n-k}.
```

While a due track needs an address bit, read that bit and replace its depth and last bit accordingly. Break ties by track number. Each such action consumes **one layer** and leaves $j$ unchanged. Otherwise read table bit $j$, update parity and finish every due track of depth $n$ with that bit. Both tracks may finish together. Finished tracks are never due.

To verify the test, start at the first index of the parent block. Its two children start there and half a block later. Upon reading the next address bit the first index at or after the current $j$ satisfying the new congruence is exactly the specified child's start. The scan cannot pass that index without processing the track. Induction gives the correct entry for each track. The last table read completes the computation after exactly $`h+2n`$ layers. Read the ignored fields in a fixed tail carrying the selected answer. These transitions also work on inconsistent address copies since they ignore the supplier.

[Replay](layout.py) tests distinct reads, coverage, parity and both saved bits for all inputs of the active fields through $`h=8`$ and all pairs for six tables each at $`h=16,32,64`$.

**Which resource changed?** This construction uses the layer to interpret a small state, and the current state to choose a wire. Charging an explicit clock would add up to $`\lceil\log_2(N+1)\rceil`$ bits. Wiring costs and head motion are outside the model. Already the fixed-permutation upper bound defeats the phase lower bound. In ordinary circuits a parity tree and two multiplexers give a completion of size $`O(h)`$. No conversion from unrestricted implementations to a comparably priced fixed-hint interface follows.
