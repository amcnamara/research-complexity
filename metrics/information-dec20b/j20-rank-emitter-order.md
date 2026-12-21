# A fixed mixed-state operator bond can defeat every emitting order

RANK · `j20-rank-emitter-order` · 21 December 2026 UTC · start `63120b9fa`. Hand proof using the independently checked single-cut bound. Independent review of the order argument and priority remain open.

## Claim

There are qubit states $`\rho_N`$ for unbounded $N$ with operator Schmidt rank at most $`774`$ at every prefix cut **in the supplied order** such that

```math
 \inf_{\pi,\sigma}\tfrac12\|\rho_N-\sigma\|_1\longrightarrow 1,
 \qquad \dim(\text{persistent memory emitting }\sigma\text{ in order }\pi)
       \le 2^{cN^{1/24}}
 \qquad (1)
```

for an absolute $`c\gt0`$. The infimum includes every permutation of the labelled qubits. The emitter knows the full state and horizon, chooses one order before emission, and may use arbitrary position-dependent channels and precision. It cannot read back emitted systems. All classical controls spanning sites count by direct sum and fresh local environments are unrestricted. The criterion is the whole-state trace distance, with arbitrary distinguishing measurements. In particular the optimal dimension at error $`1/8`$, even after optimizing the order, is $`2^{\Theta(N^{1/24})}`$ on this family. The logarithm of the dimension is the corresponding qubit cost.

