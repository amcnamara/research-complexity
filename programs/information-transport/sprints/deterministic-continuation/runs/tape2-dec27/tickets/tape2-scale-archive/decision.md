# The lossless archive costs a full length times the sparse description size

**SCALE · candidate for [scale](../../../../../../OBLIGATIONS.md).** For the [MOTION archive problem](https://github.com/amcnamara/research-complexity/blob/27eae3d5aac2b9a0597616ab5c71ed7123a9448d/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/transfer.md#exact-scope-and-costs) the answer is **yes**. Some nearby genuine NO forces $`\Omega(BK)`$ unit moves from marker arrival to the designated record. This holds with arbitrary encoding during the read. Together with the existing upper construction the optimum worst-case order is $`\Theta(BK)`$, for every fixed positive read allowance $A$.

## Statement

Use the full [convention and source](local.md#convention-and-source), with $`N=2^n`$, $`B=N/2`$, $`S=\lfloor N^\mu\rfloor`$, $`0\lt\mu\lt1/8`$ fixed rational, $`Z=S\lceil\log_2 S\rceil`$, $K=Zn$. Read the real first half $`F=0^B`$ from blank and charge all preparation separately. At this length let $`H_n`$ be the nonzero suffixes within $33Z$ letters of **some** planting from the specified polynomial basis. Use any fixed exact full-domain machine satisfying both conditions for all sufficiently large lengths.

* From the common cut through arrival its work movement on $`H_n`$ is at most $AB$ on each input.
* On each $`w\in H_n`$ with $Fw$ a NO, at some designated point from arrival through halt, the length, state, work head position and at most $CK$ consecutive work symbols starting at the head determine $w$ by a fixed single-valued decoding relation. Charge $T(w)$ moves strictly after arrival through this point. No flag or external output is needed.

For each such machine and fixed $`A,C`$ there exist $`c\gt0`$ and $`n_0`$ such that
```math
 \forall n\ge n_0\quad
 \exists w\in H_n\quad
 Fw\text{ is NO}\quad\text{and}\quad T(w)\gt cBK .
```
One may even take $T(w)$ to refer to the earliest valid observation for that suffix. We allow the width as part of the observation. The lower statement is uniform in the fixed rule's choice of the field at each length. An arbitrary relabeling of the input addresses would change the source assumption.

## Where the witness comes from

Draw $X$ by flipping one random letter in each of $Z$ balanced successive windows of a random planting. Set $`m=n^2`$. With joint probability $`1-2^{-\Omega(m)}`$, the following holds.

* All suffixes within $m$ of $X$ are covered negatives.
* Either $`T(X)\gt cBK`$, or a suffix $w$ within $m$ of $X$ has the **same entire arrival configuration** and $`T(w)\gt\lfloor 2^{m/3}\rfloor`$. In both cases the actual run on $X$ itself costs more than $cBK$ moves from arrival through halt.
* In particular the hard word has edits in at least $Z-m$ of the windows. If the point and width are fixed by the marker configuration and its continuation, $X$ itself has the stated high cost to its point with that probability.

Here is the proof chain. The [count of small circuits](local.md#sparse-changes-with-room-for-a-whole-local-substitution) excludes even a small neighborhood of the positive tables. The [localization lemma](local.md#localization-lemma) examines the support of the **advances**, including stationary ones. If these concentrate, use only a short portion of one tile's visits. For typical draws its two snapshots and visit endpoints admit many different local inputs. A substitution alters at most $m$ letters, so all those inputs have to be recoverable. The [trajectory count](local.md#even-an-unmarked-designation) prices that many recoveries on an identical marker trajectory. A signal determined by that trajectory could not even distinguish two of them.

Otherwise the advances disperse. Now use the support of the **observation**, which can move arbitrarily far from those advances. Two [sparsely crossed boundaries](transport.md#two-boundaries-chosen-for-this-run) enclose the observed cells and see few read visits. Conditional on the seed, one pays only for flip locations in the windows touched by those visits, plus the crossings and endpoint information. [Local replay](transport.md#a-description-of-the-observed-configuration) then gives a description of the entire suffix. At $`T\le cBK`$ this contradicts the typical cost of specifying the flip locations. More precisely the [fast dispersed exception](transport.md#price) has mass at most $`2^{-K/4}`$ conditional on each seed. Adding the joint localization exception proves the claim. No assumption ties the read representation to the final one or the final head to any fixed batch.

### Larger neighborhood option

The exponent in the joint exception can also be taken of order $Z$ if the permitted local change is enlarged to
```math
 m=\left\lfloor Q^2/(64d)\right\rfloor=\Theta_\mu(Z).
```
In [the same argument](local.md#many-choices-in-any-observed-short-record), $n=o(m)$ still gives (3), and $`m\le Z/(64d\cdot 2^{16})`$ preserves (2). Instead of the bound of two chunks per interval use at most $`L=\lceil m/Q\rceil+2v`$ chunks in total, by summing lengths and charging two partial chunks per piece. The loss from shared seed bits satisfies
```math
 d\binom{L}{2}\le (1+o(1))\,d m^2/(2Q^2)\le m/32
```
eventually, since $v$ is fixed. Thus the same short-record union bound is exponentially small in $Z$. This variant still leaves changes in a fixed positive fraction of all windows. For an unmarked input-dependent designation the typical conclusion to the designated point remains a neighborhood statement.

## Matching price and limit

For the upper direction use [the existing archive](https://github.com/amcnamara/research-complexity/blob/27eae3d5aac2b9a0597616ab5c71ed7123a9448d/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/archive.md#statement) and [its one switch of width](https://github.com/amcnamara/research-complexity/blob/27eae3d5aac2b9a0597616ab5c71ed7123a9448d/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/transfer.md#one-switch-of-width), with physical wide batch $`Q^2 2^{\lceil\log_2 n\rceil}=\Theta(K)`$. Choose fixed packing $p$ with $`6/p\le A`$. The predicted length is correct on the real zero half and nonzero suffix. The read then costs $6B/p$ moves. Exact fit is sufficient for YES, so every covered NO reaches the finished wide record within $O(BK)$ marker steps. The record includes its model and literally retained exceptions, and permits deterministic recovery of all batches. Its whole scratch fits in $O(K)$ sites. Put the head at the left end with a completion state for $O(K)$ more moves, retaining the record. Continue the parent's exact computation. This is the designated instant, with no decoding time required in the bound. See [the block-width check](chunks.md) for the change to $`\Theta(BZ(1+n/b))`$ under arbitrary changes confined to $`\lceil33Z/b\rceil`$ aligned blocks of width $b$.

Thus $`BK=\Theta_\mu(NS n^2)=o(NS^e)`$ for every fixed $`e\gt1`$. Even this sharp price is below the target of beating every fixed threshold power. A verdict that never determines a lossless local record does not supply the injection in the proof. No lower bound at this price for unrestricted verdicts, total optimum including preparation, or the price of a lossy test follows here. [Verification and prior work](verify.md) distinguish the formal, finite and hand arguments.
