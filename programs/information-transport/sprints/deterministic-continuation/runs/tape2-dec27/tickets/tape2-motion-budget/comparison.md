# Which movement prices remain?

**MOTION · [update](../../../../../../OBLIGATIONS.md).** Keep [the exact statement and cost conventions](transfer.md#exact-scope-and-costs). The high-cost alternative can always absorb a lower bound already compelled by the YES. Above the simulation overhead the alternative is equivalent to a lower bound on the genuine NO alone. There is also a separate tight bound on the overhead of moving a **recoverable** record to fresh space.

## One actual YES

On a linear read the [checked clipped inequality](https://github.com/amcnamara/research-complexity/blob/5715da9d1367e615b5f11b021493d141dd735091/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-joint/review.md#L192-L198) of [MOTION field](https://github.com/amcnamara/research-complexity/blob/111510bc41dfb3b1f7ecfb2fee0b2e0b6d991498/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion/field.md#charge-both-the-retained-cells-and-the-old-span-on-the-same-mixtures) gives, on the planted YES,
```math
\sum_{e\ \text{internal to }V}\min(Z,c_e)=\Omega(BZ).
```
Here $V$ is that run's read span from the real cut and $`c_e`$ counts its subsequent crossings through halt. The review denotes the present $Z$ by $D$. Its allowed zero extension includes the present zero first half. The read threshold there eventually exceeds $AB$ for any fixed $A$, and the original exceptional mass $`2^{-\Omega(Z)}`$ is small enough. Only the YES part is used. The negatives of that review are allowed to depend on the machine and are not substituted for the negatives here.

For the machine in [the transfer](transfer.md), **every nonzero planting** meets the read cap and costs $`O(BZ)`$ post-marker steps through acceptance. In fact one can arrange a direct matching lower bound *strictly before retirement*. Use all $m$ physical cells on the small-scratch record track, copying even padding, by the prescribed one-cell shuttles across each next small batch. Each of these $m$ trips crosses every edge incident to that batch's data before its first edit. A full passage can be taken on each trip. The small mode never fails on a planting. This is $`\Omega(Z)`$ earlier crossings on both edges of each of the $`B/p`$ edited original data sites. Charging just their distinct left edges gives $`\Omega(BZ)`$ earlier moves, even with the editing steps excluded. No such left edge can be used again after its own edit.

Thus the smaller alternative $`J=BZ`$ holds already by one verdict. Even this order of earlier traffic, paid at the actual edits, is consistent with no future there. The earlier common [weighted return](https://github.com/amcnamara/research-complexity/blob/fe7179d28968a451b208a3bdc72169903355d5ed/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/weighted-returns.md) gives $`\Omega(BH)`$ moves on **each** run under the maximal schedule and a cheap read. It preserves common sites by choosing the negative. Neither calculation licenses addition to a separate bill for an overlapping sweep.

## Sharp overhead for a lossless transfer

Here is a restricted converse to the construction. It applies to **any** fixed procedure using the displayed packed data layout at arrival, with other tracks fixed independently of the suffix and a fixed head and state. Allow the finitely many arrival states to vary as well. After arrival, suppose that the full suffix can be recovered from the right-hand side beyond the last data group at some checkpoint with head there. Supply the state, head and the tape there. The checkpoint may be selected by an observer. There is no requirement on earlier motion or recoding, other than this marker layout and the ordinary one-head model. Use a halting full execution. This is an extra hypothesis on the operation.

Fix any planting. Change letters only within its first $`B/4`$ suffix positions. Consider the following two tests separately.

* Vary the first $32Z$ suffix positions arbitrarily. At least $`2^{32Z}-2^{8Z}-1`$ nonzero genuine negative suffixes occur. They lie in the chunk allowance since at most $`\lceil32Z/Q\rceil`$ chunks are touched. Put $`U=Z`$.
* Flip exactly $`R=33Z`$ positions among the first $`a=B/4`$. There are at least
```math
\binom{a}{R}-2^{8Z}-1,\qquad
\log\binom{a}{R}\ge R\log(a/R)=\Omega_\mu(Zn)
```
nonzero genuine negatives. Put $U=Zn$. The fit of $R$ in the first quarter and the last estimate use $`\log Z=\mu n+O(\log n)`$.

In both cases choose just the genuine negatives, and suppose the specified transfer works for each. There are $`2^{\Omega(U)}`$ words. Take any one edge strictly past the data for the first quarter and before the data for the last quarter, a range of $`\Omega(B)`$ edges. The entire right side at arrival is fixed apart from at most a finite state choice. A record with $c$ crossings of this edge through the checkpoint can specify the resulting right view using
```math
O_M(c+n)
```
bits when the transfer takes fewer than $`B^2`$ moves. In detail, record arrival state, crossing states after entry to the right, delimiters and the number of right-side steps in the last right visit. The initial head is known. Earlier right visits simulate through exit. A crossing to the right does not write on the right, a crossing to the left finishes the right visit including its departing write. Any initial right visit starts from the actual common tape. After the last entry run for the recorded number of steps, possibly zero. It suffices to send $`O_M(n)`$ bits for this number because stationary stretches on a halting deterministic marker run have bounded length at fixed state and alphabet sizes. The number of earlier left steps is irrelevant.

By lossless recovery these records determine the suffix. For a sufficiently small positive constant $`\eta`$, words with fewer than $`\eta U`$ crossings and fewer than $`B^2`$ total transfer moves constitute a fraction $`2^{-\Omega(U)}`$. Take the union over any fixed $`\Theta(B)`$ of these edges. The extra factor $B$ is harmless since $`n=o(U)`$. Thus on all but $`2^{-\Omega(U)}`$ of these negatives, either the large total was already paid or the sum counts $`\Omega(BU)`$ **distinct** moves. This is a fraction within each test, unrelated to the original planted seed law.

For the upper bound take the corresponding transfer version through completion of its archive and transport of it to the folded origin, just before replaying the original machine. That site is beyond all data. Use $`K=\Theta(U)`$ in each test. The transfer takes $`O(BU)`$ steps, needs no future on nearby edits and the word is recoverable. This accounts for the extra factor of $n$ in the arbitrary-error version. The lower bound is specific to lossless export with this arrival layout. One answer may require neither recovery nor this layout.

This is the standard crossing-sequence argument for moving information, as in [Shen, Uspensky and Vereshchagin, section 8.2, Theorem 152](https://www.lirmm.fr/~ashen/kolmbook-eng-scan.pdf#page=248). The test here fixes the right context of the actual loaded tape, counts finite fibers of genuine negatives and handles the last visit at an observation within a run. No Kolmogorov-complexity premise on any specified table is needed.

## Smaller proposed caps and the conditional benchmark

For the same field marginal, distance, original exceptional mass and unconditional motion guarantees, consider the following changes only to the price in the alternative.

| Post-marker price $J$ | Consequence |
|---|---|
| $`B^2`$, $`B^2/\log B`$, or $`B^{1+\rho}`$ for fixed $`\mu\lt\rho\lt1`$ | Under matched reads each is equivalent to the pure NO bound for every linear NO reader, by [the reduction](transfer.md#the-exact-price-of-prescribing-the-future-as-a-reduction). |
| $`BZ f(n)`$ for arbitrarily slow $`f(n)\to\infty`$ | The same equivalence holds on the actual product with chunk-supported changes. Distance alone gives it here for $`f(n)/n\to\infty`$. |
| $BZ$ or less | The YES pays by the clipped inequality alone. The transfer achieves this order on that YES, even with every data edit lacking future traffic to its left. |

For arbitrary scattered changes I do not resolve intermediate prices between order $BZ$ and order $BZn$. Equivalence above the overhead does not prove or disprove the pure NO bound at any one fixed exponent.

There is a useful check against the program's external benchmark. **Conditionally on** $P=NP$, take the [SCALE machine](https://github.com/amcnamara/research-complexity/blob/711955174ba320ab0b79f6cab729cf58eec7528c/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-scale/suffix.md#local-computation-with-a-movable-record). The comparison needed here is just its total step bound $`O_\mu(N S^d)`$ for a fixed degree $d$ chosen before taking a sufficiently small rational $\mu$. The threshold computation and normalization are included. This is a conditional deduction involving the [McKay, Murray and Williams streaming construction, Algorithm 1](https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf#page=8) and [Cheraghchi, Hirahara, Myrisiotis and Yoshida, Lemmas 10 and 17 and Corollary 18](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=12). The latter comparison has a polynomial-hierarchy oracle. Its ordinary polynomial simulation here uses the premise. The cited SCALE argument handles the exact rounding and the absence of a length signal. A total upper bound alone would not require that machine to read the second half in linear movement.

Apply (1) of [the transfer](transfer.md) to this machine. For arbitrary allowed changes, on nonzero plantings and their genuine negatives the new read is linear. The entire return on each word takes at most
```math
O_\mu\!\left(B S^{d+1} n^2\right)=B^{1+(d+1)\mu+o(1)}
```
steps as an upper bound, using $`K=O(Sn^2)`$. The all-zero planting exclusion remains negligible. At any fixed $`0\lt\rho\lt1`$ take $`(d+1)\mu\lt\rho`$. This is $`o(B^{1+\rho})`$, with no qualifying future even for one nearby edit. Consequently a future-or-quadratic theorem, or even the $`B^{1+\rho}`$ version for arbitrarily small fixed rational exponents, would imply $`P\ne NP`$ under the stated simulation comparison. There is no unconditional class consequence here. The compiled machine may have very expensive actual preparation on zeros. The target price is measured after arrival and the preparation remains charged separately, as required.

The distinction between a real rejection and a guessed path matters throughout. A successful computation of a guessed circuit checks only a witness for a YES. A locally guessing machine can include an immediate rejecting path on every table. The reduction uses the single actual computation of the original deterministic decider and charges its own rejection cost.