I use the [single-block obstruction](j20-rank-mixed-purification.md#two-sums-in-any-purification) `d614482fb`, [checked here](j20-check-mixed-purification.md) `10215bc20`. Set

```math
 L=9m+1,\qquad s=2L+1+10m,\qquad d=2^{m/32},\qquad \delta=L^{-10}.
```

For all sufficiently large integer $m$, there is a state $`\tau`$ of two $`s`$-qubit registers $`A,B`$ with prefix operator Schmidt ranks at most $`r=256`$ in its given order, all of $A$ first. Pad the shorter $B$ register at its end with pure zeros. Every state with a purification of Schmidt rank at most $d$ across these registers and their respective arbitrary private environments has trace distance greater than $`\delta`$ from $`\tau`$. Discarding the padding is local. The bound also applies with the two parties exchanged. **This is the only property of the clock used below**, along with its size and operator ranks.

## An order-independent choice of sites

One copy starts with two visible mode qubits and has $`S=8m`$ consecutive slots, each consisting of an occupation bit followed by $s$ data qubits. The data sites alone, in supplied order, form a path. All flags are computational-basis classical bits. The mode chooses uniformly among three alternatives.

* In the first mode choose a uniform unordered pair of distinct slots. Mark just these two occupied, put $A$ in the earlier one and $B$ in the later one in their given internal orders, and fill other data sites with pure zeros.
* In the two other modes set all occupation bits to zero and use respectively the odd or even edges of the path, numbering edges from one. Each edge in the chosen matching holds an independent fair classical bit and its copy. Unmatched sites hold pure zeros.

Use $`J=L^{22}`$ independent copies concatenated in the supplied order. Thus $`N=J(2+S(s+1))=\Theta(m^{24})`$. The rival may interleave all copies, flags and individual data qubits.

Here operator Schmidt rank counts arbitrary product operators. For a supplied cut through slot $k$, bound the first mode by $`2+3r`$. Pairs strictly before $k$ and pairs strictly after $k$ each sum to one product with fixed exterior. For $`i\lt k\lt j`$, expand $`\tau`$ across $`A,B`$, then sum each left factor over $i$ and each right factor over $j$ separately, with vacuum and flags inserted. This costs $r$ terms. For $`i=k`$ expand at the actual internal cut of $A$ and sum over $j$ only on the right. For $`j=k`$ use the internal cut of $B$ and sum over $i$ only on the left. These each cost at most $r$, also when the split is at the occupation bit. At a slot boundary one can assign the boundary to the next slot. Each matching contributes at most two terms because at most one path edge crosses. The mode projector factors at every cut and a split inside the mode bits costs at most three terms in total. Other copies are entirely on one side or the other. This proves the $`6+3r`$ bound.

An exact supplied-order emitter can pay to store the mode and chosen slot pair, costing $`O(S^2)`$ labels. It can generate a purification of $`\tau`$ on the two occupied slots, carrying the unused part over intervening vacancies. Preparing all $`2s`$ physical qubits and at most $`2s`$ ancillary qubits suffices. The matching modes require only one carried bit beyond the mode. The memory is reused at copy boundaries, giving dimension $`2^{O(m)}`$.

## Reading the flags before any test

A dimension-$`d`$ sequential state admits a pure extension with site environments and all enlarged prefix Schmidt ranks at most $d$ in its emitting order, by dilating the channels. Conversely, right Schmidt supports give sequential isometries of the same width, as in the [ordered proof](j20-rank-mixed-purification.md#statement).

Measure all flags and let $z$ be a **complete** computational outcome. For each positive rival probability, this applies a product of local projections to the pure extension, followed by scalar normalization. It cannot increase rank at any cut, simultaneously. At unwanted sites keep the physical system as part of its local environment. Group consecutive skipped sites into neighboring retained sites, keeping the inherited order. Each new boundary is an old cut. The conditional state on any retained data subsequence therefore has a sequential realization of dimension at most $d$. This argument even allows the selected subsequence to depend on $z$. It does not condition on a union of outcomes, which could mix many different extensions.

Write $`p_z,q_z`$ for target and rival flag probabilities. Suppose on common positive outcomes a subsequent measurement has classical affinity at most $`b_z`$, where affinity is the sum of square roots of the products of probabilities. Including the flags in the transcript gives affinity $F$ satisfying

```math
 F^2\le\left(\sum_z\sqrt{p_z q_z}\, b_z\right)^2
      \le\sum_z p_z b_z^2 .
 \qquad (2)
```

One-sided outcomes contribute zero to $F$. Bounds for $`b_z`$ need only hold on common outcomes. Thus a rival assigning negligible mass to informative flags gains no advantage. Trace distance is at least the transcript TV, hence at least $`1-F`$.

A second test uses $`B_0`$ independent copied bits straddling a cut. Keep one end on each side and measure them in the computational basis, matching labels. Under the target this gives a uniform identical pair of strings. The rival measurement gives a law $Q$ from a pure extension of rank at most $d$ across the cut. On the right Schmidt support the right measurement induces a POVM $`E_x`$ with $`\sum_x\mathrm{Tr}(E_x)\le d`$. Conditional on left outcome $x$ the chance of matching is at most $`\mathrm{Tr}(E_x)`$. Cauchy–Schwarz gives

```math
  \sum_x\sqrt{2^{-B_0}Q(x,x)}
   \le \sqrt{2^{-B_0}\sum_x Q_{\rm left}(x)\sum_x\mathrm{Tr}(E_x)}
   \le \sqrt{d\,2^{-B_0}} .
 \qquad (3)
```

Only the right support dimension is charged here. The bound allows arbitrary private environments.

## Interleaving forces one of two tests

For each copy take the closed interval between its first and last **data** positions in the rival order. Endpoints are all distinct. This choice ignores every flag, which is essential when the rival moves the flags to one end.

**Many intervals meet.** If $m$ intervals have a common point, there is a cut strictly inside all of them, since a start never equals an end. Fix these $m$ copies. For each, the data path connects sites on opposite sides, so fix a crossing edge and its corresponding matching mode. Each prescribed mode occurs independently with probability $`1/3`$ under the target flags. If $`B_0`$ prescribed modes occur, apply (3) to those fixed edges. Then (2) gives

```math
 F^2\le d\,\mathbb E_p 2^{-B_0}=d(5/6)^m=o(1).
 \qquad (4)
```

**Few intervals meet.** Otherwise select $`K\ge J/m`$ disjoint intervals. Indeed keep the earliest finishing remaining interval and delete all that intersect it. Every deleted interval contains that finish, so each round removes at most $m$ intervals including the kept one. Trace away unselected data. The $K$ chosen data sequences now occur consecutively, with arbitrary internal permutations.

In each chosen copy split its data at the rival halfway cut. Declare a flag outcome good for this copy by the following rule depending only on that copy's order and flags.

1. If at least $m$ path edges cross, one matching contains at least $`m/2`$ such edges. Declare that mode good. By (3) the conditional distance from every width-$`d`$ rival block is at least $`1-\sqrt{d\,2^{-m/2}}\gt\delta`$ for large $m$.
2. Otherwise fewer than $m$ slots are split, since each split slot uses at least one internal crossing. Each side contains $`4ms`$ data qubits and thus at least $`3m`$ intact slots. Declare the first mode good when its chosen slots are intact on opposite sides. Its total probability is at least
   $`9m^2/(3\binom{8m}{2})\ge 1/12`$.
   Trace away the other slots. Local permutations and possibly exchanging the parties reduce this cut to that of $`\tau`$. The rival's private environments include the discarded data on their respective sides. The single-cut premise gives distance greater than $`\delta`$.

Given all flags, the retained target is a product. For each fixed common outcome $z$, test the selected copies in their rival order. At each common measurement history the rival enters the next copy with a density on at most $d$ dimensions, since earlier tests acted on completed outputs. Purify this density locally at the start of the copy. Its block state has the required cut bound even conditionally. On a good copy choose the binary positive-part measurement for the two conditional block states. This gives TV at least $`\delta`$, hence affinity at most $`\sqrt{1-\delta^2}`$ by Cauchy–Schwarz on sums and differences of square roots. On other copies use a trivial test. This defines one measurement tree for the given rival without any feedback to its emitter.

If $`G(z)`$ chosen copies are good, summing conditional affinities from the leaves gives $`b_z\le(1-\delta^2)^{G(z)/2}`$. The good events are independent under the **target** flags with probabilities $`a_i\ge 1/12`$. Thus

```math
 F^2\le \mathbb E_p (1-\delta^2)^{G(z)}
   =\prod_{i=1}^K(1-a_i\delta^2)
   \le \exp\left(-\frac{J\delta^2}{12m}\right)=o(1).
 \qquad (5)
```

Since $`J\delta^2/m=L^2/m`$ diverges, both cases are uniform. Together with the exact emitter this proves (1).

## Comparison and boundary

* [De las Cuevas et al., Result 2, p. 4](https://arxiv.org/pdf/1308.1914v3#page=4) rule out bounding exact purification rank solely by operator rank on multipartite classical states. [Jain et al., Theorem 8, p. 6](https://arxiv.org/pdf/1405.6015v3#page=6) characterize the approximate bipartite correlation cost at a fidelity tolerance. Neither gives the fixed trace error conclusion with a choice of the emission order. The [structure comparison, Theorem III.2](https://arxiv.org/pdf/2608.02724#page=6) concerns equivalence of supplied purification tensors under additional hypotheses. This was a bounded search for direct entailment.
* The [earlier order test](j20-rank-free-order.md) `af7a355fd`, [checked here](j20-check-free-order.md) `7df678544`, compares locally purified probability trains with scalar Born trains. Those rivals lack the private flags allowed here. What transfers is the path matching test for ordering. Here the detector can first read the visible mode and occupation bits wherever they occur. The rank monotonicity for each individual flag string makes the product average (2) possible even when a rival entangles all copies.
* This construction changes the ordered target. The proof gives a general conversion for any equal-sized two-register family with the stated single-cut obstruction. It does not show that the original clock is hard in every order. The tests may depend on the rival and can act jointly on whole copies. No restriction to [one-way measurements](j20-rank-locc-clock.md) is asserted. Allowing free persistent mixing would change the conclusion. In the supplied order the [clock sector decomposition](j20-rank-mixed-purification.md#repetition-and-the-resource-being-separated) expresses each clock as a mixture of vectors of bond at most $`2L`$. Choosing modes, pairs, sectors and matching bits outside the paid system for the whole run would therefore suffice at polynomial dimension. The bound concerns a single order fixed in advance, and leaves order choices depending on private random data open.

## Reproduction

Run `python3.13 -B metrics/information-dec20b/j20-rank-emitter-order.py` with NumPy. There are 26,180 midpoint controls (including all balanced splits of 16 sites for two slot layouts), all 2,520 orders of four labelled intervals respecting starts before finishes, and 18 exact flag averages. Complex bond-two trains give 300 numerical projected cuts with private environments and 60 copied-bit comparisons. These are finite controls.

The [Lean file](j20-rank-emitter-order.lean) verifies the intact-slot arithmetic, unordered pair count bound, greedy round charge and both one-step averages with standard axioms. Run from `lean/` with pinned dependencies on `LEAN_PATH` and `~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-rank-emitter-order.lean`. For (2) and the corresponding Cauchy–Schwarz step in (3) see also [FreeOrderCheck.condition and diagonal](j20-check-free-order.lean). The rank construction, conditioning, measurement, interval argument and asymptotics here are hand proofs.
