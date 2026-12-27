# Why a finite internal test cannot certify this cut

CLOCK · obstruction for the [arithmetic paths](cover.md)

A tempting concatenation is to guess a cut, verify the whole gap by a finite procedure, then start another path from the resulting data. Here is a failure of that implication even if the procedure can take arbitrarily many steps as a function of the apparent gap. The issue is a longer **reachable** old queue, including the correct control information. It is independent of the number of states used by the procedure.

## Interface and claim

At a cell boundary in the paired scan, buffer the old first cell in control by reading its three bits and advancing the trailer. Count this buffered cell as the logical front. It is marked with addend one. The old prediction if present has already been checked and cleared. The carry is one. The last marked payload remembered from the leader equals the current old payload, as it must at a cut. The paired control retains nothing else. The leader is at its next fresh position, where any current bits requested by the procedure can be supplied. If desired, make the decision after reading the whole incoming cell as well, by replaying those reads. All subsequent movement refers to the physical heads with that same fixed buffering convention.

Consider a procedure using the allowed observations which sometimes reports success after a finite segment from this interface at a true cut, without using the right marker. Call the report sound if, on *every* reachable prefix and continuation on which it is issued, the old marked cell was the sole mark in the old queue. The procedure may write a long certificate by prescribing leader bits. It may stall and change separation. It may use bits already passed by the leader during the procedure. The test is required to be sound upon its report, with no condition on a later halt.

**No such report is sound.** The counterexample can begin at a vertex on a raw accepting path of the original scan, even restricting the old widths to arbitrarily large primes. The given successful segment need not be short compared to its actual starting width.

## Reproduction on a larger queue

Fix one successful segment. Record the buffered cell and the finite stream of successive old cells observed by the trailer, through the last bit it uses. Complete a final partial cell arbitrarily. This gives a finite prefix of some length $k$, starting with the marked addend-one cell. In particular, if the trailer overtook the original leader position, include all the new data it read there too. Record separately the fresh leader bits, with stationary rereads sharing their value.

Use prime width $`N\gt k+3`$ and keep the entire prescribed old prefix. Put a further mark in the unprescribed part, with the same payload as the first one, and make it the last mark. Set the high mark bit to zero. We can arrange $`X+1\le 2^{N-1}`$ for the mark integer $X$, and take the high addend bit one. Choose a nonconstant addend $A$ coprime to $`2^N-1`$, with its first $k$ bits prescribed and the chosen high bit. Indeed there are $`2^{N-k-1}`$ candidates. The elementary prime-width count in [the cover proof](cover.md) excludes only $`o(2^N)`$ addends as $N$ grows with $k$ fixed. Both end bits of $A$ are one. The queue with $`V=X+1`$ therefore has canonical carry one. By the partition into paths, every choice of its payloads occurs on an original accepting path. At that point the last marked payload and the old cell agree as required. An outstanding prediction is correct and disappears when the first cell is checked.

Keep that path's prefix through the old queue. Replace all fresh data by the recorded leader stream and any necessary continuation. No previous read needed those fresh data. The new separation keeps the trailer strictly within the old queue for the whole segment. Every distinct old position it needs was prescribed. The leader data are wholly disjoint. Place EOF farther on. Thus the same finite instructions on one tape lead to the same report. Yet the new queue had at least two marks. This works for each proposed finite certificate, with the larger width chosen **after** fixing that certificate.

## Limits

The argument does not apply if the report is acceptance at EOF, or if a later check can still invalidate every spurious branch. Nor does it apply unchanged if the producer changes its reachable states or retains different information. It does not show that a false report can return to an earlier accepting record. In particular it does not prove a progression for the external unit problem. It rules out using an independently sound finite reset with this interface as the missing concatenation. The [sole-mark equation](Gate.lean) proves a different implication, namely that ordinary continuation through a true cut cannot later accept.
